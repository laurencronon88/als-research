# Whole lumbar spinal cord · Exploratory check

14 December 2026 · [GSE52670](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52670) measures mixed postmortem tissue. The [vesicle analysis](02-vesicle-results.md) measured a different compartment. Comparing absolute values between studies or inferring movement of RNA between compartments would be inappropriate.

## Eligibility

The series includes ten controls and ten ALS samples labeled only ALS. The [same study's superseries](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52947) lists a companion panel with six matching study codes labeled sporadic (GSM1278623–28), two familial (GSM1278629–30) and no classification found there for two others. The provisional subset uses only the six explicit sporadic labels. Matching study codes across assays needs confirmation from the data owners. The all-ALS sensitivity check includes familial and unknown cases.

## Median deposited normalized counts

| Cartridge | Group | Samples | miR-9-5p | miR-124-3p |
|---|---|---:|---:|---:|
| 1 | Control | 5 | 13,775 | 520 |
| 1 | Provisional sporadic | 4 | 12,589.5 | 561.5 |
| 1 | All ALS | 5 | 13,176 | 613 |
| 2 | Control | 5 | 12,731 | 868 |
| 2 | Provisional sporadic | 2 | 9,639.5 | 816.5 |
| 2 | All ALS | 5 | 10,846 | 682 |

Both cartridges have a lower median miR-9-5p in the provisional subset. The miR-124-3p direction varies. The subsets overlap the all-ALS groups. This is one small series with no independent confirmation of donor overlap across studies. Both cartridges have ALS samples in file positions 01–05 and controls in 06–10. A position effect could still bias the comparison. Changes in cell composition, including motor neuron loss, could explain lower tissue levels without any change inside surviving neurons. These descriptive results cannot establish protection or disease timing.

## Decision

Seek cell-specific human measurements linked to TDP-43 functional status. Ask whether neuronal miR-9-5p varies among surviving spinal motor neurons from the same sporadic donor with similar RNA quality and different degrees of abnormal RNA splicing. Check for independent donors, balanced assay position and comparable neuron subtypes first. If only mixed tissue is available, leave the mechanism unresolved.

## Reproduce

Download [family SOFT](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE52nnn/GSE52670/soft/GSE52670_family.soft.gz) and [raw archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE52nnn/GSE52670/suppl/GSE52670_RAW.tar). From the repository root run `python3 studies/lumbar.py GSE52670_family.soft.gz GSE52670_RAW.tar`. The script reads cartridge identifiers from raw files and values from the normalized tables. It uses the provisional classifications above and prints group sizes and medians. No significance tests or raw-count renormalization were performed.
