---
name: "ssg"
short_name: "ssg"
title: "Security and release verification | Static Site Generator"
description: "How to check an ssg release before you run it (SHA-256, OpenPGP signature, build provenance), what ssg does for your site's security, and how to report a flaw."
keywords: "ssg security, verify ssg release, ssg gpg signature, ssg slsa provenance, report vulnerability"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Security"
headline: "Check what you install, and what you publish"
lead: "Every ssg release can be checked before it runs, and every site it builds can be checked before it ships."
nav_security: "true"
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
## How do I check a download?

Each package in a release has three companions: a `.sha256` file, an
OpenPGP `.asc` signature, and a build provenance attestation recorded with
GitHub. For the macOS arm64 archive of 0.0.77:

```bash
shasum -a 256 -c ssg-v0.0.77-aarch64-apple-darwin.tar.gz.sha256

curl -fsSLO https://raw.githubusercontent.com/sebastienrousseau/static-site-generator/main/KEYS.asc
gpg --import KEYS.asc
gpg --verify ssg-v0.0.77-aarch64-apple-darwin.tar.gz.asc \
             ssg-v0.0.77-aarch64-apple-darwin.tar.gz

gh attestation verify ssg-v0.0.77-aarch64-apple-darwin.tar.gz \
  -R sebastienrousseau/static-site-generator
```

The signing key's fingerprint is
`4B7F 16C9 09C7 A8EE 9BED 338A 4F04 7EDF 5F90 F638`.

## What does ssg do for my site's security?

It moves inline scripts and styles out of the page so a strict content
security policy can be used, adds Subresource Integrity hashes to local
stylesheets and scripts, and audits both. With `[edge_headers]` it writes a
`_headers` file of security headers for hosts that read one. See the
[features](/features/#csp-and-subresource-integrity).

## Which versions get security fixes?

Only the latest release. ssg is pre-1.0, and its security policy names the
current version as the one supported.

## How do I report a vulnerability?

Use [GitHub private vulnerability reporting](https://github.com/sebastienrousseau/static-site-generator.github.io/security/advisories/new), as ssg's
[security policy](https://github.com/sebastienrousseau/static-site-generator/security/policy), with a description, steps to
reproduce and the version affected. Do not open a public issue. The policy
promises an acknowledgement within 72 hours. Machine-readable contact
details are in [/.well-known/security.txt](/.well-known/security.txt).
