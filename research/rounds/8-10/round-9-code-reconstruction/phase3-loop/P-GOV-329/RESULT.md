# P-GOV-329

> [Study index](../../../README.md) · [Corrections and limits](../../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. [Unit 329](../../../README.md#p-gov-329) · See the [final corrections](../../fix-2026-12-18/REPORT-2.md) before using an initial classification.

Isolated original functions via AST (Python syntax tree). Fixed plan, embedding and relevance responses. Word-count stand-in, caller supplies budget after prompt overhead. No server. No live models. Evidence in runs/attempt1.txt. Use patches/ORDER.txt, not the historical builder. Interpretations and reconstruction choices are (inference).

| id | status | evidence |
|---|---|---|
| 1 | fixed | New plan reaches thought. Check — test.py:16. |
| 2 | fixed | Bad evidence excluded. Check — test.py:18. |
| 3 | fixed | A completion error now stops the step before the safe fallback. No recovery added. This is a local failure policy (inference). Check — test.py:20–22. |
| 4 | blocked | Retired models, no real provider |
| 5 | fixed | Recent and 24h decay tested. Check — test.py:24. |
| 6 | fixed | Equal coefficients set. Constant relevance and importance cannot distinguish the old ranking. |
| 7 | fixed | Optional budget tested directly. No production caller supplies token_budget. |
| 8 | fixed | Documented local utils configuration absent. Added offline paths and blank credentials. |
| 9 | fixed | Invalid task durations passed validation and broke cleanup. Typed fallback preserves duration. runs/city2.log. |
| 10 | fixed | Generic kitchen fallback could select a nonexistent room. Restrict to available arenas. runs/city3.log. |
| 11 | fixed | Fork lacked movement directory. Create before writing the step. runs/city5.log. |

Original OpenAI completions and ada-002 service unavailable offline. Need compatible tokenizer and archived Python environment (numpy 1.25.2 lacks CPython 3.12 wheels).

## Reduced run (historical)

The real reverie.py interactive CLI ran run 1 and fin on the three-person base environment. See runs/city.log and step.json. No Django server needed for the included first observation. Simple fixed language answers exercise fallbacks and do not establish quality. Replaced an initial PID-based target after a name collision. Earlier checks isolated plan and retrieval. Retired APIs remain unavailable.

Tests — No released assertions in test.py or empty Django tests.py. Stubbed — generation and embeddings. Model responses, where present, were simulated. Reconstruction choices are (inference).

## Live-answer run

Codex gpt-6.3-astra, medium effort, answered 29 distinct prompts including retries under changed configurations.  See The execution trace and runs/live/answers.jsonl. Pending is append-only and all recorded prompts have answers. These are proxy outputs, with no historical model or behavioral replication.

One persona scheduled her cafe day hour by hour, decomposed a morning task and chose her apartment bed to sleep at midnight (runs/live/movement.json). This exercises planning on pp. 9–10. Embeddings remain simulated and social interaction was excluded.

| id | status | evidence |
|---|---|---|
| 12 | fixed | The interactive shell intercepted missing-answer exits and read EOF (0.log). Stop the replay process on a saved miss, then restart from the single-person fork. |
