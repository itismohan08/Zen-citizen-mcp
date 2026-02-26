# Testing Intelligent Research Tool with Claude Desktop

## Current Status

✅ **FastAPI Backend**: Running on http://localhost:8000
✅ **MCP Server**: Running and connected to FastAPI
✅ **Tool Registered**: `intelligent_research` tool is available

---

## Why Claude Gave a Generic Answer

When you asked "How to get a passport?", Claude provided an answer from **its built-in knowledge** instead of using the `intelligent_research` tool because:

1. **It doesn't need a tool** - Claude already knows about passport applications
2. **Tools are for when knowledge is insufficient** - like current events, recent data, real-time information
3. **Claude prioritizes efficiency** - if it can answer, it will

---

## How to Test the Tool Properly

### Option 1: Restart Claude + Ask a Specific Question (Recommended)

1. **Close Claude Desktop completely** (⌘Q)
2. **Wait 3 seconds**
3. **Reopen Claude Desktop**
4. **Ask one of these questions** that Claude can't fully answer from knowledge:
   ```
   What are the latest updates on Aadhaar linking rules in 2025?
   ```
   OR
   ```
   Show me current discussions on Reddit about passport application delays
   ```
   OR
   ```
   What's the latest news about startup India initiatives?
   ```

These questions **force Claude to use tools** because they require current/specific information.

### Option 2: Explicitly Ask Claude to Use the Tool

Ask Claude:
```
Use the intelligent_research tool to search for:
"What are the eligibility criteria for PM-KISAN scheme?"
```

This explicitly tells Claude to use the tool.

---

## Direct API Testing (To Verify Tool Works)

### Test 1: Call API Directly
```bash
curl -s -X POST "http://localhost:8000/api/research/intelligent?query=PM-KISAN+eligibility" \
  | python -m json.tool | head -30
```

**Expected**: JSON with `analysis`, `results`, `credibility_report`

### Test 2: Verify Intent Classification
```bash
python -c "
from intent_classifier import analyze_query
result = analyze_query('What are the latest passport fees in 2025?')
print(f\"Domain: {result['domain']}\")
print(f\"Intent: {result['intent_enum']}\")
print(f\"Platforms: {result['platforms']}\")
"
```

**Expected**: domain=passport, intent=query_type, platforms=[government, youtube, reddit]

---

## What Happens When Tool IS Used

When Claude does use `intelligent_research`, you'll see:

```
[Thinking] Calling intelligent_research tool...

Query Analysis:
- Domain: education
- Intent: what_is  
- Platforms: [government, youtube, reddit]
- Keywords: [board, certificate, eligibility]

Results:
1. Official Government Source
   ✓ Credibility: 0.95 (Official)
   Views: N/A
   
2. YouTube Educational Video
   ✓ Credibility: 0.82 (Credible)
   Views: 45,000
   
3. Reddit Discussion
   ~ Credibility: 0.45 (Moderate)
   Score: 1,200
```

---

## Troubleshooting

### Claude Tool Not Showing

**Problem**: Tool not available in Claude

**Solution**:
```bash
# Check if MCP server is running
ps aux | grep mcp_server | grep -v grep

# Check logs
tail -50 /tmp/mcp_server.log

# Restart Claude Desktop completely
```

### Tool Shows But Gives Empty Results

**Problem**: Tool returns no results

**Causes**:
- API keys not configured (.env missing)
- APIs not reachable (no internet)
- Query not recognized by any platform

**Solution**: 
- System works without API keys but with mock data
- Add credentials to .env for real data
- Try a different query

### Tool Not Called Even With Good Question

**Problem**: Claude answers from knowledge instead of using tool

**Solution**:
```bash
# Explicitly tell Claude:
"Use the intelligent_research tool to look up: <your question>"

# Or ask about recent/specific topics that Claude won't know:
"Tell me recent Reddit discussions about digital payments in India"
```

---

## Next Steps

### Step 1: Restart Claude Desktop Right Now
```
⌘Q to close
Wait 3 seconds  
Reopen Claude
```

### Step 2: Ask a Tool-Using Question
```
"Show me Reddit discussions about CBSE exam schedules for 2025?"
```

This will force Claude to:
1. Call intelligent_research tool
2. Show analysis (domain, intent, platforms)
3. Return ranked credible results
4. Display credibility scores and labels

### Step 3: Observe the Output
You should see:
- ✓ Query analysis with domain & intent
- ✓ Results ranked by relevance & credibility
- ✓ Credibility labels (Official/Credible/Moderate/Low)
- ✓ Source information & engagement metrics

---

## System Readiness

| Component | Status | Details |
|-----------|--------|---------|
| FastAPI Backend | ✅ | http://localhost:8000 |
| MCP Server | ✅ | Connected to FastAPI |
| intelligent_research Tool | ✅ | Registered & available |
| Intent Classifier | ✅ | Working (tested) |
| API Endpoints | ✅ | All operational |
| Data Fetching | ⏳ | Needs API keys for real data |
| Result Ranking | ✅ | TF-IDF ready |
| Credibility Scoring | ✅ | Active |

---

## Expected Usage Pattern

1. **You ask Claude a research question**
2. **Claude evaluates if it needs tools**
3. **If yes → Claude calls intelligent_research**
4. **Tool → Analyzes intent, selects platforms, fetches data**
5. **Tool → Ranks by TF-IDF, scores credibility**
6. **Tool → Returns structured results to Claude**
7. **Claude → Displays results to you with full context**

---

## Success Indicators

✅ Tool is working if:
- MCP server logs show "FastAPI server is running and accessible"
- FastAPI /docs page loads (http://localhost:8000/docs)  
- API endpoint returns JSON with analysis section
- Claude mentions using "intelligent_research" tool
- Results show credibility scores and labels

---

**Ready to test? Restart Claude Desktop now and ask a current-events question!** 🚀
