![CI](https://github.com/Xenon1359/mc_site/actions/workflows/ci.yml/badge.svg)

# mc_site — Docker Compose web stack

Learning project: static site + FastAPI + PostgreSQL behind Nginx and Caddy (HTTPS, local CA).

## Architecture
Browser → Caddy (TLS :2443) → Nginx (static + /api proxy) → FastAPI → PostgreSQL

## Features
- Healthchecks + `depends_on: service_healthy` startup ordering
- Nginx dynamic DNS resolution (survives api container recreation)
- Resource limits per service
- Internal-only API and DB (no published ports)
- CI: hadolint, full-stack smoke test, image publish to GHCR

## Quick start
cp .env.example .env   # fill in values
docker compose up -d --wait

## Lessons learned
- Resolved the issue with 8000 and 8080 port dismatch in Nginx and uvicorn. 
- Error 502 after --build solved with resolver 127.0.0.11 + proxy pass.
- After Caddy set up the site didn't open. The issue solved by adding "default sni" in Caddyfile's global block.

