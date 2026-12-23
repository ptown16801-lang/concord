# P-GOV-376: A Simulation Testbed for Self-Governing Human-Machine Institutions

> [Study index](../../README.md) · [376 sources](../../README.md#p-gov-376) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Papers: GOV-376 — [source record](../../README.md#p-gov-376) (historical locator `ARXIV-2610.36989__A_Simulation_Testbed_for_Self-Governing_Human-Machine_Institutions.pdf`). Code: [code record](../../README.md#p-gov-376) (historical locator `MegaBike-2D-zenodo`) (REGISTER-FILES.csv revision `Release_V1`). Kind: repository. Paths below are relative to that code root. Notebook lines refer to raw JSON.

ZIP archive comment records revision `13b0bf0a187f08936a848b2c029aa8bd584e7ddb`.

## What the paper says the code does
Pages 1,6–7 describe forty sessions with language-model riders choosing regimes, rules and eliminations. Page 10 reports no amendments. All paths below are inside MegaBike-2D-Release_V1.zip!/CBerger1997-MegaBike-2D-13b0bf0/.

## Gaps
Proposals are reconstruction choices (inference). No evidence of deliberate withholding identified in the cited material.

| id | gap | paper says (location) | code shows (path:line) | kind | likely cause | proposed smallest patch | confidence |
|---|---|---|---|---|---|---|---|
| 376-1 | Bike pot | One point per box pp.6,17 | Assets/Scenes/SampleScene.unity:44841 links Assets/Prefabs/Loot Box.prefab.meta:2. Assets/Prefabs/Loot Box.prefab:155 sets 2, Assets/Scripts/Loot/CollectibleBox.cs:80–83 passes matchingColourPoints to Assets/Scripts/Core/GameController.Setup.cs:206 AddToBikePot | bug | oversight (inference) | Use independent bike award of one while preserving rider awards. | high |
| 376-2 | Forced elimination | Strike forces removal p.6 | Assets/Scripts/Deliberation/RoundEndController.cs:248–251 disables Nobody yet Assets/Scripts/Deliberation/RoundEndController.Flow.cs:307,486 permits no votes or failed choice to retain all | bug | oversight (inference) | Block phase completion until a valid removal, mark unresolved session on timeout. | high |
| 376-3 | Visibility scope | Every rider score p.6 | Assets/Scripts/Deliberation/RoundEndController.Turns.cs:21–45 filters activeBikeIndex, Assets/Scripts/Deliberation/RoundEndController.Prompts.cs:481,495 iterates randomisedIndex | other | cannot tell (inference) | Specify whether bike or arena is intended, include all bikes for literal global visibility. | medium |
| 376-4 | Leader resignation | Permitted options p.6 | Assets/Scripts/Deliberation/RoundEndController.Prompts.cs:106–127,431 offers StepDown but Assets/Scripts/Deliberation/RoundEndController.cs:236–244 excludes leader decision from option phases. Assets/Scripts/Deliberation/RoundEndController.Turns.cs:489–514 retries before recognizing resignation | bug | oversight (inference) | Include StepDown in leader list and recognize before rider lookup. | high |
| 376-5 | Fallback attribution | Logged actions and reasons pp.1,6 | Assets/Scripts/Deliberation/RoundEndController.Turns.cs:507–527 logs substituted target with generated dialogue | bug | oversight (inference) | Separate requested, fallback and applied choice with explicit status. | high |
| 376-6 | Case variants | Collective rule choices p.6 | Assets/Scripts/Deliberation/RoundEndController.Choices.cs:99,105,157 validates ignoring case but uses clean text keys in Assets/Scripts/Deliberation/RoundEndController.cs:201–202 ordinary dictionaries | bug | oversight (inference) | Canonicalize labels before tally. | high |
| 376-7 | Admission state | Leanings available p.6 | Assets/Scripts/Deliberation/RoundEndController.Flow.cs:689–691 calls ResetTallies, Assets/Scripts/Deliberation/RoundEndController.Turns.cs:95–96 zeros counts before Assets/Scripts/Deliberation/RoundEndController.Prompts.cs:300 presents them | bug | oversight (inference) | Snapshot leanings before reset. | high |
| 376-8 | Duplicate request | Turn with stated reason p.6 | Assets/Scripts/Deliberation/RoundEndController.Turns.cs:422–435 asks twice for joining rider and records second offer | bug | oversight (inference) | Use first parsed response, retry only on invalid data. | high |
| 376-9 | Shutdown | Action logs p.1 | Assets/Scripts/Deliberation/RoundEndController.Turns.cs:603–615 returns null on quit, lines 500–527 can reach fallback after await | bug | oversight (inference) | Check cancellation after each await before recording or applying. | medium |
| 376-10 | Amendment measurement | No rule changes p.10 | Assets/Scripts/Deliberation/RoundEndController.Flow.cs:223–226 sends continuing leader to RunLeaderSetsRules even without Assets/Scripts/Deliberation/RoundEndController.Rules.cs:267 reopening vote | undocumented step | cannot tell (inference) | Compare actual rule values across rounds under both regimes before counting changes. | high |
| 376-11 | Study inputs | Local Qwen and forty sessions pp.1,6,17 | Assets/Scenes/SampleScene.unity:55002 references Qwen3.5-4B-Q4_K_M.gguf absent from ZIP. No session export identified | missing file or data | cannot tell (inference) | Obtain exact weights, seeds, condition manifest and raw logs before comparison. | high |

## What running it would need
C# in Unity 6000.3.17f1 (ProjectSettings/ProjectVersion.txt:1), Unity registry packages in Packages/manifest.json including 2D, Input System, Newtonsoft JSON and Universal RP. Bundled Assets/LLMUnity and local GGUF model above, no hosted model key indicated. One normal call per AI turn plus retries and applicant duplication, total depends on session length. Replace machine-specific output path at Assets/Scenes/SampleScene.unity:28218 with isolated destination.

## What could run offline without model calls
In an approved Unity fixture bypass AI initialization and drive AwardBox plus deterministic vote counts with fixed choices. Test forced empty tally and case normalization. The paper sessions themselves require model inference. (inference)

## Can it be made to work the way the paper describes?
Partly. Direct rule errors can be repaired. Session-level statistics require unshipped model and run provenance. (inference)

## What I did not check
Static review only. No execution, downloads or verification of historical outputs. Did not inspect native libraries, playback, all prefab overrides or full telemetry records. PDF embedded-font warning did not prevent reading the passages cited.

## Earlier project work used

Round 2 reading note GOV-376. Note line 39 describes deposited tables and analysis scripts. PDF pp.12,19 identifies Zenodo record 23661081. This does not establish that the held Unity ZIP contains those analysis materials. Request the session and analysis files from that record after separate approval, subject to verifying the record contents.

For gap 376-11, Assets/Scripts/Data/SessionLogger.cs:6–11 says four CSVs, but lines 85–105 initialize five, including movement. Check all five before trying to reproduce Tables or figures (inference). The memory B synthesis line 111 highlights failure accounting. The logger does not establish that the forty original sessions were captured.

The coordinator’s messages 13–17 define the comparison scope. Concord DECISIONS.md:926–938 distinguishes research from implementation evidence. Concord-specific proposals were excluded from the paper gap count (inference).

Reading notes — `rounds/reading-round-2/notes/GOV-376.md`. [Unit source lines](../work/earlier-sources.md#p-gov-376) cover the matching facets and corrections. Source key for the indexed passages below.

D1 — 2497–2545 · D2 — 41,47,77,89,115,166 · D3 — 18,30,36,44,48,58 · D4 — 31,39 · D6 — 17,23,37,53 · D9 — 22,54 · D10 — 29,65,71,79,83,100,115 · D11 — 41,50,66,88–89,131 · D12 — 71 · D13 — 23,32,34,40,55–57 · D15 — 50,149 · D16 — 71,79,111 · D17 — 35,61,83 · D48 — 380,390,396 · D49 — 59,152,182,211,231

Scope check against the coordinator’s messages 13–17 (D51) and D52:926–938,1197–1207. Concord design proposals and adoption decisions did not add requirements to this reconstruction.
