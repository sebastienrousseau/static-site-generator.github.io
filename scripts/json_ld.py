# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Describe ssg as source code in the JSON-LD the pinned layout prints.

The layout calls ssg a SoftwareApplication. Google wants a rating or a
review for that type and ssg has neither, and schema.org gives the type
no codeRepository or programmingLanguage. SoftwareSourceCode has both and
needs no rating. The current theme (opensource, formerly launch) prints
this same graph, so once _layouts/ moves to it this module can go.
"""

from __future__ import annotations

import json
import re

BLOCK = re.compile(
    r'(<script type="application/ld\+json">)(.*?)(</script>)', flags=re.DOTALL
)
# The operating systems are what ssg runs on; the rest of these fields
# exist only on SoftwareApplication.
RENAMED = {"operatingSystem": "runtimePlatform"}
APP_ONLY = {"applicationCategory", "downloadUrl", "softwareHelp"}


def fix_node(node: dict) -> dict:
    if node["@type"] == "SoftwareApplication":
        kept = {RENAMED.get(k, k): v for k, v in node.items() if k not in APP_ONLY}
        return {**kept, "@type": "SoftwareSourceCode"}
    if node["@type"] == "WebSite":
        # The layout prints each page's own description here, so one site
        # would have as many descriptions as pages.
        return {k: v for k, v in node.items() if k != "description"}
    return node


def fix_block(match: re.Match[str]) -> str:
    data = json.loads(match.group(2))
    data["@graph"] = [fix_node(node) for node in data["@graph"]]
    # "<" is escaped so no value can end the script element.
    body = json.dumps(data, indent=2, ensure_ascii=False).replace("<", "\\u003c")
    return f"{match.group(1)}\n{body}\n{match.group(3)}"


def fix_page(text: str) -> str:
    return BLOCK.sub(fix_block, text)
