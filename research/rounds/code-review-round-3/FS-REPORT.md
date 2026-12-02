# Round 3 synthesis correction

The run began at 00:59:57 UTC on 2026-11-22 and took 0:04:42 through report assembly.

| Task | Checker | Attempts | Elapsed |
|---|---|---:|---:|
| FS | PASS | 1 | 0:01:51 |
| XVS-1 | PASS | 1 | 0:02:40 |

## Results

- FS was promoted. The original synthesis is preserved in [SYNTHESIS-round3.v1.md](archive/superseded/SYNTHESIS-round3.v1.md). The corrected copy is [SYNTHESIS-round3.md](SYNTHESIS-round3.md).
- XVS-1 checked 26 units and recorded 26 confirmed, 0 wrong, 0 unsupported, 0 overstated, 0 missed. [XVS-1.md](verify/XVS-1.md)
- Failed tasks: none.
- XVS-1 used standard text searches because ripgrep was unavailable, created its staging directory, and recovered clipped terminal output with targeted reads. The verifier reported readable evidence for all 26 units. [XVS-1.md](verify/XVS-1.md)

## Previously flagged units

| Unit | Earlier verdict | FS action | XVS-1 verdict |
|---|---|---|---|
| L11.5 | overstated (VS-1) | Changed | confirmed |
| L20.2 | overstated (VS-1) | Changed | confirmed |
| L21.6 | overstated (VS-1) | Changed | confirmed |
| L27.3 | overstated (VS-1) | Changed | confirmed |
| L37.5 | overstated (VS-2) | Changed | confirmed |
| T-GOV-333-B2 | wrong (material) (VS-2) | Changed | confirmed |
| T-GOV-338-B2 | wrong (material) (VS-2) | Changed | confirmed |
| L71.2 | wrong (material) (VS-2) | Changed | confirmed |
| L71.3 | wrong (material) (VS-2) | Changed | confirmed |
| L71.7 | overstated (VS-2) | Changed | confirmed |
| T-GOV-329-B8 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-340-B7 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-343-B8 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-366-B7 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-373-B6 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-373-B7 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-373-B9 | wrong (material) (VS-3) | Changed | confirmed |
| T-GOV-376-B9 | wrong (material) (VS-3) | Changed | confirmed |
| L94.e1 | overstated (VS-4) | Changed | confirmed |
| L98.o3 | overstated (VS-4) | Changed | confirmed |
| L109.7 | unsupported (VS-4) | Changed | confirmed |

## Related changes

| Unit | XVS-1 verdict |
|---|---|
| L79.1 | confirmed |
| L81.1 | confirmed |
| L83.1 | confirmed |
| L85.1 | confirmed |
| L79.6 | confirmed |

## Unresolved flags

XVS-1 confirmed every unit it re-verified.
