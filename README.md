# Zen MCP Server - Indian Government Services & Research Assistant

A Model Context Protocol (MCP) server for comprehensive research on Indian government services, news, Twitter/X, and YouTube content.

## What is MCP?

The Model Context Protocol (MCP) is an open-source standard that provides a unified way to connect AI applications like Claude to external systems, tools, and data sources. Think of it as a USB-C port for AI applications.

## Features

- **Government Services Research**: Search official Indian government portals and services
- **News & Social Media**: Find news articles, tweets, and social media discussions
- **YouTube Integration**: Search and extract YouTube video information and transcripts
- **Comprehensive Research**: Combined research tool that gathers data from all sources
- **Bibliography Generation**: Create structured references and citations
- **Production Ready**: Logging, error handling, and best practices included
- **VS Code Integration**: Easy debugging and testing in VS Code

## Available Tools

### 1. `search_government_services(query, service_type)`
Search for Indian government services information
- **Parameters**: Query text and service type (general, pension, passport, business, education, health)
- **Returns**: Official government portals and links

### 2. `search_news_and_tweets(query, source)`
Find news articles and social media content
- **Parameters**: Query text and source (all, news, tweets, discussions)
- **Returns**: News outlets and social media platforms with search links

### 3. `search_youtube_videos(query, max_results)`
Search YouTube videos with metadata and extraction guides
- **Parameters**: Query and max results (up to 50)
- **Returns**: YouTube search links and video extraction instructions

### 4. `extract_youtube_transcript(video_url, search_keywords)`
Extract YouTube video transcripts and metadata
- **Parameters**: YouTube URL and keywords to search
- **Returns**: Transcript extraction tools and methods

### 5. `research_query(query, research_depth)`
Comprehensive research combining all sources
- **Parameters**: Query and depth (quick, standard, comprehensive)
- **Returns**: Multi-sectional research results with cross-references

### 6. `generate_research_bibliography(query, sources)`
Generate structured bibliography and reference links
- **Parameters**: Topic and source types
- **Returns**: Organized citations and reference links

## Available Resources

### `zen://india-government-guide`
Complete guide to Indian government services portals and research methods

### `zen://research-tips`
Tips for conducting comprehensive research with cross-referencing

## Quick Start

### Installation
```bash
# Using uv (recommended)
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt

# Or using pip
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run the Server
```bash
uv run server.py
# or
python server.py
```

### Connect to Claude for Desktop
Update `~/.config/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "zen-mcp-server": {
      "command": "/Users/mohan/.pyenv/shims/uv",
      "args": [
        "--directory",
        "/absolute/path/to/zen-mcp-v1",
        "run",
        "server.py"
      ]
    }
  }
}
```

## Usage Examples

Once connected to Claude for Desktop, try these queries:

**Government Services:**
- "Find information about Indian passport services"
- "What are the health services under the Indian government?"
- "Give me details about business registration in India"

**News & Trends:**
- "Find latest news about digital transformation in India"
- "What are people discussing on X about government policies?"
- "Search for news on education reforms"

**Video Research:**
- "Search for YouTube videos about Indian government schemes"
- "Find educational content about government services"
- "Look for expert discussions on YouTube about X policy"

**Comprehensive Research:**
- "Conduct comprehensive research on Indian government health services"
- "Research available pension schemes from official sources, news, and videos"
- "Gather information about startup incentives from government, news, tweets, and YouTube"

## Project Structure

```
zen-mcp-v1/
├── server.py                    # Main MCP server with research tools
├── pyproject.toml               # Project configuration
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── .vscode/
│   └── mcp.json                # VS Code MCP configuration
└── .github/
    └── copilot-instructions.md # Development guide
```

## Dependencies

- **mcp[cli]**: Model Context Protocol framework
- **httpx**: Async HTTP client for web requests
- **beautifulsoup4**: HTML parsing and web scraping
- **youtube-transcript-api**: YouTube transcript extraction

## Development

### Adding New Research Tools
Edit `server.py` and add new functions with the `@mcp.tool()` decorator:

```python
@mcp.tool()
async def my_research_tool(query: str) -> dict[str, Any]:
    """Description of research tool."""
    logger.info(f"Processing: {query}")
    # Implementation here
    return {...}
```

### Running Tests
```bash
pytest
```

### Formatting Code
```bash
black server.py
```

## Important Notes

⚠️ **For STDIO-based servers**: Never write to stdout directly. Use logging module or `print(..., file=sys.stderr)`.

## How to Extract Information

### YouTube Videos
1. **Get Transcripts**: Enable CC subtitles and use transcript tools
2. **Extract Summaries**: Use tools like CapCut or manual note-taking
3. **Search Keywords**: Use Ctrl+F in transcript for specific topics
4. **Note Timestamps**: Record MM:SS format for important sections

### News Articles
1. **Cross-reference**: Check multiple news outlets
2. **Verify dates**: Ensure information is current
3. **Check sources**: Look for official statements and press releases

### Social Media
1. **Follow official accounts**: Get verified information directly
2. **Read discussions**: Understand community perspectives
3. **Check credibility**: Verify source reliability

## Documentation

- [MCP Official Documentation](https://modelcontextprotocol.io/)
- [Python SDK GitHub](https://github.com/modelcontextprotocol/python-sdk)
- [Build Server Tutorial](https://modelcontextprotocol.io/docs/develop/build-server)
- [Debugging Guide](https://modelcontextprotocol.io/legacy/tools/debugging)

## License

MIT

## Support

For issues and questions:
1. Check the [MCP Debugging Guide](https://modelcontextprotocol.io/legacy/tools/debugging)
2. Review server logs: `tail -F ~/Library/Logs/Claude/mcp-server-zen-mcp-server.log`
3. Test with MCP Inspector for direct tool testing
