#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check every page's JSON-LD against schema.org and Google's rules.

Adapted from scripts/schema_types.py in
github.com/sebastienrousseau/ssg-themes.github.io.

schema_fields.json lists, for each type the site uses, the fields it uses
that https://schema.org/<Type> allows. A type or field outside the list
is a fault: look it up on that page, then add it. A misplaced field is
valid JSON, so `ssg audit` does not notice it.

REQUIRED holds what Google asks of an app before it shows a rich result:
https://developers.google.com/search/docs/appearance/structured-data/software-app
Never invent a rating to satisfy it; describe the thing with a type that
needs none, such as SoftwareSourceCode.

Usage: python3 scripts/schema_types.py [site_dir]
"""

from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path

FIELDS = json.loads(
    Path(__file__).with_name("schema_fields.json").read_text(encoding="utf-8")
)
REQUIRED = {
    "SoftwareApplication": (("name",), ("offers",), ("aggregateRating", "review")),
}
JSON_LD = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', flags=re.DOTALL
)


def nodes(data: object) -> Iterator[dict]:
    """Every typed entity, at any depth."""
    if isinstance(data, dict):
        if "@type" in data:
            yield data
        for value in data.values():
            yield from nodes(value)
    elif isinstance(data, list):
        for value in data:
            yield from nodes(value)


def check(node: dict, name: str) -> list[str]:
    missing = [
        f"{name} needs {' or '.join(choice)}"
        for choice in REQUIRED.get(name, ())
        if not any(node.get(field) for field in choice)
    ]
    if name not in FIELDS:
        return [*missing, f"{name} is not in schema_fields.json"]
    return missing + [
        f"{name} has no field {field}"
        for field in node
        if not field.startswith("@") and field not in FIELDS[name]
    ]


def faults(data: object) -> list[str]:
    found = []
    for node in nodes(data):
        kinds = node["@type"] if isinstance(node["@type"], list) else [node["@type"]]
        for name in kinds:
            found += check(node, str(name))
    return found


def page_faults(text: str) -> list[str]:
    blocks = JSON_LD.findall(text)
    if not blocks:
        return ["no JSON-LD"]
    return [fault for block in blocks for fault in faults(json.loads(block))]


def main(argv: list[str]) -> int:
    site = Path(argv[1] if len(argv) > 1 else "public")
    pages = sorted(site.rglob("*.html"))
    found = [
        f"{page.relative_to(site)}: {fault}"
        for page in pages
        for fault in page_faults(page.read_text(encoding="utf-8"))
    ]
    for fault in found:
        print(fault)
    print(f"schema_types: {len(found)} fault(s) in {len(pages)} page(s)")
    return 1 if found or not pages else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
