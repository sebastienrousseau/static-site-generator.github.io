---
name: "ssg"
short_name: "ssg"
title: "Static Site Generator: a Rust SSG that checks its output"
description: "Static Site Generator (ssg) is an open-source Rust static site generator. It builds a site from Markdown, scores it on a ten-pillar quality gate and audits it."
keywords: "Static Site Generator, ssg, Rust static site generator, cargo install ssg, accessibility audit, CSP, Subresource Integrity"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "index"
language: "en-GB"
schema: "page"
changefreq: "weekly"
eyebrow: "Open-source, written in Rust"
headline: "A static site generator that checks what it builds"
lead: "ssg turns Markdown and templates into a site, scores every build on a ten-pillar quality gate, and audits the output on fifteen gates, from WCAG to CSP, SRI, links and feeds."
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
hero_code_caption: "From nothing to a built site"
hero_code: "cargo install ssg\n\n# Scaffold a project (legacy form, still supported)\nssg -n mysite\ncd mysite\n\n# Build into public/, then audit it\nssg build -f config.toml\nssg audit -o public -f config.toml"
numbers_title: "What ssg 0.0.77 ships"
numbers_lead: "Counted from the 0.0.77 binary and its GitHub release."
metric_1_value: "10 / 10"
metric_1_title: "Quality-gate pillars this site passes"
metric_2_value: "15"
metric_2_title: "Audit gates"
metric_3_value: "6"
metric_3_title: "Subcommands"
metric_4_value: "1.89"
metric_4_title: "Minimum Rust version"
features_eyebrow: "What it does"
features_title: "A generator that checks the site it builds"
features_lead: "Each card opens its section on the features page."
feature_1_title: "A quality gate on every build"
feature_1_text: "Every build scores the site on ten pillars and reports each issue it finds, page by page."
feature_1_href: "features/#a-quality-gate-on-every-build"
feature_1_link: "What the gate checks"
feature_2_title: "Fifteen audit gates"
feature_2_text: "ssg audit checks the built files: WCAG, structured data, CSP and SRI, links, metadata, feeds, images and more."
feature_2_href: "features/#fifteen-audit-gates"
feature_2_link: "See the gates"
feature_3_title: "CSP and Subresource Integrity"
feature_3_text: "Inline styles and scripts move to hashed files, and every local stylesheet and script carries an integrity hash."
feature_3_href: "features/#csp-and-subresource-integrity"
feature_3_link: "How pages are hardened"
feature_4_title: "Content schemas"
feature_4_text: "Declare the front matter each page must carry, and the build stops with a named error when a field is missing."
feature_4_href: "features/#content-schemas"
feature_4_link: "How schemas work"
feature_5_title: "Feeds, sitemaps and search"
feature_5_text: "RSS, Atom and JSON feeds, sitemaps, a search index and llms.txt come out of the same build."
feature_5_href: "features/#what-a-build-produces"
feature_5_link: "What a build writes"
feature_6_title: "One-command deploys"
feature_6_text: "ssg deploy builds and ships to Netlify, Vercel, Cloudflare Pages, GitHub Pages or S3."
feature_6_href: "features/#one-command-deploys"
feature_6_link: "Deploy targets"
commands_eyebrow: "Commands"
commands_title: "Build, check, audit"
commands_lead: "Three of the six subcommands in ssg 0.0.77."
command_1_badge: "ssg build"
command_1_title: "Build the site"
command_1_text: "Compiles Markdown content with templates into the output directory and runs the quality gate."
command_1_href: "documentation/#subcommands"
command_1_link: "All subcommands"
command_2_badge: "ssg check"
command_2_title: "Validate without writing"
command_2_text: "Runs the content, accessibility, SEO, JSON-LD and CSP checks and writes no output."
command_2_href: "documentation/#subcommands"
command_2_link: "All subcommands"
command_3_badge: "ssg audit"
command_3_title: "Audit the result"
command_3_text: "Runs the fifteen gates against the built files and exits non-zero on an error."
command_3_href: "features/#fifteen-audit-gates"
command_3_link: "The fifteen gates"
trust_eyebrow: "Security"
trust_title: "Releases you can verify"
trust_lead: "Every release package comes with a SHA-256 sum, an OpenPGP signature and a build provenance attestation."
trust_text: "The signing key is in KEYS.asc in the repository. Release packages are built for Linux and macOS on x86_64 and arm64 and for Windows on x86_64: .tar.gz archives, a .zip and an .msi, .deb and .rpm packages and a macOS .pkg. The crate is on crates.io. The security page shows how to check an archive before you run it, and how to report a vulnerability."
trust_1_value: "SHA-256"
trust_1_title: "Checksums"
trust_2_value: "OpenPGP"
trust_2_title: "Signatures"
trust_3_value: "SLSA"
trust_3_title: "Build provenance"
trust_4_value: "MIT or Apache-2.0"
trust_4_title: "Licence"
---
## What is Static Site Generator?

Static Site Generator, or ssg, is a free, open-source static site generator
written in Rust by [Sebastien Rousseau](https://sebastienrousseau.com/). It
compiles Markdown content with HTML templates into a site, and checks the
result as it goes: a ten-pillar quality gate on every build, and fifteen
audit gates you can run on the output, covering accessibility, structured
data, the content security policy, Subresource Integrity, links, metadata
and feeds. It is dual-licensed under MIT or Apache-2.0, and this site is
built with it.

## How do I install it?

```bash
cargo install ssg
```

or download a signed package from the
[GitHub releases](https://github.com/sebastienrousseau/static-site-generator/releases). The
[getting started guide](/getting-started/) goes from there to a built and
audited site.

## Where is the reference?

The API reference is at
[docs.static-site-generator.com](https://docs.static-site-generator.com/),
the themes at
[themes.static-site-generator.com](https://themes.static-site-generator.com/),
and the source, the issue tracker and every release at
[GitHub](https://github.com/sebastienrousseau/static-site-generator).

## Formerly Shokunin

Until version 0.0.36 the project was called Shokunin. The crate and the
command were always `ssg`; the [Formerly Shokunin](/migration/) page maps
the old flags to the current subcommands.
