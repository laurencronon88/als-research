# Study 11 · What separates lines with similar nuclear pore changes?

19 December 2026 · [Reanalysis code](11-transport.py) · [Aggregate results](11-transport.csv) · [Source paper](https://www.nature.com/articles/s41467-025-62482-7)

**The sharper difference was in where TDP-43 was located.** Among 30 sporadic ALS lines without an above-control CHMP7 ratio at any sampled time, two groups showed similar median declines in POM121 spots. Their nuclear-to-cytoplasmic TDP-43 ratios changed quite differently. This comparison raises a question about retention of TDP-43 after pore injury. It cannot identify an initiating cause or show that one group survives longer.

## Same cohort, different measurements

[Study 10](10-exceptions.md) grouped lines by CHMP7 and repeated abnormal RNA products from Figure 3. Here we compare Figure 8 imaging, Figure 1 gene expression and Supplemental Figure 17 coverage. We chose these comparisons after inspecting the data. They are neither independent validation nor a test in patients.

| Measurement | Repeated RNA signals | Other lines without high CHMP7 | High CHMP7 at least once |
|---|---:|---:|---:|
| Sporadic ALS lines | 12 | 18 | 98 |
| Median change in POM121 spots, days 18–32 | −28.07% | −30.02% | −52.68% |
| Median change in Ran nuclear/cytoplasmic ratio, days 18–46 | −64.31% | −53.91% | −61.87% |
| Median change in TDP-43 nuclear/cytoplasmic ratio, days 32–60 | −26.60% | −4.75% | −26.23% |
| TDP-43 ratio fell more than 20% | 11/12 | 2/18 | 80/98 |
| TDP-43 ratio below day 46 control minimum | 12/12 | 4/18 | 98/98 |
| STMN2 expression below day 60 control minimum | 12/12 | 0/18 | 97/98 |
| Exact line match in CHMP7 treatment table | 0/12 | 0/18 | 25/98 |

Values are medians of within-line percentage changes. Days refer to culture age. The imaging measurements are line averages from separate observations. A lower ratio can reflect nuclear loss, cytoplasmic gain or both. POM121 counts cannot capture every aspect of pore function. The two groups were not individually matched, and Ran changes differed.

## Why the RNA measurement matters

All 12 lines had low STMN2 expression at day 60, but only four had repeatedly high truncated STMN2 in Study 10. The assays measure different RNA products with different time rules. Low expression alone does not diagnose a particular splicing error. All 12 also had low ELAVL3 expression. Neither ACTIN nor POM121 RNA fell below the day 60 control minimum in either of the two comparison groups. This narrows a simple explanation involving reduced expression of everything measured, while leaving maturation, cell composition and batch effects open.

The 18 comparison lines did not meet the repeated RNA rule. Seven still had low TDP-43 ratios on day 60. Calling them naturally protected would overstate the evidence.

## An unanswered treatment question

The [authors](https://www.nature.com/articles/s41467-025-62482-7) report molecular recovery following CHMP7 reduction in a subset. All 25 identifiable sporadic lines in Supplemental Figure 17 were in the high CHMP7 group under our rule. The other 19 entries are controls or C9orf72 lines. No exact match to either comparison group appeared. Absence from this table says nothing about response or why a line was selected. The separate POM121 experiment in [Study 08](08-recovery.md) uses generic labels, so we cannot assign those lines to these groups.

## Checks and next decision

- Restricting to lines below the day 46 control minimum for Ran left 11 and 13 lines respectively. Median TDP-43 changes were −26.80% and −4.43%. This is a restriction, not matching for severity.
- Reclassifying Study 10 groups using the 95th control percentiles left 8 and 16 lines, with median changes of −26.12% and −5.55%. The small groups and exploratory cutoffs limit generalization.
- Median age at collection was 57 and 61 years respectively. Donor age does not measure cellular aging. These tables do not directly measure mitochondrial output, DNA repair, calcium handling or protein clearance. [Answer ALS](https://pmc.ncbi.nlm.nih.gov/articles/PMC8825283/) is a candidate for additional molecular data. No linked external measurements were verified here.
- Prioritize independent comparisons with similar POM121 and Ran trajectories. Ask whether the TDP-43 difference remains after accounting for starting levels, maturation and batch. If it disappears, prioritize general transport severity over a specific TDP-43 retention mechanism. Require survival measurements before inferring protection.

## Reproduce

Run `python 11-transport.py` with Python 3.10+, NumPy and openpyxl using the two original [Study 03 workbooks](03-line-analysis.md). The script verifies hashes and reproduces the Study 10 join of 128 sporadic lines and 33 controls. One unclassified line remains excluded. High CHMP7 means above the same-day control maximum on any of five days. Repeated RNA signals require at least two of the same 12 products above control maxima on days 46 and 60.

In the CSV, 1, 0.975 and 0.95 identify the grouping quantile. Low counts use same-day control minima. The low Ran restriction uses the original groups. Rows overlap. Percentages are 100 × (later / earlier − 1) within line, then summarized. Exact identifiers were used internally and only aggregates are exported. A separate pandas extraction verified the main medians, STMN2 counts and treatment coverage.
