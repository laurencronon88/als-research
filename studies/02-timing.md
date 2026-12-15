# Does miR-9-5p fall before TDP-43 fails?

15 December 2026 · Two related questions require different evidence.

## 1. Do surviving neurons have lower signal?

**Yes, as a group at autopsy.** [McLellan et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021698/) studied sporadic ALS tissue. Their cell-level measurements reduce the concern that the whole spinal cord result reflects only fewer neurons in the sample. They cannot show that any individual neuron lost signal over time. The neurons available at death may represent a selected population.

Published estimates below compare normalized miR-9-5p signal in cervical spinal motor neurons with controls. They come from the authors' mixed models in figures 4 and 6. We did not refit these models.

| ALS neurons | Estimated change | 95% confidence interval | Adjusted p |
|---|---:|---:|---:|
| All assessed | −57.2% | −74.4% to −28.6% | 0.0064 |
| Predominantly nuclear TDP-43 | −51.1% | −72.5% to −13.1% | 0.041 |
| Cytoplasmic TDP-43 without visible inclusions | −45.1% | −70.8% to +3.0% | 0.13 |
| Cytoplasmic TDP-43 with inclusions | −61.4% | −78.9% to −29.4% | 0.017 |

The subgroups are not time points. A contrast against controls cannot establish whether two ALS subgroups differ from one another. The authors report a reduction in miR-124-3p as well, including a 69.0% reduction in the nuclear subgroup. Both signals warrant attention.

## 2. Which change happens first?

**Unresolved in sporadic ALS.** The data weaken the idea that visible cytoplasmic clumps are necessary for low microRNA signal. Two findings challenge a stronger claim that miR-9 loss initiates TDP-43 failure.

- [Human postmortem brain study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914926/) detected nuclear pathology missed by conventional staining, together with abnormal STMN2 processing. Nuclear staining alone cannot certify normal function. Different regions and a mixed ALS population limit transfer to spinal neurons.
- [TARDBP mutation models](https://pubmed.ncbi.nlm.nih.gov/24143176/) showed lower miR-9 in patient-derived neurons. Reducing TDP-43 in rodent neurons lowered a primary miR-9 transcript. This supports a possible TDP-43-to-miR-9 pathway in models. Primary transcript abundance and mature miR-9-5p are distinct endpoints.

Other explanations include a shared stress response, differences in neuronal subtype, or feedback in both directions. No evidence reviewed here demonstrates that raising miR-9-5p preserves motor function in sporadic ALS.

## Independent audit of donor coverage

[Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13021698.1/401_2026_3005_MOESM1_ESM.pdf) indicates which donors contributed measurements to each region. Counts below are intersections of reported availability, with each donor counted once. Paired regions do not imply that both RNAs were measured in the same individual cells.

| Both cervical spinal and oculomotor regions | Sporadic ALS | Controls |
|---|---:|---:|
| miR-9-5p | 7 | 4 |
| miR-124-3p | 6 | 2 |
| Both markers | 6 | 2 |

Two issues prevent a straightforward paired reanalysis.

1. Table S1 and figure 4a indicate ten ALS donors for spinal miR-9-5p. Figure 6 and supplement figure S5 list eleven donors in the nuclear subgroup. The text describes the same underlying images. Ask the authors which donors contributed before combining results. The counts above use Table S1 only.
2. The authors normalized spinal signal to U6 and oculomotor signal to miR-132-3p. Raw differences between those ratios could reflect the reference RNAs. Obtain background-corrected target and reference measurements and check comparability across tissue and assay batches. With only two paired controls for miR-124-3p, use descriptive estimates only.

Download the linked supplement as mc.pdf and run `python3 studies/coverage_s1.py mc.pdf` with Poppler's pdftotext installed. The [script](coverage_s1.py) verifies the PDF checksum and prints [aggregate counts](coverage_s1.csv). No private records or patient images were used.

## Most informative next comparison

First ask the investigators whether functional RNA measurements exist in the imaged cells. Request a clarification of the ten versus eleven donor counts and aggregate coverage by donor and staining group. Avoid requesting personal records.

If available, compare miR-9-5p across **spinal neurons retaining nuclear TDP-43** with and without abnormal STMN2 processing within the same sporadic donor. Verify adequate target expression, RNA quality and neuronal subtype. An unmeasurable splice signal must remain unknown. Report donor-level contrasts and compare both strata to controls.

- A decrease concentrated in cells with splicing errors would support a link to hidden TDP-43 dysfunction.
- A decrease even with preserved STMN2 processing would weaken the claim that this specific error is required. Check a second independent functional marker before interpreting apparently normal function.
- If the signal disappears after controlling for subtype or tissue quality, lower the priority of the protective interpretation.

Neither cross-sectional result establishes sequence. A timing claim requires repeated measurements of both processes in an appropriate longitudinal model and separate evidence of relevance to human sporadic ALS.
