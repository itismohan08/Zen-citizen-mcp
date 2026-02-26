# Zen Research Server - Quick Start Guide

## 🚀 Start in 5 Minutes

### Step 1: Set up YouTube API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project (name it "Zen Research")
3. Enable **YouTube Data API v3**:
   - Search for "YouTube Data API v3"
   - Click "Enable"
4. Create API credentials:
   - Click "Create Credentials" → "API Key"
   - Copy your API key

### Step 2: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and paste your YouTube API key
# Open .env and replace: YOUTUBE_API_KEY=your_key_here
```

### Step 3: Start the Server

#### Option A: Using the shell script

```bash
bash run_server.sh
```

#### Option B: Manual startup

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Step 4: Access the Server

Once running, open in your browser:

- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **API Root**: http://localhost:8000

## 📝 Example Requests

### 1. Search YouTube Videos

```bash
curl "http://localhost:8000/api/youtube/search?query=indian%20government%20schemes&max_results=5"
```

### 2. Get YouTube Resources & Tools

```bash
curl "http://localhost:8000/api/youtube/resources"
```

### 3. Search Twitter/X

```bash
curl "http://localhost:8000/api/twitter/search?query=digital%20india"
```

### 4. Search News

```bash
curl "http://localhost:8000/api/news/search?query=government%20policy"
```

### 5. Get Government Services

```bash
curl "http://localhost:8000/api/government/services?query=passport&service_type=passport"
```

### 6. Comprehensive Research (All Sources)

```bash
curl -X POST "http://localhost:8000/api/research/comprehensive?query=health%20services&research_depth=comprehensive"
```

### 7. View All Available Resources

```bash
curl "http://localhost:8000/api/resources/all"
```

## 📚 Main Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/docs` | GET | Interactive API documentation |
| `/health` | GET | Server health check |
| `/api/youtube/search` | GET | Search YouTube |
| `/api/youtube/resources` | GET | YouTube research tools |
| `/api/twitter/search` | GET | Search Twitter/X |
| `/api/reddit/search` | GET | Search Reddit |
| `/api/social-media/resources` | GET | Social media tools |
| `/api/government/services` | GET | Search government services |
| `/api/government/resources` | GET | Government portals |
| `/api/news/search` | GET | Search news |
| `/api/resources/all` | GET | All available resources |
| `/api/research/comprehensive` | POST | Full research query |

## 🎥 How to Use YouTube Features

### Search Videos
```bash
# Get YouTube search URL and instructions
curl "http://localhost:8000/api/youtube/search?query=indian%20payment%20systems"
```

The response includes:
- Direct YouTube search URL
- Step-by-step instructions for extracting content
- Recommended channels for research

### Get Video Resources & Extraction Tools
```bash
curl "http://localhost:8000/api/youtube/resources"
```

This shows you:
- How to extract transcripts from YouTube
- Available transcript download tools
- Metadata extraction methods

## 🐦 How to Use Social Media Features

### Search on Twitter/X
```bash
curl "http://localhost:8000/api/twitter/search?query=government+initiative"
```

Get:
- Direct search URL
- Recommended official accounts to follow
- How to filter and find relevant discussions

### Search Reddit
```bash
curl "http://localhost:8000/api/reddit/search?query=government+services"
```

Gets:
- Relevant subreddits
- Search instructions
- How to extract community insights

### Get Social Media Resources
```bash
curl "http://localhost:8000/api/social-media/resources"
```

Learn:
- All available platforms
- How to extract comments and discussions
- Engagement metrics interpretation

## 🏛️ How to Use Government Services

### Search Services
```bash
curl "http://localhost:8000/api/government/services?query=health&service_type=health"
```

Returns:
- Official ministry portals
- Service information
- How to access services online

### Get All Government Resources
```bash
curl "http://localhost:8000/api/government/resources"
```

Includes:
- All ministry websites
- Citizen engagement platforms (MyGov, etc)
- How to navigate portals

## 📰 How to Use News Features

### Search News
```bash
curl "http://localhost:8000/api/news/search?query=education%20policy"
```

Get:
- Major news outlets with search URLs
- How to verify publication dates
- Source credibility guidelines

### Get News Resources
```bash
curl "http://localhost:8000/api/news/resources"
```

Learn:
- All available news sources
- Specialized news by category
- How to filter and cross-check

## 🔍 Comprehensive Research Query

For deep research combining all sources:

```bash
curl -X POST "http://localhost:8000/api/research/comprehensive?query=digital%20india&include_videos=true&include_news=true&include_social=true&include_government=true&research_depth=comprehensive"
```

This returns:
- YouTube video search results and tools
- News articles from multiple outlets
- Twitter/X and Reddit discussions
- Government service information
- Organized resource lists for each source

## 📋 Server Status

Check if server is running:

```bash
curl "http://localhost:8000/health"
```

Response:
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "debug": false
}
```

## 🛠️ Troubleshooting

### Server won't start?

```bash
# Check if port 8000 is already in use
lsof -i :8000

# Kill existing process
lsof -ti:8000 | xargs kill -9
```

### YouTube API errors?

```bash
# Check .env file has API key
cat .env

# Make sure YouTube Data API is enabled in Google Cloud Console
```

### Transcript extraction fails?

- Not all YouTube videos have transcripts
- Try videos from official channels (they usually have CC enabled)
- Check if video has "CC" button on YouTube

## 📦 File Structure

```
zen-mcp-v1/
├── main.py              ← Main FastAPI server (run this)
├── config.py            ← Settings configuration
├── models.py            ← Data models (Pydantic)
├── utils.py             ← Utility functions
├── .env.example         ← Environment template
├── .env                 ← Your config (create from example)
├── requirements.txt     ← Python dependencies
├── run_server.sh        ← Startup script
│
├── modules/             ← Research modules
│   ├── youtube.py       ← YouTube search & transcripts
│   ├── twitter.py       ← Twitter/Reddit research
│   └── government.py    ← Gov services & news
│
├── FASTAPI_README.md    ← Full documentation
└── QUICKSTART.md        ← This file
```

## 🎯 Next Steps

1. **Test the API**: Open http://localhost:8000/docs in browser
2. **Try examples**: Use the sample requests above
3. **Read full docs**: See FASTAPI_README.md for detailed guide
4. **Customize**: Edit modules/ files to add more features

## 💡 Tips for Research

### YouTube
- Enable subtitles (CC button) on videos
- Read description for additional links
- Check comments for community insights
- Note timestamps for important sections

### Twitter/X
- Follow official govt accounts (@GovernmentofIndia, etc)
- Search hashtags like #IndiaPolicy
- Read replies for detailed discussions
- Check links shared in tweets

### News
- Compare articles from multiple outlets
- Check publication dates
- Verify with government portals
- Look for official statements

### Government Services
- Use official portals only
- Bookmark important pages
- Check for email notifications
- Save PDFs of documents

## 🆘 Getting Help

### Check Logs
```bash
# Tail server logs
tail -f /tmp/zen_server.log
```

### API Documentation
- Interactive: http://localhost:8000/docs
- Alternative: http://localhost:8000/redoc

### Test a Specific Endpoint
```bash
curl -i "http://localhost:8000/api/youtube/resources"
```

---

You're all set! 🎉 Start researching with the Zen Research Server!
