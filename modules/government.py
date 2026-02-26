"""Government services and news research module."""

import logging
from typing import Optional, List, Dict, Any

from utils import logger

logger = logging.getLogger(__name__)


async def search_government_services(query: str, service_type: str = "general") -> Dict[str, Any]:
    """Search Indian government services."""
    logger.info(f"Searching government services: {query} (type: {service_type})")
    
    gov_portals = {
        "general": {
            "url": "https://www.india.gov.in/",
            "title": "National Portal of India",
            "description": "Official government portal for all services"
        },
        "pension": {
            "url": "https://pensionersportal.gov.in/",
            "title": "Pensioners Portal",
            "description": "Services for pensioners"
        },
        "passport": {
            "url": "https://passport.gov.in/",
            "title": "Passport India",
            "description": "Apply and track passport applications"
        },
        "business": {
            "url": "https://www.startupindia.gov.in/",
            "title": "Startup India Portal",
            "description": "Business registration and support"
        },
        "education": {
            "url": "https://www.education.gov.in/",
            "title": "National Portal of Education",
            "description": "Educational services and scholarships"
        },
        "health": {
            "url": "https://www.mohfw.gov.in/",
            "title": "Ministry of Health & Family Welfare",
            "description": "Health services and insurance schemes"
        }
    }
    
    portal = gov_portals.get(service_type, gov_portals["general"])
    
    # Format for Claude to display as links
    formatted_sources = []
    for item in [portal] + [
        {
            "url": "https://www.india.gov.in/",
            "title": "India Government Portal",
            "description": "Official government portal for all services"
        },
        {
            "url": "https://www.mygov.in/",
            "title": "MyGov",
            "description": "Citizen engagement platform"
        },
        {
            "url": "https://www.digitalindia.gov.in/",
            "title": "Digital India",
            "description": "Digital services and initiatives"
        }
    ]:
        formatted_sources.append(f"• **{item['title']}**: {item['url']}\n  {item['description']}")
    
    return {
        "query": query,
        "service_type": service_type,
        "results_prompt": f"Here are official government resources for '{query}':",
        "primary_resource": f"**{portal['title']}**\nURL: {portal['url']}\n{portal['description']}",
        "other_resources": "\n".join(formatted_sources),
        "search_instruction": f"Visit these official portals and search for '{query}' to find the specific service you need."
    }


async def search_news(query: str) -> Dict[str, Any]:
    """Search for news articles."""
    logger.info(f"Searching news for: {query}")
    
    news_outlets = [
        {
            "name": "Google News",
            "url": f"https://news.google.com/search?q={query}",
            "description": "Aggregated news from all major outlets"
        },
        {
            "name": "The Times of India",
            "url": f"https://timesofindia.indiatimes.com/home/search-results.cms?query={query}",
            "description": "Leading Indian newspaper"
        },
        {
            "name": "The Hindu",
            "url": f"https://www.thehindu.com/search/?q={query}",
            "description": "Major Indian newspaper"
        },
        {
            "name": "NDTV",
            "url": f"https://www.ndtv.com/search?query={query}",
            "description": "News network"
        },
        {
            "name": "India Today",
            "url": f"https://www.indiatoday.in/search?query={query}",
            "description": "News magazine and portal"
        },
        {
            "name": "The Indian Express",
            "url": f"https://indianexpress.com/?s={query}",
            "description": "Major Indian newspaper"
        }
    ]
    
    # Format sources for Claude to display
    formatted_sources = []
    for outlet in news_outlets:
        formatted_sources.append(f"• **{outlet['name']}**: {outlet['url']}\n  {outlet['description']}")
    
    return {
        "query": query,
        "results_prompt": f"Here are news sources for '{query}':",
        "search_outlets": "\n".join(formatted_sources),
        "how_to_use": "Click on any link above to search that news outlet, or copy the URL into your browser.",
        "tips": [
            "Check publication date for recent news",
            "Compare sources to verify information",
            "Look for official statements and government sources",
            "Read comments to understand different perspectives"
        ]
    }


def create_government_resource_list() -> Dict[str, Any]:
    """Get list of government resources."""
    
    ministries_list = [
        ("National Portal of India", "https://www.india.gov.in/"),
        ("Ministry of Finance", "https://www.indiabudget.gov.in/"),
        ("Ministry of Education", "https://www.education.gov.in/"),
        ("Ministry of Health & Family Welfare", "https://www.mohfw.gov.in/"),
        ("Ministry of Labour and Employment", "https://labour.gov.in/"),
        ("Ministry of Agriculture & Farmers Welfare", "https://agricoop.nic.in/"),
        ("Ministry of Commerce & Industry", "https://commerce.gov.in/"),
        ("Ministry of Social Justice", "https://socialjustice.gov.in/"),
        ("Ministry of Rural Development", "https://rural.gov.in/")
    ]
    
    citizen_platforms_list = [
        ("MyGov - Citizen Services", "https://www.mygov.in/"),
        ("Digital India", "https://www.digitalindia.gov.in/"),
        ("Startup India", "https://www.startupindia.gov.in/"),
        ("Make in India", "https://www.makeinindia.com/"),
        ("Skill India", "https://www.skillindia.gov.in/")
    ]
    
    formatted_ministries = "\n".join([f"• **{name}**: {url}" for name, url in ministries_list])
    formatted_platforms = "\n".join([f"• **{name}**: {url}" for name, url in citizen_platforms_list])
    
    return {
        "name": "Government Resources",
        "type": "government",
        "description": "Official India government portals and services",
        "ministries_section": "**Ministry & Department Portals**:\n" + formatted_ministries,
        "citizen_platforms_section": "**Citizen Services & Initiatives**:\n" + formatted_platforms,
        "access_instructions": [
            "1. Copy the URL and open it in your browser",
            "2. Look for the search bar to find specific services",
            "3. Check for 'Services' or 'Citizens' menu option",
            "4. Download required forms from the portal",
            "5. Follow the official process provided"
        ]
    }


def create_news_resource_list() -> Dict[str, Any]:
    """Get list of news resources."""
    
    news_outlets = [
        ("The Times of India", "https://timesofindia.indiatimes.com/"),
        ("The Hindu", "https://www.thehindu.com/"),
        ("NDTV", "https://www.ndtv.com/"),
        ("India Today", "https://www.indiatoday.in/"),
        ("The Indian Express", "https://indianexpress.com/"),
        ("Hindustan Times", "https://www.hindustantimes.com/"),
        ("Deccan Chronicle", "https://www.deccanchronicle.com/"),
        ("The Telegraph", "https://www.telegraphindia.com/"),
        ("BBC News India", "https://www.bbc.com/news/world/india"),
        ("Reuters India", "https://www.reuters.com/world/india/")
    ]
    
    news_categories = [
        ("Business News", "https://www.thehindu.com/business/"),
        ("Politics", "https://www.thehindu.com/politics/"),
        ("Technology", "https://www.thehindu.com/sci-tech/"),
        ("Education", "https://www.thehindu.com/education/"),
        ("Sports", "https://www.thehindu.com/sport/"),
        ("Health", "https://www.thehindu.com/health/")
    ]
    
    formatted_outlets = "\n".join([f"• **{name}**: {url}" for name, url in news_outlets])
    formatted_categories = "\n".join([f"• **{name}**: {url}" for name, url in news_categories])
    
    return {
        "name": "News Resources",
        "type": "news",
        "description": "Major news outlets in India",
        "major_outlets_section": "**Major News Outlets**:\n" + formatted_outlets,
        "news_categories_section": "**News Categories**:\n" + formatted_categories,
        "how_to_search": [
            "1. Click on any news outlet link above",
            "2. Use the search bar on that outlet's website",
            "3. Filter by date, topic, or category",
            "4. Read multiple sources to verify information",
            "5. Check the publication date"
        ]
    }
