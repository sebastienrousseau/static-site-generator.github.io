---
name: "ssg"
short_name: "ssg"
title: "Features: quality gate, audits, CSP | Static Site Generator"
description: "What Static Site Generator (ssg) does: a quality gate on every build, fifteen audit gates, CSP and SRI, content schemas, feeds, search and one-command deploys."
keywords: "ssg features, static site generator audit, wcag, csp sri, content schema, rss atom, deploy netlify vercel"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Features"
headline: "What ssg does, and where it stops"
lead: "Each section says what the feature is and how to use it, checked against ssg 0.0.77."
nav_features: "true"
form_origin: "https://formspree.io"
og_image: "https://cloudcdn.pro/static-site-generator/v1/github/github-static-site-generator.png"
og_image_width: "2880"
og_image_height: "1600"
brand_name: "Static Site Generator"
favicon_url: "https://cloudcdn.pro/static-site-generator/v1/logos/static-site-generator.svg"
touch_icon_url: "https://cloudcdn.pro/static-site-generator/v1/icons/180x180.png"
app_id: "ssg"
app_name: "Static Site Generator (ssg)"
app_alternate_name: "Shokunin"
app_description: "A static site generator written in Rust that builds a site and checks it: accessibility, structured data, content security policy and Subresource Integrity."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_license: '["https://www.apache.org/licenses/LICENSE-2.0", "https://opensource.org/licenses/MIT"]'
repo_url: "https://github.com/sebastienrousseau/static-site-generator"
package_url: "https://crates.io/crates/ssg"
api_url: "https://docs.static-site-generator.com/"
author_name: "Sebastien Rousseau"
author_url: "https://sebastienrousseau.com/"
author_same_as: "https://github.com/sebastienrousseau"
brand_mark: "ssg"
nav_extra_url: "https://themes.static-site-generator.com/"
nav_extra_label: "Themes"
foot_feature_1_anchor: "a-quality-gate-on-every-build"
foot_feature_1_label: "Quality gate"
foot_feature_2_anchor: "fifteen-audit-gates"
foot_feature_2_label: "Audit gates"
foot_feature_3_anchor: "content-schemas"
foot_feature_3_label: "Content schemas"
foot_feature_4_anchor: "csp-and-subresource-integrity"
foot_feature_4_label: "Security headers"
foot_feature_5_anchor: "one-command-deploys"
foot_feature_5_label: "Deploy targets"
foot_feature_6_anchor: "themes"
foot_feature_6_label: "Themes"
migration_label: "Formerly Shokunin"
package_label: "ssg on crates.io"
repo_label: "Source on GitHub"
copyright_year: "2026"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
licence_note: "Static Site Generator is free software under the MIT licence or the Apache License 2.0, at your option."
---
## A quality gate on every build

**`ssg build` scores the site it has just built on ten pillars** and
writes the result to `quality-gate-report.json` in the output, with each
issue named page by page. The build still writes the site when a pillar
fails; this site's own build treats anything short of 10/10 as a failure.

## Fifteen audit gates

**`ssg audit` checks the built files.** Its gates cover WCAG, JSON-LD,
hreflang, language consistency, CSP and SRI, post-quantum TLS, HTML5,
broken links, metadata, Markdown, a performance budget, AI discovery files,
feeds, images and the search index. It exits with an error when a finding
reaches the `--fail-on` level, which defaults to `error`, so it can stop a
CI job. Results can be printed as text, JSON, JUnit XML or SARIF.

```bash
ssg audit -o public -f ssg.toml
```

`--skip-network` is the default; `--no-skip-network` lets the link gate
check external links too.

## CSP and Subresource Integrity

**Pages can carry a strict content security policy without hand work.**
The build moves inline `<style>` and `<script>` blocks into hashed files
under `_csp/`, fingerprints local stylesheets and scripts, and gives each
one an `integrity` value, which the audit's CSP and SRI gate then checks.

## Content schemas

**A `content.schema.toml` beside your content declares the front matter
each kind of page must have.** ssg validates every page that names a
schema at build time, and stops with a named error when a required field is
missing, instead of rendering a blank.

## What a build produces

**Besides the pages, one build writes** RSS, Atom and JSON feeds, a sitemap
and a news sitemap, a search index, `llms.txt`, a web manifest, an
accessibility report and a CycloneDX software bill of materials. With
`[agents]` in `ssg.toml` it also writes `agents.txt` and
`.well-known/ai-plugin.json`, and with `[edge_headers]` a `_headers` file of
security headers for Netlify and Cloudflare.

## One-command deploys

**`ssg deploy --target <name>` builds the site and ships it.** The targets
are `netlify`, `vercel`, `cloudflare-pages`, `github-pages` and `s3`, with
tokens read from environment variables such as `SSG_NETLIFY_TOKEN`. The
`none` target builds without uploading, for a dry run in CI.

## A development server

**`ssg dev` builds the site and serves it** on `http://127.0.0.1:8000`,
rebuilding when a file changes and pushing the change to the browser.

## Themes

**A theme is a directory of layouts.** Name one with `--theme <name>` on
the command line or `theme =` in `ssg.toml`, and ssg uses it as the
template directory. The published themes, including Velocity, which this site
uses, are on
[themes.static-site-generator.com](https://themes.static-site-generator.com/).

## Where it stops

The project's README is plain about the limits: ssg compiles ahead of time,
so it does not suit pages that must be rendered per request; its theme
ecosystem is small next to older generators; and its plugin API is pre-1.0 and may change between
releases.
