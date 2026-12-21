# Lab 10 - Path Traversal (Arbitrary File Read)

- Objective: Confirm directory-escape sequences expose files outside the intended base directory.
- Steps / Payload:
  1. Test filename/path parameter with traversal probes (e.g. ../, URL-encoded or double-encoded variants).
  2. Compare error vs file-content responses and verify canonical path enforcement.
- Root Cause: Raw path concatenation without canonicalization or base-directory boundary checks.
- Remediation: Resolve paths with realpath/Path.resolve, verify common-prefix boundary, and map via safe IDs.
