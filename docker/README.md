# Docker layout

T10 provides one Dockerfile per deployable module and the canonical
`docker-compose.yml` at the repository root. Python images install only the
runtime requirements, copy source/config explicitly, expose `/health` and
`/ready`, and define container healthchecks. The frontend uses a multi-stage
Node build and an Nginx runtime config template.
