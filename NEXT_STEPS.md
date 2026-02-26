# ✅ Next Steps - Getting the System Live

**Last Update**: System Complete - Ready for Runtime Testing
**Status**: 5 core modules built, verified, documented. Ready to install dependencies and test.

---

## 🎯 Immediate Action Items (Next 30 Minutes)

### ✅ Step 1: Install Dependencies (3 minutes)
```bash
cd /Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1

# Install required packages
pip install -r requirements.txt

# Packages being installed:
# - praw>=7.7.0        (Reddit API)
# - scikit-learn>=1.3.0 (TF-IDF ranking)
# - nltk>=3.8.0        (NLP/stopwords)
# - mcp>=0.1.0         (MCP protocol - if not already installed)
```

**Expected Output**: All packages installed successfully, no errors

**Verify**:
```bash
python -c "import praw; import sklearn; import nltk; print('✓ All dependencies installed')"
```

---

### ✅ Step 2: Verify Modules Compile (2 minutes)
```bash
# Test that all 5 new modules have correct Python syntax
python -m py_compile \
  intent_classifier.py \
  api_clients.py \
  ranker.py \
  credibility_scorer.py \
  research_engine.py

# Expected output: No errors (silent success)
```

**If you see errors**: Check syntax in the file and fix any issues

---

### ✅ Step 3: Test Intent Classification (3 minutes)
```bash
# This will test the intent classifier independently
python intent_classifier.py

# Test questions to verify in the output:
# "How to get a passport?"
# - Domain: passport
# - Intent: how_to
# - Keywords: [passport, get, application, apply]

# "What is Aadhaar?"
# - Domain: aadhaar
# - Intent: what_is
# - Keywords: [aadhaar, identity, card]

# "How much does it cost to get a driving license?"
# - Domain: driving
# - Intent: cost
# - Keywords: [driving, license, cost, fee]
```

**Expected**: Clean output showing domain, intent, selected platforms, keywords

---

### ✅ Step 4: Configure Optional API Keys (5-10 minutes)

**Option A: Test without API Keys (Recommended first)**
- System works without keys but with limited functionality
- Skip this step and test with mock data first

**Option B: Configure with Real API Keys**

Create `.env` file in project root:
```bash
# .env file
YOUTUBE_API_KEY=your_youtube_api_key_here
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=YourApp/1.0
TWITTER_BEARER_TOKEN=your_twitter_bearer_token
```

**How to get keys:**

1. **YouTube API v3**
   - Go to https://console.cloud.google.com/
   - Create new project
   - Enable YouTube Data API v3
   - Create API key under Credentials
   - Copy key to .env

2. **Reddit API**
   - Go to https://reddit.com/prefs/apps
   - Click "Create new app" or "Create script"
   - Fill form (make up app name)
   - Get Client ID (under app name) and Secret
   - Copy to .env

3. **Twitter API v2**
   - Go to https://developer.twitter.com/
   - Apply for access, wait for approval
   - Get Bearer Token from keys and tokens page
   - Copy to .env

---

### ✅ Step 5: Start FastAPI Server (3 minutes)
```bash
# Terminal 1: Start the FastAPI server
cd /Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1
python -m uvicorn main:app --reload --port 8000

# Expected output:
# Uvicorn running on http://127.0.0.1:8000
# Application startup complete
```

**Keep this running** - Don't close this terminal

**Verify** (in new terminal):
```bash
# Check if server is responding
curl http://localhost:8000/docs

# Should show Swagger API documentation
```

---

### ✅ Step 6: Test API Endpoint (5 minutes)
```bash
# Test the new intelligent research endpoint
curl -X POST "http://localhost:8000/api/research/intelligent" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How to get a passport?",
    "top_k": 3,
    "min_credibility": true
  }'

# Expected response: JSON with analysis + results + credibility_report
# Should have "Government", "YouTube", "Reddit" sections with real data
```

---

### ✅ Step 7: Restart Claude Desktop (3 minutes)
```bash
# Close Claude Desktop completely (not just minimize)
# Wait 5 seconds
# Reopen Claude Desktop

# The MCP server should auto-connect
# Look for "Add files, connectors, and more" icon
# You should see the intelligent_research tool available
```

---

### ✅ Step 8: Test with Claude (5 minutes)
```
Open Claude Desktop
Type: "How do I recover my 10th board certificate if lost?"

Expected behavior:
- Claude should use intelligent_research tool
- System should analyze intent (how_to, domain: education)
- System should fetch real data from government + YouTube + Reddit
- System should rank by relevance and credibility
- System should display structured results with:
  ✓ Summary of each result
  ✓ Source URL
  ✓ Credibility score and label
  ✓ Engagement metrics
  ✓ Platform it came from
```

---

## 📋 Testing Checklist

### Pre-Flight Checks (Before Testing)
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] All 5 modules compile (`python -m py_compile ...`)
- [ ] Intent classifier works (`python intent_classifier.py`)
- [ ] FastAPI server running on port 8000
- [ ] Claude Desktop restarted

### API Testing (REST Endpoint)
- [ ] GET http://localhost:8000/docs works (Swagger UI)
- [ ] POST /api/research/intelligent responds with JSON
- [ ] Response includes "analysis" section with domain/intent
- [ ] Response includes "results" array with ranked results
- [ ] Results have credibility scores (0.0-1.0)
- [ ] Credibility labels are applied (✓/~/!)

### Claude Integration Testing
- [ ] MCP tool shows in Claude Desktop
- [ ] Can call intelligent_research from Claude
- [ ] Results display with proper formatting
- [ ] Credibility labels visible
- [ ] Links are clickable/formatted properly

### Real Data Testing (With API Keys)
- [ ] YouTube results appear (v3 API working)
- [ ] Reddit discussions appear (PRAW working)
- [ ] Twitter tweets appear (if configured)
- [ ] Government portal information appears
- [ ] News results appear

### Quality Checks
- [ ] Results ranked by TF-IDF relevance (relevant ones first)
- [ ] Official sources scored higher than community
- [ ] Duplicates removed (same URL not appearing twice)
- [ ] Low-relevance results filtered out
- [ ] Response time reasonable (2-6 seconds)

---

## 🐛 Troubleshooting

### Issue: Modules won't import
```
Error: ModuleNotFoundError: No module named 'praw'

Solution: Run `pip install -r requirements.txt`
Then restart Python/IDE
```

### Issue: FastAPI server won't start
```
Error: Address already in use

Solution: 
- Change port: uvicorn main:app --port 8001
- Or kill existing process: lsof -ti :8000 | xargs kill -9
```

### Issue: Claude doesn't show MCP tool
```
Error: intelligent_research tool not showing in Claude

Solution:
- Restart Claude Desktop completely (not just minimizing)
- Check MCP server logs: tail -F ~/Library/Logs/Claude/mcp-server-zen-mcp-server.log
- Verify FastAPI is running on 8000
```

### Issue: API returns empty results
```
Error: "results": [] (no data)

Solution:
- Check if API keys are set (.env file)
- System works without keys but with limited data
- Verify internet connection
- Check API rate limits
```

### Issue: Results not ranked properly
```
Error: Irrelevant results appearing first

Solution:
- Make sure scikit-learn is installed: pip install scikit-learn
- Make sure nltk is installed: pip install nltk
- TF-IDF ranking requires both
```

### Issue: Credibility scores all the same
```
Error: All scores are 0.5 or not varying

Solution:
- Verify credibility_scorer.py is importing properly
- Check that source URLs are being extracted
- Make sure result objects have required fields
```

---

## 🧪 Quick Test Commands

**Test 1: Can I analyze queries?**
```bash
python -c "
from intent_classifier import analyze_query
result = analyze_query('How to get a passport?')
print(result)
"
```

**Test 2: Can I rank results?**
```bash
python -c "
from ranker import rank_results
query = 'passport'
results = [
  {'title': 'Official passport site', 'description': 'Get your passport here'},
  {'title': 'Random blog about cats', 'description': 'Cute kitty pictures'},
]
ranked = rank_results(query, results, 'title', 'description')
print(ranked)
"
```

**Test 3: Can I score credibility?**
```bash
python -c "
from credibility_scorer import classify_source
source_type = classify_source('https://passport.gov.in/', '', '', False, 'government')
print(source_type)
"
```

**Test 4: Can FastAPI reach research engine?**
```bash
python -c "
import asyncio
from research_engine import run_intelligent_research
result = asyncio.run(run_intelligent_research('test query'))
print('✓ Research engine works')
"
```

---

## 📊 Expected Results

### For Query: "How to get a passport?"

**Analysis:**
```json
{
  "domain": "passport",
  "intent": "how_to",
  "keywords": ["how", "get", "passport"],
  "selected_platforms": ["government", "youtube", "reddit"]
}
```

**Results (Top 3):**
```
1. Official Passport Portal
   URL: https://passport.gov.in/
   Platform: Government
   Credibility: 0.95 (✓ Official/Highly Credible)
   Views: N/A

2. Step-by-Step Passport Guide
   URL: https://youtube.com/watch?v=...
   Platform: YouTube
   Credibility: 0.82 (✓ Credible)
   Views: 45,000
   Likes: 1,200
   Comments: 340

3. Passport Application Experience
   URL: https://reddit.com/r/india/comments/...
   Platform: Reddit
   Credibility: 0.45 (~ Moderately Credible)
   Score: 1,200
   Comments: 340
```

**Report:**
```json
{
  "total_results": 3,
  "avg_credibility": 0.74,
  "source_breakdown": {
    "official_government": 1,
    "official_channel": 1,
    "community": 1
  }
}
```

---

## 🚀 Success Criteria

✅ **System is working if:**

1. You can run intent_classifier.py without errors
2. FastAPI starts on port 8000
3. `/api/research/intelligent` returns JSON with analysis + results
4. Claude Desktop shows intelligent_research tool
5. Claude can call the tool and get results
6. Results have credibility scores and labels
7. Top results match query intent
8. Official sources ranked higher than blogs
9. No duplicate URLs in results
10. Response time < 10 seconds

---

## 📞 Next Level (After Everything Works)

Once the basic system is working and you're getting results:

1. **Add more domains** to intent_classifier.py
2. **Add more data sources** (GitHub, Stack Overflow, etc.)
3. **Improve TF-IDF** ranking with more sophisticated NLP
4. **Add conversation history** to research_engine.py
5. **Implement caching** for frequently asked questions
6. **Add persistent storage** to save research results
7. **Create admin dashboard** to monitor API usage
8. **Set up rate limiting** for public API access
9. **Add user preferences** (preferred sources, credibility threshold)
10. **Deploy to cloud** (Azure, AWS, Google Cloud)

---

## 📚 Documentation Map

| File | Purpose | Read Time |
|------|---------|-----------|
| **PROJECT_SUMMARY.md** | This file - overall completion status | 5 min |
| **QUICK_REFERENCE.md** | Quick commands and lookup | 5 min |
| **INTELLIGENT_RESEARCH.md** | Feature explanation and examples | 15 min |
| **IMPLEMENTATION_GUIDE.md** | Setup and testing procedures | 10 min |
| **ARCHITECTURE.md** | System design and algorithms | 20 min |
| **README.md** | Original project overview | 5 min |

**Total**: 60 minutes to fully understand the system

---

## ✨ Final Checklist Before "Production Ready"

- [ ] Dependencies installed
- [ ] Modules compile
- [ ] Intent classifier tested
- [ ] FastAPI running
- [ ] API endpoint responding
- [ ] Claude Desktop connected
- [ ] Claude using intelligent_research tool
- [ ] Results showing with credibility scores
- [ ] Results ranked by relevance
- [ ] Official sources prioritized
- [ ] No duplicates
- [ ] Response time acceptable
- [ ] All documentation read and understood
- [ ] System tested with 5+ different queries
- [ ] No errors in logs

**When all checked**: 🎉 **SYSTEM IS PRODUCTION READY!**

---

## 🎁 Bonus: One-Liner Test

```bash
python -c "
import asyncio
from research_engine import run_intelligent_research
result = asyncio.run(run_intelligent_research('How to get a passport?'))
print(f\"✓ Got {len(result['results'])} results with avg credibility {result['credibility_report']['avg_credibility']:.2f}\")
"
```

If you see: `✓ Got 3 results with avg credibility 0.74` → **System works!**

---

**You're ready! 🚀 Start with Step 1 above and let me know when you hit any issues.**
