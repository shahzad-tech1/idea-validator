# CI/CD checks

`ci.yml` runs on pull requests targeting `dev` or `main`, and again on pushes to
those branches after merge. Required checks are intentionally fail-closed:
missing retrieval, Docker, or Kubernetes artifacts are failures, not skips.

The stable status-check names to require in GitHub branch protection are:

- `CI / secret-scan`
- `CI / lint`
- `CI / typecheck`
- `CI / unit-tests`
- `CI / contract-tests`
- `CI / retrieval-quality`
- `CI / docker-build-scan`
- `CI / manifest-validation`

The frontend check is conditional until a frontend is committed and should not
be used as a required protection check before then.

Jenkins is the deployment controller. The Jenkins multibranch webhook must
trigger the post-merge pipeline on `dev`/`main`.
