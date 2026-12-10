# Python Core Reference

A static reference website for the Python 3.15 core language: every syntax form, built-in function, and core type method on dense lookup pages, plus an index of the standard library. Each entry links to the official documentation.

[SPEC.md](SPEC.md) is the build contract. [PROGRESS.md](PROGRESS.md) records the state of the work and each decision.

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

Each check separates **errors** (always fail) from **gaps** (not written yet). `--allow-gaps` reports gaps without failing. `--quiet` hides the list of gaps. A phase is complete when its checks pass without `--allow-gaps`. The workflow `validate.yml` shows which checks still use the flag.

Generate the pages that scripts own (do not edit these by hand):

```sh
.venv/bin/python scripts/gen_stdlib_index.py --allow-gaps   # docs/stdlib.md
.venv/bin/python scripts/gen_symbols_page.py                # docs/symbols.md
.venv/bin/python scripts/gen_coverage_page.py               # docs/coverage.md (runs all checks)
```

## Build

```sh
npm run build      # output in docs/.vitepress/dist
npm run preview    # serve the build output
```

The build fails on a dead internal link. To test a project-site build locally, set the base path:

```sh
VITEPRESS_BASE=/python-cheat-sheet/ npm run build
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
| `modindex-3.15.json` | Deprecated and removed flags from `https://docs.python.org/3.15/py-modindex.html` |

To update them:

```sh
.venv/bin/python scripts/update_vendored_data.py            # or --tag v3.15.1
git diff --stat data/
```

Then run all checks, fix what fails, and commit the data with the fixes.

On macOS with the python.org installer, run **Install Certificates.command** once, or set `SSL_CERT_FILE=/etc/ssl/cert.pem`, if the download fails with `CERTIFICATE_VERIFY_FAILED`.

## Add an entry

Follow the entry contract in SPEC section 8. In short: `## Name (\`symbol\`) {#id}`, one line, a `| Form | Meaning |` table, one to three snippets (`pycon`, `python`, or `python norun`), an optional **Watch out:**, an optional `<SinceBadge v="3.x" />`, and a `<DocLink href="..." />` to an anchor in `objects-3.15.inv`. Then map the grammar rules in `data/syntax-map.yaml` and the symbols in `data/symbols.yaml`.
