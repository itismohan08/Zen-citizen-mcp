# Zen MCP Server - Indian Government Services & Research Assistant

## Overview
This is a Model Context Protocol (MCP) server built with Python that specializes in research on Indian government services, news, social media, and YouTube content. MCP provides a standardized way to connect AI applications to external systems, tools, and data sources.

## Documentation
- **MCP Framework**: https://modelcontextprotocol.io/
- **Python SDK**: https://github.com/modelcontextprotocol/python-sdk
- **Build Server Guide**: https://modelcontextprotocol.io/docs/develop/build-server
- **Debugging Guide**: https://modelcontextprotocol.io/legacy/tools/debugging

## Project Structure
```
zen-mcp-v1/
├── server.py              # Main MCP server with research tools
├── pyproject.toml         # Project configuration and dependencies
├── requirements.txt       # Python dependencies
├── .vscode/
│   └── mcp.json          # VS Code MCP server configuration
└── .github/
    └── copilot-instructions.md  # This file
```

## Research Tools

### Government Services Tools
- `search_government_services()` - Access official Indian government portals
- `search_news_and_tweets()` - Find news and social media content
- `search_youtube_videos()` - Search YouTube with extraction guides
- `extract_youtube_transcript()` - Get transcripts and metadata
- `research_query()` - Comprehensive research across all sources
- `generate_research_bibliography()` - Create citations and references

### Resources
- `zen://india-government-guide` - Guide to government services
- `zen://research-tips` - Tips for effective research

## Getting Started

### Prerequisites
- Python 3.10 or higher
- `uv` package manager (recommended) or `pip`

### Installation with uv (Recommended)
```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate  # Windows

# Install dependencies
uv pip install -r requirements.txt
```

### Installation with pip
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

### Development Mode
```bash
# With uv
uv run server.py

# With Python
python server.py
```

### Debug Mode in VS Code
1. Open the project in VS Code
2. Press `F5` or go to Run → Start Debugging
3. The server will start and listen for MCP client connections

## Core Concepts

### Tools
Functions exposed by the server that LLMs can call. Research-focused tools include:

1. **search_government_services(query, service_type)**
   - Searches official Indian government portals
   - Service types: general, pension, passport, business, education, health
   
2. **search_news_and_tweets(query, source)**
   - Finds news and social media content
   - Sources: all, news, tweets, discussions

3. **search_youtube_videos(query, max_results)**
   - Searches YouTube with extraction instructions
   - Returns video search URLs and metadata guidelines

4. **extract_youtube_transcript(video_url, search_keywords)**
   - Provides transcript extraction tools
   - Includes methods for getting captions and summaries

5. **research_query(query, research_depth)**
   - Comprehensive research combining all sources
   - Depth levels: quick, standard, comprehensive

6. **generate_research_bibliography(query, sources)**
   - Creates structured bibliography
   - Includes citation formats and export options

### Resources
File-like data that clients can read:
- `zen://india-government-guide` - Government services research guide
- `zen://research-tips` - Best practices for research

### Prompts
Pre-written templates for specific tasks (can be added as needed)

## Adding New Research Tools

Edit `server.py` and add a new function decorated with `@mcp.tool()`:

```python
@mcp.tool()
async def my_research_tool(query: str) -> dict[str, Any]:
    """Description of research tool.
    
    Args:
        query: Research query
    
    Returns:
        Research results dictionary
    """
    logger.info(f"Processing: {query}")
    # Your implementation here
    return {
        "query": query,
        "results": [...],
        "sources": [...]
    }
```

## Important Guidelines

### Logging
⚠️ **IMPORTANT**: For STDIO-based MCP servers, **never write to stdout**. This corrupts JSON-RPC messages.
- ✅ Use logging module (configured to stderr)
- ✅ Use `print(..., file=sys.stderr)`
- ❌ Do NOT use `print()` without `file=sys.stderr`

### Error Handling
- Catch exceptions and log them
- Return meaningful error messages
- Provide fallback data when APIs fail

### Web Requests
- Always use timeouts to prevent hanging
- Handle network errors gracefully
- Include User-Agent headers
- Respect rate limits

## Testing

### Using MCP Inspector
```bash
# Install inspector
npm install -g @modelcontextprotocol/inspector

# Run it
mcp-inspector

# Connect to your server with the command and args
```

### Manual Testing
Create a test file `test_server.py`:
```python
import pytest
from server import search_government_services, research_query

@pytest.mark.asyncio
async def test_gov_search():
    result = await search_government_services("health")
    assert "sources" in result

@pytest.mark.asyncio
async def test_research():
    result = await research_query("Indian health services")
    assert "research_sections" in result

# Run tests with: pytest
```

## Connecting to Claude for Desktop

1. Update `~/.config/claude_desktop_config.json` (use absolute path to uv):
```json
{
  "mcpServers": {
    "zen-mcp-server": {
      "command": "/Users/mohan/.pyenv/shims/uv",
      "args": [
        "--directory",
        "/Users/mohan/Documents/4GoodAi/Zen_citizen/zen-mcp-v1",
        "run",
        "server.py"
      ]
    }
  }
}
```

2. Restart Claude for Desktop
3. Look for the "Add files, connectors, and more" icon to see available tools

## Debugging

### Enable Debug Logging
Modify `server.py`:
```python
logging.basicConfig(
    level=logging.DEBUG,  # Change to DEBUG
    ...
)
```

### View Server Logs
```bash
# Real-time logs from Claude Desktop
tail -n 20 -F ~/Library/Logs/Claude/mcp-server-zen-mcp-server.log
```

### Common Issues

**Server disconnected:**
- Check that uv command path is absolute (not relative)
- Verify PATH includes all required locations
- Review logs for startup errors

**Tools not showing:**
- Restart Claude for Desktop completely
- Check server logs for initialization errors
- Test with MCP Inspector first

**Network errors:**
- Check timeout values
- Verify internet connectivity
- Handle API failures gracefully

## Best Practices

### Research Quality
1. **Cross-reference** multiple sources
2. **Verify dates** for currency of information
3. **Check credibility** of sources
4. **Document references** properly

### Code Quality
- Use type hints throughout
- Add comprehensive docstrings
- Log important operations
- Handle errors gracefully
- Test edge cases

### Performance
- Set reasonable timeouts
- Cache when appropriate
- Batch requests when possible
- Monitor resource usage

## Resources
- [MCP Specification](https://modelcontextprotocol.io/docs/learn/architecture)
- [Python SDK Documentation](https://github.com/modelcontextprotocol/python-sdk)
- [Example Servers](https://modelcontextprotocol.io/examples)
- [Debugging Guide](https://modelcontextprotocol.io/legacy/tools/debugging)
- [Indian Government Portal](https://www.india.gov.in/)
- [MyGov Platform](https://www.mygov.in/)
