# Final Report — Web Application Penetration Testing

**Student:** Aba Za
**Project:** Web Application Penetration Testing (Capstone)
**Platform:** PortSwigger Web Security Academy
**Repo:** github.com/abazagiorgi0-commits/web-sec-capstone

---

## 1. Introduction

In this project I worked on web application security — I looked for and used (ethically, in a training environment) the most common vulnerabilities.

The goal was to see how a web application breaks from the inside: where the developer makes a mistake, how an attacker finds it, and most importantly — how it gets fixed.

In total I did **10 Practitioner-level labs** across 6 different categories:

- SQL Injection — 2 labs
- Broken Access Control — 2 labs
- Authentication — 2 labs
- Cross-Site Scripting (XSS) — 2 labs
- SSRF — 1 lab
- Path Traversal — 1 lab

I did all the labs on the PortSwigger platform, which is built specifically for learning — meaning everything happened in a legal, authorized environment.

---

## 2. Methodology (How I Worked)

### Tools

- **Burp Suite Community** — intercepting and modifying requests (Proxy, Repeater).
- **Python 3.11** — for automation (where a lot of manual attempts were needed).
- **Browser** — for regular testing.
- **Git / GitHub** — to store everything and for documentation.

### Approach

I followed the same logic for each lab:

1. First I looked at the application — where the input is, what happens when I type something.
2. I tried "breaking" input data (payloads) — e.g. a single quote, special characters.
3. I looked at the response — whether an error came back, whether it was different.
4. When I found a weakness, I used it and reached the goal (e.g. logging in as admin).
5. At the end I wrote the report and added a screenshot as evidence.

---

## 3. Findings (What I Found in Each Category)

### SQL Injection

When the application puts my input text directly into a database query, I can change the query.

- In the first lab a single quote caused an error → with `UNION SELECT` I pulled the database version.
- In the second one, with `information_schema` I found the tables, pulled the passwords, and logged in as administrator.

**Risk:** an attacker can pull the whole database — passwords, personal data.

### Broken Access Control

The application doesn't properly check "who is allowed to go where".

- In one lab the front-end blocked `/admin`, but the back-end simply trusted the `X-Original-URL` header — using that I got into admin.
- In the other one the admin check was only on the POST request — I bypassed it with GET and escalated privileges.

**Risk:** a regular user can reach admin functions.

### Authentication

If the login system is weak, an attacker can guess passwords.

- In one lab the application returned different errors for an existing vs. a non-existing username — using that I found the correct username (`ap`), then the password (`love`).
- In the other one there was brute-force protection (IP block), but logging in with my own account reset the block — using that I guessed carlos's password (`monitor`).

**Risk:** with weak protection, account takeover is possible.

### Cross-Site Scripting (XSS)

When the application puts my text into the page in a way that the browser treats it as code.

- In one lab I broke out of a `<select>` and ran JavaScript via `onerror`.
- In the other one it was AngularJS and I escaped the sandbox with a special payload.

**Risk:** an attacker can steal someone's session or change the page.

### SSRF (Server-Side Request Forgery)

I forced the server to send a request to an internal address on my behalf.

- localhost was blocked, but I bypassed it with `127.1`; the word `admin` was filtered too, so I bypassed it with double-encoding (`%2561dmin`).

**Risk:** reaching internal systems that are closed off from the outside.

### Path Traversal

I put `../` into a file name and went outside the application's boundaries.

- The filter stripped `../`, but I bypassed it with `....//` and read `/etc/passwd`.

**Risk:** reading files on the server (passwords, config).

---

## 4. Remediation

All these weaknesses share a common logic — **the application trusts something it shouldn't.** The fixes are built on that too:

- **SQL Injection** → parameterized queries (prepared statements), input never directly in the query.
- **Access Control** → permissions always checked on the back-end, on every method, not just hidden in the UI.
- **Authentication** → all errors should be identical, with real rate limiting against brute-force.
- **XSS** → output encoding, Content Security Policy.
- **SSRF** → allow-list (not blacklist), a full ban on internal addresses.
- **Path Traversal** → validating the file path with an allow-list, not a simple "strip".

The main lesson: **blacklists (lists of bans) are bad — allow-lists (lists of what's permitted) are much better.** I saw this in practice in the `remediation/` folder, where I put the vulnerable and fixed code side by side and showed the difference with pytest tests.

---

## 5. Conclusion

This project actually taught me how an attacker thinks — and through that I understood better how an application should be defended.

The most important things I took away:

- A small mistake (one wrong check) leads to a big consequence.
- Relying on blacklists is dangerous — there's almost always a way around them.
- When a tool didn't work (Burp Intruder returned empty results on my computer), I solved the problem by writing my own Python script — and through that I understood more deeply what's actually happening.

All the project materials (lab reports, PoC scripts, remediation modules, and tests) are collected in the Git repo.
