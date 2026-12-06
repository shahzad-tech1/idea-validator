# Secure local registry

Status: **PREPARED, NOT STARTED** (2026-12-06). Nothing in this folder has been
run against Docker, Minikube or Jenkins.

The current registry at `host.docker.internal:5000` has no login and no TLS.
This folder replaces it with one that needs both, and keeps the existing
images by reusing the old data volume.

| File | Purpose |
|---|---|
| `setup_registry_auth.sh` | Makes the CA, TLS certificate, login file and password in a folder outside the repo |
| `docker-compose.registry.yml` | Runs `registry:2.8.3` with htpasswd login and TLS on the existing data volume |

Nothing secret is stored in Git. The script refuses to write inside the
repository and refuses to overwrite files it has already made.

## When to do this

Do it after the CA rotation is approved, while Jenkins is still stopped. The
registry must stay stopped until step 4.

## Steps

Run the commands from the repository root in Git Bash.

**1. Find the old registry and its data volume.** Write both names down.

```bash
docker ps -a --filter publish=5000 --format '{{.Names}}  {{.Image}}  {{.Status}}'
docker inspect -f '{{range .Mounts}}{{.Name}} -> {{.Destination}}{{println}}{{end}}' <old-registry-name>
```

The volume mounted at `/var/lib/registry` is `REGISTRY_DATA_VOLUME`. If the
old registry uses a host folder instead of a named volume, stop here: this
compose file expects a named volume.

**2. Make the certificates and login.** Docker must be running for the login file.

```bash
bash ops/registry/setup_registry_auth.sh
```

This writes `ca.crt`, `ca.key`, `registry.crt`, `registry.key`, `htpasswd`
and `registry-password.txt` to `D:/SCD_Work/registry-auth`. The password is
not printed. Keep `ca.key` and `registry-password.txt` private; they are
needed to renew the certificate and to give Jenkins the login.

**3. Make Docker Desktop trust the CA.** In PowerShell:

```powershell
Import-Certificate -FilePath D:\SCD_Work\registry-auth\ca.crt -CertStoreLocation Cert:\CurrentUser\Root
```

Then restart Docker Desktop. Docker Desktop on Windows reads trusted roots
from the Windows certificate store. Check that it worked in step 5.

**4. Swap the registries.** Stop the old one but do not remove it, so it can
be started again if something goes wrong.

```bash
docker stop <old-registry-name>
export REGISTRY_AUTH_DIR=D:/SCD_Work/registry-auth
export REGISTRY_DATA_VOLUME=<volume-from-step-1>
docker compose -f ops/registry/docker-compose.registry.yml up -d
```

**5. Check it.** All five must behave as described.

```bash
curl -s -o /dev/null -w '%{http_code}\n' --cacert D:/SCD_Work/registry-auth/ca.crt https://localhost:5000/v2/
# 401: login is required
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/v2/
# 000 or 400: plain HTTP is refused
docker login localhost:5000 --username jenkins-push --password-stdin < D:/SCD_Work/registry-auth/registry-password.txt
curl -s --cacert D:/SCD_Work/registry-auth/ca.crt -u "jenkins-push:$(cat D:/SCD_Work/registry-auth/registry-password.txt)" https://localhost:5000/v2/_catalog
# lists the images from the old registry
docker pull localhost:5000/<one-image-from-the-catalog>:<tag>
docker logout localhost:5000
```

**6. Give Jenkins the login.** In Jenkins, add a "Username with password"
credential with the ID `idea-validator-registry`, user `jenkins-push` and the
password from `registry-password.txt`. The Jenkinsfile already uses this ID.
Set `IMAGE_REGISTRY=host.docker.internal:5000` for the job.

**7. Let Kubernetes pull with the login.** The manifests have no
`imagePullSecrets`, so add one to the namespace's default ServiceAccount. Run
this with the new, rotated credentials only:

```bash
kubectl -n idea-validator create secret docker-registry idea-validator-registry \
  --docker-server=host.docker.internal:5000 --docker-username=jenkins-push \
  --docker-password="$(cat D:/SCD_Work/registry-auth/registry-password.txt)"
kubectl -n idea-validator patch serviceaccount default \
  -p '{"imagePullSecrets":[{"name":"idea-validator-registry"}]}'
```

**8. Make the Minikube node trust the CA.** The node pulls images itself, so it
also needs `ca.crt`. Follow the CA trust step in the Minikube documentation for
the installed version. If the node cannot reach a registry bound to
`127.0.0.1`, set `REGISTRY_BIND_ADDRESS=0.0.0.0` and make sure the Windows
firewall blocks port 5000 from other machines. Not yet verified.

## Going back

```bash
docker compose -f ops/registry/docker-compose.registry.yml down
docker start <old-registry-name>
```

`down` does not delete the data volume, because it is marked external. Going
back re-opens the registry without a login, so treat it as temporary.

## Not verified yet

- creating the login file (step 2 needs Docker);
- Docker Desktop trusting the CA from the Windows store (step 3);
- the old registry's data volume name and image format (step 1);
- Minikube node trust and reachability of `host.docker.internal:5000` (step 8);
- a Jenkins push with the new credential.

`setup_registry_auth.sh --certs-only` was run on 2026-12-06 in a temporary
folder: the certificate verified against its CA and has the names
`host.docker.internal`, `localhost` and `127.0.0.1`. Re-running refused to
overwrite, and an output folder inside the repo was refused.
