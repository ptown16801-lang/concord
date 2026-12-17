# Development

Start with [development status](PROJECT_STATUS.md) to choose the code you want to inspect. The default branch contains design and research documentation and decision tooling, and no runnable application; other implementations are identified by exact public revisions. A feature in a pull request may not exist in your checkout.

## Requirements and checks

Use Node.js 22.5 or newer on Linux. The repository uses JavaScript ES modules and Node's built-in test runner. The committed lockfile currently declares no external runtime dependencies.

From the repository root:

```sh
npm ci
npm run check
npm test
```

`npm ci` uses the committed lockfile. `npm run check` checks syntax for the decision-tooling script; it does not check every file in every branch. `npm test` runs the checked-out Node tests. CI runs Node 22 and 24 and also checks the decision-documentation format. Do not substitute a historical test count for a result on your revision.

## Repository layout

- `src/` currently holds only a README; runtime candidates are on separate branches.
- `test/` contains Node tests and fixtures for the checked-out code.
- `scripts/` contains repository checks and automation helpers.
- `docs/architecture/` explains subsystem boundaries and points to maintained contracts.
- `docs/` contains setup, status, specifications, research, and technical references.
- `docs/decisions/` contains decision provenance and historical evidence. Its dated records are not a description of today's deployment.

Generated runtime data belongs in the ignored `var/` directory. Keep local secrets, databases, dependencies, backups, and private review records out of commits.

## Choosing checks for a change

Run `npm run check` and relevant Node tests for runtime changes; use `npm test` for changes spanning components. Documentation changes need link, source-version, and diff checks. Changes to decision tooling also require `npm run decisions:generate`, `npm run decisions:check`, and `npm run decisions:test`. The generated summary must agree with its source; do not edit it by hand.

See [Contributing](../CONTRIBUTING.md) for review and the distinctions between tested, accepted, merged, and deployed work.

## Python

Application code is moving to Python ([CON-100](../DECISIONS.md#CON-100)). The Python package is `src/concord/` and its tests are in `tests/`. `tests/PORT_MAP.csv` lists each JavaScript test in a file being ported, with the Python test that replaces it or a note that it is not yet ported. It needs Python 3.12 or newer and the packages listed under `dependencies` in `pyproject.toml` (today only PyNaCl, for Ed25519 signatures), installed in a virtual environment.

From the repository root (install the version `pyproject.toml` lists):

```sh
python3 -m venv .venv
.venv/bin/python -m pip install pynacl==1.6.2
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -t . -v
```

CI installs the dependencies listed in `pyproject.toml` and runs the same tests on Python 3.12. The JavaScript in `src/` and `test/` stays in place until a Python replacement carries over its tests; the npm checks above still apply to it.
