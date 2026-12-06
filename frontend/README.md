# M1 Web UI

## Local development

```bash
npm ci
npm run dev
```

The browser loads `/config.js` before the application bundle. Set
`window.__APP_CONFIG__.M1_API_BASE_URL` there to point at the M1 gateway; the
same build can therefore be promoted between environments without rebuilding.
An empty value uses the current origin.

For Vite development, the unexpanded container placeholder also uses the current
origin. Vite proxies API paths to `http://127.0.0.1:8000` by default. Start the
gateway separately and set `VITE_GATEWAY_URL` before `npm run dev` to use a
different gateway, for example `http://127.0.0.1:18765` for an isolated instance.

## Validation

```bash
npm run lint
npm run typecheck
npm run test -- --run
npm run build
```

Challenge and What-If versions are evaluated by the verdict service and saved
through the gateway. Challenge objections must be exact excerpts of the selected
saved evidence; the form can insert an excerpt for the user to review.
