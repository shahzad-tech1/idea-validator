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

## Validation

```bash
npm run lint
npm run typecheck
npm run test -- --run
npm run build
```

The UI does not fabricate Challenge or What-If results while those T04 routes
return `501`; it presents the unavailable state until downstream workflow tasks
provide real verdict data.
