# Study 10 · RNA changes without a measured rise in nuclear CHMP7

18 December 2026 · [Code](10-exceptions.py) · [Counts](10-exceptions.csv)

**Twelve of 128 sporadic ALS cell lines had repeated RNA abnormalities without exceeding the highest control CHMP7 ratio at any of five sampled times.** Eleven of those twelve also had a low nuclear-to-cytoplasmic Ran ratio, a marker of altered transport.

[Rothstein et al., Figure 9](https://www.nature.com/articles/s41467-025-62482-7) already described possible exceptions. We added a count requiring repeated RNA changes, examined the individual markers and tested different cutoffs. This is a reanalysis of the same cohort as Studies 03 and 07. It cannot establish a new disease subtype or exclude transient CHMP7 changes between observations.

| CHMP7 ratio vs same-day controls | Lines | At least two repeated RNA signals | Also low Ran among those with repeated signals |
|---|---:|---:|---:|
| Above maximum at least once | 98 | 98 | 88 |
| Never above maximum | 30 | 12 | 11 |

## What two markers would miss

In all twelve exceptions, ACTL6B, ARHGAP32, CAMK2B, CDK7, DNM1, MYO18A and SYT7 cryptic exon signals exceeded the control maxima on both RNA measurement days. Only four had repeatedly elevated truncated STMN2 and none had repeatedly elevated UNC13A cryptic exon signal. Checking just those two would miss eight of the twelve broader patterns under this rule.

Among the 98 lines with high CHMP7, 89 also had all seven signals and 57 met the two-marker screen. The seven markers were identified after inspecting the results and appear in both groups. They could share assay effects. These counts do not measure clinical diagnostic performance.

## Robustness

- Leaving out one control at a time produced 9–12 exceptions. Replacing maxima with the 97.5th and 95th percentiles gave 9 and 8 respectively. The CSV applies complementary lower quantiles to Ran and POM121.
- Eleven of the twelve remained within both CHMP7 bounds throughout. One fell below the minimum at least once.
- Requiring at least two repeated RNA values above 125% of their control maxima retained twelve lines. At 150%, eleven remained.
- All 128 day 32 POM121 values fell below the lowest control result (332–1,388 vs 1,413–1,795 spots). Our cutoff differs from the paper’s classification and cannot distinguish the sporadic lines. Seven exceptions had both low Ran and POM121 below 80% of the control median. Check batch, selection and normalization before interpreting the separation.

## Reproduce

Use the two original [Study 03 workbooks](03-line-analysis.md). Run `python 10-exceptions.py` with Python 3.10+, openpyxl and NumPy. The script verifies input hashes and joins Figures 3 and 8 by line ID with 33 controls and 128 explicitly labeled sALS lines. One unmatched line remains excluded.

Compare nuclear-to-cytoplasmic CHMP7 on days 18, 25, 32, 46 and 60 to each day’s control maximum. Flag day 32 POM121 and day 46 Ran below control minima. Require at least two of the same 12 RNA signals to exceed day-specific maxima on both days 46 and 60. Rows overlap. Do not sum them. A separate pandas extraction confirmed the 12 exceptions and 11 low Ran results. Repeated line averages cannot track individual neurons.

## Decision

Keep [H024](../hypothesis-registry.md#h024) scoped to a possible sequence. Seek independent donor lines with measurements of CHMP7, nuclear transport, the seven RNA signals, maturation and survival. Check whether discordance survives batch adjustment and predicts functional decline. The initiating trigger remains unresolved.
