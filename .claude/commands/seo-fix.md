---
description: Implement approved SEO fixes from the latest audit, with a plan first
argument-hint: "[finding IDs to fix, e.g. TECH-001 ONPAGE-003, or 'quick wins']"
---

Run Phases C (Remediation plan) and D (Implementation) from `CLAUDE.md`.

Findings requested by the user: $ARGUMENTS

Steps:
1. Read `CLAUDE.md` and `.claude/instructions/SEO_FIXES.md`. Find the most recent audit in `docs/seo-audit/`. If there is none, stop and suggest `/seo-audit` first.
2. If no finding IDs were given, propose a short batch of low-risk, no-approval-needed quick wins from the audit, then ask which ones to apply.
3. For each selected finding, re-check the current code to confirm the issue still exists.
4. Present a plan: finding ID → files to change → change → approval required (yes/no). **Wait for the user's confirmation before editing**, unless they have already approved this exact batch.
5. Apply minimal changes that follow the project's conventions. Keep a change log as described in `SEO_FIXES.md` section 9.
6. Do not commit, push, or deploy unless the user explicitly asks.
7. Finish by suggesting `/seo-validate`.
