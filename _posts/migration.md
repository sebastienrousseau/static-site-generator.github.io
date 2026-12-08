---
name: "ssg"
short_name: "ssg"
title: "Formerly Shokunin: the rename | Static Site Generator"
description: "Static Site Generator was called Shokunin until version 0.0.36. What the rename changed, and how the Shokunin-era command line maps to the ssg subcommands."
keywords: "shokunin, shokunin rename, shokunin to ssg, ssg legacy flags"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Formerly Shokunin"
headline: "Formerly Shokunin"
lead: "The name changed in 0.0.36. The crate and the command did not."
nav_migration: "true"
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
## What changed?

Version 0.0.36, released on 13 April 2026, renamed every reference to
"Shokunin" to "Static Site Generator". The crate has always been
[`ssg`](https://crates.io/crates/ssg) on crates.io and the command has always been `ssg`. Since
the rename the command line has grown subcommands, introduced in 0.0.43.

## How do the old flags map to the new commands?

| Shokunin-era command | ssg 0.0.77 |
| :--- | :--- |
| `ssg -n=mysite` | Still supported, with a deprecation warning |
| `ssg -c content -o public -t templates` | `ssg build -c content -o public -t templates` |
| `ssg ... -s public -w` (serve and watch) | `ssg dev` |
| `ssg --validate` | `ssg check` |

The old forms print `legacy CLI form deprecated` and are due to be removed in
1.0, so move scripts and CI jobs to the subcommands now. Expect an older
template that loads third-party scripts or inline code to need changes
before `ssg audit` passes.
