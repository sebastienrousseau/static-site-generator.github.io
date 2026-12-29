# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for scripts/schema_types.py and scripts/json_ld.py."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import json_ld
import schema_types

APP = {
    "@type": "SoftwareApplication",
    "@id": "#ssg",
    "name": "ssg </script>",
    "applicationCategory": "DeveloperApplication",
    "operatingSystem": "Linux",
    "programmingLanguage": "Rust",
    "codeRepository": "https://example.com/repo",
    "downloadUrl": "https://example.com/crate",
    "softwareHelp": "https://example.com/docs",
}
SITE = {"@type": "WebSite", "name": "ssg", "description": "One page's own text"}


def page(*graph: dict) -> str:
    data = json.dumps({"@context": "https://schema.org", "@graph": graph})
    data = data.replace("<", "\\u003c")
    return f'<script type="application/ld+json">{data}</script>'


def graph_of(text: str) -> list[dict]:
    return json.loads(schema_types.JSON_LD.findall(text)[0])["@graph"]


class SchemaTypes(unittest.TestCase):
    def test_the_layout_graph_is_at_fault(self) -> None:
        self.assertEqual(
            schema_types.page_faults(page(APP)),
            [
                "SoftwareApplication needs offers",
                "SoftwareApplication needs aggregateRating or review",
                "SoftwareApplication has no field programmingLanguage",
                "SoftwareApplication has no field codeRepository",
            ],
        )

    def test_an_unknown_type_is_a_fault(self) -> None:
        self.assertEqual(
            schema_types.page_faults(page({"@type": "Widget"})),
            ["Widget is not in schema_fields.json"],
        )

    def test_nested_and_multi_typed_entities_are_read(self) -> None:
        nested = {"@type": ["WebPage", "WebSite"], "about": {"@type": "Widget"}}
        self.assertEqual(
            schema_types.page_faults(page(nested)),
            ["WebSite has no field about", "Widget is not in schema_fields.json"],
        )

    def test_a_page_without_json_ld_is_a_fault(self) -> None:
        self.assertEqual(schema_types.page_faults("<p>x</p>"), ["no JSON-LD"])


class JsonLd(unittest.TestCase):
    def test_the_app_becomes_valid_source_code(self) -> None:
        fixed = json_ld.fix_page(page(APP))
        self.assertEqual(schema_types.page_faults(fixed), [])
        self.assertEqual(
            graph_of(fixed),
            [
                {
                    "@type": "SoftwareSourceCode",
                    "@id": "#ssg",
                    "name": "ssg </script>",
                    "runtimePlatform": "Linux",
                    "programmingLanguage": "Rust",
                    "codeRepository": "https://example.com/repo",
                }
            ],
        )

    def test_the_site_loses_the_page_description(self) -> None:
        fixed = graph_of(json_ld.fix_page(page(SITE)))
        self.assertEqual(fixed, [{"@type": "WebSite", "name": "ssg"}])

    def test_a_second_run_changes_nothing(self) -> None:
        once = json_ld.fix_page(page(APP, SITE))
        self.assertEqual(json_ld.fix_page(once), once)


if __name__ == "__main__":
    unittest.main()
