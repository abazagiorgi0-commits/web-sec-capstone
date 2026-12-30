# Lab 05 — Username enumeration via subtly different responses

**Category:** Authentication  
**Difficulty:** Practitioner  
**Status:** ✅ Solved

## Target
PortSwigger Web Security Academy  
https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-subtly-different-responses

## Vulnerability
The login endpoint returns a **subtly different** error message for a valid username, allowing username enumeration and then password brute-forcing. Invalid usernames get `Invalid username or password.` (trailing period); the valid username gets `Invalid username or password ` (trailing space, no period). The difference is invisible by response length (which was noisy), but clear in the exact error text.

- **Endpoint:** `POST /login`
- **Parameters:** `username`, `password`

## Steps

### Phase 1 — Username enumeration
1. Submitted each candidate username with a fixed wrong password and extracted the exact login error message from each response.
2. 98 usernames returned `'Invalid username or password.'`; one returned `'Invalid username or password '` (trailing space).
3. The username with the unique message is valid: **`ap`**.

### Phase 2 — Password brute-force
4. Fixed the username to `ap` and submitted each candidate password.
5. The correct password is the one whose response no longer contains the error (login succeeds, redirect to `/my-account`): **`love`**.
6. Logged in with `ap` / `love` → lab **Solved**.

## Tooling (Python)
Burp Intruder's results table would not render on this machine, so the enumeration was automated with two standard-library Python scripts:
- `enum_usernames.py` — compares the exact error-message text and flags the unique one.
- `enum_passwords.py` — brute-forces the password for the known username and detects the successful login.

## Credentials found
```
username: ap
password: love
```

## Result / Evidence
Logged in as `ap`; the lab was marked **Solved**.

Screenshot: screenshots/05_auth_1_solved.png

## Root Cause
Failed-login responses are not uniform: a valid username yields a response that differs (trailing space vs period) from an invalid one. This side channel defeats the generic error message and enables username enumeration followed by brute-forcing.

## Remediation
- Return a byte-for-byte identical, generic error for all failed logins.
- Enforce rate limiting / account lockout and monitor for brute-force patterns.
- Add MFA and CAPTCHA after repeated failures.![Uploading 5.png…]()
