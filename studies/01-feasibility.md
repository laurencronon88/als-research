# Study 01 · Is the proposed comparison possible?

14 December 2026 · Hold the clinical analysis. Prioritize a measurement check without looking at patient outcomes.

The [proposal](01-unc13a.md) needs a reliable measure of how often UNC13A RNA includes an unwanted segment. Even if cases and controls have the same average, people within the sporadic group might differ. The question is whether those differences exceed measurement noise.

## What the literature already answers

| Source | What the investigators did | Consequence for this project |
|---|---|---|
| [Rothstein et al., Nature Communications, 2025](https://www.nature.com/articles/s41467-025-62482-7), figures 1–4 | Measured gene expression and splicing in donor-derived neurons, including 129 sporadic ALS lines. They reported no detectable group changes in UNC13A expression or splicing in those lines. Other RNA signals changed. | Inclusion on the panel is insufficient. A low signal cannot be interpreted as preserved function without information about assay sensitivity. |
| [Cheng et al., preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12803177/), methods, figure 2 and tables 4–5 | Used 180 Answer ALS lines, with six expression measures, twelve splicing events and two controls. Compared clinical trajectories across molecular groups, including ALSFRS-R change per four weeks. | The general idea of relating TDP-43 molecular profiles to rates of decline already has precedent. Expression of UNC13A and inclusion of its cryptic exon are separate measurements. Treat shared donor material as potential overlap. |
| [Human pathology study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13737708/), figure 2 and supplementary figure S1 | Across ALS cases, cryptic UNC13A and truncated STMN2 RNA correlated with one another (Spearman ρ = 0.574). Neither showed a statistically significant association with disease duration. | This weighs against a simple duration claim. Duration at death differs from serial functional scores, and postmortem tissue differs from cultured cells. |

**What might still be distinct** is a continuous comparison within sporadic ALS of UNC13A errors at comparable levels of other splicing errors, accounting for genotype, against 12-month functional decline. No exact match was identified in the sources reviewed. This targeted search cannot establish priority.

## Minimum evidence to proceed

| Requirement | Current status | Decision rule |
|---|---|---|
| Interpretable fraction | UNC13A expression and cryptic measurements are listed. A calibrated fraction has yet to be verified. | Obtain the assay definitions, isoforms counted, reference genes and calibration. A fold change divided by another fold change is insufficient to establish a percentage. |
| Reproducibility within sporadic ALS | Unknown | Obtain counts below quantification and variation between donors versus replicate noise within day and batch. If differences cannot be resolved, stop. |
| Independent information | Unknown | Estimate residual variation after other splicing markers, genotype and batch. Stop if meaningful differences cannot be separated from noise. |
| Linkage | Prior work establishes some linkage. Eligible overlap for this analysis is unknown. | Count unique donors meeting all requirements together. Check follow-up losses and precision before testing. |
| Approval | No application submitted | [Neuromine](https://dataportal.answerals.org/datasets) describes a research proposal, data use agreement and authorized organizational signatory. Confirm the appropriate route with the program. |

## Inquiry for the study team

Could you share a public data dictionary or aggregate summaries for the Answer ALS neuronal RNA panel used in the subgroup study? We are evaluating whether a sporadic ALS analysis is feasible. No individual records are requested.

1. Do the day 60 UNC13A assays support a fraction of transcripts containing the cryptic exon? How many sporadic lines are quantifiable, and how does between-donor variation compare with replicate error?
2. Among those donors, how many also have documented negative family history, UNC13A genotype, at least two other usable splicing markers, and baseline plus two follow-up ALSFRS-R assessments within 12 months? Approximate or suppressed counts are fine.
3. Has your team already examined that continuous association after adjusting for other splicing changes? Which release or collaboration route would you recommend?

## If the signal is too weak

Close this analysis for this dataset. As a separate replication question, test whether the reported ordering of sporadic subgroup decline persists in an independent cohort using frozen group definitions and accounting for baseline severity and follow-up loss. Request the original grouping rules first. Reusing the discovery donors would test reproducibility of the computation only.

## Search record

Targeted web searches of indexed articles, preprints and the official portal on 14 December 2026 included the following terms.

- "UNC13A" cryptic splicing "progression" ALSFRS-R decline sporadic ALS clinical splicing burden genotype cryptic exon
- "Identification of molecular and clinical ALS subgroups" "slope" progression rate GitHub data availability Cheng ALSFRS-R longitudinal
- "UNC13A" "cryptic exon" "disease duration" survival genotype ALS postmortem splicing UNC13A CE levels associations progression
- site:dataportal.answerals.org ALSFRS-R RNA sequencing data donor clinical longitudinal Answer ALS access

Some checks used indexed passages. Raw supplementary tables, restricted records and unpublished analyses were not independently examined. Verify later paper versions and supplementary material with the investigators before registration.
