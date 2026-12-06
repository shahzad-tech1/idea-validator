#!/usr/bin/env bash
# Create the registry's TLS certificate and login file OUTSIDE the repository.
#
#   bash ops/registry/setup_registry_auth.sh               # certificates + login (needs Docker)
#   bash ops/registry/setup_registry_auth.sh --certs-only  # certificates only (OpenSSL only)
#
# Environment:
#   REGISTRY_AUTH_DIR   output folder (default D:/SCD_Work/registry-auth)
#   REGISTRY_USER_NAME  login name (default jenkins-push)
#
# The password is generated here, written to registry-password.txt in the
# output folder and never printed. Existing files are never overwritten.
set -euo pipefail

# Git Bash would otherwise rewrite -subj '/CN=...' into a Windows path.
export MSYS_NO_PATHCONV=1

die() { echo "error: $*" >&2; exit 1; }

certs_only=false
case "${1:-}" in
  "") ;;
  --certs-only) certs_only=true ;;
  *) die "unknown option '$1' (use --certs-only or nothing)" ;;
esac

out="${REGISTRY_AUTH_DIR:-D:/SCD_Work/registry-auth}"
user="${REGISTRY_USER_NAME:-jenkins-push}"
[[ "$user" =~ ^[a-z][a-z0-9-]{2,31}$ ]] || die "REGISTRY_USER_NAME must be 3-32 lowercase letters, digits or '-'"
command -v openssl >/dev/null || die "openssl is required"

# On Git Bash, give native Windows tools (openssl) D:/... paths, not /d/... paths.
native_path() { if command -v cygpath >/dev/null; then cygpath -m "$1"; else printf '%s' "$1"; fi; }

repo_root="$(native_path "$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P)")"
created_dir=false
[[ -d "$out" ]] || { mkdir -p "$out"; created_dir=true; }
out_abs="$(native_path "$(cd "$out" && pwd -P)")"
case "$out_abs/" in
  "$repo_root"/*)
    [[ "$created_dir" == true ]] && rmdir "$out_abs"
    die "output folder $out_abs is inside the repository; choose a folder outside it" ;;
esac

for name in ca.crt ca.key registry.crt registry.key htpasswd registry-password.txt; do
  [[ ! -e "$out_abs/$name" ]] || die "$out_abs/$name already exists; move the old files away first"
done

umask 077
ext="$out_abs/registry.ext"
trap 'rm -f "$ext" "$out_abs/registry.csr" "$out_abs/ca.srl"' EXIT

openssl req -x509 -newkey rsa:3072 -nodes -days 365 -sha256 \
  -subj '/CN=idea-validator-registry-ca' \
  -addext 'basicConstraints=critical,CA:TRUE,pathlen:0' \
  -addext 'keyUsage=critical,keyCertSign,cRLSign' \
  -keyout "$out_abs/ca.key" -out "$out_abs/ca.crt" >/dev/null 2>&1 || die "could not create the CA"

openssl req -new -newkey rsa:3072 -nodes -sha256 -subj '/CN=host.docker.internal' \
  -keyout "$out_abs/registry.key" -out "$out_abs/registry.csr" >/dev/null 2>&1 || die "could not create the registry key"

cat > "$ext" <<'EXT'
basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature,keyEncipherment
extendedKeyUsage=serverAuth
subjectAltName=DNS:host.docker.internal,DNS:localhost,IP:127.0.0.1
EXT
openssl x509 -req -in "$out_abs/registry.csr" -CA "$out_abs/ca.crt" -CAkey "$out_abs/ca.key" \
  -CAcreateserial -days 365 -sha256 -extfile "$ext" -out "$out_abs/registry.crt" >/dev/null 2>&1 \
  || die "could not sign the registry certificate"
openssl verify -CAfile "$out_abs/ca.crt" "$out_abs/registry.crt" >/dev/null || die "certificate check failed"
echo "created: $out_abs/ca.crt, ca.key, registry.crt, registry.key"

if [[ "$certs_only" == true ]]; then
  echo "skipped login file (--certs-only)"
  exit 0
fi

command -v docker >/dev/null || die "docker is required for the login file (or use --certs-only)"
password="$(openssl rand -base64 33 | tr -d '/+=\n')"
# htpasswd -i reads the password from stdin, so it never appears in a process list.
printf '%s\n' "$password" | docker run --rm -i httpd:2.4 htpasswd -niB "$user" > "$out_abs/htpasswd" \
  || { rm -f "$out_abs/htpasswd"; die "could not create the login file"; }
printf '%s\n' "$password" > "$out_abs/registry-password.txt"
unset password
echo "created: $out_abs/htpasswd and registry-password.txt for user '$user' (password not shown)"
echo "next: follow ops/registry/README.md from step 3"
