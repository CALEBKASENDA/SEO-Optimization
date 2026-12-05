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
- Whether important content is discoverable without relying exclusively on client-side interaction.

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
