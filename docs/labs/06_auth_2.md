# Lab 06 — Broken brute-force protection, IP block

**Category:** Authentication  
**Difficulty:** Practitioner  
**Status:** ✅ Solved

## Target
PortSwigger Web Security Academy  
https://portswigger.net/web-security/authentication/password-based/lab-broken-brute-force-protection-ip-block

## Vulnerability
The login endpoint blocks an IP after several consecutive failed logins, but the failed-attempt counter is reset by any successful login from that IP. An attacker who owns a valid account (`wiener:peter`) can interleave a successful login of their own between guesses against a victim (`carlos`), keeping the counter below the block threshold and brute-forcing the victim's password without ever being blocked.

- **Endpoint:** `POST /login`
- **Own credentials:** `wiener:peter`
- **Target:** `carlos`

## Steps

1. Observed that 3 consecutive failed logins block the IP for ~1 minute.
2. Observed that a successful login (`wiener:peter`) resets the counter.
3. Automated the attack: before each `carlos` guess, log in successfully as `wiener:peter` to reset the counter, then submit one `carlos` password.
4. Detected success when the response no longer contained the login error and the request landed on `/my-account`.

## Final result
```
username: carlos
password: monitor
```
Logged in as `carlos` → lab **Solved**.

## Tooling (Python)
Burp Intruder's results table would not render on this machine, so the attack was automated with the standard-library script `bruteforce_ipblock.py`, which interleaves a `wiener:peter` reset login before each `carlos` guess.

## Result / Evidence
Screenshot: screenshots/06_auth_2_solved.png

## Root Cause
Rate-limiting based only on consecutive failures, reset by *any* successful login, is ineffective: an attacker with any valid account can reset the counter at will. Keying the control on source IP alone is also weak (IPs can be rotated/spoofed).

## Remediation
- Track failed attempts per targeted account, not only per IP; do not reset on a successful login to a different account.
- Lock or add increasing delays to the targeted account after repeated failures.
- Add MFA and CAPTCHA after repeated failures, and alert on brute-force patterns.<img width="1917" height="1091" alt="6" src="https://github.com/user-attachments/assets/540ee300-a7ee-4b8e-ae46-4291ffc67ac6" />
