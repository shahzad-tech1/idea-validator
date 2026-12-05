# Screenshot and visual-evidence checklist

No item below is claimed complete unless an actual capture is saved and linked
in the report. Historical S03/S04 captures remain labelled historical.

Capture the following and record timestamp, branch/commit and file path in the
caption:

- GPU availability: `nvidia-smi`.
- Training: recorded three epochs, 90 optimizer steps and run metadata.
- Loss plot: `provisional-training-loss.png` (already available).
- Adapter: directory listing plus hash from `ARTIFACT_MANIFEST.md`.
- Base/tuned evaluation: `base-1024-eval.json` and `tuned-1024-eval.json`.
- M10: actual HTTP 200 response in `endpoint-response.json`.
- Automated tests: terminal output from the final suite.
- GitHub: branch and pushed commit on `origin/feat/t06-reviewable-data`.
- Remaining assignment items: protected-branch/PR checks, CI green/failing runs,
  Jenkins green/failing runs, Kubernetes pods, rollout/rollback, NetworkPolicy,
  UI flows, trace/dashboard/drift, retrieval and tuning comparison.

Do not make a screenshot of a fixture, mocked response, or configuration and
caption it as live deployment evidence.
