FROM nginx:alpine

ARG CHARTJS_VERSION=4.4.1

RUN apk add --no-cache curl \
    && mkdir -p /usr/share/nginx/html/vendor \
    && curl -fsSL "https://cdn.jsdelivr.net/npm/chart.js@${CHARTJS_VERSION}/dist/chart.umd.min.js" \
       -o /usr/share/nginx/html/vendor/chart.umd.min.js

COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf.template /etc/nginx/templates/default.conf.template

ENV OPENEMS_WS_UPSTREAM=openems-edge:8075

EXPOSE 80
