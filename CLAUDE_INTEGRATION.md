# Claude Integration Setup - MCP Bridge to FastAPI

## Architecture

```
Claude Desktop
    ↓
MCP Server (mcp_server.py) - Remote Bridge
    ↓
FastAPI Server (main.py) - HTTP API on :8000
    ↓
Research Modules (youtube, twitter, government)
```

## How It Works

1. **Claude Desktop** - The AI interface
2. **MCP Server (mcp_server.py)** - Acts as a bridge, converts Claude requests to HTTP calls
3. **FastAPI Server (main.py)** - REST API that handles research requests
4. **Research Modules** - Do the actual research (YouTube, Twitter, Government)

## Setup Steps

### Step 1: Verify Claude Desktop Config

Your config has been updated to use the MCP bridge:

```json
{
  "mcpServers": {
    "zen-research": {
      "command": "/Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1/.venv/bin/python",
      "args": [
        "/Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1/mcp_server.py"
      ]
    }
  }
}
```

### Step 2: Start the FastAPI Server

Open a terminal and run:

```bash
# Option 1: Using the script
bash /Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1/run_server.sh

# Option 2: Manual
cd /Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Keep this terminal window open (don't close it)

### Step 3: Restart Claude Desktop

1. Close Claude Desktop completely
2. Wait 5 seconds
3. Reopen Claude Desktop
4. Wait 10 seconds for server to connect

### Step 4: Verify Connection

Look for the "+" icon in Claude and click "Connectors". You should see **"zen-research"** listed.

If not:
- Check if FastAPI is still running (http://localhost:8000)
- Check Claude logs: `tail -F ~/Library/Logs/Claude/mcp-server-zen-research.log`

---

## Available Tools in Claude

Once connected, you can ask Claude:

### YouTube Research
- "Search YouTube for Indian government schemes"
- "Get YouTube transcript extraction tools"
- "Find videos about digital payment systems"

### Social Media
- "Search Twitter for discussions about digital india"
- "Find Reddit discussions about government services"
- "Get social media research tools"

### Government Services
- "Find information about passport services"
- "What health services are available from the government?"
- "Show me government business registration portals"

### News Research
- "Search for news about education policy"
- "Get news sources for research"

### Comprehensive Research
- "Conduct comprehensive research about government health schemes"
- "Research digital india across all sources (videos, news, social media, gov services)"
- "Find information about startup incentives with deep research"

### Resources
- "Show me all available research resources"
- "How to extract YouTube transcripts?"
- "Give me the research methodology guide"

---

## Architecture Diagram

```
┌─────────────────────────────────┐
│     Claude Desktop (UI)          │
└────────────────┬────────────────┘
                 │
                 │ (MCP/JSON-RPC)
                 ↓
┌─────────────────────────────────┐
│  MCP Server (mcp_server.py)     │ ← Acts as HTTP client
│  - Wraps FastAPI endpoints      │
│  - Converts requests to HTTP    │
│  - 10+ research tools           │
│  - 2 resources/guides           │
└────────────────┬────────────────┘
                 │
                 │ (HTTP/REST)
                 ↓
┌─────────────────────────────────┐
│   FastAPI Server (main.py)      │ ← Runs on :8000
│   - 21 API endpoints            │
│   - Request handling            │
│   - Response formatting         │
└────────────────┬────────────────┘
                 │
                 ↓
┌─────────────────────────────────┐
│   Research Modules              │
│   ├── youtube.py                │
│   ├── twitter.py                │
│   └── government.py             │
└─────────────────────────────────┘
```

---

## Running Both Servers

They run independently:

1. **FastAPI Server** - Port 8000, always on
   - Accessible via: http://localhost:8000/docs
   - Accessible via curl, other apps, web clients

2. **MCP Server** - Stdio transport, only when triggered by Claude
   - Only active when Claude calls it
   - No port (uses stdin/stdout)

**Important**: FastAPI must be running for Claude to use the MCP bridge!

---

## Troubleshooting

### Claude connects but no tools show up

```bash
# Check FastAPI is running
curl http://localhost:8000/health

# Check MCP server logs
tail -F ~/Library/Logs/Claude/mcp-server-zen-research.log
```

### "Address already in use" error

```bash
# Kill existing process
lsof -ti:8000 | xargs kill -9

# Or use different port
python -m uvicorn main:app --port 8001
```

### MCP server disconnects

```bash
# Restart Claude completely
# Stop FastAPI server (Ctrl+C)
# Stop MCP server (if running standalone)
# Restart FastAPI
# Restart Claude
```

### Tools show but return errors

```bash
# Check FastAPI endpoint
curl "http://localhost:8000/api/youtube/search?query=test"

# If error, check FastAPI logs in terminal where it's running
```

---

## Development & Debugging

### Check MCP Connection Status

```bash
# View real-time MCP logs
tail -f ~/Library/Logs/Claude/mcp-server-zen-research.log
```

### Check FastAPI Server Status

```bash
# In the terminal where FastAPI is running - you'll see logs there
# Or in another terminal:
curl http://localhost:8000/health

# Or open in browser:
# http://localhost:8000/docs
```

### Test Endpoints Directly

```bash
# YouTube search
curl "http://localhost:8000/api/youtube/search?query=india%20policy"

# News search  
curl "http://localhost:8000/api/news/search?query=education"

# Comprehensive research
curl -X POST "http://localhost:8000/api/research/comprehensive?query=health%20services"
```

---

## What's Different from Pure MCP

| Aspect | Original MCP | MCP + FastAPI Bridge |
|--------|-------------|---------------------|
| **Architecture** | Single MCP server | MCP wraps FastAPI |
| **Scaling** | Limited (single process) | Better (separate services) |
| **HTTP Access** | Not available | Via :8000 |
| **Browser Access** | Not available | Yes (/docs) |
| **Performance** | Direct execution | HTTP overhead |
| **Flexibility** | Custom tools only | Any Python code + HTTP |

---

## Next Steps

1. **Start FastAPI**: Run the server
2. **Restart Claude**: Close and reopen
3. **Test Tools**: Ask Claude to research something
4. **Monitor Logs**: Check logs if issues arise
5. **Scale**: Add more research modules as needed

---

## Support

### Quick Diagnostics

```bash
# 1. Is FastAPI running?
curl http://localhost:8000/health

# 2. Is MCP available in Claude?
# Click "+" and check Connectors

# 3. Check logs?
tail -f ~/Library/Logs/Claude/mcp-server-zen-research.log

# 4. Check stderr from FastAPI terminal
# (where you ran uvicorn)
```

### Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port 8000 in use | `lsof -ti:8000 \| xargs kill -9` |
| Tools don't appear | Restart Claude, ensure FastAPI running |
| Connection refused | Check FastAPI terminal for errors |
| Slow responses | FastAPI may be processing, check logs |
| 404 errors | Endpoint path incorrect, check main.py |

---

Ready to research with Claude! 🚀
