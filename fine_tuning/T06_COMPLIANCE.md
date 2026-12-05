# T06 assignment compliance checklist

Sources: `PDF Project.pdf` (description), `PDF Project_Guide.pdf` (guide),
and `tasks/06-agents-and-ai.md` (task). Page numbers are PDF pages. Statuses
below are evidence-based and do not claim that implementation stubs work.

| Requirement | Source | Status / evidence |
|---|---|---|
| M3 Discover/Validate state machines, retries, timeout, budget pause, selective rerun and tracing | Task, Requirements M3; description p. 3 | Partial; end-to-end acceptance remains to be verified. |
| M8 debate, at most three rounds, evidence-backed gaps, discard defeated ideas | Task, M8 and Acceptance Criteria; description p. 3–4 | Partial; genuine debate and acceptance evidence remain to be verified. |
| M9 four lanes and six dimensions, versioned rubrics, evidence citations or abstention | Task, M9 and Required Tests; description p. 4 | Partial; rule scoring abstains, trained scorer integration absent. |
| One versioned rubric per dimension, 0–5 anchors and worked example per level | Guide p. 7 | Partial; proposed combined rubric exists, six separately versioned files and review needed. |
| At least 300 training examples, covering dimensions and score levels | Description p. 4; guide p. 4 §6.1; task M10t | Not met in usable labels. 300 scorer drafts exist, but evidence is thin and outputs abstain. |
| Hosted-model draft labels; at least 60 checked and corrected by humans | Guide p. 4 §6.1; task M10t | Not met. Pilot produced incomplete/invalid responses; no recorded human dataset reviews. |
| Split by idea; separate human-checked test, exclude verdict-tuning ideas | Guide p. 4 §6.1, §6.3 and p. 7 §10 | Partial. Splits exist and mechanical checks run; human test reviews and semantic isolation remain. |
| LoRA/QLoRA train 1B–3B open model, record settings, merge adapter | Description p. 4; guide p. 4 §6.2 | Not run. Requires reviewed data, authorized model download and training. |
| M10 container with /score, /health, /ready; validate, retry once, hosted fallback | Description p. 4; guide pp. 3–4; task M10 | Partial: local and opt-in hosted paths implemented and fixture-tested; real model, hosted integration, container and readiness unverified. |
| Compare base, fine-tuned, hosted on checked test: MAE, within one, JSON validity, real ID share, latency and cost per score; non-improvement example | Guide p. 4 §6.3; description p. 6; task deliverables | Not met. Evaluation scaffolding exists; no actual results. Cost per score and individual-ID share require verification. |
| M12 claim verification, injection defense, input rail and budget approval | Task M12 and Required Tests; description p. 4 | Partial; integrated acceptance evidence remains to be verified. |
| Submission report and required screenshots, decision records, AI-usage log, signed contribution table | Description p. 6; guide pp. 7–8 | Not complete; actual results and human signatures cannot be invented. |

The 300 **human-reviewed training examples** gate and a fixed 60-row test set
are local engineering policies, not explicit assignment requirements. The
assignment requires at least 300 training examples and at least 60 human checks,
plus hand-checked, idea-disjoint test examples. The guide says to use checked
examples for evaluation; review counts and test size must be reported honestly.
All network model calls, model downloads, training, commits and pushes require
the user's separate authorization. Pilot outputs are not human reviews.
