# Development

Start with the [changelog](../CHANGELOG.md) to see what has merged, and the [source README](../src/README.md) for what the default branch holds. The default branch contains design and research documentation, decision tooling, the governance and population components under `src/`, and the scheduler harness under `test/scheduler/`; it has no runnable application. Other implementations are identified by exact public revisions. A feature in a pull request may not exist in your checkout.

## Requirements and checks

Use Node.js 22.5 or newer on Linux. The repository uses JavaScript ES modules and Node's built-in test runner. The committed lockfile declares one runtime dependency, `@microsoft/agent-governance-sdk`, used by the governance sandbox.

From the repository root:

```sh
npm ci
npm run check
npm test
```

`npm ci` uses the committed lockfile. `npm run check` checks the syntax of the decision-tooling script and the runtime and test-support files listed in `package.json`; it does not check every file in every branch. `npm test` runs the checked-out Node tests. CI runs Node 22 and 24 and also checks the decision-documentation format. Do not substitute a historical test count for a result on your revision.

## Repository layout

- `src/` holds the governance sandbox and bootstrap impeachment components (`src/governance/`), the population registry (`src/population/`) and shared validation; see the [source README](../src/README.md).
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

Application code is moving to Python ([CON-100](../DECISIONS.md#CON-100)). The Python package is `src/concord/` and its tests are in `tests/`. `tests/PORT_MAP.csv` lists each JavaScript test that has been carried over and the Python test that replaces it. It needs Python 3.12 or newer and installs nothing: the tests use only the standard library.

From the repository root:

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -t . -v
```

CI runs the same command on Python 3.12. The JavaScript in `src/` and `test/` stays in place until a Python replacement carries over its tests; the npm checks above still apply to it.
