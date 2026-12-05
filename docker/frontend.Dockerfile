FROM node:20-alpine AS build
RUN apk upgrade --no-cache
WORKDIR /src
COPY frontend/package*.json ./
RUN npm ci
COPY frontend ./
RUN npm run build

FROM nginx:1.27-alpine
RUN apk upgrade --no-cache
COPY docker/frontend-nginx.conf /etc/nginx/conf.d/default.conf
COPY docker/frontend-runtime-config.sh /docker-entrypoint.d/40-runtime-config.sh
RUN chmod +x /docker-entrypoint.d/40-runtime-config.sh
COPY --from=build /src/dist /usr/share/nginx/html
RUN cp /usr/share/nginx/html/config.js /usr/share/nginx/html/config.js.template
EXPOSE 80
HEALTHCHECK --interval=10s --timeout=3s --retries=5 CMD wget -q -O /dev/null http://127.0.0.1/health
