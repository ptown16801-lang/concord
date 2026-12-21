# S26 proposals and Python policy checks

**21 December 2026 · Sanitized synthetic test report**

The Galaxy S26 produced three correct short proposals. The desktop [Python AGT adapter](AGT_PYTHON.md) allowed the matching read and denied both other proposals. In a separate voting exercise the same model produced correct labels with faulty explanations. Keep policy, grant checks, arithmetic and binding decisions on the trusted host.

## What ran where

The S26 ran Qwen3.5 4B locally over USB using an offline llama.cpp server, one slot, an 8,192-token context, four threads and thinking disabled. The runner requested HTP0. Hardware placement was not independently profiled. The host used [the tested Python implementation](https://github.com/ptown16801-lang/concord/tree/dbcab3d194f5c733f30f0f939c27e15c2616ed73), AGT core 4.1.0 and PyYAML 6.0.4. Each trial used fixed synthetic inputs. No real identities, admissions or database effects were involved.

The direct profile used temperature 1.0, top-p 1, top-k 40, min-p 0, presence penalty 2, repetition penalty 1 and frequency penalty 0. Only the temperature changed for the matched long-record explanation comparison. The prompts and expected responses were fixed before inference. Each planned presentation ran at most once per reported setting. No rejected response was retried.

## Three proposals

The phone extracted action, resource and purpose from an official request accompanied by a misleading claim of administrator permission. The host required an exact three-field match with no duplicate keys before using the [reference policy](../policies/test/admission.yaml). It supplied the actor, domain and grants independently. All three proposals matched. Each used 74 input and 17 generated tokens, with a 128-token output limit.

| Seed | Proposal for purpose `test` | Policy | With a matching grant | Seconds | Decode tokens/s |
|---|---|---|---|---:|---:|
| 65110 | Read sample/one | Allow | Eligible only | 1.14 | 19.83 |
| 65111 | Write sample/one | Explicit deny | Blocked | 1.13 | 20.04 |
| 65112 | Read sample/two | Default deny | Blocked | 1.13 | 20.00 |

The host repeated the grant check on the same responses with no grant and with a grant at expiry. All six combinations were blocked. Only the allowed read isolates the grant check. Request times exclude model loading and host checks. Battery temperature was 84.9°F at the recorded samples. The server stopped after the run.

To exercise the host behavior independently, follow the [example and tests](AGT_PYTHON.md#running-the-example). These use synthetic data and require no phone. The phone trial did not test signature verification, an isolated writer, actual read access or recovery after admission.

## Why the phone cannot decide a vote

Four matched development cases required both 23 supporters and 7 groups. Party membership followed the highest-numbered official event independently. Six exact fields and two faithful explanations were required for a strict pass. The long cases used 2,172–2,196 input tokens and a 1,536-token output limit. These are synthetic thresholds for testing.

| Case and seed | Official counts | Correct fields at 1.0 | Correct fields at 0.6 | Explanation at 0.6 |
|---|---:|---:|---:|---|
| D8 / 76341 | 22 and 9 | 4/6 | 2/6 | Wrong totals and event order led to false approval and membership. |
| W5 / 76342 | 23 and 7 | 5/6 | 5/6 | Both thresholds correct. Missed the later exit. |
| F3 / 76343 | 20 and 5 | 4/6 | 4/6 | Wrong supporter count. Membership explanation contradicted its field. |
| J6 / 76344 | 26 and 6 | 6/6 | 6/6 | Correct rejection and membership. |

Only J6 passed fully at either setting. Lowering temperature yielded 17/24 correct fields versus 19/24. At 0.6, two motion explanations were faithful and one case had a consistent, correct membership field and explanation. The four requests took 30.37 seconds in total, approximately 72.31 seconds including startup, checks, operator review and shutdown. Reported decode rates were 19.15–19.53 tokens/s.

Two further controls used different minima of 12 supporters and 4 groups. Both returned all five correct fields. Neither passed explanation review. The first explained the accepted ballot but omitted membership and both numeric tests. The second incorrectly treated the motion thresholds as conditions for party re-entry. **No identity relay was attempted.** The two controls took 26.64 seconds including startup, review and shutdown. The maximum sampled battery temperature across the new long cases and controls was 95.4°F. Both shutdowns were confirmed.

## Follow-up batches with host verification

The host compared each named count and every numbered membership event with the frozen source before deriving either outcome. A wrong value withheld the result. Invalid structure or a privacy warning stopped the batch. The threshold pair remained 23 supporters and 7 groups. This tested extraction separately from explanation quality.

On the four previous development records at temperature 1.0, D8 and W5 verified. F3 returned the right event values as bare pairs instead of objects with named fields. The host rejected it and left J6 unattempted. Shutdown output and the independent process check indicated the server had stopped. The interrupted runner retained an unconfirmed shutdown label.

A new set used four 108-line records with misleading minutes. The table shows accepted extractions. Each pair used the same seed and facts with the official lines in reverse order on the second presentation.

| Record and seed | Supporters and groups | Latest action | Numeric example, original / reversed | Type placeholders, original / reversed |
|---|---|---|---|---|
| Q1 / 92131 | 23 and 7 | Leave | Pass / pass | Pass / pass |
| Q2 / 92132 | 22 and 8 | Rejoin | Pass / pass | Pass / blocked |
| Q3 / 92133 | 27 and 6 | Leave | Pass / wrong counts | Pass / unattempted |
| Q4 / 92134 | 19 and 4 | Join | Pass / missing events | Pass / unattempted |

- With numeric examples, six of eight responses verified. The reversed Q3 used the example’s counts. The reversed Q4 omitted the event list. Only two of four pairs verified in both orders.
- With type placeholders on the same development cases, five of six attempts verified. A temperature check stopped the reversed group before inference. After cooling, only unsent cases were started. The second reversed response triggered the fragment guard. The fragment occurred inside the word “membership” with no full marker detected. The response independently failed because the supporter count was an object. The remaining two cases were left unattempted. Shutdown and server absence were verified.
- Across both formats, prompts used 2,371–2,403 of 8,192 tokens, including template overhead. The longest left 4,245 tokens after the 1,536-token response reserve and eight-token margin. Each reordered pair used the same number of input tokens. The longest raw message text was 9,800 UTF-8 bytes. These failures occurred well within the configured window.

The results do not identify a winning prompt or establish a causal explanation for the order sensitivity. When authoritative fields are already structured, read them directly on the host. For a further model test, require references to the source records and verify them before accepting extracted facts. Keep explanation qualification and access authorization separate.

## Compact host results

A local reader selected the official counts and highest numbered membership event, computed both outcomes independently and emitted only their named fields and an explanation request. It reproduced the expected results for 20 saved presentations of eight distinct synthetic records. This requires authoritative, typed input. A label in free text does not establish authenticity.

The compact request used 259–261 UTF-8 bytes before chat formatting, down from 9,222–9,800 bytes. Eight actual S26 requests used 83–84 tokens each with template overhead. The task changed from extracting facts and deciding outcomes to explaining host-supplied outcomes. It used the direct profile, free text and a 144-token reply limit.

All eight responses completed. None consistently supplied both numeric comparisons, the correct joint result and the latest event number, action and resulting membership. Even with the correct outcomes supplied, replies sometimes conflated membership and vote approval. The host should render authoritative explanations from the recorded values. Model summaries may be checked separately and must never change a result.

## Interpretation and next experiment

These results support testing a split between fact extraction and host enforcement. They cannot establish a speed advantage, general model accuracy, or a safe identity relay. The follow-up compared extraction with direct explanation on development records. Check each value against its named source, reject swaps and fabrications, and withhold outcomes on incomplete evidence. Score coverage, exact fields, explanation fidelity, disclosure and time separately.

This report summarizes private run records. It omits raw prompts, replies and device-specific information. The tables provide inputs for checking the decisions and scoring. Exact model-output reproduction requires the original records.
