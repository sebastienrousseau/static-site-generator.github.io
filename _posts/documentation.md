---
name: "ssg"
short_name: "ssg"
title: "Command reference for ssg 0.0.77 | Static Site Generator"
description: "Reference for the ssg 0.0.77 command line: the build, dev, check, plugins, audit and deploy subcommands, their options, the legacy flags and ssg.toml keys."
keywords: "ssg command reference, ssg build options, ssg audit options, ssg.toml"
author: "Sebastien Rousseau"
date: "2026-10-26"
news_publication_date: "2026-10-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
eyebrow: "Reference"
headline: "Command reference"
lead: "The ssg 0.0.77 command line, as printed by ssg --help."
nav_reference: "true"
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
## Subcommands

| Command | What it does |
| :--- | :--- |
| `ssg build` | Build the site into the configured output directory |
| `ssg dev` | Build, serve on `127.0.0.1:8000`, watch for changes and push them to the browser |
| `ssg check` | Run the build-time validators without writing output |
| `ssg plugins list` | List the build plugins in the order they run |
| `ssg audit` | Run the fifteen audit gates against a built site |
| `ssg deploy` | Build the site and ship it to a target |

## Options for build, dev and check

| Option | Meaning |
| :--- | :--- |
| `-f, --config <FILE>` | Configuration file |
| `-c, --content <DIR>` | Content directory |
| `-o, --output <DIR>` | Output directory |
| `-t, --template <DIR>` | Template directory |
| `--theme <NAME>` | Theme name, which sets the template directory |
| `-j, --jobs <N>` | Number of threads |
| `-q, --quiet` / `--verbose` | Less or more output |

`ssg build` also takes `--drafts` to include draft pages and
`--incremental` to rebuild only the pages a change affects.

## ssg audit

| Option | Meaning |
| :--- | :--- |
| `-o, --output <DIR>` | The built site, `./public` by default |
| `-f, --config <FILE>` | `ssg.toml`, for its `[audit]` section |
| `--gate <NAME>` | Run one gate only |
| `--fail-on <LEVEL>` | Severity that fails the run: `info`, `warn` or `error` (default) |
| `--json`, `--junit`, `--sarif` | Machine-readable output |
| `--no-skip-network` | Also check external links |
| `--explain` | With `--gate`, print what the gate checks |

## ssg deploy

`--target` is one of `netlify`, `vercel`, `cloudflare-pages`,
`github-pages`, `s3` or `none`. Tokens come from per-target environment
variables, for example `SSG_NETLIFY_TOKEN`; `none` builds and skips the
upload.

## Legacy flags

The bare-flag command line from the Shokunin days, such as
`ssg -n mysite` or `ssg -c content -o public -t templates`, still runs in
0.0.77 with a deprecation warning, and is due to be removed in 1.0. The
[migration page](/migration/#how-do-the-old-flags-map-to-the-new-commands)
maps it to the subcommands.

## ssg.toml

The keys this site's own `ssg.toml` uses:

```toml
site_name = "Static Site Generator"
site_title = "Static Site Generator (ssg): ..."
site_description = "..."
base_url = "https://static-site-generator.com"
language = "en-GB"

content_dir = "_posts"
template_dir = "_layouts"
output_dir = "public"

[agents]
agents_txt = true
ai_plugin = false

[edge_headers]
targets = ["netlify", "cloudflare"]
```

The repository's `ssg.schema.json` describes every key.
