# Project 1: Deploy Basic Flask to Vercel
**Day 5 | Cloud Deployment**

## Goal
Convert the Flask app to Vercel serverless functions and deploy to production.

## Requirements
Ask Claude Code to convert your Day 4 Flask app for Vercel:
- Restructure project for Vercel serverless functions
- Create `vercel.json` configuration
- Create an `/api/health` endpoint that returns `{"status": "ok"}`
- Create an `/api/webhook-test` endpoint that accepts POST and returns the received data

## Your Job (Verify)
1. Ask Claude Code to create Vercel-compatible structure
2. Verify it creates `/api` folder with Python files
3. Install Vercel CLI: `npm install -g vercel`
4. Deploy: `vercel` (follow prompts to link account)
5. Note the URL: `https://your-project.vercel.app`
6. Visit `https://your-project.vercel.app/api/health` in browser
7. Use Claude Code to write a script that POSTs to `/api/webhook-test`
8. Check Vercel dashboard -> Logs to see the request

## Verification Checklist
- [ ] Project restructured for Vercel
- [ ] Vercel CLI installed
- [ ] Deployed successfully
- [ ] Health endpoint works
- [ ] Webhook test endpoint receives POST data
- [ ] Can see logs in Vercel dashboard

## Prerequisites
- Node.js installed (for Vercel CLI)
- Vercel account connected to GitHub

## Skills Practiced
- Serverless function architecture
- Vercel deployment workflow
- Local to cloud migration
- Dashboard monitoring
