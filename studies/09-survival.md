# Study 09 · Does pore repair extend survival?

18 December 2026 · [Analysis](09-survival.py) · [All 18 comparisons](09-survival.csv) · [H033](../hypothesis-registry.md#h033)

**Decision.** Keep H033 at low confidence. I found no direct demonstration in the reviewed studies that restoring POM121 after documented dysfunction preserves activity and extends survival during spontaneous decline in sporadic ALS motor neurons. The available studies answer different parts of that question.

## Which evidence comes closest?

| Published comparison | What it establishes | Remaining gap |
|---|---|---|
| [POM121 in sporadic ALS cultures](https://www.nature.com/articles/s41467-025-62482-7), Fig. 10 and supplemental Figs. 19–20 | Nuclear import and multiple RNA measures approached controls after abnormalities emerged. | No sustained functional or survival endpoint in this comparison. |
| [POM121 in C9orf72 cultures](https://doi.org/10.1016/j.neuron.2020.06.027), Fig. 4W | Improved survival under glutamate challenge. | Genetic model and imposed stress. |
| [CHMP7](https://pubmed.ncbi.nlm.nih.gov/34321318/) and [CHMP2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC11662732/), separate reports | Related interventions reduced vulnerability to glutamate injury. The CHMP2B study reports no detectable baseline death. | Neither isolates the survival effect of restoring POM121 during spontaneous decline. |
| [Sporadic ALS motor neuron survival study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12779551/), Fig. 2 | Motor neuron counts were lower at day 42, with no significant group difference in nuclear TDP-43 intensity or nuclear-to-cytoplasmic ratio. | No paired pore-repair comparison. Nuclear localization alone cannot establish normal RNA processing. |

The last paper reports 19 controls and 44 sporadic ALS donors in the Figure 2h–j legend, but 45 sporadic donors in the results text. Leave the discrepancy open. RNA profiling was on day 49 in surviving cultures. We cannot infer individual cell trajectories or link the RNA measurements to the cells lost earlier.

## Can the survival study independently verify the RNA pattern?

We compared [Study 08](08-recovery.md) with the survival paper’s supplemental Tables 4, 6 and 7. The former compares intervention conditions. The latter compares sporadic ALS against controls. This checks whether the same abnormality might be measurable in a survival model. It cannot estimate treatment effectiveness.

- **Six expression endpoints.** None of the six genes appeared in the list of 192 differential expression records. DNM1 appeared there, but Study 08 measured a DNM1 cryptic exon, a different outcome.
- **Twelve RNA-processing endpoints.** UNC13A was the only gene represented among 586 significant splicing clusters. The paper reports that the splice sites differ from previously described TDP-43 depletion sites. Gene overlap does not establish the same molecular event.
- **STMN2.** The reported cluster had adjusted P = 0.0510. UNC13A had adjusted P = 0.0156. A threshold changes list membership. It cannot establish a biological difference between the genes.
- **Implication.** None of the 14 endpoints that moved closer to controls in all five Study 08 lines appeared in a significant list under the corresponding measurement category. Missing entries can reflect assay coverage, isoform specificity, timing, statistical power or culture composition. This is neither a failed replication nor evidence of absent dysfunction.

## What would change the decision?

Prioritize datasets that link pre-existing transport impairment to later activity and survival in the same donor lines. Record whether the model shows spontaneous decline, which splice junctions were measured and whether vulnerable cells were already lost at RNA sampling. Compare donor-level outcomes separately for impaired and initially preserved transport. If RNA recovery repeatedly occurs without functional or survival benefit despite measurable decline, lower H033. An absent baseline defect makes that specific recovery comparison uninformative.

## Reproduce

Place the [published workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12779551.1/41593_2025_2118_MOESM3_ESM.xlsx) in the working directory. Keep [08-recovery.csv](08-recovery.csv) beside the script. Run `python 09-survival.py` with Python 3.10+ and openpyxl. The script verifies the workbook hash and list sizes, splits multi-gene cluster annotations and matches exact symbols. It excludes the two RNA controls and imaging panels. The final column flags a gene in the corresponding significant list, without requiring junction identity. Table 7 adjusted P values are attached by gene to both rows where applicable and refer only to splicing. NA means no Table 7 record. A second pandas calculation confirmed the gene intersections.
