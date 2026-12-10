"""Check that each built-in function, constant, and exception has an entry.

Sources of truth: data/objects-3.15.inv and the builtins module of Python 3.15.

Required items:

* functions: py:function and py:class objects on builtins/functions.html, plus each public
  callable in dir(builtins) that is not an exception (for example `list`, `frozendict`).
* constants: py:data objects on builtins/constants.html.
* exceptions: py:exception objects on builtins/exceptions.html.

How an item counts as covered:

* functions and constants: a '##' heading on a page in docs/builtins/ whose first code
  span is the name, with or without a call form. Examples: `abs()`, `pow(base, exp)`, `None`.
* exceptions: the name appears as a code span on docs/builtins/exceptions.md.

Differences between the inventory and dir(builtins) are reported as notes.
"""

from __future__ import annotations

import builtins
import re

from _common import Result, all_pages, cli, first_code_span, load_inventory

FUNCTIONS_DOC = "builtins/functions.html#"
CONSTANTS_DOC = "builtins/constants.html#"
EXCEPTIONS_DOC = "builtins/exceptions.html#"
STDTYPES_DOC = "builtins/stdtypes.html#"
EXCEPTIONS_PAGE = "builtins/exceptions"


def _is_exception(obj) -> bool:
    return isinstance(obj, type) and issubclass(obj, BaseException)


def required_items() -> tuple[list[str], list[str], list[str], list[str]]:
    inv = load_inventory()
    doc_funcs = {
        e.name
        for e in inv
        if e.uri.startswith(FUNCTIONS_DOC) and e.domain_role in ("py:function", "py:class") and "." not in e.name
    }
    # Built-in types such as list and frozendict are documented as classes on stdtypes.html.
    type_docs = {e.name for e in inv if e.uri.startswith(STDTYPES_DOC) and e.domain_role == "py:class" and "." not in e.name}
    constants = sorted(e.name for e in inv if e.uri.startswith(CONSTANTS_DOC) and e.domain_role == "py:data")
    exceptions = sorted(
        e.name for e in inv if e.uri.startswith(EXCEPTIONS_DOC) and e.domain_role == "py:exception"
    )
    runtime_funcs = {
        n
        for n in dir(builtins)
        if not n.startswith("_") and callable(getattr(builtins, n)) and not _is_exception(getattr(builtins, n))
        and n not in constants
    }
    functions = sorted(doc_funcs | runtime_funcs | {"__import__"})
    notes = [
        f"in dir(builtins) but not documented on functions.html or stdtypes.html: {n}"
        for n in sorted(runtime_funcs - doc_funcs - type_docs)
    ]
    notes += [f"documented on functions.html but not in dir(builtins): {n}" for n in sorted(doc_funcs - set(dir(builtins)))]
    runtime_exc = {n for n in dir(builtins) if _is_exception(getattr(builtins, n))}
    notes += [f"exception in dir(builtins) but not in exceptions.html: {n}" for n in sorted(runtime_exc - set(exceptions))]
    return functions, constants, exceptions, notes


def _entry_name(heading_text: str) -> str | None:
    span = first_code_span(heading_text)
    if span is None:
        return None
    return re.sub(r"\(.*\)$", "", span.strip())


def run() -> Result:
    r = Result("check_builtins")
    functions, constants, exceptions, notes = required_items()
    r.notes.extend(notes)

    pages = {rel: pg for rel, pg in all_pages().items() if rel.startswith("builtins/")}
    entries: dict[str, list[str]] = {}
    for rel, pg in pages.items():
        for h in pg.headings:
            if h.level == 2 and (name := _entry_name(h.text)):
                entries.setdefault(name, []).append(f"{rel}#{h.id}")
    exc_text = pages[EXCEPTIONS_PAGE].text if EXCEPTIONS_PAGE in pages else ""
    exc_spans = set(re.findall(r"`([A-Za-z_]\w*)`", exc_text))

    for group, names in (("function", functions), ("constant", constants)):
        for n in names:
            locs = entries.get(n, [])
            if len(locs) > 1:
                r.errors.append(f"built-in {group} {n!r} has more than one entry: {locs}")
            if locs:
                r.covered += 1
            else:
                r.gaps.append(f"built-in {group} {n!r} has no '##' entry in docs/builtins/")
    for n in exceptions:
        if n in exc_spans:
            r.covered += 1
        else:
            r.gaps.append(f"exception {n!r} is not on docs/{EXCEPTIONS_PAGE}.md")
    r.total = len(functions) + len(constants) + len(exceptions)
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0])
