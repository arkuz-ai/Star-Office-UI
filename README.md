# 8bit Dashboard

An 8-bit office-style dashboard for prompt routing, worker customization, live telemetry, and inline log viewing.

## Features

- Manager-led prompt routing
- Customizable worker avatars
- Live model usage rail
- Inline result and event log panel
- Responsive office-themed layout

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload
```

Open:

- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/dashboard`

## Test

```bash
python3 -m pytest
```

## Notes

- The app uses an in-memory dashboard state for v1.
- Telemetry is designed around a merge layer for OpenAI and internal sources.
- The workspace is now a standalone git repository.

