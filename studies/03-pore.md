# H026 · Can existing RNA profiles show nuclear pore protection?

15 December 2026 · Exploratory feasibility analysis

**Decision** Keep [H026](../hypothesis-registry.md#h026) active at low confidence. Higher POM121 and SUN1 RNA in eye-movement neurons also appears in a separate control series. The direction alone cannot distinguish an ALS-specific response from normal regional differences. No inference about protection or treatment follows.

## Two separate comparisons

| Gene | ALS case 1 ratio | Case 2 | Case 3 | Control spinal median CPM | Control oculomotor median CPM |
|---|---:|---:|---:|---:|---:|
| CHMP7 | 1.38 | 0.82 | 0.75 | 9.35 | 17.92 |
| POM121 | 1.96 | 1.27 | 1.33 | 6.36 | 12.88 |
| SUN1 | 3.00 | 1.19 | 3.25 | 8.37 | 18.09 |

- [ALS series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115130) · Divide each donor's oculomotor RPKM by their mean spinal RPKM. A ratio above one indicates higher oculomotor RNA abundance. Three cases contributed both regions. Case 1 contributed two spinal samples. Using either spinal sample alone leaves the direction unchanged for all three genes. [Supplementary Table S1 uses different case numbers and lacks family history](03-line-analysis.md#natural-resistance-remains-open), so these are ALS observations of uncertain subtype.
- [Control series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE93939) · Divide each count by its column total and multiply by one million. Average replicate samples within each donor and region before taking the median. Seven donors contributed spinal samples and twelve contributed oculomotor samples. No donor contributed both regions. Onuf samples are excluded.
- These studies use different scales and sampling designs. Do not pool them or calculate a disease effect from this table. Cell identity, tissue quality and processing could all contribute. The comparisons are descriptive and do not establish that any difference is reliable in the wider population.

## Next decision

The [CHMP7 work](https://pubmed.ncbi.nlm.nih.gov/34321318/) concerns protein localization and pore injury. Total RNA measurements cannot establish either. This targeted search found no verified same-donor sporadic ALS comparison covering all of the following. Ask tissue investigators for aggregate coverage before pursuing further analyses.

1. How many confirmed sporadic ALS donors and controls have both spinal and oculomotor tissue?
2. In those donors, are nuclear CHMP7, nuclear envelope POM121 and a functional TDP-43 readout such as abnormal STMN2 processing available in the same neurons?
3. Can the study separate baseline regional differences from ALS-associated changes using comparable measurements, overlapping batches and consistent spinal levels?

Less pore injury and fewer splicing errors in relatively spared neurons after accounting for control differences would support resistance. Comparable injury despite preserved function would shift attention toward resilience downstream. Postmortem tissue alone cannot establish which event came first.

## Reproduce

Use Python 3.10+ with openpyxl. Download both family SOFT archives and both expression files into one folder, retaining original names.

- ALS [metadata](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115130/soft/GSE115130_family.soft.gz) and [RPKM](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115130/suppl/GSE115130_GEO_ALS_RPKMS_SC_OMN.txt.gz)
- Control [metadata](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE93nnn/GSE93939/soft/GSE93939_family.soft.gz) and [counts](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE93nnn/GSE93939/suppl/GSE93939_GEO_counts_human_LCM.xlsx)

From that folder run the [script](03-pore.py) with Python. It prints donor counts and control summaries and writes [paired values](03-pore.csv) beside the script. Donor numbers are scoped to each series.
