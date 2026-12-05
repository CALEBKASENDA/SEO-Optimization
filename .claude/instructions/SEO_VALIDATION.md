# SEO Validation — Tests and non-regression

## Objective

Verify that approved SEO changes work as intended and have not damaged existing functionality. Use the repository's existing scripts and safe test methods.

## 1. Establish the baseline

Before testing:
- Identify package manager and available scripts.
- Review existing test/build/lint/type-check commands.
- Check the current working tree and distinguish pre-existing changes from your own.
- Identify relevant routes, templates, and page types affected.
- Do not run destructive or production-impacting tests.

## 2. Code and build validation

Run relevant available checks, such as:
- Formatting check.
- Lint.
- Type check.
- Unit/integration tests.
- Production build.

Use the project's documented commands. Do not invent script names. If a check cannot run, state why and what was attempted.

## 3. Page and HTTP validation

Where local runtime or authorized browser access is available, verify:
- Important pages load successfully.
- Expected HTTP status codes are returned.
- Redirects reach the intended destination without loops.
- No unexpected 404/5xx responses are introduced.
- Canonical URLs match the intended preferred URLs.
- Robots directives are correct.
- Sitemap URLs resolve and are intended to be indexable.
- Internal links point to valid destinations.

Do not test or modify a live production environment without authorization.

## 4. On-page validation

For representative affected pages, inspect:
- Title and meta description output.
- Canonical tag.
- Robots meta/header directives.
- Main heading and heading hierarchy.
- Open Graph/social metadata where relevant.
- Image alt text and loading behavior.
- Internal links and breadcrumbs.
- Language and `hreflang` where applicable.

Check rendered HTML where possible, not only source templates. State when only source-level inspection was possible.

The bundled scanner gives a repeatable before/after comparison:

```bash
# before your changes (or from the audit), and again after
python3 .claude/scripts/seo_scan.py <build-folder> --format json > <scratch-dir>/scan-before.json
python3 .claude/scripts/seo_scan.py <build-folder> --format json > <scratch-dir>/scan-after.json
```

Compare the two runs for the pages you changed and for a sample of pages you did not change, so that template-wide regressions are visible. Keep these files outside the repository unless the user asks to keep them.

## 5. Structured data validation

- Confirm JSON-LD parses as valid JSON.
- Check that properties reflect visible page content.
- Check for duplicate or conflicting schema blocks.
- Use an available validator only if accessible.
- Record validator name, date, tested URL, and result.
- Do not equate valid syntax with rich-result eligibility or display.

## 6. Performance and mobile validation

If suitable tools are available:
- Run a consistent Lighthouse or equivalent test.
- Record URL, environment, device profile, and date.
- Compare before/after measurements only when the test conditions are comparable.
- Inspect responsive layout and mobile navigation.
- Check for layout shifts, broken images, console errors, and excessive blocking resources.

If no reliable measurement is available, report **Not measured**. Never invent performance scores or Core Web Vitals.

## 7. Non-regression

Check that changes have not broken:
- Navigation and menus.
- Forms and calls to action.
- Authentication or account flows, if applicable.
- Search, filtering, pagination, and other key interactions.
- Responsive layouts.
- Existing analytics/consent behavior.
- Content rendering and localization.
- Accessibility basics relevant to the changed components.

Run targeted tests first, then broader checks where practical.

## 8. Validation statuses

Use exactly one of these statuses per finding:
- **Passed:** relevant verification succeeded.
- **Failed:** verification found a problem.
- **Partially verified:** some checks passed, but material checks remain.
- **Not verified:** no reliable verification was possible.
- **Not applicable:** the check does not apply.

Do not use “Passed” when only code inspection was performed and runtime behavior remains untested.

## 9. Validation record

For every tested change, record:
- Finding ID.
- URL or file path.
- Command/tool and relevant configuration.
- Date/environment where relevant.
- Result and evidence.
- Status.
- Remaining limitation.

## 10. Final gate

Before declaring completion:
- Inspect the full diff.
- Confirm no unrelated files were changed.
- Confirm no secrets or debug artifacts were added.
- Confirm all relevant checks and failures are documented.
- Identify any unresolved regression.
- Do not commit, push, or deploy unless the user explicitly requested and approved that action.
