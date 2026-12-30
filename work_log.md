# Working Journal — Web Security Project

Environment: Windows 11, Python 3.11, Burp Suite Community, Git
Platform: PortSwigger Web Security Academy
Repo: github.com/abazagiorgi0-commits/web-sec-capstone

---

## December 21 — Getting Started

On the first day I set up the project. I created the Git repo, added `.gitignore`, and organized the folders — `docs/labs` (lab reports), `poc` (scripts), `remediation`, and `tests`.

Then I made the first Python scripts: `sqli_poc.py` and `idor_poc.py` (and `sqli_template.py` to make sending requests easier). I also made the remediation modules — `safe_query.py` and `access_control.py` — where one side has the vulnerable code and the other side the fixed one, plus pytest tests to show the difference. I ran the tests and they all passed.

I left the lab reports as empty templates for now, to fill in later once I actually did each lab.

## December 22 — SQL Injection and Access Control

On this day I did the first 4 labs.

- **Lab 01 (SQLi)** — when I put in a single quote, it gave me a 500 error, that's how I realized it was injection. With `ORDER BY` I found out there were 2 columns, and with `UNION SELECT @@version` I pulled the database version.
- **Lab 02 (SQLi)** — with `information_schema` I listed the tables and columns, pulled the passwords, and logged in as administrator.
- **Lab 03 (Access Control)** — the front-end blocked `/admin`, but the back-end trusted the `X-Original-URL` header. Using that I got into the admin panel and deleted a user.
- **Lab 04 (Access Control)** — the admin check was only on POST; when I sent the same thing with GET, it went through and I escalated privileges.

I wrote each lab into `docs/labs` and committed it.

## December 25 — Feedback from the Lecturer

I shared the repo with the lecturer. He told me the markdown didn't render well in the README; the rest was good.

## December 30 — Remaining Labs and Problems

- First I fixed the README (every line had a `#` in front and the symbols were escaped — it was because I'd created it with `echo`). I fixed the same problem in the old lab docs too.
- **Lab 07 (XSS)** — I broke out of the select with the payload `"></select><img src=1 onerror=alert(1)>`.
- **Lab 08 (XSS)** — it was AngularJS, the payload `{{$on.constructor('alert(1)')()}}` worked.
- **Lab 09 (SSRF)** — localhost was blocked, I bypassed it with `127.1`; the word `admin` was blocked too, I bypassed it with `%2561dmin` and deleted carlos.
- **Lab 10 (Path Traversal)** — with `....//....//....//etc/passwd` I read `/etc/passwd`.

- **Problem:** the last two auth labs needed Burp Intruder, but the Intruder results table kept coming up empty on my computer (0 rows). I tried restarting Burp, changing the DPI settings, changing the font — nothing helped.
- **Solution:** I did it with Python scripts in the terminal so I could avoid Burp altogether.
  - **Lab 05** — `enum_usernames.py` compared the error-message texts (length didn't work, it jumped around too much). The valid user's error had a space instead of a period — the username turned out to be `ap`. Then `enum_passwords.py` found the password — `love`.
  - **Lab 06** — `bruteforce_ipblock.py` logged into my own account (wiener:peter) before every attempt so the IP block wouldn't kick in. carlos's password turned out to be `monitor`.

- At the end I took a screenshot of every lab as evidence, uploaded the scripts to `poc/`, and updated the README with the full list of labs.

## Conclusions

I learned a lot. The main thing I understood: blacklists and simple checks are easy to get around — allow-lists, parameterized queries, and exactly identical error messages are much better. Also — when a tool doesn't work, writing your own script is the way out (and I understood better what's actually happening).

## Resources and Assistance Used

- **PortSwigger Web Security Academy** — labs, videos and learning materials, official solutions.
- **Burp Suite Community** — proxy and repeater.
- **Google** — to find the right direction.
- **AI assistant** — I don't know English and grammar well, so I mainly used it to write the documentation: I explained what I was doing and it helped me translate, and also structurally — so the texts would be laid out nicely and not get mixed up with each other. Also, together with Google, to find the right path.
