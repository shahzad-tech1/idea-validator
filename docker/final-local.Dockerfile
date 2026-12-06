# Reuse the verified local runtime; no dependency or model downloads.
FROM idea-validator-retrieval:local
COPY services /app/services
