# Defense Presentation — Web Application Penetration Testing

---

## Slide 1 — Title

**Web Application Penetration Testing**
Capstone Project

Student: Aba Za
Platform: PortSwigger Web Security Academy

---

## Slide 2 — What I Did

- 10 Practitioner-level labs, across 6 categories
- 2+ Python PoC scripts
- vulnerable vs. fixed code + pytest tests
- full documentation in the Git repo

**Goal:** see how a web application breaks and how it gets fixed.

---

## Slide 3 — Scope (Categories)

| Category | Labs |
|---|---|
| SQL Injection | 2 |
| Broken Access Control | 2 |
| Authentication | 2 |
| XSS | 2 |
| SSRF | 1 |
| Path Traversal | 1 |

All in an authorized, training environment.

---

## Slide 4 — Tools and Approach

**Tools:** Burp Suite, Python, browser, Git

**Approach (per lab):**
1. Observed the input
2. Tried a payload
3. Looked at the response
4. Used the weakness
5. Wrote the report + screenshot

---

## Slide 5 — SQL Injection

**What it is:** input goes straight into the query → I change the query.

**What I did:**
- single quote → error → database version via `UNION SELECT`
- `information_schema` → passwords → admin login

**Risk:** stealing the whole database.

---

## Slide 6 — Broken Access Control

**What it is:** the application checks permissions poorly.

**What I did:**
- admin panel via the `X-Original-URL` header
- GET instead of POST → privilege escalation

**Risk:** a user reaches admin functions.

---

## Slide 7 — Authentication

**What it is:** a weak login system.

**What I did:**
- different errors → username enumeration (`ap`)
- bypassing the IP block → password (`monitor`)

**Risk:** account takeover.

---

## Slide 8 — XSS

**What it is:** my text runs as code on the page.

**What I did:**
- breakout from `<select>` → `onerror` JS
- AngularJS sandbox escape

**Risk:** session theft, page modification.

---

## Slide 9 — SSRF and Path Traversal

**SSRF:** I forced the server to make an internal request.
- bypassed the filter with `127.1` and `%2561dmin`

**Path Traversal:** went outside the boundaries with `../`.
- read `/etc/passwd` using `....//`

**Risk:** internal systems, server files.

---

## Slide 10 — Remediation (Main Idea)

Every weakness rests on one thing: **the application trusts what it shouldn't.**

- SQLi → parameterized queries
- Access Control → back-end check on every method
- Auth → identical errors + rate limiting
- XSS → output encoding + CSP
- SSRF / Path Traversal → **allow-list, not blacklist**

➡️ vulnerable vs fixed code + tests in the `remediation/` folder.

---

## Slide 11 — The Challenge

**Problem:** Burp Intruder results were empty on my computer (0 rows).

Tried: restart, DPI settings, font — nothing helped.

**Solution:** my own Python scripts in the terminal.
➡️ I did the auth labs this way, and understood more deeply what's going on.

---

## Slide 12 — Conclusion

- small mistake → big consequence
- blacklists are dangerous, allow-lists are better
- when a tool doesn't work, write the code yourself

**Thank you — questions?**
