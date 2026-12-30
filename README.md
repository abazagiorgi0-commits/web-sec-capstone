# Web Security Capstone Project

**Platform:** PortSwigger Web Security Academy (Practitioner labs)  
**Scope:** 10 Practitioner labs, Python PoC scripts, vulnerable-vs-fixed remediation with tests, a final report, a working journal, and a defense presentation.

## Labs (10/10 — all Practitioner)

| # | Category | Lab | Report |
|---|----------|-----|--------|
| 01 | SQL Injection | Querying the database type and version (MySQL/Microsoft) | `docs/labs/01_sqli_1.md` |
| 02 | SQL Injection | Listing the database contents (non-Oracle) | `docs/labs/02_sqli_2.md` |
| 03 | Access Control | URL-based access control can be circumvented | `docs/labs/03_access_control_1.md` |
| 04 | Access Control | Method-based access control can be circumvented | `docs/labs/04_access_control_2.md` |
| 05 | Authentication | Username enumeration via subtly different responses | `docs/labs/05_auth_1.md` |
| 06 | Authentication | Broken brute-force protection, IP block | `docs/labs/06_auth_2.md` |
| 07 | XSS | DOM XSS in document.write sink (select element) | `docs/labs/07_xss_1.md` |
| 08 | XSS | DOM XSS in AngularJS expression | `docs/labs/08_xss_2.md` |
| 09 | SSRF | SSRF with blacklist-based input filter | `docs/labs/09_ssrf_1.md` |
| 10 | Path Traversal | Traversal sequences stripped non-recursively | `docs/labs/10_path_traversal_1.md` |

## Repository Structure
```
web-sec-capstone/
├── docs/labs/          # 10 technical lab reports (with Solved screenshots)
├── poc/                # Python proof-of-concept / automation scripts
├── remediation/        # vulnerable vs. fixed code modules
├── tests/              # pytest suites for the remediation modules
├── screenshots/        # per-lab "Solved" evidence
└── README.md
```

## PoC & automation scripts (`poc/`)
- `sqli_poc.py` — SQL injection PoC (CLI)
- `idor_poc.py` — IDOR / access-control PoC (CLI)
- `sqli_template.py` — reusable CLI request helper
- `enum_usernames.py` — authentication: username enumeration via error-message differences
- `enum_passwords.py` — authentication: password brute-force for a known username
- `bruteforce_ipblock.py` — authentication: brute-force that bypasses IP-block protection

## Setup & verification
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -v
```

## Quick run
```cmd
pytest -v
python poc\sqli_poc.py --url "https://LAB-HOST/filter" --param "category" --payload "' OR 1=1--"
python poc\idor_poc.py --url "https://LAB-HOST/account?id={id}" --own-id "wiener" --target-id "carlos" --cookie "session=COOKIE"
```
