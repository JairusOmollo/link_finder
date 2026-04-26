# CLI Interface Contract

## Command Schema
The script is invoked as a CLI tool with the following command format:

```
python scraper.py [OPTIONS]
```

## Options
- `--max-suppliers INTEGER`: Maximum number of suppliers to process (default: 20, max: 100)
- `--output PATH`: Path to output CSV file (default: qualified_suppliers.csv)
- `--headless`: Run browser in headless mode (default: false, always headful)
- `--log-level [basic|detailed]`: Logging level (default: basic)
- `--help`: Show help message

## Input Requirements
- Environment variables:
  - `ESOURCES_USERNAME`: eSources.co.uk login username
  - `ESOURCES_PASSWORD`: eSources.co.uk login password
- No positional arguments required

## Output Contract
- **Success**: CSV file written to specified path with qualified suppliers
- **Failure**: Non-zero exit code, error logged to stderr
- **CSV Format**: 
  - Header: vendor_name,vendor_website_url,qualification_reason
  - Rows: One per qualified supplier, fields escaped as needed

## Error Handling
- Invalid credentials: Exit with code 1, log "Authentication failed"
- Network errors: Retry with exponential backoff, log failures, continue with remaining suppliers
- LLM errors: Mark supplier as unqualified, log reason, continue</content>
<parameter name="filePath">specs/001-esources-vendor-scraper/contracts/cli-contract.md