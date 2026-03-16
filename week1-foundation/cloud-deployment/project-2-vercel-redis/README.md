# Project 2: Add Redis via Vercel Storage
**Day 5 | Cloud Deployment**

## Goal
Provision managed Redis through Vercel Storage and add session management to your deployed app.

## Requirements
### Provision Redis
1. Go to `vercel.com/dashboard`
2. Click on your deployed project
3. Go to **Storage** tab -> **Create Database**
4. Select **Redis (powered by Upstash)**
5. Name it `ivr-sessions`
6. Select region closest to you
7. Click **Create** -> **Connect to Project**
8. Vercel auto-adds: `KV_REST_API_URL`, `KV_REST_API_TOKEN`, `KV_URL`

### Ask Claude Code to add:
- Connect to Redis using `KV_REST_API_URL` and `KV_REST_API_TOKEN` environment variables
- Create `/api/start-session` that stores `{"step": "greeting", "started_at": timestamp}` with 30-min TTL
- Create `/api/get-session` that retrieves session by caller ID
- Create `/api/update-session` that updates session step

## Your Job (Verify)
1. Redeploy: `vercel --prod`
2. Test session endpoints:
   - POST to `/api/start-session?caller_id=+1234567890`
   - GET `/api/get-session?caller_id=+1234567890` — verify session exists
   - POST to `/api/update-session?caller_id=+1234567890&step=menu_selection`
   - GET again — verify step updated
3. Go to Vercel Storage -> Redis -> **Data Browser** to see keys

## Verification Checklist
- [ ] Redis created via Vercel Storage tab
- [ ] Connected to your project
- [ ] Environment variables auto-configured
- [ ] Session endpoints working
- [ ] Can see data in Data Browser
- [ ] Sessions expire after TTL

## Skills Practiced
- Managed Redis provisioning
- Upstash REST API integration
- Cloud environment variables
- Vercel Storage dashboard
