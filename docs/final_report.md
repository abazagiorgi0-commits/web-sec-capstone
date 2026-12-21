# Final Report — Web Security Capstone

## Scope
- 10 PortSwigger Practitioner labs (2 SQLi, 2 Access Control, 2 Authentication, 2 XSS, 1 SSRF, 1 Path Traversal)
- 2 Python PoC scripts (poc/sqli_poc.py, poc/idor_poc.py)
- 2 vulnerability/remediation pairs with automated pytest checks

## Remediations
- SQL Injection: parameterized queries (remediation/safe_query.py)
- Access Control (IDOR): ownership and role checks (remediation/access_control.py)
