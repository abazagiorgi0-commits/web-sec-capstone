# Final Report - Web Security Capstone

## Scope
- 10 PortSwigger Practitioner labs: 2 SQLi, 2 Access Control, 2 Authentication, 2 XSS, 1 SSRF, 1 Path Traversal.
- Python PoC verifiers: poc/sqli_poc.py and poc/idor_poc.py (plus poc/sqli_template.py).
- Remediation modules and tests: remediation/safe_query.py, remediation/access_control.py, pytest suite (9 passed).

## Key Remediations
- SQL Injection: Parameterized queries and input allowlisting.
- Access Control (IDOR): Server-side ownership and role enforcement.

## Limitations
- PoC scripts perform CLI verification rather than full automated exploitation chains.
- Lab notes contain standardized PortSwigger workflows ready for live session IDs and response deltas.
