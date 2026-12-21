# \# Lab 3: Unprotected admin functionality

# 

# \## Category: Broken Access Control

# 

# \## Target

# PortSwigger Web Security Academy

# https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality

# 

# \## Vulnerability

# The application exposes an administrative panel at a predictable URL

# (`/administrator-panel`) with no authentication or authorization checks.

# Any unauthenticated user who discovers or guesses this URL can access

# full admin functionality, including deleting other users.

# 

# \## Steps

# 

# 1\. Visited the lab's home page and checked `/robots.txt`:
The robots.txt file revealed the hidden admin panel path.

2. Navigated directly to:
`https://<lab-id>.web-security-academy.net/administrator-panel`
→ Accessed the admin panel with no login required.

3. The panel listed all users with a "Delete" action, e.g.:
`https://<lab-id>.web-security-academy.net/administrator-panel/delete?username=carlos`

4. Clicked "Delete" next to user `carlos`.
→ User was deleted, lab status changed to **Solved**.

## Impact
Any unauthenticated attacker can access admin-only functionality (user
management, deletion, etc.) simply by discovering the panel's URL —
for example via `robots.txt`, directory brute-forcing, or leaked links.
This can lead to full account takeover, data loss, or complete
compromise of the application's user base.

## Remediation
- Enforce server-side authentication AND authorization checks on every
admin endpoint — never rely on an unguessable/obscure URL as a
security control ("security through obscurity").
- Do not list sensitive paths in `robots.txt`; use proper access
control instead.
- Apply role-based access control (RBAC) middleware to all
administrative routes.

## Status: Solved ✅

