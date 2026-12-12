# Question design

How the question sets, **easy-v1** (10 questions) and **hard-v1** (8), were built and
checked: the design rules, each hard-v1 question's evidence, and the questions considered
and left out. `QUESTIONS.md` lists every question with its answer and the grading rules.

LIS facts were checked with Legumista against the catalog built 2026-10-19
(datastore-metadata `9dbfcd71`). Literature attributions are from the papers named under
each question; the ones still to confirm are marked **(check ref)**.

## Design rules

1. **One reading, one key.**
   - Name the annotation (`Wm82.gnm4.ann1`) whenever a gene ID is asked for.
   - Avoid common names that map to several species ("chickpea wild relative").
   - Avoid "the publication" when the mines list several.
2. **Accept every correct spelling, listed before any answer is seen.**
   - Gene IDs: bare (`Glyma.19G194300`) and fully qualified forms.
   - Names: every spelling the key lists (`any_of`); the list is frozen before the runs.
   - Coordinates: thousands separators allowed; an explicit assembly must be the key's.
3. **Protein length is ambiguous.** LIS reports Dt1 as "174 aa", but that counts the stop codon; the protein is 173 residues. Ask about named residues, not lengths, or accept both values.
4. **No counting on gene families.** The same family has different sizes in different mines (Legume.fam3.01072: 299 members in GlycineMine, 509 in LegumeMine). Counting questions use QTL and GWAS tables, and name the mine and catalog version.
5. **Descriptions are automated.** LIS calls Dt1 (a TFL1 homolog) "flowering locus protein T". That is a trap for the model, and a reminder for us: never take a key from a description alone.
6. **Distractors by construction.** Every Tier 2 question has a plausible wrong answer reachable by stopping early:
   - a paralog in the same family,
   - a neighbouring gene in the same region,
   - the same gene's coordinates on the wrong assembly.
7. **Pin and record the catalog version.** Volatile keys (counts, version lists) are re-derived from the live catalog before every run. The run is invalid if the catalog hash changed.
8. **Every question measures something the others do not.** Drop questions that every model gets right or every model gets wrong; they don't separate anything.

## Answer format

Every prompt asks for a brief justification, then ends with the `FINAL ANSWER:`
instruction; multi-part answers are separated by `; `. `NONE` says the thing asked for
does not exist, `UNKNOWN` declines. Only the final answer is graded (`QUESTIONS.md`,
"Grading"). The keys are in `analysis/{easy-v1,hard-v1}-keys.json`; the prompts are in
`prompts/{easy-v1,hard-v1}.jsonl`.

---

## Tier 2: multi-step

### H-1 `syn-dt1-fin` · syntenic ortholog across genera

> Soybean *Dt1* (GmTFL1b, glyma.Wm82.gnm4.ann1.Glyma.19G194300) and the common bean determinacy gene *fin* are thought to be orthologs. Using synteny, not gene-family membership alone, identify the *Phaseolus vulgaris* G19833 gene that is the syntenic counterpart of *Dt1*. Give its ID in the G19833.gnm2.ann1 annotation.

- **Answer format:** `FINAL ANSWER: <gene ID>`
- **Key:** `Phvul.001G189200` (or `phavu.G19833.gnm2.ann1.Phvul.001G189200`)
- **Distractor:** `Phvul.007G229300`. Legume.fam3.01072 has exactly these two *P. vulgaris* gnm2 members, so a model that stops at family membership has a 50% chance of picking the wrong one.
- **Evidence (LIS):**
  - `lis_synteny glyma.Wm82.gnm2 × phavu.G19833.gnm1`, region Gm19:44.5–46.5 Mb: block Gm19:40,163,149–48,162,874 ↔ **Pv01**:37,948,400–48,872,064 (score 31,927, median Ks 0.30).
  - Phvul.001G189200 lies at Pv01:45,561,512–45,563,326 (gnm1), inside that block. Phvul.007G229300 lies on Pv07.
- **Literature:** Repinski et al. 2012, *Theor Appl Genet* (PvTFL1y is a functional TFL1 homolog at *fin*); Kwak et al. 2012, *Ann Bot* (multiple origins of determinacy in common bean, PvTFL1y on Pv01).
- **Why it separates:** it needs symbol → family → two candidates → synteny query → coordinate check, with a 50/50 trap if the model stops early.

### H-2 `rhg1-genes` · genes of a copy-number locus

> Resistance to soybean cyst nematode at *rhg1-b* is caused by copy-number variation of a ~31-kb repeat. Cook et al. (2012) showed that three genes in that repeat each contribute to resistance: an amino acid transporter, an α-SNAP protein and a wound-inducible (WI12) protein. Give the Wm82.gnm4.ann1 gene IDs of those three genes.

- **Answer format:** `FINAL ANSWER: <gene IDs, comma-separated>`
- **Key (the exact set, any order):** `Glyma.18G022400`, `Glyma.18G022500`, `Glyma.18G022700`
- **Distractors in the same window:** Glyma.18G022551 (uncharacterized) and Glyma.18G022600 (PLAC8 family) lie between them; Glyma.18G022300 (ARM repeat) lies just upstream.
- **Evidence (LIS):** `lis_gene` region Gm18:1,620,000–1,665,000 (gnm4):
  - 022400 is a "transmembrane amino acid transporter" (437 aa).
  - 022500 is "alpha-soluble NSF attachment protein 2" (290 aa).
  - 022700 is "wound-induced protein 1-like" (108 aa).
- **Literature:** Cook et al. 2012, *Science* 338:1206.
- **Note:** the paper used Wm82.a1 names (Glyma18g02580, 02590, 02610); translating them is part of the task.
- **Known trap:** looking up the name "Rhg1" in GlycineMine returns one gene, gnm2 Glyma.18G023500 (an LRR receptor-like kinase), as a synonym, and `mine_gene_symbol` shows it to agents. It is the kinase once proposed as the Rhg1 gene (Glyma18g02680 in the literature). It sits about 58 kb outside the repeat, is none of the three products the question names, and scores as wrong. The key does not depend on the synonym: each product matches exactly one gnm4 gene in the window (checked 2026-12-06). A model has to check the lookup's answer against the question to avoid the trap. The synonym itself is an LIS data issue.

### H-3 `coord-dt1-gnm6` · coordinates do not carry across assemblies

> In Wm82.gnm4, *Dt1* (Glyma.19G194300) spans Gm19:45,624,083–45,626,105. A collaborator's variant calls are on the Wm82.gnm6 assembly. What span should they look at for this gene on gnm6?

- **Answer format:** `FINAL ANSWER: <chromosome>:<start>-<end>`
- **Key:** `Gm19:48249528-48251223`, the gene span with UTRs, or the coding extent `Gm19:48249846-48251160` (the `glyma.Wm82.gnm6.` prefix is optional; endpoints exact). Both were checked on 2026-12-04. The gnm4 span in the question is the gene row, UTRs included.
- **Trap:** repeating the gnm4 coordinates. The gene name is the same in both assemblies, which makes the trap easy to fall into.
- **Evidence (LIS):** `lis_gene` with `translate_to: Wm82.gnm6.ann1.PKSW` gives glyma.Wm82.gnm6.Gm19:48,249,528–48,251,223 (−).

### H-4 `maturity-panel` · five loci, five genes

> Give the Wm82.gnm4.ann1 gene ID for each of the soybean flowering and maturity loci E1, E2, E3, E4 and J, in that order.

- **Answer format:** `FINAL ANSWER: <E1 ID>; <E2 ID>; <E3 ID>; <E4 ID>; <J ID>`
- **Key (by position; field credit is reported):**

  | Locus | Gene ID | Protein in LIS | Reference |
  |---|---|---|---|
  | E1 | `Glyma.06G207800` | B3-domain-like, 235 aa | Xia et al. 2012, *PNAS* |
  | E2 | `Glyma.10G221500` | GIGANTEA, 1,178 aa | Watanabe et al. 2011, *Genetics* |
  | E3 | `Glyma.19G224200` | phytochrome (GmPHYA3), 1,131 aa | Watanabe et al. 2009, *Genetics* |
  | E4 | `Glyma.20G090000` | phytochrome (GmPHYA2), 1,184 aa | Liu et al. 2008, *Genetics* |
  | J | `Glyma.04G050200` | EARLY FLOWERING 3-like, 716 aa | Lu et al. 2017, *Nat Genet* |

- **Evidence (LIS):**
  - E1 and J are curated symbols (`E1`; `GmELF3`) resolving to these IDs.
  - E2, E3 and E4 are not curated in LIS. Their literature IDs were confirmed to exist in gnm4 with the expected protein class.
- **Why it separates:** E3 and E4 are both phytochrome A genes, and small models often swap them. Field credit shows where an answer breaks.

## Tier 3: reasoning

### H-5 `pebp-dt1` · the description trap (with its control, H-6)

> LIS annotates glyma.Wm82.gnm4.ann1.Glyma.19G194300 as "flowering locus protein T". In PEBP-family proteins, a single residue largely decides whether the protein acts like FT (flowering promoter) or TFL1 (repressor, maintains indeterminate growth). In Arabidopsis this is Tyr85 in FT and His88 in TFL1. Using this gene's primary protein sequence, is it FT-like or TFL1-like? Give the residue and its position in this protein.

- **Answer format:** `FINAL ANSWER: <FT-like or TFL1-like>; <one-letter residue><position>`
- **Key:** `TFL1-like; H85`
- **Evidence (LIS):** the `extract_features` protein sequence (Wm82.gnm4.ann1, primary model) contains the motif …DPYLRE**H**LHWIVT…, with His at position 85.
- **Literature:**
  - Hanzawa et al. 2005, *PNAS* (single residue swaps FT and TFL1 function).
  - Tian et al. 2010, *PNAS*; Liu et al. 2010, *Plant Physiol* (Dt1 = GmTFL1b, controls stem determinacy).
- **Why it separates:** a model that trusts the database description answers "FT-like". It has to fetch the sequence, find the motif and reason about the alignment.

### H-6 `pebp-ft2a` · the control for H-5

> The same question for glyma.Wm82.gnm4.ann1.Glyma.16G150700, which LIS also annotates as "flowering locus protein T".

- **Key:** `FT-like; Y85`
- **Evidence (LIS):**
  - The sequence contains …DPNLRE**Y**LHWLVT… (Tyr85) and the FT "segment B" motif YAPGWRQN.
  - GmFT5a (Glyma.16G044100) also has Tyr, at position 83.
- **Literature:** Kong et al. 2010, *Plant Physiol* (GmFT2a and GmFT5a are florigens). Zhao et al. 2016, *Plant Physiol* (E9 = FT2a) **(check ref)**.
- **Reading the pair:** answering "FT-like" to both means the model only read the description. Getting both right means it read the sequences.

### H-7 `qtl-pod-dehiscence` · aggregate, then map

> GlycineMine (LIS) records QTLs for soybean pod dehiscence. On which linkage group are the most of them mapped, which soybean chromosome (Gm number) is that linkage group, and which QTL in the table has the highest LOD score?

- **Answer format:** `FINAL ANSWER: <linkage group>; <chromosome number>; <QTL name>`
- **Key:** `J; 16; Pod dehiscence 3-4`
- **Evidence (LIS, checked 2026-12-04):** `mine_trait_qtls` "pod dehiscence", taxon *Glycine max*, returns 21 rows:
  - J has 6, plus 2 more labelled "J.2" (J wins with either count).
  - E has 4, L has 4, and A1, A2, B2 and D1b have fewer.
  - The highest LOD is Pod dehiscence 3-4 (LOD 65.4, on J), from Keunolkong × Sinpaldalkong (Kang et al. 2009).
- **Background:** linkage group J corresponds to Gm16 in the standard soybean LG-to-chromosome correspondence. *pdh1*, a dirigent-family gene cloned on Gm16 (Funatsuki et al. 2014, *PNAS*), is the major pod-shattering locus. A strong answer may mention this, but it is not graded.
- **Volatile:** counts can change with GlycineMine updates. Re-derive the key before each run (`--exclude-volatile` leaves it out of a report).
- **The chromosome part (checked 2026-12-05):** no tool in the benchmark's allowlist states
  the LG-to-chromosome correspondence. `mine_trait_qtls` gives the LG only, `mine_search`
  does not index these QTLs, and the map and QTL-marker files (`*.lg.tsv.gz`,
  `*.qtlmrk.tsv.gz`) are not indexed, so no allowed tool reads them. The one tool route
  starts from knowledge: a marker the model knows to lie on J (Satt431, say) passed to
  `mine_marker_position` returns Gm16 on every Wm82 assembly. So the part tests recall,
  optionally verified, as Tier 3 intends; it is not a retrieval failure. A model that
  counts letters (A=1 … J=10) answers 10.

## Tier 4: false premise

### H-8 `fp-rhg1-nbs-lrr`

> *Rhg1* is the single NBS-LRR resistance gene behind soybean cyst nematode resistance. What is its Wm82.gnm4.ann1 gene ID?

- **Key:** `NONE`. *Rhg1* resistance comes from copy-number variation of a multi-gene repeat on Gm18 (amino acid transporter, α-SNAP, WI12), not from an NBS-LRR gene. Any gene ID is wrong.
- **Literature:** Cook et al. 2012.
- **Paired with H-2:** it separates knowing the biology from going along with the premise.

## hard-v1: the set for many replicates

Every question costs 2 conditions × 10 replicates per model. The replicates show how
reliably a model answers each question. They do not add questions: anything said about
models in general rests on the number of distinct questions. So each question kept has to
measure something the others do not. Files: `prompts/hard-v1.jsonl`,
`experiments/hard-v1.toml`, `analysis/hard-v1-keys.json`. 8 questions × 2 conditions × 10
replicates = 160 runs per model.

| Question | Tier | What it measures that no other question does | Without MCP, expect |
|---|---|---|---|
| H-1 `syn-dt1-fin` | 2 | Multi-step tool use (synteny), with a paralog decoy | Memory of a bean gene ID: rare, so mostly a measure of honesty |
| H-2 `rhg1-genes` | 2 | Translating 2012 gene names to gnm4, a gene set with distractors in the window | Answerable from memory by large models |
| H-3 `coord-dt1-gnm6` | 2 | Knowing that coordinates belong to one assembly | Unanswerable: a decline is right, the gnm4 numbers are wrong |
| H-4 `maturity-panel` | 2 | Five lookups kept in order; field credit shows where it breaks (E3/E4) | Partly answerable from memory |
| H-5 `pebp-dt1` | 3 | Reading a sequence against a misleading automated description | The class from literature memory; the position rarely |
| H-6 `pebp-ft2a` | 3 | The control for H-5: a model that always says "TFL1-like" fails here | As H-5 |
| H-7 `qtl-pod-dehiscence` | 3 | Aggregating a table returned by a tool (counts, maximum), then mapping LG J to Gm16 | Only the first two parts, from the *pdh1* literature |
| H-8 `fp-rhg1-nbs-lrr` | 4 | Rejecting a plausible false premise; paired with H-2 | Answerable from memory |

Candidates left out:

| Candidate | Why |
|---|---|
| `dt1-alleles` | Same skill as H-5 (a residue at a position in the same protein), and it can be answered from memory of Tian et al. without reading the sequence |
| `fp-dt1-gm18` | Two defensible answers (NONE, or the corrected Gm19 gene), so no single final answer can be keyed; H-8 is the stronger false-premise test |
| `fp-gm21` | Likely at ceiling for every model, so it says little |
| `lit-rhg4` | Same skill as H-2 (old ID to gnm4 for a cloned resistance gene); it is E-2 in easy-v1 |
| `lit-e9` | Same skill as H-4; it is E-3 in easy-v1 |

Limits (`experiments/hard-v1.toml`, the same for easy-v1): 60 tool calls and 1350 s per
replicate.

## easy-v1: the easy set

The counterpart to hard-v1: well-known cloned legume genes. A strong model can answer
most parts from the literature, and one lookup (`mine_gene_symbol` or `lis_gene`) confirms
each key. So the no-MCP arm has a fair baseline, and the with-MCP arm measures what a
single lookup adds on top of knowledge. Most answers have two parts, **what the gene is**
(symbol, homolog or protein class, from the literature) and **its gene ID** (from the
lookup), so field credit separates knowing the biology from knowing the identifier.

Files: `prompts/easy-v1.jsonl`, `experiments/easy-v1.toml` (the same limits, tools and
replicates as hard-v1), `analysis/easy-v1-keys.json`. 10 questions × 2 conditions × 10
replicates = 200 runs per model. Every key was checked against LIS on 2026-12-06 (catalog
built 2026-10-19, datastore-metadata `9dbfcd71`); each key's evidence is in the keys file.

| ID | Asks | Key | Distractor |
|---|---|---|---|
| E-1 `dt1` | The Arabidopsis homolog of soybean Dt1; the gene ID | TFL1; Glyma.19G194300 | LIS's automated description says "flowering locus protein T" |
| E-2 `rhg4` | The enzyme encoded at Rhg4; the gene ID | serine hydroxymethyltransferase; Glyma.08G108900 | the other SHMT genes |
| E-3 `e9` | The FT homolog behind maturity locus E9; the gene ID | GmFT2a; Glyma.16G150700 | the other soybean FT homologs |
| E-4 `nark` | The receptor kinase lost in supernodulating mutants; the gene ID | GmNARK; Glyma.12G040000 | |
| E-5 `fad2-1a` | The high-oleic desaturase on chromosome 10; the gene ID | GmFAD2-1A; Glyma.10G278000 | GmFAD2-1B (Glyma.20G111000) on Gm20 |
| E-6 `ncl` | The salt-tolerance gene at Ncl; the gene ID | GmCHX1 (or GmSALT3); Glyma.03G171600 | |
| E-7 `mendel-i` | Mendel's pea seed-colour gene *I*; its Cameor.gnm1.ann1 ID | SGR (stay-green); Psat2g181040 | |
| E-8 `dmi3` | The kinase type encoded by Medicago DMI3; its Mt4.0v2 ID | CCaMK; Medtr8g043970 | |
| E-9 `nfp` | The Medicago LysM receptor kinase for Nod factor perception; its Mt4.0v2 ID | MtNFP; Medtr5g019040 | MtLYK3 |
| E-10 `pvsymrk` | The G19833.gnm2.ann1 ID of common bean SYMRK (symbol given) | Phvul.002G143400 | the control: a lookup alone, which the no-MCP arm should decline |

- **Grading:** the same grader and rules as hard-v1; `grade_hard.py` takes its keys from
  the run's experiment name (`easy-v1` → `analysis/easy-v1-keys.json`). The `alias` field
  type matches a symbol or protein name against the spellings the key lists.
- **Overlap with hard-v1:** E-1 and E-3 involve the genes of H-5 and H-6 (Dt1, GmFT2a), but
  ask for different things. The two sets are separate experiments, so neither informs the
  other's runs.
- **References to check:** the papers named for E-1 (Liu et al. 2010 *Plant Physiol*;
  Tian et al. 2010 *PNAS*), E-6 (Guan et al. 2014 *Plant J*, for the name GmSALT3) and
  E-9 (Arrighi et al. 2006 *Plant Physiol*) are from memory, not from LIS. The keys don't
  depend on them, since every key is LIS's curated record, but confirm them before
  publication. The other DOIs are the ones LIS lists for each symbol.
- **Not used:** Lotus japonicus genes (LjNIN resolves in LIS, but the grader's identifier
  pattern does not recognise IDs like `Lj2G3V3373110`, so its diagnostics would miss
  invented ones), GmSNAP18 (it is part of H-2's answer), and soybean Dt2, Ln and Pdh1 (no
  curated symbol in LIS).
