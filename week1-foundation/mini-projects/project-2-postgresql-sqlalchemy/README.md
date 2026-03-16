# Project 2: PostgreSQL + SQLAlchemy Integration
**Day 4 | Mini Projects**

## Goal
Extend the Flask app with PostgreSQL database storage using SQLAlchemy.

## Requirements
Ask Claude Code to extend your Flask app:
- Add SQLAlchemy with PostgreSQL connection
- Create a `CallLog` model with fields: `id`, `caller_number`, `called_number`, `call_status`, `created_at`
- Add a route `/log-call` (POST) that creates a new call log entry
- Add a route `/call-logs` (GET) that returns all call logs as JSON

## Your Job (Verify)
1. Run the app (it should create the table automatically)
2. Open TablePlus, connect to PostgreSQL, verify `call_logs` table exists
3. Use Claude Code to write a test script that POSTs fake call data to `/log-call`
4. Refresh TablePlus — verify the row appears
5. Hit `/call-logs` in browser — verify you see the data as JSON

## Verification Checklist
- [ ] PostgreSQL connection working
- [ ] Table visible in TablePlus
- [ ] Can insert data via API
- [ ] Can read data via API and in TablePlus

## Prerequisites
- PostgreSQL installed and running (`brew services start postgresql@15`)
- TablePlus or DBeaver installed

## Skills Practiced
- Database integration with Flask
- SQLAlchemy ORM basics
- CRUD operations via API
- Visual database inspection
