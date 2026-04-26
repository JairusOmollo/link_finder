# Quickstart Guide

## Prerequisites
- Python 3.11 or higher
- Google Chrome browser installed
- Valid eSources.co.uk account credentials

## Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Configuration
Set environment variables for authentication:
```bash
export ESOURCES_USERNAME=your_username
export ESOURCES_PASSWORD=your_password
```

## Running the Script
Process up to 20 suppliers with default settings:
```bash
python src/scraper.py
```

Process up to 50 suppliers with custom output:
```bash
python src/scraper.py --max-suppliers 50 --output my_results.csv
```

Enable detailed logging:
```bash
python src/scraper.py --log-level DEBUG
```

Run in headful mode (browser visible):
```bash
python src/scraper.py --headless false
```

## Output
The script generates a CSV file with qualified suppliers who have product barcode/UPC/part number details on their vendor websites.

## Troubleshooting
- Ensure Chrome is installed and Playwright can launch it
- Check environment variables are set correctly
- For network issues, the script will retry automatically
- Check logs for detailed error information</content>
<parameter name="filePath">specs/001-esources-vendor-scraper/quickstart.md