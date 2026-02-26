#!/bin/bash
# Quick start script for Zen Research MCP Remote Connector

set -e

echo "🚀 Zen Research MCP - Remote Connector Setup"
echo "=============================================="
echo ""

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first:"
    echo "   https://docker.com/products/docker-desktop"
    exit 1
fi

echo "✓ Docker found"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install it."
    exit 1
fi

echo "✓ Docker Compose found"
echo ""

# Check .env file
if [ ! -f .env ]; then
    echo "⚠️  .env file not found"
    echo "📋 Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "⚠️  Please edit .env and add your API keys:"
    echo "   YOUTUBE_API_KEY=..."
    echo "   REDDIT_CLIENT_ID=..."
    echo "   REDDIT_CLIENT_SECRET=..."
    echo "   TWITTER_BEARER_TOKEN=..."
    echo ""
    echo "Then run: ./start.sh"
    exit 1
fi

echo "✓ .env file found"
echo ""

# Build and start
echo "📦 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Starting Zen Research MCP Connector..."
docker-compose up -d

echo ""
echo "✅ Connector started!"
echo ""
echo "📊 Next steps:"
echo ""
echo "1️⃣  Check logs:"
echo "    docker-compose logs -f zen-mcp-connector"
echo ""
echo "2️⃣  Test API:"
echo "    curl http://localhost:8000/api/health"
echo ""
echo "3️⃣  Connect to Claude:"
echo "    Edit ~/.config/claude_desktop_config.json"
echo "    Add remote MCP server pointing to http://localhost:8000"
echo ""
echo "4️⃣  Stop container:"
echo "    docker-compose down"
echo ""
