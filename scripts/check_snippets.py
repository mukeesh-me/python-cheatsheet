"""Run or compile every code snippet in docs/ with Python 3.15.

Fences:

* pycon        Doctest. The shown output must match. Runs two times with different
               PYTHONHASHSEED values; both runs must pass.
* python       Compiled with compile(). Not run.
* python norun Not checked. The first line must be a comment that gives the reason.

Each snippet runs in a new process, in a new empty temporary directory, with a 5 second
timeout, and with DeprecationWarning and SyntaxWarning as errors. Snippets cannot see
each other. A block has at most 12 lines.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from _common import ROOT, CodeBlock, Result, all_pages, cli, is_selected

TIMEOUT = 5
MAX_LINES = 12
HASH_SEEDS = ("0", "4242")
WARNING_FLAGS = ["-W", "error::DeprecationWarning", "-W", "error::SyntaxWarning"]
PY_LANGS = {"python", "pycon"}
SUSPECT_LANGS = {"py", "py3", "python3", "pycon3", "ipython", "pytb", "pyrepl"}

COMPILE_RUNNER = """\
import sys
compile(sys.stdin.read(), "<snippet>", "exec")
"""

DOCTEST_RUNNER = """\
import doctest, sys
src = sys.stdin.read()
test = doctest.DocTestParser().get_doctest(src, {"__name__": "__main__"}, "snippet", "<snippet>", 0)
if not test.examples:
    print("no '>>>' examples in a pycon block")
    sys.exit(2)
report = []
runner = doctest.DocTestRunner(verbose=False, optionflags=0)
runner.run(test, out=report.append, clear_globs=True)
if runner.failures:
    print("".join(report))
    sys.exit(1)
"""


def run_one(runner: str, code: str, seed: str) -> tuple[bool, str]:
    env = {"PATH": os.environ.get("PATH", ""), "PYTHONHASHSEED": seed, "PYTHONIOENCODING": "utf-8", "TZ": "UTC"}
    with tempfile.TemporaryDirectory(prefix="snippet-") as tmp:
        try:
            proc = subprocess.run(
                [sys.executable, "-s", "-P", *WARNING_FLAGS, "-c", runner],
                input=code,
                capture_output=True,
                text=True,
                cwd=tmp,
                env=env,
                timeout=TIMEOUT,
            )
        except subprocess.TimeoutExpired:
            return False, f"timeout after {TIMEOUT} s"
    if proc.returncode == 0:
        return True, ""
    return False, (proc.stdout + proc.stderr).strip()


def check_block(where: str, block: CodeBlock) -> list[str]:
    errors: list[str] = []
    norun = "norun" in block.meta.split()
    if block.n_lines > MAX_LINES:
        errors.append(f"{where}: {block.n_lines} lines; the maximum is {MAX_LINES}")
    if block.lang == "pycon":
        if norun:
            errors.append(f"{where}: 'pycon norun' is not allowed; use 'python norun'")
            return errors
        results = [run_one(DOCTEST_RUNNER, block.code + "\n", seed) for seed in HASH_SEEDS]
        oks = [ok for ok, _ in results]
        if not all(oks):
            msg = next(m for ok, m in results if not ok)
            prefix = "output depends on PYTHONHASHSEED" if any(oks) else "doctest failed"
            errors.append(f"{where}: {prefix}\n{_indent(msg)}")
    elif block.lang == "python":
        if norun:
            first = block.code.lstrip("\n").splitlines()[0] if block.code.strip() else ""
            if not first.startswith("#"):
                errors.append(f"{where}: a 'python norun' block must start with a '# reason' comment")
            return errors
        if any(line.startswith(">>>") for line in block.code.splitlines()):
            errors.append(f"{where}: '>>>' prompt in a 'python' block; use 'pycon'")
        ok, msg = run_one(COMPILE_RUNNER, block.code + "\n", HASH_SEEDS[0])
        if not ok:
            errors.append(f"{where}: does not compile\n{_indent(msg)}")
    return errors


def _indent(text: str) -> str:
    return "\n".join("      " + line for line in text.splitlines()[-25:])


def run() -> Result:
    r = Result("check_snippets")
    if sys.version_info[:2] != (3, 15):
        r.errors.append(f"snippets must run on Python 3.15, not {sys.version.split()[0]}")
        return r
    jobs: list[tuple[str, CodeBlock]] = []
    for page in all_pages().values():
        if not is_selected(page.path):
            continue
        rel = page.path.relative_to(ROOT)
        for block in page.blocks:
            where = f"{rel}:{block.line}"
            if block.lang in SUSPECT_LANGS:
                r.errors.append(f"{where}: fence '{block.lang}'; use 'python', 'pycon' or 'python norun'")
            elif block.lang in PY_LANGS:
                jobs.append((where, block))
    r.total = len(jobs)
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as pool:
        for (where, block), errs in zip(jobs, pool.map(lambda j: check_block(*j), jobs)):
            if errs:
                r.errors.extend(errs)
            else:
                r.covered += 1
    return r


if __name__ == "__main__":
    cli(run, __doc__.splitlines()[0], page_filter=True)
