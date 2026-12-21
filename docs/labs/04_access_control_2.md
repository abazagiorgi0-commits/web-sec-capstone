# Lab 04 - Access Control (Broken Admin Functionality / Role Check)

- Objective: Verify unauthorized access to privileged endpoint or parameter-based role bypass.
- Steps / Payload:
  1. Inspect cookies/request parameters for role flags (e.g. Admin=true or roleid=2).
  2. Request privileged endpoint with low-privilege session and compare response status/body.
- Root Cause: Authorization relies on client-controlled data instead of server-side RBAC.
- Remediation: Validate actor role strictly on the server (remediation/access_control.py).
