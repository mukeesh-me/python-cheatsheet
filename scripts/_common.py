"""Shared helpers for the validation and generation scripts.

Every completeness script reports two kinds of findings:

* errors: something is wrong (broken anchor, bad snippet, stale data). Always fails.
* gaps: something is not written yet (an uncovered grammar rule, a missing method).
  Fails unless the script runs with ``--allow-gaps``.

The reference is complete when every script passes without ``--allow-gaps``.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
import zlib
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = ROOT / "data"

PY_VERSION = "3.15"
DOCS_BASE_URL = f"https://docs.python.org/{PY_VERSION}/"
INVENTORY = DATA / f"objects-{PY_VERSION}.inv"
GRAMMAR = DATA / f"python-{PY_VERSION}.gram"
MODINDEX = DATA / f"modindex-{PY_VERSION}.json"

# Folders that hold hand-written reference entries.
CONTENT_DIRS = ("syntax", "types", "builtins")


# --------------------------------------------------------------------------
# Results
# --------------------------------------------------------------------------


@dataclass
class Result:
    name: str
    covered: int = 0
    total: int = 0
    errors: list[str] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def percent(self) -> float:
        return 100.0 if self.total == 0 else 100.0 * self.covered / self.total

    def ok(self, allow_gaps: bool) -> bool:
        return not self.errors and (allow_gaps or not self.gaps)

    def report(self, allow_gaps: bool, verbose: bool = True) -> None:
        status = "PASS" if self.ok(allow_gaps) else "FAIL"
        print(
            f"[{status}] {self.name}: {self.covered}/{self.total} "
            f"({self.percent:.1f}%), {len(self.errors)} errors, {len(self.gaps)} gaps"
        )
        for e in self.errors:
            print(f"  ERROR: {e}")
        if verbose:
            for g in self.gaps:
                print(f"  GAP:   {g}")
            for n in self.notes:
                print(f"  NOTE:  {n}")
        elif self.gaps:
            print(f"  ({len(self.gaps)} gaps hidden; run without --quiet to list)")


# Pages selected on the command line (see cli(page_filter=True)). Empty: all pages.
SELECTED_PAGES: set[Path] = set()


def is_selected(path: Path) -> bool:
    return not SELECTED_PAGES or path.resolve() in SELECTED_PAGES


def cli(run, description: str, page_filter: bool = False) -> None:
    """Standard command-line wrapper for a check script.

    With page_filter=True, the script accepts Markdown paths and checks only those pages.
    Anchor resolution still sees every page.
    """
    parser = argparse.ArgumentParser(description=description)
    if page_filter:
        parser.add_argument("pages", nargs="*", type=Path, help="Check only these Markdown files.")
    parser.add_argument(
        "--allow-gaps",
        action="store_true",
        help="Report missing coverage but do not fail. Errors still fail.",
    )
    parser.add_argument("--quiet", action="store_true", help="Do not list gaps and notes.")
    args = parser.parse_args()
    if page_filter:
        SELECTED_PAGES.update(p.resolve() for p in args.pages)
    result: Result = run()
    result.report(args.allow_gaps, verbose=not args.quiet)
    sys.exit(0 if result.ok(args.allow_gaps) else 1)


def load_yaml(path: Path):
    import yaml  # PyYAML, pinned in requirements-dev.txt

    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


# --------------------------------------------------------------------------
# Sphinx inventory (objects.inv)
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class InvEntry:
    name: str
    domain_role: str
    priority: str
    uri: str  # relative to DOCS_BASE_URL, "$" already expanded
    dispname: str


_INV_LINE = re.compile(r"(?x)(.+?)\s+(\S+)\s+(-?\d+)\s+?(\S*)\s+(.*)")


@cache
def load_inventory(path: Path = INVENTORY) -> tuple[InvEntry, ...]:
    raw = path.read_bytes()
    pos = 0
    for _ in range(4):  # four plain-text header lines
        pos = raw.index(b"\n", pos) + 1
    header = raw[:pos].decode()
    if "inventory version 2" not in header:
        raise ValueError(f"{path}: not a Sphinx v2 inventory")
    entries = []
    for line in zlib.decompress(raw[pos:]).decode("utf-8").splitlines():
        m = _INV_LINE.fullmatch(line.rstrip())
        if not m:
            continue
        name, role, prio, uri, disp = m.groups()
        if uri.endswith("$"):
            uri = uri[:-1] + name
        entries.append(InvEntry(name, role, prio, uri, name if disp == "-" else disp))
    return tuple(entries)


@cache
def inventory_targets() -> frozenset[str]:
    """Every 'page.html#anchor' and 'page.html' that the inventory knows."""
    targets: set[str] = set()
    for e in load_inventory():
        targets.add(e.uri)
        targets.add(e.uri.split("#", 1)[0])
    return frozenset(targets)


def check_doc_url(url: str) -> str | None:
    """Return an error message if url is not an exact official 3.15 section."""
    if not url.startswith(DOCS_BASE_URL):
        return f"link does not start with {DOCS_BASE_URL}: {url}"
    rel = url[len(DOCS_BASE_URL):]
    if "#" not in rel:
        return f"link has no section anchor (#...): {url}"
    page = rel.split("#", 1)[0]
    if page not in inventory_targets():
        return f"page is not in objects.inv: {url}"
    if rel not in inventory_targets():
        return f"anchor is not in objects.inv: {url}"
    return None


# --------------------------------------------------------------------------
# Markdown pages
# --------------------------------------------------------------------------

# Same algorithm as VitePress default slugify (@mdit-vue/shared).
_R_CONTROL = re.compile(r"[\u0000-\u001f]")
_R_SPECIAL = re.compile(r"[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:\"'“”‘’<>,.?/]+")
_R_COMBINING = re.compile(r"[̀-ͯ]")


def slugify(text: str) -> str:
    s = unicodedata.normalize("NFKD", text)
    s = _R_COMBINING.sub("", s)
    s = _R_CONTROL.sub("", s)
    s = _R_SPECIAL.sub("-", s)
    s = re.sub(r"-{2,}", "-", s)
    s = s.strip("-")
    s = re.sub(r"^(\d)", r"_\1", s)
    return s.lower()


_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
_EXPLICIT_ID = re.compile(r"\s*\{#([^}\s]+)\}\s*$")
_FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")


@dataclass
class Heading:
    level: int
    text: str  # raw markdown text without the {#id} suffix
    id: str
    line: int
    explicit_id: bool


@dataclass
class CodeBlock:
    lang: str
    meta: str
    code: str
    line: int  # line number of the opening fence (1-based)

    @property
    def n_lines(self) -> int:
        return len(self.code.splitlines())


@dataclass
class Section:
    """One '##' entry: the heading and every line until the next '##' or '#'."""

    heading: Heading
    lines: list[tuple[int, str]]  # (line number, text), fences included
    blocks: list[CodeBlock]


@dataclass
class Page:
    path: Path
    rel: str  # e.g. "syntax/literals" (no extension)
    text: str
    frontmatter: dict
    headings: list[Heading]
    blocks: list[CodeBlock]
    sections: list[Section]

    @property
    def anchors(self) -> set[str]:
        return {h.id for h in self.headings}


def _heading_plain_text(md: str) -> str:
    md = re.sub(r"<[^>]+>", "", md)  # inline HTML / components
    md = md.replace("\\", "")
    return md.replace("`", "")


def parse_page(path: Path) -> Page:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    frontmatter: dict = {}
    start = 0
    if lines and lines[0].strip() == "---":
        try:
            end = lines.index("---", 1)
        except ValueError:
            end = 0
        if end:
            import yaml

            frontmatter = yaml.safe_load("\n".join(lines[1:end])) or {}
            start = end + 1

    headings: list[Heading] = []
    blocks: list[CodeBlock] = []
    used: dict[str, int] = {}
    fence: str | None = None
    fence_lang = fence_meta = ""
    fence_start = 0
    fence_body: list[str] = []

    for idx in range(start, len(lines)):
        lineno = idx + 1
        line = lines[idx]
        m = _FENCE.match(line)
        if fence is None and m:
            fence = m.group(2)
            info = m.group(3).strip()
            fence_lang, _, fence_meta = info.partition(" ")
            fence_start, fence_body = lineno, []
            continue
        if fence is not None:
            if line.strip().startswith(fence) and line.strip().strip(fence[0]) == "":
                blocks.append(CodeBlock(fence_lang, fence_meta.strip(), "\n".join(fence_body), fence_start))
                fence = None
            else:
                fence_body.append(line)
            continue
        hm = _HEADING.match(line)
        if not hm:
            continue
        level = len(hm.group(1))
        raw = hm.group(2)
        em = _EXPLICIT_ID.search(raw)
        if em:
            hid, raw = em.group(1), raw[: em.start()]
        else:
            hid = slugify(_heading_plain_text(raw))
            if hid in used:
                used[hid] += 1
                hid = f"{hid}-{used[hid]}"
        used.setdefault(hid, 0)
        headings.append(Heading(level, raw.strip(), hid, lineno, bool(em)))

    rel = path.relative_to(DOCS).with_suffix("").as_posix()
    return Page(path, rel, text, frontmatter, headings, blocks, sections_from(headings, lines, blocks, start))


def sections_from(headings, lines, blocks, start) -> list[Section]:
    """Split the page into '##' sections. A '#' heading also ends a section."""
    h2 = [h for h in headings if h.level <= 2]
    out: list[Section] = []
    for i, h in enumerate(h2):
        if h.level != 2:
            continue
        end = h2[i + 1].line - 1 if i + 1 < len(h2) else len(lines)
        body = [(n + 1, lines[n]) for n in range(h.line, end)]
        bl = [b for b in blocks if h.line < b.line <= end]
        out.append(Section(h, body, bl))
    return out


def iter_page_paths(subdirs: tuple[str, ...] | None = None):
    for p in sorted(DOCS.rglob("*.md")):
        rel = p.relative_to(DOCS)
        if rel.parts[0].startswith(".") or "node_modules" in rel.parts:
            continue
        if subdirs is not None and rel.parts[0] not in subdirs:
            continue
        yield p


@cache
def all_pages() -> dict[str, Page]:
    return {pg.rel: pg for pg in (parse_page(p) for p in iter_page_paths())}


def content_pages() -> list[Page]:
    return [pg for rel, pg in all_pages().items() if rel.split("/")[0] in CONTENT_DIRS]


def resolve_anchor(ref: str) -> str | None:
    """Check a 'page#anchor' reference. Return an error message or None."""
    if not isinstance(ref, str) or "#" not in ref:
        return f"reference must look like 'syntax/page#anchor': {ref!r}"
    page, anchor = ref.split("#", 1)
    pages = all_pages()
    if page not in pages:
        return f"page does not exist: docs/{page}.md (in {ref!r})"
    if anchor not in pages[page].anchors:
        return f"anchor #{anchor} not found on docs/{page}.md"
    return None


def first_code_span(text: str) -> str | None:
    m = re.search(r"`([^`]+)`", text)
    return m.group(1) if m else None


def strip_code(text: str) -> str:
    """Remove inline code spans, so that prose rules do not apply to code."""
    return re.sub(r"`[^`]*`", "CODE", text)
