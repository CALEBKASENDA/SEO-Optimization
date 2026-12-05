# Framework hints — Where SEO usually lives

## Purpose

Use this file during Phase A (Discovery) to find SEO-relevant code faster. These are **starting points, not facts about the current repository**. Always confirm in the actual code, configuration, and installed versions before relying on any hint. Versions differ; projects customize.

## How to identify the stack

Check, in this order:
1. Lockfiles and manifests: `package.json` (+ `package-lock.json` / `pnpm-lock.yaml` / `yarn.lock` / `bun.lockb`), `composer.json`, `Gemfile`, `go.mod`, `requirements.txt` / `pyproject.toml`.
2. Framework config files: `next.config.*`, `nuxt.config.*`, `astro.config.*`, `svelte.config.*`, `gatsby-config.*`, `vite.config.*`, `angular.json`, `hugo.toml|yaml|json` / `config.toml`, `_config.yml`, `.eleventy.js` / `eleventy.config.*`, `wp-config.php`, `theme.liquid`.
3. Hosting/deployment hints: `vercel.json`, `netlify.toml`, `_redirects`, `_headers`, `firebase.json`, `render.yaml`, `Dockerfile`, `nginx.conf`, `.htaccess`, `wrangler.toml`, `staticwebapp.config.json`.
4. Build output folder (for scanning rendered HTML): `out/`, `dist/`, `build/`, `public/`, `_site/`, `.output/public/`.

## Common stacks

| Stack | Metadata | Sitemap / robots | Redirects / URL policy | Rendering notes |
|---|---|---|---|---|
| **Next.js (App Router)** | `export const metadata` / `generateMetadata()` in `app/**/layout.*` and `page.*`; `metadataBase` in the root layout | `app/sitemap.*`, `app/robots.*`, or static files in `public/` | `redirects()` and `trailingSlash` in `next.config.*`; `middleware.*` | Server components render on the server by default; check `"use client"` pages that fetch content only in the browser |
| **Next.js (Pages Router)** | `next/head` in `pages/**`, `_app.*`, `_document.*`; often `next-seo` | `next-sitemap` package or `public/` files | `next.config.*` | Check `getStaticProps` / `getServerSideProps` versus client-only fetching |
| **Nuxt 3** | `useHead()`, `useSeoMeta()`, `app.head` in `nuxt.config.*` | `@nuxtjs/sitemap`, `@nuxtjs/robots` (or the combined SEO module) | `routeRules` in `nuxt.config.*` | Check `ssr: false` or SPA mode |
| **Astro** | `<head>` in `src/layouts/*.astro`; props passed from pages | `@astrojs/sitemap` (needs `site` in `astro.config.*`); `public/robots.txt` | `redirects` and `trailingSlash` in `astro.config.*` | Static output by default; check islands that load core content on the client |
| **SvelteKit** | `<svelte:head>` in `+page.svelte` / `+layout.svelte` | Custom route such as `src/routes/sitemap.xml/+server.*` | `trailingSlash`, `prerender` options in `+layout.*` / `+page.*` | Check `ssr = false` and `csr`-only routes |
| **Gatsby** | `Head` export (Gatsby 4.19+) or `react-helmet`; `siteMetadata` in `gatsby-config.*` | `gatsby-plugin-sitemap`, `gatsby-plugin-robots-txt` | `createRedirect` in `gatsby-node.*`; host-specific redirect files | Static generation; check client-only routes |
| **React SPA (Vite / Create React App)** | Single `index.html`; `react-helmet(-async)` | Usually static files in `public/` | Host config (`_redirects`, `vercel.json`, etc.) | **High risk:** content and metadata may exist only after JavaScript runs. Inspect the raw HTML response and the rendered DOM |
| **Angular** | `Title` and `Meta` services; `index.html` | Custom or static | Router config, host config | Check for SSR (`@angular/ssr` or older Angular Universal) versus client-only |
| **Hugo** | `layouts/_default/baseof.html`, `layouts/partials/head*.html`; built-in internal templates (OpenGraph, schema) | Built-in sitemap; `enableRobotsTXT` + `layouts/robots.txt` | `aliases` in front matter; `baseURL`, `uglyURLs` in site config | Static |
| **Jekyll** | `_layouts/`, `_includes/head.html`; `jekyll-seo-tag` (`{% seo %}`) | `jekyll-sitemap`; root `robots.txt` | `jekyll-redirect-from`; `url`, `baseurl`, `permalink` in `_config.yml` | Static |
| **Eleventy** | Layouts in `_includes/`; front matter and the data cascade | Usually a custom template (`sitemap.njk` etc.) | Host config; `permalink` | Static |
| **WordPress (theme repo)** | `header.php`, `functions.php` (`wp_head`, `add_theme_support('title-tag')`) | Core sitemaps (`/wp-sitemap.xml`) or an SEO plugin | Plugin or server config | **Most SEO settings are in the database or the plugin admin (Yoast, Rank Math…), not in the repository.** Report them as not verified unless access is provided |
| **Shopify theme** | `layout/theme.liquid`, `snippets/*meta*.liquid` | Platform-generated sitemap; `templates/robots.txt.liquid` | URL redirects are managed in the Shopify admin | Theme code is only part of the picture; many settings are in the admin |
| **Plain HTML** | Each `.html` file's `<head>` | Static files at the web root | Server/host config | Duplicated `<head>` blocks are a common source of duplicate titles |

## Rendering check (important for JavaScript-heavy sites)

To learn whether important content and metadata are present without JavaScript:
1. Build the site with the project's own command, or start its local dev/preview server.
2. Compare the **raw HTML** (`curl -s URL`, or the built files) with the **rendered DOM** (a headless browser, if available).
3. If titles, canonical tags, main content, or internal links appear only in the rendered DOM, record it as a finding with the evidence. Search engines can render JavaScript, but rendering may be delayed or incomplete, so server-delivered HTML is the more robust baseline.

## Scanning rendered output

Once you have built HTML or a local server, run the bundled scanner:

```bash
python3 .claude/scripts/seo_scan.py <build-folder-or-urls>
```

Treat its flags as evidence to interpret, not as final severities.
