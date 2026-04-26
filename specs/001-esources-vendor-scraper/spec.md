# Feature Specification: eSources Vendor Scraper

**Feature Branch**: `001-esources-vendor-scraper`  
**Created**: 2026-04-26  
**Status**: Draft  
**Input**: User description: "This script should be able to keep a logged in session while scraping and discover globs that match this pattern "https://www.esources.co.uk/supplier/*/" open the vendor website found in the company summary details section. open the link and check for product page"

## Clarifications

### Session 2026-04-26

- Q: What is the expected range of suppliers to process per run? → A: 20 suppliers
- Q: How should login credentials for eSources.co.uk be handled securely? → A: Store in environment variables
- Q: What failure modes should be handled for external vendor websites? → A: Timeout and connection errors
- Q: Which LLM service should be used for analyzing vendor website content to determine the presence of product barcode/UPC/part number details? → A: use Grok Code Fast 1 Optimized for reasoning
- Q: What fields should be included in the CSV output for qualified suppliers? → A: B
- Q: What is the maximum number of suppliers the script should handle per run without significant performance degradation? → A: 100 suppliers
- Q: How should the system handle vendor websites that require authentication or have paywalls blocking access to product pages? → A: C
- Q: What logging level should be implemented for the script to support debugging and monitoring? → A: B

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Maintain Logged-In Session (Priority: P0)

As a user, I want the script to maintain a logged-in session while scraping eSources.co.uk to access full content and vendor details.

**Why this priority**: Login is required for accessing company summary sections and vendor websites.

**Independent Test**: Can be tested by verifying the browser maintains session cookies and can access protected content.

**Acceptance Scenarios**:

1. **Given** user credentials are provided, **When** the script starts, **Then** it logs into eSources.co.uk and maintains the session
2. **Given** session is active, **When** accessing supplier pages, **Then** full content including company summary is available

### User Story 2 - Discover and Qualify Suppliers (Priority: P1)

As a user, I want to run a Python script that automatically finds supplier pages on eSources.co.uk, extracts vendor websites from company summaries, opens the vendor websites, checks if they contain product pages with barcode/UPC/part number details, and saves only the qualified suppliers to a CSV file.

**Why this priority**: This is the core functionality that delivers the primary value of identifying suppliers with comprehensive product data.

**Independent Test**: Can be fully tested by running the script and verifying the CSV output contains only suppliers with product barcode details, demonstrating the qualification logic works independently.

**Acceptance Scenarios**:

1. **Given** the script is run with logged-in session, **When** it discovers supplier links, **Then** it opens each page in a headful browser
2. **Given** a supplier page is open, **When** the script extracts the vendor website from company summary, **Then** it obtains the external vendor URL
3. **Given** vendor website URL is extracted, **When** the script opens it, **Then** it accesses the vendor's product pages
4. **Given** vendor website is open, **When** the LLM analyzes the content, **Then** it determines if product barcode/UPC/part number details are present
5. **Given** suppliers are qualified, **When** the process completes, **Then** only qualified vendors are saved to a CSV file

---

### User Story 3 - Extract Supplier Links (Priority: P2)

As a user, I want the script to automatically find all links matching the pattern https://www.esources.co.uk/supplier/*/ from the eSources.co.uk site.

**Why this priority**: This is essential for discovering the suppliers to qualify, but secondary to the qualification logic.

**Independent Test**: Can be tested independently by running the link discovery and verifying the list of URLs matches the expected pattern.

**Acceptance Scenarios**:

1. **Given** the eSources.co.uk site is accessible, **When** the script runs discovery, **Then** it finds all links matching the glob pattern
2. **Given** links are found, **When** the script processes them, **Then** it generates a list of supplier detail page URLs

---

### User Story 4 - Browser-Based Content Analysis (Priority: P3)

As a user, I want the script to use a headful browser to open supplier pages and vendor websites for accurate content analysis by the LLM.

**Why this priority**: Headful browsing ensures JavaScript-rendered content is available, but this is a technical detail that can be adjusted if needed.

**Independent Test**: Can be tested by verifying the browser opens pages correctly and captures full page content.

**Acceptance Scenarios**:

1. **Given** a supplier URL, **When** the script opens it in a headful browser, **Then** the full page content including dynamic elements is accessible
2. **Given** vendor website URL is extracted, **When** the script opens it, **Then** the vendor's product pages are accessible
3. **Given** page content is captured, **When** passed to LLM, **Then** the analysis can determine presence of product details

### Edge Cases

- What happens when a supplier page is not accessible or returns an error?
- How does the system handle suppliers with no product information sections?
- What if the LLM cannot determine qualification due to ambiguous content?
- Handle timeout and connection errors when accessing external vendor websites
- How does the system handle vendor websites requiring authentication? Flag for manual review and include in output

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST maintain a logged-in session on eSources.co.uk
- **FR-002**: System MUST discover supplier/vendor pages from eSources.co.uk
- **FR-003**: System MUST find links matching the glob pattern https://www.esources.co.uk/supplier/*/
- **FR-004**: System MUST open each supplier detail page using a headful browser
- **FR-005**: System MUST extract the vendor website URL from the company summary details section
- **FR-006**: System MUST open the extracted vendor website
- **FR-007**: System MUST use LLM reasoning to check for product barcode/UPC/part number details on the vendor website
- **FR-008**: System MUST save only qualified vendors to a CSV file

### Key Entities *(include if feature involves data)*

- **Supplier**: Represents a vendor on eSources, with attributes like URL, name, and company summary
- **Vendor Website**: External website of the supplier, containing product pages
- **CSV Record**: Contains vendor name, vendor website URL, and qualification reason for qualified suppliers

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Script successfully discovers at least 90% of available supplier links matching the pattern
- **SC-002**: LLM correctly qualifies suppliers with product barcode details in 95% of cases where details are present
- **SC-003**: CSV output contains only qualified suppliers with no false positives
- **SC-004**: Script completes processing within reasonable time limits (under 10 minutes for typical 20-supplier sets, under 30 minutes for up to 100 suppliers)

## Assumptions

- eSources.co.uk site structure and URL patterns remain consistent
- Headful browser (like Playwright with Chrome) is available and compatible
- User provides valid eSources.co.uk login credentials via environment variables
- LLM service (Grok Code Fast 1 Optimized) is accessible and can process web page content
- User has necessary permissions to access eSources.co.uk and run browser automation
- Expected to process up to 100 suppliers per run, with typical runs around 20
- Implement basic logging (start, end, errors) for monitoring script execution