# Tasks: eSources Vendor Scraper

**Feature**: eSources Vendor Scraper  
**Branch**: 001-esources-vendor-scraper  
**Date**: 2026-04-26  
**Spec**: specs/001-esources-vendor-scraper/spec.md  
**Plan**: specs/001-esources-vendor-scraper/plan.md  

## Dependencies

User Story 1 (P0) → User Story 3 (P2) → User Story 2 (P1) → User Story 4 (P3)  
Parallel opportunities: Within each story, unit tests can run in parallel with implementation tasks.

## Implementation Strategy

MVP Scope: Complete User Story 1 (session maintenance) for basic functionality.  
Incremental Delivery: Add link discovery (US3), then core qualification (US2), finally browser optimizations (US4).  
Testing: TDD approach with pytest - write failing tests before implementation.

---

## Phase 1: Setup

Initialize project structure and dependencies.

- [X] T001 Create src/ directory structure
- [X] T002 Create tests/unit/, tests/integration/, tests/contract/ directories
- [X] T003 Create requirements.txt with Python dependencies (playwright, pandas)
- [X] T004 Install project dependencies via pip

---

## Phase 2: Foundational

Shared components required by all user stories.

- [X] T005 [P] Create src/config.py for CLI arguments and configuration
- [X] T006 [P] Create logging setup in src/config.py
- [X] T007 [P] Create Supplier data model in src/supplier.py
- [X] T008 [P] Create CSV record model in src/supplier.py

---

## Phase 3: User Story 1 - Maintain Logged-In Session

**Goal**: Script maintains a logged-in session on eSources.co.uk to access protected content.  
**Independent Test Criteria**: Browser can access company summary sections without re-authentication.

### Tests
- [X] T009 Write test_session_login.py for login functionality
- [X] T010 Write test_session_persistence.py for session maintenance

### Implementation
- [X] T011 Implement login function in src/browser_handler.py
- [X] T012 Implement session check function in src/browser_handler.py
- [X] T013 Update scraper.py to initialize browser with session

---

## Phase 4: User Story 3 - Extract Supplier Links

**Goal**: Discover all supplier links matching the glob pattern from eSources.co.uk.  
**Independent Test Criteria**: Script finds expected number of supplier URLs without accessing individual pages.

### Tests
- [X] T014 Write test_link_discovery.py for URL pattern matching

### Implementation
- [X] T015 Implement link discovery in src/scraper.py
- [X] T016 Add URL validation in src/scraper.py

---

## Phase 5: User Story 2 - Discover and Qualify Suppliers

**Goal**: Extract vendor websites, analyze with LLM, save qualified suppliers to CSV.  
**Independent Test Criteria**: Given mock LLM responses, script produces correct CSV output for qualified suppliers.

### Tests
- [X] T017 Write test_llm_qualification.py for qualification logic
- [X] T018 Write test_csv_export.py for CSV output format
- [X] T019 Write test_integration_scraper.py for end-to-end flow

### Implementation
- [X] T020 Implement LLM integration in src/llm_qualifier.py
- [X] T021 Implement CSV export in src/csv_exporter.py
- [X] T022 Integrate qualification flow in src/scraper.py
- [X] T023 Add error handling for vendor website access

---

## Phase 6: User Story 4 - Browser-Based Content Analysis

**Goal**: Use headful browser for accurate LLM analysis of dynamic content.  
**Independent Test Criteria**: Browser captures full page content including JavaScript-rendered elements.

### Tests
- [X] T024 Write test_browser_content.py for page content capture

### Implementation
- [X] T025 Enhance browser handler for content analysis in src/browser_handler.py
- [X] T026 Integrate browser analysis in qualification flow

---

## Final Phase: Polish & Cross-Cutting Concerns

Final integration, documentation, and optimization.

- [X] T027 Add CLI interface in src/scraper.py
- [X] T028 Add comprehensive error handling and retries
- [X] T029 Update quickstart.md with final instructions
- [X] T030 Run full integration tests
- [X] T031 Performance optimization for 100-supplier runs</content>
<parameter name="filePath">specs/001-esources-vendor-scraper/tasks.md