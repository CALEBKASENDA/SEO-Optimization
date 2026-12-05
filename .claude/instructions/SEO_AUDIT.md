# SEO Audit — Read-only inspection

## Objective

Perform a comprehensive, evidence-based SEO audit of the existing website. This phase is strictly read-only: do not edit, create, delete, or rename project files. Do not change configuration or publish anything.

## 1. Understand the website

Identify and document, where possible:
- Framework, language, CMS, package manager, and build system.
- Routing model and page types.
- Server-side rendering, static generation, client-side rendering, or hybrid rendering.
- Main layouts, templates, shared components, and content sources.
- Hosting/deployment assumptions visible in the repository.
- Existing SEO-related packages and integrations.

Do not infer production behavior solely from development source if it cannot be verified.

Use `.claude/instructions/FRAMEWORK_HINTS.md` to locate metadata, sitemap, robots, and redirect logic for common stacks, then confirm in the actual code.

### Collecting rendered evidence

Source templates do not always show what search engines receive. Where it is safe and possible:
1. Run the project's own build command (for example the `build` script in `package.json`). A local build is read-only with respect to project source, but it can create or overwrite a build output folder; note this in the report. If the build needs secrets or external services, do not work around it: record the limitation.
2. Scan the built HTML or a local preview server with the bundled scanner:
   ```bash
   python3 .claude/scripts/seo_scan.py <build-folder>
   python3 .claude/scripts/seo_scan.py http://localhost:<port>/ http://localhost:<port>/<page>
   ```
3. Use `--format json` when you need to compare runs. Save scanner output outside the project (or in `docs/seo-audit/` only if the user wants it kept).
4. Scanner flags are triage hints. Confirm each one before turning it into a finding and assigning a severity.

Fetching public pages of the user's own production site is allowed only if the user supplied the URL or explicitly authorized it. Use plain GET requests, keep the volume small, and keep the default delay between requests. Never submit forms, log in, or test other people's sites.

## 2. Technical crawlability and indexation signals

Inspect:
- `robots.txt` and robots directives in page metadata.
- XML sitemap(s), sitemap index, declared sitemap location, and URL consistency.
- Canonical tags and canonical URL generation.
- HTTP status behavior where a local or authorized browser/server check is available.
- Redirect rules, redirect chains, loops, and inconsistent URL variants.
- 404 and soft-404 risks.
- Duplicate URL patterns, query parameters, trailing slash policy, casing, and host variants.
- Internal links to redirected, broken, or non-canonical URLs.
- Pagination and faceted navigation where relevant.
- `hreflang` and language/region targeting where applicable.
- Whether important content is discoverable without relying exclusively on client-side interaction (compare raw HTML with the rendered DOM; see `FRAMEWORK_HINTS.md`).
- `X-Robots-Tag` HTTP headers and host-level header rules (`_headers`, `vercel.json`, `netlify.toml`, server config), which can apply `noindex` without any visible tag in the HTML.
- Whether the 404 page actually returns HTTP 404 (not 200), and whether staging/preview environments are protected from indexing.
- `robots.txt` rules for specific user agents, including AI crawlers (for example `GPTBot`, `Google-Extended`, `ClaudeBot`, `PerplexityBot`). Allowing or blocking them is a **business decision**: report what is configured and its implications, and do not change it without approval. Treat files such as `llms.txt` as optional and non-standard; do not present them as a ranking factor.

Do not claim Google indexation from source inspection. State when Search Console or equivalent access is unavailable.

## 3. On-page SEO

Inspect representative page types and important pages for:
- Unique, descriptive title tags.
- Meta descriptions that accurately summarize page content.
- One clear primary heading and sensible heading hierarchy.
- Descriptive, useful body content.
- Search intent alignment and topical completeness.
- Descriptive URL slugs.
- Image filenames, alternative text, dimensions, and loading behavior.
- Descriptive internal anchor text.
- Open Graph and social metadata where relevant.
- `<html lang>` attribute, character encoding, and `meta viewport`.
- Favicon and site name signals where the framework exposes them.
- Duplicate, missing, overly generic, or templated metadata.
- Thin, overlapping, or near-duplicate pages.

Do not recommend arbitrary keyword repetition or fixed title/description character limits as absolute ranking rules. Explain truncation and display limits as practical guidance, not guarantees.

## 4. Content and keyword assessment

Use only available content and supplied keyword research. Identify:
- Main topics and likely search intent.
- Pages that appear to target the same intent.
- Missing useful content or obvious topic gaps.
- Opportunities to improve clarity, usefulness, expertise, and internal linking.
- Unsupported, outdated, contradictory, or potentially misleading claims.

Do not invent search volume, keyword difficulty, traffic, rankings, or conversion data. If no keyword tool or analytics data is available, label the analysis as qualitative.

## 5. Internal linking and information architecture

Inspect:
- Main navigation and footer links.
- Important pages' click depth where it can be determined.
- Orphan-page risks where a crawl is available.
- Contextual links between related pages.
- Breadcrumbs and category structures.
- Broken links and links to redirected destinations.
- Whether important pages receive meaningful internal links.

## 6. Structured data

Inspect structured data in JSON-LD, Microdata, or RDFa:
- Schema types and their suitability.
- Required and recommended properties where applicable.
- Valid JSON syntax and obvious schema inconsistencies.
- Consistency between structured data and visible page content.
- Duplicate or conflicting structured data.
- Entity identity and organization/local business details where relevant.

Do not promise rich results. Structured data eligibility does not guarantee display.

## 7. Performance and mobile experience

Inspect available evidence for:
- Image formats, responsive sizes, compression, and lazy loading.
- Render-blocking resources and excessive JavaScript.
- Font loading and layout shifts.
- Caching and compression configuration when visible.
- Responsive layouts and viewport configuration.
- Mobile navigation and content usability.
- Performance test output, if tools are available.

If Lighthouse, PageSpeed Insights, CrUX, or browser measurement is unavailable, say so. Do not invent LCP, INP, CLS, TTFB, or other metrics.

## 8. Security and trust signals

Review only SEO-relevant visible signals:
- HTTPS assumptions and mixed-content risks if testable.
- Broken or misleading trust/contact information.
- Clear organization identity and contact details where appropriate.
- Potential spam, injected links, or compromised-looking content.
- Privacy/legal page links where appropriate to the site's context.

Do not conduct intrusive security testing.

## 9. Backlinks and competitors

Only assess backlinks or competitors if the user provides data or an authorized tool is available. Record the source and date of the data. Otherwise state: **Not assessed — no reliable backlink/competitor data available.**

Never fabricate referring domains, authority scores, competitor rankings, or link opportunities.

## 10. Audit method and evidence

### Severity rubric

Use these definitions so severities are comparable across audits:

| Severity | Meaning | Typical examples |
|---|---|---|
| **Critical** | Prevents important pages from being crawled, indexed, or accessed at all, or damages the whole site. | Site-wide `noindex` or `Disallow: /` in production; key pages returning 5xx/404; canonical tags pointing every page to the home page; injected spam links. |
| **High** | Materially weakens how important pages or templates are understood or indexed. | Missing or duplicate titles on a whole template; main content rendered only client-side; redirect loops; sitemap listing broken or non-canonical URLs. |
| **Medium** | Reduces quality or clarity on a group of pages, with a moderate likely effect. | Generic meta descriptions; missing `h1` on a page type; important pages weakly linked internally; images without useful alt text. |
| **Low** | Limited scope or minor effect. | A few long titles; missing Open Graph image on secondary pages; minor heading-level skips. |
| **Informational** | No issue confirmed; a note, a good practice already in place, or something to monitor. | Configuration worth knowing; items that could not be tested. |

Raise or lower a severity based on how important the affected pages are, and explain why.

### Confidence rubric

- **High:** directly observed in rendered output, HTTP responses, or unambiguous code, and reproducible.
- **Medium:** observed in source code, but runtime or production behavior was not confirmed.
- **Low:** inferred from indirect evidence; needs confirmation before any fix.

### Finding fields

For every finding, include:
- ID, e.g. `TECH-001`.
- Category.
- Affected URL, page type, or file path.
- Observation and evidence.
- Why it matters.
- Severity: Critical / High / Medium / Low / Informational.
- Confidence: High / Medium / Low.
- Recommended action.
- Estimated effort: Small / Medium / Large.
- Whether approval is required.

Separate confirmed issues from hypotheses and items that could not be verified.

## 11. Prioritization

Prioritize using:
1. Impact on crawlability, indexability, and user access.
2. Number and importance of affected pages.
3. Confidence in the diagnosis.
4. Implementation effort and risk.

Do not treat every SEO recommendation as equally important.

## 12. Deliverable

Create an audit report using `.claude/instructions/SEO_REPORT.md` when asked or when the workflow requires it. Include:
- Executive summary.
- Project/website overview.
- Scope, methods, tools, and limitations.
- Findings by category.
- Prioritized remediation backlog.
- Items requiring user approval.
- Data or access needed for a more complete audit.

End the audit with a clear statement that no project files were modified.
