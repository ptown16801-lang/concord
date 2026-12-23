# XV-1

| Report | Row | Verdict | Evidence |
|---|---|---|---|
| R-GOV-324 | A1.10 | confirmed | The correction resolves the flag. GOV-324, p. 3 specifies visibility after the experiment. The notebook orders moderation actions by time, applies removals and approvals, and exports comments under a different filename from the one the R model uses. Its query sets only a start date. (inference) The cutoff for the model's visibility measure remains unclear. `R Science Experiment Analysis (Peek Point).ipynb:269-275` `R Science Experiment Analysis (Peek Point).ipynb:1032-1044` `R Science Experiment Analysis (Peek Point).ipynb:1372-1376` `papers/r_science_2016/science_analysis_final_paper-08.2018.R:32-39` `papers/r_science_2016/science_analysis_final_paper-08.2018.R:76-78` |
| R-GOV-324 | GOV-324-C26 | confirmed | The correction resolves the flag. GOV-324-C26 specifies end-of-study visibility. The notebook groups actions by comment ID, retrieves the author from the moderation record, restores visibility on approval, and associates comments with posts through their link IDs. (inference) The partly verdict reflects those implemented steps and the open question of when visibility was measured in the paper's dataset. `R Science Experiment Analysis (Peek Point).ipynb:1016-1044` `R Science Experiment Analysis (Peek Point).ipynb:1294-1307` `R Science Experiment Analysis (Peek Point).ipynb:269-275` `papers/r_science_2016/science_analysis_final_paper-08.2018.R:32-39` |

## Summary

Confirmed 2, wrong 0, unsupported 0, overstated 0, missed 0.
