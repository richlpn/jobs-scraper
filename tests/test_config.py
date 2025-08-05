"""
Tests for configuration module.
"""

import pytest
from src.config.config import Config


class TestConfig:
    """Test cases for Config class."""

    def test_base_urls(self):
        """Test that base URLs are properly configured."""
        assert Config.BASE_URL == "https://www.linkedin.com"
        assert Config.LOGIN_URL == "https://www.linkedin.com/login"
        assert Config.JOBS_URL == "https://www.linkedin.com/jobs/search"

    def test_default_search_keywords(self):
        """Test default search keywords configuration."""
        keywords = Config.DEFAULT_SEARCH_KEYWORDS
        assert isinstance(keywords, list)
        assert len(keywords) > 0
        assert "data engineer" in keywords

    def test_default_locations(self):
        """Test default locations configuration."""
        locations = Config.DEFAULT_LOCATIONS
        assert isinstance(locations, list)
        assert len(locations) > 0
        assert "Brasil" in locations

    def test_get_search_config(self):
        """Test search configuration method."""
        config = Config.get_search_config()
        assert "keywords" in config
        assert "locations" in config
        assert "max_pages" in config
        assert isinstance(config["keywords"], list)
        assert isinstance(config["locations"], list)
        assert isinstance(config["max_pages"], int)

    def test_get_selenium_config(self):
        """Test Selenium configuration method."""
        config = Config.get_selenium_config()
        assert "headless" in config
        assert "implicit_wait" in config
        assert "page_load_timeout" in config
        assert "scrape_delay" in config
        assert isinstance(config["headless"], bool)
        assert isinstance(config["implicit_wait"], int)
        assert isinstance(config["page_load_timeout"], int)
        assert isinstance(config["scrape_delay"], int)
