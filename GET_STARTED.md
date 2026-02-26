# 🚀 GET STARTED - Complete Setup Guide

## Overview

You now have TWO servers:

1. **FastAPI Server** (main.py) - REST API on port 8000
2. **MCP Server** (mcp_server.py) - Bridge to Claude Desktop

Claude can access all research tools through the MCP bridge!

---

## 🎯 Quick Start (5 minutes)

### Terminal 1: Start FastAPI Server

```bash
cd /Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1

# Activate virtual environment (if not already)
source .venv/bin/activate

# Start FastAPI server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**What you should see:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

**Keep this terminal open!** Don't close it.

### Terminal 2: Verify Server is Running

```bash
# In another terminal, run:
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy","version":"2.0.0","debug":false}
```

### Step 3: Restart Claude Desktop

1. **Close** Claude Desktop completely
2. **Wait** 5 seconds
3. **Reopen** Claude Desktop
4. **Wait** 10 seconds for connection

### Step 4: Look for the Tools

1. Click the **"+"** button in Claude
2. Look for **"zenresearch" under Connectors
3. You should see it's connected ✓

### Step 5: Start Creating!

Ask Claude:

```
"Search YouTube for Indian government schemes"

"Find news about digital india"

"What are the official government health services?"

"Conduct comprehensive research about startup incentives"
```

---

## 📋 Detailed Setup

### Prerequisites

✓ Python 3.10+
✓ Virtual environment created and activated
✓ Dependencies installed
✓ Claude Desktop installed

### Setup Checklist

- [ ] FastAPI server running (Terminal 1)
- [ ] Server responds to health check
- [ ] Claude Desktop restarted
- [ ] "zen-research" appears in Claude connectors
- [ ] Can ask Claude a question

---

## 🛠️ Two-Server Architecture

### Server 1: FastAPI (Always Running)

**File**: `main.py`
**Port**: 8000
**Purpose**: REST API, research endpoints

**Access**:
- Browser: http://localhost:8000/docs
- curl: `curl http://localhost:8000/health`
- Python: via requests library

**Start**:
```bash
python -m uvicorn main:app --reload --port 8000
```

### Server 2: MCP (Called by Claude)

**File**: `mcp_server.py`
**Transport**: stdio (JSON-RPC)
**Purpose**: Bridge between Claude and FastAPI

**Automatically starts when** Claude Desktop makes a request

**No manual start needed** - Claude handles it via config

---

## 🎭 How It Works

When you ask Claude a question:

1. **Claude** sends request to MCP server
2. **MCP Server** (mcp_server.py) receives it
3. **MCP Server** converts to HTTP call
4. **FastAPI Server** (main.py) handles HTTP request
5. **Research Module** (youtube.py, etc) executes
6. **FastAPI** returns response
7. **MCP Server** sends back to Claude
8. **Claude** displays answer to you

Everything seamless! You just talk to Claude normally.

---

## 📊 Available Tools in Claude

### YouTube Research
```
youtube_search(query, max_results)
youtube_get_resources()
youtube_get_transcript(video_id)
```

### Social Media
```
twitter_search(query)
reddit_search(query)
social_media_get_resources()
social_media_get_insights(platform, query)
```

### Government & News
```
search_government_services(query, service_type)
get_government_resources()
search_news(query)
get_news_resources()
```

### Comprehensive
```
comprehensive_research(query, ...)
```

### Resources
```
zen://all-resources  - List of all tools
zen://research-guide - How to research guide
```

---

## 🎯 Example Queries

### Simple Research
```
"Search YouTube for Indian passport application process"
```

### Deep Research
```
"Conduct comprehensive research on government health insurance schemes"
```

### Multi-Source
```
"Find information about business registration:
1. From government portals
2. From YouTube tutorials  
3. From news articles
4. From Twitter discussions"
```

### Learning
```
"Show me how to extract YouTube transcripts"
"What research tools are available?"
"How should I verify government information?"
```

---

## 📊 Server Logs & Monitoring

### FastAPI Terminal (Where it's running)

Shows real-time logs:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     GET /api/youtube/search - 200
INFO:     POST /api/research/comprehensive - 200
```

### Claude MCP Logs

```bash
# View in real-time
tail -f ~/Library/Logs/Claude/mcp-server-zen-research.log

# Or just check
cat ~/Library/Logs/Claude/mcp-server-zen-research.log
```

---

## ⚙️ Configuration Files

### `.env` - Environment Variables

```
YOUTUBE_API_KEY=your_key_here
DEBUG=false
```

### Claude Config - `~/.config/claude_desktop_config.json`

Already configured to use MCP server!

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

---

## 🐛 Troubleshooting

### Issue: "Port 8000 in use"

```bash
# Kill existing process
lsof -ti:8000 | xargs kill -9

# Then start again
python -m uvicorn main:app --port 8000
```

### Issue: Tools don't appear in Claude

**Checklist**:
1. ✓ FastAPI server running? Check: `curl http://localhost:8000/health`
2. ✓ Claude restarted? Close and reopen
3. ✓ MCP config correct? Check `~/.config/claude_desktop_config.json`
4. ✓ Wait 10 seconds after restarting Claude

### Issue: "Connection refused" errors

**Cause**: FastAPI server not running
**Solution**: Start it in Terminal 1
```bash
python -m uvicorn main:app --reload --port 8000
```

### Issue: MCP returns errors

**Check FastAPI logs** in the terminal where it's running.
Look for error messages and fix the issue there.

### Issue: "No such file" error

**Cause**: Python path is wrong
**Solution**: Use full path to main.py or mcp_server.py

---

## 📚 Documentation

- **QUICKSTART.md** - 5-minute API guide
- **FASTAPI_README.md** - Complete API documentation
- **CLAUDE_INTEGRATION.md** - MCP bridge details
- **/docs** - Interactive API docs (http://localhost:8000/docs)

---

## 🎯 Next Steps

1. **Start FastAPI**: Run `python -m uvicorn main:app --reload`
2. **Restart Claude**: Close and reopen
3. **Test Tools**: Ask Claude a research question
4. **Monitor**: Check logs if needed
5. **Explore**: Try different queries and tools

---

## 💡 Pro Tips

1. **Keep FastAPI running** - Leave the terminal open and don't close it
2. **Browser Access** - Visit http://localhost:8000/docs to test API directly
3. **Monitor Logs** - Watch FastAPI terminal to see what's happening
4. **Check Curl** - Use curl to test endpoints if Claude acts weird
5. **Restart Protocol** - Close Claude → Stop FastAPI → Start FastAPI → Restart Claude

---

## 📞 Quick Reference

```bash
# Start FastAPI
python -m uvicorn main:app --reload --port 8000

# Test health
curl http://localhost:8000/health

# Test YouTube search
curl "http://localhost:8000/api/youtube/search?query=india"

# View MCP logs
tail -f ~/Library/Logs/Claude/mcp-server-zen-research.log

# Kill port 8000
lsof -ti:8000 | xargs kill -9

# Browse API docs
open http://localhost:8000/docs
```

---

🎉 **Ready to research!** Start the FastAPI server and talk to Claude!
