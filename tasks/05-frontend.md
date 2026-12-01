# Task 05: Frontend Web UI (M1)

- **Status:** `NOT STARTED`
- **Schedule:** Day 2
- **Assigned Student:** Shahzad Ahmad (`24i-3090`)
- **Responsible Agent:** `frontend-developer`
- **Dependencies:** `T02`, `T04` (API contracts)

## Objective
Build the M1 Web UI supporting all user capabilities U1–U10 with runtime-configurable API URL, live agent progress visualization, verdict cards, and component tests.

## Requirements
- API address configurable at **runtime** (not hardcoded at build time).
- U1: Auth & editable profile (`skills`, `hours`, `team_size`, `compute`, `goal`).
- U2 & U5: Discover & Validate interactive workflows (targeted clarifying questions only).
- U3 & U4: Live agent progress stream (agent name, tool calls, spend) + Approve/Decline over-budget deep search prompt.
- U6 & U10: Verdict card displaying verdict, 4 gates, 6 dimension scores with evidence links, weights, confidence, `BORDERLINE` sensitivity explanation, and `INSUFFICIENT EVIDENCE` missing-data details.
- U7, U8, U9: "What would make this GO?" v2 creation, "Challenge" claim button, and past ideas/versions + 6-dimension comparison view.

## Implementation Checklist
- [ ] Set up frontend app with runtime `/config.js` / env injection for API URL.
- [ ] Implement Login/Signup & Profile pages (U1).
- [ ] Implement Discover & Validate chat/intake + live progress & budget approval modal (U2–U5).
- [ ] Implement Verdict Card, Challenge action, What-If v2 flow, and History/Compare view (U6–U10).
- [ ] Write component tests for critical UI components.

## Acceptance Criteria
- Changing `M1_API_BASE_URL` at container startup updates API target without rebuilding the frontend image.
- All 6 verdict states/flags (`GO`, `PIVOT`, `NO-GO`, `INSUFFICIENT EVIDENCE`, `BORDERLINE`, cache-hit badge) render accurately.

## Required Tests
- Frontend component tests for Profile form, Live Progress/Budget modal, Verdict Card, and 6-dimension Comparison view.

## Expected Deliverables
- M1 Frontend application & component test suite
- Screenshots of UI flows (for T14 submission evidence)
