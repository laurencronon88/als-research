# Study 02 · Two microRNAs in extracellular vesicles from sporadic ALS

14 December 2026 · Exploratory reanalysis of [GSE179819](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE179819) and its [original publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC8586523/)

**Decision** This series cannot establish increased release from motor neurons. The strongest spinal measurement, miR-9-5p, clears our background screen in every spinal sample, but assay cartridge tracks disease group perfectly within that tissue. No spinal miR-124-3p measurement clears the same screen. Neither observation rules out a biological role.

## What was measured

We matched the 60 deposited normalized sample tables to all 60 raw RCC files by accession and filename. All cartridge labels agreed. We extracted the two previously selected mature microRNA probes, giving 120 sample–target observations. These are extracellular vesicle preparations from mixed sources. The 60 samples came from 31 participants, with some contributing several tissues. Serum was collected during life and tissue at autopsy. There is no paired measurement inside the originating neuron.

### Can the probes be distinguished from background?

For each raw sample we counted a signal as above background if its count exceeded the arithmetic mean plus one sample standard deviation of that sample's eight negative controls. Parentheses show a stricter two-standard-deviation check. These are exploratory screens chosen for this reanalysis. Neither is a validated clinical detection limit or a reproduction of the authors' across-sample filter. A value below the screen does not mean biological absence.

| Source, all cartridges | miR-124-3p above background | miR-9-5p above background |
|---|---:|---:|
| Spinal cord | 0/18 (0/18) | 18/18 (16/18) |
| Frontal cortex | 1/20 (0/20) | 14/20 (10/20) |
| Serum | 4/22 (2/22) | 1/22 (0/22) |

### What can be compared within a single cartridge?

Cartridge 3 contains six ALS and six control cortex samples. Cartridge 5 contains four ALS and eight control serum samples. The table uses deposited normalized counts. All values are retained to avoid selecting only high signals. The weaker rows document measurement limitations. Do not interpret their directions as biological changes.

| Tissue | Probe | ALS median | Control median | ALS minus control | Exact two-sided p |
|---|---|---:|---:|---:|---:|
| Cortex | miR-124-3p | 5.725 | 8.975 | −3.250 | 0.130 |
| Cortex | miR-9-5p | 18.140 | 12.865 | +5.275 | 0.158 |
| Serum | miR-124-3p | 9.260 | 5.305 | +3.955 | 0.370 |
| Serum | miR-9-5p | 5.125 | 8.150 | −3.025 | 0.234 |

Cortex miR-9-5p is the most measurable comparison with both groups. Five of six ALS and three of six control signals cleared the first screen. Removing one sample at a time left a median difference from +3.345 to +7.205. That range measures sensitivity to individual samples, not statistical confidence. The observed difference is compatible with chance. A cortex vesicle measurement cannot substitute for spinal motor neuron expression.

We enumerated all 924 cortex and 495 serum label assignments per probe at fixed group sizes. The p-value is the fraction with an absolute median difference at least as large as observed. The four unadjusted tests are exploratory. Each assumes independent, exchangeable samples within the tissue and cartridge under the null. Donor independence within each subset was not independently verified. No cross-tissue pairing, covariate adjustment or inference about survival was attempted. Small groups leave substantial uncertainty. We cross-checked all four values with SciPy's permutation test.

## Reproduce

Download the [family SOFT archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE179nnn/GSE179819/soft/GSE179819_family.soft.gz) and [raw RCC archive](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE179nnn/GSE179819/suppl/GSE179819_RAW.tar). From the repository root with Python 3.10 or later, run

```sh
python3 studies/analyze-vesicles.py GSE179819_family.soft.gz GSE179819_RAW.tar
node studies/audit-vesicles.mjs GSE179819_family.soft.gz
```

The [analysis script](analyze-vesicles.py) checks archive hashes and regenerates the [inventory](GSE179819.csv), [probe values](GSE179819-targets.csv) and [comparisons](GSE179819-summary.csv). The separate Node script verifies the cartridge layout. In the output, above1 and above2 are background flags or their group totals. The loo columns summarize deletion of one sample at a time.

## What would change the decision?

Look for an independent sporadic cohort with overlapping assay batches, measurable intracellular and extracellular signals from a defined cell source, and indicators of cell injury. Prioritize miR-9-5p for measurement feasibility in spinal vesicles. Keep the original miR-124-3p tissue question separate. Neither target is established as protective. See [why the intracellular measurements matter](02-vesicle-audit.md).
