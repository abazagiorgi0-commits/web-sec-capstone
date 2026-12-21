# Lab 06 - Authentication (Brute-Force / Cookie or Session Handling)

- Objective: Assess credential guessing resistance and session cookie protection flags.
- Steps / Payload:
  1. Inspect Set-Cookie attributes (HttpOnly, Secure, SameSite) and token entropy after login.
  2. Test single-request replay and lockout behavior without impacting production targets.
- Root Cause: Missing brute-force controls or weak session cookie hardening.
- Remediation: Regenerate session IDs on login, set HttpOnly/Secure/SameSite, and apply progressive backoff.
