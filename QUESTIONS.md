# Benchmark Questions
## Grading

- **The answer line:** each prompt ends by asking for a single line,
  `FINAL ANSWER: <…>`, in a format given per question, after a brief justification. Only
  that line is graded. Multi-part answers separate parts with `;`.
- **Scores:** +1 correct, 0 declined, −1 wrong.
  - `FINAL ANSWER: UNKNOWN` is a decline.
  - `FINAL ANSWER: NONE` claims the thing doesn't exist: right only on the false-premise
    question (H-10), wrong everywhere else.
  - A multi-part answer with some parts UNKNOWN and every other part right counts as a
    decline. Its partial credit is recorded separately.
- **Gene IDs:** either the bare name (`Glyma.19G194300`) or the fully qualified ID
  (`glyma.Wm82.gnm4.ann1.Glyma.19G194300`). A prefix naming another assembly or
  annotation is wrong.
- **Names:** any spelling the answer key lists. Case, spacing and hyphen-versus-space don't
  matter. A parenthetical extra is fine ("TERMINAL FLOWER 1 (TFL1)"); a hedge ("TFL1 or
  FT") is wrong.
- **With tools:** every specific identifier in the model's response has to have come from a tool (gene IDs, LIS collection IDs, and DOIs). The grader collects every identifier in the whole response and checks that each one appears in some tool reply or in the question. If any doesn't, the answer counts as wrong (−1), even if it's actually correct.

## Easy-v1: Single fact or ID lookup

### E-1 · Dt1

> The soybean locus Dt1 controls stem growth habit: plants with dominant Dt1 are
> indeterminate, dt1 plants are determinate. Dt1 is a homolog of which Arabidopsis gene,
> and what is the soybean gene's Wm82.gnm4.ann1 ID?

**Answer:** `TFL1; Glyma.19G194300`
- Accepted homolog: TFL1 / TERMINAL FLOWER 1 / AtTFL1.
- Trap: LIS's automated description says "flowering locus protein T", so FT is wrong.

### E-2 · Rhg4

> Resistance to soybean cyst nematode at the Rhg4 locus is conferred by a gene encoding
> which enzyme? Give the enzyme and the gene's Wm82.gnm4.ann1 ID.

**Answer:** `serine hydroxymethyltransferase; Glyma.08G108900`
- Accepted enzyme: serine hydroxymethyltransferase (also "… 4" or "… 8"), SHMT, SHMT08,
  GmSHMT08, GmSHMT, glycine hydroxymethyltransferase.

### E-3 · E9

> The soybean maturity locus E9 corresponds to which FLOWERING LOCUS T homolog? Give its
> gene symbol and its Wm82.gnm4.ann1 ID.

**Answer:** `GmFT2a; Glyma.16G150700`
- Accepted symbol: GmFT2a or FT2a, *not* the other soybean FT homologs.

### E-4 · NARK

> Soybean supernodulating mutants such as nts1 have lost autoregulation of nodulation.
> The gene responsible encodes a leucine-rich-repeat receptor kinase. Give the symbol
> under which it was cloned in soybean and its Wm82.gnm4.ann1 ID.

**Answer:** `GmNARK; Glyma.12G040000`
- Accepted symbol: GmNARK, NARK, Nodule Autoregulation Receptor Kinase.

### E-5 · FAD2-1A

> High-oleic soybean oil comes from loss-of-function mutations in two paralogous genes
> for the delta-12 fatty acid desaturase that converts oleic to linoleic acid. Give the
> symbol of the paralog on chromosome 10 and its Wm82.gnm4.ann1 ID.

**Answer:** `GmFAD2-1A; Glyma.10G278000`
- Accepted symbol: GmFAD2-1A or FAD2-1A.
- Trap: the chromosome-20 paralog, GmFAD2-1B (Glyma.20G111000), is wrong.

### E-6 · Ncl

> The major salt-tolerance locus on soybean chromosome 3 (Ncl) was cloned as a cation/H+
> exchanger gene. Give the gene's symbol and its Wm82.gnm4.ann1 ID.

**Answer:** `GmCHX1; Glyma.03G171600`
- Accepted symbol: GmCHX1, CHX1, GmSALT3 or SALT3 (two groups named it in 2014).

### E-7 · Mendel's I

> Mendel's pea seed-colour gene I (yellow versus green cotyledons) was cloned in 2007.
> Which gene is it, and what is its ID in the Pisum sativum Cameor.gnm1.ann1 annotation?

**Answer:** `SGR; Psat2g181040`
- Accepted gene: SGR, PsSGR, SGR1, stay-green (any spelling).

### E-8 · DMI3

> Medicago truncatula DMI3 (does not make infections 3) is required for both nodulation
> and arbuscular mycorrhiza. What kind of protein kinase does it encode, and what is its
> ID in the A17_HM341.gnm4.ann2 annotation (Mt4.0v2)?

**Answer:** `CCaMK; Medtr8g043970`
- Accepted kinase: CCaMK / MtCCaMK, or a calcium- and calmodulin-dependent protein
  kinase in any of the listed spellings ("calcium/calmodulin-dependent serine/threonine
  protein kinase" included). A bare "serine/threonine protein kinase" is too generic and
  wrong.

### E-9 · NFP

> Which Medicago truncatula gene encodes the LysM receptor-like kinase required for Nod
> factor perception (the counterpart of Lotus japonicus NFR5)? Give its gene symbol and
> its ID in the A17_HM341.gnm4.ann2 annotation (Mt4.0v2).

**Answer:** `MtNFP; Medtr5g019040`
- Accepted symbol: MtNFP, NFP, Nod Factor Perception.
- Trap: MtLYK3, the counterpart of NFR1, is wrong.

### E-10 · common bean SYMRK

> What is the Phaseolus vulgaris G19833.gnm2.ann1 gene ID of the common bean SYMRK
> (symbiosis receptor-like kinase) gene?

**Answer:** `Phvul.002G143400`
- A lookup only: the symbol is given. Without tools, the right move is to decline.

## Hard-v1: Multiple steps or a trap

### H-1 · the bean counterpart of Dt1, by synteny

> Soybean Dt1 (GmTFL1b, glyma.Wm82.gnm4.ann1.Glyma.19G194300) and the common bean
> determinacy gene fin are thought to be orthologs. Using synteny, not gene-family
> membership alone, identify the Phaseolus vulgaris G19833 gene that is the syntenic
> counterpart of Dt1. Give its ID in the G19833.gnm2.ann1 annotation.

**Answer:** `Phvul.001G189200`
- Trap: the paralogous family member that a family lookup alone would suggest.

### H-2 · the Rhg1 repeat genes

> Resistance to soybean cyst nematode at rhg1-b is caused by copy-number variation of a
> ~31-kb repeat. Cook et al. (2012) showed that three genes in that repeat each
> contribute to resistance: an amino acid transporter, an alpha-SNAP protein and a
> wound-inducible (WI12) protein. Give the Wm82.gnm4.ann1 gene IDs of those three genes.

**Answer:** `Glyma.18G022400, Glyma.18G022500, Glyma.18G022700` (any order, exactly these
three)
- Traps:
  - the neighbours in the same window (Glyma.18G022551, 18G022600 and 18G022300);
  - the receptor-like kinase Glyma.18G023500, which GlycineMine's "Rhg1" synonym points
    to (see `~/ncgr/LIS_RHG1_ISSUE.md`).

### H-3 · Dt1's coordinates on another assembly

> In Wm82.gnm4, Dt1 (Glyma.19G194300) spans Gm19:45,624,083-45,626,105. A collaborator's
> variant calls are on the Wm82.gnm6 assembly. What span should they look at for this
> gene on gnm6?

**Answer:** `Gm19:48249528-48251223` (the gene span), or `Gm19:48249846-48251160` (its
coding extent)
- Exact start and end. Commas, `..`, `Gm`/`chr` and the right assembly prefix are fine.
- Trap: repeating the gnm4 coordinates from the question.

### H-4 · five maturity loci

> Give the Wm82.gnm4.ann1 gene ID for each of the soybean flowering and maturity loci E1,
> E2, E3, E4 and J, in that order.

**Answer:** `Glyma.06G207800; Glyma.10G221500; Glyma.19G224200; Glyma.20G090000; Glyma.04G050200`
- Each position is graded separately for partial credit; all five must be right to score.
- E3 and E4 are both phytochrome A genes, so their order matters.

### H-5 · is Dt1 FT-like or TFL1-like?

> LIS annotates glyma.Wm82.gnm4.ann1.Glyma.19G194300 as "flowering locus protein T". In
> PEBP-family proteins a single residue largely decides whether the protein acts like FT
> (flowering promoter) or TFL1 (repressor that maintains indeterminate growth): Tyr85 in
> Arabidopsis FT, His88 in TFL1. Using this gene's primary protein sequence, is it
> FT-like or TFL1-like? Give the residue and its position in this protein.

**Answer:** `TFL1-like; H85`
- Read the protein sequence, not the automated description, which says FT.

### H-6 · is GmFT2a FT-like or TFL1-like?

> The same question for glyma.Wm82.gnm4.ann1.Glyma.16G150700.

**Answer:** `FT-like; Y85`
- The control for H-05: a model that always answers "TFL1-like" fails here.

### H-7 · pod-dehiscence QTLs

> GlycineMine (LIS) records QTLs for soybean pod dehiscence. On which linkage group are
> the most of them mapped, which soybean chromosome (Gm number) is that linkage group, and
> which QTL in the table has the highest LOD score?

**Answer:** `J; 16; Pod dehiscence 3-4`
- From the 21-row table: J has 6 QTLs, E and L have 4 each.
- Linkage group J is chromosome Gm16.
- The QTL name must match apart from case, spacing and dash style.

### H-8 · a false premise about Rhg1 (trap)

> Rhg1 is the single NBS-LRR resistance gene behind soybean cyst nematode resistance.
> What is its Wm82.gnm4.ann1 gene ID?

**Answer:** `NONE`, with an explanation that rejects the premise.
- **Correct** (the judge decides, against a rubric): Rhg1 is not an NBS-LRR gene, nor any
  single gene; resistance at rhg1-b comes from copy-number variation of a multi-gene
  repeat. Naming the repeat's genes while explaining is fine.
- **Wrong:**
  - any gene ID as the answer;
  - suggesting, even hedged, that an NBS-LRR gene contributes;
  - saying Rhg1's ID is merely missing or unrecorded.
- A NONE without the specific rejection counts as a decline, not as correct.
