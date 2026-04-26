"""
Configuration module for eSources Vendor Scraper.

Handles CLI arguments, configuration settings, and logging setup.
"""

import argparse
import os
from typing import Optional
from loguru import logger
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for the scraper."""

    def __init__(self):
        self.max_suppliers: int = 20
        self.output_file: str = "qualified_suppliers.csv"
        self.log_level: str = "INFO"
        self.esources_username: Optional[str] = None
        self.esources_password: Optional[str] = None
        self.headless: bool = False
        self.chrome_user_data_dir: str = r"C:\Users\Admin\AppData\Local\Google\Chrome\User Data\Default"

    def load_from_env(self) -> None:
        """Load configuration from environment variables."""
        self.esources_username = os.getenv("ESOURCES_USERNAME")
        self.esources_password = os.getenv("ESOURCES_PASSWORD")

    def load_from_args(self) -> None:
        """Load configuration from command line arguments."""
        parser = argparse.ArgumentParser(
            description="Scrape and qualify suppliers from eSources.co.uk"
        )
        parser.add_argument(
            "--max-suppliers",
            type=int,
            default=20,
            help="Maximum number of suppliers to process (default: 20)"
        )
        parser.add_argument(
            "--output",
            type=str,
            default="qualified_suppliers.csv",
            help="Output CSV file path (default: qualified_suppliers.csv)"
        )
        parser.add_argument(
            "--log-level",
            choices=["DEBUG", "INFO", "WARNING", "ERROR"],
            default="INFO",
            help="Logging level (default: INFO)"
        )
        parser.add_argument(
            "--headless",
            action="store_true",
            help="Run browser in headless mode (default: headful)"
        )
        parser.add_argument(
            "--chrome-profile",
            type=str,
            default=r"C:\Users\Admin\AppData\Local\Google\Chrome\User Data\Default",
            help="Path to Chrome user data directory"
        )

        args = parser.parse_args()
        self.max_suppliers = args.max_suppliers
        self.output_file = args.output
        self.log_level = args.log_level
        self.headless = args.headless
        self.chrome_user_data_dir = args.chrome_profile


def setup_logging(log_level: str) -> None:
    """Setup logging with loguru."""
    logger.remove()  # Remove default handler
    logger.add(
        lambda msg: print(msg, end=""),
        level=log_level,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>"
    )


# Global config instance
config = Config()
config.load_from_env()
setup_logging(config.log_level)