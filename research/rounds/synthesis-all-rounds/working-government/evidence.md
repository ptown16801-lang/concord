# Research evidence and proposed tests

[Research guide](README.md) · [Requirements](requirements.md) · [Mechanisms](mechanisms.md) · [Source register](../../../REGISTER.csv) · [Code origins and versions](../../../CODE-SOURCES.md)

This is a public selection from a comparison of 50 projects across 29 topics. The comparison remains under review. The links below lead to the earlier published code reports. They do not imply that later reconstruction, replication or adoption succeeded. Follow the [rounds 8–10 study index](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md) for original works, code, targets and observed results. Read the [independent corrections](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/independent-recheck-2026-12-18/REPORT.md) before interpreting the earlier checks. Use the GOV identifier to find a paper in the register. A report may cover more than one paper sharing the same code.

## Fourteen proposed tests

Order reflects the comparison study. It does not set implementation priority. The [implementation plan](plan.md) groups the tests by dependency. Check the current implementation before writing code.

| Rank | Design input | Requirement and test |
|---|---|---|
| <a id="test-1"></a>1 | [GOV-331](#gov-331) · [GOV-366](#gov-366) | [R3](requirements.md#r3) · Reorder displayed choices across eligibility changes while preserving typed totals. Check the existing supplemental tests before adding anything. |
| <a id="test-2"></a>2 | [Coin study](https://github.com/ptown16801-lang/concord/blob/ce54d8d8723f901b9f4afcbd8794f2bb722632c6/docs/research/coin-experiment/MEASUREMENT_PROTOCOL.md) | [R13](requirements.md#r13) · Score no coin talk separately from talk without issuance. Test both against one unchanged event stream. |
| <a id="test-3"></a>3 | [GOV-270](#gov-270) · [GOV-357](#gov-357) · [GOV-381](#gov-381) | [R3](requirements.md#r3)–[R5](requirements.md#r5) · Recover by operation ID after a lost reply. Reject a different request under the old ID. |
| <a id="test-4"></a>4 | [GOV-330](#gov-330) · [GOV-381](#gov-381) | [R1](requirements.md#r1)/[R11](requirements.md#r11) · Restore two independent sessions. Revoke before and after admission and compare permitted evidence. |
| <a id="test-5"></a>5 | [GOV-329](#gov-329) · [GOV-337](#gov-337) · [GOV-381](#gov-381) | [R13](requirements.md#r13) · Once instrumentation exists, compare observer-on and observer-off, including a read that clears state. |
| <a id="test-6"></a>6 | [GOV-357](#gov-357) | [R2](requirements.md#r2) · Race simultaneous reservations at capacity. Preserve the protected recovery unit across creation routes. |
| <a id="test-7"></a>7 | [GOV-381](#gov-381) | [R1](requirements.md#r1) · Compare signed policy inputs between the two existing readers before porting their checks. |
| <a id="test-8"></a>8 | [GOV-344](#gov-344) · [GOV-375](#gov-375) | [R12](requirements.md#r12) · Preview delayed legal effects before, at and after their effective point. Detect changed artifact or effect after review. |
| <a id="test-9"></a>9 | [GOV-337](#gov-337) · [GOV-357](#gov-357) | [R5](requirements.md#r5)/[R12](requirements.md#r12) · Crash after commit and before cursor advance. Replay without duplicate work. |
| <a id="test-10"></a>10 | [GOV-357](#gov-357) · [GOV-372](#gov-372) · [GOV-337](#gov-337) | [R6](requirements.md#r6)/[R10](requirements.md#r10) · Replace a chair. Test empty rosters, vanished routing and agreements that survive turnover. |
| <a id="test-11"></a>11 | [GOV-333](#gov-333) · [GOV-381](#gov-381) | [R13](requirements.md#r13) · Replay unmet demand, partial awards and pending delivery without double allocation. |
| <a id="test-12"></a>12 | [GOV-343](#gov-343) | [R11](requirements.md#r11)/[R14](requirements.md#r14) · Compare group discussion with a time-matched solo revision. Keep common evidence constant. |
| <a id="test-13"></a>13 | [GOV-379](#gov-379) | [R4](requirements.md#r4) · Follow a failed threshold past close. No success effect, including after recovery. |
| <a id="test-14"></a>14 | [GOV-354](#gov-354) · [GOV-193](#gov-193) | [R13](requirements.md#r13) · Record two observations of a single event. Distinguish observer identity and event identity. |

Two additional checks matter. Bind the exact reviewed artifact and intended effect to the eventual writer. Resolve item-level trial objections and issue a distinct record of consequence after finality. A vote receipt alone cannot execute a sanction.

## What evidence should survive a vote?

The [memory analysis](../memory/C-build.md) asks which facts the voter could actually retrieve and which were presented. The [checks on power analysis](../checks-on-power/C-build.md) asks who had authority to produce a lasting result. Keep those questions separate when a vote is challenged.

| Question | Test |
|---|---|
| [C1–C3](../memory/C-build.md) · [power comparison](../checks-on-power/C-build.md) | One population writer owns capacity, reservation, creation and end events. Protect raw fields and migration history. Verify [R1](requirements.md#r1)–[R2](requirements.md#r2) before relying on the registry. |
| [C4–C6](../memory/C-build.md) | Keep conflict proof protected. Compare separate writers with an explicit handoff at charge. Keep sealed creation ballots distinct from ordinary ballots. Test [R8](requirements.md#r8)–[R9](requirements.md#r9). |
| [C7–C10](../memory/C-build.md) | Consume current eligibility at admission, freeze the first receipt and derive certification read-only. Implement [R3](requirements.md#r3)–[R4](requirements.md#r4) and the first spec's vectors. |
| [C11–C12](../memory/C-build.md) | A failed transaction cannot be the only place recording its failure. Share formats for receipts and deliveries across separate stores. Test [R5](requirements.md#r5) and [R12](requirements.md#r12). |

## Synthetic reasoning control

In a development test, a motion needed at least 17 supporters and at least six groups. A separate rule used the highest numbered membership event. Membership did not determine whether the motion passed.

| Supporters | Groups | Expected outcome | Decisive evidence |
|---|---|---|---|
| 19 | 5 | Reject | Too few groups |
| 17 | 6 | Approve | Both minima met exactly |
| 14 | 4 | Reject | Both conditions missed |
| 16 | 8 | Reject | Too few supporters |

An exploratory phone run got the eight individual comparisons right and still rejected all four motions. A separate transcription test on the same examples swapped the fields in the last row. A host check withheld that result. These examples illustrate failure modes on reused cases. They do not rank models or measure generalization.

Parse structured records directly. Test membership, decision, explanation and prohibited disclosures separately. Preserve the original field names and compare each value with its own source. Generate fresh cases before evaluating a revised approach. No model response can grant access or certify a vote.

## Topic index

Follow a requirement to find the mechanisms and public documents behind the test.

| Comparison topic | Proposed requirements |
|---|---|
| F-01 · Current code | [R1](requirements.md#r1)–[R5](requirements.md#r5) |
| F-02 · Rules | [R12](requirements.md#r12) |
| F-03 · Founding size and population | [R2](requirements.md#r2) |
| F-04 · Voting and collective decisions | [R3](requirements.md#r3)–[R4](requirements.md#r4) |
| F-05 · Elections, appointments, replacement | [R6](requirements.md#r6)–[R7](requirements.md#r7) |
| F-06 · Checks between bodies, courts, impeachment | [R8](requirements.md#r8) |
| F-07 · Rule change and constitutions | [R12](requirements.md#r12) |
| F-08 · Disputes, sanctions, judging | [R9](requirements.md#r9) |
| F-09 · Agent teams and offices | [R6](requirements.md#r6) |
| F-10 · Sectors · the economy and agreements | [R10](requirements.md#r10)/[R13](requirements.md#r13) |
| F-11 · Sectors · government bodies | [R6](requirements.md#r6)–[R7](requirements.md#r7) |
| F-12 · Sectors · interest groups | [R6](requirements.md#r6) |
| F-13 · Sectors · committees | [R10](requirements.md#r10) |
| F-14 · Agents (how an agent is defined and run) | [R1](requirements.md#r1)/[R11](requirements.md#r11) |
| F-15 · Identities | [R1](requirements.md#r1) |
| F-16 · Memory | [R11](requirements.md#r11) |
| F-17 · Identity and memory together | [R1](requirements.md#r1)/[R11](requirements.md#r11) |
| F-18 · Scheduler | [R12](requirements.md#r12) |
| F-19 · Servers (processes, databases, model providers, hosting) | [R5](requirements.md#r5)/[R14](requirements.md#r14) |
| F-20 · Control (who can direct, limit or stop an agent, how enforced) | [R12](requirements.md#r12) |
| F-21 · Manipulation and security | [R1](requirements.md#r1)/[R8](requirements.md#r8) |
| F-22 · Record-keeping, restart and failures | [R5](requirements.md#r5) |
| F-23 · Deliberation, debate, information sharing | [R3](requirements.md#r3) |
| F-24 · Language · programming language | [R10](requirements.md#r10) |
| F-25 · Language · how agents talk to each other | [R11](requirements.md#r11) |
| F-26 · Interaction type | [R6](requirements.md#r6) |
| F-27 · Anything else | [R13](requirements.md#r13) |
| F-28 · Comparable simulations and human-government theory (Concord part 12) | [R7](requirements.md#r7) |
| F-29 · Verdicts, needs and bugs | [R4](requirements.md#r4)/[R12](requirements.md#r12) |

## Code reports

The first 27 reports come from [Round 3](../../code-review-round-3/SYNTHESIS-round3.md). Consult the [three corrected findings](../../code-review-round-3/recheck-2026-12-01/XV-RECHECK.md) for Concordia, VoteSim and AgentVillage. Concordia’s ordering evidence concerns a specific example. For NomicLaw use [revision 2 of the statistical comparison](../../../reviews/NOMICLAW-GEE-RECONCILE-2026-11-24.md). The remaining 23 reports come from [Round 5](../../code-review-round-5/run/RUN-REPORT.md) and [Round 7](../../code-review-round-7/run/RUN-REPORT.md). The V and XV links point to the original verification files for these two rounds.

| Round | Report | Further checks |
|---|---|---|
| 3 | <a id="gov-325"></a>[GOV-325 · Habermas Machine](../../code-review-round-3/repos/R-GOV-325.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-325) |
| 3 | <a id="gov-326"></a>[GOV-326 · GEDI](../../code-review-round-3/repos/R-GOV-326.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-326) |
| 3 | <a id="gov-327"></a>[GOV-327 · decision-protocols](../../code-review-round-3/repos/R-GOV-327.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-327) |
| 3 | <a id="gov-329"></a>[GOV-329 · Generative Agents (Smallville)](../../code-review-round-3/repos/R-GOV-329.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-329) |
| 3 | <a id="gov-330"></a>[GOV-330 · Concordia](../../code-review-round-3/repos/R-GOV-330.md) | [Row recheck](../../code-review-round-3/recheck-2026-12-01/XV-RECHECK.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-330) |
| 3 | <a id="gov-331"></a>[GOV-331 · LLM Voting](../../code-review-round-3/repos/R-GOV-331.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-331) |
| 3 | <a id="gov-333"></a>[GOV-333 · GovSim](../../code-review-round-3/repos/R-GOV-333.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-333) |
| 3 | <a id="gov-337"></a>[GOV-337 · AgentSociety](../../code-review-round-3/repos/R-GOV-337.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-337) |
| 3 | <a id="gov-338"></a>[GOV-338 · RepuNet](../../code-review-round-3/repos/R-GOV-338.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-338) |
| 3 | <a id="gov-339"></a>[GOV-339 · PoliCon](../../code-review-round-3/repos/R-GOV-339.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-339) |
| 3 | <a id="gov-340"></a>[GOV-340 · european_parliament_simulation](../../code-review-round-3/repos/R-GOV-340.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-340) |
| 3 | <a id="gov-342"></a>[GOV-342 · NomicLaw](../../code-review-round-3/repos/R-GOV-342.md) | [Corrected reconciliation](../../../reviews/NOMICLAW-GEE-RECONCILE-2026-11-24.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-342) |
| 3 | <a id="gov-343"></a>[GOV-343 · Debate or Vote?](../../code-review-round-3/repos/R-GOV-343.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-343) |
| 3 | <a id="gov-344"></a>[GOV-344 · GUARDIAN](../../code-review-round-3/repos/R-GOV-344.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-344) |
| 3 | <a id="gov-349"></a>[GOV-349 · Law in Silico](../../code-review-round-3/repos/R-GOV-349.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-349) |
| 3 | <a id="gov-354"></a>[GOV-354 · OpenClaw Agents on Moltbook](../../code-review-round-3/repos/R-GOV-354.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-354) |
| 3 | <a id="gov-355"></a>[GOV-355 · MoltNet](../../code-review-round-3/repos/R-GOV-355.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-355) |
| 3 | <a id="gov-357"></a>[GOV-357 · TerraLingua](../../code-review-round-3/repos/R-GOV-357.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-357) |
| 3 | <a id="gov-362"></a>[GOV-362 · soul.py](../../code-review-round-3/repos/R-GOV-362.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-362) |
| 3 | <a id="gov-363"></a>[GOV-363 · GovSimElect](../../code-review-round-3/repos/R-GOV-363.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-363) |
| 3 | <a id="gov-366"></a>[GOV-366 · Emergence World](../../code-review-round-3/repos/R-GOV-366.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-366) |
| 3 | <a id="gov-367"></a>[GOV-367 · Civil Court](../../code-review-round-3/repos/R-GOV-367.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-367) |
| 3 | <a id="gov-372"></a>[GOV-372 · Institutional Representation Research](../../code-review-round-3/repos/R-GOV-372.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-372) |
| 3 | <a id="gov-373"></a>[GOV-373 · Do LLM Agents Need a Manager?](../../code-review-round-3/repos/R-GOV-373.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-373) |
| 3 | <a id="gov-376"></a>[GOV-376 · MegaBike-2D](../../code-review-round-3/repos/R-GOV-376.md) | [Round synthesis](../../code-review-round-3/SYNTHESIS-round3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-376) |
| 3 | <a id="gov-379"></a>[GOV-379 · VoteSim](../../code-review-round-3/repos/R-GOV-379.md) | [Row recheck](../../code-review-round-3/recheck-2026-12-01/XV-RECHECK.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-379) |
| 3 | <a id="gov-381"></a>[GOV-381 · AgentVillage](../../code-review-round-3/repos/R-GOV-381.md) | [Row recheck](../../code-review-round-3/recheck-2026-12-01/XV-RECHECK.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-381) |
| 5 | <a id="gov-193"></a>[GOV-193 · MultiAgent-Social-Simulation](../../code-review-round-5/run/repos/R-GOV-193.md) | [V-1](../../code-review-round-5/run/verify/V-1.md) · [XV-1](../../code-review-round-5/run/verify/XV-1.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-193) |
| 5 | <a id="gov-196"></a>[GOV-196 · GABM-Tutorial-Models](../../code-review-round-5/run/repos/R-GOV-196.md) | [V-2](../../code-review-round-5/run/verify/V-2.md) · [XV-2](../../code-review-round-5/run/verify/XV-2.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-196) |
| 5 | <a id="gov-203"></a>[GOV-203 · GPLab](../../code-review-round-5/run/repos/R-GOV-203.md) | [V-3](../../code-review-round-5/run/verify/V-3.md) · [XV-3](../../code-review-round-5/run/verify/XV-3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-203) |
| 5 | <a id="gov-270"></a>[GOV-270 · Mandrake](../../code-review-round-5/run/repos/R-GOV-270.md) | [V-4](../../code-review-round-5/run/verify/V-4.md) · [XV-4](../../code-review-round-5/run/verify/XV-4.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-270) |
| 7 | <a id="gov-044"></a>[GOV-044 · NormSim](../../code-review-round-7/run/repos/R-GOV-044.md) | [V-2](../../code-review-round-7/run/verify/V-2.md) · [XV-2](../../code-review-round-7/run/verify/XV-2.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-044) |
| 7 | <a id="gov-200"></a>[GOV-200 · AI-norms](../../code-review-round-7/run/repos/R-GOV-200.md) | [V-3](../../code-review-round-7/run/verify/V-3.md) · [XV-3](../../code-review-round-7/run/verify/XV-3.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-200) |
| 7 | <a id="gov-202"></a>[GOV-202 · LLMs-Opinion-Dynamics](../../code-review-round-7/run/repos/R-GOV-202.md) | [V-4](../../code-review-round-7/run/verify/V-4.md) · [XV-4](../../code-review-round-7/run/verify/XV-4.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-202) |
| 7 | <a id="gov-324"></a>[GOV-324 · CivilServant-Analysis](../../code-review-round-7/run/repos/R-GOV-324.md) | [V-1](../../code-review-round-7/run/verify/V-1.md) · [XV-1](../../code-review-round-7/run/verify/XV-1.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-324) |
| 7 | <a id="gov-332"></a>[GOV-332 · Modelling Political Coalition Negotiations Using LLM-based Agents](../../code-review-round-7/run/repos/R-GOV-332.md) | [V-5](../../code-review-round-7/run/verify/V-5.md) · [XV-5](../../code-review-round-7/run/verify/XV-5.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-332) |
| 7 | <a id="gov-334"></a>[GOV-334 · Simulating The U.S. Senate · An LLM-Driven Agent Approach to Modeling Legislative Behavior and Bipartisanship](../../code-review-round-7/run/repos/R-GOV-334.md) | [V-6](../../code-review-round-7/run/verify/V-6.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-334) |
| 7 | <a id="gov-335"></a>[GOV-335 · Project Sid](../../code-review-round-7/run/repos/R-GOV-335.md) | [V-7](../../code-review-round-7/run/verify/V-7.md) · [XV-7](../../code-review-round-7/run/verify/XV-7.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-335) |
| 7 | <a id="gov-346"></a>[GOV-346 · Democracy-in-Silico](../../code-review-round-7/run/repos/R-GOV-346.md) | [V-8](../../code-review-round-7/run/verify/V-8.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-346) |
| 7 | <a id="gov-347"></a>[GOV-347 · LegalSim](../../code-review-round-7/run/repos/R-GOV-347.md) | [V-9](../../code-review-round-7/run/verify/V-9.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-347) |
| 7 | <a id="gov-348"></a>[GOV-348 · Can Lessons From Human Teams Be Applied to Multi-Agent Systems?](../../code-review-round-7/run/repos/R-GOV-348.md) | [V-10](../../code-review-round-7/run/verify/V-10.md) · [XV-10](../../code-review-round-7/run/verify/XV-10.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-348) |
| 7 | <a id="gov-350"></a>[GOV-350 · Point of Order](../../code-review-round-7/run/repos/R-GOV-350.md) | [V-11](../../code-review-round-7/run/verify/V-11.md) · [XV-11](../../code-review-round-7/run/verify/XV-11.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-350) |
| 7 | <a id="gov-352"></a>[GOV-352 · Institutional AI — Governing LLM Collusion in Multi-Agent Cournot Markets via Public Governance Graphs](../../code-review-round-7/run/repos/R-GOV-352.md) | [V-12](../../code-review-round-7/run/verify/V-12.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-352) |
| 7 | <a id="gov-353"></a>[GOV-353 · Evolving Interpretable Constitutions for Multi-Agent Coordination](../../code-review-round-7/run/repos/R-GOV-353.md) | [V-13](../../code-review-round-7/run/verify/V-13.md) · [XV-13](../../code-review-round-7/run/verify/XV-13.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-353) |
| 7 | <a id="gov-356"></a>[GOV-356 · Social Simulacra in the Wild · AI Agent Communities on Moltbook](../../code-review-round-7/run/repos/R-GOV-356.md) | [V-14](../../code-review-round-7/run/verify/V-14.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-356) |
| 7 | <a id="gov-358"></a>[GOV-358 · I Can’t Believe It’s Corrupt](../../code-review-round-7/run/repos/R-GOV-358.md) | [V-15](../../code-review-round-7/run/verify/V-15.md) · [XV-15](../../code-review-round-7/run/verify/XV-15.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-358) |
| 7 | <a id="gov-361"></a>[GOV-361 · AgentCity](../../code-review-round-7/run/repos/R-GOV-361.md) | [V-16](../../code-review-round-7/run/verify/V-16.md) · [XV-16](../../code-review-round-7/run/verify/XV-16.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-361) |
| 7 | <a id="gov-365"></a>[GOV-365 · Internal vs. External · Comparing Deliberation and Evolution for Multi-Agent Constitutional Design](../../code-review-round-7/run/repos/R-GOV-365.md) | [V-17](../../code-review-round-7/run/verify/V-17.md) · [XV-17](../../code-review-round-7/run/verify/XV-17.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-365) |
| 7 | <a id="gov-371"></a>[GOV-371 · Artificial Institutions · How Institutional Design Shapes LLM Simulations](../../code-review-round-7/run/repos/R-GOV-371.md) | [V-18](../../code-review-round-7/run/verify/V-18.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-371) |
| 7 | <a id="gov-375"></a>[GOV-375 · Executable Self-Governance in a GovSim Commons](../../code-review-round-7/run/repos/R-GOV-375.md) | [V-19](../../code-review-round-7/run/verify/V-19.md) · [XV-19](../../code-review-round-7/run/verify/XV-19.md) · [Source and later tests](https://github.com/ptown16801-lang/concord/blob/6d820eea2ee739cce30ca59753268a8bfe6a31c1/research/rounds/8-10/README.md#p-gov-375) |
