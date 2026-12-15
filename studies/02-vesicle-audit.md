# Can a public sporadic ALS dataset explain why neurons lose microRNAs?

14 December 2026 · Secondary review and sample metadata analysis

**Decision** Use GSE179819 to assess feasibility of comparing extracellular signals. It cannot tell us whether a motor neuron produced less RNA, processed it less efficiently, released more or degraded it faster. We found no verified dataset in this review with all the necessary measurements. The [completed expression analysis](02-vesicle-results.md) covers both target probes.

## The missing measurement

[Emde et al., figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4641530/) compared lumbar motor neurons from eight sporadic ALS donors and nine controls. They found a broad reduction in microRNAs, with miR-9 and miR-124 supported by tissue staining. Nearby tissue depleted of motor neurons and a separate neuronal population did not show the same broad pattern. The investigators attempted to measure precursor microRNAs in the human laser-captured material but could not reliably detect them. An undetected precursor cannot be scored as zero.

[An integrated neuronal and exosome study](https://pubmed.ncbi.nlm.nih.gov/35286466/) examined both compartments in donor-derived motor neurons. Its neuronal comparison involved familial ALS. It provides a precedent for the comparison, without resolving it in sporadic disease.

## A different human dataset

[The GSE179819 investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC8586523/) studied extracellular vesicles from 15 people with sporadic ALS and 16 controls. Eleven ALS participants contributed serum, frontal cortex and spinal cord. Serum was collected during life and tissue after death. The authors reported a general tendency toward lower vesicle microRNA signals in ALS brain and spinal tissue and higher signals in serum. That pattern cannot establish a transfer between compartments or a change in either specific microRNA under study.

## Completed cartridge audit

The full GEO family archive resolved all eight outstanding records. The [inventory](GSE179819.csv) now includes group and cartridge for every sample.

| Tissue | Samples | ALS and control counts by cartridge |
|---|---:|---|
| Spinal cord | 18 | 1st 12/0, 2nd 0/6 |
| Frontal cortex | 20 | 2nd 6/0, 3rd 6/6, 4th 0/2 |
| Serum | 22 | 4th 10/0, 5th 4/8 |

The [submitted processing notes](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM5434690) describe normalization and batch adjustment across five kits. A spinal-only model cannot separate disease from cartridge. A model using other tissues would require assumptions about common cartridge effects. This limitation does not invalidate the original paper. See the [reanalysis and instructions](02-vesicle-results.md).

**Question for collaborators** · Has a sporadic ALS cohort measured both mature miR-124-3p and its precursors above the detection limit in the same motor neurons, with linked extracellular samples and a measure of cell injury? Aggregate counts and assay quality summaries would establish whether a reanalysis is worthwhile.

This targeted review used public series metadata and selected article passages. The [mechanism review](02-microrna-regulation.md) explains the competing hypotheses.
