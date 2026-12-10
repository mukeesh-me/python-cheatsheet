"""Download fresh copies of the vendored data files.

Files written:

* data/objects-3.15.inv   Sphinx inventory from docs.python.org.
* data/python-3.15.gram   CPython PEG grammar at a release tag, with a source and license header.
* data/modindex-3.15.json Facts about each documented module. Only facts are kept,
                          no synopsis text:
                          - deprecated, removed_in: from the official module index;
                          - category: the chapter of the official library index that lists
                            the module's page;
                          - platforms: the platforms in the module's "Availability" note, without
                            the "not ..." exclusions (for example ["Unix"]). Omitted if none.
                          The script also fetches each module page and fails if the
                          #module-<name> anchor from objects.inv is missing (a broken link).

The build never uses the network. Run this script by hand, review the diff, and commit.

Usage: python scripts/update_vendored_data.py [--tag v3.15.0] [--only inventory|grammar|modindex]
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
_CHAPTER = re.compile(r'<li class="toctree-l1"><a class="reference internal" href="([^"#]+)">(.*?)</a>')
_TOCTREE = re.compile(r'<div class="toctree-wrapper compound">(.*?)</div>', re.S)
_TOC_LINK = re.compile(r'<a class="reference internal" href="([^"#]+)(?:#[^"]*)?">')
_AVAILABILITY = re.compile(r'<div class="availability docutils container">\s*<p>.*?</a>:\s*(.*?)</p>', re.S)


def _text(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def library_chapters() -> dict[str, str]:
    """Map each library page (``library/re.html``) to its chapter in the official library index.

    A page listed in two chapters (for example in "Modules command-line interface") keeps the
    first chapter in index order.
    """
    index = fetch(DOCS_BASE_URL + "library/index.html").decode("utf-8")
    pages: dict[str, str] = {}
    for href, title in _CHAPTER.findall(index):
        chapter = fetch(DOCS_BASE_URL + "library/" + href).decode("utf-8")
        for block in _TOCTREE.findall(chapter):
            for link in _TOC_LINK.findall(block):
                pages.setdefault("library/" + link, _text(title))
    if len(pages) < 200:
        raise SystemExit(f"library index crawl found only {len(pages)} pages; the page format changed")
    return pages


def module_platforms(page: str, anchor: str) -> list[str] | None:
    """Platforms from the module-level "Availability" notes. None if the anchor is missing.

    Module-level notes are the ones after the module anchor and before the first API
    definition, the next section, or the next module anchor on the same page. A module can
    have more than one (for example "not Android, not iOS, not WASI." and then "Unix.").
    """
    start = page.find(f'id="{anchor}"')
    if start < 0:
        return None
    stops = ('<dl class="py', "<section", 'id="module-')
    ends = [i for i in (page.find(stop, start + 1) for stop in stops) if i >= 0]
    platforms: list[str] = []
    for m in _AVAILABILITY.finditer(page, start, min(ends, default=len(page))):
        for part in _text(m.group(1)).rstrip(".").split(","):
            item = part.strip()
            if item and not item.lower().startswith("not ") and item not in platforms:
                platforms.append(item)
    return platforms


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

    chapters = library_chapters()
    pages: dict[str, str] = {}
    problems: list[str] = []
    for e in load_inventory():
        if e.domain_role != "py:module":
            continue
        path, _, anchor = e.uri.partition("#")
        entry = modules.setdefault(e.name, {"deprecated": False})
        if path not in chapters:
            problems.append(f"{e.name}: page {path} is in no chapter of the library index")
        else:
            entry["category"] = chapters[path]
        if path not in pages:
            pages[path] = fetch(DOCS_BASE_URL + path).decode("utf-8")
        platforms = module_platforms(pages[path], anchor)
        if platforms is None:
            problems.append(f"{e.name}: anchor #{anchor} not found on {DOCS_BASE_URL + path}")
        elif platforms:
            entry["platforms"] = platforms
    if problems:
        raise SystemExit("module page problems:\n  " + "\n  ".join(problems))
    MODINDEX.write_text(json.dumps(dict(sorted(modules.items())), indent=1) + "\n", encoding="utf-8")
    print(f"wrote {MODINDEX.relative_to(DATA.parent)} ({len(modules)} modules, {len(pages)} pages checked)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tag", default=f"v{PY_VERSION}.0", help="CPython git tag for the grammar")
    parser.add_argument("--only", choices=["inventory", "grammar", "modindex"], help="update one file only")
    args = parser.parse_args()
    DATA.mkdir(exist_ok=True)
    if args.only in (None, "inventory"):
        update_inventory()
    if args.only in (None, "grammar"):
        update_grammar(args.tag)
    if args.only in (None, "modindex"):
        update_modindex()


if __name__ == "__main__":
    main()
