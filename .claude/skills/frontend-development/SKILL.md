---
name: frontend-development
description: Build M1 Web UI supporting U1-U10 flows, runtime API URL configuration, streaming progress, verdict cards, and component tests.
---

# Frontend Development Skill

## Core Requirements (M1 UI)
- **Runtime API Config:** API base URL MUST be configurable at runtime (e.g., injected `window.__ENV__` / `/config.js` via Kubernetes ConfigMap), NOT hardcoded at build time.
- **User Flows (U1–U10):**
  - Auth & Profile editor (`skills`, `hours`, `team_size`, `compute`, `goal`)
  - Discover: niche/general query -> ranked idea list with verdict & short reason
  - Live Progress (U3): active agent name, tool calls, running spend
  - Budget Gate (U4): display cost & block/prompt Approve/Decline before deep search
  - Validate (U5): idea input + targeted clarifying questions only
  - Verdict Card (U6, U10): verdict badge, 4 gate statuses, 6 scores + evidence links, weights, confidence, `BORDERLINE` flip explanation, `INSUFFICIENT EVIDENCE` missing-data reason
  - Interactive Challenge (U8) & "What would make this GO?" v2 apply button (U7)
  - History & 6-dimension side-by-side comparison (U9)

## Checklist
- [ ] Runtime API URL override tested inside container
- [ ] Cache hit badge visible when cached verdict is served
- [ ] Component tests cover Verdict Card states (`GO`, `PIVOT`, `NO-GO`, `BORDERLINE`, `INSUFFICIENT EVIDENCE`)
