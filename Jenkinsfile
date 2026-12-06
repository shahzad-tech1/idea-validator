pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    triggers {
        // Configure a GitHub webhook for post-merge runs; this is the nightly trigger.
        cron('H H * * *')
    }

    environment {
        KUBECONFIG_CREDENTIALS = 'idea-validator-kubeconfig'
        QUALITY_VENV = "${WORKSPACE}/.venv/jenkins"
        PATH = "${QUALITY_VENV}/bin:${env.PATH}"
        IMAGE_REGISTRY = "${params.IMAGE_REGISTRY ?: 'host.docker.internal:5000'}"
        KUBE_NAMESPACE = "${params.KUBE_NAMESPACE ?: 'idea-validator'}"
        TRIVY_CACHE_DIR = "/var/jenkins_home/.trivy-cache"
    }

    stages {
        stage('Checkout exact commit') {
            steps {
                checkout scm
                script {
                    env.IMAGE_TAG = sh(script: 'git rev-parse HEAD', returnStdout: true).trim()
                    currentBuild.description = "commit ${env.IMAGE_TAG}"
                }
            }
        }

        stage('Install Python quality dependencies') {
            steps {
                sh 'python3 -m venv "$QUALITY_VENV"'
                sh 'python -m pip install -r requirements.txt -r requirements-quality.txt'
            }
        }

        stage('Validation') {
            parallel {
                stage('Lint') { steps { sh 'python -m ruff check .' } }
                stage('Types') { steps { sh 'python -m mypy services' } }
                stage('Unit tests') { steps { sh 'pytest -q tests/unit' } }
                stage('Contract tests') { steps { sh 'pytest -q tests/contract' } }
                stage('Retrieval quality') {
                    steps { sh 'python eval/retrieval_gate.py --cases eval/retrieval_cases.jsonl --min-recall-at-k 0.80 --min-citation-rate 0.95 --output "eval/results/jenkins-${BUILD_NUMBER}/retrieval.json"' }
                }
                stage('Behavior and AgenticOps') {
                    steps {
                        sh 'pytest -q tests/integration tests/security tests/eval tests/e2e'
                        sh 'python eval/agenticops_eval.py --cases tests/eval/replay_cases.json --output "eval/results/jenkins-${BUILD_NUMBER}/agenticops.json"'
                    }
                }
                stage('Manifest invariants') { steps { sh 'pytest -q tests/integration/test_k8s_manifests.py' } }
                stage('Compose config') { steps { sh 'docker compose -f docker-compose.yml config --quiet' } }
                stage('Frontend') {
                    steps {
                        dir('frontend') {
                            sh 'npm ci'
                            sh 'npm run lint'
                            sh 'npm run typecheck'
                            sh 'npm test -- --run'
                            sh 'npm run build'
                        }
                    }
                }
            }
        }

        stage('Build and scan images') {
            when { not { triggeredBy 'TimerTrigger' } }
            steps { sh 'IMAGE_REGISTRY="$IMAGE_REGISTRY" ./scripts/ci/build_and_scan_images.sh "${IMAGE_TAG}"' }
        }

        stage('Push images') {
            when {
                allOf {
                    not { triggeredBy 'TimerTrigger' }
                    anyOf { branch 'dev'; branch 'main'; branch 'feat/t06-reviewable-data' }
                }
            }
            steps {
                withCredentials([usernamePassword(credentialsId: 'idea-validator-registry', usernameVariable: 'REGISTRY_USER', passwordVariable: 'REGISTRY_PASSWORD')]) {
                    sh 'IMAGE_REGISTRY="$IMAGE_REGISTRY" ./scripts/ci/push_images.sh "${IMAGE_TAG}"'
                }
            }
        }

        stage('Deploy post-merge') {
            when {
                allOf {
                    not { triggeredBy 'TimerTrigger' }
                    anyOf { branch 'dev'; branch 'main'; branch 'feat/t06-reviewable-data' }
                }
            }
            steps {
                script {
                    try {
                        withCredentials([file(credentialsId: KUBECONFIG_CREDENTIALS, variable: 'KUBECONFIG')]) {
                            sh 'IMAGE_REGISTRY="$IMAGE_REGISTRY" KUBE_NAMESPACE="$KUBE_NAMESPACE" ./scripts/ci/deploy.sh "${IMAGE_TAG}"'
                        }
                    } catch (err) {
                        echo 'Deployment failed. Attempting Kubernetes rollback.'
                        withCredentials([file(credentialsId: KUBECONFIG_CREDENTIALS, variable: 'KUBECONFIG')]) {
                            sh 'KUBE_NAMESPACE="$KUBE_NAMESPACE" ./scripts/ci/rollback.sh'
                        }
                        throw err
                    }
                }
            }
        }

        stage('Smoke tests') {
            when {
                allOf {
                    not { triggeredBy 'TimerTrigger' }
                    anyOf { branch 'dev'; branch 'main'; branch 'feat/t06-reviewable-data' }
                }
            }
            steps {
                withCredentials([file(credentialsId: KUBECONFIG_CREDENTIALS, variable: 'KUBECONFIG')]) {
                    sh 'KUBE_NAMESPACE="$KUBE_NAMESPACE" ./scripts/ci/smoke_test_k8s.sh'
                }
            }
        }

        stage('Nightly AgenticOps evaluation') {
            when {
                allOf {
                    triggeredBy 'TimerTrigger'
                    anyOf { branch 'dev'; branch 'main' }
                }
            }
            steps {
                sh './scripts/ci/nightly_eval.sh'
                archiveArtifacts artifacts: 'eval/results/nightly/*.json', fingerprint: true
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: "eval/results/jenkins-${env.BUILD_NUMBER}/*.json", fingerprint: true, allowEmptyArchive: true
        }
        failure { echo 'Pipeline failed; no failed build may be promoted.' }
    }
}
