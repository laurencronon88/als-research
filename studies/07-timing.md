# Study 07 · How much of the timing evidence holds up?

18 December 2026 · Exploratory sensitivity analyses and human tissue review

**Decision.** Give less weight to the three-donor LAMP2 pattern. Keep the nuclear pore sequence scoped to cultured neurons. Investigate how well relatively spared neurons process RNA when they already carry TDP-43 inclusions.

## Can one cell change the clearance result?

[Study 06](06-clearance.md) compared normalized LAMP2 signal in cells with mild inclusions (MLD) against cells without overt inclusions (NON). [Guise et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10926001/) scored TDP-43 in an adjacent section through part of each cell. An inclusion elsewhere could escape detection. Normalizing by total peptide signal also means a relative difference need not represent an absolute loss.

We moved each measured cell once between NON and MLD within donor, restoring its original label before the next scenario. We excluded moves that emptied a group. This tests a different concern from omitting a cell.

| ALS donor | Original mild vs none | Range after one move | Moves reversing direction |
|---|---:|---:|---:|
| 1 | −11.8% | −23.0% to +10.5% | 7 of 13 |
| 3 | −43.9% | −51.3% to −35.2% | 0 of 12 |
| 4 | −8.3% | −33.1% to +55.2% | 8 of 17 |

Only donor 3 retained a lower median in every scenario. Restricting moves to possibly missed inclusions (NON to MLD) reversed donor 1 in four of eight scenarios. Donor 4 had only one NON cell and could not support that check. These counts describe hypothetical scenarios. They do not estimate error rates. The labels in the source remain unchanged. Sporadic status is unverified. Total LAMP2 cannot determine LAMP2A-specific clearance.

## Does the pore association extend beyond STMN2?

We revisited the same 128 lines explicitly labeled sporadic ALS in [Study 03](03-line-analysis.md), using Figures 3 and 8 of [Rothstein et al.](https://www.nature.com/articles/s41467-025-62482-7). We compared day 32 POM121 spots with day 60 RNA outcomes, adjusting for day 18 CHMP7 and POM121 and the corresponding day 32 RNA measure.

| Day 60 outcome | Partial rank correlation | Pointwise 95% bootstrap interval |
|---|---:|---:|
| Truncated STMN2, original endpoint | −0.235 | −0.384 to −0.067 |
| Mean rank across the 11 remaining RNA measurements | −0.151 | −0.302 to +0.021 |

Nine of the other eleven estimates were negative. NUP188 and POLDIP3 were positive. The combined estimate is compatible with zero. Its weaker magnitude does not establish a difference between endpoints. These correlated measurements share lines and laboratory conditions. The intervals do not account for multiple testing. There is no independent replication here.

For each day, rank the 11 measurements separately across lines, average each line’s ranks and rank that average. This exploratory summary has no clinical threshold. Regress ranked predictor and outcome separately on the ranked adjustment variables plus an intercept, then correlate residuals. Resample whole lines 2,000 times with replacement, recalculating ranks and reporting percentile bounds. The new seed and resample count explain small interval differences from Study 03. No direct clearance measure was available in these comparisons.

## Can relatively spared neurons carry pathology?

- [Eleven sporadic ALS cases and five controls](https://pmc.ncbi.nlm.nih.gov/articles/PMC3922781/), Figures 4–7. In the five advanced cases, Onuf’s neuron counts in sampled sections were 47.2% lower than controls, compared with 78.0% lower in the dorsolateral group. Cell body size was relatively preserved despite early shape changes consistent with dendritic retraction. These are differences between groups at autopsy.
- [A separate 36-case ALS series](https://pmc.ncbi.nlm.nih.gov/articles/PMC4384652/), Figure 2. Six cases showed mild phosphorylated TDP-43 aggregates in Onuf’s neurons without detectable local neuronal loss. The studies disagree on detectable loss. Different sampling and severity measures preclude pooling. This series is not restricted here to confirmed sporadic cases.
- [Oculomotor neurons](https://pubmed.ncbi.nlm.nih.gov/22257502/) contained phosphorylated TDP-43 inclusions in 13 of 27 sporadic ALS cases and 18 of 112 people with other disorders. These are case counts. Age and other pathology complicate interpretation.

[H032](../hypothesis-registry.md#h032) asks whether relatively spared neurons retain better RNA processing at a similar burden of TDP-43 pathology. Compare within donor and region where possible, restrict to overlapping pathology levels, and account for baseline subtype differences in controls. Compare nuclear TDP-43 and cryptic RNA alongside aggregate burden. Preserved cell counts with equally impaired splicing would weaken this specific hypothesis. Survival bias could still obscure the most vulnerable neurons. No reviewed dataset here establishes whether clearance or splicing changes first.

## Reproduce

- Run [07-labels.py](07-labels.py) using the [Study 06 workbook and dependencies](06-clearance.md#reproduce). [Results by direction](07-labels.csv) report 100 × (MLD median / NON median − 1).
- Run [07-panel.py](07-panel.py) using the two original workbooks and dependencies in [Study 03](03-line-analysis.md). [All estimates](07-panel.csv) include every RNA endpoint. Both scripts check input hashes and write results beside the script.
