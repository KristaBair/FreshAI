# Fresh — AI Recipe Generator

A small web app that generates recipes from a list of ingredients using OpenAI's
GPT-4. Built as a portfolio/resume project.

## Overview

- **Backend:** Flask (`app.py`) exposing `GET /` (the page) and `POST /generate`
  (JSON API that returns recipes).
- **Recipe logic:** `fresh.py` — `generate_recipes(num_people, ingredients, dietary)`
  calls the OpenAI Chat Completions API and returns a list of recipe dicts.
- **Frontend:** `templates/index.html` — a single-page form that posts to `/generate`
  and renders the returned recipes.
- **`main.py`** — original command-line version, kept for reference.
- **`AI_Agent/`** — earlier experimental scripts.

## Running locally

The "Start application" workflow runs:
`gunicorn --bind 0.0.0.0:5000 --reuse-port app:app` (served on port 5000).

## Deployment

- Target: **autoscale** (stateless web app).
- Run command: `gunicorn --bind=0.0.0.0:5000 --reuse-port app:app`.

## Secrets / configuration

- `OPENAI_API_KEY_V2` — the OpenAI API key used by `fresh.py` and `AI_Agent/freshai.py`.
  This secret must exist in BOTH the development environment AND the deployment
  (production) environment, since Replit keeps those secret stores separate.

## User preferences

- (none recorded yet)
