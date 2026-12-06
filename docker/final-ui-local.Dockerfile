# Reuse the existing nginx runtime after building frontend/dist locally.
FROM scd-local-demo-frontend:latest
COPY frontend/dist /usr/share/nginx/html
