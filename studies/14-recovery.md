# Study 14 · When the initial RNA response looks the same, does recovery differ?

21 December 2026 · Exploratory reanalysis of published human motor neuron cultures

**Yes, in one genetic model.** Among 1,258 genes whose RNA changed location category in the same way across all three series, 93.4% returned to the original category in controls, versus 61.8% and 65.7% in two HNRNPA2B1 D290V lines. The survival data give a reason to be cautious about treating this difference as a cause of cell death.

## What the original study found

[Markmiller and colleagues, Figure 4 and Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11341010/) reported persistent changes in RNA distribution in mutant motor neuron cultures after a temporary interruption of protein synthesis with puromycin. They also observed higher mortality in mutant cultures. This was a genetic model using a laboratory stressor. It does not directly test sporadic ALS, pesticide exposure or chemical clearance.

## What we added

We asked whether **the same genes with matching initial responses** still diverged 72 hours after the stressor was removed. For each gene, the researchers classified RNA by enrichment in the nucleus, cytoplasm or insoluble fraction, or no specific enrichment. We counted a return when the final label matched the baseline label. A label can change when a measurement barely crosses a threshold. These are bulk samples at different times. We cannot track individual RNA molecules or neurons this way.

| Early pattern shared by all three series | Genes with complete data | Control at baseline category after 72 h | CR463.4 | CR464.2 |
|---|---:|---:|---:|---:|
| Changed during stress | 1,258 | 1,175 (93.4%) | 777 (61.8%) | 826 (65.7%) |
| Stable during stress | 3,642 | 3,506 (96.3%) | 3,157 (86.7%) | 2,976 (81.7%) |

Among the 1,258, **313** returned in the control alone. In 311 of those, both mutant lines had the same final label. The reverse occurred for **37** genes that returned in both mutant lines but failed to return in the control. This asymmetry prioritizes a subset for replication. Shared technical effects could also produce similar results across lines.

Even initially stable genes diverged later. Baseline instability, changes in the mix of surviving cells, culture differences or fractionation effects could contribute. The stable set has a different composition and cannot substitute for a parallel unstressed time course.

### Missing data check

Of 16,555 unique gene rows, 1,372 had matching baseline labels across series and matching stress labels different from baseline. Final labels were missing for 112 in controls, seven in CR463.4 and three in CR464.2. Even counting every missing control as a failure to return and every missing mutant as a return gives **85.8% versus 61.9% and 66.0%**. This check addresses missing final labels only. It cannot resolve selection on early measurements or uncertainty from having very few cell lines. Genes are correlated observations, not independent donors.

## The survival comparison changes the interpretation

Figure 4E uses the same reference for all reported death hazard ratios. Dividing the published rounded estimates gives the following comparison within each group.

| Cultures | Unstressed | Stressed | Stressed divided by unstressed |
|---|---:|---:|---:|
| Control | 1.00 | 1.29 | 1.29 |
| Mutant | 1.68 | 2.17 | 1.29 |

The mutant cultures already had a higher hazard before accounting for stress. The proportional increase associated with stress looks almost identical in the two groups. Comparing 2.17 directly with 1.29 would miss that baseline difference. The ratio of those within-group increases is approximately 1.001. This arithmetic cannot establish equivalence or exclude different absolute effects. A formal interaction test needs uncertainty estimates and donor and culture information. The survival and RNA observations were separate. We cannot infer that the cells with persistent RNA changes were the ones that died.

## Decision for sporadic ALS and repair

Keep [H004](../hypothesis-registry.md#h004) and [H038](../hypothesis-registry.md#h038) at low confidence. One late measurement cannot distinguish slow recovery from a self-sustaining process. The [pesticide question](13-persistence.md) remains open.

A separate [Brain study, Figures 1 and 7](https://doi.org/10.1093/brain/awag222) illustrates why timing matters. In a human neuroblastoma cell line, general protein production began recovering while STMN2 protein was still falling. STMN2 recovered fully between 12 and 16 hours. The authors also observed lower STMN2 in postmortem sporadic ALS motor neurons from five cases compared with five controls. Tissue collected at death cannot reveal that recovery timeline in patients.

**Next decision.** Prioritize sporadic ALS datasets with matched unstressed cultures, repeated RNA and protein measurements and later neuronal function or survival by donor. Compare prediction from initial injury alone against prediction with recovery added, holding out entire donors. If recovery adds no reproducible information, deprioritize it as a survival marker. For a repair claim, require improvement in function after injury, with survival assessed separately. No intervention was tested here.

## Reproduce

Download [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11341010.1/NIHMS2006451-supplement-2.xlsx). With Python 3 and openpyxl installed, run `python studies/14-recovery.py NIHMS2006451-supplement-2.xlsx` from the repository root. The [script](14-recovery.py) checks the source checksum, writes [counts and bounds](14-recovery.csv), and prints the asymmetric counts and survival contrasts. These are project calculations from published data. We did not reproduce the original continuous analysis or fit a new survival model.
