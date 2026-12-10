"""Check the entry contract, the writing rules, and official links.

Applies to every '##' entry on pages in docs/syntax, docs/types, and docs/builtins.
A page can opt out of the entry structure with `entries: false` in its frontmatter
(for example the A to Z table). Writing rules and link checks still apply to it.

Each entry must have, in this order:
  1. a heading with an explicit id: ## Name (`symbol`) {#id}
  2. one line of at most 20 words
  3. a forms table with the columns Form | Meaning
  4. one to three code blocks
  5. optional: **Watch out:** (at most three lines)
  6. optional: <SinceBadge v="3.x" /> (3.8 or later only)
  7. exactly one <DocLink href="..." />, last

Every DocLink on every page must point to an anchor that exists in data/objects-3.15.inv.
Each <!-- VERIFY --> mark is a gap. Sentences over 20 words are notes.
"""

from __future__ import annotations

import re

from _common import ROOT, PY_VERSION, Result, all_pages, check_doc_url, cli, content_pages, is_selected, strip_code

BANNED = re.compile(r"\b(simply|just|obviously|easy|easily)\b", re.I)
DOCLINK = re.compile(r'<DocLink\s+href="([^"]+)"[^>]*/>')
SINCE = re.compile(r'<SinceBadge\s+v="([^"]+)"\s*/>')
VERIFY = "<!-- VERIFY -->"
MAX_WORDS = 20
MAX_BLOCKS = 3
MIN_SINCE = (3, 8)
CURRENT = tuple(int(x) for x in PY_VERSION.split("."))


def _prose_lines(lines: list[tuple[int, str]]):
    """Yield (lineno, text) for lines outside code fences."""
    fence = None
    for n, line in lines:
        s = line.strip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")):
            fence = s[:3]
            continue
        if fence is not None:
            if s.startswith(fence):
                fence = None
            continue
        yield n, line


def _sentences(text: str):
    text = re.sub(r"<[^>]+>", " ", strip_code(text))
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    for s in re.split(r"(?<=[.!?])\s+", text):
        if s.strip():
            yield s.strip()


def check_entry(rel: str, section, r: Result) -> bool:
    h = section.heading
    where = f"docs/{rel}.md:{h.line} ({h.text})"
    errs: list[str] = []
    if not h.explicit_id:
        errs.append("heading needs an explicit id, for example {#slicing}")

    kinds: list[tuple[str, int, str]] = []  # (kind, lineno, text)
    in_fence = False
    for n, line in section.lines:
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            if not in_fence:
                kinds.append(("code", n, s))
            in_fence = not in_fence
            continue
        if in_fence or not s or s.startswith("<!--"):
            continue
        if s.startswith("#"):
            kinds.append(("subheading", n, s))
        elif s.startswith("|"):
            if not kinds or kinds[-1][0] != "table":
                kinds.append(("table", n, s))
        elif s.startswith("**Watch out:**"):
            kinds.append(("watch", n, s))
        elif SINCE.search(s):
            kinds.append(("since", n, s))
        elif DOCLINK.search(s):
            kinds.append(("doclink", n, s))
        elif kinds and kinds[-1][0] in ("watch", "line"):
            kinds.append((kinds[-1][0] + "+", n, s))
        elif kinds and kinds[-1][0].endswith("+"):
            kinds.append((kinds[-1][0], n, s))
        else:
            kinds.append(("line", n, s))

    order = [k for k, _, _ in kinds]
    if not order or order[0] != "line":
        errs.append("the first part must be one line that says what the construct does")
    else:
        words = len(strip_code(kinds[0][2]).split())
        if words > MAX_WORDS:
            errs.append(f"the one line has {words} words; the maximum is {MAX_WORDS}")
        if "line+" in order:
            errs.append("the one line continues over more than one line")
    tables = [t for k, _, t in kinds if k == "table"]
    if not tables:
        errs.append("no forms table")
    elif [c.strip() for c in tables[0].strip("|").split("|")] != ["Form", "Meaning"]:
        errs.append("the first table must have the columns | Form | Meaning |")
    n_code = order.count("code")
    if not 1 <= n_code <= MAX_BLOCKS:
        errs.append(f"{n_code} code blocks; an entry needs 1 to {MAX_BLOCKS}")
    if order.count("watch") > 1:
        errs.append("more than one **Watch out:**")
    if order.count("watch") + order.count("watch+") > 3:
        errs.append("**Watch out:** is longer than three lines")
    links = [t for k, _, t in kinds if k == "doclink"]
    if len(links) != 1:
        errs.append(f"{len(links)} DocLink components; an entry needs exactly one")
    elif order[-1] != "doclink":
        errs.append("the DocLink must be the last part of the entry")

    rank = {"line": 0, "line+": 0, "table": 1, "code": 2, "subheading": 2, "watch": 3, "watch+": 3, "since": 4, "doclink": 5}
    ranks = [rank[k] for k in order]
    if ranks != sorted(ranks):
        errs.append("parts are out of order (line, table, code, watch out, since, link)")
    for n, t in section.lines:
        for v in SINCE.findall(t):
            m = re.fullmatch(r"3\.(\d+)", v)
            if not m:
                errs.append(f"line {n}: SinceBadge version must look like 3.x: {v!r}")
            elif not MIN_SINCE <= (3, int(m.group(1))) <= CURRENT:
                errs.append(f"line {n}: SinceBadge {v} is outside 3.8 to {PY_VERSION}")

    r.errors.extend(f"{where}: {e}" for e in errs)
    return not errs


def run() -> Result:
    r = Result("check_entries")
    pages = all_pages()
    for rel, page in pages.items():
        if not is_selected(page.path):
            continue
        path = page.path.relative_to(ROOT)
        for m in DOCLINK.finditer(page.text):
            if msg := check_doc_url(m.group(1)):
                line = page.text.count("\n", 0, m.start()) + 1
                r.errors.append(f"{path}:{line}: {msg}")
        for i, line in enumerate(page.text.splitlines(), 1):
            if VERIFY in line:
                r.gaps.append(f"{path}:{i}: unverified statement ({VERIFY})")

    for page in content_pages():
        if not is_selected(page.path):
            continue
        rel = page.rel
        lines = list(enumerate(page.text.splitlines(), 1))
        for n, line in _prose_lines(lines):
            prose = re.sub(r"<[^>]+>", "", strip_code(line))
            if m := BANNED.search(prose):
                r.errors.append(f"docs/{rel}.md:{n}: do not use the word {m.group(0)!r}")
            if line.lstrip().startswith(("|", "#", "<")):
                continue
            for s in _sentences(line):
                if len(s.split()) > MAX_WORDS:
                    r.notes.append(f"docs/{rel}.md:{n}: sentence has {len(s.split())} words: {s[:60]}...")
        if page.frontmatter.get("entries") is False:
            continue
        for section in page.sections:
            r.total += 1
            if check_entry(rel, section, r):
                r.covered += 1
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0], page_filter=True)
