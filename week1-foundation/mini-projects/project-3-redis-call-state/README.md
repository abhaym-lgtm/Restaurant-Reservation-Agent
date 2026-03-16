# Project 3: Redis for Call State
**Day 4 | Mini Projects**

## Goal
Add Redis-based session management to the Flask app with automatic expiry.

## Requirements
Ask Claude Code to add Redis to your Flask app:
- Connect to local Redis
- Add a route `/start-session/<caller_id>` that stores `{caller_id: {"step": "greeting", "started_at": timestamp}}` in Redis with 30-minute expiry
- Add a route `/get-session/<caller_id>` that retrieves the session
- Add a route `/update-session/<caller_id>/<step>` that updates the step value

## Your Job (Verify)
1. Test the session flow: start -> get -> update -> get
2. Verify in terminal using redis-cli:
   - `redis-cli KEYS *` — see your session keys
   - `redis-cli GET <key>` — see the data
   - `redis-cli TTL <key>` — see time remaining before expiry
3. Wait 30 minutes (or set shorter TTL for testing) — verify session auto-deletes

## Verification Checklist
- [ ] Can create session via API
- [ ] Can see session in redis-cli
- [ ] Session has correct TTL
- [ ] Session auto-expires

## Prerequisites
- Redis installed and running (`brew services start redis`)
- Verify: `redis-cli ping` returns `PONG`

## Skills Practiced
- Redis key-value storage
- TTL (Time to Live) and auto-expiry
- Session management patterns
- CLI verification tools
