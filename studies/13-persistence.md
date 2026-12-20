# Study 13 · What persists after exposure, and what can recover?

19 December 2026 · [Study 12](12-pesticides.md) · [RNA analysis](13-persistence.csv) · [Code](13-persistence.py)

**Decision.** Follow the chlorpyrifos lead as an unresolved exposure hypothesis. None of the studies reviewed establishes progressive TDP-43 dysfunction after chlorpyrifos exposure stops in human sporadic ALS motor neurons. A separate analysis below asks whether an RNA repair target appears consistently in a published sporadic ALS panel. That panel has no verified pesticide exposure information.

## What outlasted exposure?

| Evidence | Observation | What it cannot tell us |
|---|---|---|
| [Hernandez et al., 2015](https://pubmed.ncbi.nlm.nih.gov/25614231/) | In rats, transport of an imaging tracer along the optic nerve was impaired 30 days after repeated chlorpyrifos exposure ended. A single exposure showed no significant effect. | The optic nerve is a visual pathway. This does not measure motor neuron loss, TDP-43 or exposure during recreation. |
| [Terry et al., 2003](https://pubmed.ncbi.nlm.nih.gov/12649392/) | In rats, transport deficits were detectable up to 20 days later. The spatial learning deficit was no longer detected after a 14-day interval. | Different endpoints can recover differently. The studies share an investigator and do not establish progressive injury. |
| [Rat hippocampal cultures](https://pubmed.ncbi.nlm.nih.gov/19801823/) | Injury became evident after withdrawal. Increasing ERK pathway activity reduced injury in this model. | Protection against delayed injury does not demonstrate reversal of established ALS. |
| [Carbaryl poisoning case](https://pubmed.ncbi.nlm.nih.gov/3037439/) | One patient developed peripheral neuropathy after severe poisoning and improved over months. | This is a different chemical, exposure setting and diagnosis. It cannot establish an ALS association. |
| [Manufacturing worker cohort](https://pubmed.ncbi.nlm.nih.gov/14985514/) | Among 113 participants at baseline, 111 returned after one year. Nerve conduction changes did not differ significantly between groups despite biomarker differences. | A one-year peripheral nerve comparison cannot exclude long-latency disease. It was not a withdrawal study. |

Stopping application does not guarantee that biological exposure immediately stops. In a [longitudinal agricultural study](https://pubmed.ncbi.nlm.nih.gov/23321857/), differences in urinary and blood markers persisted for weeks after spraying ended. Slow recovery, continued environmental contact, retained compounds and self-sustaining injury need separate evidence. A single abnormal follow-up cannot distinguish them.

## The closest direct TDP-43 evidence

[Thorne et al., 2024, conference abstract HCB-27](https://doi.org/10.1080/21678421.2024.2403302) reported increased cytoplasmic TDP-43 in human stem-cell-derived neural precursor cells exposed to chlorpyrifos. The finding is preliminary. The report also describes reduced viability. It does not establish that the localization change persisted after exposure or impaired RNA processing.

[The same group’s 2025 conference abstract, BS-O-MP006](https://2025.pactalscongress.com/rails/active_storage/blobs/redirect/eyJfcmFpbHMiOnsibWVzc2FnZSI6IkJBaHBBbk1LIiwiZXhwIjpudWxsLCJwdXIiOiJibG9iX2lkIn19--6126b535e24d3567c035e40e5a6e3574a4fa7742/PACTALS%202025%20Abstract%20Book.pdf#page=29) describes changes in TDP-43 and FUS localization with organophosphate and organochlorine compounds. The results are grouped by chemical class. This is not independent chlorpyrifos replication.

An [independent transient stress model](https://pmc.ncbi.nlm.nih.gov/articles/PMC11341010/) connects other cellular stress to persistent RNA abnormalities and delayed injury in susceptible neurons. That offers a rationale for H004, but the stressors and genetic backgrounds differ. No reviewed study connects the entire sequence in the same human motor neurons.

## A recovery result with a measurable limitation

[A 2026 Nature study](https://www.nature.com/articles/s41586-026-11256-2) showed that correcting a specific UNC13A splicing error restored synaptic communication in human neuronal models of TDP-43 loss. That is functional evidence in cells. It does not establish a pesticide treatment or clinical benefit.

We asked whether the corresponding UNC13A cryptic exon signal was repeatedly elevated in the [Rothstein et al. sporadic ALS panel](https://www.nature.com/articles/s41467-025-62482-7). The authors already reported no clear UNC13A change. Our contribution is a threshold sensitivity check across 12 measured outcomes.

| Day-specific control cutoff | UNC13A above cutoff on day 46 | Day 60 | Both days | Truncated STMN2 on both days |
|---|---:|---:|---:|---:|
| Maximum | 0 | 3 | 0 | 61 |
| 97.5th percentile | 5 | 9 | 0 | 71 |
| 95th percentile | 5 | 9 | 0 | 74 |
| 90th percentile | 12 | 9 | 0 | 82 |

Counts are out of 128 sporadic lines. At the 90th percentile, the two sets of UNC13A outliers did not overlap. These are correlated checks on one dataset. Strict cutoffs, rounded values, assay sensitivity, transcript degradation, cell composition and the extent of TDP-43 depletion can all affect detection. A low signal cannot establish that a person lacks the defect or would not respond. The two genes cannot be ranked as treatments by these counts.

**Research priority.** Verify the specific RNA error and protein deficit in the same cells before inferring that a targeted rescue will generalize. Keep [H008](../hypothesis-registry.md#h008) on hold for clinical analysis. For exposure persistence, prioritize follow-up after documented clearance with linked TDP-43 localization, RNA function and subsequent survival. Evidence of continued deterioration after clearance would strengthen the case for a self-maintaining process. Recovery of transport and RNA processing would weaken it.

## Reproduce

Run `python 13-persistence.py` with Python 3.10+, NumPy and openpyxl using the [original Study 03 workbooks](03-line-analysis.md). Use Figure 3 and the same 128 explicitly labeled sporadic lines and 33 controls. One unmatched line remains excluded. Each comparison uses values strictly greater than the same-day control quantile with linear interpolation. CE denotes cryptic exon. Repeated means the same line exceeded the cutoff on days 46 and 60. Day 32 is descriptive. Control counts reuse the reference group. A separate pandas calculation verified the sporadic line counts across all 48 rows. The observations are line averages, not repeated measurements of the same cell.

This targeted review covered chlorpyrifos, carbaryl, exposure cessation, delayed injury, recovery, axonal transport, TDP-43 and RNA repair. Several reports were available as abstracts. No family-specific exposure or causation is inferred.
