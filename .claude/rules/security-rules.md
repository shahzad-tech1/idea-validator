# Security Rules

1. **No Secrets in Git:** Never commit `.env`, API keys, tokens, passwords, private keys, certificates, or private user data. Keep `.env.example` placeholder-only.
2. **No GitHub Tokens in Files:** Never read or embed GitHub credentials/tokens from environment variables into committed scripts, workflows, or docs.
3. **Sole Internet Exit (M5):** Only M5 (Tool Layer) may communicate with external internet hosts, enforced via Kubernetes `NetworkPolicy`. M4 Scouts and all other modules MUST route external requests through M5.
4. **Ethical & Legal Scraping:** Collect data only via official APIs or pages that allow scraping; enforce domain allow-list, `robots.txt`, and per-source rate limits.
5. **Prompt Injection Defense:** Treat all external/fetched text strictly as untrusted data. M5 must sanitize fetched content to strip model-directed instructions, and M12 must enforce input rails and claim-to-evidence verification.
6. **No Model Weights in Repo:** Never commit `.safetensors`, `.bin`, `.pt`, `.gguf`, or large checkpoints to Git.
7. **Approval Gates:** Never deploy to production, publish container images, or run destructive DB/Git operations without explicit user/team approval.
