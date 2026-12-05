# Browser audit and remaining limitations

The Playwright configuration starts isolated local gateway, orchestrator, KB,
generator, scorer and verdict services with a unique SQLite database. The
real-service browser journey covered Discover, Validate, verdict, comparison,
What-If and Challenge on desktop and mobile. A separate browser test stopped and
restarted its gateway against the same SQLite file and reopened version 2.
Each of these four cases reported `ok` on 2026-12-04, but Playwright hung during
Windows web-server teardown and was interrupted; there was no clean final exit.
Do not treat these runs as a clean CI pass. Failed earlier assertions retained
screenshots and traces in `frontend/test-results/`.

Windows teardown needs further diagnosis using `DEBUG=pw:webserver` and explicit
process tracking. The installed runner uses forced process-tree termination on
Windows; the specific cause of the hang has not been established. Any replacement
harness must continue to refuse existing ports and use isolated test databases.

Run progress and events remain in gateway process memory. Restarting the gateway
loses those records, even though saved accounts, ideas and versions persist.
Individual token revocation and expiry are not implemented; signing-secret
rotation invalidates all sessions. AgenticOps requires operator authorization
before its global metrics can be exposed through the gateway. See the deployment
and API guides for configuration and access limitations.
