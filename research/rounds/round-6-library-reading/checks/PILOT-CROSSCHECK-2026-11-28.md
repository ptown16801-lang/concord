# Round 6 pilot cross-check — Fable check against Codex V-1 (2026-11-28)

Compares an independent Claude (Fable) check of the three pilot notes with Codex's `run/verify/V-1.md` (gpt-6.2-astra, the readers' model). For each one-sided finding I opened the cited passage in the prepared text (`text/GOV-040.txt`, `text/GOV-324.txt`) and the note line. Page images were not viewed.

## Counts

| Work | Checker | Claims | Confirmed | Wrong | Unsupported | Overstated | Wrong page | Omissions | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| GOV-040 | Fable | 57 | 56 | 0 | 0 | 1 | 0 | 2 | needs correction |
| GOV-040 | V-1 | 57 | 53 | 0 | 1 | 3 | 0 | 3 | — |
| GOV-156 | Fable | 27 | 27 | 0 | 0 | 0 | 0 | 0 | verified |
| GOV-156 | V-1 | 27 | 27 | 0 | 0 | 0 | 0 | 0 | — |
| GOV-324 | Fable | 42 | 42 | 0 | 0 | 0 | 0 | 0 | verified |
| GOV-324 | V-1 | 42 | 39 | 0 | 1 | 2 | 0 | 3 | — |


## GOV-040

**Both found**
- §6.4: agents that only adapt to each other cannot achieve any of the listed advantages; C51 softens this to "helps explain". Source confirms.

**Only Fable found**
- C32 (§4.8), overstated: **agree, minor.** The source says only that the pupil writes names on the blackboard and so becomes responsible. "Visible record for the group" is the reader's unlabelled gloss. V-1 confirmed it.
- Endnote 1 omission: **agree, material.** The endnote says "agents" means both artificial agents and natural real-world systems. The note omits it; it conditions every (agent) finding.
- §6.1 half of the second omission (monitoring needs a more complex agent design than is usually built): **agree.** V-1 caught the §6.4 half only.

**Only V-1 found**
- C11 (equity needs prior compliance): **disputed.** §4.8 itself opens "x has complied with the norms", and §4.9 speaks of costs "she has sustained".
- C17 (efficacy ratio as a judging procedure): **disputed.** §3.11 defines efficacy "more precisely" as the ratio of violation to fulfilment; the note is close to that.
- C13 ("acquire" a goal): **agree in part, minor.** §5.2 says x wants the target to *have* a normative goal; "acquire" is slightly stronger.
- C29 ("goals or values"): **agree.** §3.12 says "intentions and values"; §4.9 distinguishes goals from intentions.
- §1.6 omission: **agree.** The authors say a co-evolutionary process "seems more plausible"; C15 says only that the direction is left open.
- §2.5/§5.3 omission: **agree.** The source says influence motives and requirements are a subset of those for control; the note has no such line.

## GOV-156

Both: 27 of 27 confirmed, no omissions, no code or data problems.

## GOV-324

**Both found**
- Four GitHub link fields give the repository root, not the printed address. Fable: not material; V-1: "problem".

**Only Fable found**
- OSF preregistration filed as "own data": **agree, not material.** It is a study plan.
- "cited code: no link" line for Reddit's spam removal and the moderation bot: **agree, not material.** The source only mentions them (p. 3).

**Only V-1 found**
- C03 ("all readers ... see the same message"): **agree.** p. 2 says everyone who "read and commented" was shown it; p. 3 says viewers who did not contribute could not be observed.
- C20 (moderators reconsider "together"): **agree, minor.** p. 3 says only "sometimes after deliberation".
- C33 (consultation before board approval): **agree, not material.** p. 4 gives no order.
- p. 3 omission: **agree, material.** The participation outcome is newcomers' *first* comments per discussion; the note says commenting in general.
- pp. 3–4 omission (unadjusted P values 0.0002, 0.0364, 0.0370, 0.1134 and two standard errors): **agree they are in Table 2 and not in the note.** Inference: useful, not essential.
- p. 4 omission (2,200 assignments against 2,190 + 24 + 24 excluded): **agree the numbers are as stated;** that they need reconciling is V-1's own labelled inference.

## Did V-1 miss anything material?

Fable found five things V-1 did not and that I confirmed. One is clearly material (GOV-040 endnote 1). One is half a material omission (§6.1). Three are minor.

The other way, V-1 found ten real problems Fable did not, at least three material in my reading (first-comments outcome, the subset limit, readers versus commenters). Two V-1 findings are disputed (C11, C17): it sometimes flags wording the source supports.

## Is the same-model verifier adequate?

On this pilot, yes as the main check: it was the stricter, and Fable called GOV-324 "verified" despite real problems. It is not complete: it passed over an endnote definition that changes how the (agent) tags read.

Inference: the checks catch different things, so Fable adds value, but three notes are too few to show it must cover every note. A narrower fix is telling the verifier to check endnotes and definitions of key terms.

## Verdict for the owner

1. V-1 did not miss more than Fable; it found ten confirmed problems Fable missed, against five the other way (one material: GOV-040 endnote 1).
2. The same-model verifier looks adequate as the main check, but two of its findings are disputed and its findings need a second look before notes are changed.
3. Keep the Fable check as an independent sample; the pilot does not by itself justify widening it to all notes (inference from three notes) — owner to decide.
