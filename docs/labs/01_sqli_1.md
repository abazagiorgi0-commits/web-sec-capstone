# Lab 01 - SQL Injection (WHERE Clause / Data Exposure)

- Objective: Confirm SQL injection in query parameter and verify parameterized remediation.
- Steps / Payload:
  1. Send baseline value and payload via CLI verifier:
     python poc/sqli_poc.py --url "https://LAB-HOST/filter" --param "category" --baseline-value "Gifts" --payload "' OR 1=1--" --marker "EXPECTED_MARKER" --proxy "http://127.0.0.1:8080"
  2. Compare response status, byte length, and body marker against baseline.
- Root Cause: User-controlled input concatenated directly into SQL query string.
- Remediation: Parameterized queries in remediation/safe_query.py; verified via pytest -v (tests/test_sqli_remediation.py).
