"""
Main LinkedIn scraper module.
"""

from .auth import LinkedInAuth
from src.config.config import Config


class LinkedInScraper:
    """Main scraper class for LinkedIn job data extraction."""

    def __init__(self, headless: bool = False):
        """
        Initialize the LinkedIn scraper.

        Args:
            headless: Whether to run browser in headless mode
        """
        self.auth = LinkedInAuth(headless=headless)
        self.config = Config()

    def start_scraping_session(self) -> bool:
        """
        Start a new scraping session with authentication.

        Returns:
            bool: True if session started successfully
        """
        print("Starting LinkedIn scraping session...")

        if self.auth.login():
            print("Scraping session initialized successfully!")
            return True
        else:
            print("Failed to initialize scraping session.")
            return False

    def close_session(self):
        """Close the scraping session."""
        self.auth.close()
        print("Scraping session closed.")
