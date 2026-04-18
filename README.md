# Event Intelligence Engine

This project is a monorepo for turning event posters into structured event data.

Right now it includes:

- a Python API built with FastAPI
- a web frontend built with Next.js
- a mocked end-to-end flow so you can run the app locally even before real Supabase, OCR, or Spotify credentials are set up

## What the app does

The current version is a working vertical slice.

You upload a poster in the web app, the API accepts the file, runs a mocked OCR and artist-analysis pipeline, and returns a draft event summary with artist confidence scores. The data flow is real, but the external integrations are still mocked by default.

## Tech Stack

- API: FastAPI, Pydantic, pytest, Ruff, Black, mypy
- Web: Next.js App Router, React Query, Vitest, React Testing Library, Playwright
- Backend platform: Hosted Supabase when configured
- Local fallback: file-based storage and in-memory persistence for local development

## Project Structure

```text
event-intelligence-engine/
  apps/
    api/
    web/
  data/
  scripts/
```

## Before You Start

You need:

- Python 3.11+
- Node.js 20+
- npm

You do not need Supabase credentials just to get the app running locally. If you do not provide them, the API falls back to local storage and mocked integration behavior.

## Environment Setup

Copy the example env file:

```bash
cp .env.example .env
```

You can leave the Supabase values blank to start with. The app is set up to run locally without them.

## How To Run The App

There are two ways to run it.

### Option 1: Run each app manually

This is the clearest way to understand what is happening.

#### Step 1: Start the API

Open a terminal in the repo root and run:

```bash
cd apps/api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

What this does:

- creates a Python virtual environment
- installs the backend dependencies
- starts the API on `http://localhost:8000`

You can check it is running by opening:

`http://localhost:8000/health`

#### Step 2: Start the web app

Open a second terminal in the repo root and run:

```bash
cd apps/web
npm install
npm run dev
```

What this does:

- installs the frontend dependencies
- starts the Next.js app on `http://localhost:3000`

#### Step 3: Use the app

Open:

`http://localhost:3000`

Then:

1. go to the upload flow
2. choose an image file
3. submit the upload
4. view the generated event details page

Even if Supabase is not configured, this flow still works using the local mocked setup.

### Option 2: Run with Docker Compose

If you prefer to boot both services together:

```bash
docker-compose up --build
```

This starts:

- the API on port `8000`
- the web app on port `3000`

Then open:

`http://localhost:3000`

## What To Expect When Running Locally

The current local behavior is intentionally simple:

- uploaded files are stored locally unless Supabase is configured
- OCR output is mocked and deterministic
- artist resolution is mocked
- Spotify enrichment is mocked
- event records are stored in memory for the running session

That means the app is good for development and UI/API wiring right now, but not yet for production data behavior.

## Running Tests And Checks

### Backend

```bash
cd apps/api
source .venv/bin/activate
pytest
ruff check .
black --check .
mypy .
```

### Frontend

```bash
cd apps/web
npm run lint
npm run format:check
npm run test
npm run test:e2e
```

## Useful Files

- API entrypoint: [apps/api/app/main.py](./apps/api/app/main.py)
- Web entrypoint: [apps/web/src/app/page.tsx](./apps/web/src/app/page.tsx)
- Upload page: [apps/web/src/app/upload/page.tsx](./apps/web/src/app/upload/page.tsx)
- Root environment template: [.env.example](./.env.example)

## Current Limitations

- Supabase is optional but not fully implemented as the live default yet
- OCR is mocked
- Spotify integration is mocked
- artist resolution is mocked
- event persistence is in-memory unless you replace the repository implementation
