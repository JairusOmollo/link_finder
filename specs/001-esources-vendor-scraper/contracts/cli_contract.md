# CLI Interface Contract

**Date**: 2026-04-26
**Feature**: eSources Vendor Scraper

## Command Schema

### Primary Command
```bash
python src/scraper.py [OPTIONS]
```

### Options

| Flag | Type | Default | Description |
|------|------|---------|-------------|
| `--max-suppliers` | int | 5 | Maximum number of suppliers to process (hard limit: 5) |
| `--output` | string | suppliers.csv | Output CSV file path |
| `--headless` | flag | false | Force headless mode (normally headful) |
| `--starting-url` | string | https://www.esources.co.uk/suppliers/ | URL to start supplier discovery |
| `--delay` | float | 2.0 | Seconds to wait between requests |
| `--verbose` | flag | false | Enable verbose logging |

### Examples

```bash
# Run with defaults
python src/scraper.py

# Custom output and limit
python src/scraper.py --max-suppliers 3 --output qualified_vendors.csv

# Verbose mode with custom delay
python src/scraper.py --verbose --delay 3.0
```

### Exit Codes

- `0`: Success
- `1`: General error
- `2`: Invalid arguments
- `3`: Network/browser failures

### Output Contract

CSV file with headers:
```
supplier_url,qualified,reason,extracted_identifiers,company_name,timestamp
```

All fields are strings, `qualified` is "True" or "False".</content>
<parameter name="filePath">C:\Users\Admin\Documents\jayapps\link_finder\specs\001-esources-vendor-scraper\contracts\cli_contract.md