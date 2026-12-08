---
name: "ssg"
short_name: "ssg"
title: "Contributing to ssg | Static Site Generator"
description: "How to report a bug, suggest a feature or send a change to Static Site Generator (ssg): setting up, running the tests and opening a pull request."
keywords: "contribute to ssg, ssg development"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Contributing"
headline: "Contributing to ssg"
lead: "Bug reports, documentation fixes and code are all welcome."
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
## How do I report a bug or ask for a feature?

[Open an issue](https://github.com/sebastienrousseau/static-site-generator/issues) with the steps to reproduce, what you
expected and what happened, and your ssg version (`ssg --version`). Report
security problems by email instead, as the
[security page](/security/#how-do-i-report-a-vulnerability) explains.

## How do I set up the repository?

```bash
git clone https://github.com/sebastienrousseau/static-site-generator.git
cd static-site-generator
cargo test
```

You need Rust 1.89 or newer.

## How do I send a change?

Create a branch, make the change with its tests, run `cargo test`, and
open a pull request against `main`. The project's
[CONTRIBUTING.md](https://github.com/sebastienrousseau/static-site-generator/blob/main/CONTRIBUTING.md) asks for signed commits
and describes the checks CI runs.

## What about this website?

The source of static-site-generator.com is in
[static-site-generator.github.io](https://github.com/sebastienrousseau/static-site-generator.github.io).
Corrections are welcome as issues or pull requests there.
