# Project 3: Add Postgres via Vercel Storage
**Day 5 | Cloud Deployment**

## Goal
Provision managed PostgreSQL through Vercel Storage and add persistent call log storage.

## Requirements
### Provision Postgres
1. Go to Vercel dashboard -> your project -> **Storage** tab
2. Click **Create Database**
3. Select **Postgres (powered by Neon)**
4. Name it `ivr-call-logs`
5. Select region (same as Redis for lowest latency)
6. Click **Create** -> **Connect to Project**
7. Vercel auto-adds: `POSTGRES_URL`, `POSTGRES_PRISMA_URL`, `POSTGRES_URL_NON_POOLING`, `POSTGRES_USER`, `POSTGRES_HOST`, `POSTGRES_PASSWORD`, `POSTGRES_DATABASE`

### Ask Claude Code to add:
- Connect to Postgres using `POSTGRES_URL` environment variable
- Create `/api/setup-db` that creates the `call_logs` table (run once)
- Create `/api/log-call` (POST) that inserts a call record
- Create `/api/call-logs` (GET) that returns all logs as JSON
- Create `/api/call-history/[phone]` that returns logs for a specific number

## Your Job (Verify)
1. Redeploy: `vercel --prod`
2. Hit `/api/setup-db` once to create the table
3. Use Claude Code to POST fake call data to `/api/log-call`
4. GET `/api/call-logs` — verify data appears
5. GET `/api/call-history/+1234567890` — verify filtering works
6. Go to Vercel Storage -> Postgres -> **Data** tab to browse tables

## Verification Checklist
- [ ] Postgres created via Vercel Storage tab
- [ ] Connected to your project
- [ ] Environment variables auto-configured
- [ ] Table created successfully
- [ ] Can insert call logs via API
- [ ] Can read call logs via API
- [ ] Can filter by phone number
- [ ] Data visible in Vercel Storage Data tab

## Skills Practiced
- Managed PostgreSQL provisioning
- Neon database integration
- Cloud database schema management
- Vercel Storage data browser
