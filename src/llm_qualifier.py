"""
Qualification module for eSources Vendor Scraper.

Qualifies supplier websites for product details using content analysis.
"""

import re
from src.supplier import VendorWebsite
from src.config import logger


def qualify_supplier_website(handler, url: str) -> VendorWebsite:
    """Qualify a supplier website for product details with intelligent navigation."""
    logger.info(f"Qualifying website: {url}")

    if not url:
        return VendorWebsite(
            url=url,
            has_product_details=False,
            qualification_reason="No URL",
            extracted_identifiers=[]
        )

    try:
        handler.sb.open(url)
        handler.sb.sleep(2)

        # Get first 20 navigation links from top section
        nav_links = handler.sb.find_elements("nav a, .navbar a, .navigation a, .menu a, header a")[:20]

        target_links = []
        unlikely_keywords = ["contact", "about", "privacy", "terms", "login", "register", "home", "faq"]
        bad_prefixes = ["chrome-extension:", "tel:", "mailto:", "javascript:"]
        for link in nav_links:
            href = link.get_attribute("href")
            text = link.text.lower().strip()
            if href and href.startswith("http") and href != url and not any(href.startswith(prefix) for prefix in bad_prefixes) and not any(word in text for word in unlikely_keywords):
                target_links.append(href)

        # Try up to 20 links to find a product page
        found_product_page = False
        for target_url in target_links[:20]:
            logger.info(f"Trying navigation to: {target_url}")
            try:
                handler.sb.open(target_url)
                handler.sb.sleep(2)

                # Check if this is a product page
                images = handler.sb.find_elements("img")
                prices = handler.sb.find_elements("[class*='price'], .price, [id*='price']")
                descriptions = handler.sb.find_elements("[class*='description'], .product-description, [class*='desc']")

                if len(images) > 3 and (len(prices) > 0 or len(descriptions) > 0):
                    logger.info(f"Found product page: {target_url} (images: {len(images)}, prices: {len(prices)}, descs: {len(descriptions)})")
                    found_product_page = True
                    break
                else:
                    logger.debug(f"Not a product page: {target_url}")
            except Exception as e:
                logger.debug(f"Failed to navigate to {target_url}: {e}")
                continue

        if not found_product_page:
            logger.debug("No product page found, staying on home page")

        # Extract identifiers from current page
        content = handler.sb.get_page_source()
        upc_pattern = r'\b\d{12}\b'  # 12-digit UPC
        barcode_pattern = r'\b\d{13}\b'  # 13-digit EAN
        part_number_pattern = r'\b[A-Z]{2,}\d+\b'  # Simple part number pattern

        identifiers = []
        identifiers.extend(re.findall(upc_pattern, content))
        identifiers.extend(re.findall(barcode_pattern, content))
        identifiers.extend(re.findall(part_number_pattern, content))
        identifiers = list(set(identifiers))

        has_product_details = len(identifiers) > 0

        if has_product_details:
            reason = f"Found {len(identifiers)} product identifiers: {', '.join(identifiers[:3])}"
            if len(identifiers) > 3:
                reason += "..."
        else:
            reason = "No product identifiers found"

        logger.info(f"Qualification result: {has_product_details} - {reason}")

        return VendorWebsite(
            url=url,
            has_product_details=has_product_details,
            qualification_reason=reason,
            extracted_identifiers=identifiers
        )

    except Exception as e:
        logger.warning(f"Failed to qualify website: {e}")
        return VendorWebsite(
            url=url,
            has_product_details=False,
            qualification_reason=f"Failed to access website: {str(e)}",
            extracted_identifiers=[]
        )