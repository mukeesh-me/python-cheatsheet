# Python Core Reference

A static reference website for the Python 3.15 core language: every syntax form, built-in function, and core type method on dense lookup pages, plus an index of the standard library. Each entry links to the official documentation.

Scripts prove completeness: each grammar rule, keyword, operator, built-in, core type method, and standard library module must have an entry, and CI fails if one is missing. Every snippet runs on Python 3.15 in CI.

## Requirements

| Tool | Version | Note |
|---|---|---|
| Node.js | 26 (see `.node-version`) | npm 11 |
| Python | 3.15 | For the validation scripts and snippet checks |
| PyYAML | 6.0.4 | Pinned with hashes in `requirements-dev.txt` |

## Local setup

```sh
npm ci --ignore-scripts
python3.15 -m venv .venv
.venv/bin/pip install --require-hashes -r requirements-dev.txt
```

The project `.npmrc` uses the public npm registry, so a company registry in your global npm settings does not apply here.

## Development server

```sh
npm run dev
```

Open the URL that the command prints (usually <http://localhost:5173/>).

## Validation

Run the checks with the virtual environment Python:

```sh
npm test                                         # copy handler unit tests
.venv/bin/python scripts/check_snippets.py       # run or compile every snippet on 3.15
.venv/bin/python scripts/check_entries.py        # entry contract, writing rules, official links
.venv/bin/python scripts/check_syntax_map.py     # each grammar rule has an entry
.venv/bin/python scripts/check_symbols.py        # each keyword and operator has a row
.venv/bin/python scripts/check_builtins.py       # each built-in has an entry
.venv/bin/python scripts/check_type_methods.py   # each core type method has an entry
```

`check_snippets.py` and `check_entries.py` also accept Markdown paths, to check only those pages:

```sh
.venv/bin/python scripts/check_snippets.py docs/syntax/loops.md
```

Each check separates **errors** (always fail) from **gaps** (not written yet). `--allow-gaps` reports gaps without failing. `--quiet` hides the list of gaps. A phase is complete when its checks pass without `--allow-gaps`. All phases are complete, so CI runs every check without the flag.

Generate the pages that scripts own (do not edit these by hand):

```sh
.venv/bin/python scripts/gen_stdlib_index.py   # docs/stdlib.md
.venv/bin/python scripts/gen_symbols_page.py   # docs/symbols.md
.venv/bin/python scripts/gen_a_to_z.py         # docs/builtins/a-to-z.md
.venv/bin/python scripts/gen_coverage_page.py  # docs/coverage.md (runs all checks)
```

## Build

```sh
npm run build      # output in docs/.vitepress/dist
npm run preview    # serve the build output
npm run test:search   # reference search queries against the built index (run after a build)
npm run test:ui       # layout, themes, phone menu, and WCAG AA contrast in headless Chrome
```

`test:ui` needs Google Chrome or Chromium. It looks in the usual places on macOS and Linux; set
`CHROME_PATH` to use another binary. Set `UI_SCREENSHOTS=<folder>` to save screenshots for a visual
review.

The search queries and their expected entries are in `docs/.vitepress/search.test.ts`. The search
tokenizer in `docs/.vitepress/search.ts` keeps operators such as `:=` and `**` as search terms.

The build fails on a dead internal link. To test a project-site build locally, set the base path:

```sh
VITEPRESS_BASE=/python-cheatsheet/ npm run build
```

## Deployment

1. Push the repository to GitHub.
2. In **Settings → Pages**, set **Source** to **GitHub Actions**.
3. Push to `main`. `deploy.yml` runs every check, builds the site, and deploys it.

The base path is set automatically: `/<repository-name>/` for a project site, `/` for a `<owner>.github.io` repository. For a custom domain, add the repository variable `SITE_BASE` with the value `/`.

`validate.yml` runs the same checks on each pull request.

## Update the vendored data

The build does not use the network. The `data/` folder holds copies of:

| File | Source |
|---|---|
| `objects-3.15.inv` | `https://docs.python.org/3.15/objects.inv` |
| `python-3.15.gram` | CPython `Grammar/python.gram` at tag `v3.15.0` |
| `modindex-3.15.json` | Facts for each module: deprecated and removed flags (`py-modindex.html`), the official category (the chapters of `library/index.html`), and platforms (the "Availability" note on the module page) |

To update them:

```sh
.venv/bin/python scripts/update_vendored_data.py                  # all files; or --tag v3.15.1
.venv/bin/python scripts/update_vendored_data.py --only modindex  # one file
git diff --stat data/
```

The `modindex` step fetches every module page and fails if a `#module-...` anchor from
`objects-3.15.inv` is missing there. So a passing update proves that every standard library link works.

Then run all checks, fix what fails, and commit the data with the fixes.

On macOS with the python.org installer, run **Install Certificates.command** once, or set `SSL_CERT_FILE=/etc/ssl/cert.pem`, if the download fails with `CERTIFICATE_VERIFY_FAILED`.

## Edit the standard library index

`docs/stdlib.md` is generated. Edit `data/stdlib-categories.yaml` instead: one line per module, under
its official category, with an original purpose of at most 20 words. `gen_stdlib_index.py` fails if a
module is missing, is in the wrong category, or breaks the writing rules. Deprecated, removed, and
platform badges come from `data/modindex-3.15.json`.

## Add an entry

Each entry follows one contract, in this order: `## Name (\`symbol\`) {#id}`, one line, a `| Form | Meaning |` table, one to three snippets (`pycon`, `python`, or `python norun`), an optional **Watch out:**, an optional `<SinceBadge v="3.x" />`, and a `<DocLink href="..." />` to an anchor in `objects-3.15.inv`. To find an anchor, run `.venv/bin/python scripts/find_doc_anchor.py WORD`. Then map the grammar rules in `data/syntax-map.yaml` and the symbols in `data/symbols.yaml`.

Writing and snippet rules (the checks enforce them):

- Write the one line in at most 20 words. Use active voice and simple words, one idea per sentence. Do not use "simply", "just", "obviously", or "easy".
- A snippet has at most 12 lines. A `pycon` block runs as a doctest (two hash seeds, `DeprecationWarning` and `SyntaxWarning` are errors). A `python` block must compile. A `python norun` block starts with a comment that says why it does not run (network, input, files, or a fragment).
- Add a Since badge only for features added in Python 3.8 or later. Mark CPython-only behavior with "CPython detail".
- Write all text and snippets as original work. The official documentation is the technical authority; link to it, do not copy it.
- Mark a statement you could not verify with `<!-- VERIFY -->`. CI fails while any mark remains.
