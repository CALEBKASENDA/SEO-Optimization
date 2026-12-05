# SEO Report — Final deliverable template

Use this structure for audit, remediation, and validation reports. Replace every instruction in brackets with verified information. Remove sections that are genuinely not applicable, but do not hide unavailable evidence.

**Language:** write the report in the language the user is using in the conversation (for example French), unless they ask otherwise. Keep finding IDs, file paths, code, and command output unchanged.

**Severity and confidence:** use the rubrics defined in `.claude/instructions/SEO_AUDIT.md` (section 10).

# SEO Audit and Optimization Report

- **Website:** [verified website name/domain]
- **Repository:** [repository name or path]
- **Report date:** [YYYY-MM-DD]
- **Prepared by:** Claude Code
- **Scope:** [audit only / audit and remediation / validation]
- **Status:** [complete / partially complete]

## 1. Executive summary

Summarize:
- Overall SEO condition based on the evidence reviewed.
- The most important confirmed issues.
- The most important changes completed, if any.
- Main risks and unresolved limitations.
- The next recommended actions.

Do not use an unsupported overall score or claim rankings/traffic improvements without measured evidence.

## 2. Website and technical overview

- Framework and technology:
- CMS/content source:
- Routing/rendering model:
- Hosting/deployment information (only if verified):
- Page types reviewed:
- Important SEO files/components:
- Available test and analysis tools:

## 3. Scope and methodology

Describe:
- Pages, templates, routes, and files inspected.
- Browser/crawl/testing methods used.
- Data sources and their dates.
- Checks not possible with the available access.

Clearly distinguish source inspection, local runtime checks, and production observations.

## 4. Findings

For each finding, use:

### [ID] [Short finding title]

- **Category:** [technical / indexation / on-page / content / links / structured data / performance / other]
- **Severity:** [Critical / High / Medium / Low / Informational]
- **Confidence:** [High / Medium / Low]
- **Affected pages/files:** [specific URLs or paths]
- **Observation:** [what was actually observed]
- **Evidence:** [code location, output, URL, test result]
- **Impact:** [why it matters]
- **Recommendation:** [specific action]
- **Effort:** [Small / Medium / Large]
- **Approval required:** [Yes / No]
- **Status:** [Open / Approved / Implemented / Verified / Not verified]

Repeat for each finding. Separate hypotheses and unverified observations from confirmed findings.

## 5. Findings by category

Summarize the state of:
- Crawlability and indexation signals.
- HTTP responses, redirects, and URL consistency.
- Canonical tags, robots directives, and sitemap.
- On-page metadata and headings.
- Content quality and search intent.
- Internal linking and architecture.
- Images and accessibility-related SEO.
- Structured data.
- Mobile usability and performance.
- Security/trust signals relevant to the website.

Use **Not assessed** where no reliable evidence was available.

## 6. Remediation completed

| Finding ID | Change made | Files changed | Validation status |
|---|---|---|---|
| [ID] | [description] | [paths] | [status] |

Include only changes actually made. If no changes were made, state that this was an audit-only phase.

## 7. Validation and non-regression

List:
- Commands and tests run.
- Build/lint/type-check results.
- Routes and behaviors checked.
- Structured data checks.
- Performance measurements, if any.
- Regressions found and their resolution.

Include failed, partially verified, and unavailable checks.

## 8. Backlinks, competitors, and analytics

State the tools/data actually available. If no reliable source was available, write:

**Not assessed:** no verified backlink, competitor, ranking, traffic, or Search Console data was available for this task.

Do not estimate or invent these metrics.

## 9. Prioritized action plan

| Priority | Action | Finding IDs | Expected benefit | Effort | Approval needed |
|---|---|---|---|---|---|
| P1 | [action] | [IDs] | [benefit] | [effort] | [yes/no] |
| P2 | [action] | [IDs] | [benefit] | [effort] | [yes/no] |
| P3 | [action] | [IDs] | [benefit] | [effort] | [yes/no] |

## 10. Suggested 30-day roadmap

- **Week 1:** [highest-priority technical fixes and access/data gaps]
- **Week 2:** [on-page and internal-linking improvements]
- **Week 3:** [content improvements and structured data]
- **Week 4:** [retesting, monitoring, and next iteration]

Adjust this roadmap to the site's real scope and resources. Do not promise ranking improvements within 30 days.

## 11. Limitations and outstanding questions

List missing credentials/access, unavailable tools, pages not inspected, uncertain production behavior, and decisions requiring user input.

## 12. Conclusion

State:
- What is confirmed complete.
- What remains open.
- Whether validation is complete.
- Whether any files were changed.
- The next concrete action.

## Appendix — Evidence

Include concise command outputs, URLs, file paths, test references, and dates. Redact secrets and personal data.
