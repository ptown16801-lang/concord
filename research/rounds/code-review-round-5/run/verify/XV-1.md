# XV-1

| Report | Row | Verdict | Evidence |
|---|---|---|---|
| R-GOV-193 | A1.22 | confirmed | The correction resolves the flag. [paper] Table 2 gives 1.31% highly polarized users for both no and low selective exposure. [export] The saved notebook table and CSV give 1.31% and 2.35%, respectively. [code] The comparisons put both POV boundaries in the high group, include neutral users in the middle group, and emit satisfaction counts in zero, positive, negative order. Table 7 places the POV boundaries in the low group. GOV-193, p. 8, p. 10, p. 15. `combine_results.ipynb:596-607` `combine_results.ipynb:790-798` `results/table_2.csv:1` `results/table_2.csv:6-7` |
| R-GOV-193 | A1.24 | confirmed | The correction resolves the flag. [export] The low-versus-none comparison gives H = 4.001361 and p = 0.045464. [paper] Table 4 gives H = 4.00 and p < 0.01 for polarity. The printed p-value falls below the paper’s 0.05 significance threshold. The three saved H values align with the published polarity comparisons after rounding (inference). [code] The adjoining test selects homophily and calculates epsilon-squared. GOV-193, p. 11, p. 12. `statistical_tests.ipynb:443-467` `statistical_tests.ipynb:476-510` |
| R-GOV-193 | B7 | confirmed | The correction resolves the flag. [code] The SE driver joins seed and condition to form the run identifier. Both writers receive it, and the final-state writer appends the condition again. [export] For seed 1 and condition 0, the trajectory has suffix 10 and the final state has suffix 100. The trajectory header and first two rows also show the positional index, author, topic and stance. `Exp1_SE.ipynb:407-419` `Exp1_SE.ipynb:445-453` `Exp1_SE.ipynb:554-560` `Exp1_SE.ipynb:576-584` `results/SE/results_10.csv:1-3` `results/SE/final_data_100.csv:1` |

## Summary

Confirmed 3, wrong 0, unsupported 0, overstated 0, missed 0. All three V-1 flags are resolved.
