import os
from typing import Dict, Any


class Config:
    """Configuration class to manage application settings."""

    # LinkedIn URLs
    BASE_URL = "https://www.linkedin.com"
    LOGIN_URL = "https://www.linkedin.com/login"
    JOBS_URL = "https://www.linkedin.com/jobs/search"

    # Default search parameters
    DEFAULT_SEARCH_KEYWORDS = [
        "data engineer",
        "software engineer",
        "python developer",
        "machine learning engineer",
    ]

    DEFAULT_LOCATIONS = [
        "Brasil",
        "Brazil",
        "Espirito Santo",
        "Espirito Santo Serra",
        "Espirito Santo Vitória",
        "Espirito Santo Vila Velha",
    ]

    # Scraping settings
    SCRAPE_DELAY = int(os.getenv("SCRAPE_DELAY", 2))  # seconds between requests
    MAX_PAGES = int(os.getenv("MAX_PAGES", 5))  # maximum pages to scrape
    HEADLESS_MODE = os.getenv("HEADLESS_MODE", "false").lower() == "true"

    # Selenium settings
    IMPLICIT_WAIT = 10  # seconds
    PAGE_LOAD_TIMEOUT = 30  # seconds

    # Data storage paths
    RAW_DATA_PATH = "data/raw"
    PROCESSED_DATA_PATH = "data/processed"

    @classmethod
    def get_search_config(cls) -> Dict[str, Any]:
        """Get search configuration dictionary."""
        return {
            "keywords": cls.DEFAULT_SEARCH_KEYWORDS,
            "locations": cls.DEFAULT_LOCATIONS,
            "max_pages": cls.MAX_PAGES,
        }

    @classmethod
    def get_selenium_config(cls) -> Dict[str, Any]:
        """Get Selenium configuration dictionary."""
        return {
            "headless": cls.HEADLESS_MODE,
            "implicit_wait": cls.IMPLICIT_WAIT,
            "page_load_timeout": cls.PAGE_LOAD_TIMEOUT,
            "scrape_delay": cls.SCRAPE_DELAY,
        }
