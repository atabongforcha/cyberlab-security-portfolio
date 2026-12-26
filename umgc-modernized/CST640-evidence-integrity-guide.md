# Evidence integrity — synthetic file demonstration

Supports CST640-P02. The demo creates only a temporary fictional evidence file, copies it, verifies SHA-256, changes the working copy and checks that the changed copy no longer matches. It confirms that the original byte sequence remains unchanged. No real disk acquisition, imaging tool, physical device, live VM or legal chain-of-custody claim.

Run with Python 3:

```bash
python3 verify.py
```

Expected: three true checks and PASS. See `offline-result.json` for the actual local reference run. A live acquisition, custody review and project-level validation remain pending.
