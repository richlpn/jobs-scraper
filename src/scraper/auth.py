"""
Authentication module for LinkedIn login functionality.
"""

import time
from typing import Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from src.utils.env_utils import get_linkedin_credentials
from src.config.config import Config


class LinkedInAuth:
    """Handle LinkedIn authentication and session management."""

    def __init__(self, headless: bool = False):
        """
        Initialize the LinkedIn authentication handler.

        Args:
            headless: Whether to run browser in headless mode
        """
        self.headless = headless
        self.driver: Optional[webdriver.Chrome] = None
        self.is_logged_in: bool = False
        self.driver = self._setup_driver()

    def _setup_driver(self) -> webdriver.Chrome:
        """
        Set up and configure the Chrome WebDriver.

        Returns:
            webdriver.Chrome: Configured Chrome driver instance
        """
        chrome_options = Options()

        if self.headless:
            chrome_options.add_argument("--headless")

        # Additional Chrome options for stability and CAPTCHA avoidance
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)
        chrome_options.add_argument(
            "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )

        driver = webdriver.Chrome(options=chrome_options)

        # Execute script to hide webdriver property
        driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )

        # Set timeouts
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)

        return driver

    def clear_cache(self):
        """
        Clear browser cache, cookies, and local storage.
        This can help resolve CAPTCHA and authentication issues.
        """
        if not self.driver:
            print("Warning: Driver not initialized, cannot clear cache.")
            return

        try:
            print("Clearing browser cache and cookies...")

            # Clear cookies
            self.driver.delete_all_cookies()

            # Clear local storage and session storage using JavaScript
            self.driver.execute_script("window.localStorage.clear();")
            self.driver.execute_script("window.sessionStorage.clear();")

            # Navigate to a blank page to ensure clean state
            self.driver.get("data:,")

            print("Browser cache cleared successfully.")

        except Exception as e:
            print(f"Warning: Could not clear cache completely: {str(e)}")

    def login(self) -> bool:
        """
        Perform LinkedIn login using stored credentials.

        Returns:
            bool: True if login successful, False otherwise
        """
        if not self.driver:
            print("Error: Driver not initialized.")
            return False

        try:
            # Clear cache before login to avoid CAPTCHA issues
            self.clear_cache()

            # Get credentials
            username, password = get_linkedin_credentials()

            # Navigate to login page
            print("Navigating to LinkedIn login page...")
            self.driver.get(Config.LOGIN_URL)

            # Wait for login form to load
            wait = WebDriverWait(self.driver, 10)

            # Find and fill username field
            username_field = wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_field.clear()
            username_field.send_keys(username)

            # Find and fill password field
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)

            # Click login button
            login_button = self.driver.find_element(
                By.XPATH, "//button[@type='submit']"
            )
            login_button.click()

            # Wait for login to complete
            time.sleep(3)

            # Check if login was successful
            if self._verify_login():
                print("LinkedIn login successful!")
                self.is_logged_in = True
                return True
            else:
                print("LinkedIn login failed!")
                return False

        except Exception as e:
            print(f"Login error: {str(e)}")
            return False

    def _verify_login(self) -> bool:
        """
        Verify if login was successful by checking for profile elements.

        Returns:
            bool: True if login verification successful
        """
        if not self.driver:
            print("Error: Driver not initialized for login verification.")
            return False

        try:
            # Check for elements that appear after successful login
            wait = WebDriverWait(self.driver, 10)

            # Look for the LinkedIn feed or profile navigation
            success_indicators = [
                (By.CLASS_NAME, "global-nav__me"),
                (By.CLASS_NAME, "feed-identity-module"),
                (By.XPATH, "//a[contains(@href, '/in/')]"),
            ]

            for by, selector in success_indicators:
                try:
                    wait.until(EC.presence_of_element_located((by, selector)))
                    return True
                except TimeoutException:
                    continue

            # If no success indicators found, check if we're still on login page
            current_url = self.driver.current_url
            if "login" in current_url.lower():
                return False

            return True

        except Exception as e:
            print(f"Login verification error: {str(e)}")
            return False

    def close(self):
        """Close the browser session."""
        if self.driver:
            self.driver.quit()
            self.driver = None
            self.is_logged_in = False
            print("Browser session closed.")
