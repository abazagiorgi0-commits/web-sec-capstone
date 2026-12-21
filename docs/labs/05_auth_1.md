# Lab 05 - Authentication (Username Enumeration / Logic Flaw)

- Objective: Identify valid accounts via response discrepancies during login or password reset flows.
- Steps / Payload:
  1. Compare HTTP status, redirect location, error text, and body length for known vs unknown usernames.
  2. Verify rate-limiting or account-lockout absence in Burp Repeater / Intruder (127.0.0.1:8080).
- Root Cause: Distinct error messages and unthrottled authentication endpoints leak account existence.
- Remediation: Return generic auth responses, enforce MFA/rate-limiting, and use constant-time credential checks.
