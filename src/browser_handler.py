"""
Browser handler module for eSources Vendor Scraper.

Manages Playwright browser operations for login and session management.
"""

from seleniumbase import SB
from src.config import config, logger


class BrowserHandler:
    """Handles browser operations for eSources scraping using SeleniumBase."""

    def __init__(self):
        self.sb_context = None
        self.sb = None

    def __enter__(self):
        """Initialize browser on context entry."""
        self.start_browser()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Cleanup browser on context exit."""
        self.close_browser()

    def start_browser(self):
        """Start SeleniumBase."""
        logger.info("Starting browser with SeleniumBase...")
        self.sb_context = SB(
            browser="chrome",
            headless=config.headless,
            user_data_dir=config.chrome_user_data_dir  # Use the specified Chrome profile
        )
        self.sb = self.sb_context.__enter__()
        logger.info("Browser started successfully")

    def close_browser(self):
        """Close browser."""
        if self.sb_context:
            self.sb_context.__exit__(None, None, None)
        logger.info("Browser closed")

    def handle_cloudflare_challenge(self):
        """Handle Cloudflare challenge by clicking the verification checkbox."""
        try:
            logger.info("Checking for Cloudflare challenge...")
            # Check for Cloudflare iframe
            if self.sb.is_element_present("iframe[src*='cloudflare.com']"):
                logger.info("Cloudflare challenge detected, attempting to solve...")
                # Click the checkbox within the iframe
                self.sb.switch_to_frame("iframe[src*='cloudflare.com']")
                self.sb.click("input[type='checkbox'], .cf-browser-verification, .checkbox")
                self.sb.switch_to_default_content()
                logger.info("Clicked Cloudflare verification checkbox")
                # Wait for challenge to process
                self.sb.sleep(8)
                logger.info("Waiting for Cloudflare challenge to complete...")
            else:
                logger.info("No Cloudflare challenge detected")
        except Exception as e:
            logger.warning(f"Cloudflare challenge handling failed: {e}")

    def login(self, username: str, password: str):
        """Login to eSources.co.uk."""
        logger.info("Checking login status...")
        try:
            self.sb.open("https://www.esources.co.uk/signin.php")
            # Wait a bit for redirect or load
            self.sb.sleep(3)

            current_url = self.sb.get_current_url()
            if "signin.php" not in current_url:
                # Redirected, assume logged in
                logger.info("Redirected from signin, assuming logged in")
                return

            try:

                self.sb.wait_for_element("#member-id", timeout=10)

                present = True

            except:

                present = False

            if present:
                # Not logged in, need to login
                logger.info("Not logged in, attempting login")

                # Handle Cloudflare challenge if present
                self.handle_cloudflare_challenge()

                self.sb.type("#member-id", username)
                self.sb.type("#member-password", password)
                # Click reCAPTCHA if present
                try:
                    self.sb.wait_for_element("#recaptcha", timeout=5)
                    self.sb.click("#recaptcha")
                except:
                    pass
                self.sb.click("#sign-in")
                # Wait for login to complete
                self.sb.sleep(5)

                if not self.is_logged_in():
                    raise Exception("Login failed - could not verify logged in state")

                logger.info("Login successful")
            else:
                # Assume already logged in via profile
                if self.is_logged_in():
                    logger.info("Already logged in via profile")
                else:
                    raise Exception("Not logged in and login form not found")
        except Exception as e:
            logger.error(f"Login failed: {e}")
            raise

    def is_logged_in(self) -> bool:
        """Check if current session is logged in."""
        try:
            self.sb.open("https://www.esources.co.uk")
            # Check for logout button
            return self.sb.is_element_visible("a[href*='logout'], .logout, #logout")
        except Exception as e:
            logger.warning(f"Could not determine login state: {e}")
            return False

    def capture_page_content(self, url: str, timeout: int = 30000) -> str:
        """Capture full page content including JavaScript-rendered elements."""
        logger.debug(f"Capturing content from: {url}")
        try:
            self.sb.open(url)
            # Wait for page to load (SeleniumBase handles this)
            self.sb.sleep(2)  # Additional wait for dynamic content

            content = self.sb.get_page_source()
            logger.debug(f"Captured {len(content)} characters from {url}")
            return content
        except Exception as e:
            logger.warning(f"Failed to capture content from {url}: {e}")
            return ""