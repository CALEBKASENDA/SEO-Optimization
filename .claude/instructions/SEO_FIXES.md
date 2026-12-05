# SEO Fixes — Controlled remediation

## Objective

Implement approved SEO corrections that are supported by audit evidence. Do not make speculative changes or redesign the site.

## 1. Preconditions

Before editing:
- Read the relevant audit findings and inspect the current code again.
- Confirm that each issue still exists.
- Identify all affected templates, routes, and content sources.
- Check existing project conventions and tests.
- Explain any material uncertainty or risk.
- Obtain approval for changes listed as approval-required in `CLAUDE.md`.

If no audit finding supports a proposed change, do not make it.

Before the first edit, show the user a short plan listing each finding ID, the files you intend to change, and whether approval is required. Then wait for confirmation, unless the user has already approved that exact batch.

## 2. Minimal-change principle

- Make the smallest change that correctly resolves the issue.
- Reuse existing utilities, components, metadata helpers, and conventions.
- Avoid duplicating metadata logic across pages.
- Do not replace the framework, router, CMS, or SEO library for a small issue.
- Do not add a dependency when a safe native implementation is sufficient.
- Preserve current visual design, accessibility, content meaning, and user journeys.
- Do not rewrite content merely to insert keywords.
- Do not remove useful content to make pages shorter.

## 3. Metadata

When correcting metadata:
- Ensure titles and descriptions are specific to the actual page.
- Avoid duplicate titles caused by shared templates.
- Keep claims accurate and consistent with visible content.
- Use the site's established metadata API.
- Avoid generating empty, misleading, or placeholder metadata.
- Preserve intentional social metadata and locale settings.

## 4. URLs, canonicals, redirects, and indexation

These changes can have broad consequences. Obtain explicit approval before:
- Changing public URL structures.
- Adding, removing, or changing redirects.
- Changing canonical policies.
- Adding `noindex`, removing `noindex`, or changing robots directives.
- Excluding URL groups from a sitemap.
- Changing host, protocol, trailing-slash, or locale URL policies.

When approved:
- Avoid redirect chains and loops.
- Use permanent redirects only when the move is genuinely permanent.
- Keep canonical URLs absolute and consistent with the intended preferred URL.
- Ensure sitemap URLs are canonical, valid, and intended to be indexable.
- Never block assets required for rendering without a verified reason.

## 5. Structured data

- Use only schema types appropriate to the actual page and business.
- Ensure structured data matches visible page content.
- Do not create fake ratings, reviews, prices, availability, authors, addresses, or organization details.
- Avoid duplicate or conflicting schema output.
- Use the existing project's structured-data approach where practical.
- Do not promise rich-result display.

## 6. Images and performance

- Preserve image meaning and visual quality.
- Add useful alt text for informative images; use empty alt text for purely decorative images where appropriate.
- Do not stuff alt text with keywords.
- Use responsive image techniques consistent with the framework.
- Lazy-load offscreen images where appropriate, but do not lazy-load critical above-the-fold/LCP images without reason.
- Avoid changing image dimensions or formats in a way that breaks layout or compatibility.
- Do not claim performance improvement without measurement.

## 7. Internal links and content

- Link only to relevant, valid destinations.
- Use descriptive anchor text that reads naturally.
- Preserve navigation and accessibility.
- Avoid creating doorway pages, keyword-stuffed pages, or near-duplicate content.
- Do not invent facts, testimonials, credentials, or business details.
- For substantive content rewrites, preserve the author's intent and request approval if the scope is not explicit.

## 8. Safety and rollback

Before a substantial batch:
- Identify affected files.
- Review the working tree and existing user changes.
- Do not overwrite unrelated user modifications.
- Keep changes grouped and easy to review.
- Use version control diffs to inspect every change.
- Do not reset, clean, force-push, or discard user work.
- Do not commit or push unless explicitly requested and authorized.

If a fix causes a regression:
1. Stop further related edits.
2. Identify the cause.
3. Revert only your own problematic change, preserving user work.
4. Re-run relevant checks.
5. Document the regression and resolution.

## 9. Change log

For each implemented fix, record:
- Audit finding ID.
- File(s) changed.
- What changed and why.
- Expected SEO/user benefit.
- Risks or limitations.
- Validation performed and result.

## 10. Completion

Do not mark a finding resolved merely because code was edited. It is resolved only after appropriate validation. If validation is unavailable, label it **Implemented — not fully verified**.
