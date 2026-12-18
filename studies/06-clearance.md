# Study 06 · Does clearance falter before TDP-43 loses function?

17 December 2026 · [Code](06-clearance.py) · [Donor summaries](06-clearance.csv) · [Study 05](05-assembly.md)

**Sensitivity update, 18 December.** [Study 07](07-timing.md) found that reclassifying one cell can reverse the LAMP2 comparison in two of three donors.

**Timing remains unresolved.** The earliest visible inclusions already occur in neurons that may have lost TDP-43 function. A comparison against cells without visible inclusions cannot reliably identify the first molecular change.

## What was measured in sporadic ALS?

[Garrigos et al., Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13014841/#Fig7) found low LAMP2A staining alongside loss of nuclear TDP-43 and cytoplasmic deposits, including fine granules. Even this early-looking pattern already involves abnormal TDP-43. Figure 8 compares spared and vulnerable neurons at autopsy. Neither figure measures the speed of substrate degradation over time.

[Cell and isolated lysosome experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC7040037/) support the ability of chaperone-mediated autophagy (CMA) to degrade TDP-43. Aggregation also disturbed lysosomes in that model. Either direction or a feedback loop is plausible. Model evidence cannot order events in sporadic ALS.

## Independent protein comparison

I reanalyzed [Table S3 of the single-cell proteomics study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10926001/), also used in [Study 04](04-smd1.md). This is independent of the Garrigos tissue report. It includes 75 spinal motor neurons from three ALS donors and 25 from two controls. Family history is unverified here. This is supporting ALS evidence only. The dataset does not identify paired Onuf and neighboring neurons.

The question was whether the LAMP2 signal was already lower with mild visible TDP-43 inclusions. The table shows median normalized abundance in millions of instrument units. Each column samples different cells at autopsy. There is no follow-up over time.

| ALS donor | No overt inclusions | Mild | Moderate | Severe | Mild vs none | Observed cells, none / mild |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.175 | 1.037 | 0.916 | 1.231 | −11.8% | 8 / 5 |
| 3 | 1.964 | 1.103 | 0.880 | 1.157 | −43.9% | 6 / 6 |
| 4 | 4.664 | 4.278 | 4.327 | 4.592 | −8.3% | 1 / 17 |

- LAMP2 was measured in 93 of 100 cells. The two control medians were 1.628 and 5.945 million. Large donor differences make a pooled threshold misleading.
- Only donors 1 and 3 have multiple observations in both comparison groups. Removing any single observed cell from either group preserves the direction in those two donors. This checks sensitivity to one cell, without increasing the number of independent donors.
- No donor showed a continuous fall across all four categories. Using the median of within-cell LAMP2/LAMP1 signal ratios instead, the mild-versus-none differences were +43.3%, −15.6% and −47.7%. LAMP1 also varies and observations with missing partners drop out. This is a sensitivity check, not a validated correction for lysosome number.
- The workbook reports LAMP2 at the protein group level. It cannot isolate LAMP2A activity. HSPA8 changed in mixed directions. SQSTM1 medians rose by 6.8%, 4.0% and 0.3%, which cannot establish slower degradation. PSMB5 was missing in donor 4's sole inclusion-free cell. Neither GEMIN4 nor GEMIN8 had an exact symbol match in this sheet.

## Why the reference cells matter

The [source study, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10926001/#F2) reports loss of canonical STMN2 RNA even in motor neurons without apparent TDP-43 inclusions. [An independent tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914926/) links early nuclear pathology to abnormal STMN2 processing. A neuron labeled NON may already be functionally impaired.

Keep [H031](../hypothesis-registry.md#h031) at low confidence. To distinguish the timing hypotheses, prioritize longitudinal sporadic donor data that pair a direct CMA degradation readout with TDP-43-dependent RNA processing in the same lines. A reproducible CMA decline while splicing remains intact would support clearance first. Earlier splicing defects with preserved CMA would favor the reverse order. If both change between the same visits, leave timing unresolved. Even a consistent lead would require further evidence to establish causation.

## Reproduce

Download [the original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10926001.1/NIHMS1961509-supplement-3.xlsx) and run `python 06-clearance.py` in its directory with Python 3.10+ and openpyxl. The script checks the file hash and reads HCMP_1unique_NormAbund. CTL denotes controls. NON, MLD, MOD and SEV denote absent overt, mild, moderate and severe neuronal cytoplasmic inclusions. Missing measurements are excluded. Leave-one-out ranges require at least two observations. Percent differences equal 100 × (mild median / NON median − 1). No significance tests. All 84 medians including missing values were independently checked with pandas.
