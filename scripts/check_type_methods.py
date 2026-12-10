"""Check that each public method and attribute of the core types has an entry.

Source of truth: dir() of each type on Python 3.15. "Public" means the name does not start
with "_". For a subclass (bool), names inherited from the base class (int) are not required
again, because the base class entry covers them.

How a name counts as covered: on the type's page, a heading or the first cell of a table row
starts with a code span of the form `T.name` or `T.name(...)`. Example: `str.split(sep=None)`.

Some types share a page with a close relative (SHARED): an entry for `set.name` also covers
`frozenset.name`, `dict.name` covers `frozendict.name`, and `bytes.name` covers
`bytearray.name`, when the page states it. Names that only the second type has still need
their own entry, for example `bytearray.append`.
"""

from __future__ import annotations

import re

from _common import Result, all_pages, cli

# type -> page
TYPES: dict[type, str] = {
    int: "types/numbers",
    float: "types/numbers",
    complex: "types/numbers",
    bool: "types/numbers",
    str: "types/str",
    list: "types/list",
    tuple: "types/tuple",
    dict: "types/dict",
    frozendict: "types/dict",  # new in 3.15 (PEP 814)
    set: "types/set",
    frozenset: "types/set",
    range: "types/range",
    bytes: "types/bytes",
    bytearray: "types/bytes",
    memoryview: "types/bytes",
}
# type -> the type whose entries also cover it (only for names that both types have)
SHARED = {frozenset: set, frozendict: dict, bytearray: bytes}


def public_names(t: type) -> list[str]:
    names = {n for n in dir(t) if not n.startswith("_")}
    for base in t.__mro__[1:]:
        if base is not object and base in TYPES:
            names -= {n for n in dir(base) if not n.startswith("_")}
    return sorted(names)


def covered_names(page_text: str, type_name: str) -> set[str]:
    pattern = re.compile(rf"^(?:#{{2,4}}\s+|\|\s*)`{re.escape(type_name)}\.(\w+)", re.M)
    return set(pattern.findall(page_text))


def run() -> Result:
    r = Result("check_type_methods")
    pages = all_pages()
    for t, page in TYPES.items():
        names = public_names(t)
        r.total += len(names)
        if page not in pages:
            r.gaps.append(f"{t.__name__}: page docs/{page}.md does not exist ({len(names)} names)")
            continue
        found = covered_names(pages[page].text, t.__name__)
        if t in SHARED:
            found |= covered_names(pages[page].text, SHARED[t].__name__) & set(dir(t))
        for n in names:
            if n in found:
                r.covered += 1
            else:
                r.gaps.append(f"{t.__name__}.{n} has no entry on docs/{page}.md")
        for n in sorted(covered_names(pages[page].text, t.__name__) - set(dir(t))):
            r.errors.append(f"docs/{page}.md documents {t.__name__}.{n}, which does not exist in 3.15")
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0])
