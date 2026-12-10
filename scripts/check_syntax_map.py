"""Check that each rule of the 3.15 grammar maps to a page anchor (SPEC 10).

Source of truth: data/python-3.15.gram. Map: data/syntax-map.yaml.

Format of syntax-map.yaml (one key per grammar rule):

    assignment: [syntax/assignment#simple-assignment, syntax/assignment#chained-assignment]
    annotated_rhs: syntax/assignment#annotated-assignment
    statement_newline: {internal: "Interactive-mode helper rule. No syntax of its own."}

Rules whose names start with "invalid_" only produce error messages. The script skips them.

Errors: a broken anchor, an empty internal reason, a key that is not a grammar rule.
Gaps:   a grammar rule with no key.
"""

from __future__ import annotations

import re

from _common import DATA, GRAMMAR, Result, cli, load_yaml, resolve_anchor

MAP_FILE = DATA / "syntax-map.yaml"
_RULE = re.compile(r"^([A-Za-z_]\w*)(?:\[[^\]]*\])?\s*(?:\([^)]*\))?\s*:")


def grammar_rules(text: str) -> list[str]:
    rules: list[str] = []
    in_block = False
    for line in text.splitlines():
        if line.count("'''") % 2 == 1:  # start or end of an @trailer / @header C block
            in_block = not in_block
            continue
        if in_block or line.startswith(("#", "@", " ", "\t")):
            continue
        m = _RULE.match(line)
        if m and not m.group(1).startswith("invalid_"):
            rules.append(m.group(1))
    return list(dict.fromkeys(rules))


def run() -> Result:
    r = Result("check_syntax_map")
    rules = grammar_rules(GRAMMAR.read_text(encoding="utf-8"))
    mapping = load_yaml(MAP_FILE) or {}
    r.total = len(rules)

    for key in mapping:
        if key not in rules:
            r.errors.append(f"syntax-map.yaml: {key!r} is not a rule in {GRAMMAR.name}")

    for rule in rules:
        if rule not in mapping:
            r.gaps.append(f"grammar rule {rule!r} has no entry in syntax-map.yaml")
            continue
        value = mapping[rule]
        if isinstance(value, dict):
            reason = value.get("internal")
            if not isinstance(reason, str) or not reason.strip():
                r.errors.append(f"{rule}: 'internal' needs a non-empty reason")
                continue
        else:
            refs = [value] if isinstance(value, str) else value
            if not refs:
                r.errors.append(f"{rule}: empty anchor list")
                continue
            bad = [msg for ref in refs if (msg := resolve_anchor(ref))]
            if bad:
                r.errors.extend(f"{rule}: {msg}" for msg in bad)
                continue
        r.covered += 1
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0])
