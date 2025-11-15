# FastAPI URL Shortener


This is a simple URL shortener microservice using FastAPI.


Components:
- `POST /shorten` — create a short URL (optionally custom alias)
- `GET /{alias}` — redirect to original URL (302) and increment click count
- `GET /info/{alias}` — get metadata (long_url, created_at, clicks)


Run locally (recommended):


1. Create virtualenv and install deps:


```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt