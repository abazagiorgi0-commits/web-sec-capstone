# Lab 4: Method-based access control can be circumvented

## Category: Broken Access Control (Practitioner)

## Target
PortSwigger Web Security Academy
https://portswigger.net/web-security/access-control/lab-method-based-access-control-can-be-circumvented

## Vulnerability
The admin functionality that promotes a user to administrator is
reachable through a `POST /admin-roles` request. The server enforces
the admin-only access control check solely for the `POST` method. The
underlying route handler, however, still processes the same action
when the request is sent using the `GET` method with the parameters
moved into the query string, bypassing the access control check
entirely.

## Steps

1. Logged in as `administrator:admin` and opened the admin panel.

2. Selected `wiener` in the user dropdown and clicked "Upgrade user",
   capturing the resulting request in Burp Suite:

POST /admin-roles HTTP/2
Cookie: session=<administrator session>
Content-Type: application/x-www-form-urlencoded

username=wiener&action=upgrade

→ Response: `302 Found`, redirecting to `/admin`. `wiener` was now
flagged `ADMIN` (this step, done as administrator, is a legitimate
admin action and not the vulnerability itself — it was only used to
learn the request format).

3. To test the actual vulnerability, `wiener` was first downgraded
back to `NORMAL` via the same admin panel (as `administrator`), to
restore the intended low-privilege starting state.

4. Logged out and logged back in as `wiener:peter` (a normal,
non-admin user).

5. Converted the captured request into a `GET` request, moving the
body parameters into the query string, and sent it using `wiener`'s
own session cookie:

GET /admin-roles?username=wiener&action=upgrade HTTP/2
Cookie: session=<wiener session>

→ Response: `302 Found`, redirecting to `/admin`.

6. Verified: `wiener` was promoted to `ADMIN` despite being a
low-privileged user, using only `wiener`'s own session — a full
privilege-escalation bypass.

7. Verified in the browser: lab status changed to **Solved**.

## Impact
Enforcing access control on only one HTTP method leaves equivalent
routes reachable through other methods unprotected. Any low-privileged
user able to guess or discover the endpoint and parameters can
escalate their own privileges to administrator, without needing any
administrator credentials.

## Remediation
- Enforce access control checks at the route/handler level, independent
of the HTTP method used to reach it (GET, POST, PUT, etc. must all be
checked identically).
- Avoid exposing privileged actions through multiple HTTP methods
unless each one is independently protected.
- Apply the principle of least privilege and re-verify authorization on
every state-changing request, regardless of how it arrives.

## Status: Solved ✅