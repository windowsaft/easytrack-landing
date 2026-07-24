# EasyTrack landing — static site served by nginx.
# Build:  docker build -t easytrack-landing .
# Run:    docker run -d -p 8080:80 --name easytrack-landing easytrack-landing
# Prebuilt images are published to GHCR by .github/workflows/docker.yml.
FROM nginx:1.27-alpine

# Only the files the site actually needs (keeps the image tiny and clean).
COPY index.html   /usr/share/nginx/html/index.html
COPY favicon.ico  /usr/share/nginx/html/favicon.ico
COPY de/          /usr/share/nginx/html/de/
COPY assets/      /usr/share/nginx/html/assets/

# Server config (gzip, caching, security headers).
COPY nginx.conf   /etc/nginx/conf.d/default.conf

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -qO- http://localhost/ >/dev/null 2>&1 || exit 1
