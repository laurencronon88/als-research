# Can a public sporadic ALS dataset explain why neurons lose microRNAs?

14 December 2026 · Secondary review and sample metadata analysis

**Decision** Use GSE179819 to assess feasibility of comparing extracellular signals. It cannot tell us whether a motor neuron produced less RNA, processed it less efficiently, released more or degraded it faster. We found no verified dataset in this review with all the necessary measurements. No expression values were analyzed.

## The missing measurement

[Emde et al., figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4641530/) compared lumbar motor neurons from eight sporadic ALS donors and nine controls. They found a broad reduction in microRNAs, with miR-9 and miR-124 supported by tissue staining. Nearby tissue depleted of motor neurons and a separate neuronal population did not show the same broad pattern. The investigators attempted to measure precursor microRNAs in the human laser-captured material but could not reliably detect them. An undetected precursor cannot be scored as zero.

[An integrated neuronal and exosome study](https://pubmed.ncbi.nlm.nih.gov/35286466/) examined both compartments in donor-derived motor neurons. Its neuronal comparison involved familial ALS. It provides a precedent for the comparison, without resolving it in sporadic disease.

## A different human dataset

[The GSE179819 investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC8586523/) studied extracellular vesicles from 15 people with sporadic ALS and 16 controls. Eleven ALS participants contributed serum, frontal cortex and spinal cord. Serum was collected during life and tissue after death. The authors reported a general tendency toward lower vesicle microRNA signals in ALS brain and spinal tissue and higher signals in serum. That pattern cannot establish a transfer between compartments or a change in either specific microRNA under study.

## Independent check of assay layout

The [series index](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE179819) lists 60 samples. We verified group and cartridge for 52 from the individual GEO records. Eight sample pages were unavailable during review. Their fields remain blank in the [source inventory](GSE179819.csv). Counts below describe samples, not independent donors.

| Source | Listed | Verified | Unresolved | Cartridges with both groups in verified records |
|---|---:|---:|---:|---|
| Spinal cord | 18 | 16 | 2 | None. Cartridge 1 had 10 ALS samples and cartridge 2 had 6 controls. |
| Frontal cortex | 20 | 18 | 2 | Cartridge 3 had 6 ALS and 5 control samples. |
| Serum | 22 | 18 | 4 | Cartridge 5 had 3 ALS and 6 control samples. |

The [submitted processing notes](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM5434690) describe normalization and adjustment for batch effects across five kits. Within the verified spinal subset, a model with separate disease and cartridge terms cannot distinguish their effects. The two missing records could change that conclusion. A model borrowing information across tissues would depend on additional assumptions about shared cartridge effects. This audit does not establish that the published findings are artifacts.

### Reproduce or complete the audit

Run `node studies/audit-vesicles.mjs` from the repository root. To check against the full deposit, obtain the [GEO family SOFT archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE179nnn/GSE179819/soft/GSE179819_family.soft.gz) and run `node studies/audit-vesicles.mjs GSE179819_family.soft.gz`. The optional input fills missing entries in memory and rejects disagreements. Verify discrepancies against GEO before changing the inventory. Do not infer donor identity from tissue label suffixes.

### Next decisions

1. Resolve the eight missing entries. Without a shared spinal cartridge, leave the within-cartridge spinal comparison unestimated. If just one or two samples create overlap, flag the result as highly sensitive to those samples.
2. For cortex and serum, verify probe specificity, detection limits, sample exclusions, donor independence and raw count normalization. Compare ALS and controls separately within shared cartridges only if those checks pass. Report individual values and uncertainty. These comparisons would describe extracellular abundance only.
3. Prioritize paired intracellular and extracellular observations from a defined cell source for the release question. Request evidence of precursor detection, RNA stability, cell injury and timing. Lower intracellular abundance plus higher extracellular abundance could also reflect injury or altered clearance. Even paired snapshots cannot directly measure rates.

**Question for collaborators** · Has a sporadic ALS cohort measured both mature miR-124-3p and its precursors above the detection limit in the same motor neurons, with linked extracellular samples and a measure of cell injury? Aggregate counts and assay quality summaries would establish whether a reanalysis is worthwhile.

This targeted review used public series metadata and selected article passages. The [mechanism review](02-microrna-regulation.md) explains the competing hypotheses.
