# CA rotation approval request

Status: **NOT APPROVED — DOCUMENTS AND OFFLINE TESTS ONLY**

Offline test: `offline_ca_test.sh` passed on 2026-12-06 with throwaway
certificates only; see `docs/reports/CA_OFFLINE_TEST_20261206.md`. The cluster
was not touched.

The saved research reports a client certificate associated with `minikube-user`
and `system:masters` as exposed and still valid. No credential value is included
here. Jenkins, Minikube, and the registry must remain stopped until the owner
approves a reviewed maintenance window.

## Commands that would change the existing cluster

After replacing every placeholder from a verified inventory, the operator would
stop automation, stop the single-node Minikube control plane, back up the old
PKI, install new CA/leaf files, update static component manifests and kubeconfigs,
restart etcd/API server/controller-manager/scheduler/kubelet in order, update the
host kubeconfig, create the namespaced Jenkins ServiceAccount/RoleBinding and
credential, then run the pipeline, smoke test, and `kubectl rollout undo`.
The exact reviewed command shapes and the placeholder old-leaf rejection test
are in `CA_ROTATION_PROCEDURE.md`. They have not been executed.

## Risks and rollback

This is a single-node control plane and will have downtime. A wrong SAN, path,
owner, CA mapping, controller-manager signing configuration, etcd version, or
ServiceAccount trust bundle can prevent API recovery. A mixed old/new client CA
would continue to trust the exposed issuer and is unsafe here. Rollback restores
the old trust and therefore re-enables the exposed certificate; it must be
followed by a new rotation.

## Unverified gates

- live Minikube/Kubernetes/API state and current exposed-certificate issuer;
- full isolated Minikube restore, special-file/device/FIFO handling, and PV data;
- version-matched etcd snapshot verification with `etcdutl`;
- exact kubelet, webhook, aggregated-API, and ServiceAccount CA consumers;
- Jenkins credential renewal and live least-privilege authorization;
- registry authentication/TLS and `host.docker.internal:5000` pull/push path;
- exact downtime and maintenance-window capacity.

Do not execute until the project owner replies APPROVED.
