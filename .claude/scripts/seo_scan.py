#!/usr/bin/env python3
"""seo_scan.py - dependency-free on-page SEO checker for rendered HTML.

Scans HTML files (for example a build output folder such as dist/, out/,
public/ or _site/) or URLs served by a local/authorized server, and reports
objective on-page signals: title, meta description, canonical, robots
directives, headings, html lang, viewport, image alt attributes, JSON-LD
syntax, Open Graph tags, hreflang, and duplicates across pages.

It does NOT measure rankings, indexation, performance or Core Web Vitals.
Its output is evidence for the audit, not a verdict: every flag still needs
human/agent interpretation in context.

Usage:
    python3 .claude/scripts/seo_scan.py dist/
    python3 .claude/scripts/seo_scan.py index.html about.html
    python3 .claude/scripts/seo_scan.py http://localhost:3000/ http://localhost:3000/about
    python3 .claude/scripts/seo_scan.py dist/ --format json > scan.json
    python3 .claude/scripts/seo_scan.py dist/ --ignore "*/404.html" --ignore "*/admin/*"

Exit codes: 0 = scan completed (even if issues were found), 2 = usage/input error.
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path

SKIP_DIRS = {"node_modules", ".git", ".next", ".nuxt", ".svelte-kit", ".cache", "vendor"}
USER_AGENT = "seo-scan/1.0 (local audit script)"


class PageParser(HTMLParser):
    """Collects SEO-relevant elements from one HTML document."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang: str | None = None
        self.titles: list[str] = []
        self.metas: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []
        self.headings: list[tuple[str, str]] = []
        self.images: list[dict[str, str | None]] = []
        self.jsonld_blocks: list[str] = []
        self.anchors = 0
        self._in_title = False
        self._title_buf: list[str] = []
        self._heading: str | None = None
        self._heading_buf: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "html" and "lang" in a:
            self.html_lang = a["lang"].strip()
        elif tag == "title":
            self._in_title = True
            self._title_buf = []
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading = tag
            self._heading_buf = []
        elif tag == "img":
            self.images.append({
                "src": a.get("src") or a.get("data-src") or "",
                "alt": a.get("alt") if "alt" in a else None,
                "width": a.get("width"),
                "height": a.get("height"),
                "loading": a.get("loading"),
            })
        elif tag == "a" and a.get("href"):
            self.anchors += 1
        elif tag == "script" and a.get("type", "").lower().strip() == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_buf = []

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self._in_title = False
            self.titles.append(" ".join("".join(self._title_buf).split()))
        elif self._heading and tag == self._heading:
            self.headings.append((self._heading, " ".join("".join(self._heading_buf).split())))
            self._heading = None
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld_blocks.append("".join(self._jsonld_buf))

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_buf.append(data)
        if self._heading:
            self._heading_buf.append(data)
        if self._in_jsonld:
            self._jsonld_buf.append(data)


def meta_content(metas: list[dict[str, str]], key: str, attr: str = "name") -> list[str]:
    return [m.get("content", "").strip() for m in metas if m.get(attr, "").lower() == key]


def rel_values(link: dict[str, str]) -> set[str]:
    return set(link.get("rel", "").lower().split())


def jsonld_types(data: object) -> list[str]:
    found: list[str] = []
    if isinstance(data, list):
        for item in data:
            found.extend(jsonld_types(item))
    elif isinstance(data, dict):
        t = data.get("@type")
        if isinstance(t, str):
            found.append(t)
        elif isinstance(t, list):
            found.extend(str(x) for x in t)
        for key in ("@graph", "mainEntity", "itemListElement"):
            if key in data:
                found.extend(jsonld_types(data[key]))
    return found


def analyse(source: str, html: str, headers: dict[str, str] | None = None) -> dict:
    p = PageParser()
    try:
        p.feed(html)
        p.close()
    except Exception as exc:  # malformed HTML should not stop the whole scan
        return {"source": source, "error": f"HTML parse error: {exc}", "issues": []}

    issues: list[dict[str, str]] = []

    def flag(level: str, code: str, message: str) -> None:
        issues.append({"level": level, "code": code, "message": message})

    # Title
    title = p.titles[0] if p.titles else ""
    if not p.titles:
        flag("high", "TITLE_MISSING", "No <title> element.")
    elif not title:
        flag("high", "TITLE_EMPTY", "<title> is empty.")
    if len(p.titles) > 1:
        flag("medium", "TITLE_MULTIPLE", f"{len(p.titles)} <title> elements found.")
    if title and len(title) > 65:
        flag("info", "TITLE_LONG", f"Title is {len(title)} characters; it may be truncated in results (display guidance, not a ranking rule).")

    # Meta description
    descs = meta_content(p.metas, "description")
    desc = descs[0] if descs else ""
    if not descs:
        flag("medium", "DESC_MISSING", "No meta description.")
    elif not desc:
        flag("medium", "DESC_EMPTY", "Meta description is empty.")
    if len(descs) > 1:
        flag("medium", "DESC_MULTIPLE", f"{len(descs)} meta descriptions found.")
    if desc and len(desc) > 160:
        flag("info", "DESC_LONG", f"Meta description is {len(desc)} characters; it may be truncated (display guidance only).")

    # Canonical
    canonicals = [l.get("href", "").strip() for l in p.links if "canonical" in rel_values(l)]
    if not canonicals:
        flag("low", "CANONICAL_MISSING", "No rel=canonical link.")
    elif len(canonicals) > 1:
        flag("high", "CANONICAL_MULTIPLE", f"{len(canonicals)} canonical links: {canonicals}")
    elif canonicals[0] and not canonicals[0].startswith(("http://", "https://")):
        flag("medium", "CANONICAL_RELATIVE", f"Canonical is not absolute: {canonicals[0]!r}")
    elif not canonicals[0]:
        flag("high", "CANONICAL_EMPTY", "Canonical href is empty.")

    # Robots directives (meta + X-Robots-Tag header when scanning URLs)
    robots = meta_content(p.metas, "robots") + meta_content(p.metas, "googlebot")
    if headers and headers.get("x-robots-tag"):
        robots.append(headers["x-robots-tag"])
    robots_joined = ",".join(robots).lower()
    if "noindex" in robots_joined or "none" in robots_joined.replace(" ", "").split(","):
        flag("high", "ROBOTS_NOINDEX", f"noindex directive present: {robots}. Confirm it is intentional.")
    if "nofollow" in robots_joined:
        flag("medium", "ROBOTS_NOFOLLOW", f"nofollow directive present: {robots}.")

    # Headings
    h1s = [text for tag, text in p.headings if tag == "h1"]
    if not h1s:
        flag("medium", "H1_MISSING", "No <h1> heading.")
    elif len(h1s) > 1:
        flag("low", "H1_MULTIPLE", f"{len(h1s)} <h1> headings: {h1s[:5]}")
    if any(tag == "h1" and not text for tag, text in p.headings):
        flag("medium", "H1_EMPTY", "An <h1> has no text (it may contain only an image or icon).")
    levels = [int(tag[1]) for tag, _ in p.headings]
    for prev, cur in zip(levels, levels[1:]):
        if cur > prev + 1:
            flag("info", "HEADING_SKIP", f"Heading level jumps from h{prev} to h{cur}.")
            break

    # Document basics
    if not p.html_lang:
        flag("medium", "LANG_MISSING", "<html> has no lang attribute.")
    if not meta_content(p.metas, "viewport"):
        flag("medium", "VIEWPORT_MISSING", "No meta viewport (mobile rendering).")

    # Images
    no_alt = [i["src"] for i in p.images if i["alt"] is None]
    if no_alt:
        flag("medium", "IMG_ALT_MISSING", f"{len(no_alt)} <img> without alt attribute, e.g. {no_alt[:3]}")
    no_dims = [i["src"] for i in p.images if not (i["width"] and i["height"])]
    if no_dims:
        flag("info", "IMG_NO_DIMENSIONS", f"{len(no_dims)} <img> without width/height attributes (possible layout shift; CSS may already handle it), e.g. {no_dims[:3]}")

    # Structured data
    types: list[str] = []
    for i, block in enumerate(p.jsonld_blocks, 1):
        try:
            types.extend(jsonld_types(json.loads(block)))
        except json.JSONDecodeError as exc:
            flag("high", "JSONLD_INVALID", f"JSON-LD block {i} is not valid JSON: {exc}")
    dupes = sorted({t for t in types if types.count(t) > 1})
    if dupes:
        flag("info", "JSONLD_DUPLICATE_TYPE", f"Repeated schema types (check for conflicts): {dupes}")

    # Social metadata
    og_title = meta_content(p.metas, "og:title", "property")
    og_image = meta_content(p.metas, "og:image", "property")
    if not og_title:
        flag("info", "OG_TITLE_MISSING", "No og:title.")
    if not og_image:
        flag("info", "OG_IMAGE_MISSING", "No og:image.")

    hreflang = [
        {"hreflang": l.get("hreflang", ""), "href": l.get("href", "")}
        for l in p.links if "alternate" in rel_values(l) and l.get("hreflang")
    ]

    return {
        "source": source,
        "title": title,
        "description": desc,
        "canonical": canonicals[0] if len(canonicals) == 1 else canonicals,
        "robots": robots,
        "lang": p.html_lang,
        "h1": h1s,
        "headings_count": len(p.headings),
        "images": len(p.images),
        "links": p.anchors,
        "jsonld_types": types,
        "hreflang": hreflang,
        "issues": issues,
    }


def collect_files(target: Path, ignores: list[str]) -> list[Path]:
    if target.is_file():
        return [target]
    files = []
    for path in sorted(target.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in (".html", ".htm") or not path.is_file():
            continue
        rel = "/" + path.relative_to(target).as_posix()
        if any(fnmatch.fnmatch(rel, pat) for pat in ignores):
            continue
        files.append(path)
    return files


def fetch(url: str, timeout: float) -> tuple[str, dict[str, str], int, str]:
    """Return (body, headers, status, final_url). HTTP errors still return their body."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)  # noqa: S310 - user-supplied audit URL
    except urllib.error.HTTPError as err:
        resp = err
    with resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        body = resp.read().decode(charset, errors="replace")
        headers = {k.lower(): v for k, v in resp.headers.items()}
        return body, headers, resp.getcode(), resp.geturl()


def cross_page_checks(pages: list[dict]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for field, code in (("title", "DUPLICATE_TITLE"), ("description", "DUPLICATE_DESCRIPTION")):
        groups: dict[str, list[str]] = defaultdict(list)
        for page in pages:
            value = page.get(field)
            if isinstance(value, str) and value:
                groups[value].append(page["source"])
        for value, sources in groups.items():
            if len(sources) > 1:
                findings.append({"code": code, "value": value, "pages": sources})
    return findings


def to_markdown(pages: list[dict], cross: list[dict]) -> str:
    order = {"high": 0, "medium": 1, "low": 2, "info": 3}
    totals: dict[str, int] = defaultdict(int)
    for page in pages:
        for issue in page.get("issues", []):
            totals[issue["level"]] += 1
    out = ["# SEO scan (static HTML signals)", ""]
    out.append(f"- Pages scanned: {len(pages)}")
    out.append("- Flags: " + ", ".join(f"{lvl} {totals.get(lvl, 0)}" for lvl in order))
    out.append("- Scope: on-page signals in the HTML received. No ranking, indexation or performance data.")
    out.append("- Flag levels are heuristic triage hints, not final audit severities.")
    out.append("")
    if cross:
        out.append("## Cross-page duplicates")
        out.append("")
        for item in cross:
            out.append(f"- **{item['code']}** ({len(item['pages'])} pages): `{item['value'][:120]}`")
            for src in item["pages"][:10]:
                out.append(f"  - {src}")
            if len(item["pages"]) > 10:
                out.append(f"  - ... and {len(item['pages']) - 10} more")
        out.append("")
    out.append("## Pages")
    out.append("")
    for page in pages:
        out.append(f"### {page['source']}")
        if page.get("status"):
            out.append(f"- HTTP status: {page['status']}" + (f" (final URL: {page['final_url']})" if page.get("final_url") else ""))
        if page.get("error"):
            out.append(f"- ERROR: {page['error']}")
            out.append("")
            continue
        out.append(f"- Title: `{page.get('title', '')}`")
        out.append(f"- Description: `{(page.get('description') or '')[:200]}`")
        out.append(f"- Canonical: `{page.get('canonical')}` | lang: `{page.get('lang')}` | robots: `{page.get('robots')}`")
        out.append(f"- H1: {page.get('h1')} | images: {page.get('images')} | links: {page.get('links')} | JSON-LD: {page.get('jsonld_types')}")
        if page.get("hreflang"):
            out.append(f"- hreflang: {page['hreflang']}")
        for issue in sorted(page["issues"], key=lambda i: order.get(i["level"], 9)):
            out.append(f"- [{issue['level']}] {issue['code']}: {issue['message']}")
        out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dependency-free on-page SEO scan of HTML files or URLs.")
    parser.add_argument("targets", nargs="+", help="HTML files, directories, or http(s) URLs")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--ignore", action="append", default=[], help="glob matched against paths relative to the scanned folder, starting with / (e.g. '*/admin/*'); repeatable")
    parser.add_argument("--delay", type=float, default=0.5, help="seconds between URL requests (default 0.5)")
    parser.add_argument("--timeout", type=float, default=15.0, help="URL request timeout in seconds")
    parser.add_argument("--max-pages", type=int, default=2000, help="safety limit on pages scanned")
    args = parser.parse_args(argv)

    pages: list[dict] = []
    for target in args.targets:
        if target.startswith(("http://", "https://")):
            if len(pages) >= args.max_pages:
                break
            try:
                body, headers, status, final_url = fetch(target, args.timeout)
                page = analyse(target, body, headers)
                page["status"] = status
                if final_url != target:
                    page["final_url"] = final_url
                    page["issues"].append({"level": "info", "code": "REDIRECTED",
                                           "message": f"Request was redirected to {final_url}."})
                if status >= 400:
                    page["issues"].insert(0, {"level": "high", "code": f"HTTP_{status}",
                                              "message": f"HTTP status {status}. Confirm whether this URL should exist."})
            except Exception as exc:
                page = {"source": target, "error": f"fetch failed: {exc}", "issues": []}
            pages.append(page)
            time.sleep(args.delay)
            continue
        path = Path(target)
        if not path.exists():
            print(f"error: {target} does not exist", file=sys.stderr)
            return 2
        for file in collect_files(path, args.ignore):
            if len(pages) >= args.max_pages:
                print(f"warning: stopped at --max-pages={args.max_pages}", file=sys.stderr)
                break
            pages.append(analyse(file.as_posix(), file.read_text(encoding="utf-8", errors="replace")))

    if not pages:
        print("error: no HTML pages found", file=sys.stderr)
        return 2

    cross = cross_page_checks([p for p in pages if not p.get("error")])
    if args.format == "json":
        print(json.dumps({"pages": pages, "cross_page": cross}, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(pages, cross))
    return 0


if __name__ == "__main__":
    sys.exit(main())
