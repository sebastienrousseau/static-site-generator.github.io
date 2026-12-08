---
name: "ssg"
short_name: "ssg"
title: "Getting started with ssg | Static Site Generator"
description: "Install Static Site Generator (ssg) from crates.io or a release archive, scaffold a project, build it, serve it locally and audit the output."
keywords: "ssg getting started, cargo install ssg, ssg build, ssg audit"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Getting started"
headline: "Your first site with ssg"
lead: "From nothing installed to a built site and an audit report."
nav_docs: "true"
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
## How do I install it?

With Rust 1.89 or newer, from crates.io:

```bash
cargo install ssg
ssg --version
```

Or download a prebuilt package from the
[0.0.77 release](https://github.com/sebastienrousseau/static-site-generator/releases/tag/v0.0.77): `.tar.gz` archives for Linux (glibc and musl) and
macOS, a `.zip` and an `.msi` for Windows, and `.deb`, `.rpm` and `.pkg`
packages. Each has a `.sha256` file and a `.asc` signature beside it; the
[security page](/security/#how-do-i-check-a-download) shows how to check
them.

## How do I start a project?

```bash
ssg -n mysite
cd mysite
```

This creates `config.toml`, `content/`, `data/`, `static/` and
`templates/`. It uses the older command-line form, so ssg prints a
deprecation warning; the form still works and is due to be removed in 1.0.

## How do I build it?

```bash
ssg build -f config.toml
```

The site is written to the `output_dir` in `config.toml`, `public/` in a new
project. The build prints the quality gate's score as it finishes.

## How do I preview it?

```bash
ssg dev -f config.toml
```

Open `http://127.0.0.1:8000/`. Changes to content or templates rebuild the
site and refresh the page.

## How do I check it?

```bash
ssg check -f config.toml            # validators only, writes nothing
ssg audit -o public -f config.toml  # the fifteen gates, on the built files
```

Run the audit before you deploy. On a freshly scaffolded project it reports
findings to fix, such as the placeholder `base_url`; set `base_url` to your
site's address and work through the rest.

## How do I deploy it?

```bash
ssg deploy --target github-pages -f config.toml
```

The [command reference](https://docs.static-site-generator.com/ssg/index.html) lists the other
targets.
