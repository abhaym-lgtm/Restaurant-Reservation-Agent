# Project 3: Multi-File Python Project — Plivo Account Health Checker
**Day 2 | Fundamentals**

## Goal
Build a multi-file Python project that interacts with the Plivo API and follows proper project structure.

## Requirements
Ask Claude Code to build a "Plivo Account Health Checker" that:
- Reads Plivo API credentials from a `.env` file (not hardcoded)
- Calls Plivo API to get account balance
- Calls Plivo API to get recent message logs
- Outputs a formatted report with: current balance, messages sent today, any failed messages
- Includes proper error handling (what if API is down? what if credentials wrong?)

## Your Job (Verify)
- Verify the project structure makes sense (separate files for config, API calls, main logic)
- Verify `.env` file is in `.gitignore` (credentials should never go to GitHub)
- Run the script with your real Plivo credentials
- Intentionally break it (wrong API key) and verify error handling works
- Push to GitHub, confirm `.env` is NOT visible in the repo

## Prerequisites
- Plivo account with Auth ID and Auth Token
- Python 3 installed

## Skills Practiced
- Multi-file project structure
- Environment variable management (.env)
- API integration
- Error handling verification
- Security best practices (.gitignore)
