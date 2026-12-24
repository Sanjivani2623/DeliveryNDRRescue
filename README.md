# DeliveryNDRRescue
Dellivery NDR Rescue: an agent that rescues failed deliveries over a WhatsApp-style chat and writes outcomes back to the TMS.

- Customer chat: https://dellivery-ndr-rescue-qmvg.onrender.com
- Ops console: https://dellivery-ndr-rescue-qmvg.onrender.com/#ops
- Health: https://dellivery-ndr-rescue-qmvg.onrender.com/health

See [ARCHITECTURE.md](ARCHITECTURE.md) and [docs/discovery.md](docs/discovery.md).

## Setup (Python 3.12, Node 22 or later)
    py -3.12 -m venv .venv
    .venv\Scripts\activate
    pip install -r backend/requirements.txt
    copy .env.example .env        # then fill in the values
    cd frontend
    npm ci
    npm run build                 # writes backend/static
    cd ..\backend
    python -m pytest
    uvicorn app.main:app --reload

Open http://localhost:8000. Without `DATABASE_URL` the app uses local SQLite.

| Variable | Purpose |
|---|---|
| `TMS_API_KEY`, `TMS_BASE_URL` | TMS sandbox tenant the app polls and writes to |
| `OPS_PASSWORD` | Ops console login. Without it the console is closed |
| `GEMINI_API_KEY_1..3`, `GEMINI_MODEL` | Intent parsing; rules are used if unset |
| `EVAL_HOOKS_ENABLED` | `true` turns on the `/api/eval` test hooks |
| `DATABASE_URL` | Postgres in production |
| `POLL_SECONDS`, `REMINDER_MINUTES` | Optional, default 300 and 120 |

## Test logins
- Customer chat: no login. Pick a failure reason and language, then "Start test order".
- Ops console: password only. It is the `OPS_PASSWORD` value of the deployment and is shared with reviewers privately, not stored in this repo.

To try takeover: start a test order, open the console, open that AWB, press "Take over", reply, and watch the reply arrive in the chat.

## Feature status
| Item | Status |
|---|---|
| M1 Discovery note | Done |
| M2 TMS client: retries, rate limit, pagination, idempotent writes | Done |
| M3 Conversation agent: 5 reasons, English, Hinglish, Hindi, Tamil, one reminder, abuse | Done |
| M4 Write-back and timeline | Done |
| M5 Console: list, filters, conversation, takeover, metrics | Built and unit tested; not yet verified on the live link |
| M6 PII masking, no promises, STOP opt-out | Done |
| Eval hooks and eval harness | Done |
| Cost per rescued shipment | Built (projection, assumptions on screen); not yet verified on the live link |
| Per-brand config, voice calls | Not built |

Known limits
- The first message goes out within 30 minutes for new NDRs, not for the seeded backlog of 2,000, because of the TMS limit of 30 requests a minute.
- Eval accuracy on the 300 samples: rules only 300/300, on samples the fixes were tuned on. With Gemini 299/300, measured before the last fix, with 156 failed Gemini attempts.
- The console shows the server's own TMS tenant only. Eval runs with other keys are not listed.
- "Rescued" means a delivery-saving outcome was written to the TMS, not that the parcel was delivered.
- A customer who says STOP while the desk has the chat is opted out without an automatic reply.

## Run the eval harness
    cd backend
    python eval/run.py

## AI usage log
- Day 1: Claude wrote the TMS client, schema, tests, deploy files and discovery draft.
- Day 2: AI wrote the agent, NLU, templates, endpoints, web chat and tests; ran the sandbox end-to-end script.
- Day 3: AI added Hindi and Tamil, reminders, polling, webhook and the eval harness, then fixed backlog blocking and idle sleep.
- Day 4: Claude built the ops login, list, conversation view, takeover, metrics, cost figure and docs, and looked up the prices used.
