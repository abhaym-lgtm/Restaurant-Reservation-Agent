# Project 4: Plivo Voice IVR with Full Stack
**Day 4 | Mini Projects (Capstone)**

## Goal
Build a complete IVR (Interactive Voice Response) system using Flask + Plivo + Redis + PostgreSQL.

## Requirements
Ask Claude Code to build a complete IVR system using Flask + Plivo Python SDK + Redis + PostgreSQL:

### Routes
- **`/answer`** — Plivo calls this when someone dials in
  - Store call session in Redis (caller number, current step = "main_menu")
  - Log call start in PostgreSQL
  - Return XML: "Welcome to Acme Corp. Press 1 for Sales, Press 2 for Support, Press 3 to hear your caller ID"

- **`/handle-input`** — Plivo calls this with digit pressed
  - Read current session from Redis
  - Update session step based on input
  - If 1: Return XML "Connecting to sales. Goodbye." + update call log with status "routed_sales"
  - If 2: Return XML "Connecting to support. Goodbye." + update call log with status "routed_support"
  - If 3: Read caller's phone number from Plivo request, return XML speaking their number back
  - Invalid input: Return XML "Invalid option" and redirect back to `/answer`

- **`/call-history/<phone_number>`** (GET) — Returns all past calls from that number as JSON

## Your Job (Verify)
### Setup
- Get your ngrok URL
- In Plivo console, set your phone number's Answer URL to `https://your-ngrok.io/answer`

### Test the Flow
1. Call your Plivo number from your phone — verify you hear the greeting
2. Press 1 — verify you hear "Connecting to sales"
3. Call again, press 3 — verify it reads your phone number back
4. Call again, press 9 — verify it says "Invalid option" and replays menu

### Verify Data Layer
- Check Redis (`redis-cli`) — see active call session during call
- Check PostgreSQL (TablePlus) — see call log entries after each call
- Hit `/call-history/<your-phone>` — verify your calls appear

### Test Edge Cases
- What happens if caller hangs up mid-call?
- What happens if Redis is down? (Stop Redis, make a call — does it fail gracefully?)

## Verification Checklist
- [ ] Answer URL configured in Plivo console
- [ ] Can call and hear greeting
- [ ] All 3 menu options work correctly
- [ ] Invalid input handled properly
- [ ] Sessions visible in Redis during active calls
- [ ] Call logs written to PostgreSQL
- [ ] Call history API returns correct data

## Prerequisites
- Flask + ngrok working (Project 1)
- PostgreSQL working (Project 2)
- Redis working (Project 3)
- Plivo account with voice-capable phone number

## Skills Practiced
- Full-stack integration (web server + 2 databases + external API)
- Plivo Voice XML generation
- Webhook-driven architecture
- Session state management
- Edge case testing
