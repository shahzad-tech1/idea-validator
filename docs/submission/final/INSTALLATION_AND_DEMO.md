# Installation and demonstration

## Scope and security

Use the protected `dev` branch for integrated work or the continuation branch
`feat/final-submission-verification` while review is pending. The default
deployment target remains Kubernetes, but secure cluster acceptance is blocked.
Do not reuse the exposed kubeconfig, start Jenkins, or invoke CA rotation from
these demonstration instructions. Do not include `.env`, model weights or
backups in the submitted package.

## Local application

The existing local machine has the original images, model artifacts and volumes.
The continuation reused these without reinstalling or deleting volumes. For a
fresh clone, install the documented Python/frontend dependencies and build the
original per-service Dockerfiles; the local overlay assumes those base images.

From the continuation worktree:

```powershell
python -m pip install -r requirements.txt -r requirements-quality.txt
python -m pytest -q tests
cd frontend
npm ci
npm test -- --run
npm run lint
npm run typecheck
npm run build
cd ..
docker build -f docker/m6-knowledge-base.Dockerfile -t scd-local-demo-m6-knowledge-base:latest .
docker build -f docker/retrieval-local.Dockerfile -t idea-validator-retrieval:local .
docker build -f docker/final-local.Dockerfile -t idea-validator-final:local .
docker build -f docker/frontend.Dockerfile -t scd-local-demo-frontend:latest .
docker build -f docker/final-ui-local.Dockerfile -t idea-validator-final-ui:local .
```

Provision the exact existing MiniLM model/tokenizer using the checksums in
`docs/reports/retrieval/LIVE_RETRIEVAL.md`; set `RETRIEVAL_MODEL_PATH` to their
directory. Do not redownload weights that already exist. Set API_TOKEN_SECRET
locally without printing it, then use:

```powershell
docker compose -p scd-local-demo -f docker-compose.yml -f docker-compose.demo-loopback.yml -f docker-compose.retrieval.yml -f docker-compose.final-local.yml up -d
```

Open `http://127.0.0.1:3001` and gateway docs at
`http://127.0.0.1:18000/docs`. Register a demonstration account, save its profile,
then Discover `python pandas dataframe merge`. The captured run returned real
Stack Overflow and HN citations. Source availability and result rankings change;
do not substitute expected citations for actual results. Validate a password
manager idea and inspect the six dimensions and insufficient-evidence reason.
Open History and AgenticOps. Missing evaluations and timing are labelled.

The original Compose topology has other service dependencies; a fresh machine
must build those original module images too. The small local Dockerfiles are
reuse overlays, not self-contained release images.

## Optional preserved GPU adapter verification

The successful run used the existing Windows `.venv-t06-gpu`, local Qwen2.5-1.5B
base weights and preserved provisional adapter. Set M10_MODEL_PATH,
M10_ADAPTER_PATH, M10_DEVICE=cuda, M10_MAX_NEW_TOKENS=1024,
HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1. Use the GPU environment's Python:

```powershell
python scripts/serve_existing_gpu_model.py
```

The server binds exclusively to 127.0.0.1:18110. `verify_local_model.py` performs
a real request and saves its response. Do not treat `/ready` alone as proof of
successful model loading. The optional `docker-compose.model-verification.yml`
routes the gateway/M3 through this host endpoint with a 120-second model timeout
and 130-second gateway stream read timeout. The preserved actual website run
completed; long multi-candidate Discover runs may still exceed overall limits.
Stop this temporary server after verification and restore the normal overlay.

## Report reproduction

Install `requirements-report.txt`; Microsoft Word is required by the supplied
PowerShell PDF renderer. Build the DOCX, render it and inspect actual pages:

```powershell
python scripts/build_final_report.py
powershell -NoProfile -File scripts/render_final_report.ps1
python scripts/inspect_report_pages.py
```

Screenshot capture scripts open the real website/GitHub in Chromium. They do not
mock responses or replace page content. Native terminal capture is optional and
was unavailable in this session. `render-inspection` contains document QA pages,
not assignment screenshot evidence.

## Human handover

Both students must review the continuation PR, reconcile contributions and hours,
and sign their own contribution table. Fine-tuning still needs genuine training
reviews and numeric targets. The six-domain frozen retrieval review has an
unresolved item and was assisted, not blinded. The new live six-domain results
are unlabelled and must not inherit old labels.
