# Lab 09 - Server-Side Request Forgery (SSRF / Internal Reachability)

- Objective: Verify whether server-side URL fetching reaches internal or loopback endpoints.
- Steps / Payload:
  1. Intercept stock-check or webhook URL parameter in Burp (127.0.0.1:8080).
  2. Test allowlisted baseline vs internal/admin endpoint response status and body delta.
- Root Cause: Server fetches user-supplied URLs without scheme, host allowlist, or DNS/redirect controls.
- Remediation: Enforce strict host/scheme allowlists, disable arbitrary redirects, and block link-local/loopback ranges.
