# Github Automation Testing using Selenium + Pytest

---

This project is a professional-grade Selenium automation suite built for the **Automation Testing** course (Project 2). It follows a full Page Object Model architecture with clean separation between page logic and test logic.

The suite targets **GitHub.com** and covers 7 core user workflows — from authentication to social actions — with a total of **70 test cases** that include positive scenarios, negative/error handling, and boundary value analysis.

#### Target website - https://github.com

---

## Project Structure

```
Project_2/
│
├── pages/                      # Page Object classes
│   ├── __init__.py             # Exports all page objects
│   ├── base_page.py            # Shared helpers: click, find, wait, scroll
│   ├── login_page.py           # F1 — Authentication
│   ├── profile_page.py         # F2 — Profile & Settings
│   ├── repo_page.py            # F3 — Repository Management
│   ├── file_page.py            # F4 — File & Code Management
│   ├── search_page.py          # F5 — Search & Explore
│   ├── copilot_page.py         # F6 — GitHub Copilot (Chat + Settings)
│   └── social_page.py          # F7 — Stars, Forks & Social
│
├── tests/                      # Test scripts
│   ├── 01_auth/                # 10 tests — F1
│   ├── 02_profile/             # 10 tests — F2
│   ├── 03_repository/          # 10 tests — F3
│   ├── 04_file/                # 10 tests — F4
│   ├── 05_search/              # 10 tests — F5
│   ├── 06_copilot/             # 10 tests — F6
│   └── 07_social/              # 10 tests — F7
│
├── pytest.ini                  # Pytest configuration
├── conftest.py                 # Shared fixtures: browser setup, login session, page objects
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## Functional Blocks & Test Coverage

| # | Block | Page Object | Tests | POS | NEG | BVA |
|---|-------|-------------|-------|-----|-----|-----|
| F1 | Authentication (Login / Logout / Register) | `login_page.py` | 10 | 4 | 4 | 2 |
| F2 | Profile & Account Settings | `profile_page.py` | 10 | 4 | 4 | 2 |
| F3 | Repository Management (Create / Edit / Delete) | `repo_page.py` | 10 | 4 | 4 | 2 |
| F4 | File & Code Management (Create / Edit / Commit) | `file_page.py` | 10 | 4 | 4 | 2 |
| F5 | Search & Explore (Repos / Users / Code) | `search_page.py` | 10 | 4 | 4 | 2 |
| F6 | GitHub Copilot (Chat + Settings) | `copilot_page.py` | 10 | 4 | 4 | 2 |
| F7 | Stars, Forks & Social Actions | `social_page.py` | 10 | 4 | 4 | 2 |
| | **Total** | | **70** | **28** | **28** | **14** |

### Test type legend

| Badge | Meaning |
|-------|---------|
| **POS** | Positive scenario — happy path, successful completion |
| **NEG** | Negative scenario — invalid input, missing auth, error handling |
| **BVA** | Boundary Value Analysis — testing at exact limits (min/max lengths, counts) |

---

## Prerequisites

- Python **3.9+**
- Firefox (latest stable)
- A GitHub account created specifically for testing
- GitHub Copilot access (for F6 tests — free tier or paid plan)

---

## Installation

**1. Clone or download the project:**

```bash
git clone https://github.com/adilkhanalimberdi/githubautomationtesting.git
cd githubautomationtesting
```

**2. Create and activate a virtual environment:**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

`requirements.txt` contents:

```
pytest
selenium
pytest-dotenv
requests
```

---

## Execution

**Run the full suite (all 70 tests):**

```bash
pytest tests/ -v
```

**Run a single functional block:**

```bash
pytest tests/01_auth/ -v
pytest tests/02_profile/ -v
pytest tests/03_repository/ -v
```

**Run by test type using markers:**

```bash
pytest tests/ -m "auth" -v
pytest tests/ -m "social" -v
pytest tests/ -m "copilot" -v
```
**Generate an HTML report:**

```bash
pytest tests/ -v --html=report.html --self-contained-html
```

**Run in headless mode** (edit `conftest.py`, set `headless=True` in `_make_driver`):

```bash
pytest tests/ -v
```