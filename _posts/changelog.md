---
name: "ssg"
short_name: "ssg"
title: "Changelog: recent ssg releases | Static Site Generator"
description: "What changed in recent Static Site Generator (ssg) releases, from the project's CHANGELOG: security fixes, AAA code highlighting, safer paths and more."
keywords: "ssg changelog, ssg 0.0.77, ssg release notes"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Changelog"
headline: "Recent releases"
lead: "A summary of the ssg CHANGELOG. The full file, with every release, is in the repository."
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
## 0.0.77, 22 November 2026

- **Security:** ammonia 4.2.5 (RUSTSEC-2026-0533, mutation XSS through
  embedded SVG and MathML), url 2.5.9 (RUSTSEC-2026-0592) and rustix
  1.1.6 (RUSTSEC-2026-0486), in the main and fuzz lockfiles.
- **Stale advisory ignores removed,** and a test now fails when the audit
  configuration ignores an advisory the OSV scanner does not.
- staticdatagen 0.0.32 and patch updates across the dependency graph.

## 0.0.76, 11 November 2026

- **Default code highlighting meets WCAG AAA:** every token colour is at
  least 7.3:1 on its box, in light and dark mode. A syntect theme a site
  names is still used as it is.

## 0.0.75, 7 November 2026

- **Decorative images are no longer reported as missing alt text:** an
  empty `alt` is accepted on an image marked `aria-hidden="true"` or
  `role="presentation"`, and one rule now serves every check.
- **Release pages are complete when the workflow finishes,** with
  highlights, checksums and the full changelog link.

## 0.0.74, 7 November 2026

- **Names containing `..` are no longer refused as traversal:** path
  checks look at path components, so `a..b.md` builds.
- **A CSS `url()` that climbs out of the site is left as written,**
  instead of resolving to a file inside it.

## 0.0.73, 6 November 2026

- **Directory walks stop on symlink loops.**
- **`highlight.css` colours each token,** not only the code box.
- **CSS math keeps its spaces** when the minifier meets a run of them,
  so `clamp()` and `calc()` values stay valid.
- **Accessibility checks look inside `@layer` blocks.**

## 0.0.72 and 0.0.71, 1 November and 31 October 2026

- staticdatagen 0.0.30 and http-handle 0.0.10, which remove duplicate
  crates and several XML and async crates from the dependency graph.

## 0.0.70, 31 October 2026

- **Security:** pulldown-cmark 0.13.6 (RUSTSEC-2026-0414) and tokio
  1.54.1 (RUSTSEC-2026-0386).
- **Feeds are parsed with oxml** in the feeds audit gate and the Atom
  plugin, instead of string scanning.
- **The search button's accessible name** comes from its visible text.
- **Homebrew, Scoop and winget install again:** every release attaches
  `ssg.rb`, `ssg.json` and `ssg.winget.yaml` filled in from its own
  checksums.

## 0.0.69, 22 October 2026

- **Security:** ammonia 4.1.8, rustls-webpki 0.103.16 and webpki-roots
  1.0.10 move past RUSTSEC-2026-0373, -0381 and -0382; the fuzz workspace
  gets the same fixes, and CI now checks its advisories.
- **Inline stylesheets are minified** before they are moved into
  `_csp/`, hashed and given their SRI value.
- **A `<code>` inside `<style>`, `<script>` or a comment is left alone**
  by the repair that escapes tags in inline code spans.
- **Pages link the highlighting stylesheet the build writes,** under its
  fingerprinted name and with an `integrity` value.
- staticdatagen 0.0.26, which restores the XML declaration in
  `news-sitemap.xml` and requires Rust 1.89.

## 0.0.68, 15 October 2026

- **Security:** YAML alias amplification is refused (RUSTSEC-2026-0333),
  a page of bare email addresses no longer crashes the build, and TLS and
  HTML sanitising move past new advisories.
- **Behaviour change:** Open Graph tags use `property=`.

## 0.0.36, 13 April 2026

- **Renamed** every reference from "Shokunin" to "Static Site Generator".

The [full CHANGELOG](https://github.com/sebastienrousseau/static-site-generator/blob/main/CHANGELOG.md) covers every release.
