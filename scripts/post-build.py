#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Finish the site that `ssg build` wrote, using the values in ssg.toml.

- Points og:url and the hreflang alternate at each page's own canonical
  URL (the layout's shared head cannot know it; ssg sets the canonical).
- Replaces the dev-server origin ssg leaves in some links with base_url.
- Points the theme's /documentation/ links at the docs host, where the
  command reference lives (the site has no /documentation/ page).
- Describes ssg in the JSON-LD as source code, not an app (json_ld.py).
- Writes one sitemap.xml for the whole site; each entry is dated by the
  last commit to the page's source, so a rebuild of the same commit
  produces the same file.
- Writes llms.txt, and copies robots.txt, .well-known/ (security.txt,
  also to the root) and the 404 page, as 404.html, into the output.
- Fails the build on a broken #fragment link, an SRI hash that does not
  match its file, or unless ssg's own 10-pillar quality gate passed 10/10.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import json_ld

CONFIG = tomllib.loads(Path("ssg.toml").read_text(encoding="utf-8"))
BASE = CONFIG["base_url"].rstrip("/")
OUT = Path(CONFIG["output_dir"])
SKIP_IN_SITEMAP = {"404", "offline", "thanks"}
DEV_HOSTS = ("http://127.0.0.1:8000", "http://localhost:8000")
# The command reference lives on the docs host; a zone rule 301s
# /documentation/ there, so the theme's header and footer links point
# at it directly.
DOCS = "https://docs.static-site-generator.com/ssg/index.html"
DOCS_LINK = re.compile(r'href="/documentation/[^"]*"')
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"\s*/?>')
OG_URL = re.compile(r'(<meta property="og:url" content=")[^"]*(")')
HREFLANG = re.compile(r'(<link rel="alternate" href=")[^"]*(" hreflang=)')
INTEGRITY_TAG = re.compile(r'<(?:script|link)\b[^>]*\bintegrity="([^"]+)"[^>]*>')
LOCAL_REF = re.compile(r'\b(?:src|href)="(/[^"]+)"')


def git_date(*paths: str) -> str:
    """Date (YYYY-MM-DD) of the last commit, or of the last one to paths."""
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", *paths],
        capture_output=True,
        text=True,
        check=False,
    )
    return out.stdout.strip()


def last_commit_date() -> str:
    return os.environ.get("SITE_DATE") or git_date() or "1970-01-01"


def source_date(page: Path) -> str:
    """Last commit date of the Markdown file a built page comes from."""
    rel = page.parent.relative_to(OUT)
    name = f"{rel}.md" if str(rel) != "." else "index.md"
    src = Path(CONFIG["content_dir"]) / name
    return git_date(str(src)) or last_commit_date()


def fix_page(page: Path) -> tuple[str | None, str]:
    """Rewrite one page; return its canonical URL and its source date."""
    text = page.read_text(encoding="utf-8")
    for dev in DEV_HOSTS:
        text = text.replace(dev, BASE)
    text = DOCS_LINK.sub(f'href="{DOCS}"', text)
    m = CANONICAL.search(text)
    url = m.group(1) if m else None
    if url:
        text = OG_URL.sub(rf"\g<1>{url}\g<2>", text)
        text = HREFLANG.sub(rf"\g<1>{url}\g<2>", text)
    text = json_ld.fix_page(text)
    # dateModified: the last commit to the page's source, next to the
    # datePublished the layout prints, so freshness is machine-readable.
    date = source_date(page)
    text = re.sub(
        r'("datePublished": "[^"]*")',
        rf'\1,\n      "dateModified": "{date}"',
        text,
        count=1,
    )
    page.write_text(text, encoding="utf-8")
    return url, date


def title_of(page: Path) -> str:
    text = page.read_text(encoding="utf-8")
    m = re.search(r"<title>(.*?)</title>", text, flags=re.DOTALL)
    return m.group(1).strip() if m else page.parent.name


def digest(asset: Path, algo: str) -> str:
    if not asset.is_file():
        return "missing"
    return base64.b64encode(hashlib.new(algo, asset.read_bytes()).digest()).decode()


def sri_findings(page: Path) -> list[str]:
    bad = []
    for m in INTEGRITY_TAG.finditer(page.read_text(encoding="utf-8")):
        ref = LOCAL_REF.search(m.group(0))
        if not ref:
            continue
        algo, _, want = m.group(1).partition("-")
        got = digest(OUT / ref.group(1).lstrip("/"), algo)
        if got != want:
            why = got if got == "missing" else "hash differs"
            bad.append(f"{page.relative_to(OUT)}: {ref.group(1)} ({why})")
    return bad


def check_sri() -> list[str]:
    """Each local <script>/<link> with integrity= must match its file."""
    return [f for page in sorted(OUT.rglob("*.html")) for f in sri_findings(page)]


def check_fragments() -> list[str]:
    """Every link to /page/#id on this site must land on an existing id."""
    ids = {}
    for page in OUT.rglob("index.html"):
        url = "/" + str(page.parent.relative_to(OUT)).replace(".", "") + "/"
        text = page.read_text(encoding="utf-8")
        ids[url.replace("//", "/")] = set(re.findall(r'\bid="([^"]+)"', text))
    bad = []
    for page in sorted(OUT.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        for path, frag in re.findall(r'href="(/[^"#?]*)#([^"]+)"', text):
            target = path if path.endswith("/") else path + "/"
            if frag not in ids.get(target, set()):
                bad.append(f"{page.relative_to(OUT)}: {path}#{frag}")
    return sorted(set(bad))


def fix_pages() -> list[tuple[str, str, str]]:
    """Rewrite every page; return (url, title, date) for the sitemap."""
    entries = []
    for page in sorted(OUT.rglob("*.html")):
        url, date = fix_page(page)
        if url and page.relative_to(OUT).parts[0] not in SKIP_IN_SITEMAP:
            entries.append((url, title_of(page), date))
    return entries


def write_sitemap(entries: list[tuple[str, str, str]]) -> None:
    urls = "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n"
        for u, _, d in entries
    )
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8",
    )


def write_llms(entries: list[tuple[str, str, str]]) -> None:
    pages = "".join(f"- [{t}]({u})\n" for u, t, _ in entries)
    (OUT / "llms.txt").write_text(
        f"# {CONFIG['site_name']}\n\n> {CONFIG['site_description']}\n\n"
        f"## Pages\n\n{pages}",
        encoding="utf-8",
    )


def copy_site_files() -> None:
    shutil.copy2("robots.txt", OUT / "robots.txt")
    shutil.copytree(".well-known", OUT / ".well-known", dirs_exist_ok=True)
    # RFC 9116: the root security.txt is the same file (ssg writes an
    # empty one there).
    shutil.copy2(".well-known/security.txt", OUT / "security.txt")
    # Workers static assets (not_found_handling "404-page") serve the root
    # /404.html for a missing path; every link in it is root-relative.
    if (OUT / "404" / "index.html").is_file():
        shutil.copy2(OUT / "404" / "index.html", OUT / "404.html")


def fail_on(findings: list[str], heading: str) -> None:
    if findings:
        print(f"{heading}:\n  " + "\n  ".join(findings), file=sys.stderr)
        sys.exit(1)


def check_quality_gate() -> None:
    report = json.loads((OUT / "quality-gate-report.json").read_text(encoding="utf-8"))
    # Every pillar must pass. ssg 0.0.69's SRI pillar misreads an
    # apostrophe in an HTML comment in <head> as an opening quote, so
    # base.html keeps its head comments free of them.
    issues = [
        f"{name}: {issue}"
        for name, p in report["pillars"].items()
        for issue in p["issues"]
    ]
    if report["passed_pillars"] != report["total_pillars"]:
        issues = issues or ["not every pillar passed"]
    fail_on(issues, "quality gate failed")
    passed, total = report["passed_pillars"], report["total_pillars"]
    print(f"quality gate: {passed}/{total} pillars, 0 issues")


def main() -> None:
    entries = fix_pages()
    write_sitemap(entries)
    copy_site_files()
    write_llms(entries)
    print(f"post-build: {len(entries)} pages in sitemap.xml")
    fail_on(check_fragments(), "broken #fragment links")
    fail_on(check_sri(), "SRI check failed")
    check_quality_gate()


if __name__ == "__main__":
    main()
