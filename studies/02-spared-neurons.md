# Study 02 · What do relatively spared neurons retain?

14 December 2026 · Public sample metadata reviewed. Molecular analysis pending. The first question is whether the same neurons show both an RNA processing error and retention of a candidate protective signal.

See the [regulation and survival review](02-microrna-regulation.md) for evidence on processing, release and the consequences of excess miR-124.

## What the human evidence says

[McLellan and colleagues, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021698/) measured two small regulatory RNAs, miR-9-5p and miR-124-3p. Both were lower in cervical spinal motor neurons in ALS than in controls, including neurons without obvious TDP-43 inclusions. The authors detected no significant reduction in oculomotor neurons, which control eye movement. They also saw no loss of nuclear TDP-43 or cytoplasmic inclusions in the sampled oculomotor neurons.

This leaves two explanations open. Oculomotor neurons may avoid TDP-43 dysfunction, or they may have molecular errors that staining misses. A statistically inconclusive difference cannot establish equivalent microRNA levels. These two regions are anatomically distinct. Even within the same person, their baseline biology differs.

[The SYT13 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7181443/) found higher SYT13 in surviving spinal motor neurons and oculomotor neurons in end-stage ALS relative to controls. Survival may select cells that started with high levels. Disease may also induce higher expression. Keep this as a separate protein-coding RNA question.

## Public data check

[GSE115130](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115130) lists ten spinal and four oculomotor samples. We transcribed the source and case number fields from each GEO record into a [source-linked table](GSE115130.csv). The sample names use replicate numbers that do not reliably match donor numbers.

| Case numbers in this series | Spinal samples | Oculomotor samples |
|---|---|---|
| 1 | GSM2465363, GSM2465368 | GSM2465388 |
| 2 | GSM2465364 | GSM2465385 |
| 3 | GSM2465365 | GSM2465386 |
| 4–7 | Six samples across four cases | None |
| 8 | None | GSM2465387 |

Run `node studies/count-pairs.mjs` from the repository root to reproduce the counts. Fourteen samples represent eight case numbers, seven spinal and four oculomotor, with **three overlapping cases**. Two spinal samples from case 1 count as one person. Confirm spinal levels before combining them. No family history classification was verified here, so the number of eligible sporadic pairs remains unknown.

The samples are pools of cells profiled for polyadenylated RNA. They cannot directly measure mature miR-9-5p or miR-124-3p or assign pathology to individual cells. [GSE93939](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE93939) provides control tissue for exploring normal regional differences. A comparison across series could confound disease with processing differences. Do not merge case numbers across studies.

**Decision** Exclude GSE115130 from the primary microRNA test. A descriptive within-case SYT13 comparison could check sensitivity to repeated sampling. It would reuse the original study material and could not independently validate protection.

## Proposed comparison for an independent cohort

1. Require confirmed sporadic ALS and paired cervical and oculomotor tissue, plus paired controls. Separate unknown family history and known pathogenic variants. Document tissue quality, processing batch, postmortem interval and neurons sampled by region.
2. Ask whether the same cells have microRNA measurements, nuclear TDP-43 staining and an independent functional readout such as [abnormal STMN2 processing](https://pubmed.ncbi.nlm.nih.gov/30643298/). Verify that the readout is interpretable in both regions. Without that overlap, restrict conclusions to regional differences.
3. Prespecify miR-124-3p as the primary readout and miR-9-5p as secondary to limit multiple comparisons. This ordering is a design choice. Compare each donor's oculomotor minus spinal difference in median log signal between ALS and controls. Estimate the disease-by-region interaction directly. Use donor-level uncertainty and show each pair. Separate significance tests within each region cannot establish a regional difference in disease effects.
4. Test whether the regional contrast persists among cells with comparable functional impairment of TDP-43. Stop this comparison if the ranges do not overlap. Account for donor clustering and check sensitivity to tissue quality and surviving cell composition.

| Observation | Interpretation |
|---|---|
| Fewer RNA errors in oculomotor neurons | Consistent with resistance to this measured error. Exposure could also differ. |
| Similar error levels with relatively preserved microRNA | Candidate molecular resilience. A functional or survival benefit still needs independent evidence. |
| Comparable regional contrast in controls and ALS | Normal cell identity could explain the difference. Lower priority for an ALS-specific mechanism. |

No single postmortem measurement can establish recovery, timing, causation or an individual's rate of decline.

## First question for the investigators

The [paired coverage audit and timing review](02-timing.md) resolves the Table S1 counts and identifies a discrepancy. The two regions use different reference RNAs. Apply the proposed interaction analysis only after validating measurement comparability.

Which donors were included in figure 4a versus figure 6? Are donor-level paired summaries available for both microRNAs, and was a functional TDP-43 splicing marker recorded in the same cells? Aggregate counts and a description of the measurements would suffice.

## Review limits

Targeted searches covered McLellan, oculomotor and spinal microRNAs, TDP-43 pathology, STMN2 and GEO. This comparison builds on published work. Its novelty is unverified. Only public metadata were analyzed, with no expression values or private clinical records.
