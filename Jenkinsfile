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
        IMAGE_TAG = "${env.GIT_COMMIT ?: ''}"
        KUBECONFIG_CREDENTIALS = 'idea-validator-kubeconfig'
    }

    stages {
        stage('Checkout exact commit') {
            steps {
                checkout scm
                script {
                    env.IMAGE_TAG = env.GIT_COMMIT
                    currentBuild.description = "commit ${env.GIT_COMMIT}"
                }
            }
        }

        stage('Validation') {
            parallel {
                stage('Lint') { steps { sh 'python -m ruff check .' } }
                stage('Types') { steps { sh 'python -m mypy services' } }
                stage('Unit tests') { steps { sh 'pytest -q tests/unit' } }
                stage('Contract tests') { steps { sh 'pytest -q tests/contract' } }
                stage('Retrieval quality') {
                    steps { sh 'python eval/retrieval_gate.py --cases eval/retrieval_cases.jsonl --min-recall-at-k 0.80 --min-citation-rate 0.95' }
                }
                stage('Behavior and AgenticOps') {
                    steps {
                        sh 'pytest -q tests/integration tests/security tests/eval tests/e2e'
                        sh 'python eval/agenticops_eval.py --cases tests/eval/replay_cases.json --output eval/results/jenkins-agenticops.json'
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
            steps { sh './scripts/ci/build_and_scan_images.sh "${IMAGE_TAG}"' }
        }

        stage('Push images') {
            when {
                allOf {
                    not { triggeredBy 'TimerTrigger' }
                    anyOf { branch 'dev'; branch 'main' }
                }
            }
            steps {
                withCredentials([usernamePassword(credentialsId: 'idea-validator-registry', usernameVariable: 'REGISTRY_USER', passwordVariable: 'REGISTRY_PASSWORD')]) {
                    sh './scripts/ci/push_images.sh "${IMAGE_TAG}"'
                }
            }
        }

        stage('Deploy post-merge') {
            when {
                allOf {
                    not { triggeredBy 'TimerTrigger' }
                    anyOf { branch 'dev'; branch 'main' }
                }
            }
            steps {
                script {
                    try {
                        withCredentials([file(credentialsId: KUBECONFIG_CREDENTIALS, variable: 'KUBECONFIG')]) {
                            sh './scripts/ci/deploy.sh "${IMAGE_TAG}"'
                        }
                    } catch (err) {
                        withCredentials([file(credentialsId: KUBECONFIG_CREDENTIALS, variable: 'KUBECONFIG')]) {
                            sh './scripts/ci/rollback.sh'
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
                    anyOf { branch 'dev'; branch 'main' }
                }
            }
            steps { sh './scripts/ci/smoke_test.sh' }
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
        failure { echo 'Pipeline failed; no failed build may be promoted.' }
    }
}
