# Offline CA rotation test: 2026-12-06

Script: `ops/security/ca-rotation/offline_ca_test.sh`
Run at: 2026-12-06T17:07:04Z, from branch `test/ca-offline-rotation` (based on `dev` at `84c349a`)
Environment: Windows 11, Git Bash (GNU bash 5.3.15), OpenSSL 3.5.7

## Result

```
$ bash ops/security/ca-rotation/offline_ca_test.sh
PASS: old leaf validates with old CA and fails with new CA
PASS: no cluster tools or network path used
exit=0
```

## What the test shows

The script creates a throwaway "old" CA and signs a leaf certificate with it,
then creates a separate "new" CA. The leaf validates against the old CA and is
rejected by the new one. This is the property the real rotation depends on:
once the cluster trusts only the new CA, the exposed client certificate stops
working.

All files are made in a temporary folder under `D:/SCD_Work/tmp` and deleted
when the script exits. It does not call kubectl, minikube, docker or the
network.

## What it does not show

- It does not touch the real Minikube PKI. The exposed certificate is still valid.
- It does not show that the API server, kubelet or Jenkins accept the new CA.
- The rotation itself is still **NOT APPROVED** and **NOT EXECUTED**. See
  `ops/security/ca-rotation/APPROVAL_REQUEST.md`.

## Fix made before this run

The first run on Windows exited with code 1 and no message. Git Bash rewrote
`-subj '/CN=offline-old-ca'` into a Windows file path, so the first `openssl`
call failed and `set -e` stopped the script. The script now sets
`MSYS_NO_PATHCONV=1`, which Linux and macOS ignore. The same script, unchanged
otherwise, then passed as shown above.
