---
name: "ssg"
short_name: "ssg"
title: "Frequently asked questions about ssg | Static Site Generator"
description: "Answers about Static Site Generator (ssg): the rename, installing, the minimum Rust version, the audit, themes, deploying, security and the licence."
keywords: "ssg faq, shokunin, is shokunin ssg, ssg rust version"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "FAQ"
headline: "Frequently asked questions"
lead: "Short answers first; each links to the page with the detail where there is one."
nav_faqs: "true"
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
## What is ssg?

Static Site Generator: an open-source static site generator written in
Rust that audits the site it builds. See the [features](/features/).

## Is Shokunin the same project as ssg?

Yes. Shokunin was renamed Static Site Generator in version 0.0.36. See
[Formerly Shokunin](/migration/).

## How do I install it?

`cargo install ssg`, or a prebuilt package from the GitHub releases. See
[getting started](/getting-started/).

## Which Rust version do I need?

Rust 1.89 or newer to build from source. The prebuilt packages need no Rust
at all.

## Does the old command line still work?

Yes, with a deprecation warning, until 1.0. See
[the flag mapping](/migration/#how-do-the-old-flags-map-to-the-new-commands).

## Where is the API reference?

At [docs.static-site-generator.com](https://docs.static-site-generator.com/).

## What does the audit check?

Fifteen gates, from WCAG and structured data to CSP, SRI, links and feeds.
See [the audit gates](/features/#fifteen-audit-gates).

## Where are the themes?

ssg resolves a theme by name with `--theme` or `theme =` in `ssg.toml`. The
published themes are on
[themes.static-site-generator.com](https://themes.static-site-generator.com/);
this site uses one of them, Velocity. See [themes](/features/#themes).

## Can it deploy for me?

Yes: `ssg deploy` targets Netlify, Vercel, Cloudflare Pages, GitHub Pages
and S3. See [deploys](/features/#one-command-deploys).

## How do I know a release is genuine?

Check its SHA-256 sum, its OpenPGP signature and its provenance
attestation; the [security page](/security/#how-do-i-check-a-download)
shows the commands.

## What licence is it under?

MIT or Apache-2.0, at your option. See the [terms](/terms/).
