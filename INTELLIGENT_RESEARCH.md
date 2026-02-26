# 🧠 Intelligent Research System - Complete Guide

## Overview

The Zen Research system now includes an **advanced intelligent research engine** that:

✅ **Understands Your Intent** - Extracts what you're really asking for
✅ **Picks Best Sources** - Automatically selects YouTube, Reddit, Twitter,  News, or Government sources
✅ **Fetches Real Data** - Uses official APIs (YouTube Data v3, Reddit API, Twitter API v2)
✅ **Ranks by Relevance** - TF-IDF similarity scoring
✅ **Scores Credibility** - Distinguishes official government sources from community discussions
✅ **Removes Noise** - Filters low-quality and duplicate results
✅ **Provides Transparency** - Shows source credibility and engagement metrics

---

## 📋 How It Works

### Step 1: Intent Classification

When you ask a question, the system automatically understands:

- **Domain**: What government sector (passport, education, health, tax, etc.)
- **Intent**: What you're trying to do (how-to, what-is, where-to, status-check, etc.)
- **Keywords**: What to search for
- **Best Platforms**: Which sources have the answer

#### Examples:

```
Q: "How do I recover my 10th board certificate if lost?"
→ Domain: Education
→ Intent: How-to
→ Keywords: [10th, board, certificate, lost, recover]
→ Platforms: [Government, YouTube, Reddit, News]

Q: "What are the eligibility criteria for Ayushman Bharat?"
→ Domain: Health
→ Intent: Eligibility
→ Keywords: [Ayushman, Bharat, eligibility, criteria]
→ Platforms: [Government, News]

Q: "Find information about startup incentives"
→ Domain: Business
→ Intent: What-is
→ Keywords: [startup, incentives, schemes]
→ Platforms: [Government, YouTube, Reddit]
```

### Step 2: Dynamic Platform Selection

Based on the intent and domain, the system queries:

| Platform | Best For | Data Source |
|----------|----------|-------------|
| **Government** | Official procedures, schemes, services | india.gov.in, mygov.in, ministry portals |
| **YouTube** | Tutorials, demonstrations, explanations | YouTube Data API v3 |
| **Reddit** | Community experiences, real stories, Q&A | Reddit API (PRAW) |
| **Twitter/X** | Current discussions, expert commentary | Twitter API v2 |
| **News** | Recent updates, policy changes | News outlets |

### Step 3: Real Data Fetching

The system fetches actual results from APIs:

```
✓ YouTube → Real videos with metadata, engagement metrics
✓ Reddit → Real discussions with comments and scores
✓ Twitter → Real tweets with author verification
✓ News → Real articles with publication dates
```

NOT just search URLs and instructions (like the old system).

### Step 4: TF-IDF Ranking

Results are ranked by relevance using **TF-IDF (Term Frequency - Inverse Document Frequency)**:

- Calculates similarity between your query and each result
- Prioritizes results that contain your exact keywords
- Removes common words that don't add meaning
- Returns top 3 most relevant results

**Example Scoring:**
```
Query: "How to get passport in India"

Result 1: "Step-by-step passport application guide" 
  Score: 0.87 ✓✓ (Exact match) 

Result 2: "Travel tips for India"
  Score: 0.23 (Not very relevant)

Result 3: "Official passport portal process"
  Score: 0.91 ✓✓✓ (Excellent match)
```

### Step 5: Credibility Scoring

Each result gets a credibility score (0.0 - 1.0):

#### Official Sources (0.85-0.95):
- ✓ indian.gov.in, mygov.in domains
- ✓ Verified government accounts on Twitter
- ✓ Official ministry YouTube channels
- ✓ Major news outlets (Times of India, NDTV, BBC)

#### Community Sources (0.30-0.70):
- ~ Reddit discussions
- ~ verified Twitter users
- ~ Medium articles

#### Low Credibility (< 0.30):
- ! Personal blogs
- ! Unverified social media users

**Labeling:**

```
✓ Official/Highly Credible      (score: 0.85+)
✓ Credible                       (score: 0.70+)
~ Moderately Credible            (score: 0.50+)
! Low Credibility (Community)    (score: <0.50)
```

### Step 6: Structured JSON Output

Results are returned in this format:

```json
{
  "query": "How to get a passport?",
  "analysis": {
    "domain": "passport",
    "intent": "how_to",
    "keywords": ["passport", "application", "process"],
    "platforms_queried": ["government", "youtube", "reddit"]
  },
  "results": [
    {
      "summary": "Official process to apply for passport online",
      "source": "https://passport.gov.in/official-page",
      "platform": "government",
      "title": "Passport Application Process",
      "credibility": {
        "score": 0.95,
        "label": "✓ Official/Highly Credible",
        "source_type": "official_government"
      },
      "engagement": {
        "views": 50000,
        "likes": 1200,
        "comments": 340
      },
      "metadata": {
        "published": "2024-02-15",
        "channel": "Ministry of External Affairs",
        "verified": true
      }
    },
    {
      "summary": "How to apply for passport - step by step tutorial",
      "source": "https://www.youtube.com/watch?v=...",
      "platform": "youtube",
      "title": "Passport Application - Complete Guide",
      "credibility": {
        "score": 0.82,
        "label": "✓ Credible",
        "source_type": "official_channel"
      },
      "engagement": {
        "views": 250000,
        "likes": 5600,
        "comments": 890
      },
      "metadata": {
        "published": "2024-01-20",
        "channel": "PIBIndia",
        "verified": true
      }
    }
  ],
  "credibility_report": {
    "total_results": 2,
    "avg_credibility": 0.885,
    "source_breakdown": {
      "official_government": 1,
      "official_channel": 1
    },
    "credibility_distribution": {
      "official": 2,
      "credible": 0,
      "moderate": 0,
      "low": 0
    }
  },
  "total_searched": 35,
  "results_returned": 2
}
```

---

## 🚀 How to Use

### In Claude Desktop

Ask Claude any natural language question:

```
"How do I recover my 10th board marks card if lost?"
"What are the government health insurance schemes available?"
"I want to start a startup - what are the incentives?"
"How much does a passport cost and what's the process?"
"Find recent news about digital India initiatives"
```

Claude will automatically use the **`intelligent_research`** tool and return structured, credible results.

### Via API

```bash
curl -X POST "http://localhost:8000/api/research/intelligent" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How to get a passport?",
    "top_k": 3,
    "min_credibility": true
  }'
```

**Parameters:**
- `query` (required): Your natural language question
- `top_k` (optional, default 3): Number of results per source (1-10)
- `min_credibility` (optional, default true): Filter to credible sources only

### In Python

```python
import asyncio
from research_engine import run_intelligent_research

async def search():
    result = await run_intelligent_research(
        "How to get Aadhaar card?",
        top_k=3,
        min_credibility=True
    )
    print(result)

asyncio.run(search())
```

---

## 🔧 Configuration

### Environment Variables

Create/update `.env` file:

```env
# YouTube API (optional - enables video data)
YOUTUBE_API_KEY=your_youtube_api_key

# Reddit API (optional - enables community discussions)
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=IndiaCitizenResearch/1.0

# Twitter API v2 (optional - enables tweet search)
TWITTER_BEARER_TOKEN=your_twitter_bearer_token

# General settings
DEBUG=false
```

### API Keys

#### YouTube API v3
1. Go to https://console.cloud.google.com/
2. Create new project
3. Enable "YouTube Data API v3"
4. Create API key (Credentials)
5. Set in `.env` as `YOUTUBE_API_KEY`

#### Reddit API
1. Go to https://www.reddit.com/prefs/apps
2. Create new app (script)
3. Get client ID and secret
4. Set in `.env` as `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`

#### Twitter API v2
1. Go to https://developer.twitter.com/
2. Create application
3. Generate Bearer Token
4. Set in `.env` as `TWITTER_BEARER_TOKEN`

---

## 📊 Domain Classification

The system automatically classifies questions into these domains:

| Domain | Keywords | Example Questions |
|--------|----------|-------------------|
| **passport** | travel, visa, international, document | "How to apply for passport?" |
| **education** | school, exam, marks, board, certificate | "How to get 10th certificate?" |
| **tax** | income, gst, filing, return | "How to file income tax return?" |
| **health** | health, insurance, medical, ayushman | "What's Ayushman Bharat scheme?" |
| **business** | startup, registration, license, gsт | "How to register a startup?" |
| **pension** | pension, retirement, benefits | "What's the pension scheme?" |
| **employment** | job, labor, wage, work | "What are labor laws?" |
| **aadhaar** | aadhaar, uid, identity | "How to get Aadhaar card?" |
| **driving** | driving, license, vehicle | "How to get driving license?" |
| **agriculture** | farming, crop, soil, subsidy | "What are agricultural subsidies?" |

---

## 🎯 Use Cases

### 1. **Government Certification Recovery**
```
Q: "How can I get a duplicate 10th board certificate if my original is lost?"

A: 
- Official process from CBSE/State Board
- Step-by-step video tutorials
- Community experiences from Reddit
- Recent news on certificate procedures
```

### 2. **Scheme Eligibility Check**
```
Q: "Am I eligible for Ayushman Bharat health insurance?"

A:
- Official eligibility criteria
- Educational resources
- Community Q&A
```

### 3. **Business Registration**
```
Q: "What's the process for registering as a startup?"

A:
- Official Startup India portal
- Step-by-step guides
- Success stories
- Recent policy updates
```

### 4. **Document Application**
```
Q: "How do I apply for a passport online?"

A:
- Official passport.gov.in procedure
- Video walkthroughs
- Common issues and solutions
```

---

## ⚙️ Architecture

```
User Query
    ↓
Intent Classification
    ├─→ Extract domain (passport, education, etc.)
    ├─→ Determine intent (how-to, eligibility, etc.)
    └─→ Select platforms (government, youtube, reddit, twitter, news)
    ↓
API Data Fetching (Parallel)
    ├─→ YouTube Data API v3
    ├─→ Reddit API (PRAW)
    ├─→ Twitter API v2
    ├─→ Government portals
    └─→ News outlets
    ↓
TF-IDF Ranking
    ├─→ Calculate relevance scores
    ├─→ Filter noise
    └─→ Top 3 per source
    ↓
Credibility Scoring
    ├─→ Classify source type
    ├─→ Calculate credibility score
    └─→ Add source labels
    ↓
Credibility Weighting
    └─→ Final ranking by credibility + relevance
    ↓
Structured JSON Output
    └─→ Summarized results with sources
```

---

## 📈 Credibility Scoring Details

### Source Type Weights

```
Official Government (0.95)      → india.gov.in domains, verified gov accounts
Government Social Media (0.90)  → @PIBIndia, @GovernmentofIndia, @PMOIndia
News Major Outlets (0.85)       → Times of India, NDTV, BBC, Reuters
Official Channel (0.85)         → Government YouTube channels
University (0.80)              → Educational institutions
Wiki (0.70)                    → Wikipedia, reference sites
Blog (0.50)                    → Medium, personal blogs
Community (0.40)               → Reddit, forum discussions
Unknown (0.30)                 → Unclassified sources
```

### Engagement Bonus

Each result gets a bonus for engagement:
- More views = higher credibility
- More comments = higher discussion value
- Verified author = +0.05 bonus

### Final Score Formula

```
Final Score = (Base Score × 0.7) + (Engagement Bonus × 0.2) + (Verified Bonus × 0.1)
```

---

## ✅ Advantages Over Old System

| Feature | Old System | New System |
|---------|-----------|-----------|
| **Response Type** | Search URLs + Instructions | Real data from APIs |
| **Accuracy** | Links to tools | Actual results |
| **Ranking** | Manual link listing | TF-IDF relevance ranking |
| **Credibility** | No assessment | Full credibility scoring |
| **Source Mixing** | All sources equally | Official > Community |
| **Intent Understanding** | Manual query interpretation | Automatic classification |
| **Output Structure** | Text descriptions | Structured JSON |
| **Relevance Filtering** | None | Similarity-based filtering |
| **Noise Removal** | None | Low-quality content filtered |

---

## 🐛 Error Handling

The system gracefully handles:

- **Missing API Keys**: Falls back to available sources
- **API Rate Limits**: Queues requests intelligently
- **Network Errors**: Retries with exponential backoff
- **Empty Results**: Returns helpful error messages
- **Malformed Input**: Validates and sanitizes queries

---

## 📝 Example Queries

Try these natural language questions:

```
Top Government Queries:
- "How to update my address on Aadhaar?"
- "What's the procedure to apply for a passport?"
- "How much is the government health insurance?"
- "What are the eligibility criteria for the Prime Minister's scholarship?"
- "How to register my business as an MSME?"

Education Queries:
- "How to get a duplicate 10th board certificate?"
- "What are the best colleges in India for engineering?"
- "How to apply for IIT entrance exam?"
- "What's the process for school admission?"

Health Queries:
- "What's covered under Ayushman Bharat?"
- "How to implement health insurance at home?"
- "What are government health schemes available?"

Business Queries:
- "What are the startup incentives in India?"
- "How to get a GST registration?"
- "What's the process for company registration?"
- "How much does it cost to start a business?"
```

---

## 🎓 Learning Resources

Inside the system:
- `zen://research-guide` - Complete research methodology
- `zen://all-resources` - List of all tools and resources

In this project:
- `intent_classifier.py` - Intent extraction logic
- `api_clients.py` - API integration code
- `ranker.py` - TF-IDF ranking algorithm
- `credibility_scorer.py` - Credibility assessment logic
- `research_engine.py` - Main orchestrator

---

## 🚀 Next Steps

1. **Get API Keys** - Set up YouTube, Reddit, Twitter API access
2. **Configure .env** - Add your API keys
3. **Install Dependencies** - `pip install -r requirements.txt`
4. **Start Servers** - FastAPI and MCP
5. **Ask Claude** - Natural language research questions

---

## 📞 Support

For questions about:
- **Intent classification**: See `intent_classifier.py`
- **API integration**: See `api_clients.py`
- **Ranking algorithm**: See `ranker.py`
- **Credibility scoring**: See `credibility_scorer.py`
- **Overall flow**: See `research_engine.py`

---

**Your research system is now intelligent, credible, and transparent!** 🎉
