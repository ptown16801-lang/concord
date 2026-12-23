# P-GOV-372 — Why fragmented parliaments stop passing legislation: Opposition discipline and representation across four democratic institutions

> [Study index](../../README.md) · [372 sources](../../README.md#p-gov-372) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-372) (historical locator `ARXIV-2608.24554__Why_fragmented_parliaments_stop_passing_legislation.pdf`). Locations give PDF page and 1-based lines of `pdftotext "PAPER" -` (count newlines, retain blank lines).

Code [code record](../../README.md#p-gov-372) (historical locator `institutional-representation-abm`), revision `8f1e087e3e78` per `rounds/round-9-code-reconstruction/units/P-GOV-372.md`. Compare `original/` and `patched/` under `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-372`. Gap IDs follow its `RESULT.md`.

## Targets

P = parliamentary, F = premier-presidential, R = president-parliamentary, U = republican. Tables 1–4 have separate IDs even where the experiments share a full-model value. Other repeated summaries use the most precise statement.

| ID | What | Paper value | Location | Kind | Match rule (inference) |
|---|---|---|---|---|---|
| T1 | Fragmented obstruction P | 0.0005 | 6 Table 1 L284 | statistic over random runs | [0,.0012] L258 |
| T2 | Fragmented obstruction F | 0.013 | 6 Table 1 L285 | statistic over random runs | Rate |
| T3 | Fragmented obstruction R | 0.086 | 6 Table 1 L286 | statistic over random runs | Rate |
| T4 | Fragmented obstruction U | 0.448 | 6 Table 1 L287 | statistic over random runs | [.436,.460] L265 |
| T5 | Fragmented personal P | 0.464 | 6 Table 1 L289 | statistic over random runs | [.453,.476] L264 |
| T6 | Fragmented personal F | 0.333 | 6 Table 1 L290 | statistic over random runs | Rate |
| T7 | Fragmented personal R | 0.086 | 6 Table 1 L291 | statistic over random runs | Rate |
| T8 | Fragmented personal U | 0.448 | 6 Table 1 L292 | statistic over random runs | [.436,.460] L265 |
| T9 | Personal − obstruction P | +0.464 | 6 Table 1 L294 | statistic over random runs | Delta |
| T10 | Personal − obstruction F | +0.320 | 6 Table 1 L295 | statistic over random runs | Delta |
| T11 | Personal − obstruction R | 0 | 6 Table 1 L296 | statistic over random runs | Exactly 0 |
| T12 | Personal − obstruction U | 0 | 6 Table 1 L297 | statistic over random runs | Exactly 0 |
| T13 | Fragmented full P | 0.0005 | 7 Table 2 L348 | statistic over random runs | [0,.0012] L258 |
| T14 | Fragmented full F | 0.013 | 7 Table 2 L349 | statistic over random runs | Rate |
| T15 | Fragmented full R | 0.086 | 7 Table 2 L350 | statistic over random runs | Rate |
| T16 | Fragmented full U | 0.448 | 7 Table 2 L351 | statistic over random runs | [.436,.460] L265 |
| T17 | Fragmented no discipline − full P | +0.466 | 7 Table 2 L353 | statistic over random runs | Delta |
| T18 | Fragmented no discipline − full F | +0.312 | 7 Table 2 L354 | statistic over random runs | Delta |
| T19 | Fragmented no discipline − full R | +0.228 | 7 Table 2 L355 | statistic over random runs | Delta |
| T20 | Fragmented no discipline − full U | −0.242 | 7 Table 2 L356 | statistic over random runs | Delta |
| T21 | Polarised full P | 0.880 | 8 Table 3 L382 | statistic over random runs | Rate |
| T22 | Polarised full F | 0.728 | 8 Table 3 L383 | statistic over random runs | Rate |
| T23 | Polarised full R | 0.723 | 8 Table 3 L384 | statistic over random runs | Rate |
| T24 | Polarised full U | 0.225 | 8 Table 3 L385 | statistic over random runs | Rate |
| T25 | Polarised no discipline − full P | −0.664 | 8 Table 3 L387 | statistic over random runs | Delta |
| T26 | Polarised no discipline − full F | −0.557 | 8 Table 3 L388 | statistic over random runs | Delta |
| T27 | Polarised no discipline − full R | −0.554 | 8 Table 3 L389 | statistic over random runs | Delta |
| T28 | Polarised no discipline − full U | −0.113 | 8 Table 3 L390 | statistic over random runs | Delta |
| T29 | Polarised tracked passage P | 0.882 | 9 Table 4 L424 | statistic over random runs | Rate |
| T30 | Polarised tracked passage F | 0.725 | 9 Table 4 L425 | statistic over random runs | Rate |
| T31 | Polarised tracked passage R | 0.730 | 9 Table 4 L426 | statistic over random runs | Rate |
| T32 | Polarised tracked passage U | 0.218 | 9 Table 4 L427 | statistic over random runs | Rate |
| T33 | Polarised gap P | +0.037 | 9 Table 4 L429 | statistic over random runs | Gap |
| T34 | Polarised gap F | −0.012 | 9 Table 4 L430 | statistic over random runs | Gap |
| T35 | Polarised gap R | −0.010 | 9 Table 4 L431 | statistic over random runs | Gap |
| T36 | Polarised gap U | −0.530 | 9 Table 4 L432 | statistic over random runs | Gap |
| T37 | Baseline P | .742 | 6 §4.1 L250–253 | statistic over random runs | [.729,.754] |
| T38 | Baseline F | .547 | 6 §4.1 L250–253 | statistic over random runs | Rate |
| T39 | Baseline R | .546 | 6 §4.1 L250–253 | statistic over random runs | Rate |
| T40 | Baseline U | .450 | 6 §4.1 L250–253 | statistic over random runs | [.436,.464] |
| T41 | P−U | +29 pp | 6 §4.1 L250–253 | statistic over random runs | Delta |
| T42 | Welch t | 31.1 | 6 §4.1 L250–253 | statistic over random runs | ±3.1 |
| T43 | Welch p | <10⁻¹⁰⁰ | 6 §4.1 L250–253 | statistic over random runs | Strict bound |
| T44 | Cohen d | 3.11 | 6 §4.1 L250–253 | statistic over random runs | ±.31 |
| T45 | Fragmented P without discipline | 46.7% | 1 L19–20 | statistic over random runs | Rate |
| T46 | Baseline P parties ST | .808 | 7 L323 | statistic over random runs | Index |
| T47 | Baseline U gate ST | .671 | 7 L324 | statistic over random runs | Index |
| T48 | Baseline U discipline ST | .477 | 7 L325 | statistic over random runs | Index |
| T49 | Fragmented P parties ST | ≈.76–.79 | 7 L327–328 | statistic over random runs | Index around range |
| T50 | Fragmented F parties ST | ≈.76–.79 | 7 L327–328 | statistic over random runs | Index around range |
| T51 | Fragmented R parties ST | ≈.76–.79 | 7 L327–328 | statistic over random runs | Index around range |
| T52 | P confidence ST change | +.12 | 7 L329 | statistic over random runs | ±.14 |
| T53 | Fragmented U parties ST | .14 | 7 L329 | statistic over random runs | Index |
| T54 | Clustered fragmented P delta | +.35 | 9 L454–457 | statistic over random runs | Cluster around value |
| T55 | Clustered fragmented F delta | +.23 | 9 L454–457 | statistic over random runs | Cluster around value |
| T56 | Clustered fragmented R delta | +.16 | 9 L454–457 | statistic over random runs | Cluster around value |
| T57 | Clustered fragmented U delta | ≈0 | 9 L454–457 | statistic over random runs | Cluster around value |
| T58 | Clustered polarised P delta | −.74 | 9 L454–457 | statistic over random runs | Cluster around value |
| T59 | Clustered polarised F delta | near −.57 | 9 L454–457 | statistic over random runs | Cluster around value |
| T60 | Clustered polarised R delta | near −.57 | 9 L454–457 | statistic over random runs | Cluster around value |
| T61 | Clustered polarised U delta | flat | 9 L454–457 | statistic over random runs | Cluster around 0 |
| T62 | Cohabitation min | 12% | 11 L574 | statistic over random runs | ±.06 |
| T63 | Cohabitation max | 26% | 11 L574 | statistic over random runs | ±.06 |
| T64 | Baseline P CI lower | .729 | 6 L250 | statistic over random runs | ±.014 |
| T65 | Baseline P CI upper | .754 | 6 L251 | statistic over random runs | ±.014 |
| T66 | Baseline U CI lower | .436 | 6 L251 | statistic over random runs | ±.014 |
| T67 | Baseline U CI upper | .464 | 6 L251 | statistic over random runs | ±.014 |
| T68 | Fragmented P obstruction CI lower | 0 | 6 L258 | statistic over random runs | ±.0007 |
| T69 | Fragmented P obstruction CI upper | .0012 | 6 L258 | statistic over random runs | ±.0007 |
| T70 | Fragmented P personal CI lower | 45.3% (.453) | 6 L264 | statistic over random runs | ±.014 |
| T71 | Fragmented P personal CI upper | 47.6% (.476) | 6 L264 | statistic over random runs | ±.014 |
| T72 | Fragmented U CI lower | 43.6% (.436) | 6 L265 | statistic over random runs | ±.014 |
| T73 | Fragmented U CI upper | 46.0% (.460) | 6 L265 | statistic over random runs | ±.014 |
| T74 | Strictly ordered nonzero D levels | 9/9 | 9 L445–447, 16 Fig 7 L694–696 | exact count | Exactly 9 (strict P>F>R>U) |
| T75 | Baseline | “expected ordering holds” | 6 L250–251 | qualitative ordering or sign | P>F>R>U |
| T76 | Fragmentation | “partially rescues passage” | 6 L258–259 | qualitative ordering or sign | P<F<R<U under obstruction |
| T77 | Null | “statistically indistinguishable” | 6 L264–265 | qualitative ordering or sign | P vs U personal Welch two-sided p ≥ .05 |
| T78 | Invariance | “bit-identical” | 5–6 L233–240 | qualitative ordering or sign | All seed passage counts equal across variants except fragmented P,F |
| T79 | Reproduction | “default-variant rows reproduce the main tables exactly” | 6 L240–241 | qualitative ordering or sign | Each obstruction passage count = main at same seed |
| T80 | P sensitivity | “dominated by num parties” | 7 L322–323 | qualitative ordering or sign | P baseline parties ST largest |
| T81 | U sensitivity | “discipline strength second” | 7 L324–325 | qualitative ordering or sign | U baseline gate first and discipline second |
| T82 | Hybrids | “track parliamentary in their dependence on num parties” | 7 L325–326 | qualitative ordering or sign | Parties ST largest in F,R baseline |
| T83 | Fragmented sensitivity | “dominance across all three majority-dependent institutions” | 7 L327–328 | qualitative ordering or sign | Parties ST largest for P,F,R |
| T84 | Rescue | “decreases monotonically across the four institutions” | 8 L364–365 | qualitative ordering or sign | T17>T18>T19>T20 |
| T85 | Polarisation | “same ordering holds in magnitude but with opposite sign” | 8 L369 | qualitative ordering or sign | T25<T26<T27<T28<0, also flag U sign against T20 |
| T86 | Representation | “strongly biased toward the constituent median” | 9 L434–437 | qualitative ordering or sign | U gap < both hybrid gaps < P gap, U passage lowest, P highest |
| T87 | Clustered | “rescue ordering survives” | 9 L455 | qualitative ordering or sign | Fragmented clustered P>F>R>U |
| T88 | Clustered | “sign flip survives” | 9 L457 | qualitative ordering or sign | P,F,R positive fragmented and negative polarised |
| T89 | Clustered | “scales the size of the discipline effect” | 9 L458–460 | qualitative ordering or sign | P fragmented clustered delta positive and smaller than T17 |
| T90 | U exception | “only institution where zeroing discipline hurts” | 8 L366 | qualitative ordering or sign | T17–19 positive, T20 negative |
| T91 | Cohabitation | “does not produce meaningful passage effects” | 11 L574–576 | qualitative ordering or sign | For each hybrid in each scenario, absolute difference in mean passage with vs without cohabitation < .05, both samples nonempty |

## Rules and design (inference)

A bracketed match rule is an inclusive band for the mean. Use printed 95% intervals inclusively where given. All rates in fractions. Rate = absolute error ≤ .015, rounded up from widest reported baseline half-width .014. Delta = .021 (two such errors combined in quadrature, rounded). Also report the Fig 5 ±1.96 SE from seed data (p15 L686, no numeric bar lengths). Cluster = .030 for half as many seeds. Gap = .04 (about .015 times the 2√2 diagonal of the voter space). CI endpoints allow the largest printed half-width in their regime. T42,44 allow about 10% for uncertainty in standardisation at 200 seeds. Index = ±.10, roughly 1.6/√256 for Sobol total order ST. Use .14 for the difference of two indices. T62–63 allow .06, about two binomial standard errors at 25% of 200. T91 defines meaningful as five percentage points, larger than the mean-rate comparison margin. These are screening rules. Preserve exact printed-rounding matches separately since p12 L591 claims determinism under seed. Never replace undefined tests by zero (p5 L203).

Paper settings, in order legislators, parties, constituencies, bills and symmetric ideology bound (p5 L192–195, experiments/scenarios.py) are baseline 20/3/6/25/1, fragmented 24/5/8/30/1, polarized 16/2/4/20/1.5, small_system 10/2/3/15/.8. Use diagonal initialisation and round robin (pp3–4 L128–135), both hung behaviours (L146–155,232–241), default formation and dismissal (L165–175,574–576), discipline .8/.6/.6/.4 (p9 L443). Retain remaining config/institutions.py defaults. Bill salience .3–1 from multiseed_comparison.py:84. No published seed list. Use code base 0 and successive seeds.

## Step B (inference)

_Local command block omitted. The recorded conditions and results follow the source report._

- Use long CSVs. Average per-seed passage, compute differences before rounding. Use analysis.aggregate.bootstrap_ci (95% percentile, 9,999 resamples, state 0) for main and hung cells, Welch unequal variance two-sided and pooled sample SD for d (p5 L200–203). T62–63 use eight main hybrid cell shares. Use same-seed comparisons for T78–79.
- Follow p12 L595–598 mapping. T13–28 and T45 use ablation, including separate no committees and no veto controls where applicable (L216–218). T29–36 use representation, mean of per-seed passed minus proposed Euclidean distance to constituency median. Exclude undefined gap seeds only and report their number (L401–407, representation.py:100–131). T74 counts strict order of zero minus D means at D=.1 through .9, 100 seeds (L223–225). Ignore the code's tie-permitting flag. T54–61 use party-centred Gaussian .15 and 100 seeds (L453–457).
- Sensitivity uses six variables per institution, bounds in experiments/sensitivity.py:36–112, Morris 20 trajectories and four levels, Sobol 256 without second order, three seeds per point (p5 L208–211). Seed offsets 1000 and 10000 plus 3 × point index + 0,1,2. Use sobol_results.csv ST. No numeric Morris targets.
- Paper claims under five minutes on eight cores (p12 L598–599). Allow minutes to tens of minutes per serial grid, likely <2 GB. Split by scenario first. If capped, use largest successful prefix among 100,50,25 below requested seed count, Sobol 128,64,32 and Morris 10,5 retaining three seeds. Widen numeric distances from centre by √(requested/used), clip rates to [0,1]. T42–43 unscored if reduced because t and p depend on n. No relaxation for equalities or signs. Reduced results diagnostic only.

## Conflicts and attribution (inference)

Table 3 polarised .880/.728/.723/.225 and Table 4 .882/.725/.730/.218 reverse the middle pair. Tracking draws bills during voting, while ablation generates the list first. Score separately. Table 1's rounded .464 minus .0005 need not equal its printed +.464 before rounding. L369's opposite sign excludes U in practice, since both U deltas are negative. L264's statistical claim needs a test even with overlapping intervals. No numerical readings inferred from unlabelled figure points, empirical country rates, interactive controls or cross-machine speed.

372-6 may change any committee-dependent target, including rankings. 372-2/9 (offices) and 372-3/10 (confidence) are opt-in alternatives, off for both primary trees. For attribution repeat implicated grids with each variable set to 1 separately, then both. Check only institutions using those flags. 372-1 supplies release verification, not a behavioural fix. README L30–43 identifies v1.0.2 as canonical. For a release control use the same commands with v=venv/assets/institutional-representation-abm-1.0.2. 372-4/8/11 withdrawn, strict .67 override remains versus two thirds L158. 372-5 configures discipline before construction despite L218. 372-7 is UI only.
