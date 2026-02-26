# Zen Research Server - FastAPI Version

A comprehensive FastAPI-based research server for Indian government services, news, Twitter/X discussions, and YouTube content with automatic video summarization.

## Features

✅ **FastAPI** - Modern, fast web framework with automatic interactive docs  
✅ **YouTube Integration** - Search and extract video transcripts with AI summarization  
✅ **Multiple Video Summaries** - Individual and global summaries of video content  
✅ **Important Points Extraction** - Automatic extraction of key points from videos  
✅ **Modular Code** - Separate modules for YouTube, Twitter, and Government services  
✅ **Social Media Research** - Twitter/X and Reddit discussion integration  
✅ **Government Services** - Official portals and services information  
✅ **News Research** - Multiple news source aggregation  
✅ **Resources Management** - Organized resource lists for each research type  
✅ **Comprehensive Research** - Combined research across all sources  

## Project Structure

```
zen-mcp-v1/
├── main.py                    # FastAPI application (core server)
├── config.py                  # Configuration settings
├── models.py                  # Pydantic data models
├── utils.py                   # Utility functions
├── modules/
│   ├── __init__.py
│   ├── youtube.py             # YouTube research tools
│   ├── twitter.py             # Twitter/X and Reddit tools
│   └── government.py          # Government services & news
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create this)
└── README.md                  # This file
```

## Installation

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# .env file
YOUTUBE_API_KEY=your_youtube_api_key_here
DEBUG=true
```

**Get YouTube API Key:**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable YouTube Data API v3
4. Create an API key credential
5. Paste the key in `.env`

## Running the Server

### Development Mode

```bash
# Using Python directly
python -m uvicorn main:app --reload

# Or run main.py
python main.py
```

Server will be available at: `http://localhost:8000`

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

### Interactive Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Available Endpoints

### YouTube Research

```bash
# Search YouTube videos
GET /api/youtube/search?query=indian-government-schemes&max_results=10

# Get video transcript
GET /api/youtube/transcript?video_id=dQw4w9WgXcQ&search_keywords=policy

# Summarize a video
POST /api/youtube/summarize?video_id=dQw4w9WgXcQ&title=Government%20Schemes&channel=MyGov

# Get YouTube resources
GET /api/youtube/resources
```

### Twitter/X and Social Media

```bash
# Search Twitter
GET /api/twitter/search?query=indian+government+policy

# Search Reddit
GET /api/reddit/search?query=government+services

# Get social media resources
GET /api/social-media/resources

# Get discussion insights
GET /api/social-media/insights?platform=twitter&query=digital+india
```

### Government Services and News

```bash
# Search government services
GET /api/government/services?query=passport&service_type=passport

# Get government resources
GET /api/government/resources

# Search news
GET /api/news/search?query=policy+reform

# Get news resources
GET /api/news/resources
```

### Comprehensive Research

```bash
# Conduct comprehensive research
POST /api/research/comprehensive?query=health+services&include_videos=true&include_news=true&include_social=true&include_government=true&research_depth=comprehensive
```

### Resources

```bash
# Get all resources
GET /api/resources/all

# Get specific resource type
GET /api/resources/by-type/youtube
GET /api/resources/by-type/twitter
GET /api/resources/by-type/government
GET /api/resources/by-type/news
```

### Health Check

```bash
GET /health
```

## Usage Examples

### Example 1: Search and Summarize YouTube Videos

```bash
# Start by searching
curl "http://localhost:8000/api/youtube/search?query=Indian%20government%20schemes&max_results=5"

# Then summarize a specific video
curl -X POST "http://localhost:8000/api/youtube/summarize?video_id=VIDEO_ID&title=Government%20Schemes&channel=MyGov"
```

### Example 2: Comprehensive Research

```bash
curl -X POST "http://localhost:8000/api/research/comprehensive?query=digital%20india%20initiative&research_depth=comprehensive"
```

This will:
- Search YouTube for videos about Digital India
- Find news articles from major outlets
- Check Twitter/X discussions
- Get government portal information
- Return all resources organized by type

### Example 3: Get Resources by Type

```bash
# Get YouTube research tools
curl "http://localhost:8000/api/resources/by-type/youtube"

# Get social media research tools
curl "http://localhost:8000/api/resources/by-type/social_media"
```

## Key Features Explained

### Video Summarization

For each YouTube video, the server can:
1. **Extract Transcript** - Get full video transcript with timestamps
2. **Generate Summary** - Create concise summary of video content
3. **Extract Key Points** - Identify 5 most important points
4. **Create Global Summary** - Combine multiple video summaries

### Modular Architecture

Each research type is in its own module:

- **`youtube.py`** - Video search, transcripts, summaries
- **`twitter.py`** - Twitter/X and Reddit discussion extraction
- **`government.py`** - Government services and news sources

### Resource Management

Each module provides:
- Search functionality
- Resource lists with metadata
- Extraction instructions
- How-to guides

## Configuration

Edit `config.py` to modify:

```python
# Request timeout (seconds)
request_timeout: int = 30

# Maximum results per search
max_results: int = 50

# YouTube API key
youtube_api_key: Optional[str] = None
```

## Data Models

The server uses Pydantic models for type safety:

- `VideoMetadata` - Video information
- `VideoSummary` - Video summary with key points
- `VideoTranscript` - Transcript data
- `ResearchReport` - Complete research report
- `NewsArticle` - News article information
- `TwitterPost` - Social media post data

## Logging

Logs are written to stderr and include:
- Request processing
- API calls
- Errors and exceptions
- Performance metrics

Monitor logs during development:

```bash
tail -f /var/log/zen-research-server.log
```

## Best Practices

### For YouTube Research
1. Enable subtitles for non-English videos
2. Check video descriptions for additional links
3. Read top comments for community insights
4. Note timestamps for important sections

### For Social Media Research
1. Follow verified accounts for reliable information
2. Cross-check facts from multiple sources
3. Check publication dates
4. Read detailed comment threads

### For Government Services
1. Use official portals only
2. Verify information with multiple ministries
3. Check for latest updates
4. Save PDFs of official documents

## Frontend Integration

Example using Python requests:

```python
import requests

# Comprehensive research
response = requests.post(
    "http://localhost:8000/api/research/comprehensive",
    params={
        "query": "Indian health services",
        "research_depth": "comprehensive"
    }
)

research_data = response.json()

# Access YouTube videos
videos = research_data["resources"]["youtube"]

# Access government services
government = research_data["resources"]["government"]

# Access social media discussion
social_media = research_data["resources"]["social_media"]
```

## Troubleshooting

### YouTube API Issues

```
Error: YouTube API key not found
Solution: Set YOUTUBE_API_KEY in .env file
```

### Transcript Extraction Fails

```
Error: Could not extract transcript
Solution: 
- Video may not have subtitles enabled
- Try manual extraction through YouTube website
- Check video CC settings
```

### Server Won't Start

```
Error: Address already in use
Solution: Kill process on port 8000: lsof -ti:8000 | xargs kill -9
```

## Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **httpx** - Async HTTP client
- **beautifulsoup4** - HTML parsing
- **pydantic** - Data validation
- **youtube-transcript-api** - YouTube transcript extraction
- **google-auth-oauthlib** - Google authentication
- **google-api-python-client** - Google APIs

## Next Steps

1. **Add Database** - Store research results in PostgreSQL/MongoDB
2. **Add Caching** - Cache transcripts and summaries with Redis
3. **Add Frontend** - Build web UI with React/Vue
4. **Add Authentication** - Secure endpoints with JWT
5. **Add Rate Limiting** - Prevent abuse with rate limiters
6. **Deploy** - Deploy to AWS Lambda, Google Cloud Run, or Heroku

## License

MIT

## Support

For issues:
1. Check `/health` endpoint
2. Review logs in stderr
3. Verify API keys in `.env`
4. Check YouTube video accessibility
5. Try with different search queries

## Contributing

Contributions welcome! Areas to enhance:
- Better video summarization algorithms
- More news sources
- Additional social media platforms
- Advanced filtering and search
- Performance optimization
