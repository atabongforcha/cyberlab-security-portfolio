# Integrating into an existing repository

The archive is a staging package, not a remote GitHub change. Use an existing cybersecurity portfolio repository rather than creating a replacement. Confirm its owner, URL, default branch, structure, and visibility before applying anything. If public, review the content and approve publishing first.

## Safe branch workflow

In a clone of the existing portfolio, with a clean working tree:

```bash
git status --short
git switch -c umgc-modernization-2026
# From the unzipped staging package, copy the entire umgc-modernized directory
# into the existing clone as a new top-level folder. Do not overwrite an existing path.
git add -- umgc-modernized/
git diff --cached --stat
git diff --cached --check
# Review the staged content before continuing.
git commit -m "Add modernized UMGC cybersecurity case studies"
# Only after review and approval, push the branch and open a PR against the actual default branch.
```

Preserve current README and project directories. Add one link to `umgc-modernized/README.md` to the existing README on the review branch after verifying existing naming and navigation. Do not force push, replace files, rewrite history, or automatically merge. If a folder already exists, compare and resolve differences rather than overwriting.

## Suggested recruiter-facing introduction

> Independent modernization of 31 graduate cybersecurity project folders across six UMGC courses, organized around security architecture, IAM, cloud/DevSecOps, threat detection, DFIR, risk and leadership. Includes reproducible synthetic detection tests and explicit validation status; live results are reported only after verification.

Use this as a proposed README entry, not as a claim of professional production implementation. Pin or feature the strongest verified portfolio case studies after the PR is approved.
