# XVS — synthesis correction recheck

Status: complete. All three open VS flags are resolved. No finding is quarantined.

## Scope and method

Read the original open flags in `verify/VS.flags.jsonl`, their uniquely matching passages in `SYNTHESIS.v1.md`, the corrected passages and correction record in `SYNTHESIS.md`, and the relevant original claim records. Checked each objection against the source before assessing the correction. The flags file contains exactly one result for each open VS flag and no result for a verified entry. Original attachment fields are copied unchanged.

(inference) The objections concern missing citation mappings in otherwise source-supported assertions. Each correction adds the existing claim ID that directly supports the assertion; no assertion had to be removed. Searches of the corrected synthesis and an earlier/current diff found no retained occurrence of the same missing mappings elsewhere.

## Source sections sampled

- GOV-092: assigned PDF p. 6, section 5.2 and Theorem 11; EJR verification is coNP-complete, while efficient construction is left open in the supplied paper. Compared claims C18–C20.
- GOV-379: assigned PDF p. 20, Table 19; proportional and majoritarian bottom-quintile means are 3.11 and 2.80. Compared C11 and C21.
- GOV-357: assigned HTML section 5.1, with PDF p. 15 used to confirm citation location; Core and Long Memory mean longevity are 1,671.4 and 755.2 timesteps. Compared C15, C18 and C59.
- GOV-376: assigned HTML Governance subsection, with PDF p. 6 used to confirm citation location; group vote or leader decision controls removal. Compared C04 and C06–C08.

## Results by original flag

- VS-F01 — resolved: the representation paragraph now cites GOV-092-C19, p. 6 for EJR verification and GOV-379-C21, p. 20 for bottom-quintile satisfaction.
- VS-F02 — resolved: the TerraLingua comparison now also cites GOV-357-C15, p. 15 for the Core comparator.
- VS-F03 — resolved: the Megabike decision-rule cell now also cites GOV-376-C07, p. 6 for the removal procedure.

## Limits, failures and unexpected behavior

One combined terminal output for HTML excerpts was truncated. Bounded rereads recovered TerraLingua's relevant outcome paragraph and Megabike's full Governance paragraph; the source evidence used above was read without truncation. No required source section was unavailable. This recheck covers the three original open citation flags; it does not constitute a new full synthesis verification or reproduce the underlying experiments. No figures were needed to resolve these citation-mapping objections because the relevant numbers and procedures are explicitly stated in source prose or extracted tables.
