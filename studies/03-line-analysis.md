# CHMP7, nuclear pores and RNA processing in 128 sporadic ALS cell lines

15 December 2026 · Exploratory secondary analysis of [Rothstein et al., 2025](https://www.nature.com/articles/s41467-025-62482-7)

**Result** Lines with a higher nuclear-to-cytoplasmic CHMP7 ratio on culture day 18 tended to have fewer POM121 spots on day 32. Among lines with comparable early measures, higher day 32 POM121 counts were modestly associated with less truncated STMN2 RNA on day 60. These associations concern cultured neurons. They do not measure survival, clinical decline or natural protection in a person.

## What could bring CHMP7 into the nucleus?

Two published mechanisms could coexist.

- [SUN1 and nuclear entry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10766250/) · In sporadic ALS models, altered nuclear pore permeability and SUN1 were implicated in increased CHMP7 entry. The origin of the barrier change remains unresolved.
- [SmD1 and RNA processing](https://doi.org/10.1016/j.neuron.2024.10.007) · A separate study found that disrupting the machinery that prepares RNA for splicing can shift CHMP7 into the nucleus. The authors reported lower SmD1 RNA in ALS-derived motor neurons. Restoring SmD1 in sporadic ALS cultures improved CHMP7 localization and STMN2 processing. See [figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12380415/). Selected experiments were small. This study did not establish what first lowered SmD1 in people.

An early problem with splicing machinery could therefore precede pore damage, while later TDP-43 dysfunction could cause additional splicing errors. The two types of RNA processing defect need separate measurements. The analysis below does not measure SmD1 or SUN1 and cannot choose between these explanations.

## Reanalysis of published measurements

The source study identified the timing of these changes. We selected those endpoints after reading the paper. The following correlations are our calculations on the same data, not independent replication.

| Earlier and later line-level measures | Rank correlation | 95% bootstrap interval |
|---|---:|---:|
| CHMP7 day 18 and POM121 day 32 | −0.589 | −0.699 to −0.448 |
| Same, accounting for day 18 POM121 | −0.588 | −0.699 to −0.448 |
| CHMP7 day 18 and truncated STMN2 day 60 | +0.319 | +0.135 to +0.481 |
| POM121 day 32 and truncated STMN2 day 60 | −0.354 | −0.501 to −0.189 |
| Same, accounting for day 18 CHMP7 and POM121 | −0.222 | −0.376 to −0.057 |
| Same, also accounting for day 32 truncated STMN2 | −0.235 | −0.389 to −0.071 |

POM121 spots are an imaging measure of a nuclear pore component. Truncated STMN2 is an RNA processing readout associated with impaired TDP-43 activity. Neither alone establishes that a neuron is healthy. After adjustment, the association is smaller. Removing one line at a time kept the last estimate between −0.255 and −0.213. A shared difference in culture quality, cell composition, maturation or batch could explain part of this pattern.

### Sample and method checks

- Figure 8 provides nuclear-to-cytoplasmic CHMP7 and POM121 spot measurements. Figure 3 provides truncated STMN2. Use the same line identifier across figures. Observations at different culture days need not represent the same individual neuron.
- Both figures have 180 distinct line identifiers. The metadata workbook matched 179, of which 128 explicitly carried the sALS label. Exclude the unmatched line without assigning it a diagnosis. The paper reports 129 sporadic lines. This discrepancy concerns our join and does not by itself establish an error in the publication.
- Analyze line summaries using Spearman correlation. For partial correlations, remove the linear contribution of the specified ranked covariates from both ranked variables and correlate residuals. Adjustment does not identify a causal pathway. The last row is a post hoc sensitivity check.
- Use 3,000 line-level bootstrap draws with replacement, recomputing ranks and taking percentile limits. These intervals assume independent lines, are unadjusted for multiple comparisons and omit uncertainty within each line. Line independence beyond source labels was not verified. Cross-check all six coefficients with the inverse rank correlation matrix for each subset of variables.
- [Download the metadata](https://pmc-oa-opendata.s3.amazonaws.com/PMC12318032.1/41467_2025_62482_MOESM4_ESM.xlsx) and [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC12318032.1/41467_2025_62482_MOESM10_ESM.xlsx). Keep the original file names. From that directory run the [Python script](03-lines.py) with Python 3.10+, openpyxl, NumPy and SciPy. It verifies both file hashes and regenerates the [aggregate results](03-lines.csv) beside the script.

## Natural resistance remains open

The [earlier three-case analysis](03-pore.md) measures RNA in human tissue. The [original supplement, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7181443.1/401_2020_2133_MOESM1_ESM.doc) numbers ALS tissue cases 20–27, while GSE115130 uses 1–8. The table lacks family history. We cannot establish a crosswalk or confirm sporadic status. Do not transfer the cell-line diagnosis labels to that cohort.

**Next decision** · Seek independent paired spinal and oculomotor measurements in confirmed sporadic ALS and controls. Compare nuclear CHMP7 at similar SmD1 levels, then compare pore-localized POM121 at similar nuclear CHMP7 levels. Less nuclear CHMP7 would favor resistance to accumulation. Better preservation of POM121 at the same CHMP7 burden would instead suggest resistance to subsequent injury. Require adequate overlap, matching by donor and a functional readout before interpreting either pattern. If control differences explain the apparent advantage, lower the priority of H026.
