# Frontend design review

Branch: feat/frontend-design-upgrade, based on origin/dev at 84c349a.
Changes are local for review. Nothing has been committed or pushed.

## Preview

From PowerShell:

    cd D:\SCD_Work\frontend-design\frontend
    node scripts/preview.mjs

Open http://127.0.0.1:25373. Register a disposable account to inspect the
workspace. The preview persists its account, history, evidence and trace data
in SQLite files under D:/SCD_Work/tmp/frontend-design-preview. To reopen a
database created by an older preview, set PREVIEW_RUN_ID to the numeric suffix
of its app database before starting. Ctrl+C stops the preview processes.
It refuses occupied ports. Docker, Kubernetes, Jenkins and the registry are not
required. Approving scouting sends the research query to configured public
providers through M5 and stores returned evidence in the preview database.
Use "data visualization" for a KB-supported Discover example.

## Design

- Compact research workspace with neutral surfaces, emerald accents, native
  system typography, consistent spacing, borders, radii and focus states.
- Persistent light/dark theme, collapsible desktop navigation and mobile nav.
- Redesigned sign-in/registration, protected pending submission and accessible
  authentication errors.
- Workflow context, clearer forms, constrained activity timeline, source
  accordions, actual backend confidence meter and six-dimension score bars.
- Consistent history, comparison, version, profile and operational dashboard
  styles, plus profile and idea-list loading skeletons.
- CSS motion: 150 ms micro interactions, 240 ms components, 320 ms pages;
  short staggered entrances, sidebar transitions, tab/button feedback,
  skeleton pulse, loading spinner, evidence expansion, success/error entrances
  and score-bar entrances. Reduced motion disables animations and transitions.

No dependencies were added. Inline SVG icons and CSS cover the visual system.
No synthetic research, analytics, scores or progress were introduced. API
contracts, business rules and backend files are unchanged.

## Verification

- 40 existing frontend unit tests passed.
- 15 browser checks passed across desktop (1280), tablet (820), mobile (375).
- Checked registration/login, profile persistence, Discover, Validate
  clarification, comparison, What-If, Challenge, gateway restart persistence,
  budget decline, all major workspace routes including live AgenticOps.
- Visual checks cover light/dark, empty/error states, sidebar collapse,
  keyboard skip-link focus, horizontal overflow and reduced-motion CSS.
- Frontend lint, type checking, production build, and diff check passed.
- Production JS: 253.68 kB / 78.53 kB gzip; CSS: 18.29 kB / 4.75 kB gzip.

Screenshots and browser results: D:/SCD_Work/tmp/frontend-design/.
Before screenshots are retained from the earlier local acceptance run under
before/. After screenshots are under browser-results/ and include sign-in,
workspace, profile, library, AgenticOps, errors and dark theme. Raw browser
artifacts may contain disposable test account data; keep them out of Git.

## Scope and limits

The browser review uses real local HTTP services and the committed KB.
The live preview check also covers approved external scouting and verifies
that validation completes and appears in History and AgenticOps. With the
preview running, run `npx playwright test --config playwright.live-preview.config.ts`
to repeat this check. It creates a disposable account and depends on providers
returning results. Deployed acceptance and model accuracy remain unverified.
Keyboard, overflow and reduced-motion checks are targeted checks, not a full
screen-reader, WCAG or performance audit. Native HTML evidence accordions are
used instead of introducing a new modal/dropdown system with no product need.
No competitor analytics were added because the existing UI contract does not
provide a dedicated verified competitor dataset.
