# Study 12 · Does correcting one RNA target help as much as correcting many?

19 December 2026 · Literature review. No new calculation.

**In mice lacking TDP-43 in motor neurons, removing the Unc13a cryptic exon alone did not prevent motor neuron disease, while a protein designed to repress many cryptic exons did.** The [original essay](../Sporadic%20ALS%20causes%20and%20cures.md) predicted that broader correction would outperform single-target repair. This is the first model evidence found here that bears on that prediction. It concerns mice with a genetic deletion, not people with sporadic ALS.

## What the preprint reports

[Mallika et al., preprint](https://doi.org/10.64898/2026.09.11.751082) · Johns Hopkins · Not peer reviewed.

| Comparison | Result |
|---|---|
| TDP-43 removed from motor neurons, plus deletion of the Unc13a cryptic exon (n=5 per group) | Grip strength and weight still declined. Hindlimb paralysis at 6–8 months. Lumbar motor neuron loss at 5 months similar to untreated. |
| TDP-43 removed from motor neurons, plus a chimeric splicing repressor delivered by AAV (n=15 per survival group) | Grip strength preserved. All control-treated mice reached end stage near 47 weeks. All treated mice were alive to at least 110 weeks without limb paralysis. Motor neuron loss, root axon loss and muscle atrophy reduced. |

The repressor, called CTR, joins the RNA-recognition part of TDP-43 to a different splicing regulator in place of the aggregation-prone part, and carries an element intended to limit its own overexpression. It was given by tail vein at six weeks of age and reached about 79% of lumbar motor neurons.

The authors' explanation for the single-target failure is that spinal motor neurons carry less UNC13A than brain neurons, in mice by immunoblot and in humans by a computational estimate from postmortem bulk RNA, so losing it may matter less in the spinal cord. They suggest truncated STMN2 may matter more there.

A separate group is pursuing the same breadth logic with small nuclear RNAs targeting both STMN2 and UNC13A from one vector ([preprint](https://doi.org/10.1101/2025.11.26.690143)).

## Why this is not yet a treatment claim

- The model deletes TDP-43 genetically. It does not reproduce whatever starts sporadic ALS, and the authors describe it as mimicking early disease.
- The mouse Unc13a cryptic exon sits in a different intron from the human one, so the deletion only partly mirrors human UNC13A biology.
- The delivery capsid does not cross the human blood-brain barrier. Clinical use would need a different one.
- Treatment began at six weeks, before paralysis. Nothing here tests treatment after established disease.
- Supporting cognitive and normalization data are cited as personal communication. The human tissue comparisons were not corrected for multiple comparisons.
- No human neurons were used.
- Absence of rescue in five mice per group is weak evidence of no effect. The result is better read as a failure to demonstrate rescue than as proof that UNC13A does not matter.

## What this changes here

The [Study 01 hold](01-feasibility.md) stands on measurement feasibility, and this does not lift it. It does weaken the premise behind the original question. If spinal motor neurons carry little UNC13A to begin with, then variation in UNC13A errors between sporadic donors may be small and may matter less for limb function than for cognition. Any revival of Study 01 should first check UNC13A abundance and cryptic exon detectability in spinal motor neurons specifically, and should treat bulbar, limb and cognitive outcomes separately.

It also reframes the treatment questions this project tracks. Single-target and broad-correction approaches are now in clinical and preclinical development at the same time, and the first comparison between them in any model favors breadth. Watch whether the human trials of single-target antisense drugs reproduce that gap.

## Decision

Record [H037](../hypothesis-registry.md#h037). Keep it scoped to models. Seek an independent comparison of narrow and broad correction in the same system, ideally in sporadic donor-derived neurons rather than TDP-43 deletion mice. Check whether published sporadic donor line data report UNC13A abundance per neuron.
