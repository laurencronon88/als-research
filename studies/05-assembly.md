# Study 05 · SmD1 assembly and protein clearance

17 December 2026 · Exploratory reanalysis of public human motor neuron RNA data and review of human tissue studies. [Results](05-assembly.csv) · [Code](05-assembly.py) · [Earlier SmD1 analysis](04-smd1.md)

## Does a broad decline in assembly machinery explain SmD1 loss?

The spinal RNA comparison offers little support for a broad decline. In 12 sporadic ALS samples versus 8 controls, only PRMT5, GEMIN4 and GEMIN7 had lower medians among ten assembly factors examined. The other seven had higher medians. SNRPD1, which encodes SmD1, also had a higher median. These directions give each marker equal weight and do not estimate assembly activity.

[Prusty et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5551706/) found that disrupting the assembly factor pICln in non-neuronal cells could reduce Sm proteins while their transcripts increased. That leaves [H030](../hypothesis-registry.md#h030) open. The model does not establish this sequence in people or identify chaperone-mediated autophagy as the route of SmD1 disposal.

## Which differences also appear in controls?

Four assembly transcripts were higher in oculomotor neurons in all three paired ALS cases. The table includes the opposite consistent direction as well. Other assembly factors had mixed or incomplete results.

| RNA | Oculomotor / spinal in ALS cases 1, 2, 3 | Control medians in CPM, oculomotor vs spinal | Oculomotor protein staining in separate sporadic ALS study |
|---|---|---|---|
| CLNS1A | 2.26, 2.03, 4.46 | 28.77 vs 10.72 | Outside panel |
| GEMIN2 | 1.42, 1.93, 2.51 | 4.96 vs 2.73 | No significant regional difference reported |
| GEMIN4 | 4.69, 1.80, 6.98 | 0.78 vs 1.26 | Weaker |
| GEMIN8 | 1.18, 1.24, 2.35 | 1.62 vs 0.52 | Stronger |
| WDR77 | 0.67, 0.28, 0.90 | 6.43 vs 4.81 | Outside panel |

The control pattern makes ordinary regional biology plausible for CLNS1A, GEMIN2 and GEMIN8. [Sulejczak et al.](https://pubmed.ncbi.nlm.nih.gov/30786668/) found mixed staining differences and concluded that SMN and Gemin abundance did not explain relative resistance. GEMIN4 deserves a measurement check. Higher RNA here and weaker staining there could reflect donor differences, spinal level, disease stage or protein regulation. Separate cohorts cannot establish a mismatch within cells. Three pairs and multiple comparisons make chance agreement plausible.

## What does the evidence for clearance show?

[Garrigos et al., Figure 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13014841/#Fig8) compared relatively spared Onuf’s nucleus motor neurons with nearby vulnerable sacral neurons. The spared neurons showed strong LAMP2A staining and predominantly nuclear TDP-43. Nearby vulnerable neurons showed weak peripheral LAMP2A staining. The full study included ten sporadic ALS donors and six controls. Figure 8 does not give a separate donor count or paired effect estimate for this contrast.

LAMP2A helps deliver selected proteins to lysosomes for degradation. Staining cannot measure the rate of degradation. Healthier cells might retain LAMP2A as a consequence of surviving. The authors already proposed a protective role for this pathway.

Total LAMP2 RNA was lower in oculomotor neurons in all three ALS pairs, while HSPA8 was higher in all three. Both directions also appeared in control medians. SQSTM1 and PSMB5 varied across pairs. The Onuf RNA samples are controls only. Gene-level LAMP2 cannot distinguish LAMP2A from other isoforms, and eye-movement neurons and Onuf’s neurons are separate populations. These data cannot replicate or refute Figure 8.

## Decision

Prioritize independent human sacral tissue data with donor-level LAMP2A and nuclear TDP-43 measurements across neighboring cell types, including neurons without visible degeneration. A difference confined to visibly injured cells would weaken an early protective interpretation. Separately, seek paired GEMIN4 RNA, protein and assembled particles in the same donors before pursuing compensation. Neither finding identifies a treatment or an initiating event.

## Reproduce

Use Python 3.10+ with openpyxl. Download the family SOFT file for each series and the named supplement into one folder. Run `python 05-assembly.py` there. The CSV is written beside the script.

- [GSE76220](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE76220) · GSE76220_ALS_LCM_RPKM.txt.gz. Use exact title matches after converting group labels to suffixes. Exclude metadata-only 85a and matrix-only 42c. Negative values occur, so retain deposited units and compare medians. Map ICln to [CLNS1A](https://www.ncbi.nlm.nih.gov/gene/1207), SIP1 with annotation SMN-interacting protein 1 to [GEMIN2](https://www.ncbi.nlm.nih.gov/gene/8487), and DP103 to [DDX20](https://www.ncbi.nlm.nih.gov/gene/11218). ICln and DP103 lack accession fields, so their mappings are provisional.
- [GSE115130](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115130) · GSE115130_GEO_ALS_RPKMS_SC_OMN.txt.gz. ALS family history unverified. Match case numbers across regions, averaging spinal samples 1 and 6 for case 1 before dividing. NA indicates missing data or a zero denominator, here PRMT5 in case 1.
- [GSE93939](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE93939) · GSE93939_GEO_counts_human_LCM.xlsx. Divide each count by the sample column sum in millions, average repeats within donor and region, then take medians across 7 spinal, 12 oculomotor and 3 Onuf control donors. No donor overlaps across regions. Differences in sampling, processing and donor mix preclude a disease-by-region inference across series.

The panel covers SmD1, ten assembly factors and four clearance-related markers. GEMIN5 was added during data review to complete the Gemin 2–8 panel. All rows are reported. No formal significance test or clinical prediction.
