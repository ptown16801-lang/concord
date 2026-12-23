# P-GOV-193 — Understanding Dynamics of Polarization via Multiagent Social Simulation

> [Study index](../../README.md) · [193 sources](../../README.md#p-gov-193) · [Corrections and limits](../../independent-recheck-2026-12-18/REPORT.md) · Sanitized historical research. Claims reflect this stage only.

Paper [source record](../../README.md#p-gov-193) (historical locator `Understanding_Dynamics_of_Polarization_via_Multiagent_Social_Simulation.pdf`). Locations give PDF page and 1-based lines of `pdftotext "PAPER" -` (count newlines, retain blank lines).

Code [code record](../../README.md#p-gov-193) (historical locator `MultiAgent-Social-Simulation`), revision `64e5dcbf7160` per `rounds/round-9-code-reconstruction/units/P-GOV-193.md`. Compare `original/` and `patched/` under `rounds/round-9-code-reconstruction/phase3-loop/P-GOV-193`. Gap IDs follow its `RESULT.md`.

## Targets

N = none, L = low, M = medium, H = high. “Tolerance” rows are conditional on recovery of the exact input. No saved simulations qualify. Table 2 is rotated on p10. The initial row and each final cell are separate.

| ID | What | Paper value | Location | Kind | Match rule (inference) |
|---|---|---|---|---|---|
| T1 | Tolerance low · non-receiver | 60.12% | 10 Table 1 L1038 | statistic over random runs | Share |
| T2 | Tolerance low · spreader | 14.49% | 10 Table 1 L1028 | statistic over random runs | Share |
| T3 | Tolerance low · disinterested | 25.39% | 10 Table 1 L1018 | statistic over random runs | Share |
| T4 | Tolerance medium · non-receiver | 53.95% | 10 Table 1 L1039 | statistic over random runs | Share |
| T5 | Tolerance medium · spreader | 17.30% | 10 Table 1 L1029 | statistic over random runs | Share |
| T6 | Tolerance medium · disinterested | 28.75% | 10 Table 1 L1019 | statistic over random runs | Share |
| T7 | Tolerance high · non-receiver | 62.99% | 10 Table 1 L1040 | statistic over random runs | Share |
| T8 | Tolerance high · spreader | 13.36% | 10 Table 1 L1030 | statistic over random runs | Share |
| T9 | Tolerance high · disinterested | 23.65% | 10 Table 1 L1020 | statistic over random runs | Share |
| T10 | Exposure none · non-receiver | 54.76% | 10 Table 1 L1041 | statistic over random runs | Share |
| T11 | Exposure none · spreader | 16.88% | 10 Table 1 L1031 | statistic over random runs | Share |
| T12 | Exposure none · disinterested | 28.36% | 10 Table 1 L1021 | statistic over random runs | Share |
| T13 | Exposure low · non-receiver | 55.44% | 10 Table 1 L1042 | statistic over random runs | Share |
| T14 | Exposure low · spreader | 16.48% | 10 Table 1 L1032 | statistic over random runs | Share |
| T15 | Exposure low · disinterested | 28.08% | 10 Table 1 L1022 | statistic over random runs | Share |
| T16 | Exposure medium · non-receiver | 58.90% | 10 Table 1 L1043 | statistic over random runs | Share |
| T17 | Exposure medium · spreader | 13.80% | 10 Table 1 L1033 | statistic over random runs | Share |
| T18 | Exposure medium · disinterested | 27.30% | 10 Table 1 L1023 | statistic over random runs | Share |
| T19 | Exposure high · non-receiver | 82.63% | 10 Table 1 L1044 | statistic over random runs | Share |
| T20 | Exposure high · spreader | 4.97% | 10 Table 1 L1034 | statistic over random runs | Share |
| T21 | Exposure high · disinterested | 12.40% | 10 Table 1 L1024 | statistic over random runs | Share |
| T22 | Initial · negative | 0.00% | 10 Table 2 L1062 | deterministic value | Printed rounding |
| T23 | Initial · zero | 100.0% | 10 Table 2 L946 | deterministic value | Printed rounding |
| T24 | Initial · positive | 0.00% | 10 Table 2 L1026 | deterministic value | Printed rounding |
| T25 | Initial · activity low | 1.56% | 10 Table 2 L1016 | deterministic value | Printed rounding |
| T26 | Initial · activity medium | 64.82% | 10 Table 2 L958 | deterministic value | Printed rounding |
| T27 | Initial · activity high | 33.62% | 10 Table 2 L957 | deterministic value | Printed rounding |
| T28 | Initial · polarity low | 99.33% | 10 Table 2 L956 | deterministic value | Printed rounding |
| T29 | Initial · polarity high | 0.67% | 10 Table 2 L1072 | deterministic value | Printed rounding |
| T30 | Tolerance low · negative | 52.09% | 10 Table 2 L948 | statistic over random runs | Share |
| T31 | Tolerance low · zero | 23.79% | 10 Table 2 L938 | statistic over random runs | Share |
| T32 | Tolerance low · positive | 24.11% | 10 Table 2 L931 | statistic over random runs | Share |
| T33 | Tolerance low · activity low | 4.51% | 10 Table 2 L924 | statistic over random runs | Share |
| T34 | Tolerance low · activity medium | 64.79% | 10 Table 2 L913 | statistic over random runs | Share |
| T35 | Tolerance low · activity high | 30.70% | 10 Table 2 L906 | statistic over random runs | Share |
| T36 | Tolerance low · polarity low | 97.50% | 10 Table 2 L899 | statistic over random runs | Share |
| T37 | Tolerance low · polarity high | 2.50% | 10 Table 2 L892 | statistic over random runs | Share |
| T38 | Tolerance medium · negative | 51.92% | 10 Table 2 L949 | statistic over random runs | Share |
| T39 | Tolerance medium · zero | 22.26% | 10 Table 2 L939 | statistic over random runs | Share |
| T40 | Tolerance medium · positive | 25.82% | 10 Table 2 L932 | statistic over random runs | Share |
| T41 | Tolerance medium · activity low | 4.51% | 10 Table 2 L925 | statistic over random runs | Share |
| T42 | Tolerance medium · activity medium | 64.52% | 10 Table 2 L914 | statistic over random runs | Share |
| T43 | Tolerance medium · activity high | 30.97% | 10 Table 2 L907 | statistic over random runs | Share |
| T44 | Tolerance medium · polarity low | 98.19% | 10 Table 2 L900 | statistic over random runs | Share |
| T45 | Tolerance medium · polarity high | 1.81% | 10 Table 2 L893 | statistic over random runs | Share |
| T46 | Tolerance high · negative | 50.11% | 10 Table 2 L950 | statistic over random runs | Share |
| T47 | Tolerance high · zero | 23.42% | 10 Table 2 L940 | statistic over random runs | Share |
| T48 | Tolerance high · positive | 26.47% | 10 Table 2 L933 | statistic over random runs | Share |
| T49 | Tolerance high · activity low | 4.33% | 10 Table 2 L926 | statistic over random runs | Share |
| T50 | Tolerance high · activity medium | 65.39% | 10 Table 2 L915 | statistic over random runs | Share |
| T51 | Tolerance high · activity high | 30.28% | 10 Table 2 L908 | statistic over random runs | Share |
| T52 | Tolerance high · polarity low | 98.54% | 10 Table 2 L901 | statistic over random runs | Share |
| T53 | Tolerance high · polarity high | 1.46% | 10 Table 2 L894 | statistic over random runs | Share |
| T54 | Exposure none · negative | 51.74% | 10 Table 2 L951 | statistic over random runs | Share |
| T55 | Exposure none · zero | 23.25% | 10 Table 2 L941 | statistic over random runs | Share |
| T56 | Exposure none · positive | 24.01% | 10 Table 2 L934 | statistic over random runs | Share |
| T57 | Exposure none · activity low | 4.48% | 10 Table 2 L927 | statistic over random runs | Share |
| T58 | Exposure none · activity medium | 64.82% | 10 Table 2 L916 | statistic over random runs | Share |
| T59 | Exposure none · activity high | 30.70% | 10 Table 2 L909 | statistic over random runs | Share |
| T60 | Exposure none · polarity low | 98.69% | 10 Table 2 L902 | statistic over random runs | Share |
| T61 | Exposure none · polarity high | 1.31% | 10 Table 2 L895 | statistic over random runs | Share |
| T62 | Exposure low · negative | 51.40% | 10 Table 2 L952 | statistic over random runs | Share |
| T63 | Exposure low · zero | 22.93% | 10 Table 2 L942 | statistic over random runs | Share |
| T64 | Exposure low · positive | 25.67% | 10 Table 2 L935 | statistic over random runs | Share |
| T65 | Exposure low · activity low | 5.08% | 10 Table 2 L928 | statistic over random runs | Share |
| T66 | Exposure low · activity medium | 64.62% | 10 Table 2 L917 | statistic over random runs | Share |
| T67 | Exposure low · activity high | 30.30% | 10 Table 2 L910 | statistic over random runs | Share |
| T68 | Exposure low · polarity low | 98.69% | 10 Table 2 L903 | statistic over random runs | Share |
| T69 | Exposure low · polarity high | 1.31% | 10 Table 2 L896 | statistic over random runs | Share |
| T70 | Exposure medium · negative | 45.26% | 10 Table 2 L953 | statistic over random runs | Share |
| T71 | Exposure medium · zero | 26.64% | 10 Table 2 L943 | statistic over random runs | Share |
| T72 | Exposure medium · positive | 28.10% | 10 Table 2 L936 | statistic over random runs | Share |
| T73 | Exposure medium · activity low | 7.30% | 10 Table 2 L929 | statistic over random runs | Share |
| T74 | Exposure medium · activity medium | 64.42% | 10 Table 2 L918 | statistic over random runs | Share |
| T75 | Exposure medium · activity high | 28.28% | 10 Table 2 L911 | statistic over random runs | Share |
| T76 | Exposure medium · polarity low | 97.03% | 10 Table 2 L904 | statistic over random runs | Share |
| T77 | Exposure medium · polarity high | 2.97% | 10 Table 2 L897 | statistic over random runs | Share |
| T78 | Exposure high · negative | 23.75% | 10 Table 2 L954 | statistic over random runs | Share |
| T79 | Exposure high · zero | 53.97% | 10 Table 2 L944 | statistic over random runs | Share |
| T80 | Exposure high · positive | 22.28% | 10 Table 2 L937 | statistic over random runs | Share |
| T81 | Exposure high · activity low | 4.35% | 10 Table 2 L930 | statistic over random runs | Share |
| T82 | Exposure high · activity medium | 63.98% | 10 Table 2 L919 | statistic over random runs | Share |
| T83 | Exposure high · activity high | 31.67% | 10 Table 2 L912 | statistic over random runs | Share |
| T84 | Exposure high · polarity low | 96.73% | 10 Table 2 L905 | statistic over random runs | Share |
| T85 | Exposure high · polarity high | 3.27% | 10 Table 2 L898 | statistic over random runs | Share |
| T86 | Tolerance L/M · polarization · H | 2784.62 | 12 Table 4 L1277 | statistic over random runs | Rank |
| T87 | Tolerance L/M · polarization · p | < 0.01 | 12 Table 4 L1302 | statistic over random runs | Strict bound |
| T88 | Tolerance L/M · polarization · ε² | 0.27 | 12 Table 4 L1327 | statistic over random runs | Effect |
| T89 | Tolerance M/H · polarization · H | 2852.45 | 12 Table 4 L1278 | statistic over random runs | Rank |
| T90 | Tolerance M/H · polarization · p | < 0.01 | 12 Table 4 L1303 | statistic over random runs | Strict bound |
| T91 | Tolerance M/H · polarization · ε² | 0.28 | 12 Table 4 L1328 | statistic over random runs | Effect |
| T92 | Tolerance H/L · polarization · H | 4178.42 | 12 Table 4 L1279 | statistic over random runs | Rank |
| T93 | Tolerance H/L · polarization · p | < 0.01 | 12 Table 4 L1304 | statistic over random runs | Strict bound |
| T94 | Tolerance H/L · polarization · ε² | 0.42 | 12 Table 4 L1329 | statistic over random runs | Effect |
| T95 | Tolerance L/M · homophily · H | 1894.71 | 12 Table 4 L1280 | statistic over random runs | Rank |
| T96 | Tolerance L/M · homophily · p | < 0.01 | 12 Table 4 L1305 | statistic over random runs | Strict bound |
| T97 | Tolerance L/M · homophily · ε² | 0.19 | 12 Table 4 L1330 | statistic over random runs | Effect |
| T98 | Tolerance M/H · homophily · H | 15.27 | 12 Table 4 L1281 | statistic over random runs | Rank |
| T99 | Tolerance M/H · homophily · p | < 0.01 | 12 Table 4 L1306 | statistic over random runs | Strict bound |
| T100 | Tolerance M/H · homophily · ε² | 0.00 | 12 Table 4 L1331 | statistic over random runs | Effect |
| T101 | Tolerance H/L · homophily · H | 2353.32 | 12 Table 4 L1282 | statistic over random runs | Rank |
| T102 | Tolerance H/L · homophily · p | < 0.01 | 12 Table 4 L1307 | statistic over random runs | Strict bound |
| T103 | Tolerance H/L · homophily · ε² | 0.24 | 12 Table 4 L1332 | statistic over random runs | Effect |
| T104 | Tolerance L/M · polarity · H | 67.88 | 12 Table 4 L1283 | statistic over random runs | Rank |
| T105 | Tolerance L/M · polarity · p | < 0.01 | 12 Table 4 L1308 | statistic over random runs | Strict bound |
| T106 | Tolerance L/M · polarity · ε² | 0.01 | 12 Table 4 L1333 | statistic over random runs | Effect |
| T107 | Tolerance M/H · polarity · H | 1516.77 | 12 Table 4 L1284 | statistic over random runs | Rank |
| T108 | Tolerance M/H · polarity · p | < 0.01 | 12 Table 4 L1309 | statistic over random runs | Strict bound |
| T109 | Tolerance M/H · polarity · ε² | 0.15 | 12 Table 4 L1334 | statistic over random runs | Effect |
| T110 | Tolerance H/L · polarity · H | 1981.18 | 12 Table 4 L1285 | statistic over random runs | Rank |
| T111 | Tolerance H/L · polarity · p | < 0.01 | 12 Table 4 L1310 | statistic over random runs | Strict bound |
| T112 | Tolerance H/L · polarity · ε² | 0.20 | 12 Table 4 L1335 | statistic over random runs | Effect |
| T113 | Tolerance L/M · satisfaction · H | 1111.50 | 12 Table 4 L1286 | statistic over random runs | Rank |
| T114 | Tolerance L/M · satisfaction · p | < 0.01 | 12 Table 4 L1311 | statistic over random runs | Strict bound |
| T115 | Tolerance L/M · satisfaction · ε² | 0.11 | 12 Table 4 L1336 | statistic over random runs | Effect |
| T116 | Tolerance M/H · satisfaction · H | 10.60 | 12 Table 4 L1287 | statistic over random runs | Rank |
| T117 | Tolerance M/H · satisfaction · p | < 0.01 | 12 Table 4 L1312 | statistic over random runs | Strict bound |
| T118 | Tolerance M/H · satisfaction · ε² | 0.00 | 12 Table 4 L1337 | statistic over random runs | Effect |
| T119 | Tolerance H/L · satisfaction · H | 1075.30 | 12 Table 4 L1288 | statistic over random runs | Rank |
| T120 | Tolerance H/L · satisfaction · p | < 0.01 | 12 Table 4 L1313 | statistic over random runs | Strict bound |
| T121 | Tolerance H/L · satisfaction · ε² | 0.11 | 12 Table 4 L1338 | statistic over random runs | Effect |
| T122 | Exposure N/L · polarization · H | 1336.62 | 12 Table 4 L1289 | statistic over random runs | Rank |
| T123 | Exposure N/L · polarization · p | < 0.01 | 12 Table 4 L1314 | statistic over random runs | Strict bound |
| T124 | Exposure N/L · polarization · ε² | 0.13 | 12 Table 4 L1339 | statistic over random runs | Effect |
| T125 | Exposure N/M · polarization · H | 2918.22 | 12 Table 4 L1290 | statistic over random runs | Rank |
| T126 | Exposure N/M · polarization · p | < 0.01 | 12 Table 4 L1315 | statistic over random runs | Strict bound |
| T127 | Exposure N/M · polarization · ε² | 0.29 | 12 Table 4 L1340 | statistic over random runs | Effect |
| T128 | Exposure N/H · polarization · H | 4317.15 | 12 Table 4 L1291 | statistic over random runs | Rank |
| T129 | Exposure N/H · polarization · p | < 0.01 | 12 Table 4 L1316 | statistic over random runs | Strict bound |
| T130 | Exposure N/H · polarization · ε² | 0.43 | 12 Table 4 L1341 | statistic over random runs | Effect |
| T131 | Exposure N/L · homophily · H | 5038.38 | 12 Table 4 L1292 | statistic over random runs | Rank |
| T132 | Exposure N/L · homophily · p | = 0.04 | 12 Table 4 L1317 | statistic over random runs | P band |
| T133 | Exposure N/L · homophily · ε² | 0.50 | 12 Table 4 L1342 | statistic over random runs | Effect |
| T134 | Exposure N/M · homophily · H | 7316.85 | 12 Table 4 L1293 | statistic over random runs | Rank |
| T135 | Exposure N/M · homophily · p | < 0.01 | 12 Table 4 L1318 | statistic over random runs | Strict bound |
| T136 | Exposure N/M · homophily · ε² | 0.73 | 12 Table 4 L1343 | statistic over random runs | Effect |
| T137 | Exposure N/H · homophily · H | 7485.42 | 12 Table 4 L1294 | statistic over random runs | Rank |
| T138 | Exposure N/H · homophily · p | < 0.01 | 12 Table 4 L1319 | statistic over random runs | Strict bound |
| T139 | Exposure N/H · homophily · ε² | 0.75 | 12 Table 4 L1344 | statistic over random runs | Effect |
| T140 | Exposure N/L · polarity · H | 4.00 | 12 Table 4 L1295 | statistic over random runs | Rank |
| T141 | Exposure N/L · polarity · p | < 0.01 | 12 Table 4 L1320 | statistic over random runs | Strict bound |
| T142 | Exposure N/L · polarity · ε² | 0.00 | 12 Table 4 L1345 | statistic over random runs | Effect |
| T143 | Exposure N/M · polarity · H | 1813.12 | 12 Table 4 L1296 | statistic over random runs | Rank |
| T144 | Exposure N/M · polarity · p | < 0.01 | 12 Table 4 L1321 | statistic over random runs | Strict bound |
| T145 | Exposure N/M · polarity · ε² | 0.18 | 12 Table 4 L1346 | statistic over random runs | Effect |
| T146 | Exposure N/H · polarity · H | 6349.25 | 12 Table 4 L1297 | statistic over random runs | Rank |
| T147 | Exposure N/H · polarity · p | < 0.01 | 12 Table 4 L1322 | statistic over random runs | Strict bound |
| T148 | Exposure N/H · polarity · ε² | 0.63 | 12 Table 4 L1347 | statistic over random runs | Effect |
| T149 | Exposure N/L · satisfaction · H | 2927.38 | 12 Table 4 L1298 | statistic over random runs | Rank |
| T150 | Exposure N/L · satisfaction · p | < 0.01 | 12 Table 4 L1323 | statistic over random runs | Strict bound |
| T151 | Exposure N/L · satisfaction · ε² | 0.29 | 12 Table 4 L1348 | statistic over random runs | Effect |
| T152 | Exposure N/M · satisfaction · H | 1232.89 | 12 Table 4 L1299 | statistic over random runs | Rank |
| T153 | Exposure N/M · satisfaction · p | < 0.01 | 12 Table 4 L1324 | statistic over random runs | Strict bound |
| T154 | Exposure N/M · satisfaction · ε² | 0.12 | 12 Table 4 L1349 | statistic over random runs | Effect |
| T155 | Exposure N/H · satisfaction · H | 4286.36 | 12 Table 4 L1300 | statistic over random runs | Rank |
| T156 | Exposure N/H · satisfaction · p | < 0.01 | 12 Table 4 L1325 | statistic over random runs | Strict bound |
| T157 | Exposure N/H · satisfaction · ε² | 0.42 | 12 Table 4 L1350 | statistic over random runs | Effect |
| T158 | Tolerance L/M · paired t · statistic | 1.35 | 13 Table 5 L1465 | statistic over random runs | POV test |
| T159 | Tolerance L/M · paired t · p | = 0.18 | 13 Table 5 L1478 | statistic over random runs | P band |
| T160 | Tolerance L/M · paired t · d | 0.02 | 13 Table 5 L1491 | statistic over random runs | Effect |
| T161 | Tolerance M/H · paired t · statistic | 0.72 | 13 Table 5 L1466 | statistic over random runs | POV test |
| T162 | Tolerance M/H · paired t · p | = 0.47 | 13 Table 5 L1479 | statistic over random runs | P band |
| T163 | Tolerance M/H · paired t · d | 0.01 | 13 Table 5 L1492 | statistic over random runs | Effect |
| T164 | Tolerance H/L · paired t · statistic | 2.06 | 13 Table 5 L1467 | statistic over random runs | POV test |
| T165 | Tolerance H/L · paired t · p | = 0.04 | 13 Table 5 L1480 | statistic over random runs | P band |
| T166 | Tolerance H/L · paired t · d | 0.03 | 13 Table 5 L1493 | statistic over random runs | Effect |
| T167 | Tolerance L/M · ANOVA · statistic | 1.08 | 13 Table 5 L1468 | statistic over random runs | POV test |
| T168 | Tolerance L/M · ANOVA · p | = 0.30 | 13 Table 5 L1481 | statistic over random runs | P band |
| T169 | Tolerance L/M · ANOVA · d | 0.02 | 13 Table 5 L1494 | statistic over random runs | Effect |
| T170 | Tolerance M/H · ANOVA · statistic | 0.26 | 13 Table 5 L1469 | statistic over random runs | POV test |
| T171 | Tolerance M/H · ANOVA · p | = 0.61 | 13 Table 5 L1482 | statistic over random runs | P band |
| T172 | Tolerance M/H · ANOVA · d | 0.01 | 13 Table 5 L1495 | statistic over random runs | Effect |
| T173 | Tolerance H/L · ANOVA · statistic | 2.41 | 13 Table 5 L1470 | statistic over random runs | POV test |
| T174 | Tolerance H/L · ANOVA · p | = 0.12 | 13 Table 5 L1483 | statistic over random runs | P band |
| T175 | Tolerance H/L · ANOVA · d | 0.03 | 13 Table 5 L1496 | statistic over random runs | Effect |
| T176 | Exposure N/L · paired t · statistic | 1.03 | 13 Table 5 L1471 | statistic over random runs | POV test |
| T177 | Exposure N/L · paired t · p | = 0.30 | 13 Table 5 L1484 | statistic over random runs | P band |
| T178 | Exposure N/L · paired t · d | 0.02 | 13 Table 5 L1497 | statistic over random runs | Effect |
| T179 | Exposure N/M · paired t · statistic | 10.20 | 13 Table 5 L1472 | statistic over random runs | POV test |
| T180 | Exposure N/M · paired t · p | < 0.01 | 13 Table 5 L1485 | statistic over random runs | Strict bound |
| T181 | Exposure N/M · paired t · d | 0.17 | 13 Table 5 L1498 | statistic over random runs | Effect |
| T182 | Exposure N/H · paired t · statistic | 3.99 | 13 Table 5 L1473 | statistic over random runs | POV test |
| T183 | Exposure N/H · paired t · p | < 0.01 | 13 Table 5 L1486 | statistic over random runs | Strict bound |
| T184 | Exposure N/H · paired t · d | 0.07 | 13 Table 5 L1499 | statistic over random runs | Effect |
| T185 | Exposure N/L · ANOVA · statistic | 0.56 | 13 Table 5 L1474 | statistic over random runs | POV test |
| T186 | Exposure N/L · ANOVA · p | = 0.45 | 13 Table 5 L1487 | statistic over random runs | P band |
| T187 | Exposure N/L · ANOVA · d | 0.02 | 13 Table 5 L1500 | statistic over random runs | Effect |
| T188 | Exposure N/M · ANOVA · statistic | 57.66 | 13 Table 5 L1475 | statistic over random runs | POV test |
| T189 | Exposure N/M · ANOVA · p | < 0.01 | 13 Table 5 L1488 | statistic over random runs | Strict bound |
| T190 | Exposure N/M · ANOVA · d | 0.17 | 13 Table 5 L1501 | statistic over random runs | Effect |
| T191 | Exposure N/H · ANOVA · statistic | 9.48 | 13 Table 5 L1476 | statistic over random runs | POV test |
| T192 | Exposure N/H · ANOVA · p | < 0.01 | 13 Table 5 L1489 | statistic over random runs | Strict bound |
| T193 | Exposure N/H · ANOVA · d | 0.07 | 13 Table 5 L1502 | statistic over random runs | Effect |
| T194 | Agents | 4,039 | 6 L605 | exact count | Equal |
| T195 | Edges | 88,234 | 6 L605 | exact count | Equal |
| T196 | Mean clustering | 0.61 | 6 L605 | deterministic value | Equal at printed precision |
| T197 | Issues | 6 | 7 L614 | exact count | Equal |
| T198 | Posts in pool | ≈5,000 | 7 L616–619, 10 L1003 | deterministic value | 4,950–5,049 by rounding to hundreds, report literal 5,000 too |
| T199 | Post stance mean | 0.00 | 7 L612–613 | deterministic value | Equal at printed precision |
| T200 | Post stance SD | 0.52 | 7 L612–613 | deterministic value | Equal at printed precision |
| T201 | Post stance minimum | −1 | 7 L612–613 | deterministic value | Equal at printed precision |
| T202 | Post stance maximum | 1 | 7 L612–613 | deterministic value | Equal at printed precision |
| T203 | Sharing preference mean | 0.5 | 7 L625–626 | deterministic value | Equal at printed precision |
| T204 | Sharing preference SD | 0.14 | 7 L625–626 | deterministic value | Equal at printed precision |
| T205 | Sharing preference minimum | 0 | 7 L625–626 | deterministic value | Equal at printed precision |
| T206 | Sharing preference maximum | 1 | 7 L625–626 | deterministic value | Equal at printed precision |
| T207 | Activity mean | 0.874 | 7 L628–629 | deterministic value | Equal at printed precision |
| T208 | Activity SD | 0.17 | 7 L628–629 | deterministic value | Equal at printed precision |
| T209 | Activity minimum | 0 | 7 L628–629 | deterministic value | Equal at printed precision |
| T210 | Activity maximum | 1 | 7 L628–629 | deterministic value | Equal at printed precision |
| T211 | POV mean | 0.01 | 7 L641–642 | deterministic value | Equal at printed precision |
| T212 | POV SD | 0.11 | 7 L641–642 | deterministic value | Equal at printed precision |
| T213 | POV minimum | −0.40 | 7 L641–642 | deterministic value | Equal at printed precision |
| T214 | POV maximum | 0.44 | 7 L641–642 | deterministic value | Equal at printed precision |
| T215 | Activity excess kurtosis | 1.54 | 7 L630–633 | deterministic value | Equal at printed precision |
| T216 | Issue balance | “equal number of posts for each issue” | 7 L615 | qualitative ordering or sign | Six equal counts |
| T217 | Post signs | “equal support and opposition for each issue” | 7 L613–614 | qualitative ordering or sign | Positive and negative counts equal per issue |
| T218 | Agent signs | “equal support and opposition for each issue” | 7 L637–638 | qualitative ordering or sign | Per issue, pooled positive and negative counts equal |
| T219 | Tolerance polarization growth | “polarization grows slower” | 9 Fig 1 L873 | qualitative ordering or sign | Tolerance polarization slope H < both M,L |
| T220 | Tolerance polarization path | “polarization is constantly lower” | 9 Fig 1 L874–876 | qualitative ordering or sign | Tolerance H < M,L at every post |
| T221 | Tolerance homophily growth | “Homophily grows faster” | 9 Fig 1 L876 | qualitative ordering or sign | Tolerance homophily slope H > M,L |
| T222 | Tolerance final homophily | “end up with higher homophily” | 9 Fig 1 L878–879 | qualitative ordering or sign | Tolerance H final > M,L |
| T223 | Tolerance satisfaction path | “constantly higher” | 9 Fig 1 L879–880 | qualitative ordering or sign | Tolerance satisfaction L > H,M at every post |
| T224 | Tolerance reach | “highest when tolerance is Medium” | 10 L996–998 | qualitative ordering or sign | Reach M>L>H |
| T225 | Tolerance disinterest | “highest when tolerance is High” | 10 L998–999 | qualitative ordering or sign | Tolerance disinterested H > L,M |
| T226 | Tolerance positive satisfaction | “highest when tolerance in users is High” | 10 L1004–1006 | qualitative ordering or sign | Tolerance positive H>M>L |
| T227 | Tolerance activity range | “User activity shows minor variation” | 10 L1006–1007 | qualitative ordering or sign | Each tolerance activity category spans ≤ 2 pp |
| T228 | Tolerance high polarity | “highest increase in highly polarized agents” | 10 L1007–1009 | qualitative ordering or sign | Tolerance high-polarity change L>M>H |
| T229 | Exposure polarization path | “constantly higher for higher levels of selective exposure” | 11 Fig 2 L1095–1096 | qualitative ordering or sign | Exposure polarization H>M>L>N at every post |
| T230 | Exposure final homophily | “Homophily is the highest when selective exposure is High” | 11 Fig 2 L1096–1098 | qualitative ordering or sign | Exposure final H > N,L,M |
| T231 | Exposure final satisfaction | “User satisfaction is the highest” | 11 Fig 2 L1099–1101 | qualitative ordering or sign | Exposure final H > N,L,M |
| T232 | Exposure reach | “lowest proportion of receiver agents” | 11 L1104–1105 | qualitative ordering or sign | Exposure reach H lowest and N highest |
| T233 | Exposure positive satisfaction | “highest number of positively satisfied users” | 11 L1109–1110 | qualitative ordering or sign | Exposure M positive highest |
| T234 | Exposure negative satisfaction | “highest number of negatively satisfied users” | 11 L1110–1112 | qualitative ordering or sign | Exposure N negative highest, H lowest |
| T235 | Exposure activity decline | “most decline when selective exposure is Medium” | 11 L1112–1113 | qualitative ordering or sign | Exposure high-activity loss M greatest, H least |
| T236 | Exposure high polarity | “highest number of highly polarized” | 11 L1114–1116 | qualitative ordering or sign | Exposure high polarity H>M>L=N |
| T237 | Tolerance final polarity | “less network polarity” | 13 L1517–1518 | qualitative ordering or sign | Final signed tolerance polarity H<L |
| T238 | Exposure satisfaction order | “higher for higher levels of selective exposure” | 13 L1558 | qualitative ordering or sign | Final satisfaction H>M>L>N |
| T239 | Exposure zero satisfaction | “highest when selective exposure is High” | 13 L1560–1562 | qualitative ordering or sign | Exposure H zero satisfaction highest |
| T240 | Exposure disinterest | “number of disinterested is the lowest” | 13 L1571–1572 | qualitative ordering or sign | Exposure H disinterested lowest |
| T241 | Exposure spreaders | “low number of spreaders” | 14 L1580–1581 | qualitative ordering or sign | Exposure H spreaders lowest |
| T242 | Exposure homophily effect order | “highest when selective exposure is High, followed by Medium, and then Low” | 14 L1592–1593 | qualitative ordering or sign | Exposure homophily ε² vs N, H>M>L |
| T243 | Table 4 significance | “null hypothesis can be rejected” | 12 L1382–1385 | qualitative ordering or sign | All 24 Table 4 p < .05 |
| T244 | Table 5 magnitude | “either small or very small” | 12 L1407–1409 | qualitative ordering or sign | All Table 5 d < .50 |
| T245 | Very strong effects | “very strong” | 12 L1385–1387 | qualitative ordering or sign | Exposure homophily M,H vs N ε² ≥ .64 |
| T246 | Strong effects | “is strong” | 12 L1387–1394 | qualitative ordering or sign | All ε² in [.36,.64) for exposure polarization, satisfaction H/N, homophily L/N and tolerance polarization H/L |
| T247 | Relatively strong effects | “relatively strong” | 12 L1394–1399 | qualitative ordering or sign | All ε² in [.16,.36) for tolerance polarization L/M,M/H, homophily L/M,H/L, polarity H/L and exposure polarization H/N, polarity M/N, satisfaction L/N |
| T248 | Lower exposure levels | “minor variations” | 11 L1097–1101 | qualitative ordering or sign | Across N,L,M final homophily and satisfaction spans each < absolute H minus their mean |
| T249 | Exposure final polarization | “highest polarization” | 11 L1093–1095, 13 L1539–1540 | qualitative ordering or sign | Final exposure polarization H>M>L>N |
| T250 | Exposure other levels / H negative share | ≈ 2× | 13 L1563–1564 | statistic over random runs | Mean of three ratios in [1.5,2.5) |

## Rules (inference)

- Ten independent initial populations, common graph and posts (pp7–8 L610–626,824–828). Paper supplies no seed IDs or uncertainty. Use 1–5 and 11–15 from combine_results.ipynb cells 12,19 (zero-based) for the paper comparison. Keep patched 1–10 as separate sensitivity. Inputs fixed once chosen. T22–29 use attributes averaged by agent ID before classification. T194–218 use the deposited graph, post list and ten fixed files. Average the ten separate statistics for initial attributes. Sample SD and bias-corrected excess kurtosis. For printed integer extrema require exact equality. Compare decimal extrema at printed precision, also report any violation of stated bounds. T198 is pool size. Count the six issue values in the printed issue histogram. Require all posts shared separately.
- Share means ±2 percentage points absolute. With unknown cascade dependence, allow about two worst-case binomial standard errors at an effective 250 agents per run over ten runs, well below 4,039 independent agents per run. Rank means ±max(1,10% of H). POV test means ±max(.25,10% of statistic). Effect means ±.02 absolute. P band means ±.02 absolute with same side of .05. Keep strict inequalities. These screening allowances distinguish large shifts from modest simulation noise and allow two printed hundredths near zero. Never infer significance from the margin. T250 uses whole-number rounding. No tolerance for sign reversals. Use least-squares slope on unsmoothed per-post means for growth. Interpret “constantly” at every shared post, “highest” strictly, and the tie in T236 at two printed decimals.
- Table 1 primary reading follows “final population” (p10 L888). Divide last-post state counts by 4,039 then average over runs. Also report combine_results cell 34 separately, summing across posts and dividing by received plus not received. Record origin and transient states omitted by the latter. Reach = spreader + disinterested. Table 2 uses combine_results cell 40 on final attributes averaged by ID, and separately report the mean of classified percentages across runs (L922,1013). Satisfaction by sign, low activity ≤.75, high ≥.90, high polarity absolute POV ≥.10. L811–815 excludes equality while Table 7 L1731–1737 places boundaries in the middle/low groups. Show that alternative too.
- Table 4 uses average series by post ordinal, Kruskal–Wallis on paired conditions as two samples, ε² = H/(combined length − 1). Use network_homophily, network_polarity, user_satisfaction and Morales net_polarization2 for exposure, patched network_polarization for tolerance (pp7–8 L664–750,755–776). Original tolerance stores root mean square instead, so block its Morales claims. No interpolation if posts differ. Table 5 uses final pol_inclination averaged per ID, matched by ID for two-sided paired t (report signed and compare magnitude), two-group one-way F and absolute mean difference divided by root mean sample variance. Follow statistical_tests.ipynb cells 31–39,45,50 using scipy.stats.kruskal, ttest_rel and f_oneway. Preserve table choices even if normality differs (pp11–12 L1165–1197,1373–1381). Table 3 L1141–1159 supplies cutoffs only.

## Step B (inference)

Full graph, six equally weighted issues, ordered posts without replacement, sequential cascades, half random aligned authors, scale factors 10 and .1, change capped at .20, stance in [−1,1] (pp5–7 L365–414,518–519,581–584,610–619,645–654, p15 L1691–1692). Keep notebook 50 steps per post, unspecified by paper. Tolerance H/M/L noncommitment 70/40/10% (p9 L862–870), indices 0/1/2 with bounds .3–1.7/.6–1.4/.9–1.1 and exposure off. Exposure N/L/M/H unrestricted/80/50/20% at medium tolerance (p11 L1087–1091). Map indices **0/3/2/1**, since absolute differences on [−1,1] use cutoffs off/1.6/1/.4 (Agent.py:131–137). Keep order of driver when running natively.

_Local command block omitted. The recorded conditions and results follow the source report._

Use fresh scratch per scale. Native executes source cells only. In drive.py the notebook assigns globals named k and i. Keep the requested seed and condition strings separate from those globals. The second path isolates one condition and seed and omits unused display imports. It is a reconstructed run, with random state reset at each condition. Output under results/new_results/SE and results/new_results_3/TOL uses results_KI.csv and final_data_KII.csv (concatenate decimal seed K and condition I). Validate lengths and completion even on exit zero. Missing optional imports can stop native execution. Original also expects ../../data/facebook_combined.txt, uses a removed NetworkX conversion, and lacks tolerance seed arguments. Do not call a patched result original.

Full runs likely exceed both limits. Nearly a billion agent-step records per seed-condition at 5,000 × 50 × 4,039, with models, states and graphs retained. Expect hours and many GiB (inference). Cap each at 1,800 s and 2 GB. On resource failure use first 64,32,16,8,4,2,1 posts in order, replacing the final argument 5000 on isolated calls. Take largest common complete prefix, all agents and steps. No prefix tests a final result or full trajectory distribution. Leave T1–21,30–193,219–250 unscored, no wider margins. Keep full input targets.

## Disagreements and patch map (inference)

- Paper experiment numbers reverse the notebooks. Both tolerance trees require absent posts_1.csv. The README names post_conf.csv, but create_initial_data cell 12 calls generate_posts(2000,6). No proof they match. Gap 193-3 withdrawn. Do not substitute. The released exposure pool is reported as 4,992 rows in RESULT.md, versus “≈5,000” and literal 5,000. L868 discards above 30%, whereas two-tail code retains rejection. No numeric curve coordinates for Figures 1–2.
- L999 says high tolerance has most disinterested agents, Table 1 has 23.65% high versus 28.75% medium. Table 4 N/L homophily H=5038.38 with p=.04 and polarity H=4 with p<.01 are incompatible with one-degree-of-freedom tails. Compare literally without transposing. L1387 and L1399 call the same exposure polarization contrast strong and relatively strong. Table 4 gives .43. Its .00 effects do not fit the blanket “moderate or weak” at L1400. Final-post wording L1368–1370 differs from per-post L1379. More positive users can coexist with lower mean satisfaction.
- No patch alters raw T194–218 or fixed initial T22–29. 193-1 changes graph loading and ID handling for all simulations. Verify graph node order against enumerated IDs (NetworkInformationDiffusionModel.py:42–45). 193-2 gates tolerance. 193-4,6,7,8,10,16,17 can affect all simulation targets through feedback, selection, runs and ordering. 193-11 directly concerns satisfaction, partly redundant with 193-4. 193-9,18 affect compatibility and saving. 193-13 affects tolerance polarization, 193-14 homophily only, including corresponding rank tests and signs. 193-5,12 withdrawn. 193-15 leaves statistical provenance unresolved. Label reranked Table 4 reconstructed.
