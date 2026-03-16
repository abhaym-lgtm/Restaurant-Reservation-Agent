# Week 1: Foundation & Deployment

**Duration:** 5 Days | **Goal:** A production IVR system anyone can call

---

## Folder Structure

```
week1-foundation/
├── fundamentals/                          # Days 1-2: Core skills
│   ├── project-1-cli-file-tool/           # CLI folder scanner & reporter
│   ├── project-2-git-workflow/            # Branch -> PR -> merge practice
│   └── project-3-plivo-health-checker/    # Multi-file project with Plivo API
│
├── mini-projects/                         # Days 3-4: Web servers & databases
│   ├── project-1-flask-ngrok-server/      # Flask + ngrok basics
│   ├── project-2-postgresql-sqlalchemy/   # PostgreSQL CRUD via Flask
│   ├── project-3-redis-call-state/        # Redis session management
│   └── project-4-plivo-ivr-full-stack/    # Complete local IVR system
│
└── cloud-deployment/                      # Day 5: Production deployment
    ├── project-1-deploy-flask-vercel/     # Serverless function conversion
    ├── project-2-vercel-redis/            # Managed Redis (Upstash)
    ├── project-3-vercel-postgres/         # Managed Postgres (Neon)
    ├── project-4-ivr-vercel-deployment/   # Full IVR on Vercel (capstone)
    └── project-5-health-check-monitoring/ # Health checks & observability
```

## Project Progression

The projects follow a deliberate learning path with clear dependencies:

### Phase 1: Fundamentals (Days 1-2)
Build core skills — CLI tools, Git workflows, API integration, and project structure.

| # | Project | Key Skills |
|---|---------|-----------|
| 1 | CLI File Tool | Python scripts, file I/O, running code |
| 2 | Git Workflow | Branching, PRs, merge conflicts |
| 3 | Plivo Health Checker | Multi-file structure, .env, API calls, error handling |

### Phase 2: Mini Projects (Days 3-4)
Build the IVR incrementally — each project adds a new layer.

| # | Project | Key Skills | Builds On |
|---|---------|-----------|-----------|
| 1 | Flask + ngrok | Web servers, webhooks, tunneling | — |
| 2 | PostgreSQL + SQLAlchemy | Relational DB, ORM, CRUD APIs | Project 1 |
| 3 | Redis Call State | Session management, TTL, key-value store | Project 1 |
| 4 | **Plivo IVR (Full Stack)** | Plivo Voice XML, full integration | Projects 1-3 |

### Phase 3: Cloud Deployment (Day 5)
Take the local IVR to production on Vercel with managed cloud services.

| # | Project | Key Skills | Builds On |
|---|---------|-----------|-----------|
| 1 | Deploy Flask to Vercel | Serverless functions, Vercel CLI | Mini Project 1 |
| 2 | Vercel Redis | Upstash provisioning, cloud sessions | Mini Project 3 |
| 3 | Vercel Postgres | Neon provisioning, cloud storage | Mini Project 2 |
| 4 | **Full IVR on Vercel** | Production deployment, Plivo config | Projects 1-3 |
| 5 | Health Check & Monitoring | Observability, dashboards, rollbacks | Project 4 |

## Tools Required

| Tool | Purpose |
|------|---------|
| Claude Code | AI coding partner (builds everything) |
| Cursor IDE | Code editor where Claude Code runs |
| GitHub Desktop | Visual Git operations |
| ngrok | Local tunnel for webhook testing |
| Vercel | Serverless hosting + managed databases |
| Plivo | Phone numbers and voice calls |
| TablePlus | Visual database browser |

## Golden Rules
1. **Never write code manually** — direct Claude Code to do it
2. **Copy-paste commands exactly** — don't improvise
3. **Verify in dashboards, not code** — check Vercel, Plivo console, TablePlus
4. **When stuck, describe the problem** — paste errors to Claude
5. **Test with real calls** — the ultimate verification
