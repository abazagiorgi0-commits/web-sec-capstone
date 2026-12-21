# Lab 3: URL-based access control can be circumvented

## Category: Broken Access Control (Practitioner)

## Target
PortSwigger Web Security Academy
https://portswigger.net/web-security/access-control/lab-url-based-access-control-can-be-circumvented

## Vulnerability
The front-end system blocks direct external access to `/admin`, but the
back-end application is built on a framework that trusts the
`X-Original-URL` request header to determine the actual route. Since the
front-end only inspects the literal path in the request line, an
attacker can request an allowed path (e.g. `/`) while supplying
`X-Original-URL: /admin` to make the back-end route the request to the
admin panel, completely bypassing the front-end's path-based restriction.

## Steps

1. Requested `/admin` directly -> blocked by the front-end with
   `403 Forbidden`.

2. Captured a normal request (`GET /`) in Burp Suite and sent it to
   Repeater.

3. Added a custom header to the request while keeping the request line
   path as `/`:
Response: `200 OK`, full admin panel HTML returned, listing users
`wiener` and `carlos` with delete links
(`/admin/delete?username=carlos`).

4. To perform the delete action, placed the query parameter on the
actual request line (the back-end reads parameters from the real
request line) and the path override in the header:
Response: `302 Found`, redirecting to `/admin`.

5. Verified in the browser: lab status changed to Solved.

## Impact
Relying on a front-end/reverse-proxy layer to enforce path-based access
control is insufficient when the back-end honors an alternate routing
header. An attacker can fully bypass perimeter restrictions and reach
unauthenticated admin functionality, leading to unauthorized
administrative actions (here, deleting arbitrary user accounts).

## Remediation
- Enforce access control in the application layer itself (authentication
and authorization checks on the admin routes), never rely solely on a
front-end/proxy path block.
- Disable or strip client-supplied routing/override headers
(`X-Original-URL`, `X-Rewrite-URL`, etc.) at the edge, or ensure the
back-end does not trust them unless explicitly required and verified.
- Apply defense in depth: both the perimeter and the application should
independently enforce the same access control policy.

## Status: Solved