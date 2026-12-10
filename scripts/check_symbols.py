"""Check that each keyword, soft keyword, operator, and delimiter has a row (SPEC 9, 10).

Sources of truth (Python 3.15): keyword.kwlist, keyword.softkwlist, token.EXACT_TOKEN_TYPES.
The script also reads every quoted token in data/python-3.15.gram and reports any token
that the sources above do not list.

Format of data/symbols.yaml (a list of rows):

    - symbol: ":="
      name: assignment expression, walrus operator
      kind: operator            # keyword | soft keyword | operator | delimiter
      anchor: syntax/operators#assignment-expression   # null until the entry exists

Errors: unknown kind, missing name, duplicate row, a row for a token that does not exist,
        a broken anchor.
Gaps:   a token with no row, or a row whose anchor is null.
"""

from __future__ import annotations

import keyword
import re
import token

from _common import DATA, GRAMMAR, Result, cli, load_yaml, resolve_anchor

SYMBOLS_FILE = DATA / "symbols.yaml"
KINDS = ("keyword", "soft keyword", "operator", "delimiter")


def source_tokens() -> dict[str, str]:
    """Token -> expected kind group ('keyword', 'soft keyword' or 'symbol')."""
    tokens: dict[str, str] = {}
    for kw in keyword.kwlist:
        tokens[kw] = "keyword"
    for kw in keyword.softkwlist:
        tokens[kw] = "soft keyword"
    for sym in token.EXACT_TOKEN_TYPES:
        tokens[sym] = "symbol"
    return tokens


def grammar_tokens() -> set[str]:
    text = GRAMMAR.read_text(encoding="utf-8")
    rule_text = "\n".join(
        line for line in text.splitlines() if not line.lstrip().startswith("#")
    )
    # Remove C action blocks { ... } so that C string literals are not read as tokens.
    rule_text = re.sub(r"\{[^{}]*\}", " ", rule_text)
    rule_text = re.sub(r"'''.*?'''", " ", rule_text, flags=re.S)
    found = set(re.findall(r"'([^'\s]+)'", rule_text)) | set(re.findall(r'"([^"\s]+)"', rule_text))
    return found


def run() -> Result:
    r = Result("check_symbols")
    expected = source_tokens()
    rows = load_yaml(SYMBOLS_FILE) or []
    r.total = len(expected)

    seen: dict[str, dict] = {}
    for i, row in enumerate(rows):
        sym = str(row.get("symbol", ""))
        where = f"symbols.yaml row {i + 1} ({sym!r})"
        if sym in seen:
            r.errors.append(f"{where}: duplicate row")
            continue
        seen[sym] = row
        if sym not in expected:
            r.errors.append(f"{where}: not a keyword or exact token in Python 3.15")
            continue
        kind = row.get("kind")
        if kind not in KINDS:
            r.errors.append(f"{where}: kind must be one of {KINDS}")
        elif expected[sym] != "symbol" and kind != expected[sym]:
            r.errors.append(f"{where}: kind should be {expected[sym]!r}")
        elif expected[sym] == "symbol" and kind not in ("operator", "delimiter"):
            r.errors.append(f"{where}: kind should be 'operator' or 'delimiter'")
        if not str(row.get("name") or "").strip():
            r.errors.append(f"{where}: name in words is missing")
        anchor = row.get("anchor")
        if anchor and (msg := resolve_anchor(anchor)):
            r.errors.append(f"{where}: {msg}")

    for sym in expected:
        row = seen.get(sym)
        if row is None:
            r.gaps.append(f"token {sym!r} has no row in symbols.yaml")
        elif not row.get("anchor"):
            r.gaps.append(f"token {sym!r} has no anchor yet")
        else:
            r.covered += 1

    for t in sorted(grammar_tokens() - set(expected)):
        r.notes.append(f"grammar uses {t!r}, which keyword/token do not list")
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0])
