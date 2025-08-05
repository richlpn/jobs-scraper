"""
Tests for authentication module.
"""

import pytest
from unittest.mock import patch, MagicMock
from src.scraper.auth import LinkedInAuth
from src.utils.env_utils import get_linkedin_credentials


class TestLinkedInAuth:
    """Test cases for LinkedInAuth class."""

    def test_init(self):
        """Test LinkedInAuth initialization."""
        auth = LinkedInAuth()
        assert auth.headless is False
        assert auth.is_logged_in is False

        auth_headless = LinkedInAuth(headless=True)
        assert auth_headless.headless is True

    @patch("src.scraper.auth.ChromeDriverManager")
    @patch("src.scraper.auth.webdriver.Chrome")
    def test_setup_driver(self, mock_chrome, mock_driver_manager):
        """Test WebDriver setup."""
        mock_driver_manager.return_value.install.return_value = "/path/to/chromedriver"
        mock_driver = MagicMock()
        mock_chrome.return_value = mock_driver

        auth = LinkedInAuth()

        assert auth.driver is not None
        mock_chrome.assert_called_once()
        mock_driver.implicitly_wait.assert_called_once()
        mock_driver.set_page_load_timeout.assert_called_once()

    @patch.dict(
        "os.environ",
        {"LINKEDIN_USERNAME": "test@example.com", "LINKEDIN_PASSWORD": "testpassword"},
    )
    def test_get_credentials_success(self):
        """Test successful credential retrieval."""
        username, password = get_linkedin_credentials()
        assert username == "test@example.com"
        assert password == "testpassword"

    @patch.dict("os.environ", {}, clear=True)
    def test_get_credentials_missing(self):
        """Test credential retrieval with missing environment variables."""
        with pytest.raises(ValueError) as exc_info:
            get_linkedin_credentials()
        assert "LinkedIn credentials not found" in str(exc_info.value)
