# 🚀 Remote MCP Connector - Deployment Guide

## Overview

Zen Research MCP is now a **remote connector** that can be deployed anywhere and connected to Claude or other applications. This allows you to:

- 🌐 Deploy on cloud (AWS, Azure, GCP, Railway, Render, etc.)
- 🔗 Connect multiple clients (Claude, web apps, mobile apps)
- 📊 Scale research capabilities remotely
- 🔐 Centralized API key management
- 📈 Monitor and track research requests

---

## Architecture

```
┌──────────────────────────┐
│   Your Applications      │
│  • Claude Desktop        │
│  • Custom Web Apps       │
│  • Mobile Apps           │────┐
│  • LLMs                  │    │
└──────────────────────────┘    │
                                │
                        Network │
                                │
                                ▼
                ┌──────────────────────────┐
                │  Remote MCP Connector    │
                │  (Deployed on Cloud)     │
                │                          │
                │  ┌──────────────────┐   │
                │  │ REST API (8000)  │   │
                │  │ GET /api/research│   │
                │  └──────────────────┘   │
                │                          │
                │  ┌──────────────────┐   │
                │  │ MCP Server       │   │
                │  │ (stdio-based)    │   │
                │  └──────────────────┘   │
                │                          │
                │  ┌──────────────────┐   │
                │  │ Research Engine  │   │
                │  │ • YouTube        │   │
                │  │ • Reddit         │   │
                │  │ • Twitter        │   │
                │  └──────────────────┘   │
                └──────────────────────────┘
```

---

## Quick Start (Local Container)

### 1. Build & Run with Docker Compose

```bash
# Navigate to project
cd zen-mcp-v1

# Create .env with your API keys
cat > .env.local << EOF
YOUTUBE_API_KEY=your_key_here
REDDIT_CLIENT_ID=your_id_here
REDDIT_CLIENT_SECRET=your_secret_here
TWITTER_BEARER_TOKEN=your_token_here
EOF

# Start container
docker-compose up -d

# Check logs
docker-compose logs -f zen-mcp-connector

# Stop container
docker-compose down
```

### 2. Test the API

```bash
# Health check
curl http://localhost:8000/api/health

# Test research endpoint
curl -X POST "http://localhost:8000/api/research/intelligent" \
  -H "Content-Type: application/json" \
  -d '{"query": "How to get Aadhaar?", "top_k": 3}'
```

### 3. Connect to Claude Desktop (Local)

Update `~/.config/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "zen-research-local": {
      "command": "uvicorn",
      "args": [
        "main:app",
        "--host", "127.0.0.1",
        "--port", "8000"
      ],
      "env": {
        "YOUTUBE_API_KEY": "your_key",
        "REDDIT_CLIENT_ID": "your_id",
        "REDDIT_CLIENT_SECRET": "your_secret",
        "TWITTER_BEARER_TOKEN": "your_token"
      }
    }
  }
}
```

---

## Cloud Deployment

### Option 1: Railway (Easiest)

**Recommended for beginners - deploys in 2 minutes**

1. **Create Railway Account**: https://railway.app
2. **Connect GitHub Repo**: Connect your zen-mcp-v1 repo
3. **Create New Service** → Select "GitHub" → Select this repo
4. **Add Variables**: In project settings → Variables
   - Add: `YOUTUBE_API_KEY`, `REDDIT_CLIENT_ID`, etc.
5. **Railway auto-builds** from Dockerfile ✅
6. **Get Public URL** from Deployment settings
7. **Use in Claude**:

```json
{
  "mcpServers": {
    "zen-research": {
      "command": "curl",
      "args": [
        "-s",
        "https://your-railway-app.up.railway.app/api/research/intelligent"
      ]
    }
  }
}
```

---

### Option 2: Render.com

**Great alternative with free tier**

1. Go to https://render.com
2. Click "New +" → "Web Service"
3. Choose "Deploy from GitHub"
4. Select zen-mcp-v1 repo
5. **Settings**:
   - Name: `zen-mcp-connector`
   - Runtime: `Docker`
   - Port: `8000`
6. Add environment variables:
   ```
   YOUTUBE_API_KEY=...
   REDDIT_CLIENT_ID=...
   REDDIT_CLIENT_SECRET=...
   TWITTER_BEARER_TOKEN=...
   ```
7. Click "Create Web Service"
8. Wait for deployment (~3 min)
9. Use the assigned URL

**Free plan includes:**
- Free Tier Web Service (auto-sleeps after 15 min of inactivity)
- $7.50/month includes 750 compute units

---

### Option 3: AWS (Production)

**For production deployments**

1. **Push to ECR** (AWS container registry)
   ```bash
   aws ecr create-repository --repository-name zen-mcp
   docker tag zen-mcp:latest YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/zen-mcp:latest
   docker push YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/zen-mcp:latest
   ```

2. **Deploy to ECS** (Elastic Container Service)
   - Create ECS cluster
   - Create task definition using ECR image
   - Set port mappings: 8000:8000
   - Create service

3. **Setup Load Balancer** (Optional)
   - Use Application Load Balancer
   - Point to ECS service
   - Get public DNS

4. **Scale as needed**
   - Increase task count for more capacity
   - Use auto-scaling groups

---

### Option 4: Docker Swarm / Kubernetes

**For multi-instance deployments**

**Docker Swarm:**
```bash
# Initialize swarm
docker swarm init

# Deploy service
docker service create \
  --name zen-mcp \
  --publish 8000:8000 \
  -e YOUTUBE_API_KEY=... \
  zen-mcp:latest

# Scale
docker service scale zen-mcp=3
```

**Kubernetes:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: zen-mcp
spec:
  replicas: 3
  selector:
    matchLabels:
      app: zen-mcp
  template:
    metadata:
      labels:
        app: zen-mcp
    spec:
      containers:
      - name: zen-mcp
        image: your-registry/zen-mcp:latest
        ports:
        - containerPort: 8000
        env:
        - name: YOUTUBE_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-keys
              key: youtube
```

---

## Configuration for Remote

### Environment Variables

```bash
# Required API Keys
YOUTUBE_API_KEY=sk-...
REDDIT_CLIENT_ID=...
REDDIT_CLIENT_SECRET=...
TWITTER_BEARER_TOKEN=...

# Server Settings
DEBUG=false
LOG_LEVEL=INFO
REQUEST_TIMEOUT=30
MAX_RESULTS=50

# Security
JWT_SECRET=your-secret-key  # For auth (optional)
ALLOWED_ORIGINS=*           # CORS (adjust for production)
```

### Docker Compose (Production)

```yaml
environment:
  - YOUTUBE_API_KEY=${YOUTUBE_API_KEY}
  - REDIS_URL=redis://redis:6379  # For caching
  - ENABLE_MONITORING=true        # Prometheus metrics
```

---

## Connecting Remote MCP to Claude

### Standard HTTP Remote

**~/.config/claude_desktop_config.json:**

```json
{
  "mcpServers": {
    "zen-research": {
      "command": "curl",
      "args": [
        "-s",
        "-X", "GET",
        "https://your-deployed-server.com/api/research/intelligent?query={query}&top_k=3"
      ]
    }
  }
}
```

### Using Node.js Wrapper (Better)

**mcp-wrapper.js:**
```javascript
const http = require('http');

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  const query = url.searchParams.get('query');
  
  const response = await fetch(
    `https://your-backend.com/api/research/intelligent?query=${encodeURIComponent(query)}`
  );
  res.end(await response.text());
});

server.listen(3000);
```

**Config:**
```json
{
  "mcpServers": {
    "zen-research": {
      "command": "node",
      "args": ["mcp-wrapper.js"]
    }
  }
}
```

---

## API Endpoints

### Health Check
```
GET /api/health
Response: {"status": "healthy", "version": "2.0.0"}
```

### Research Intelligent
```
POST /api/research/intelligent
Body: {
  "query": "How to get Aadhaar?",
  "top_k": 3,
  "min_credibility": true
}

Response: {
  "query": "...",
  "analysis": {...},
  "answers": [...],
  "credibility_report": {...}
}
```

### Search Government Services (MCP Tool)
```
(Available through MCP tools in Claude)
Name: search_government_services
Args: query, service_type
```

---

## Monitoring & Logs

### Docker Logs
```bash
# Real-time logs
docker-compose logs -f zen-mcp-connector

# Last 100 lines
docker-compose logs --tail=100 zen-mcp-connector
```

### Application Monitoring

Add to docker-compose.yml:
```yaml
prometheus:
  image: prom/prometheus
  volumes:
    - ./prometheus.yml:/etc/prometheus/prometheus.yml
  ports:
    - "9090:9090"
```

---

## Rate Limiting & Caching

### Add Redis Caching (Optional)

```yaml
services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
  
  zen-mcp-connector:
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379
```

Then cache research results:
```python
# In research_engine.py
CACHE_TTL = 3600  # 1 hour
cache_key = f"research:{query}"
cached = await redis.get(cache_key)
if cached:
    return json.loads(cached)
```

---

## Security Best Practices

✅ **Production Deployment Checklist:**

- [ ] Use HTTPS/TLS (Set CORS to specific domains)
- [ ] Rotate API keys regularly
- [ ] Use secrets manager (AWS Secrets Manager, Azure Key Vault)
- [ ] Add rate limiting (prevent abuse)
- [ ] Enable authentication (JWT tokens)
- [ ] Monitor logs for errors
- [ ] Use resource limits (CPU, memory)
- [ ] Update dependencies regularly
- [ ] Add request validation
- [ ] Use firewall/WAF

---

## Cost Estimation

| Platform | Cost | Notes |
|----------|------|-------|
| **Railway** | $5-50/mo | Auto-scales, simple pricing |
| **Render** | Free-$12/mo | Free tier + $7.50/mo paid |
| **AWS ECS** | $5-100+/mo | Pay per task + data |
| **Google Cloud Run** | Pay-per-use | ~$0.0000167 per second |
| **Azure Container** | $10-50+/mo | Flexible pricing |

---

## Troubleshooting

### Container won't start
```bash
docker-compose logs zen-mcp-connector
# Check: API keys set? Port available? Dependencies installed?
```

### API timeout
```bash
# Increase timeout in docker-compose.yml
REQUEST_TIMEOUT=60
# Or use async requests
```

### High memory usage
```bash
# Limit container resources in docker-compose
deploy:
  resources:
    limits:
      memory: 1G
```

### API keys not loading
```bash
# Verify .env file format
cat .env | grep API_KEY
# Keys should not have quotes: key=value ✓, not key="value" ✗
```

---

## Summary

✅ **ChatGPT integration removed**
✅ **Docker containerization ready**
✅ **Multiple deployment options**
✅ **Scalable architecture**
✅ **Remote connector ready**

**Next step**: Deploy to Railway or Render in 2 minutes! 🚀
