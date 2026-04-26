# Data Model

## Entities

### Supplier
- **Attributes**:
  - url: str (eSources supplier page URL, must match pattern https://www.esources.co.uk/supplier/*/)
  - name: str (supplier name from page)
  - company_summary: str (extracted company summary text)
  - vendor_website_url: str (extracted external vendor URL)
- **Relationships**: Has one Vendor Website
- **Validation Rules**: url must be valid and match pattern; name and company_summary non-empty if available

### Vendor Website
- **Attributes**:
  - url: str (external vendor website URL)
  - has_product_details: bool (LLM qualification result)
  - qualification_reason: str (LLM explanation)
  - extracted_identifiers: list[str] (barcodes/UPCs/part numbers found)
- **Relationships**: Belongs to one Supplier
- **Validation Rules**: url must be valid HTTP/HTTPS; qualification_reason required if has_product_details is set

### CSV Record
- **Attributes**:
  - vendor_name: str
  - vendor_website_url: str
  - qualification_reason: str
- **Relationships**: Derived from qualified Supplier and Vendor Website pairs
- **Validation Rules**: All fields must be non-empty

## State Transitions
None defined - the process is linear: discover supplier URLs → extract vendor websites → qualify via LLM → export qualified records to CSV.</content>
<parameter name="filePath">specs/001-esources-vendor-scraper/data-model.md