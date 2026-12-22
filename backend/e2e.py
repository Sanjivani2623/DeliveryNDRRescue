"""End to end over HTTP against the real TMS sandbox. Usage: python e2e.py <base_url> (reads ../.env)."""
import sys

import httpx

from app.config import load_env
import os

load_env()
base = sys.argv[1]
key = os.environ["TMS_API_KEY"]
tms = httpx.Client(base_url=os.environ["TMS_BASE_URL"], headers={"Authorization": f"Bearer {key}"}, timeout=30)
app = httpx.Client(base_url=base, timeout=120)


def call(client, method, path, **kw):
    for _ in range(5):
        r = client.request(method, path, **kw)
        if r.status_code < 500:
            break
    r.raise_for_status()
    return r.json()


CASES = [
    ("CUSTOMER_NOT_REACHABLE", "en", ["Sorry I missed the call. Please come tomorrow evening.", "Yes, correct"]),
    ("FUTURE_DELIVERY_REQUESTED", "hinglish", ["Sorry phone band tha. parso shaam ko bhej do", "Haan sahi hai"]),
    ("ADDRESS_ISSUE", "hinglish", ["Address galat hai. Flat 302, Shanti Apartments, Sector 21, SBI ATM ke paas, pincode 41102", "Sorry, 411021 hai", "Haan sahi hai"]),
    ("COD_NOT_READY", "en", ["I did not have cash. Can I pay online instead?", "Yes, correct"]),
    ("CUSTOMER_REFUSED", "en", ["I never ordered this. Cancel it.", "Yes, correct"]),
    ("CUSTOMER_NOT_REACHABLE", "en", ["STOP", "hello"]),
]
for reason, language, turns in CASES:
    made = call(tms, "POST", "/v1/sandbox/ndr", json={"reason_code": reason, "language": language, "customer_name": "Test Person"})
    awb = made.get("awb") or made["data"]["awb"]
    start = call(app, "POST", "/api/eval/conversations", json={"awb": awb, "tms_api_key": key})
    print(f"\n== {reason} {language} {awb}")
    for text in turns:
        reply = call(app, "POST", f"/api/eval/conversations/{start['conversation_id']}/messages", json={"text": text})
        print(">", text, "\n <", [m["text"] for m in reply["messages"]])
    sh = call(tms, "GET", f"/v1/shipments/{awb}")
    print("TMS:", sh["status"], sh["payment_mode"], sh["next_attempt"], "opted_out=", sh["opted_out"],
          [t["event"] for t in sh["timeline"]])
