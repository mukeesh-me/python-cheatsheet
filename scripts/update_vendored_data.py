"""Download fresh copies of the vendored data files (SPEC 10).

Files written:

* data/objects-3.15.inv   Sphinx inventory from docs.python.org.
* data/python-3.15.gram   CPython PEG grammar at a release tag, with a source and license header.
* data/modindex-3.15.json Deprecated and removed flags from the official module index.
                          Only facts are kept (no synopsis text), see SPEC 12.2.

The build never uses the network. Run this script by hand, review the diff, and commit.

Usage: python scripts/update_vendored_data.py [--tag v3.15.0]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import urllib.request

from _common import DATA, DOCS_BASE_URL, GRAMMAR, INVENTORY, MODINDEX, PY_VERSION, load_inventory

GRAMMAR_URL = "https://raw.githubusercontent.com/python/cpython/{tag}/Grammar/python.gram"
GRAMMAR_PAGE = "https://github.com/python/cpython/blob/{tag}/Grammar/python.gram"
HEADER = """\
# Vendored file. Do not edit by hand. Update with scripts/update_vendored_data.py.
# Source: {page}
# This file is part of CPython. Copyright (c) 2001 Python Software Foundation.
# All Rights Reserved. Licensed under the PSF License Agreement:
# https://docs.python.org/{ver}/license.html#psf-license
# ---------------------------------------------------------------------------
"""

USER_AGENT = "python-core-reference-data-updater"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def update_inventory() -> None:
    data = fetch(DOCS_BASE_URL + "objects.inv")
    INVENTORY.write_bytes(data)
    load_inventory.cache_clear()
    n = len(load_inventory())
    print(f"wrote {INVENTORY.relative_to(DATA.parent)} ({n} entries)")


def update_grammar(tag: str) -> None:
    body = fetch(GRAMMAR_URL.format(tag=tag)).decode("utf-8")
    GRAMMAR.write_text(HEADER.format(page=GRAMMAR_PAGE.format(tag=tag), ver=PY_VERSION) + body, encoding="utf-8")
    print(f"wrote {GRAMMAR.relative_to(DATA.parent)} from {tag}")


_ROW = re.compile(
    r'<a href="(?P<href>library/[^"#]+\.html#module-(?P<mod>[^"]+))">.*?</td>\s*<td>(?P<desc>.*?)</td>',
    re.S,
)


def update_modindex() -> None:
    page = fetch(DOCS_BASE_URL + "py-modindex.html").decode("utf-8")
    modules: dict[str, dict] = {}
    for m in _ROW.finditer(page):
        desc = m.group("desc")
        entry: dict = {"deprecated": "<strong>Deprecated:</strong>" in desc}
        removed = re.search(r"Removed in (\d+\.\d+)", html.unescape(desc))
        if removed:
            entry["removed_in"] = removed.group(1)
        modules[html.unescape(m.group("mod"))] = entry
    if len(modules) < 200:
        raise SystemExit(f"module index parse found only {len(modules)} modules; the page format changed")
    MODINDEX.write_text(json.dumps(dict(sorted(modules.items())), indent=1) + "\n", encoding="utf-8")
    print(f"wrote {MODINDEX.relative_to(DATA.parent)} ({len(modules)} modules)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tag", default=f"v{PY_VERSION}.0", help="CPython git tag for the grammar")
    args = parser.parse_args()
    DATA.mkdir(exist_ok=True)
    update_inventory()
    update_grammar(args.tag)
    update_modindex()


if __name__ == "__main__":
    main()
