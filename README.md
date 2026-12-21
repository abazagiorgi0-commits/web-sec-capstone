# \# Web Security Capstone Project

# 

# Platform: PortSwigger Web Security Academy (Practitioner labs)

# Scope: 10 labs, 2 Python PoCs, fixes + tests, report, journal, presentation

# 

# \## Repository Structure

# 

# \- `poc/sqli\_template.py` — CLI request helper supporting `--url`, `--param`, `--payload`, `--proxy`, and `--timeout`.

# \- `remediation/safe\_query.py` — In-memory SQLite setup (`init\_db`) and parameterized lookup (`find\_user\_safe`).

# \- `tests/test\_sqli\_remediation.py` — `pytest` suite covering normal lookups and parameterized SQLi payloads.

# 

# \## Setup \& Verification

# 

# ```cmd

# python -m venv .venv

# .venv\\Scripts\\activate

# pip install -r requirements.txt

# python -m pytest -v


## Quick Run

```cmd
pytest -v
python poc\sqli_poc.py --url "https://LAB-HOST/filter" --param "category" --payload "' OR 1=1--"
python poc\idor_poc.py --url "https://LAB-HOST/account?id={id}" --own-id "wiener" --target-id "carlos" --cookie "session=COOKIE"
```
