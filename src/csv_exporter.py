"""
CSV export module for eSources Vendor Scraper.

Exports qualified suppliers to CSV format.
"""

import csv
from src.supplier import CSVRecord
from src.config import logger


def export_qualified_suppliers(records: list[CSVRecord], output_file: str):
    """Export qualified suppliers to CSV file."""
    logger.info(f"Exporting {len(records)} qualified suppliers to {output_file}")

    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['vendor_name', 'vendor_website_url', 'qualification_reason']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for record in records:
                writer.writerow({
                    'vendor_name': record.vendor_name,
                    'vendor_website_url': record.vendor_website_url,
                    'qualification_reason': record.qualification_reason
                })

        logger.info(f"Successfully exported to {output_file}")

    except Exception as e:
        logger.error(f"Failed to export CSV: {e}")
        raise