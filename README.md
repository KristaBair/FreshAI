# Fresh — AI Recipe Generator

A web app that turns whatever ingredients you have on hand into complete, ready-to-cook
recipes using OpenAI's GPT-4. Enter your ingredients, any dietary restrictions, and how
many people you're cooking for — and get back a set of recipes with full ingredient lists
and step-by-step instructions.

![AI Powered · GPT-4](https://img.shields.io/badge/AI%20Powered-GPT--4-5eead4)

## Features

- **Ingredient-based recipe generation** — describe what's in your kitchen and get 3–5 tailored recipes.
- **Dietary awareness** — specify restrictions like gluten-free, vegan, or dairy-free.
- **Serving size control** — scale recipes for 1 to 20 people.
- **Clean, responsive UI** — a single-page interface that renders each recipe as a card.
- **Graceful error handling** — clear messages for empty input or upstream failures.

## Tech Stack

- **Backend:** Python · Flask
- **AI:** OpenAI Chat Completions API (GPT-4)
- **Frontend:** Vanilla HTML/CSS/JavaScript (no build step)
- **Server:** Gunicorn
- **Hosting:** Replit Autoscale Deployment

## Project Structure

```
.
├── app.py                 # Flask server: routes for the page and the /generate API
├── fresh.py               # generate_recipes() — builds the prompt and calls OpenAI
├── templates/
│   └── index.html         # Single-page frontend (form + recipe rendering)
├── main.py                # Original command-line version (kept for reference)
├── AI_Agent/              # Earlier experimental scripts
├── pyproject.toml         # Project dependencies
└── requirements.txt       # Dependency list
```

## How It Works

1. The user fills in ingredients, dietary restrictions, and number of people on the page.
2. The frontend sends a `POST` request to `/generate` with that data as JSON.
3. `generate_recipes()` builds a prompt and asks GPT-4 to return recipes as structured JSON.
4. The recipes are returned to the browser and rendered as cards.

## API

### `POST /generate`

**Request body (JSON):**

```json
{
  "ingredients": "tomatoes, basil, pasta",
  "dietary": "gluten-free",
  "num_people": 2
}
```

**Response (JSON):**

```json
{
  "recipes": [
    {
      "title": "Gluten-Free Tomato Basil Pasta",
      "ingredients": ["1 cup gluten-free pasta", "2 ripe tomatoes", "..."],
      "instructions": ["Boil the pasta...", "Heat the olive oil...", "..."]
    }
  ]
}
```

## Setup

### Prerequisites

- Python 3.11+
- An OpenAI API key

### Configuration

The app reads the OpenAI API key from an environment variable named `OPENAI_API_KEY_V2`:

```bash
export OPENAI_API_KEY_V2="sk-..."
```

> **Note:** On Replit, this secret must be set in **both** the development environment
> and the deployment (production) environment, since the two secret stores are separate.

### Running locally

```bash
gunicorn --bind 0.0.0.0:5000 --reuse-port app:app
```

Then open `http://localhost:5000`.

## Deployment

This project is configured as a Replit **Autoscale** deployment running:

```
gunicorn --bind=0.0.0.0:5000 --reuse-port app:app
```

Click **Publish** in Replit to deploy. The app will be available at a `.replit.app` URL.

---

Built as a portfolio project.
