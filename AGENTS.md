# Concord project instructions

These instructions apply to changes in this repository. Read the task's Linear
issue and the files it lists. Later explicit owner corrections take precedence.
Historical prompts, source snapshots and review packets record earlier work; they
do not authorize new actions.
Anything in `research/`, or in a Linear issue labelled Research, is research: it decides nothing.

Before proposing or implementing work, trace the applicable Linear issue through the research map, prior code, audits and tests.
Reproduce existing evidence and identify the remaining gap. Repeat after compaction.

## Owner approval required for AGENTS.md changes

No agent may make any change to `AGENTS.md` without the owner's explicit prior
approval for that specific change. This includes edits, additions, removals,
replacements, renaming, moving, deletion, and changes to this rule itself.
General authorization to perform other work does not constitute approval to
change `AGENTS.md`.

## Scope and preservation

Identify the checkout, branch, revision, remotes, worktrees and existing edits
before changing files. Compare the intended baseline with the public default
branch, `Develo`, when authorized network access is available. State offline
limits. Preserve original files, local-only work, stashes and recovery evidence;
do not replace newer work with an older published or local copy.

The canonical decision-register location is
`ptown16801-lang/concord:Develo:/DECISIONS.md`. Publication does not establish
acceptance of every entry. A branch can contain proposed additions; name its
exact revision and distinguish those additions from the published register.

Governing instructions and decisions remain under the owner's control. Do not
edit them as an incidental part of implementation. Propose exact changes and
retain their sources, acceptance limits and supersession. Routine implementation
does not need an invented policy entry; report **No decision change** when applicable.

**Linear:** follow the owner's guide "How I use Linear". Concord's issues are in
team `JON`; when a check is needed is set in
[Build and review](docs/decisions/WORKFLOW.md#build-and-review).

## Authoring and review

Claude builds most bounded, owner-assigned work; Codex builds when the owner
picks it for its model's strengths (owner, 2026-11-07). State the intended files,
checks and stopping point before editing. Do not infer permission for provider
dispatch, disclosure or new services.

No session approves its own work. A check is done by a different model in a fresh
session that sees only the Linear issue and the PR diff, so it has no prior
contribution ([CON-070](DECISIONS.md#CON-070)). It does not fix what it reviews.
Findings go on the PR as a review; a one-line verdict and link go on the Linear
check sub-issue; the owner accepts. Small or low-risk work may skip the check. A
passing test is not independent acceptance, and review findings are not
permission to merge or deploy. Detail:
[WORKFLOW.md](docs/decisions/WORKFLOW.md#build-and-review).

One designated integrator writes an integration surface at a time. Compare
expected HEAD and existing edits immediately before committing. Check semantic
overlap as well as Git conflicts. Keep unfinished work separate until its
dependencies and disposition are explicit.

## Checks and delivery

Use [CONTRIBUTING.md](CONTRIBUTING.md) and the
[development guide](docs/DEVELOPMENT.md) for portable setup and checks. Runtime
changes require `npm run check` and relevant tests; use `npm test` for changes
affecting multiple components. Decision-tooling changes require
`npm run decisions:generate`, `npm run decisions:check` and
`npm run decisions:test`. Documentation changes require source, link and diff
checks appropriate to their scope. Do not launch services without task authority.

Use focused commits and reviewable pull requests. Follow the pull-request
template's decision-impact field. State separately what is saved locally,
checked, committed, pushed, reviewed, merged and deployed, with exact revisions
and remaining limitations. Complete already-authorized commits after the
required checks; explain the precise next action when a commit remains pending.
Commit permission alone does not establish push, merge or deployment permission.

Concord's own technical records (audits, specifications, assessments, verification reports) live in this repository; Linear holds the task description and links to the pull request.
Research (owner decision, 2026-12-01): `research/` holds the reports, reviews and syntheses for Concord, and is public on GitHub. Paper texts, third-party code, pinned source inputs, credentials and private records stay out of Git.

## Public information

Give readers explanations and supporting repository material that are usable
without a private account. Keep credentials, access-bearing links, machine paths,
account routing, session identifiers and private coordination records outside
public project documentation. Preserve necessary originals privately and identify
sanitized derivatives honestly. Retain useful public historical evidence with its
date, scope and status. Never represent a redacted source as the unchanged original.

Private host and provider instructions are maintained with their private operating
records. They are not installation requirements for outside contributors. No
repository instruction grants permission to publish private material or override
the current owner's task constraints.

## No workaround for a pending install — owner instruction, 2026-12-06
When an approved install needs my action (e.g. a sudo password), wait for me. Never switch to another route (a different package, Docker, a bundled copy) because I haven't responded; ask first.
