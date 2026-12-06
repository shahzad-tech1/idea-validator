# Minikube CA rotation and rollback procedure

Status: **PROPOSED, OFFLINE-REVIEWED, NOT APPROVED, NOT EXECUTED** (2026-12-06).
This runbook is installation-specific to the saved Docker-driver Minikube profile,
but several live facts remain UNVERIFIED. Do not execute it until the owner
approves `APPROVAL_REQUEST.md` and the preconditions below are evidenced.

## 1. Installation inventory and boundaries

The backup/research notes establish the following, not current runtime state:

| Item | Recorded value | Confidence |
|---|---|---|
| Minikube profile/driver | `minikube`, Docker driver, containerd, one control-plane/worker | Backup confirmed |
| Minikube/Kubernetes | Minikube `v1.39.0`, Kubernetes `v1.37.0` | Backup/research; live version UNVERIFIED |
| Node endpoint | `192.168.49.2:8443` | Saved profile only; reachability UNVERIFIED |
| API client CA | `/var/lib/minikube/certs/ca.crt` | Backup manifest |
| request-header CA | `/var/lib/minikube/certs/front-proxy-ca.crt` | Backup manifest |
| etcd CA | `/var/lib/minikube/certs/etcd/ca.crt` | Backup manifest |
| controller-manager signing | `ca.crt` + `ca.key`; `--client-ca-file`, `--cluster-signing-cert-file`, and `--root-ca-file` all point at `ca.crt` | Backup manifest |
| component kubeconfigs | `/etc/kubernetes/admin.conf`, `controller-manager.conf`, `scheduler.conf`; kubelet config also present | Backup inventory; embedded CA consumers UNVERIFIED |
| etcd | Archive records `registry.k8s.io/etcd:3.7.0-0`; local listing recorded 3.6.8-0 | Version compatibility UNVERIFIED |
| Jenkins | Credential name reported as `idea-validator-kubeconfig`; exposed identity reported as `minikube-user` in `system:masters` | Historical notes only; value never copied |
| registry | `host.docker.internal:5000` in the deployment path | Consumer recorded; trust/reachability UNVERIFIED |

The exact CA private-key exposure, active endpoint, current cluster state,
webhooks, aggregated APIs, ServiceAccount projections, PV inventory, and
Jenkins token lifecycle are **UNVERIFIED**. Do not infer them from this table.

## 2. Preconditions and go/no-go

1. Obtain written owner approval and schedule a maintenance window. Keep Jenkins,
   the registry, and deployment jobs stopped. Do not use this runbook as a
   reason to start them.
2. Work from a logged-in administrator shell with a private temporary directory.
   Do not paste certificate, key, token, kubeconfig, or secret contents into a
   terminal transcript. Never put them in this repository.
3. Confirm the three backup archives and separate host/profile backups with the
   recorded SHA-256 values. The earlier rehearsal did not prove full Minikube
   restoration. Treat any mismatch as **NO-GO**.
4. Verify free space on the recovery target and preserve the original archives.
   Require at least 30 GiB free on D: after reserving the archive and snapshot
   budget. The earlier observed C: space was constrained and is not a current
   guarantee.
5. Obtain a version-matched logical etcd snapshot from the approved recovery
   point, and verify it with the matching `etcdutl` before cutover. A copied
   `member/snap/db` file or gzip/hash comparison is not an etcd verification.
   Example shape, to be filled only after version verification:

   ```text
   etcdutl snapshot status <SNAPSHOT> --write-out=table
   etcdutl snapshot restore <SNAPSHOT> --data-dir=<ISOLATED-RESTORE-DIR>
   ```

   These commands are intentionally placeholders; do not guess the etcdutl
   version, endpoint, or data directory.
6. Confirm the backup includes the Minikube profile, `/etc/kubernetes`, node
   PKI, kubeconfigs, etcd WAL/database, application PV/PVC data, Jenkins data,
   and registry data. Confirm the archive has been rehearsed in an isolated VM.
   The existing device/FIFO and full-restore rehearsal is **UNVERIFIED**.
7. Inventory every CA-bearing consumer from backups: API clients, kubelet,
   controller-manager, scheduler, webhooks, aggregated APIs, ServiceAccount
   projected bundles/legacy Secrets, Jenkins, host kubeconfig, and registry
   clients. Stop at **NO-GO** if any consumer cannot be mapped.

## 3. Exact point of no return

The point of no return is the first write that makes the API server trust a new
client CA while removing the old CA from client authentication (or overwriting
the only restored copy of the old PKI). Before that point, abandon the change
and restore the untouched working directory. After that point, rollback is a
recovery operation and **re-enables the exposed certificate**; it must be
followed by a new rotation.

## 4. Prepare an offline new PKI

Perform this section on an isolated recovery host, not against the cluster. Use
the actual DNS names and IP SANs from the verified backup inventory; the example
names below are placeholders and must not be copied as production identities.

```bash
umask 077
export ROTATION_DIR=/secure/ca-rotation-NEW-YYYYMMDD
mkdir -p "$ROTATION_DIR"/{ca,front-proxy,etcd,client,kubelet}
openssl genrsa -out "$ROTATION_DIR/ca/ca.key" 4096
openssl req -x509 -new -nodes -key "$ROTATION_DIR/ca/ca.key" \
  -sha256 -days 3650 -out "$ROTATION_DIR/ca/ca.crt" \
  -subj '/CN=REPLACE-WITH-NEW-CLUSTER-CA'
openssl x509 -in "$ROTATION_DIR/ca/ca.crt" -noout -subject -issuer -fingerprint -sha256
```

Do not create a mixed old+new bundle for this installation's controller-manager:
the saved manifest uses the same CA path for `--client-ca-file` and
`--cluster-signing-cert-file`, and those flags require a single CA/signing
identity rather than a trust bundle. A mixed bundle can keep the exposed issuer
trusted while making newly signed credentials ambiguous or invalid. Use separate
single-issuer files and explicitly mapped trust bundles only where a consumer
supports them. Never delete or overwrite the old PKI; copy it to a protected,
verified rollback location first.

Generate each separate front-proxy and etcd root only if the inventory proves it
is part of the approved rotation. Do not rotate unrelated roots by assumption.
For every leaf, create a temporary OpenSSL config containing only verified SANs,
then issue the correct EKU and key usages. Required categories are apiserver
serving/client identities, each kubelet client/serving identity, front-proxy
client, etcd peer/server/client, and replacement admin/client identities.

## 5. Controlled installation sequence (approval required)

The commands below are the exact change points, with placeholders that must be
replaced from the inventory. They are listed for review only and were not run.

1. Quiesce Jenkins and registry and record their stopped state. Preserve their
   volumes. Save a signed manifest of the planned file checksums and an offline
   copy of the old PKI.
2. Stop the single-node Minikube control plane using the approved local
   maintenance method. Do not delete the profile, volumes, or data.
3. On the isolated node filesystem, copy old `/var/lib/minikube/certs` and
   `/etc/kubernetes` to the rollback directory. Install new files with the
   original owner, group, mode, and mount paths. Verify paths before each move.
4. Re-issue the API server serving certificate with all verified control-plane
   and node SANs; install its key/certificate at the saved API-server paths.
5. Re-issue kubelet client and serving certificates for every inventoried node,
   update kubelet kubeconfigs, and update any host-side Minikube copies that the
   verified bootstrap path consumes.
6. Re-issue front-proxy client/server material only if the front-proxy inventory
   requires it, and update every aggregated API trust bundle.
7. Re-issue etcd server, peer, and client certificates only if the etcd-root
   rotation was approved; update all peer/client paths together.
8. Create a new admin client certificate and kubeconfig embedding only the new
   API client CA. Create separate controller-manager and scheduler kubeconfigs.
   Replace the controller-manager signing configuration with a new single CA
   and matching key, using paths that are not a mixed bundle.
9. If service-account signing keys are rotated, install the new key pair and
   configure the verifier/signing key mapping consistently. Reconcile projected
   ServiceAccount CA bundles and legacy Secrets after the API is available.
10. Start components in dependency order: etcd; API server; controller-manager
    and scheduler; kubelet; then verified application workloads. At each step,
    check only sanitized process status and logs. Do not print certificate data.
11. Update the approved host kubeconfig to the new CA and admin identity. Verify
    the API server's serving chain with the new CA before any workload rollout.
12. Prove the old exposed leaf is rejected using a placeholder path only:

    ```bash
    kubectl --kubeconfig=<NEW-ADMIN-KUBECONFIG> \
      --server=https://<VERIFIED-API-ENDPOINT>:<PORT> \
      --certificate-authority=<NEW-CA> \
      --client-certificate=<PLACEHOLDER-OLD-LEAF-PATH> \
      --client-key=<PLACEHOLDER-OLD-KEY-PATH> get --raw=/version
    ```

    Expected result is a TLS client-authentication failure or HTTP 401. A 403,
    timeout, wrong endpoint, or server-only TLS failure is not proof. Capture
    only the sanitized error category and server-side authentication evidence.
    Never put the real exposed path, certificate, key, or kubeconfig in this doc.

## 6. Jenkins least-privilege replacement and acceptance

Use the reviewed namespaced `jenkins-image-rollout` Role from the recovery
artifact. It permits get/list/watch/patch only on the named Deployments and list
on ReplicaSets; it is not cluster-admin. Provision the namespace resources and
Secrets separately under an independently reviewed administrative path. Do not
grant Jenkins permission to apply arbitrary manifest directories.

Create a dedicated ServiceAccount and RoleBinding in `idea-validator`, then use
an approved, short-lived TokenRequest or equivalent renewable credential. Create
the Jenkins file credential through the Jenkins administrative UI/API without
printing its value. Record only credential name, expiry/renewal owner, and a
secret fingerprint if policy allows.

With the new identity, test the exact pipeline path: image push to the approved
registry route, Deployment image patch, rollout status, a deployment smoke test,
and `kubectl rollout undo deployment/<name> -n idea-validator`. Verify that a
forbidden namespace/resource operation is denied. Keep Jenkins and registry
stopped until the CA boundary and this least-privilege test are approved.

## 7. Rollback

1. Stop Jenkins, registry, jobs, and application rollout activity. Preserve
   sanitized logs and the failed change manifest.
2. Restore the pre-rotation PKI, kubeconfigs, manifests, and Minikube profile
   from the same verified recovery point; do not mix files from different points.
3. Restore etcd only if the recovery decision requires Kubernetes object state
   rollback, using the version-matched, verified snapshot and an isolated restore
   procedure. Reconcile PV/application data separately.
4. Restart components in the documented dependency order and verify the old
   baseline identity without exposing credential material.
5. Explicitly record: **rollback re-enables the exposed certificate because the
   old CA is trusted again**. Keep all automation isolated and immediately
   schedule/rehearse a second CA rotation. Rollback is not a security acceptance.

Estimated downtime: at least the single-node control-plane maintenance window,
plus component restart and smoke-test time. No reliable duration is claimed
until the isolated restore and exact file mapping are rehearsed. The existing
research has not verified full restore, etcd compatibility, device/FIFO handling,
or live Jenkins/registry behavior.
