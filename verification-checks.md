# Week 1 Day 5 — Verification Checks

---

## Project 4: Full IVR Deployment to Vercel

| Check | How to verify |
|-------|--------------|
| Plivo credentials in Vercel env vars | Vercel dashboard → truw1 → Settings → Environment Variables |
| IVR deployed to production URL | curl -s https://truw1.vercel.app/api/health |
| Plivo Answer URL updated (no ngrok) | Plivo console → Application TRUW1 → Answer URL = https://truw1.vercel.app/api/answer |
| Press 1 → Sales works | Call and press 1 |
| Press 2 → Support works | Call and press 2 |
| Press 3 → Phone readback works | Call and press 3 |
| Press 9 → Invalid input handled | Call and press 9 |
| Sessions visible in Redis during calls | Upstash Data Browser (see Redis section below) |
| Call logs visible in Postgres | curl -s https://truw1.vercel.app/call-logs | python3 -m json.tool |
| /api/call-history returns correct data | curl -s https://truw1.vercel.app/api/call-history/919606255354 | python3 -m json.tool |
| Works for external callers | Have someone else call the number |

---

## Project 5: Production Health Check

| Check | How to verify |
|-------|--------------|
| Health checks Redis + Postgres | curl -s https://truw1.vercel.app/api/health | python3 -m json.tool |
| View real-time logs | Run: vercel logs https://truw1.vercel.app (in terminal while calling) |
| See deployment history | Vercel dashboard → truw1 → Deployments tab |
| Understand rollback | Deployments tab → click any old deploy → "..." menu → Promote to Production |
| Errors are logged | Call and press 9, then check vercel logs for the WARNING line |

---

## How to check Redis 30-min TTL on Upstash

### Option 1 — Upstash Data Browser (visual)
1. Vercel dashboard → Storage → upstash-kv-aero-zebra
2. Click "Open in Upstash" or the Data Browser tab
3. Click any call:<uuid> key
4. It shows the TTL countdown in seconds (should be ~1800 right after a call)

### Option 2 — API
Make a call, then immediately run:
```bash
curl -s https://truw1.vercel.app/get-session/<your-caller-id> | python3 -m json.tool
```
The response includes "ttl_seconds" showing how many seconds remain before it expires.

---

## Quick Command Reference

```bash
# Health check
curl -s https://truw1.vercel.app/api/health | python3 -m json.tool

# All call logs
curl -s https://truw1.vercel.app/call-logs | python3 -m json.tool

# Call history by number
curl -s https://truw1.vercel.app/api/call-history/919606255354 | python3 -m json.tool

# Simulate a call (no phone needed)
curl -s -X POST "https://truw1.vercel.app/api/answer" \
  -d "From=%2B919606255354&To=%2B16022938472&CallUUID=test-001"

# Simulate pressing 1
curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
  -d "Digits=1&CallUUID=test-001&From=%2B919606255354"

# Stream real-time logs
vercel logs https://truw1.vercel.app

# Redeploy
cd /Users/intern-abhay/Desktop/TRUW1/flask-server && vercel --prod
```



 # 1. Health check                                                             
  curl -s https://truw1.vercel.app/api/health | python3 -m json.tool
                                                                                
  # 2. All call logs                                        
  curl -s https://truw1.vercel.app/call-logs | python3 -m json.tool

  # 3. Call history by your number
  curl -s https://truw1.vercel.app/api/call-history/919606255354 | python3 -m
  json.tool

  # 4. Simulate incoming call
  curl -s -X POST "https://truw1.vercel.app/api/answer" \
    -d "From=%2B919606255354&To=%2B16022938472&CallUUID=test-999"

  # 5. Simulate pressing 1
  curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
    -d "Digits=1&CallUUID=test-999&From=%2B919606255354"

  # 6. Simulate invalid input (press 9) — should log a WARNING
  curl -s -X POST "https://truw1.vercel.app/api/handle-input" \
    -d "Digits=9&CallUUID=test-999&From=%2B919606255354"
