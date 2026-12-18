# Study 08 · What recovered after nuclear pore repair?

18 December 2026 · [Source data reanalysis](08-recovery.csv) · [Code](08-recovery.py) · [Decision record](../hypothesis-registry.md#h033)

## Decision

Prioritize nuclear import as a potentially reversible step in a subset of sporadic ALS models. The strongest evidence here concerns molecular recovery after abnormalities appear. The initiating cause, duration of recovery and benefit to people remain unknown.

[Study 07](07-timing.md) found weak evidence for a broad association between pore measurements and later RNA abnormalities across 128 lines. Here we ask a different question. When researchers increased POM121, a nuclear pore protein, did RNA measures differ from the comparison condition in the same cell lines? Five lines cannot establish how frequently the result applies across the larger cohort.

## What the original experiment shows

[Rothstein et al., 2025](https://www.nature.com/articles/s41467-025-62482-7) report starting POM121 overexpression on culture day 46 after molecular signs of TDP-43 dysfunction appeared. Figure 10 describes RNA measurements on day 67 after three weeks. The results text also discusses findings two weeks later. We use the figure legend for the RNA timing and avoid assuming simultaneous imaging. GFP is the comparison condition. These are parallel cultures, not repeated observations of individual neurons.

## Our check of the published workbook

For each measurement, compare each sporadic ALS line to the median of the five control lines under the corresponding condition. Count a line as closer only if the absolute distance under POM121 overexpression is strictly smaller than under GFP. Also repeat using the control GFP median throughout. The analysis uses the line labels within each panel. It does not map numbered labels back to the 128-line analysis.

**Fourteen of 18 TDP-43-related RNA measurements were closer in all five sporadic ALS lines under both reference choices.** These include five expression measurements and nine abnormal RNA products. ACTIN and POM121 RNA are the authors’ two negative controls and are tabulated separately in the CSV. The 18 measurements are correlated, and the number of sporadic lines is five.

| Selected measurement | Control GFP | Sporadic GFP | Control with POM121 | Sporadic with POM121 | Lines closer using matched controls |
|---|---:|---:|---:|---:|---:|
| STMN2 expression | 0.99 | 0.76 | 1.01 | 1.03 | 5/5 |
| Truncated STMN2 | 0.99 | 1.23 | 0.96 | 1.05 | 5/5 |
| UNC13A expression | 1.04 | 1.03 | 1.03 | 0.98 | 2/5 |
| UNC13A cryptic exon | 1.03 | 1.02 | 1.02 | 0.97 | 1/5 |
| Nuclear import reporter | 10.17 | 1.44 | 10.55 | 10.54 | 5/5 |
| CHMP7 localization measure | 0.53 | 7.94 | 0.34 | 7.51 | 3/5 |

Entries are group medians in the original assay scales. Comparisons across rows are inappropriate. The four exceptions were both UNC13A measurements and cryptic NUP188 and POLDIP3. All four already had small group median gaps under GFP (0.01–0.03). They offer little room to demonstrate recovery. A smaller distance is descriptive and does not prove equivalence, restored protein function or clinical improvement.

The nuclear import reporter moved near the control median while the nuclear CHMP7 signal remained far above controls. This is consistent with bypassing part of an injury pathway. It does not show that persistent CHMP7 is harmless or that natural resistance works this way.

## What remains unproven

- **Survival.** A [related CHMP2B study, Figure 5](https://doi.org/10.1186/s40478-024-01916-7) found improved resistance to glutamate-induced injury. Baseline cell death was undetectable in those cultures. A different intervention under imposed stress cannot establish survival benefit from restoring POM121.
- **Natural resistance.** A targeted search for Onuf’s or oculomotor neurons with matched inclusion burden and cryptic RNA did not identify a direct test of [H032](../hypothesis-registry.md#h032). This model lacks that anatomical comparison.
- **Selection and durability.** The original methods describe enrichment for cells expressing the constructs. The surviving population could differ by condition. No comparison here tracks the same cells through later loss of function or withdrawal of support.

## Next decision

Look for independent sporadic donor lines with verified impairment before intervention, then joint follow-up of transport, abnormal RNA, neuronal activity and survival under baseline conditions. Prioritize late functional outcomes over adding more RNA targets. If molecular recovery occurs without improved function or survival in a model with measurable decline, downgrade [H033](../hypothesis-registry.md#h033) while retaining the molecular observation. A culture with no measurable decline cannot resolve that question.

## Reproduce

Download the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12318032.1/41467_2025_62482_MOESM10_ESM.xlsx). With Python 3.10+ and openpyxl, run `python 08-recovery.py` in the input directory. The script checks the file hash, panel order, condition headers and line labels for Figure 10 and supplemental Figures 19 and 20. It writes all 22 rows beside the script. OE means POM121 overexpression. CE denotes cryptic exon. Each gap is the absolute difference between group medians. Distances are rounded to ten decimals before counting strict improvements to avoid floating-point ties. A separate pandas calculation verified Figure 10 medians and both line counts.
