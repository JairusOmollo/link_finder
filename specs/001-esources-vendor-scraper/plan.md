# Implementation Plan: eSources Vendor Scraper

**Branch**: `001-esources-vendor-scraper` | **Date**: 2026-04-26 | **Spec**: specs/001-esources-vendor-scraper/spec.md
**Input**: Feature specification from /specs/001-esources-vendor-scraper/spec.md

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python (version NEEDS CLARIFICATION - assume 3.11 for modern compatibility)  
**Primary Dependencies**: Playwright, pandas/csv, loguru/logging, LLM integration (free model in Kilo Code)  
**Storage**: CSV file output  
**Testing**: pytest + pytest-playwright  
**Target Platform**: Local machine with Chrome browser support
**Project Type**: CLI script tool  
**Performance Goals**: Complete processing under 10 minutes for up to 5 suppliers  
**Constraints**: Max 5 suppliers, headful browsing mandatory, rate limiting, polite scraping practices  
**Scale/Scope**: Process up to 5 supplier detail pages from eSources.co.uk

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Evaluation against constitution principles:

- Language: Uses Python exclusively ✓
- Browser: Playwright for headful browsing ✓
- Dependencies: Minimal and modern (Playwright, pandas, loguru) ✓
- Scope: Hard limit of 5 suppliers ✓
- Qualification: LLM analysis for barcode/UPC/part numbers ✓
- Output: CSV with required columns ✓
- TDD: Mandatory pytest + playwright testing ✓
- Code Quality: Functions <30 lines, descriptive names, type hints ✓
- Error Handling: Graceful failures, logging, retries ✓
- CLI: Command-line interface with flags ✓

No violations detected. Gate PASSED.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
src/
├── scraper.py          # Main CLI script and orchestration
├── supplier.py         # Supplier data model and validation
├── browser_handler.py  # Playwright browser utilities
├── llm_qualifier.py    # LLM integration for qualification
├── csv_exporter.py     # CSV writing utilities
└── config.py           # CLI arguments and configuration

tests/
├── unit/
│   ├── test_supplier.py
│   ├── test_csv_exporter.py
│   └── test_llm_qualifier.py
├── integration/
│   └── test_scraper_integration.py
└── contract/
    └── test_cli_interface.py
```

**Structure Decision**: Single project structure selected for CLI tool. Modular design with separate files for concerns (scraping logic, data models, browser handling, LLM integration, output formatting) to maintain clean code principles.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
