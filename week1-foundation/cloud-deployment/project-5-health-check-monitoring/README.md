# Project 5: Production Health Check & Monitoring
**Day 5 | Cloud Deployment**

## Goal
Add production-ready health monitoring to ensure the IVR system is always operational.

## Requirements
Ask Claude Code to add production-ready health monitoring:
- `/api/health` endpoint that checks:
  - Redis connectivity (try to ping)
  - Postgres connectivity (try a simple query)
  - Returns: `{"status": "healthy", "redis": "ok", "postgres": "ok", "timestamp": "..."}`
  - If any service fails: `{"status": "unhealthy", "redis": "error", "postgres": "ok", "error": "..."}`
- Proper error handling in all IVR routes that logs errors (visible in Vercel Logs)

## Your Job (Verify)
1. Deploy and test: `vercel --prod`
2. Hit `/api/health` — verify all services show "ok"
3. Explore Vercel dashboard:
   - **Deployments** tab: See all deploys, rollback if needed
   - **Logs** tab: See real-time request logs and errors
   - **Analytics** tab: See traffic patterns
   - **Storage** tab: Monitor database usage
4. Make a call and check Vercel Logs — see request/response flow
5. Intentionally cause an error — verify it's logged

## Verification Checklist
- [ ] Health endpoint checks Redis and Postgres connectivity
- [ ] Health endpoint returns proper status
- [ ] Can view real-time logs in Vercel dashboard
- [ ] Can see deployment history
- [ ] Understand how to rollback if needed
- [ ] Errors are logged and visible

## Skills Practiced
- Health check patterns
- Production monitoring
- Vercel dashboard proficiency
- Error logging and observability
