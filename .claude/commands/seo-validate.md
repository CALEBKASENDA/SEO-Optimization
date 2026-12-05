---
description: Validate SEO changes (build, tests, rendered HTML) and record results
argument-hint: "[optional: finding IDs or pages to focus on]"
---

Run Phase E (Validation) from `CLAUDE.md`.

Focus requested by the user: $ARGUMENTS

Steps:
1. Read `CLAUDE.md` and `.claude/instructions/SEO_VALIDATION.md`.
2. Inspect the working tree and diff. Separate your own changes from pre-existing user changes.
3. Run the project's own format, lint, type-check, test, and build scripts where they exist. Do not invent script names.
4. Scan the rendered output with `python3 .claude/scripts/seo_scan.py`, and compare it with the audit or a previous scan when one is available.
5. Give each finding exactly one status: Passed / Failed / Partially verified / Not verified / Not applicable.
6. If your changes caused a regression, fix it, or revert only your own change, and re-run the checks.
7. Save `docs/seo-audit/<today YYYY-MM-DD>-validation.md` in the user's language, without overwriting an existing file.
