<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# static-site-generator.com Website Runbook

Domain: static-site-generator.com · Repository: sebastienrousseau/static-site-generator.github.io · Worker: static-site-generator
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output
directory: `public`. Security contact:
<https://github.com/sebastienrousseau/static-site-generator.github.io/security/advisories/new>.
Policy: <https://github.com/sebastienrousseau/static-site-generator/security/policy>.
Retired paths: none on this host (the site kept its paths when it moved
from shokunin.one). The zone's `doc.` host redirects to `docs.`, a zone
rule.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `static-site-generator` is now `static-site-generator-site`
  and `static-site-generator-preview` is now
  `static-site-generator-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route
  static-site-generator.com/* (`wrangler.jsonc`:
  `static-site-generator-preview` on workers.dev, `env.production`
  `static-site-generator` with route `static-site-generator.com/*`,
  zone_name `static-site-generator.com`; 2026-12-08
  `npx wrangler@4.168.0 deploy --dry-run` passes for both).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` answers `/404` and `/404/`
  with status 404; 2026-12-08 on the preview: `/404`, `/404/` and
  `/no-such-page` 404 with the noindex 404 page).
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/deploy-cloudflare.yml`: dry run on pull requests,
  preview on `feat/**` pushes, production on `main`, then IndexNow).
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08: the push of feat/v0.0.5 deployed the preview Worker with
  CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID; values never read.
  `gh secret list` not run: gh unavailable that day).
- [ ] GitHub Pages kept as fallback until one release has shipped.
  The Pages workflow is removed in 0.0.5, so main deploys only the
  Worker; the last Pages deployment stays configured as the fallback
  until the live domain is verified on the Worker, then the Pages site
  is deleted (`gh api -X DELETE repos/sebastienrousseau/static-site-generator.github.io/pages`).
  Pending: owner finish script.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08 `dig +dnssec static-site-generator.com @1.1.1.1`: no `ad`
  flag).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script (apex and www resolve to Cloudflare addresses, origin
  GitHub Pages; the record types and proxy flags need the API).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08 `dig`:
  `v=spf1 -all`; `_dmarc` `p=reject; sp=reject`; MX `0 .`;
  `*._domainkey` `v=DKIM1; p=`).
- [x] CAA (2026-12-08 `dig CAA static-site-generator.com`:
  letsencrypt.org, pki.goog, ssl.com, digicert.com, comodoca.com, issue
  and issuewild).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (`http://static-site-generator.com/`
  answers 301 to https; the other settings need the API).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner (2026-12-08 the apex sends
  `max-age=31536000; includeSubDomains; preload`; preload list
  submission not checked).
- [x] Redirect 1: retired paths. Not applicable: the site has no retired
  path. (The `doc.` host's 301 to `docs.` drops path and query today,
  2026-12-08; the zone script makes it keep both.)
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08 `https://www.static-site-generator.com/about/?q=1`
  answers 301 to `https://static-site-generator.com/about/?q=1`, but
  `http://www` takes two hops).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08 `/about/index.html` answers 200 on GitHub Pages; the
  Worker answers 307).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307; the zone rule makes it one 301).
- [ ] Security headers rule, CSP covering every third-party host. Pending:
  owner zone script (2026-12-08 the apex sends nosniff, Referrer-Policy,
  Permissions-Policy and X-Frame-Options; the CSP with per-page script
  hashes comes from ssg's `_headers`, which Workers static assets apply,
  seen on the preview).
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [x] security.txt: Contact
  https://github.com/sebastienrousseau/static-site-generator.github.io/security/advisories/new,
  Policy https://github.com/sebastienrousseau/static-site-generator/security/policy,
  Expires 2027-12-01 (`.well-known/security.txt`, copied to the output
  and to the root `security.txt` by post-build.py; both 200 on the
  preview). Whether private vulnerability reporting is enabled on the
  repository is checked by the owner finish script.

## 3. Build
- [x] ssg at the latest release, pinned in mise (2026-12-08
  `https://github.com/sebastienrousseau/static-site-generator/releases/latest`
  redirects to v0.0.77; `mise.toml` pins `cargo:ssg` 0.0.77; CI checks
  the archive SHA-256 4e2633b0...5a55452, matched against the release
  asset).
- [x] Post-build script idempotent; drops unpublished outputs
  (`scripts/prune-output.py`: a second run leaves the tree hash
  unchanged; drops nested sitemap/feed copies, news-sitemap.xml, CNAME,
  ssg build caches, `/404/`, the self-hosted logo; ai-plugin.json and
  mcp.json are off in `ssg.toml`).
- [x] No development host in the output (`scripts/check-seo.py` in
  `make build`: 0 problems; none in the preview's pages).

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`scripts/check-seo.py`: 0 problems, 2026-12-08).
- [x] Titles <= 60, descriptions 110 to 160, unique (check-seo, 15
  indexable pages; seven titles and six descriptions rewritten in 0.0.5).
- [x] One h1 per page (check-seo).
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (404.html carries `noindex, follow`; the sitemap lists 15 pages, no
  404; the site has no thank-you page; check-seo fails otherwise).
- [x] JSON-LD valid (`ssg audit` jsonld gate OK; since 0.0.7
  `scripts/schema_types.py`: 0 faults in 15 pages, 2026-12-26).
- [x] llms.txt (written by post-build.py from the sitemap entries).
- [x] Every external link 200; forms post to real endpoints (2026-12-08:
  19 distinct external links, all 200; the contact form posts to
  formspree.io).
- [ ] Image alt, width and height; social cards. Every page has a
  1200x630 Open Graph card; the favicon, touch icon and default card
  come from cloudcdn.pro. Pending: the per-page cards are served from
  static-site-generator.com/og/, not cloudcdn.pro, until they are
  uploaded there.

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (a google-site-verification TXT record exists).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release
- [ ] feat/v<next> pull request, preview checked, merged by the owner.
  feat/v0.0.5, pushed 2026-12-08. Preview checked 2026-12-08 on
  static-site-generator-preview.team-rousseau-account.workers.dev at
  65d470e: `/` 200, `/no-such-page`, `/404` and `/404/` 404 with the
  site's noindex 404 page, all 15 sitemap URLs 200, `/about` and
  `/about/index.html` 307 to `/about/`, `/_headers`, `/CNAME`,
  `/logo.svg`, `/.ssg-plugin-cache.json`, nested sitemaps, mcp.json and
  ai-plugin.json 404, the IndexNow key and both security.txt 200, no
  development host, icons from cloudcdn.pro, CSP from `_headers`; 59
  served files byte-identical to the local `public/` build. Pending:
  pull request and merge (owner finish script).

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending:
  owner finish script, then zone script.

## Log
- 2026-12-08: migration to Workers static assets prepared on
  feat/v0.0.5 with ssg 0.0.77; preview verified; zone checks above read
  with curl and dig.
