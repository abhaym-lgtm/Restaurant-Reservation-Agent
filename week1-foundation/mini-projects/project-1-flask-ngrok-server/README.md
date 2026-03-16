# Project 1: Basic Flask Server with ngrok
**Day 4 | Mini Projects**

## Goal
Build a basic Flask web server and expose it to the internet using ngrok.

## Requirements
Ask Claude Code to build a Flask server that:
- Has a route `/health` that returns `{"status": "ok"}` (GET request)
- Has a route `/webhook-test` that accepts POST, logs whatever data is received, returns `{"received": true}`
- Runs on port 5000

## Your Job (Verify)
1. Run the Flask server
2. Open browser, go to `http://localhost:5000/health` — verify you see the JSON response
3. Start ngrok: `ngrok http 5000`
4. Copy the ngrok URL (e.g., `https://abc123.ngrok.io`)
5. Use Claude Code to write a quick script that sends a POST request to your ngrok URL `/webhook-test`
6. Check your Flask terminal — verify the data was logged

## Verification Checklist
- [ ] Flask server running
- [ ] Health endpoint works in browser
- [ ] ngrok tunnel active
- [ ] POST to ngrok URL received by local Flask

## Skills Practiced
- Flask web server basics
- GET vs POST routes
- ngrok tunneling
- Webhook concepts
