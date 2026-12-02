# Web & Mobile QA Testing Suite — Test Matrix, Defect Tracker & Automated Release-Gate Auditor

![Tests](https://img.shields.io/badge/QA%20Audit-3%2F3%20Passing-10B981)
![QA](https://img.shields.io/badge/Manual%20QA-32%20Test%20Cases-10B981)
![Defects](https://img.shields.io/badge/Bug%20Reports-12%20Logged-EF4444)
![License](https://img.shields.io/badge/License-MIT-2563EB)

<p align="center">
  <img src="docs/preview.png" alt="Web and Mobile QA Testing Suite Preview" width="880" />
</p>

## Overview
A complete **Manual QA Testing & Quality Engineering** showcase built around an e-commerce portal audit (*ShopFlow Storefront v2.4*). It combines executive client deliverables (formula-driven Excel Test Suite + multi-page Executive QA Audit PDF) with machine-readable JSON datasets, reusable QA templates, and a Python integrity auditor that enforces automated **GO / NO-GO** release gates in CI.

### What Is Included
- **32 Structured Test Cases** across 6 modules: Authentication, Catalog & Search, Cart & Promos, Checkout & Payment, Mobile Responsive UI (iOS 375px / Android 390px / iPadOS 1024px), and WCAG AA Accessibility / Core Web Vitals.
- **12 Developer-Ready Bug Reports** (`BUG-001` to `BUG-012`) classified by Severity (`2 Critical`, `3 High`, `4 Medium`, `3 Low`) with exact reproduction steps, environment telemetry, expected vs. actual behavior, and suggested engineering fixes.
- **Formula-Driven Excel QA Workbook:** [deliverables/03_QA_Testing_Suite_And_Bug_Tracker.xlsx](deliverables/03_QA_Testing_Suite_And_Bug_Tracker.xlsx) featuring live `COUNTA` / `COUNTIF` / `COUNTIFS` KPIs and native stacked bar charts.
- **Executive QA Audit PDF:** [deliverables/03_QA_Audit_Executive_Report.pdf](deliverables/03_QA_Audit_Executive_Report.pdf) with visual breakdown charts, priority defect dossier, cross-device matrix, and regression sign-off checklist.
- **Automated Python Traceability Auditor:** [scripts/qa_auditor.py](scripts/qa_auditor.py) verifies 100% test-to-bug link integrity, zero duplicate IDs, and release-gate verdict (`NO-GO` while P0 blockers remain open).

---

## Project Structure
```text
web-mobile-qa-testing-suite/
├── data/
│   ├── test_cases.json                             # 32 structured test cases
│   └── bug_reports.json                            # 12 developer-ready bug reports
├── scripts/
│   └── qa_auditor.py                               # Traceability validator & release-gate CLI
├── deliverables/
│   ├── 03_QA_Testing_Suite_And_Bug_Tracker.xlsx    # 4-tab live-formula Excel QA suite
│   └── 03_QA_Audit_Executive_Report.pdf            # Executive QA Audit PDF
├── templates/
│   ├── bug_report_template.md                      # Reusable dev-ready bug template
│   └── regression_checklist.md                     # Pre-release verification checklist
├── tests/test_qa_integrity.py                      # Automated CI integrity tests
├── docs/preview.png                                # Visual showcase banner
```

---

## Quick Start
```bash
pip install -r requirements.txt

# Run the QA traceability & release-gate auditor
python scripts/qa_auditor.py
python scripts/qa_auditor.py --json

# Run automated QA suite & Excel structure tests
python -m unittest discover -s tests -v
```

---

## Author
**David Farías** — Manual QA Testing, Bug Tracking & Operations Specialist  
- Upwork Profile (Rising Talent): https://www.upwork.com/freelancers/~0170d74eb219325d3e
