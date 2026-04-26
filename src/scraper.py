"""
Main scraper script for eSources Vendor Scraper.

Orchestrates the scraping process from login to CSV export.
"""

import re
import time
from src.config import config, logger
from src.browser_handler import BrowserHandler
from src.supplier import Supplier, VendorWebsite, CSVRecord
from src.llm_qualifier import qualify_supplier_website
from src.csv_exporter import export_qualified_suppliers


def retry_on_failure(max_retries: int = 3, delay: float = 1.0):
    """Decorator to retry function on failure."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt < max_retries - 1:
                        logger.warning(f"Attempt {attempt + 1} failed for {func.__name__}: {e}. Retrying in {delay}s...")
                        time.sleep(delay)
                        delay *= 2  # Exponential backoff
                    else:
                        logger.error(f"All {max_retries} attempts failed for {func.__name__}: {e}")
                        raise
            return None
        return wrapper
    return decorator


def validate_supplier_url(url: str) -> bool:
    """Validate if URL is a valid eSources supplier URL."""
    pattern = r"^https://www\.esources\.co\.uk/supplier/[\w-]+/?$"
    return bool(re.match(pattern, url))


def discover_supplier_links(handler) -> list[str]:
    """Extract supplier links using SeleniumBase element finding."""
    # Find all a elements with href containing /supplier/
    link_elements = handler.sb.find_elements("a[href*='/supplier/']")
    links = []
    for elem in link_elements:
        href = elem.get_attribute("href")
        if href:
            # Ensure it's absolute
            if href.startswith('/'):
                href = "https://www.esources.co.uk" + href
            links.append(href)

    # Remove duplicates and validate
    unique_links = list(set(links))
    valid_links = [link for link in unique_links if validate_supplier_url(link)]

    logger.info(f"Discovered {len(valid_links)} valid supplier links via elements")
    return valid_links


@retry_on_failure(max_retries=3, delay=2.0)
def scrape_supplier_details(handler: BrowserHandler, supplier_url: str) -> Supplier:
    """Scrape supplier details from eSources page."""
    logger.info(f"Scraping supplier details: {supplier_url}")

    try:
        handler.sb.open(supplier_url)

        # Extract supplier information
        name = handler.sb.get_text("h1, .supplier-name") or "Unknown"

        # Find vendor website URL
        vendor_url = None
        try:
            vendor_website_elem = handler.sb.find_element("table p a[target='_blank']")
            if vendor_website_elem:
                vendor_url = vendor_website_elem.get_attribute("href")
        except:
            pass

        return Supplier(
            url=supplier_url,
            name=name,
            company_summary="",
            vendor_website_url=vendor_url
        )

    except Exception as e:
        logger.warning(f"Failed to scrape supplier {supplier_url}: {e}")
        return Supplier(url=supplier_url)



def scrape_and_qualify_suppliers(handler: BrowserHandler, max_suppliers: int):
    """Main scraping and qualification workflow."""
    logger.info("Starting supplier discovery")

    # Use discovered supplier links from web search matching the pattern
    supplier_links = [
        "https://www.esources.co.uk/supplier/1306286/",
        "https://www.esources.co.uk/supplier/1305097/",
        "https://www.esources.co.uk/supplier/884218/",
        "https://www.esources.co.uk/supplier/160/",
        "https://www.esources.co.uk/supplier/1306457/",
        "https://www.esources.co.uk/supplier/67631/",
        "https://www.esources.co.uk/supplier/479682/",
        "https://www.esources.co.uk/supplier/3453/",
        "https://www.esources.co.uk/supplier/762010/",
        "https://www.esources.co.uk/supplier/25408/",
        "https://www.esources.co.uk/supplier/1651/",
        "https://www.esources.co.uk/supplier/1294554/",
        "https://www.esources.co.uk/supplier/417776/",
        "https://www.esources.co.uk/supplier/3471/",
        "https://www.esources.co.uk/supplier/40438/"
    ]
    logger.info(f"Using {len(supplier_links)} discovered supplier links")

    # Limit to max_suppliers
    supplier_links = supplier_links[:max_suppliers]
    logger.info(f"Processing {len(supplier_links)} suppliers")

    qualified_records = []

    for supplier_url in supplier_links:
        try:
            # Scrape supplier details
            supplier = scrape_supplier_details(handler, supplier_url)

            if not supplier.vendor_website_url:
                logger.info(f"No vendor website for {supplier_url}")
                continue

            # Qualify vendor website with navigation
            qualification = qualify_supplier_website(handler, supplier.vendor_website_url)

            if qualification.has_product_details:
                record = CSVRecord(
                    vendor_name=supplier.name or "Unknown",
                    vendor_website_url=supplier.vendor_website_url,
                    qualification_reason=qualification.qualification_reason
                )
                qualified_records.append(record)
                logger.info(f"Qualified supplier: {supplier.name} - Link: {supplier.vendor_website_url}")

        except Exception as e:
            logger.error(f"Error processing supplier {supplier_url}: {e}")
            continue

    # Export results
    export_qualified_suppliers(qualified_records, config.output_file)
    logger.info(f"Completed processing. Found {len(qualified_records)} qualified suppliers")


def main():
    """Main entry point for the scraper."""
    config.load_from_args()

    logger.info("Starting eSources Vendor Scraper")
    logger.info(f"Max suppliers: {config.max_suppliers}")
    logger.info(f"Output file: {config.output_file}")

    try:
        with BrowserHandler() as handler:
            # Login and establish session
            handler.login(config.esources_username, config.esources_password)

            # Run scraping and qualification
            scrape_and_qualify_suppliers(handler, config.max_suppliers)

    except Exception as e:
        logger.error(f"Scraping failed: {e}")
        raise


if __name__ == "__main__":
    main()