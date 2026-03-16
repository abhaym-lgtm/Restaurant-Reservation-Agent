# Project 4: Full IVR Deployment to Vercel
**Day 5 | Cloud Deployment (Capstone)**

## Goal
Deploy the complete IVR system to production on Vercel with cloud databases — a real phone system anyone can call 24/7.

## Requirements
Ask Claude Code to deploy the complete IVR system:
- All IVR routes as Vercel serverless functions:
  - `/api/answer` — Plivo calls this on incoming call
  - `/api/handle-input` — Plivo calls this with digit pressed
  - `/api/call-history/[phone]` — Returns call history for a number
- Redis for session state (using Vercel's Redis)
- Postgres for call logs (using Vercel's Postgres)
- Plivo SDK for generating XML responses
- Read all credentials from environment variables

## Your Job (Verify)
### Add Plivo Credentials
1. Go to Vercel dashboard -> project -> Settings -> Environment Variables
2. Add `PLIVO_AUTH_ID` and `PLIVO_AUTH_TOKEN`
3. Select all environments (Production, Preview, Development)

### Deploy & Configure
1. Deploy: `vercel --prod`
2. In Plivo console -> Phone Numbers -> your number:
   - Set Answer URL to: `https://your-project.vercel.app/api/answer`
   - Set Method to: POST

### Test the Full Flow
1. Call your Plivo number — hear "Welcome to Acme Corp..."
2. Press 1 -> "Connecting to sales. Goodbye."
3. Press 2 -> "Connecting to support. Goodbye."
4. Press 3 -> hear your phone number read back
5. Press 9 -> "Invalid option" and menu replays

### Verify Data Persistence
- During call: Vercel Storage -> Redis -> Data Browser (see session)
- After calls: Vercel Storage -> Postgres -> Data tab (see call logs)
- Hit `/api/call-history/<your-phone>` in browser

### Test with External Caller
- Have a colleague or friend call your Plivo number
- Verify their call appears in call logs

## Verification Checklist
- [ ] Plivo credentials added to Vercel Environment Variables
- [ ] IVR deployed to production URL
- [ ] Plivo Answer URL updated to Vercel (no more ngrok!)
- [ ] Can call and hear greeting
- [ ] Press 1 -> Sales message works
- [ ] Press 2 -> Support message works
- [ ] Press 3 -> Phone number readback works
- [ ] Press 9 -> Invalid input handling works
- [ ] Sessions visible in Redis Data Browser during calls
- [ ] Call logs visible in Postgres Data tab
- [ ] `/api/call-history` endpoint returns correct data
- [ ] Works for external callers

## Skills Practiced
- Production deployment end-to-end
- Environment variable management
- Plivo webhook configuration
- Cloud infrastructure verification
- External user testing
