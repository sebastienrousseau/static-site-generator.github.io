<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this website, static-site-generator.com (formerly
shokunin.one), are documented here.

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `static-site-generator` is now
  `static-site-generator-site` and `static-site-generator-preview` is now
  `static-site-generator-site-preview`. The route and the site are
  unchanged.

## [0.0.7] - 2026-12-26

### Fixed

- Every page describes ssg to search engines as source code instead of a
  software app. Google needs a rating or a review for an app, and ssg has
  none; schema.org also gives an app no code repository or programming
  language. The app category, download link and help link, fields only an
  app has, are gone from the structured data; the pages still link to
  crates.io and the documentation.
- The site's structured data no longer carries a different description on
  each page.

### Added

- `scripts/schema_types.py`, run by `make build`, checks every structured
  data field against the fields schema.org gives its type, and what
  Google requires of an app. It finds 60 faults in the 0.0.6 build and
  none in this one.

## [0.0.6] - 2026-12-08 (merged, not tagged)

### Removed

- The `/documentation/` page. A zone rule 301s that path to
  docs.static-site-generator.com, so the sitemap listed a redirect and
  the live sitemap check failed. The theme's header and footer links,
  the homepage "All subcommands" links and the getting-started link now
  point at `https://docs.static-site-generator.com/ssg/index.html`
  directly.

## [0.0.5] - 2026-12-08

### Changed

- The layouts come from the renamed, brand-free `launch` theme
  (formerly `static-site-generator`) in ssg-themes.github.io. The
  product copy the old layouts printed now lives in each page's front
  matter, so the pages render as before.
- Served from Cloudflare Workers static assets instead of GitHub Pages:
  a preview Worker on workers.dev for each release branch, and the
  `static-site-generator` Worker on the `static-site-generator.com/*`
  route from `main`. A missing page answers 404 with the site's own page,
  and the `_headers` CSP and security headers ssg writes now apply. The
  sitemap is submitted to IndexNow after each production deploy.
- Built with ssg 0.0.77, the latest release, pinned in `mise.toml` and,
  by SHA-256, in CI. The pages that name the latest release describe
  0.0.77, and the changelog page covers 0.0.70 to 0.0.77.
- The build writes `public/`; `docs/` holds the website runbook.
- Images come from cloudcdn.pro: the favicon, a touch icon and the
  default social card. The page CSP allows that host for images.
- `_layouts/` is the `static-site-generator` theme of ssg-themes.github.io,
  and CI fails when they differ.
- Titles of 60 characters or fewer and descriptions of 110 to 160 on
  every page, checked with canonical URLs, headings and image hosts by
  `scripts/check-seo.py` in `make build`.
- Each sitemap entry and `dateModified` is the last commit to its page.

### Fixed

- Links, `security.txt` and `SECURITY.md` named the repository's old
  name, shokunin.github.io; `security.txt` expires within a year, and
  the root `/security.txt` is the same file instead of an empty one.
- No more `/.well-known/ai-plugin.json` or `mcp.json` naming endpoints
  and a mailbox the site does not have, no `/404/` page served with a
  200, and no nested copies of the sitemap and feeds.
- Workflows no longer keep the token in `.git/config` (zizmor), and
  Dependabot keeps the pinned actions current.

## [0.0.4] - 2026-10-26 (merged, not tagged)

### Changed

- Re-themed the site with the Velocity theme from ssg-themes.github.io,
  replacing Prism. The accent colour tokens keep the terracotta taken from
  the ssg logo; every other colour is Velocity's. Content, URLs, structured
  data and the build checks are unchanged; the contrast gate now checks
  Velocity's tokens.

## [0.0.3] - 2026-10-26 (merged, not tagged)

### Changed

- The site is now the Static Site Generator homepage at
  https://static-site-generator.com/ instead of a legacy-name site at
  shokunin.one: base URL, canonical and Open Graph URLs, robots.txt,
  security.txt and the README follow.
- The home page, FAQ and about page present ssg itself; the rename is a
  short "Formerly Shokunin" page at the same `/migration/` URL, keeping the
  old-flag mapping table.
- A themes section links themes.static-site-generator.com, and the API
  reference links docs.static-site-generator.com.

## [0.0.2] - 2026-10-26 (merged, not tagged)

### Changed

- Rebuilt the site with Static Site Generator 0.0.69 and the Prism theme,
  coloured from the ssg logo, replacing the 2024 Shokunin site.
- Rewrote every page from the static-site-generator repository at version
  0.0.69: the site now explains that Shokunin was renamed Static Site
  Generator (ssg) in 0.0.36, and documents the current `ssg build`,
  `ssg check`, `ssg dev` and `ssg audit` commands instead of the 2024
  command line, which ssg 0.0.69 marks deprecated.
- `make build` checks colour contrast (WCAG AAA), requires ssg's quality
  gate at 10/10, verifies every `#fragment` and SRI hash, renders one social
  image per page and runs `ssg audit`; the Pages workflow builds and deploys
  the result instead of uploading committed output.

### Removed

- The Google Analytics tag, the service worker, and images loaded from
  kura.pro, whose Shokunin logo no longer exists.

## [0.0.1] - 2026-10-26 (merged, not tagged)

### Changed

- Licensed the site's source under Apache-2.0 OR MIT.
- Deployed GitHub Pages with GitHub Actions instead of from a branch.
