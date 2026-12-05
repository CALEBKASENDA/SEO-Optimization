---
description: Run a read-only SEO audit of this repository and write a dated report
argument-hint: "[optional scope, e.g. 'blog pages only' or a site URL]"
---

Run Phases A (Discovery) and B (Audit) from `CLAUDE.md`.

Scope requested by the user: $ARGUMENTS
(If empty, audit the whole site.)

Steps:
1. Read `CLAUDE.md`, `.claude/instructions/FRAMEWORK_HINTS.md`, `.claude/instructions/SEO_AUDIT.md`, and `.claude/instructions/SEO_REPORT.md`.
2. Discover the stack and the SEO-relevant files. List any access gaps.
3. If it can be done safely, build the site or start its local preview, then run `python3 .claude/scripts/seo_scan.py` on the output. If not, explain why and rely on source inspection.
4. Audit every section of `SEO_AUDIT.md`. Use its severity and confidence rubrics. Label each point Observed / Inferred / Not verified.
5. **Do not modify any project file**, except the report itself.
6. Save the report as `docs/seo-audit/<today YYYY-MM-DD>-audit.md` after checking that no existing file would be overwritten. Write it in the user's language.
7. Finish with: the top 5 priorities, the items needing approval, the data or access that would improve the audit, and an explicit statement that no project files other than the report were modified.
