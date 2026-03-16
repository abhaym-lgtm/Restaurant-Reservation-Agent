# Deployment & Testing Verification Checklist

## Step 1: Deploy to Vercel (Production)

```bash
cd /Users/intern-abhay/Desktop/TRUW1/flask-server
vercel --prod
```

Expected output:
- "Deployment complete"
- Production URL (e.g., `https://truw1.vercel.app`)
- All environment variables verified

---

## Step 2: Test Health Endpoint

### Test locally first (before/after deployment):
```bash
# Local testing
curl -s http://localhost:5000/api/health | python3 -m json.tool
```

### Test on Vercel (after deployment):
```bash
# Production testing
curl -s https://truw1.vercel.app/api/health | python3 -m json.tool
```

**Expected response:**
```json
{
  "status": "healthy",
  "redis": "ok",
  "postgres": "ok",
  "timestamp": "2026-02-24T..."
}
```

**What to verify:**
- ✅ `status` = `"healthy"`
- ✅ `redis` = `"ok"` (Vercel KV working)
- ✅ `postgres` = `"ok"` (Neon Postgres working)
- ✅ `timestamp` present (current UTC time)

---

## Step 3: Explore Vercel Dashboard

### 3.1 Deployments Tab
**URL:** https://vercel.com/abhaym-lgtms-projects/truw1

**What to check:**
- [ ] Recent deployment shows "Ready" status
- [ ] Timestamp matches your `vercel --prod` command
- [ ] Previous deployments visible in history
- [ ] **Rollback capability**: Click any past deployment → "Redeploy" button

**How to rollback if needed:**
1. Click a previous deployment from the history
2. Click "Redeploy to Production"
3. Confirm the action
4. New deployment badge shows "PROMOTING"

---

### 3.2 Logs Tab
**URL:** https://vercel.com/abhaym-lgtms-projects/truw1/logs

**What to check:**
- [ ] Logs appear in real-time as requests come in
- [ ] Can filter by:
  - `source`: Function logs, Build logs, etc.
  - `level`: Error, Warning, Info
  - Date range
- [ ] Each log shows timestamp and request info

**Real-time log streaming (alternative):**
```bash
# Watch live logs from terminal
vercel logs https://truw1.vercel.app --follow
```

**Look for entries like:**
```
INFO  Call started — UUID: abc-123  From: 919606255354
INFO  Digit: 1  UUID: abc-123  Caller: 919606...
INFO  Updated call → routed_sales
```

---

### 3.3 Analytics Tab
**URL:** https://vercel.com/abhaym-lgtms-projects/truw1/analytics

**What to check:**
- [ ] Total requests count
- [ ] Response time distribution
- [ ] Traffic patterns (may show "No data" if analytics not enabled)
- [ ] Error rate (should be 0% for healthy calls)

**To enable Analytics (if not showing data):**
1. Go to Settings tab
2. Look for "Analytics" section
3. Enable it (may require Pro plan)

---

### 3.4 Storage Tab
**URL:** https://vercel.com/abhaym-lgtms-projects/truw1/storage

**What to check:**

#### Postgres (Neon)
- [ ] Click "Neon Postgres"
- [ ] View database size
- [ ] Browse `call_logs` table (shows all calls)
- [ ] Check row count matches your test calls

#### Redis (Upstash)
- [ ] Click "Upstash Redis"
- [ ] Go to "Data Browser"
- [ ] Look for keys like `call:abc-123-uuid`
- [ ] View session data (TTL: 30 minutes)
- [ ] Verify keys expire (if call older than 30 min, key should be gone)

---

## Step 4: Test Error Scenarios

### 4.1 Test with Invalid Input

```bash
# Send malformed request to handle-input
curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
  -d "Digits=invalid&CallUUID=test-123"
```

**Expected behavior:**
- Should handle gracefully or return error
- **Must be logged** in Vercel Logs
- No 500 errors (or if 500, error message logged)

### 4.2 Test with Missing Parameters

```bash
# Missing CallUUID
curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
  -d "Digits=1"
```

**Check Vercel Logs for:**
- Error message
- Stack trace (if applicable)
- Request details

### 4.3 Simulate a Real Call (if you have Plivo number)

```bash
# Simulate incoming call
CALL_UUID="demo-$(date +%s)"

curl -s -X POST "https://truw1.vercel.app/api/answer" \
  -d "From=%2B919606255354&To=%2B16022938472&CallUUID=$CALL_UUID"

# Check logs
vercel logs https://truw1.vercel.app --follow
```

**In Vercel Logs you should see:**
```
INFO  Call started — UUID: demo-... From: 919606255354
```

### 4.4 Check Call History

```bash
# View calls logged for this number
curl -s https://truw1.vercel.app/api/call-history/919606255354 | python3 -m json.tool
```

**Expected response:**
```json
[
  {
    "id": 1,
    "caller_number": "919606255354",
    "called_number": "16022938472",
    "call_status": "in_progress",
    "plivo_call_uuid": "demo-...",
    "created_at": "2026-02-24T..."
  }
]
```

---

## Step 5: Verification Checklist Summary

Use this to verify all systems working:

### Connectivity
- [ ] Health endpoint returns `status: "healthy"`
- [ ] Redis shows `"ok"` in health check
- [ ] Postgres shows `"ok"` in health check
- [ ] No "error" field in health response

### Deployment & Rollback
- [ ] Latest deployment shows "Ready" on Vercel dashboard
- [ ] Can see previous deployments in Deployments tab
- [ ] Understand how to redeploy/rollback (click past deployment → Redeploy)
- [ ] Production URL is accessible (no 404s)

### Logging & Monitoring
- [ ] Real-time logs visible in Vercel Logs dashboard
- [ ] `vercel logs --follow` shows live updates
- [ ] Timestamps in logs are accurate (UTC)
- [ ] Request/response flow visible (caller → API → database)

### Database Storage
- [ ] Postgres shows `call_logs` table with data
- [ ] Can query call history by phone number
- [ ] Redis keys visible in Upstash Data Browser (if call active)
- [ ] Understand TTL = 30 min (keys auto-expire)

### Error Handling
- [ ] Invalid requests are logged (not silently ignored)
- [ ] Errors show in Vercel Logs with context
- [ ] Database errors caught and logged
- [ ] Redis errors caught and logged
- [ ] Unhandled exceptions show stack trace in logs

---

## Troubleshooting

### Health check shows error for Redis
```json
{
  "status": "unhealthy",
  "redis": "error",
  "postgres": "ok",
  "error": "redis: connection refused"
}
```

**Fix:**
1. Check Vercel Storage → Upstash → verify database connected
2. Verify `KV_URL` environment variable in Vercel Settings
3. Redeploy: `vercel --prod`

### Health check shows error for Postgres
```json
{
  "status": "unhealthy",
  "redis": "ok",
  "postgres": "error",
  "error": "postgres: connection refused"
}
```

**Fix:**
1. Check Vercel Storage → Neon Postgres → verify database connected
2. Verify `POSTGRES_URL` environment variable in Vercel Settings
3. Redeploy: `vercel --prod`

### Logs not showing
1. Check that logs are enabled in project settings
2. Make sure you're viewing the correct project URL
3. Try: `vercel logs https://truw1.vercel.app --follow`

### Can't see data in call-history
1. Make sure you've tested with the correct phone number
2. Check Postgres: Vercel → Storage → Neon → Data Browser
3. Verify `call_logs` table exists and has rows

---

## Quick Reference Commands

```bash
# Deploy
vercel --prod

# Test health (local)
curl -s http://localhost:5000/api/health | python3 -m json.tool

# Test health (production)
curl -s https://truw1.vercel.app/api/health | python3 -m json.tool

# Live logs
vercel logs https://truw1.vercel.app --follow

# Test call history
curl -s https://truw1.vercel.app/api/call-history/919606255354 | python3 -m json.tool

# Simulate incoming call
curl -s -X POST "https://truw1.vercel.app/api/answer" \
  -d "From=%2B919606255354&To=%2B16022938472&CallUUID=test-$(date +%s)"
```

---

## Key Concepts

| Component | Purpose | Monitoring |
|-----------|---------|------------|
| **Vercel** | Serverless runtime | Deployments, Logs, Analytics tabs |
| **Neon Postgres** | Permanent call records | Storage → Neon → Data Browser |
| **Upstash Redis** | Live session state (30 min TTL) | Storage → Upstash → Data Browser |
| **Health Endpoint** | System status check | `GET /api/health` returns JSON |
| **Rollback** | Revert to previous version | Deployments → Click past deploy → Redeploy |

