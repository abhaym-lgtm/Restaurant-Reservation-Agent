# IVR System Demo Script — 5 Minutes

## What We Built
A production IVR (Interactive Voice Response) system — the same technology used by
banks and airlines when you call and hear "Press 1 for Sales". Fully deployed on Vercel
with cloud databases. No laptop needs to be running for it to work.

---

## [0:00 – 0:45] Show the live deployment

Open browser to: https://vercel.com/abhaym-lgtms-projects/truw1

Point out:
- Deployments tab — every deploy with timestamp, auto-rollback available
- Storage tab — Neon (Postgres) and Upstash (Redis) connected

Then run in terminal:
```bash
curl -s https://truw1.vercel.app/api/health | python3 -m json.tool
```
**Expected output:**
```json
{
  "status": "healthy",
  "redis": "ok",
  "postgres": "ok",
  "timestamp": "2026-..."
}
```
**Say:** "The health endpoint checks both databases on every request. Redis for session
state, Postgres for permanent call logs."

---

## [0:45 – 1:30] Show the architecture

**Say:** "Here's how a call flows through the system:"

```
Phone call
    │
    ▼
Plivo (telephony)
    │  POST /api/answer
    ▼
Vercel Serverless Function (Flask)
    │
    ├─► Redis (Vercel KV)     — stores call session, expires in 30 min
    ├─► Postgres (Neon)       — logs call permanently
    │
    └─► Returns XML to Plivo  — Plivo reads it out as speech
         │  POST /api/handle-input
         ▼
    User presses digit → routed to Sales / Support / reads caller ID
```

---

## [1:30 – 3:00] Live call demo

**Say:** "Let me call the number live."

Dial the Plivo number. On speakerphone so audience can hear.

- Hear: "Welcome to Acme Corp. Press 1 for Sales. Press 2 for Support..."
- Press **1**
- Hear: "Connecting you to Sales. Goodbye."

While on call or right after, show logs streaming:
```bash
vercel logs https://truw1.vercel.app
```
Point out the log lines:
```
INFO  Call started — UUID: xxx  From: 91960...
INFO  Digit: 1  UUID: xxx  Caller: 91960...
INFO  Updated call xxx → routed_sales
```
**Say:** "Every step is logged and visible in real time. If something breaks in production,
this is where you look."

---

## [3:00 – 4:00] Show the data

After the call, run:
```bash
curl -s https://truw1.vercel.app/call-history/919606255354 | python3 -m json.tool
```
Show the JSON response with caller number, status `routed_sales`, timestamp, Plivo UUID.

Then open Vercel dashboard → Storage → Upstash → Data Browser.
Show the `call:<uuid>` Redis key with the session JSON.

**Say:** "Postgres stores permanent records for reporting. Redis stores live session state
during a call — it expires automatically after 30 minutes."

---

## [4:00 – 5:00] Why this matters / wrap up

**Say:**
- "Before this, the IVR only worked while my laptop was running with ngrok."
- "Now it's on Vercel — always on, globally distributed, scales automatically."
- "The Flask app is unchanged — same code runs locally and in production."
- "Adding a new menu option is one line of Python. Adding a new route is one decorator."

**Key numbers:**
- 3 serverless routes: `/api/answer`, `/api/handle-input`, `/api/call-history/[phone]`
- 2 managed databases: Neon Postgres + Upstash Redis
- 0 servers to maintain

---

## Backup — if live call fails

Run this to simulate a call without a real phone:
```bash
# Simulate incoming call
curl -s -X POST "https://truw1.vercel.app/api/answer" \
  -d "From=%2B919606255354&To=%2B16022938472&CallUUID=demo-uuid-001"

# Simulate pressing 1
curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
  -d "Digits=1&CallUUID=demo-uuid-001&From=%2B919606255354"

# Show it was logged
curl -s https://truw1.vercel.app/call-logs | python3 -m json.tool
```
