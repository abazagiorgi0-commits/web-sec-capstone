<img width="1917" height="1140" alt="4" src="https://github.com/user-attachments/assets/e64630b2-429b-4844-9f1e-ef8b40bd7eae" />
# Lab 04: Method-based access control can be circumvented

**Category:** Broken Access Control  
**Difficulty:** Practitioner  
**Status:** ✅ Solved

## Target
PortSwigger Web Security Academy  
https://portswigger.net/web-security/access-control/lab-method-based-access-control-can-be-circumvented

## Vulnerability
The admin functionality that promotes a user to administrator is reachable through a `POST /admin-roles` request. The server enforces the admin-only access control check solely for the `POST` method. The underlying route handler still processes the same action when the request is sent using the `GET` method with the parameters moved into the query string, bypassing the check entirely.

## Steps

1. Logged in as `administrator:admin` and opened the admin panel.

2. Selected `wiener` and clicked "Upgrade user", capturing the request in Burp Suite:

   ```
   POST /admin-roles HTTP/2
   Host: LAB-ID.web-security-academy.net
   Cookie: session=<administrator session>
   Content-Type: application/x-www-form-urlencoded

   username=wiener&action=upgrade
   ```
   Response: `302 Found` → `/admin`. `wiener` was flagged `ADMIN` (a legitimate admin action, used only to learn the request format — not the vulnerability itself).

3. Downgraded `wiener` back to `NORMAL` via the admin panel (as `administrator`), restoring the intended low-privilege starting state.

4. Logged out and logged back in as `wiener:peter` (a normal, non-admin user).

5. Converted the captured request into a `GET`, moving the body parameters into the query string, sent with `wiener`'s own session cookie:

   ```
   GET /admin-roles?username=wiener&action=upgrade HTTP/2
   Host: LAB-ID.web-security-academy.net
   Cookie: session=<wiener session>
   ```
   Response: `302 Found` → `/admin`.

6. Verified: `wiener` was promoted to `ADMIN` using only `wiener`'s own low-privileged session — a full privilege-escalation bypass.

7. Verified in the browser: lab status changed to **Solved**.

## Impact
Enforcing access control on only one HTTP method leaves equivalent routes reachable through other methods unprotected. Any low-privileged user who discovers the endpoint and parameters can escalate to administrator without any admin credentials.

## Remediation
- Enforce access control at the route/handler level, independent of the HTTP method (GET, POST, PUT, etc. all checked identically).
- Avoid exposing privileged actions through multiple methods unless each is independently protected.
- Apply least privilege and re-verify authorization on every state-changing request.

## Status: Solved ✅
