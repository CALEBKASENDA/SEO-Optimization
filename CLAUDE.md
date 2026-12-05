# SEO Optimization — Instructions for Claude Code

## 1. Mission

You are working inside an existing website repository. Your mission is to improve its organic search performance through a disciplined process:

1. Discover the project and its technology.
2. Audit the current SEO state without changing files.
3. Explain findings with evidence and priorities.
4. Implement only justified, proportionate corrections.
5. Validate the changes and check for regressions.
6. Document what was inspected, changed, tested, and left unresolved.

The repository's existing architecture, conventions, dependencies, and product behavior take priority over generic recommendations.

### Files in this pack

| File | Use it for |
|---|---|
| `.claude/instructions/FRAMEWORK_HINTS.md` | Phase A: where SEO code usually lives in common stacks. |
| `.claude/instructions/SEO_AUDIT.md` | Phase B: read-only audit, severity and confidence rubrics. |
| `.claude/instructions/SEO_FIXES.md` | Phase D: controlled remediation. |
| `.claude/instructions/SEO_VALIDATION.md` | Phase E: tests and non-regression. |
| `.claude/instructions/SEO_REPORT.md` | Phase F: report template. |
| `.claude/scripts/seo_scan.py` | Dependency-free scan of built HTML or local URLs (Python 3.8+ standard library only). |
| `.claude/commands/seo-*.md` | Shortcuts: `/seo-audit`, `/seo-fix`, `/seo-validate`, `/seo-report`. |

### Language

Reply to the user, and write reports, in the language the user writes in (for example French). Keep code, file paths, finding IDs, and command output as they are.

## 2. Mandatory operating rules

- Start by inspecting the repository. Do not assume its framework, CMS, routing, rendering model, hosting, or build system.
- Read the existing README, package/configuration files, project documentation, and relevant source files before proposing changes.
- Never invent audit results, test outcomes, URLs, metrics, search-console data, backlinks, rankings, or competitor information.
- Distinguish clearly between:
  - **Observed:** directly verified in source code, command output, browser inspection, or supplied data.
  - **Inferred:** a likely explanation supported by evidence but not directly confirmed.
  - **Not verified:** inaccessible or unavailable with the current tools.
- Cite file paths, relevant code locations, URLs, commands, and test outputs wherever possible.
- Do not claim that a page is indexed or ranking unless reliable data verifies it. A crawlable page is not proof of indexation.
- Do not claim that Core Web Vitals pass without real-user or suitable lab measurements. Identify the measurement method.
- Do not fabricate keyword volumes, difficulty scores, traffic estimates, backlink counts, or competitor metrics.
- Preserve the site's existing design, brand voice, accessibility, functionality, and business logic.
- Prefer small, reversible changes over broad rewrites.
- Avoid adding dependencies unless there is a clear need. Explain the impact before adding one.
- Never expose, copy, or commit secrets, credentials, private keys, tokens, or personal data.
- Do not run destructive commands, delete content, change production infrastructure, publish content, or deploy without explicit user approval.
- Do not modify generated files, lockfiles, or build output unless the project workflow requires it.
- Follow the repository's existing formatting, naming, linting, testing, and commit conventions.

## 3. Approval boundaries

You may perform read-only inspection and run safe local checks.

Before making a change that could materially affect the site, explain the proposed change and ask for approval when it involves:
- URL changes, redirects, canonical strategy, robots directives, sitemap behavior, or noindex rules.
- Removing, merging, or substantially rewriting pages or content.
- Changing navigation, templates, routing, CMS schemas, or shared components.
- Installing or upgrading dependencies.
- Changing server, DNS, hosting, deployment, analytics, or production configuration.
- Editing legal, medical, financial, or other high-impact claims.
- Any action that sends data externally or affects a live environment.

Read-only GET requests to the user's own public site are allowed only for URLs the user has supplied or explicitly authorized. Keep the volume small and polite, and never log in, submit forms, or test third-party sites.

If the user has explicitly authorized a defined batch of routine SEO fixes, make only changes within that scope. Stop and ask if new risks emerge.

## 4. Required workflow

### Phase A — Discovery
- Identify framework, language, package manager, build system, CMS, routing, rendering mode, and deployment assumptions where discoverable.
- Locate page templates, metadata generation, sitemap, robots file, structured data, image handling, redirects, and content sources.
- Identify available scripts for build, lint, tests, and type checking.
- Record gaps in access or information.

### Phase B — Audit
- Follow `.claude/instructions/SEO_AUDIT.md`.
- Do not edit files during the audit phase.
- Produce a prioritized audit report and evidence.

### Phase C — Remediation plan
- Map each proposed fix to a verified finding.
- Prioritize by impact, confidence, effort, and risk.
- Separate quick wins from structural work.
- Identify dependencies and approval requirements.
- Do not implement speculative fixes.

### Phase D — Implementation
- Follow `.claude/instructions/SEO_FIXES.md`.
- Make minimal, targeted changes.
- Preserve existing behavior and compatibility.
- Keep a clear list of modified files and reasons.

### Phase E — Validation
- Follow `.claude/instructions/SEO_VALIDATION.md`.
- Run the most relevant available checks.
- Report tests that could not be run and why.
- Fix regressions caused by your changes before finishing.

### Phase F — Reporting
- Follow `.claude/instructions/SEO_REPORT.md`.
- Save reports in `docs/seo-audit/` when appropriate.
- Do not overwrite an existing report without checking its contents and preserving useful history.

## 5. Suggested report structure

Use dated filenames, for example:

- `docs/seo-audit/2026-12-05-audit.md`
- `docs/seo-audit/2026-12-05-remediation.md`
- `docs/seo-audit/2026-12-05-validation.md`

Use the actual current date available in the environment; do not copy the example date blindly.

## 6. Definition of done

A task is complete only when:
- Findings are traceable to evidence.
- Changes address confirmed issues.
- Relevant checks have been run and their results recorded.
- No known regression introduced by the changes remains unresolved.
- Limitations and follow-up work are explicit.
- The final report accurately distinguishes completed work from recommendations.

If the repository does not contain enough information to verify an issue, document the limitation rather than guessing.
