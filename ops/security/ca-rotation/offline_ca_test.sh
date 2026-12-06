#!/usr/bin/env bash
set -euo pipefail

# Git Bash on Windows rewrites arguments that start with "/" into Windows paths,
# which turns -subj '/CN=...' into a file path and makes openssl fail silently.
# The variable is ignored on Linux and macOS.
export MSYS_NO_PATHCONV=1

# Offline-only test. It never invokes kubectl, minikube, docker, or a network.
tmp_root="${ROTATION_TMP_ROOT:-D:/SCD_Work/tmp}"
work="$(mktemp -d "${tmp_root%/}/ca-rotation.XXXXXX")"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/old" "$work/new"
umask 077

openssl req -x509 -newkey rsa:2048 -nodes -days 1 \
  -subj '/CN=offline-old-ca' -keyout "$work/old/ca.key" -out "$work/old/ca.crt" >/dev/null 2>&1
openssl req -newkey rsa:2048 -nodes -subj '/CN=old-leaf' \
  -keyout "$work/old/leaf.key" -out "$work/old/leaf.csr" >/dev/null 2>&1
openssl x509 -req -in "$work/old/leaf.csr" -CA "$work/old/ca.crt" \
  -CAkey "$work/old/ca.key" -CAcreateserial -days 1 -out "$work/old/leaf.crt" >/dev/null 2>&1
openssl req -x509 -newkey rsa:2048 -nodes -days 1 \
  -subj '/CN=offline-new-ca' -keyout "$work/new/ca.key" -out "$work/new/ca.crt" >/dev/null 2>&1

if openssl verify -CAfile "$work/new/ca.crt" "$work/old/leaf.crt" >/dev/null 2>&1; then
  echo 'FAIL: old leaf validated against new CA'
  exit 1
fi
openssl verify -CAfile "$work/old/ca.crt" "$work/old/leaf.crt" >/dev/null
echo 'PASS: old leaf validates with old CA and fails with new CA'
echo 'PASS: no cluster tools or network path used'
