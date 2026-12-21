# DeliveryNDRRescue
Dellivery NDR Rescue: save failed deliveries on WhatsApp.

## Setup (Python 3.12)
    py -3.12 -m venv .venv
    .venv\Scripts\activate
    pip install -r backend/requirements.txt
    cd backend
    python -m pytest
    uvicorn app.main:app --reload

Copy `.env.example` to `.env` for keys. Without `DATABASE_URL` the app uses local SQLite.

## Status
Done: TMS client, database tables, app skeleton, discovery note.
Not yet: agent, eval endpoints, web chat, ops console, live deploy.

## AI usage log
- Day 1: Claude wrote the TMS client, schema, tests, deploy files and discovery draft.
