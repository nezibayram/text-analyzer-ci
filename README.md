# ⚙️ Text Analyzer – Open Source & CI/CD Pipeline

![CI/CD Pipeline](https://shields.io/github/actions/workflow/status/nezibayram/text-analyzer-ci/ci.yml?branch=main&label=CI%2FCD%20Pipeline)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)

A clean, modular Python utility demonstrating modern **DevOps**, **Continuous Integration / Continuous Deployment (CI/CD)**, and **Open-Source** best practices using **GitHub Actions**.

## 🚀 Features

* **Automated Code Quality (Linting):** Every push and pull request is automatically checked against PEP 8 style guidelines using `flake8`.
* **Automated Unit Testing:** Runs a `pytest` test suite on an Ubuntu runner to verify functionality before code is merged.
* **Open-Source Ready:** Includes standardized issue templates (`bug_report.md`), contribution guidelines (`CONTRIBUTING.md`), and an `MIT` license.

## 📁 Project Structure

```text
text-analyzer-ci/
├── .github/
│   ├── workflows/
│   │   └── ci.yml              # GitHub Actions CI/CD workflow
│   └── ISSUE_TEMPLATE/
│       └── bug_report.md       # Standardized bug report template
├── src/
│   └── analyzer.py             # Core Python text processing functions
├── tests/
│   └── test_analyzer.py        # Automated unit tests (pytest)
├── CONTRIBUTING.md             # Guidelines for external contributors
├── LICENSE                     # MIT Open-Source License
└── README.md                   # Project documentation & live build status
```

## 💻 Local Setup & Testing

```bash
git clone https://github.com{USER}/text-analyzer-ci.git
cd text-analyzer-ci
pip install pytest flake8
flake8 src tests --max-line-length=88
pytest
```
