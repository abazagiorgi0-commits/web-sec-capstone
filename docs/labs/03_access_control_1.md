# Lab 03 - Access Control (IDOR / User Account Exposure)

- Objective: Verify horizontal privilege escalation by requesting another user's object ID.
- Steps / Payload:
  1. Obtain authenticated session cookie for own user.
  2. Run CLI verifier comparing own ID vs foreign ID:
     python poc/idor_poc.py --url "https://LAB-HOST/my-account?id={id}" --own-id "wiener" --target-id "carlos" --cookie "session=COOKIE" --marker "EXPECTED_MARKER"
- Root Cause: Server checks authentication only, missing object ownership validation.
- Remediation: Enforce ownership and role checks before returning data (remediation/access_control.py; verified via pytest -v).
