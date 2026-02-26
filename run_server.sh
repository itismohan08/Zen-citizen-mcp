#!/bin/bash
# Run Zen Research Server - FastAPI Version

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  Zen Research Server - FastAPI v2.0     ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  .env file not found${NC}"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo -e "${YELLOW}Please edit .env and add your YouTube API key${NC}"
    echo
fi

# Check virtual environment
if [ ! -d ".venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python -m venv .venv
fi

# Activate virtual environment
echo -e "${GREEN}✓ Activating virtual environment${NC}"
source .venv/bin/activate

# Install/update dependencies
echo -e "${GREEN}✓ Checking dependencies${NC}"
pip install -q -r requirements.txt

echo
echo -e "${GREEN}✓ All systems ready!${NC}"
echo
echo -e "${BLUE}Starting server...${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo

# Run the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

echo
echo -e "${BLUE}Server stopped${NC}"
