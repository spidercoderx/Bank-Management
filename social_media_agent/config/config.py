"""
Configuration Management
Loads and manages configuration from environment variables and config files
"""

import os
from pathlib import Path
from typing import Dict, List, Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """
    Central configuration class for the Social Media Agent
    """

    # Base paths
    BASE_DIR = Path(__file__).parent.parent
    CONFIG_DIR = BASE_DIR / "config"
    OUTPUT_DIR = BASE_DIR / os.getenv("OUTPUT_DIR", "output")
    ASSETS_DIR = BASE_DIR / os.getenv("ASSETS_DIR", "assets")
    LOGS_DIR = BASE_DIR / os.getenv("LOGS_DIR", "logs")

    # Create directories if they don't exist
    for directory in [OUTPUT_DIR, ASSETS_DIR, LOGS_DIR, CONFIG_DIR]:
        directory.mkdir(exist_ok=True)

    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

    # YouTube Configuration
    YOUTUBE_CREDENTIALS = str(CONFIG_DIR / "youtube_credentials.json")
    YOUTUBE_TOKEN = str(CONFIG_DIR / "youtube_token.pickle")

    # Instagram Configuration
    INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME", "")
    INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD", "")
    INSTAGRAM_SESSION = str(CONFIG_DIR / "instagram_session.json")

    # TikTok Configuration
    TIKTOK_USERNAME = os.getenv("TIKTOK_USERNAME", "")
    TIKTOK_PASSWORD = os.getenv("TIKTOK_PASSWORD", "")
    TIKTOK_COOKIES = str(CONFIG_DIR / "tiktok_cookies.json")
    TIKTOK_ACCESS_TOKEN = os.getenv("TIKTOK_ACCESS_TOKEN", "")

    # Twitter Configuration
    TWITTER_API_KEY = os.getenv("TWITTER_API_KEY", "")
    TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET", "")
    TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN", "")
    TWITTER_ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET", "")

    # Agent Configuration
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "6"))
    VIDEOS_PER_RUN = int(os.getenv("VIDEOS_PER_RUN", "1"))
    VIDEO_STYLE = os.getenv("VIDEO_STYLE", "modern")
    VIDEO_DURATION = int(os.getenv("VIDEO_DURATION", "60"))
    AUTO_POST = os.getenv("AUTO_POST", "false").lower() == "true"

    # Target platforms
    TARGET_PLATFORMS = [
        p.strip() for p in os.getenv("TARGET_PLATFORMS", "youtube,instagram,tiktok").split(",")
    ]

    # Content categories
    CONTENT_CATEGORIES = [
        c.strip() for c in os.getenv("CONTENT_CATEGORIES", "technology,entertainment").split(",")
    ]

    # Video specifications for different platforms
    PLATFORM_SPECS = {
        "youtube": {
            "width": 1920,
            "height": 1080,
            "fps": 30,
            "max_duration": 3600,
            "aspect_ratio": "16:9"
        },
        "instagram": {
            "width": 1080,
            "height": 1920,
            "fps": 30,
            "max_duration": 90,
            "aspect_ratio": "9:16"
        },
        "tiktok": {
            "width": 1080,
            "height": 1920,
            "fps": 30,
            "max_duration": 180,
            "aspect_ratio": "9:16"
        },
        "twitter": {
            "width": 1280,
            "height": 720,
            "fps": 30,
            "max_duration": 140,
            "aspect_ratio": "16:9"
        }
    }

    # Trending sources configuration
    TRENDING_SOURCES = {
        "google_trends": True,
        "reddit": True,
        "youtube": True,
        "twitter": bool(TWITTER_API_KEY)
    }

    @classmethod
    def validate(cls) -> Dict[str, bool]:
        """
        Validate configuration settings

        Returns:
            Dictionary with validation results for each platform
        """
        validation = {
            "openai": bool(cls.OPENAI_API_KEY),
            "youtube": os.path.exists(cls.YOUTUBE_CREDENTIALS),
            "instagram": bool(cls.INSTAGRAM_USERNAME and cls.INSTAGRAM_PASSWORD),
            "tiktok": bool(cls.TIKTOK_USERNAME and cls.TIKTOK_PASSWORD),
            "twitter": bool(cls.TWITTER_API_KEY and cls.TWITTER_API_SECRET)
        }

        return validation

    @classmethod
    def get_enabled_platforms(cls) -> List[str]:
        """
        Get list of platforms that are properly configured

        Returns:
            List of enabled platform names
        """
        validation = cls.validate()
        enabled = []

        for platform in cls.TARGET_PLATFORMS:
            if platform in validation and validation[platform]:
                enabled.append(platform)

        return enabled

    @classmethod
    def print_status(cls):
        """Print configuration status"""
        print("\n" + "="*60)
        print("SOCIAL MEDIA AGENT - Configuration Status")
        print("="*60)

        validation = cls.validate()

        print("\nAPI Keys & Credentials:")
        print(f"  OpenAI API:        {'✓ Configured' if validation['openai'] else '✗ Missing'}")
        print(f"  YouTube:           {'✓ Configured' if validation['youtube'] else '✗ Missing'}")
        print(f"  Instagram:         {'✓ Configured' if validation['instagram'] else '✗ Missing'}")
        print(f"  TikTok:            {'✓ Configured' if validation['tiktok'] else '✗ Missing'}")
        print(f"  Twitter:           {'✓ Configured' if validation['twitter'] else '✗ Missing'}")

        print("\nAgent Settings:")
        print(f"  Check Interval:    Every {cls.CHECK_INTERVAL} hours")
        print(f"  Videos Per Run:    {cls.VIDEOS_PER_RUN}")
        print(f"  Video Style:       {cls.VIDEO_STYLE}")
        print(f"  Video Duration:    {cls.VIDEO_DURATION} seconds")
        print(f"  Auto Post:         {'Enabled' if cls.AUTO_POST else 'Disabled'}")

        print("\nTarget Platforms:")
        for platform in cls.TARGET_PLATFORMS:
            status = "✓" if platform in cls.get_enabled_platforms() else "✗"
            print(f"  {status} {platform.title()}")

        print("\nContent Categories:")
        for category in cls.CONTENT_CATEGORIES:
            print(f"  - {category.title()}")

        print("\nDirectories:")
        print(f"  Output:  {cls.OUTPUT_DIR}")
        print(f"  Assets:  {cls.ASSETS_DIR}")
        print(f"  Logs:    {cls.LOGS_DIR}")
        print("="*60 + "\n")


if __name__ == "__main__":
    # Test configuration
    Config.print_status()

    # Validate
    validation = Config.validate()
    enabled = Config.get_enabled_platforms()

    if enabled:
        print(f"\nReady to post to: {', '.join(enabled)}")
    else:
        print("\nNo platforms configured. Please set up credentials in .env file")
