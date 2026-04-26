"""
Data models for eSources Vendor Scraper.

Defines Supplier, VendorWebsite, and CSVRecord data structures.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Supplier:
    """Represents a supplier from eSources.co.uk."""
    url: str
    name: Optional[str] = None
    company_summary: Optional[str] = None
    vendor_website_url: Optional[str] = None

    def __post_init__(self):
        """Validate supplier data."""
        if not self.url.startswith("https://www.esources.co.uk/supplier/"):
            raise ValueError(f"Invalid supplier URL: {self.url}")


@dataclass
class VendorWebsite:
    """Represents an external vendor website for qualification."""
    url: str
    has_product_details: bool = False
    qualification_reason: Optional[str] = None
    extracted_identifiers: List[str] = None

    def __post_init__(self):
        """Initialize extracted_identifiers if None."""
        if self.extracted_identifiers is None:
            self.extracted_identifiers = []


@dataclass
class CSVRecord:
    """Represents a record for CSV export."""
    vendor_name: str
    vendor_website_url: str
    qualification_reason: str

    def __post_init__(self):
        """Validate CSV record data."""
        if not self.vendor_name or not self.vendor_website_url or not self.qualification_reason:
            raise ValueError("All CSV record fields must be non-empty")