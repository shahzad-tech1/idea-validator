#!/bin/sh
set -eu
config=/usr/share/nginx/html/config.js
template=/usr/share/nginx/html/config.js.template
if [ -f "$template" ]; then
  sed "s|__M1_API_BASE_URL__|${M1_API_BASE_URL:-}|g" "$template" > "$config"
fi
