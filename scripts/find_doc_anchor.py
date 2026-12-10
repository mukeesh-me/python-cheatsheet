"""Search data/objects-3.15.inv for official documentation anchors (a writing aid).

Usage:
    python scripts/find_doc_anchor.py WORD [WORD ...]

Prints every inventory entry whose name, display name, or URL contains all the words
(case is ignored), with the full URL to use in <DocLink href="..." />.
"""

from __future__ import annotations

import sys

from _common import DOCS_BASE_URL, load_inventory


def main(words: list[str]) -> int:
    if not words:
        print(__doc__)
        return 2
    words = [w.lower() for w in words]
    seen: set[str] = set()
    for e in load_inventory():
        if "#" not in e.uri or e.uri in seen:
            continue
        hay = f"{e.name} {e.dispname} {e.uri}".lower()
        if all(w in hay for w in words):
            seen.add(e.uri)
            print(f"{e.domain_role:<16} {e.dispname[:50]:<50} {DOCS_BASE_URL}{e.uri}")
    if not seen:
        print("no match")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
