# 🚀 Quick Reference - Deploy Remote MCP

## 30-Second Summary

✅ ChatGPT removed
✅ Docker containerized  
✅ Ready for remote deployment
✅ Works with YouTube, Reddit, Twitter, Gov sites

---

## Fastest Deployment (3 Minutes)

### Option 1: Railway (FASTEST)

```bash
# 1. Go to: https://railway.app/dashboard
# 2. New Project → Deploy from GitHub
# 3. Select zen-mcp-v1 repo
# 4. Railway auto-builds from Dockerfile
# 5. Add env vars:
#    YOUTUBE_API_KEY=...
#    REDDIT_CLIENT_ID=...
#    REDDIT_CLIENT_SECRET=...
#    TWITTER_BEARER_TOKEN=...
# 6. Get URL from Deployments
# Done! ✅
```

### Option 2: Render.com (FREE TIER)

```bash
# 1. Go to: https://render.com/dashboard
# 2. New → Web Service
# 3. Connect GitHub, select zen-mcp-v1
# 4. Runtime: Docker
# 5. Add API keys as env variables
# 6. Deploy
# Done! ✅
```

### Option 3: Local Docker

```bash
docker-compose up -d
# http://localhost:8000 ready ✅
```

---

## Use with Claude

### Local
```json
{
  "mcpServers": {
    "zen": {
      "command": "uvicorn",
      "args": ["main:app", "--host", "127.0.0.1", "--port", "8000"]
    }
  }
}
```

### Remote (Railway/Render)
```json
{
  "mcpServers": {
    "zen": {
      "command": "curl",
      "args": ["-s", "https://your-railway-url.railway.app/api/research/intelligent"]
    }
  }
}
```

---

## Test API

```bash
# Health check
curl http://localhost:8000/api/health

# Research
curl -X POST http://localhost:8000/api/research/intelligent \
  -H "Content-Type: application/json" \
  -d '{"query":"How to get Aadhaar?", "top_k":3}'
```

---

## Environment Variables

| Variable | Where to Get |
|----------|-------------|
| `YOUTUBE_API_KEY` | console.cloud.google.com |
| `REDDIT_CLIENT_ID` | reddit.com/prefs/apps |
| `REDDIT_CLIENT_SECRET` | reddit.com/prefs/apps |
| `TWITTER_BEARER_TOKEN` | developer.twitter.com |

---

## Files You Need

```
zen-mcp-v1/
├── Dockerfile              ← Cloud builds this
├── docker-compose.yml      ← Local: docker-compose up
├── DEPLOYMENT.md           ← Detailed guide
├── REMOTE_MCP.md           ← Complete reference
├── STATUS.md               ← This implementation
└── research_engine.py      ← Core logic (unchanged interface)
```

---

## Monitoring

```bash
# Logs (local)
docker-compose logs -f zen-mcp-connector

# Logs (Railway)
Go to railway.app → Project → Logs tab

# Logs (Render)
Go to render.com → Service → Logs tab
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Port 8000 in use | Use different port: `docker run -p 9000:8000` |
| API key error | Check .env format (no quotes: `KEY=value`) |
| Build fails | Check Docker version: `docker --version` |
| Slow response | Increase TIMEOUT: `REQUEST_TIMEOUT=60` |

---

## What's Inside

**Research Engine:**
- YouTube (videos)
- Reddit (discussions)
- Twitter (updates)
- Government portals
- News websites

**Processing:**
- Parallel fetching (fast!)
- TF-IDF ranking (relevance)
- Credibility scoring (source weight)
- Unified answers (clean output)

---

## Cost

| Tier | Cost | Platform |
|------|------|----------|
| Free | $0 | Local Docker |
| Hobby | $5/mo | Railway |
| Free → Pro | Free up to $7.50/mo | Render |
| Enterprise | $50+/mo | AWS/GCP |

---

## One-Liner Deployment Checklist

```bash
# ✓ Syntax check
python -m py_compile server.py research_engine.py

# ✓ Build image (local)
docker build -t zen-mcp .

# ✓ Start container
docker-compose up -d

# ✓ Test API
curl http://localhost:8000/api/health

# ✓ Deploy to Railway
# Visit railway.app, select GitHub repo, done!

# ✓ Use in Claude
# Update ~/.config/claude_desktop_config.json
```

---

## Resources

- **Deployment Guide**: `DEPLOYMENT.md`
- **Complete Guide**: `REMOTE_MCP.md`
- **Status**: `STATUS.md`
- **This Cheat Sheet**: You are here!

---

## Next Steps

1. **Pick deployment** → Railway (3 min) or local (1 min)
2. **Add API keys** → .env file
3. **Deploy** → `docker-compose up` or push to Railway
4. **Test** → `curl http://localhost:8000/api/health`
5. **Connect Claude** → Update config.json
6. **Done!** → Start researching 🎉

---

**Questions?** See `REMOTE_MCP.md` or `DEPLOYMENT.md`
