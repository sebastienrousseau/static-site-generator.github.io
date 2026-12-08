# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check built HTML against WEBSITE-STANDARD section 4 (pages and SEO).

Usage: python3 scripts/check-seo.py [site_dir] [base_url]

Reads every HTML page under site_dir (default: public) and its sitemap.xml,
then fails (exit 1) when:

- an internal link points at /x/index.html or /x.html instead of /x/
  (Ahrefs: "Canonical URL has no incoming internal links");
- a sitemap <loc> is not the canonical URL of a built page
  (Ahrefs: "Non-canonical page in sitemap");
- an hreflang alternate is empty or is not the page's own canonical
  (Ahrefs: "Hreflang to non-canonical", "Self-reference hreflang missing");
- og:url differs from the page's canonical
  (Ahrefs: "Open Graph URL not matching canonical");
- a URL points at a development host (127.0.0.1, localhost, 0.0.0.0).
  Only URLs the page publishes count: attribute values (href, src,
  content...) and JSON-LD. Prose and code that name a local server are
  text that no crawler follows;
- an indexable page's title is over 60 characters, or its description
  is not 110 to 160 characters, or either is shared with another page;
- a page has no h1, or more than one;
- 404.html is not marked noindex, or a noindex page is in the sitemap;
- an image (img src, icon links, og:image, twitter:image) is served from
  anywhere but cloudcdn.pro. The one exception is the per-page social
  cards under /og/, which the build renders (scripts/og_images.py).

Standard library only.
"""

import argparse
import pathlib
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit

DEV_HOST_RE = re.compile(r"https?://(127\.0\.0\.1|localhost|0\.0\.0\.0)[:/]")
LOC_RE = re.compile(r"<loc>([^<]+)</loc>")
# Attributes whose value is a URL, or a list or text of them (srcset,
# meta content).
URL_ATTRS = {"href", "src", "srcset", "content", "action", "poster", "data"}
TITLE_MAX = 60
DESCRIPTION_RANGE = (110, 160)
IMAGE_HOST = "https://cloudcdn.pro/"
ICON_RELS = {"icon", "apple-touch-icon", "mask-icon", "shortcut icon"}
IMAGE_METAS = {"og:image", "twitter:image"}


class HeadParser(HTMLParser):
    """Collect the URLs, metadata and headings check() reads."""

    def __init__(self):
        super().__init__()
        self.canonical = None
        self.og_url = None
        self.description = None
        self.robots = ""
        self.title = ""
        self.h1s = 0
        self.hreflangs = []
        self.links = []
        self.urls = []
        self.images = []
        self._in_jsonld = False
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.urls.extend(v for k, v in attrs if k in URL_ATTRS and v)
        self._in_jsonld = tag == "script" and a.get("type") == "application/ld+json"
        self._in_title = tag == "title"
        self.h1s += tag == "h1"
        handler = getattr(self, f"_start_{tag}", None)
        if handler:
            handler(a)

    def _start_a(self, a):
        if a.get("href"):
            self.links.append(a["href"])

    def _start_img(self, a):
        self.images.append(a.get("src") or "")

    def _start_link(self, a):
        rel = a.get("rel") or ""
        if rel == "canonical":
            self.canonical = a.get("href")
        elif "hreflang" in a:
            self.hreflangs.append(a.get("href") or "")
        elif rel in ICON_RELS:
            self.images.append(a.get("href") or "")

    def _start_meta(self, a):
        key = a.get("property") or a.get("name")
        if key == "og:url":
            self.og_url = a.get("content")
        elif key == "description":
            self.description = a.get("content") or ""
        elif key == "robots":
            self.robots = a.get("content") or ""
        elif key in IMAGE_METAS:
            self.images.append(a.get("content") or "")

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_jsonld = False
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_jsonld:
            self.urls.append(data)
        if self._in_title:
            self.title += data

    @property
    def indexable(self):
        return "noindex" not in self.robots


def parse(path):
    parser = HeadParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def non_canonical_link(href, host):
    """Return True for an internal link written as index.html or x.html."""
    parts = urlsplit(href)
    if parts.scheme not in ("", "http", "https") or parts.netloc not in ("", host):
        return False
    return parts.path.endswith("/index.html") or (
        parts.path.endswith(".html") and parts.path != "/404.html"
    )


def url_errors(rel, page, host):
    errors = []
    bad = sorted({h for h in page.links if non_canonical_link(h, host)})
    if bad:
        errors.append(f"{rel}: non-canonical internal links {bad}")
    for href in page.hreflangs:
        if href != page.canonical:
            errors.append(
                f"{rel}: hreflang href {href!r} is not canonical {page.canonical!r}"
            )
    if page.og_url is not None and page.og_url != page.canonical:
        errors.append(
            f"{rel}: og:url {page.og_url!r} is not canonical {page.canonical!r}"
        )
    if any(DEV_HOST_RE.search(u) for u in page.urls):
        errors.append(f"{rel}: development host URL in output")
    return errors


def image_errors(rel, page, base_url):
    own_cards = base_url.rstrip("/") + "/og/"
    bad = sorted(
        {
            src
            for src in page.images
            if not src.startswith(IMAGE_HOST) and not src.startswith(own_cards)
        }
    )
    return [f"{rel}: images not on cloudcdn.pro {bad}"] if bad else []


def content_errors(rel, page):
    errors = []
    if page.h1s != 1:
        errors.append(f"{rel}: {page.h1s} h1 elements, want 1")
    if not page.indexable:
        return errors
    title = page.title.strip()
    if len(title) > TITLE_MAX:
        errors.append(f"{rel}: title is {len(title)} characters, max {TITLE_MAX}")
    low, high = DESCRIPTION_RANGE
    size = len(page.description or "")
    if not low <= size <= high:
        errors.append(f"{rel}: description is {size} characters, want {low}-{high}")
    return errors


def duplicate_errors(pages):
    errors = []
    for field in ("title", "description"):
        seen = Counter((getattr(p, field) or "").strip() for p in pages.values())
        for rel, page in pages.items():
            value = (getattr(page, field) or "").strip()
            if seen[value] > 1:
                errors.append(f"{rel}: {field} shared with another page")
    return errors


def sitemap_errors(site_dir, pages):
    canonicals = {p.canonical: p for p in pages.values() if p.canonical}
    errors = []
    sitemap = site_dir / "sitemap.xml"
    for loc in LOC_RE.findall(sitemap.read_text(encoding="utf-8")):
        page = canonicals.get(loc)
        if page is None:
            errors.append(f"sitemap.xml: {loc} is not the canonical URL of any page")
        elif not page.indexable:
            errors.append(f"sitemap.xml: {loc} is marked noindex")
    not_found = pages.get("404.html")
    if not_found is None or not_found.indexable:
        errors.append("404.html: missing, or not marked noindex")
    return errors


def check(site_dir, base_url):
    host = urlsplit(base_url).netloc
    pages = {
        path.relative_to(site_dir).as_posix(): parse(path)
        for path in sorted(site_dir.rglob("*.html"))
    }
    errors = []
    for rel, page in pages.items():
        errors.extend(url_errors(rel, page, host))
        errors.extend(image_errors(rel, page, base_url))
        errors.extend(content_errors(rel, page))
    indexable = {rel: p for rel, p in pages.items() if p.indexable}
    errors.extend(duplicate_errors(indexable))
    errors.extend(sitemap_errors(site_dir, pages))
    return errors


def main(argv):
    cli = argparse.ArgumentParser(
        description="Check built HTML against WEBSITE-STANDARD section 4."
    )
    cli.add_argument("site_dir", nargs="?", default="public", type=pathlib.Path)
    cli.add_argument("base_url", nargs="?", default="https://static-site-generator.com")
    args = cli.parse_args(argv[1:])
    site_dir = args.site_dir
    errors = check(site_dir, args.base_url)
    for e in errors:
        print(e)
    print(f"check-seo: {len(errors)} problem(s) in {site_dir}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
