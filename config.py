"""Configuration for Zen Research Server."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # Server settings
    app_name: str = "Zen Research Server"
    debug: bool = False
    version: str = "2.0.0"
    
    # YouTube API
    youtube_api_key: Optional[str] = None
    
    # Reddit API
    reddit_client_id: Optional[str] = None
    reddit_client_secret: Optional[str] = None
    reddit_user_agent: str = "ZenResearch/1.0"
    
    # Twitter API
    twitter_bearer_token: Optional[str] = None
    
    # API timeouts and limits
    request_timeout: int = 30
    max_results: int = 50
    
    # Research engine settings
    log_level: str = "INFO"
    min_credibility_threshold: float = 0.5
    max_results_per_source: int = 10
    
    # Database settings (optional)
    database_url: Optional[str] = None
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = False


settings = Settings()
