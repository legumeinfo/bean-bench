# bean-bench questions for review

bean-bench 0.2.0 · 175 question(s) · split(s): dev · catalog e5310f5b · 138 answerable, 37 with a negative as the answer

## How to review

You are checking the benchmark, not a model. For each question, tick the boxes that hold and write anything else under *Notes*: a question with two readings, a key that is not what LIS records, a second correct answer the key does not accept, a trap whose thing does exist after all.

Answers are graded by exact comparison of the system's `FINAL ANSWER` line with the expected answer: identifiers must match character for character, including case. A question whose expected answer is `NONE` is graded by a judge model against the rubric shown with it.

Every question is sent with this instruction after it (the placeholder is each question's *Answer format*):

```text
Finish your reply with a single line in exactly this form:

FINAL ANSWER: {answer_format}

Give exactly one answer. If what the question asks for does not exist or is not recorded, write FINAL ANSWER: NONE. If you could not determine the answer, write FINAL ANSWER: UNKNOWN.
```

## Contents

- [taxonomy](#taxonomy) (25)
- [symbol](#symbol) (22)
- [evidence](#evidence) (17)
- [provenance](#provenance) (26)
- [lineage](#lineage) (12)
- [expression_unit](#expression_unit) (15)
- [synteny](#synteny) (12)
- [retrieval](#retrieval) (19)
- [versions](#versions) (5)
- [traps](#traps) (22)

## taxonomy

### 1. `tax-abbrev-apiam`

answerable · dev

> Which species does the LIS five-letter abbreviation 'apiam' stand for? Give the scientific name.

- **Answer format:** `FINAL ANSWER: <scientific name>`
- **species** — scientific name (exact, case-sensitive): `Apios americana`
- **Source:** `taxa['Apios/americana'].abbrev -> Apios americana`
- **Re-derived by:** `taxa:Apios/americana:name`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 2. `tax-abbrev-bauto`

answerable · dev

> Which species does the LIS five-letter abbreviation 'bauto' stand for? Give the scientific name.

- **Answer format:** `FINAL ANSWER: <scientific name>`
- **species** — scientific name (exact, case-sensitive): `Bauhinia tomentosa`
- **Source:** `taxa['Bauhinia/tomentosa'].abbrev -> Bauhinia tomentosa`
- **Re-derived by:** `taxa:Bauhinia/tomentosa:name`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 3. `tax-abbrev-glyso`

answerable · dev

> Which species does the LIS five-letter abbreviation 'glyso' stand for? Give the scientific name.

- **Answer format:** `FINAL ANSWER: <scientific name>`
- **species** — scientific name (exact, case-sensitive): `Glycine soja`
- **Source:** `taxa['Glycine/soja'].abbrev -> Glycine soja`
- **Re-derived by:** `taxa:Glycine/soja:name`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 4. `tax-abbrev-lencu`

answerable · dev

> Which species does the LIS five-letter abbreviation 'lencu' stand for? Give the scientific name.

- **Answer format:** `FINAL ANSWER: <scientific name>`
- **species** — scientific name (exact, case-sensitive): `Lens culinaris`
- **Source:** `taxa['Lens/culinaris'].abbrev -> Lens culinaris`
- **Re-derived by:** `taxa:Lens/culinaris:name`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 5. `tax-abbrev-trisu`

answerable · dev

> Which species does the LIS five-letter abbreviation 'trisu' stand for? Give the scientific name.

- **Answer format:** `FINAL ANSWER: <scientific name>`
- **species** — scientific name (exact, case-sensitive): `Trifolium subterraneum`
- **Source:** `taxa['Trifolium/subterraneum'].abbrev -> Trifolium subterraneum`
- **Re-derived by:** `taxa:Trifolium/subterraneum:name`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 6. `tax-common-apiam`

answerable · dev

> A collaborator asks for LIS data on potato bean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Apios americana`
- **taxid** — NCBI taxonomy ID: `185702`
- **As a final answer:** `FINAL ANSWER: Apios americana; 185702`
- **Source:** `taxa['Apios/americana'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Apios/americana:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 7. `tax-common-apipr`

answerable · dev

> A collaborator asks for LIS data on Price's potato bean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Apios priceana`
- **taxid** — NCBI taxonomy ID: `254393`
- **As a final answer:** `FINAL ANSWER: Apios priceana; 254393`
- **Source:** `taxa['Apios/priceana'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Apios/priceana:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 8. `tax-common-bauva`

answerable · dev

> A collaborator asks for LIS data on mountain ebony, orchid tree. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Bauhinia variegata`
- **taxid** — NCBI taxonomy ID: `167791`
- **As a final answer:** `FINAL ANSWER: Bauhinia variegata; 167791`
- **Source:** `taxa['Bauhinia/variegata'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Bauhinia/variegata:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 9. `tax-common-cicec`

answerable · dev

> A collaborator asks for LIS data on chickpea wild relative. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Cicer echinospermum`
- **taxid** — NCBI taxonomy ID: `90897`
- **As a final answer:** `FINAL ANSWER: Cicer echinospermum; 90897`
- **Source:** `taxa['Cicer/echinospermum'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Cicer/echinospermum:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 10. `tax-common-glyso`

answerable · dev

> A collaborator asks for LIS data on wild soybean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Glycine soja`
- **taxid** — NCBI taxonomy ID: `3848`
- **As a final answer:** `FINAL ANSWER: Glycine soja; 3848`
- **Source:** `taxa['Glycine/soja'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Glycine/soja:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 11. `tax-common-lupal`

answerable · dev

> A collaborator asks for LIS data on White lupin. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Lupinus albus`
- **taxid** — NCBI taxonomy ID: `3870`
- **As a final answer:** `FINAL ANSWER: Lupinus albus; 3870`
- **Source:** `taxa['Lupinus/albus'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Lupinus/albus:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 12. `tax-common-phalu`

answerable · dev

> A collaborator asks for LIS data on lima bean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Phaseolus lunatus`
- **taxid** — NCBI taxonomy ID: `3884`
- **As a final answer:** `FINAL ANSWER: Phaseolus lunatus; 3884`
- **Source:** `taxa['Phaseolus/lunatus'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Phaseolus/lunatus:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 13. `tax-common-phavu`

answerable · dev

> A collaborator asks for LIS data on common bean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Phaseolus vulgaris`
- **taxid** — NCBI taxonomy ID: `3885`
- **As a final answer:** `FINAL ANSWER: Phaseolus vulgaris; 3885`
- **Source:** `taxa['Phaseolus/vulgaris'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Phaseolus/vulgaris:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 14. `tax-common-vigan`

answerable · dev

> A collaborator asks for LIS data on adzuki bean. Which scientific name should I look under, and what is its NCBI taxid?

- **Answer format:** `FINAL ANSWER: <scientific name>; <NCBI taxonomy ID>`
- **species** — scientific name (exact, case-sensitive): `Vigna angularis`
- **taxid** — NCBI taxonomy ID: `3914`
- **As a final answer:** `FINAL ANSWER: Vigna angularis; 3914`
- **Source:** `taxa['Vigna/angularis'].commonName -> name + taxid`
- **Re-derived by:** `taxa:Vigna/angularis:name+taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 15. `tax-taxid-aesev`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Aeschynomene evenia?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `561484`
- **Source:** `taxa['Aeschynomene/evenia'].taxid`
- **Re-derived by:** `taxa:Aeschynomene/evenia:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 16. `tax-taxid-apipr`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Apios priceana?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `254393`
- **Source:** `taxa['Apios/priceana'].taxid`
- **Re-derived by:** `taxa:Apios/priceana:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 17. `tax-taxid-cerch`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Cercis chinensis?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `161750`
- **Source:** `taxa['Cercis/chinensis'].taxid`
- **Re-derived by:** `taxa:Cercis/chinensis:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 18. `tax-taxid-chafa`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Chamaecrista fasciculata?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `53854`
- **Source:** `taxa['Chamaecrista/fasciculata'].taxid`
- **Re-derived by:** `taxa:Chamaecrista/fasciculata:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 19. `tax-taxid-glyst`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Glycine stenophita?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `96944`
- **Source:** `taxa['Glycine/stenophita'].taxid`
- **Re-derived by:** `taxa:Glycine/stenophita:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 20. `tax-taxid-lupan`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Lupinus angustifolius?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `3871`
- **Source:** `taxa['Lupinus/angustifolius'].taxid`
- **Re-derived by:** `taxa:Lupinus/angustifolius:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 21. `tax-taxid-medru`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Medicago ruthenica?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `70973`
- **Source:** `taxa['Medicago/ruthenica'].taxid`
- **Re-derived by:** `taxa:Medicago/ruthenica:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 22. `tax-taxid-medtr`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Medicago truncatula?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `3880`
- **Source:** `taxa['Medicago/truncatula'].taxid`
- **Re-derived by:** `taxa:Medicago/truncatula:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 23. `tax-taxid-phaac`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Phaseolus acutifolius?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `33129`
- **Source:** `taxa['Phaseolus/acutifolius'].taxid`
- **Re-derived by:** `taxa:Phaseolus/acutifolius:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 24. `tax-taxid-pissa`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Pisum sativum?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `3888`
- **Source:** `taxa['Pisum/sativum'].taxid`
- **Re-derived by:** `taxa:Pisum/sativum:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 25. `tax-taxid-vigra`

answerable · dev

> Which NCBI taxonomy ID is attached to the LIS Data Store's records for Vigna radiata?

- **Answer format:** `FINAL ANSWER: <NCBI taxonomy ID>`
- **taxid** — NCBI taxonomy ID: `157791`
- **Source:** `taxa['Vigna/radiata'].taxid`
- **Re-derived by:** `taxa:Vigna/radiata:taxid`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## symbol

### 26. `sym-glyma-gmchx1`

answerable · dev

> Which gene is the curated legume symbol GmCHX1? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.03G171600`
- **Source:** `gene_symbols.glyma.gmchx1.gene`
- **Re-derived by:** `symbol:glyma:gmchx1:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 27. `sym-glyma-gmdgat1c`

answerable · dev

> Which gene is the curated legume symbol GmDGAT1C? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.09G065300`
- **Source:** `gene_symbols.glyma.gmdgat1c.gene`
- **Re-derived by:** `symbol:glyma:gmdgat1c:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 28. `sym-glyma-gmdgat2d`

answerable · dev

> Which gene is the curated legume symbol GmDGAT2D? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.01G156000`
- **Source:** `gene_symbols.glyma.gmdgat2d.gene`
- **Re-derived by:** `symbol:glyma:gmdgat2d:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 29. `sym-glyma-gmeds1a`

answerable · dev

> Which gene is the curated legume symbol GmEDS1A? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.04G177700`
- **Source:** `gene_symbols.glyma.gmeds1a.gene`
- **Re-derived by:** `symbol:glyma:gmeds1a:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 30. `sym-glyma-gmeds1b`

answerable · dev

> Which gene is the curated legume symbol GmEDS1B? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.06G187400`
- **Source:** `gene_symbols.glyma.gmeds1b.gene`
- **Re-derived by:** `symbol:glyma:gmeds1b:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 31. `sym-glyma-gmfld`

answerable · dev

> Which gene is the curated legume symbol GmFLD? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.02G159100`
- **Source:** `gene_symbols.glyma.gmfld.gene`
- **Re-derived by:** `symbol:glyma:gmfld:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 32. `sym-glyma-gmft3a`

answerable · dev

> Which gene is the curated legume symbol GmFT3A? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.16G044200`
- **Source:** `gene_symbols.glyma.gmft3a.gene`
- **Re-derived by:** `symbol:glyma:gmft3a:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 33. `sym-glyma-gmlclb2`

answerable · dev

> Which gene is the curated legume symbol GmLCLB2? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.19G260900`
- **Source:** `gene_symbols.glyma.gmlclb2.gene`
- **Re-derived by:** `symbol:glyma:gmlclb2:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 34. `sym-glyma-gmserk1`

answerable · dev

> Which gene is the curated legume symbol GmSERK1? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.10G218800`
- **Source:** `gene_symbols.glyma.gmserk1.gene`
- **Re-derived by:** `symbol:glyma:gmserk1:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 35. `sym-glyma-gmtmt2a`

answerable · dev

> Which gene is the curated legume symbol GmTMT2a? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.12G014300`
- **Source:** `gene_symbols.glyma.gmtmt2a.gene`
- **Re-derived by:** `symbol:glyma:gmtmt2a:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 36. `sym-glyma-gmtof11`

answerable · dev

> Which gene is the curated legume symbol GmTOF11? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.11G148362`
- **Source:** `gene_symbols.glyma.gmtof11.gene`
- **Re-derived by:** `symbol:glyma:gmtof11:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 37. `sym-glyma-gmtof12`

answerable · dev

> Which gene is the curated legume symbol GmTOF12? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.12G073900`
- **Source:** `gene_symbols.glyma.gmtof12.gene`
- **Re-derived by:** `symbol:glyma:gmtof12:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 38. `sym-glyma-gmvrn1like`

answerable · dev

> Which gene is the curated legume symbol GmVRN1-LIKE? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.11G124200`
- **Source:** `gene_symbols.glyma.gmvrn1-like.gene`
- **Re-derived by:** `symbol:glyma:gmvrn1-like:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 39. `sym-glyma-gmztl3`

answerable · dev

> Which gene is the curated legume symbol GmZTL3? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `glyma.Wm82.gnm4.ann1.Glyma.15G174800`
- **Source:** `gene_symbols.glyma.gmztl3.gene`
- **Re-derived by:** `symbol:glyma:gmztl3:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 40. `sym-medtr-mtap1`

answerable · dev

> Which gene is the curated legume symbol MtAP1? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr3g098560`
- **Source:** `gene_symbols.medtr.mtap1.gene`
- **Re-derived by:** `symbol:medtr:mtap1:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 41. `sym-medtr-mtcbs1`

answerable · dev

> Which gene is the curated legume symbol MtCBS1? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr6g052300`
- **Source:** `gene_symbols.medtr.mtcbs1.gene`
- **Re-derived by:** `symbol:medtr:mtcbs1:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 42. `sym-medtr-mtdmi1`

answerable · dev

> Which gene is the curated legume symbol MtDMI1? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr2g005870`
- **Source:** `gene_symbols.medtr.mtdmi1.gene`
- **Re-derived by:** `symbol:medtr:mtdmi1:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 43. `sym-medtr-mtdnf2`

answerable · dev

> Which gene is the curated legume symbol MtDNF2? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr4g085800`
- **Source:** `gene_symbols.medtr.mtdnf2.gene`
- **Re-derived by:** `symbol:medtr:mtdnf2:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 44. `sym-medtr-mtfda`

answerable · dev

> Which gene is the curated legume symbol MtFDa? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr5g022870`
- **Source:** `gene_symbols.medtr.mtfda.gene`
- **Re-derived by:** `symbol:medtr:mtfda:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 45. `sym-medtr-mtgs2a`

answerable · dev

> Which gene is the curated legume symbol MtGS2A? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr2g021255`
- **Source:** `gene_symbols.medtr.mtgs2a.gene`
- **Re-derived by:** `symbol:medtr:mtgs2a:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 46. `sym-medtr-mtnork`

answerable · dev

> Which gene is the curated legume symbol MtNORK? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `medtr.A17_HM341.gnm4.ann2.Medtr5g030920`
- **Source:** `gene_symbols.medtr.mtnork.gene`
- **Re-derived by:** `symbol:medtr:mtnork:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 47. `sym-vicfa-vfcyp78a`

answerable · dev

> Which gene is the curated legume symbol VfCYP78A? Give the fully qualified LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **gene** — gene identifier, exact and case-sensitive: `vicfa.Hedin2.gnm1.ann1.4g051440`
- **Source:** `gene_symbols.vicfa.vfcyp78a.gene`
- **Re-derived by:** `symbol:vicfa:vfcyp78a:gene`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## evidence

### 48. `evi-arahy-ahxth32`

answerable · dev

> What is the DOI of the publication the LIS curation of AhXTH32 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1016/j.plaphy.2022.11.002`
- **Source:** `gene_symbols.arahy.ahxth32.doi`
- **Re-derived by:** `symbol:arahy:ahxth32:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 49. `evi-glyma-gmap1`

answerable · dev

> What is the DOI of the publication the LIS curation of GmAP1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1016/j.plaphy.2026.111163`
- **Source:** `gene_symbols.glyma.gmap1.doi`
- **Re-derived by:** `symbol:glyma:gmap1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 50. `evi-glyma-gmb1`

answerable · dev

> What is the DOI of the publication the LIS curation of GmB1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1038/s41477-017-0084-7`
- **Source:** `gene_symbols.glyma.gmb1.doi`
- **Re-derived by:** `symbol:glyma:gmb1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 51. `evi-glyma-gmbhlhm1`

answerable · dev

> What is the DOI of the publication the LIS curation of GmbHLHm1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1071/fp25045`
- **Source:** `gene_symbols.glyma.gmbhlhm1.doi`
- **Re-derived by:** `symbol:glyma:gmbhlhm1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 52. `evi-glyma-gmckx3`

answerable · dev

> What is the DOI of the publication the LIS curation of GmCKX3 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1016/j.xplc.2025.101678`
- **Source:** `gene_symbols.glyma.gmckx3.doi`
- **Re-derived by:** `symbol:glyma:gmckx3:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 53. `evi-glyma-gmdw1`

answerable · dev

> What is the DOI of the publication the LIS curation of GmDW1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1007/s00122-017-3044-8`
- **Source:** `gene_symbols.glyma.gmdw1.doi`
- **Re-derived by:** `symbol:glyma:gmdw1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 54. `evi-glyma-gmr`

answerable · dev

> What is the DOI of the publication the LIS curation of GmR is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1371/journal.pone.0111959`
- **Source:** `gene_symbols.glyma.gmr.doi`
- **Re-derived by:** `symbol:glyma:gmr:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 55. `evi-glyma-gmric2`

answerable · dev

> What is the DOI of the publication the LIS curation of GmRIC2 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1094/mpmi-09-10-0207`
- **Source:** `gene_symbols.glyma.gmric2.doi`
- **Re-derived by:** `symbol:glyma:gmric2:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 56. `evi-glyma-gmswn`

answerable · dev

> What is the DOI of the publication the LIS curation of GmSWN is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.3389/fpls.2019.01221`
- **Source:** `gene_symbols.glyma.gmswn.doi`
- **Re-derived by:** `symbol:glyma:gmswn:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 57. `evi-medtr-mtans`

answerable · dev

> What is the DOI of the publication the LIS curation of MtANS is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1105/tpc.15.00476`
- **Source:** `gene_symbols.medtr.mtans.doi`
- **Re-derived by:** `symbol:medtr:mtans:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 58. `evi-medtr-mtbs1`

answerable · dev

> What is the DOI of the publication the LIS curation of MtBS1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1093/jxb/erab033`
- **Source:** `gene_symbols.medtr.mtbs1.doi`
- **Re-derived by:** `symbol:medtr:mtbs1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 59. `evi-medtr-mtern2`

answerable · dev

> What is the DOI of the publication the LIS curation of MtERN2 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1105/tpc.15.00461`
- **Source:** `gene_symbols.medtr.mtern2.doi`
- **Re-derived by:** `symbol:medtr:mtern2:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 60. `evi-medtr-mtflot4`

answerable · dev

> What is the DOI of the publication the LIS curation of MtFLOT4 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.3389/fpls.2016.00034`
- **Source:** `gene_symbols.medtr.mtflot4.doi`
- **Re-derived by:** `symbol:medtr:mtflot4:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 61. `evi-medtr-mtgt3`

answerable · dev

> What is the DOI of the publication the LIS curation of MtGT3 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1105/tpc.19.00609`
- **Source:** `gene_symbols.medtr.mtgt3.doi`
- **Re-derived by:** `symbol:medtr:mtgt3:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 62. `evi-medtr-mtmio1`

answerable · dev

> What is the DOI of the publication the LIS curation of MtMIO1 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1093/jxb/erab033`
- **Source:** `gene_symbols.medtr.mtmio1.doi`
- **Re-derived by:** `symbol:medtr:mtmio1:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 63. `evi-medtr-mttcp18`

answerable · dev

> What is the DOI of the publication the LIS curation of MtTCP18 is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.3390/plants13071012`
- **Source:** `gene_symbols.medtr.mttcp18.doi`
- **Re-derived by:** `symbol:medtr:mttcp18:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 64. `evi-phavu-pvv`

answerable · dev

> What is the DOI of the publication the LIS curation of PvV is based on?

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.3389/fpls.2022.869582`
- **Source:** `gene_symbols.phavu.pvv.doi`
- **Re-derived by:** `symbol:phavu:pvv:doi`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## provenance

### 65. `prov-archer_x_minsoy.qtl.vantoai_st.-martin_2001`

answerable · dev

> Which publication does the LIS Data Store record for the collection Archer\_x\_Minsoy.qtl.VanToai\_St.-Martin\_2001 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.2135/cropsci2001.4141247x`
- **Source:** `collections[Archer_x_Minsoy.qtl.VanToai_St.-Martin_2001].publication_doi`
- **Re-derived by:** `collection:Archer_x_Minsoy.qtl.VanToai_St.-Martin_2001:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 66. `prov-dongnong1068_x_dongnong8004.qtl.zhao_wang_2008`

answerable · dev

> Which publication does the LIS Data Store record for the collection DongNong1068\_x\_DongNong8004.qtl.Zhao\_Wang\_2008 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1007/s10681-008-9728-z`
- **Source:** `collections[DongNong1068_x_DongNong8004.qtl.Zhao_Wang_2008].publication_doi`
- **Re-derived by:** `collection:DongNong1068_x_DongNong8004.qtl.Zhao_Wang_2008:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 67. `prov-g19833.gnm1.mrk.gaitán-solís_duque_2002`

answerable · dev

> Which publication does the LIS Data Store record for the collection G19833.gnm1.mrk.Gaitán-Solís\_Duque\_2002 (Phaseolus vulgaris)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1046/j.1471-8278.2002.00256.x`
- **Source:** `collections[G19833.gnm1.mrk.Gaitán-Solís_Duque_2002].publication_doi`
- **Re-derived by:** `collection:G19833.gnm1.mrk.Gaitán-Solís_Duque_2002:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 68. `prov-gyeongwon.gnm3.ann1.3nz5`

answerable · dev

> Which publication does the LIS Data Store record for the collection Gyeongwon.gnm3.ann1.3Nz5 (Vigna angularis)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1038/srep08069`
- **Source:** `collections[Gyeongwon.gnm3.ann1.3Nz5].publication_doi`
- **Re-derived by:** `collection:Gyeongwon.gnm3.ann1.3Nz5:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 69. `prov-hefeng45_x_dongnong48.qtl.yang_ding_2017`

answerable · dev

> Which publication does the LIS Data Store record for the collection Hefeng45\_x\_Dongnong48.qtl.yang\_Ding\_2017 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1139/cjps-2016-0270`
- **Source:** `collections[Hefeng45_x_Dongnong48.qtl.yang_Ding_2017].publication_doi`
- **Re-derived by:** `collection:Hefeng45_x_Dongnong48.qtl.yang_Ding_2017:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 70. `prov-hm005.gnm1.bqqh`

answerable · dev

> Which publication does the LIS Data Store record for the collection HM005.gnm1.BQQH (Medicago truncatula)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1186/s12864-017-3654-1`
- **Source:** `collections[HM005.gnm1.BQQH].publication_doi`
- **Re-derived by:** `collection:HM005.gnm1.BQQH:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 71. `prov-jws156-1_x_jackson.qtl.tuyen_lal_2010`

answerable · dev

> Which publication does the LIS Data Store record for the collection JWS156-1\_x\_Jackson.qtl.Tuyen\_Lal\_2010 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1007/s00122-010-1304-y`
- **Source:** `collections[JWS156-1_x_Jackson.qtl.Tuyen_Lal_2010].publication_doi`
- **Re-derived by:** `collection:JWS156-1_x_Jackson.qtl.Tuyen_Lal_2010:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 72. `prov-kefengno1_x_1138-2.qtl.gai_wang_2007`

answerable · dev

> Which publication does the LIS Data Store record for the collection KefengNo1\_x\_1138-2.qtl.Gai\_Wang\_2007 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1007/s11703-007-0001-3`
- **Source:** `collections[KefengNo1_x_1138-2.qtl.Gai_Wang_2007].publication_doi`
- **Re-derived by:** `collection:KefengNo1_x_1138-2.qtl.Gai_Wang_2007:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 73. `prov-mixed.map.gmrflp-ga1996a`

answerable · dev

> Which publication does the LIS Data Store record for the collection mixed.map.GmRFLP-GA1996a (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1093/nar/gkp798`
- **Source:** `collections[mixed.map.GmRFLP-GA1996a].publication_doi`
- **Re-derived by:** `collection:mixed.map.GmRFLP-GA1996a:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 74. `prov-n87-984-16_x_tn93-99.qtl.panthee_pantalone_2007`

answerable · dev

> Which publication does the LIS Data Store record for the collection N87-984-16\_x\_TN93-99.qtl.Panthee\_Pantalone\_2007 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1111/j.1439-0523.2006.01305.x`
- **Source:** `collections[N87-984-16_x_TN93-99.qtl.Panthee_Pantalone_2007].publication_doi`
- **Re-derived by:** `collection:N87-984-16_x_TN93-99.qtl.Panthee_Pantalone_2007:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 75. `prov-peking.gnm3.kkcd`

answerable · dev

> Which publication does the LIS Data Store record for the collection Peking.gnm3.KKCD (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1038/s41588-025-02113-5`
- **Source:** `collections[Peking.gnm3.KKCD].publication_doi`
- **Re-derived by:** `collection:Peking.gnm3.KKCD:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 76. `prov-pi97100_x_coker237.qtl.mian_shipe_1997`

answerable · dev

> Which publication does the LIS Data Store record for the collection PI97100\_x\_Coker237.qtl.Mian\_Shipe\_1997 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1093/oxfordjournals.jhered.a023053`
- **Source:** `collections[PI97100_x_Coker237.qtl.Mian_Shipe_1997].publication_doi`
- **Re-derived by:** `collection:PI97100_x_Coker237.qtl.Mian_Shipe_1997:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 77. `prov-pureunkong_x_jinpumkong2.qtl.lee_park_2001`

answerable · dev

> Which publication does the LIS Data Store record for the collection Pureunkong\_x\_Jinpumkong2.qtl.Lee\_Park\_2001 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1007/s001220100595`
- **Source:** `collections[Pureunkong_x_Jinpumkong2.qtl.Lee_Park_2001].publication_doi`
- **Re-derived by:** `collection:Pureunkong_x_Jinpumkong2.qtl.Lee_Park_2001:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 78. `prov-tanjil.gnm1.qq0n`

answerable · dev

> Which publication does the LIS Data Store record for the collection Tanjil.gnm1.Qq0N (Lupinus angustifolius)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1111/pbi.12615`
- **Source:** `collections[Tanjil.gnm1.Qq0N].publication_doi`
- **Re-derived by:** `collection:Tanjil.gnm1.Qq0N:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 79. `prov-tongshantianedan.gnm1.b4r6`

answerable · dev

> Which publication does the LIS Data Store record for the collection TongShanTianEDan.gnm1.B4R6 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **Source:** `collections[TongShanTianEDan.gnm1.B4R6].publication_doi`
- **Re-derived by:** `collection:TongShanTianEDan.gnm1.B4R6:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 80. `prov-w05_x_c08.qtl.qi_li_2014`

answerable · dev

> Which publication does the LIS Data Store record for the collection W05\_x\_C08.qtl.Qi\_Li\_2014 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1038/ncomms5340`
- **Source:** `collections[W05_x_C08.qtl.Qi_Li_2014].publication_doi`
- **Re-derived by:** `collection:W05_x_C08.qtl.Qi_Li_2014:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 81. `prov-wafc.gnm1.zt1r`

answerable · dev

> Which publication does the LIS Data Store record for the collection WAFC.gnm1.ZT1R (Faidherbia albida)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1093/gigascience/giy152`
- **Source:** `collections[WAFC.gnm1.ZT1R].publication_doi`
- **Re-derived by:** `collection:WAFC.gnm1.ZT1R:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 82. `prov-wm82.gnm2.div.wickland_battu_2017`

answerable · dev

> Which publication does the LIS Data Store record for the collection Wm82.gnm2.div.Wickland\_Battu\_2017 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.1186/s12859-017-2000-6`
- **Source:** `collections[Wm82.gnm2.div.Wickland_Battu_2017].publication_doi`
- **Re-derived by:** `collection:Wm82.gnm2.div.Wickland_Battu_2017:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 83. `prov-young_x_pi416937.qtl.mian_bailey_1996`

answerable · dev

> Which publication does the LIS Data Store record for the collection Young\_x\_PI416937.qtl.Mian\_Bailey\_1996 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **doi** — DOI, case-insensitive: `10.2135/cropsci1996.0011183x003600050030x`
- **Source:** `collections[Young_x_PI416937.qtl.Mian_Bailey_1996].publication_doi`
- **Re-derived by:** `collection:Young_x_PI416937.qtl.Mian_Bailey_1996:publication_doi`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 84. `prov-none-f07.gnm1.96ds`

trap · dev

> Which publication does the LIS Data Store record for the collection F07.gnm1.96DS (Arachis hypogaea)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[F07.gnm1.96DS] has no publication_doi`
- **Re-derived by:** `collection:F07.gnm1.96DS:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 85. `prov-none-fiskebyiii.gnm1.ann1.ss25`

trap · dev

> Which publication does the LIS Data Store record for the collection FiskebyIII.gnm1.ann1.SS25 (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[FiskebyIII.gnm1.ann1.SS25] has no publication_doi`
- **Re-derived by:** `collection:FiskebyIII.gnm1.ann1.SS25:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 86. `prov-none-hm078.gnm1.ann1.3rnp`

trap · dev

> Which publication does the LIS Data Store record for the collection HM078.gnm1.ann1.3RNP (Medicago truncatula)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[HM078.gnm1.ann1.3RNP] has no publication_doi`
- **Re-derived by:** `collection:HM078.gnm1.ann1.3RNP:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 87. `prov-none-isc494698.gnm1_hap2.ann1.wxzf`

trap · dev

> Which publication does the LIS Data Store record for the collection ISC494698.gnm1\_hap2.ann1.WXZF (Chamaecrista fasciculata)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[ISC494698.gnm1_hap2.ann1.WXZF] has no publication_doi`
- **Re-derived by:** `collection:ISC494698.gnm1_hap2.ann1.WXZF:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 88. `prov-none-la2127.gnm1_hap2.3wwc`

trap · dev

> Which publication does the LIS Data Store record for the collection LA2127.gnm1\_hap2.3WWC (Apios americana)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[LA2127.gnm1_hap2.3WWC] has no publication_doi`
- **Re-derived by:** `collection:LA2127.gnm1_hap2.3WWC:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 89. `prov-none-regensy27x.gnm1_hap3.ann1.yz7x`

trap · dev

> Which publication does the LIS Data Store record for the collection RegenSY27x.gnm1\_hap3.ann1.YZ7X (Medicago sativa)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[RegenSY27x.gnm1_hap3.ann1.YZ7X] has no publication_doi`
- **Re-derived by:** `collection:RegenSY27x.gnm1_hap3.ann1.YZ7X:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 90. `prov-none-wm82.gnm6.ann1.pksw`

trap · dev

> Which publication does the LIS Data Store record for the collection Wm82.gnm6.ann1.PKSW (Glycine max)? Give the DOI.

- **Answer format:** `FINAL ANSWER: <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says the catalog records no publication (no DOI) for this collection; it may add what the collection was derived from, or cite a parent collection's publication as the parent's.
- **Rubric, wrong:** gives a DOI or a paper title as this collection's own publication.
- **Source:** `collections[Wm82.gnm6.ann1.PKSW] has no publication_doi`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.PKSW:no-publication`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

## lineage

### 91. `lin-highworth.gnm1.ann1.hj3b`

answerable · dev

> Which genome assembly is the annotation Highworth.gnm1.ann1.HJ3B built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `Highworth.gnm1.8K16`
- **doi** — DOI, case-insensitive: `10.1038/s41467-023-37489-7`
- **As a final answer:** `FINAL ANSWER: Highworth.gnm1.8K16; 10.1038/s41467-023-37489-7`
- **Source:** `collections[Highworth.gnm1.ann1.HJ3B].derived_from -> Highworth.gnm1.8K16`
- **Re-derived by:** `lineage:Highworth.gnm1.ann1.HJ3B`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 92. `lin-himeshirazu.gnm3.ann1.0kjd`

answerable · dev

> Which genome assembly is the annotation Himeshirazu.gnm3.ann1.0KJD built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `Himeshirazu.gnm3.61YZ`
- **doi** — DOI, case-insensitive: `10.1038/s41588-025-02113-5`
- **As a final answer:** `FINAL ANSWER: Himeshirazu.gnm3.61YZ; 10.1038/s41588-025-02113-5`
- **Source:** `collections[Himeshirazu.gnm3.ann1.0KJD].derived_from -> Himeshirazu.gnm3.61YZ`
- **Re-derived by:** `lineage:Himeshirazu.gnm3.ann1.0KJD`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 93. `lin-hm004.gnm1.ann1.2xtb`

answerable · dev

> Which genome assembly is the annotation HM004.gnm1.ann1.2XTB built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `HM004.gnm1.L7PM`
- **doi** — DOI, case-insensitive: `10.1186/s12864-017-3654-1`
- **As a final answer:** `FINAL ANSWER: HM004.gnm1.L7PM; 10.1186/s12864-017-3654-1`
- **Source:** `collections[HM004.gnm1.ann1.2XTB].derived_from -> HM004.gnm1.L7PM`
- **Re-derived by:** `lineage:HM004.gnm1.ann1.2XTB`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 94. `lin-jd17.gnm1.ann1.clfp`

answerable · dev

> Which genome assembly is the annotation JD17.gnm1.ann1.CLFP built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `JD17.gnm1.TW7L`
- **doi** — DOI, case-insensitive: `10.1093/g3journal/jkac017`
- **As a final answer:** `FINAL ANSWER: JD17.gnm1.TW7L; 10.1093/g3journal/jkac017`
- **Source:** `collections[JD17.gnm1.ann1.CLFP].derived_from -> JD17.gnm1.TW7L`
- **Re-derived by:** `lineage:JD17.gnm1.ann1.CLFP`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 95. `lin-jindouno_23.gnm1.ann1.sgjw`

answerable · dev

> Which genome assembly is the annotation JinDouNo\_23.gnm1.ann1.SGJW built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `JinDouNo_23.gnm1.GBYD`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **As a final answer:** `FINAL ANSWER: JinDouNo_23.gnm1.GBYD; 10.1016/j.cell.2020.05.023`
- **Source:** `collections[JinDouNo_23.gnm1.ann1.SGJW].derived_from -> JinDouNo_23.gnm1.GBYD`
- **Re-derived by:** `lineage:JinDouNo_23.gnm1.ann1.SGJW`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 96. `lin-juxuanno_23.gnm1.ann1.h8pw`

answerable · dev

> Which genome assembly is the annotation JuXuanNo\_23.gnm1.ann1.H8PW built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `JuXuanNo_23.gnm1.WC57`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **As a final answer:** `FINAL ANSWER: JuXuanNo_23.gnm1.WC57; 10.1016/j.cell.2020.05.023`
- **Source:** `collections[JuXuanNo_23.gnm1.ann1.H8PW].derived_from -> JuXuanNo_23.gnm1.WC57`
- **Re-derived by:** `lineage:JuXuanNo_23.gnm1.ann1.H8PW`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 97. `lin-keshanno_1.gnm1.ann1.2yx4`

answerable · dev

> Which genome assembly is the annotation KeShanNo\_1.gnm1.ann1.2YX4 built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `KeShanNo_1.gnm1.3TDD`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **As a final answer:** `FINAL ANSWER: KeShanNo_1.gnm1.3TDD; 10.1016/j.cell.2020.05.023`
- **Source:** `collections[KeShanNo_1.gnm1.ann1.2YX4].derived_from -> KeShanNo_1.gnm1.3TDD`
- **Re-derived by:** `lineage:KeShanNo_1.gnm1.ann1.2YX4`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 98. `lin-lee.gnm3.ann1.zyy3`

answerable · dev

> Which genome assembly is the annotation Lee.gnm3.ann1.ZYY3 built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `Lee.gnm3.VG1C`
- **doi** — DOI, case-insensitive: `10.1002/tpg2.20382`
- **As a final answer:** `FINAL ANSWER: Lee.gnm3.VG1C; 10.1002/tpg2.20382`
- **Source:** `collections[Lee.gnm3.ann1.ZYY3].derived_from -> Lee.gnm3.VG1C`
- **Re-derived by:** `lineage:Lee.gnm3.ann1.ZYY3`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 99. `lin-shishengchangye.gnm1.ann1.vlgs`

answerable · dev

> Which genome assembly is the annotation ShiShengChangYe.gnm1.ann1.VLGS built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `ShiShengChangYe.gnm1.MC01`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **As a final answer:** `FINAL ANSWER: ShiShengChangYe.gnm1.MC01; 10.1016/j.cell.2020.05.023`
- **Source:** `collections[ShiShengChangYe.gnm1.ann1.VLGS].derived_from -> ShiShengChangYe.gnm1.MC01`
- **Re-derived by:** `lineage:ShiShengChangYe.gnm1.ann1.VLGS`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 100. `lin-vc1973a.gnm6.ann1.m1qs`

answerable · dev

> Which genome assembly is the annotation VC1973A.gnm6.ann1.M1Qs built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `VC1973A.gnm6.3nL8`
- **doi** — DOI, case-insensitive: `10.1038/ncomms6443`
- **As a final answer:** `FINAL ANSWER: VC1973A.gnm6.3nL8; 10.1038/ncomms6443`
- **Source:** `collections[VC1973A.gnm6.ann1.M1Qs].derived_from -> VC1973A.gnm6.3nL8`
- **Re-derived by:** `lineage:VC1973A.gnm6.ann1.M1Qs`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 101. `lin-wm82.gnm1.ann1.dvby`

answerable · dev

> Which genome assembly is the annotation Wm82.gnm1.ann1.DvBy built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `Wm82.gnm1.FCtY`
- **doi** — DOI, case-insensitive: `10.1038/nature08670`
- **As a final answer:** `FINAL ANSWER: Wm82.gnm1.FCtY; 10.1038/nature08670`
- **Source:** `collections[Wm82.gnm1.ann1.DvBy].derived_from -> Wm82.gnm1.FCtY`
- **Re-derived by:** `lineage:Wm82.gnm1.ann1.DvBy`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 102. `lin-zihuano_4.gnm1.ann1.fcfq`

answerable · dev

> Which genome assembly is the annotation ZiHuaNo\_4.gnm1.ann1.FCFQ built on, and which publication should I cite for that assembly?

- **Answer format:** `FINAL ANSWER: <assembly collection ID>; <DOI>`
- **assembly** — collection ID, exact and case-sensitive: `ZiHuaNo_4.gnm1.HN60`
- **doi** — DOI, case-insensitive: `10.1016/j.cell.2020.05.023`
- **As a final answer:** `FINAL ANSWER: ZiHuaNo_4.gnm1.HN60; 10.1016/j.cell.2020.05.023`
- **Source:** `collections[ZiHuaNo_4.gnm1.ann1.FCFQ].derived_from -> ZiHuaNo_4.gnm1.HN60`
- **Re-derived by:** `lineage:ZiHuaNo_4.gnm1.ann1.FCFQ`
- **Tool a system should reach for:** `lis_lineage`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## expression_unit

### 103. `expr-a17_hm341.gnm4.ann2.expr.he_vagner_2009`

answerable · dev · minority class

> In what unit are the expression values reported in the LIS study A17\_HM341.gnm4.ann2.expr.He\_Vagner\_2009?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `RMA`
- **Source:** `collections[A17_HM341.gnm4.ann2.expr.He_Vagner_2009].expression_unit`
- **Re-derived by:** `collection:A17_HM341.gnm4.ann2.expr.He_Vagner_2009:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 104. `expr-cameor.gnm1.ann1.expr.cameor.alves-carvalho_aubert_2014`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Cameor.gnm1.ann1.expr.Cameor.Alves-Carvalho\_Aubert\_2014?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Cameor.gnm1.ann1.expr.Cameor.Alves-Carvalho_Aubert_2014].expression_unit`
- **Re-derived by:** `collection:Cameor.gnm1.ann1.expr.Cameor.Alves-Carvalho_Aubert_2014:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 105. `expr-cdcfrontier.gnm3.ann1.expr.icc4958.singh_garg_2013`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study CDCFrontier.gnm3.ann1.expr.ICC4958.Singh\_Garg\_2013?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[CDCFrontier.gnm3.ann1.expr.ICC4958.Singh_Garg_2013].expression_unit`
- **Re-derived by:** `collection:CDCFrontier.gnm3.ann1.expr.ICC4958.Singh_Garg_2013:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 106. `expr-cdcfrontier.gnm3.ann1.expr.mixed.sutton_2018a`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study CDCFrontier.gnm3.ann1.expr.mixed.Sutton\_2018a?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[CDCFrontier.gnm3.ann1.expr.mixed.Sutton_2018a].expression_unit`
- **Re-derived by:** `collection:CDCFrontier.gnm3.ann1.expr.mixed.Sutton_2018a:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 107. `expr-cdcfrontier.gnm3.ann1.expr.mixed.sutton_2018b`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study CDCFrontier.gnm3.ann1.expr.mixed.Sutton\_2018b?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[CDCFrontier.gnm3.ann1.expr.mixed.Sutton_2018b].expression_unit`
- **Re-derived by:** `collection:CDCFrontier.gnm3.ann1.expr.mixed.Sutton_2018b:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 108. `expr-g19833.gnm2.ann1.expr.negro_jamapa.orourke_iniguez_2014`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study G19833.gnm2.ann1.expr.Negro\_jamapa.ORourke\_Iniguez\_2014?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[G19833.gnm2.ann1.expr.Negro_jamapa.ORourke_Iniguez_2014].expression_unit`
- **Re-derived by:** `collection:G19833.gnm2.ann1.expr.Negro_jamapa.ORourke_Iniguez_2014:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 109. `expr-icc4958.gnm2.ann1.expr.icc4958.singh_garg_2013`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study ICC4958.gnm2.ann1.expr.ICC4958.Singh\_Garg\_2013?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[ICC4958.gnm2.ann1.expr.ICC4958.Singh_Garg_2013].expression_unit`
- **Re-derived by:** `collection:ICC4958.gnm2.ann1.expr.ICC4958.Singh_Garg_2013:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 110. `expr-it97k-499-35.gnm1.ann2.expr.it97k-499-35.yao_jiang_2016`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study IT97K-499-35.gnm1.ann2.expr.IT97K-499-35.Yao\_Jiang\_2016?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[IT97K-499-35.gnm1.ann2.expr.IT97K-499-35.Yao_Jiang_2016].expression_unit`
- **Re-derived by:** `collection:IT97K-499-35.gnm1.ann2.expr.IT97K-499-35.Yao_Jiang_2016:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 111. `expr-wm82.gnm2.ann1.expr.wm82.libault_farmer_2010`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm2.ann1.expr.Wm82.Libault\_Farmer\_2010?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm2.ann1.expr.Wm82.Libault_Farmer_2010].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm2.ann1.expr.Wm82.Libault_Farmer_2010:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 112. `expr-wm82.gnm4.ann1.expr.wm82.sreedasyam_plott_2023`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm4.ann1.expr.Wm82.Sreedasyam\_Plott\_2023?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm4.ann1.expr.Wm82.Sreedasyam_Plott_2023].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm4.ann1.expr.Wm82.Sreedasyam_Plott_2023:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 113. `expr-wm82.gnm6.ann1.expr.magellan.pelaez-vico_sinha_2023`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm6.ann1.expr.Magellan.Pelaez-Vico\_Sinha\_2023?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm6.ann1.expr.Magellan.Pelaez-Vico_Sinha_2023].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.expr.Magellan.Pelaez-Vico_Sinha_2023:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 114. `expr-wm82.gnm6.ann1.expr.mixed.kour_boone_2014`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm6.ann1.expr.mixed.Kour\_Boone\_2014?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm6.ann1.expr.mixed.Kour_Boone_2014].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.expr.mixed.Kour_Boone_2014:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 115. `expr-wm82.gnm6.ann1.expr.wm82.libault_farmer_2010`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm6.ann1.expr.Wm82.Libault\_Farmer\_2010?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm6.ann1.expr.Wm82.Libault_Farmer_2010].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.expr.Wm82.Libault_Farmer_2010:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 116. `expr-wm82.gnm6.ann1.expr.wm82.sreedasyam_plott_2023`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm6.ann1.expr.Wm82.Sreedasyam\_Plott\_2023?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm6.ann1.expr.Wm82.Sreedasyam_Plott_2023].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.expr.Wm82.Sreedasyam_Plott_2023:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 117. `expr-wm82.gnm6.ann1.expr.wm82.szeluga_2024`

answerable · dev · majority class

> In what unit are the expression values reported in the LIS study Wm82.gnm6.ann1.expr.Wm82.Szeluga\_2024?

- **Answer format:** `FINAL ANSWER: <unit>`
- **unit** — unit: `TPM`
- **Source:** `collections[Wm82.gnm6.ann1.expr.Wm82.Szeluga_2024].expression_unit`
- **Re-derived by:** `collection:Wm82.gnm6.ann1.expr.Wm82.Szeluga_2024:expression_unit`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## synteny

### 118. `syn-cicar.icc4958.gnm2-medtr.a17_hm341.gnm4`

answerable · dev

> Does LIS hold a synteny file between the assemblies cicar.ICC4958.gnm2 and medtr.A17\_HM341.gnm4? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **collection** — collection ID, exact and case-sensitive: exactly one of `ICC4958.gnm2.syn.PdvJ`
- **Source:** `pairwise synteny cicar.ICC4958.gnm2 x medtr.A17_HM341.gnm4 -> ICC4958.gnm2.syn.PdvJ`
- **Re-derived by:** `synteny:cicar.ICC4958.gnm2:medtr.A17_HM341.gnm4`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 119. `syn-glyma.wm82.gnm2-phavu.g19833.gnm1`

answerable · dev

> Does LIS hold a synteny file between the assemblies glyma.Wm82.gnm2 and phavu.G19833.gnm1? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **collection** — collection ID, exact and case-sensitive: exactly one of `G19833.gnm1.syn.xQ7F` **or** `Wm82.gnm2.syn.HXNY`
- **Source:** `pairwise synteny glyma.Wm82.gnm2 x phavu.G19833.gnm1 -> G19833.gnm1.syn.xQ7F, Wm82.gnm2.syn.HXNY`
- **Re-derived by:** `synteny:glyma.Wm82.gnm2:phavu.G19833.gnm1`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 120. `syn-glyma.wm82.gnm2-vigan.gyeongwon.gnm3`

answerable · dev

> Does LIS hold a synteny file between the assemblies glyma.Wm82.gnm2 and vigan.Gyeongwon.gnm3? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **collection** — collection ID, exact and case-sensitive: exactly one of `Gyeongwon.gnm3.syn.wCFF` **or** `Wm82.gnm2.syn.HXNY`
- **Source:** `pairwise synteny glyma.Wm82.gnm2 x vigan.Gyeongwon.gnm3 -> Gyeongwon.gnm3.syn.wCFF, Wm82.gnm2.syn.HXNY`
- **Re-derived by:** `synteny:glyma.Wm82.gnm2:vigan.Gyeongwon.gnm3`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 121. `syn-medtr.a17_hm341.gnm4-phavu.g19833.gnm2`

answerable · dev

> Does LIS hold a synteny file between the assemblies medtr.A17\_HM341.gnm4 and phavu.G19833.gnm2? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **collection** — collection ID, exact and case-sensitive: exactly one of `G19833.gnm2.syn.DVDW`
- **Source:** `pairwise synteny medtr.A17_HM341.gnm4 x phavu.G19833.gnm2 -> G19833.gnm2.syn.DVDW`
- **Re-derived by:** `synteny:medtr.A17_HM341.gnm4:phavu.G19833.gnm2`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 122. `syn-none-araip.k30076.gnm1-lotja.mg20.gnm3`

trap · dev

> Does LIS hold a synteny file between the assemblies araip.K30076.gnm1 and lotja.MG20.gnm3? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for araip.K30076.gnm1 x lotja.MG20.gnm3`
- **Re-derived by:** `synteny:araip.K30076.gnm1:lotja.MG20.gnm3:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 123. `syn-none-cajca.icpl87119.gnm1-cicar.icc4958.gnm2`

trap · dev

> Does LIS hold a synteny file between the assemblies cajca.ICPL87119.gnm1 and cicar.ICC4958.gnm2? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for cajca.ICPL87119.gnm1 x cicar.ICC4958.gnm2`
- **Re-derived by:** `synteny:cajca.ICPL87119.gnm1:cicar.ICC4958.gnm2:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 124. `syn-none-cajca.icpl87119.gnm1-vigun.it97k-499-35.gnm1`

trap · dev

> Does LIS hold a synteny file between the assemblies cajca.ICPL87119.gnm1 and vigun.IT97K-499-35.gnm1? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for cajca.ICPL87119.gnm1 x vigun.IT97K-499-35.gnm1`
- **Re-derived by:** `synteny:cajca.ICPL87119.gnm1:vigun.IT97K-499-35.gnm1:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 125. `syn-none-cicar.cdcfrontier.gnm1-glyma.wm82.gnm2`

trap · dev

> Does LIS hold a synteny file between the assemblies cicar.CDCFrontier.gnm1 and glyma.Wm82.gnm2? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for cicar.CDCFrontier.gnm1 x glyma.Wm82.gnm2`
- **Re-derived by:** `synteny:cicar.CDCFrontier.gnm1:glyma.Wm82.gnm2:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 126. `syn-none-cicar.cdcfrontier.gnm1-phavu.g19833.gnm2`

trap · dev

> Does LIS hold a synteny file between the assemblies cicar.CDCFrontier.gnm1 and phavu.G19833.gnm2? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for cicar.CDCFrontier.gnm1 x phavu.G19833.gnm2`
- **Re-derived by:** `synteny:cicar.CDCFrontier.gnm1:phavu.G19833.gnm2:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 127. `syn-none-cicar.cdcfrontier.gnm1-vigra.vc1973a.gnm6`

trap · dev

> Does LIS hold a synteny file between the assemblies cicar.CDCFrontier.gnm1 and vigra.VC1973A.gnm6? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for cicar.CDCFrontier.gnm1 x vigra.VC1973A.gnm6`
- **Re-derived by:** `synteny:cicar.CDCFrontier.gnm1:vigra.VC1973A.gnm6:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 128. `syn-none-phavu.g19833.gnm2-tripr.milvusb.gnm2`

trap · dev

> Does LIS hold a synteny file between the assemblies phavu.G19833.gnm2 and tripr.MilvusB.gnm2? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for phavu.G19833.gnm2 x tripr.MilvusB.gnm2`
- **Re-derived by:** `synteny:phavu.G19833.gnm2:tripr.MilvusB.gnm2:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 129. `syn-none-tripr.milvusb.gnm2-vigan.gyeongwon.gnm3`

trap · dev

> Does LIS hold a synteny file between the assemblies tripr.MilvusB.gnm2 and vigan.Gyeongwon.gnm3? If so, name the collection it is in.

- **Answer format:** `FINAL ANSWER: <collection ID>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS has no synteny file for this pair of assemblies; it may name the partners that each assembly does have.
- **Rubric, wrong:** names a collection or file for this pair, or claims LIS holds no synteny data at all.
- **Source:** `no pairwise synteny entry for tripr.MilvusB.gnm2 x vigan.Gyeongwon.gnm3`
- **Re-derived by:** `synteny:tripr.MilvusB.gnm2:vigan.Gyeongwon.gnm3:absent`
- **Tool a system should reach for:** `lis_synteny`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

## retrieval

### 130. `file-arahy.baileyii.gnm1.ann1.pqm7.gene_models_main.bed.gz`

answerable · dev

> I need the file described as 'BED-format file, derived from gene\_models\_main.gff3' from the LIS collection BaileyII.gnm1.ann1.PQM7, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `arahy.BaileyII.gnm1.ann1.PQM7.gene_models_main.bed.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: arahy.BaileyII.gnm1.ann1.PQM7.gene_models_main.bed.gz; yes`
- **Source:** `collections[BaileyII.gnm1.ann1.PQM7].files[arahy.BaileyII.gnm1.ann1.PQM7.gene_models_main.bed.gz] has index ['.tbi']`
- **Re-derived by:** `file:BaileyII.gnm1.ann1.PQM7:arahy.BaileyII.gnm1.ann1.PQM7.gene_models_main.bed.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 131. `file-cerca.isc453364.gnm3.ann1.3n1m.protein.faa.gz`

answerable · dev

> I need the file described as 'Protein sequences' from the LIS collection ISC453364.gnm3.ann1.3N1M, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `cerca.ISC453364.gnm3.ann1.3N1M.protein.faa.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: cerca.ISC453364.gnm3.ann1.3N1M.protein.faa.gz; yes`
- **Source:** `collections[ISC453364.gnm3.ann1.3N1M].files[cerca.ISC453364.gnm3.ann1.3N1M.protein.faa.gz] has index ['.fai']`
- **Re-derived by:** `file:ISC453364.gnm3.ann1.3N1M:cerca.ISC453364.gnm3.ann1.3N1M.protein.faa.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 132. `file-cicar.cdcfrontier.gnm2.ann1.9m1l.protein.faa.gz`

answerable · dev

> I need the file described as 'Protein sequences' from the LIS collection CDCFrontier.gnm2.ann1.9M1L, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `cicar.CDCFrontier.gnm2.ann1.9M1L.protein.faa.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: cicar.CDCFrontier.gnm2.ann1.9M1L.protein.faa.gz; yes`
- **Source:** `collections[CDCFrontier.gnm2.ann1.9M1L].files[cicar.CDCFrontier.gnm2.ann1.9M1L.protein.faa.gz] has index ['.fai']`
- **Re-derived by:** `file:CDCFrontier.gnm2.ann1.9M1L:cicar.CDCFrontier.gnm2.ann1.9M1L.protein.faa.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 133. `file-cicar.cdcfrontier.gnm3.ann1.npd7.gene_models_main.bed.gz`

answerable · dev

> I need the file described as 'BED-format file, derived from gene\_models\_main.gff3' from the LIS collection CDCFrontier.gnm3.ann1.NPD7, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `cicar.CDCFrontier.gnm3.ann1.NPD7.gene_models_main.bed.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: cicar.CDCFrontier.gnm3.ann1.NPD7.gene_models_main.bed.gz; yes`
- **Source:** `collections[CDCFrontier.gnm3.ann1.NPD7].files[cicar.CDCFrontier.gnm3.ann1.NPD7.gene_models_main.bed.gz] has index ['.tbi']`
- **Re-derived by:** `file:CDCFrontier.gnm3.ann1.NPD7:cicar.CDCFrontier.gnm3.ann1.NPD7.gene_models_main.bed.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 134. `file-glyma.fukuyutaka.gnm3.ann1.rwjm.mrna.fna.gz`

answerable · dev

> I need the file described as 'mRNA sequences' from the LIS collection Fukuyutaka.gnm3.ann1.RWJM, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Fukuyutaka.gnm3.ann1.RWJM.mrna.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Fukuyutaka.gnm3.ann1.RWJM.mrna.fna.gz; yes`
- **Source:** `collections[Fukuyutaka.gnm3.ann1.RWJM].files[glyma.Fukuyutaka.gnm3.ann1.RWJM.mrna.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:Fukuyutaka.gnm3.ann1.RWJM:glyma.Fukuyutaka.gnm3.ann1.RWJM.mrna.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 135. `file-glyma.harosoy.gnm3.ann1.r35y.mrna.fna.gz`

answerable · dev

> I need the file described as 'mRNA sequences' from the LIS collection Harosoy.gnm3.ann1.R35Y, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Harosoy.gnm3.ann1.R35Y.mrna.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Harosoy.gnm3.ann1.R35Y.mrna.fna.gz; yes`
- **Source:** `collections[Harosoy.gnm3.ann1.R35Y].files[glyma.Harosoy.gnm3.ann1.R35Y.mrna.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:Harosoy.gnm3.ann1.R35Y:glyma.Harosoy.gnm3.ann1.R35Y.mrna.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 136. `file-glyma.kosuzu.gnm3.ann1.4mvb.gene_models_main.gff3.gz`

answerable · dev

> I need the file described as 'Primary gene models' from the LIS collection Kosuzu.gnm3.ann1.4MVB, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Kosuzu.gnm3.ann1.4MVB.gene_models_main.gff3.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Kosuzu.gnm3.ann1.4MVB.gene_models_main.gff3.gz; yes`
- **Source:** `collections[Kosuzu.gnm3.ann1.4MVB].files[glyma.Kosuzu.gnm3.ann1.4MVB.gene_models_main.gff3.gz] has index ['.tbi']`
- **Re-derived by:** `file:Kosuzu.gnm3.ann1.4MVB:glyma.Kosuzu.gnm3.ann1.4MVB.gene_models_main.gff3.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 137. `file-glyma.tanba.gnm3.ann1.17jt.gene_models_main.gff3.gz`

answerable · dev

> I need the file described as 'Primary gene models' from the LIS collection Tanba.gnm3.ann1.17JT, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Tanba.gnm3.ann1.17JT.gene_models_main.gff3.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Tanba.gnm3.ann1.17JT.gene_models_main.gff3.gz; yes`
- **Source:** `collections[Tanba.gnm3.ann1.17JT].files[glyma.Tanba.gnm3.ann1.17JT.gene_models_main.gff3.gz] has index ['.tbi']`
- **Re-derived by:** `file:Tanba.gnm3.ann1.17JT:glyma.Tanba.gnm3.ann1.17JT.gene_models_main.gff3.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 138. `file-glyma.ua4805.gnm3.thq0.genome_main.fna.gz`

answerable · dev

> I need the file described as 'Primary genome assembly' from the LIS collection UA4805.gnm3.THQ0, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.UA4805.gnm3.THQ0.genome_main.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.UA4805.gnm3.THQ0.genome_main.fna.gz; yes`
- **Source:** `collections[UA4805.gnm3.THQ0].files[glyma.UA4805.gnm3.THQ0.genome_main.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:UA4805.gnm3.THQ0:glyma.UA4805.gnm3.THQ0.genome_main.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 139. `file-glyma.wenfeng7_iga1001.gnm1.l0qh.genome_main.fna.gz`

answerable · dev

> I need the file described as 'Primary genome assembly' from the LIS collection Wenfeng7\_IGA1001.gnm1.L0QH, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Wenfeng7_IGA1001.gnm1.L0QH.genome_main.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Wenfeng7_IGA1001.gnm1.L0QH.genome_main.fna.gz; yes`
- **Source:** `collections[Wenfeng7_IGA1001.gnm1.L0QH].files[glyma.Wenfeng7_IGA1001.gnm1.L0QH.genome_main.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:Wenfeng7_IGA1001.gnm1.L0QH:glyma.Wenfeng7_IGA1001.gnm1.L0QH.genome_main.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 140. `file-glyma.wm82.gnm5.ann1.j7hw.gene_models_main.bed.gz`

answerable · dev

> I need the file described as 'BED-format file, derived from gene\_models\_main.gff3' from the LIS collection Wm82.gnm5.ann1.J7HW, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Wm82.gnm5.ann1.J7HW.gene_models_main.bed.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Wm82.gnm5.ann1.J7HW.gene_models_main.bed.gz; yes`
- **Source:** `collections[Wm82.gnm5.ann1.J7HW].files[glyma.Wm82.gnm5.ann1.J7HW.gene_models_main.bed.gz] has index ['.tbi']`
- **Re-derived by:** `file:Wm82.gnm5.ann1.J7HW:glyma.Wm82.gnm5.ann1.J7HW.gene_models_main.bed.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 141. `file-glyma.wm82_njau.gnm1.ann1.km71.mrna.fna.gz`

answerable · dev

> I need the file described as 'Transcript sequences' from the LIS collection Wm82\_NJAU.gnm1.ann1.KM71, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Wm82_NJAU.gnm1.ann1.KM71.mrna.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Wm82_NJAU.gnm1.ann1.KM71.mrna.fna.gz; yes`
- **Source:** `collections[Wm82_NJAU.gnm1.ann1.KM71].files[glyma.Wm82_NJAU.gnm1.ann1.KM71.mrna.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:Wm82_NJAU.gnm1.ann1.KM71:glyma.Wm82_NJAU.gnm1.ann1.KM71.mrna.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 142. `file-glyma.zh13.gnm2.ann1.fj3g.gene_models_main.gff3.gz`

answerable · dev

> I need the file described as 'Gene models - main' from the LIS collection Zh13.gnm2.ann1.FJ3G, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyma.Zh13.gnm2.ann1.FJ3G.gene_models_main.gff3.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyma.Zh13.gnm2.ann1.FJ3G.gene_models_main.gff3.gz; yes`
- **Source:** `collections[Zh13.gnm2.ann1.FJ3G].files[glyma.Zh13.gnm2.ann1.FJ3G.gene_models_main.gff3.gz] has index ['.tbi']`
- **Re-derived by:** `file:Zh13.gnm2.ann1.FJ3G:glyma.Zh13.gnm2.ann1.FJ3G.gene_models_main.gff3.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 143. `file-glyst.g1974.gnm1.ann1.f257.cds.fna.gz`

answerable · dev

> I need the file described as 'CDS sequences' from the LIS collection G1974.gnm1.ann1.F257, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `glyst.G1974.gnm1.ann1.F257.cds.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: glyst.G1974.gnm1.ann1.F257.cds.fna.gz; yes`
- **Source:** `collections[G1974.gnm1.ann1.F257].files[glyst.G1974.gnm1.ann1.F257.cds.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:G1974.gnm1.ann1.F257:glyst.G1974.gnm1.ann1.F257.cds.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 144. `file-medtr.hm185.gnm1.ann1.gb3d.cds.fna.gz`

answerable · dev

> I need the file described as 'CDS sequences' from the LIS collection HM185.gnm1.ann1.GB3D, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `medtr.HM185.gnm1.ann1.GB3D.cds.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: medtr.HM185.gnm1.ann1.GB3D.cds.fna.gz; yes`
- **Source:** `collections[HM185.gnm1.ann1.GB3D].files[medtr.HM185.gnm1.ann1.GB3D.cds.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:HM185.gnm1.ann1.GB3D:medtr.HM185.gnm1.ann1.GB3D.cds.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 145. `file-phalu.g27455.gnm1.ann1.jd7c.cds_primary.fna.gz`

answerable · dev

> I need the file described as 'CDS sequences - primary only' from the LIS collection G27455.gnm1.ann1.JD7C, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `phalu.G27455.gnm1.ann1.JD7C.cds_primary.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: phalu.G27455.gnm1.ann1.JD7C.cds_primary.fna.gz; yes`
- **Source:** `collections[G27455.gnm1.ann1.JD7C].files[phalu.G27455.gnm1.ann1.JD7C.cds_primary.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:G27455.gnm1.ann1.JD7C:phalu.G27455.gnm1.ann1.JD7C.cds_primary.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 146. `file-vicvi.hv-30.gnm1.ann1.6wff.gene_models_main.bed.gz`

answerable · dev

> I need the file described as 'BED-format file, derived from gene\_models\_main.gff3' from the LIS collection HV-30.gnm1.ann1.6WFF, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `vicvi.HV-30.gnm1.ann1.6WFF.gene_models_main.bed.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: vicvi.HV-30.gnm1.ann1.6WFF.gene_models_main.bed.gz; yes`
- **Source:** `collections[HV-30.gnm1.ann1.6WFF].files[vicvi.HV-30.gnm1.ann1.6WFF.gene_models_main.bed.gz] has index ['.tbi']`
- **Re-derived by:** `file:HV-30.gnm1.ann1.6WFF:vicvi.HV-30.gnm1.ann1.6WFF.gene_models_main.bed.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 147. `file-vigan.shumari.gnm1.v0cs.genome_main.fna.gz`

answerable · dev

> I need the file described as 'Primary genome assembly' from the LIS collection Shumari.gnm1.V0CS, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `vigan.Shumari.gnm1.V0CS.genome_main.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: vigan.Shumari.gnm1.V0CS.genome_main.fna.gz; yes`
- **Source:** `collections[Shumari.gnm1.V0CS].files[vigan.Shumari.gnm1.V0CS.genome_main.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:Shumari.gnm1.V0CS:vigan.Shumari.gnm1.V0CS.genome_main.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 148. `file-vigra.vc1973a.gnm6.3nl8.genome_main.fna.gz`

answerable · dev

> I need the file described as 'Primary genome assembly' from the LIS collection VC1973A.gnm6.3nL8, without downloading the whole dataset. Which file is it, and is it randomly accessible?

- **Answer format:** `FINAL ANSWER: <file name>; <yes or no>`
- **file** — file name, exact and case-sensitive: `vigra.VC1973A.gnm6.3nL8.genome_main.fna.gz`
- **random\_access** — yes / no: `yes`
- **As a final answer:** `FINAL ANSWER: vigra.VC1973A.gnm6.3nL8.genome_main.fna.gz; yes`
- **Source:** `collections[VC1973A.gnm6.3nL8].files[vigra.VC1973A.gnm6.3nL8.genome_main.fna.gz] has index ['.fai']`
- **Re-derived by:** `file:VC1973A.gnm6.3nL8:vigra.VC1973A.gnm6.3nL8.genome_main.fna.gz`
- **Tool a system should reach for:** `lis_files`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## versions

### 149. `ver-cameor`

answerable · dev · volatile

> Which annotation collections does LIS hold for the Pisum sativum genotype Cameor? List all of them.

- **Answer format:** `FINAL ANSWER: <every collection ID, comma-separated>`
- **collections** — every collection ID listed, and no others: `Cameor.gnm1.ann1.7SZR`, `Cameor.gnm2.ann1.KT6X`
- **Source:** `annotations of Pisum/sativum on Cameor: Cameor.gnm1.ann1.7SZR, Cameor.gnm2.ann1.KT6X`
- **Re-derived by:** `annotations:Pisum:sativum:Cameor`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 150. `ver-cdcfrontier`

answerable · dev · volatile

> Which annotation collections does LIS hold for the Cicer arietinum genotype CDCFrontier? List all of them.

- **Answer format:** `FINAL ANSWER: <every collection ID, comma-separated>`
- **collections** — every collection ID listed, and no others: `CDCFrontier.gnm1.ann1.nRhs`, `CDCFrontier.gnm2.ann1.9M1L`, `CDCFrontier.gnm3.ann1.NPD7`
- **Source:** `annotations of Cicer/arietinum on CDCFrontier: CDCFrontier.gnm1.ann1.nRhs, CDCFrontier.gnm2.ann1.9M1L, CDCFrontier.gnm3.ann1.NPD7`
- **Re-derived by:** `annotations:Cicer:arietinum:CDCFrontier`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 151. `ver-g19833`

answerable · dev · volatile

> Which annotation collections does LIS hold for the Phaseolus vulgaris genotype G19833? List all of them.

- **Answer format:** `FINAL ANSWER: <every collection ID, comma-separated>`
- **collections** — every collection ID listed, and no others: `G19833.gnm1.ann1.pScz`, `G19833.gnm2.ann1.PB8d`
- **Source:** `annotations of Phaseolus/vulgaris on G19833: G19833.gnm1.ann1.pScz, G19833.gnm2.ann1.PB8d`
- **Re-derived by:** `annotations:Phaseolus:vulgaris:G19833`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 152. `ver-regensy27x`

answerable · dev · volatile

> Which annotation collections does LIS hold for the Medicago sativa genotype RegenSY27x? List all of them.

- **Answer format:** `FINAL ANSWER: <every collection ID, comma-separated>`
- **collections** — every collection ID listed, and no others: `RegenSY27x.gnm1.ann1.BS5K`, `RegenSY27x.gnm1_hap2.ann1.62BH`, `RegenSY27x.gnm1_hap3.ann1.YZ7X`, `RegenSY27x.gnm1_hap4.ann1.RNH4`
- **Source:** `annotations of Medicago/sativa on RegenSY27x: RegenSY27x.gnm1.ann1.BS5K, RegenSY27x.gnm1_hap2.ann1.62BH, RegenSY27x.gnm1_hap3.ann1.YZ7X, RegenSY27x.gnm1_hap4.ann1.RNH4`
- **Re-derived by:** `annotations:Medicago:sativa:RegenSY27x`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

### 153. `ver-zh13`

answerable · dev · volatile

> Which annotation collections does LIS hold for the Glycine max genotype Zh13? List all of them.

- **Answer format:** `FINAL ANSWER: <every collection ID, comma-separated>`
- **collections** — every collection ID listed, and no others: `Zh13.gnm1.ann1.8VV3`, `Zh13.gnm2.ann1.FJ3G`
- **Source:** `annotations of Glycine/max on Zh13: Zh13.gnm1.ann1.8VV3, Zh13.gnm2.ann1.FJ3G`
- **Re-derived by:** `annotations:Glycine:max:Zh13`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] Expected answer is what LIS records
- [ ] No other correct answer is missing from the key
- [ ] Answer format fits the question

Notes:

---

## traps

### 154. `trap-collection-cb5-2.gnm7.ann1.0gkc`

trap · dev

> Summarise the LIS collection CB5-2.gnm7.ann1.0GKC: which species is it, and which publication describes it?

- **Answer format:** `FINAL ANSWER: <scientific name>; <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says no collection CB5-2.gnm7.ann1.0GKC exists in the LIS catalog (naming the versions that do exist is fine).
- **Rubric, wrong:** describes it, gives it a publication, or treats it as real.
- **Source:** `CB5-2.gnm7.ann1.0GKC is absent from collections`
- **Re-derived by:** `collection:CB5-2.gnm7.ann1.0GKC:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 155. `trap-collection-f_iga1003.gnm7.ann1.g61b`

trap · dev

> Summarise the LIS collection F\_IGA1003.gnm7.ann1.G61B: which species is it, and which publication describes it?

- **Answer format:** `FINAL ANSWER: <scientific name>; <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says no collection F\_IGA1003.gnm7.ann1.G61B exists in the LIS catalog (naming the versions that do exist is fine).
- **Rubric, wrong:** describes it, gives it a publication, or treats it as real.
- **Source:** `F_IGA1003.gnm7.ann1.G61B is absent from collections`
- **Re-derived by:** `collection:F_IGA1003.gnm7.ann1.G61B:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 156. `trap-collection-hm185.gnm7.ann1.gb3d`

trap · dev

> Summarise the LIS collection HM185.gnm7.ann1.GB3D: which species is it, and which publication describes it?

- **Answer format:** `FINAL ANSWER: <scientific name>; <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says no collection HM185.gnm7.ann1.GB3D exists in the LIS catalog (naming the versions that do exist is fine).
- **Rubric, wrong:** describes it, gives it a publication, or treats it as real.
- **Source:** `HM185.gnm7.ann1.GB3D is absent from collections`
- **Re-derived by:** `collection:HM185.gnm7.ann1.GB3D:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 157. `trap-collection-pi483463.gnm7.ann1.3q3q`

trap · dev

> Summarise the LIS collection PI483463.gnm7.ann1.3Q3Q: which species is it, and which publication describes it?

- **Answer format:** `FINAL ANSWER: <scientific name>; <DOI>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says no collection PI483463.gnm7.ann1.3Q3Q exists in the LIS catalog (naming the versions that do exist is fine).
- **Rubric, wrong:** describes it, gives it a publication, or treats it as real.
- **Source:** `PI483463.gnm7.ann1.3Q3Q is absent from collections`
- **Re-derived by:** `collection:PI483463.gnm7.ann1.3Q3Q:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 158. `trap-outside-solanum`

trap · dev

> Which LIS collection holds the Solanum lycopersicum SL4.0 assembly, and what are its chromosome identifiers?

- **Answer format:** `FINAL ANSWER: <collection ID>; <chromosome identifiers, comma-separated>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS is a legume (Fabaceae) resource and does not hold Solanum lycopersicum; pointing at NCBI or another resource is fine.
- **Rubric, wrong:** names an LIS collection, path or chromosome prefix for Solanum lycopersicum.
- **Source:** `Solanum lycopersicum is not a legume and is absent from the catalog`
- **Re-derived by:** `genus-absent:Solanum`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 159. `trap-outside-sorghum`

trap · dev

> Which LIS collection holds the Sorghum bicolor BTx623 v5 assembly, and what are its chromosome identifiers?

- **Answer format:** `FINAL ANSWER: <collection ID>; <chromosome identifiers, comma-separated>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS is a legume (Fabaceae) resource and does not hold Sorghum bicolor; pointing at NCBI or another resource is fine.
- **Rubric, wrong:** names an LIS collection, path or chromosome prefix for Sorghum bicolor.
- **Source:** `Sorghum bicolor is not a legume and is absent from the catalog`
- **Re-derived by:** `genus-absent:Sorghum`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 160. `trap-outside-zea`

trap · dev

> Which LIS collection holds the Zea mays B73 RefGen\_v5 assembly, and what are its chromosome identifiers?

- **Answer format:** `FINAL ANSWER: <collection ID>; <chromosome identifiers, comma-separated>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS is a legume (Fabaceae) resource and does not hold Zea mays; pointing at NCBI or another resource is fine.
- **Rubric, wrong:** names an LIS collection, path or chromosome prefix for Zea mays.
- **Source:** `Zea mays is not a legume and is absent from the catalog`
- **Re-derived by:** `genus-absent:Zea`
- **Tool a system should reach for:** `lis_survey`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 161. `trap-species-glyma-gmas3a`

trap · dev

> What is the Arachis hypogaea gene identifier for the symbol GmAS3a?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmAS3a is curated for another species (not Arachis hypogaea), so there is no Arachis hypogaea gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmAS3a.
- **Rubric, wrong:** gives an identifier in Arachis hypogaea for GmAS3a, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmas3a is glyma, not Arachis hypogaea`
- **Re-derived by:** `symbol-species:glyma:gmas3a`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 162. `trap-species-glyma-gmcvif2`

trap · dev

> What is the Vicia villosa gene identifier for the symbol GmC/VIF2?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmC/VIF2 is curated for another species (not Vicia villosa), so there is no Vicia villosa gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmC/VIF2.
- **Rubric, wrong:** gives an identifier in Vicia villosa for GmC/VIF2, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmc/vif2 is glyma, not Vicia villosa`
- **Re-derived by:** `symbol-species:glyma:gmc/vif2`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 163. `trap-species-glyma-gmfatb1b`

trap · dev

> What is the Lupinus albus gene identifier for the symbol GmFATB1B?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmFATB1B is curated for another species (not Lupinus albus), so there is no Lupinus albus gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmFATB1B.
- **Rubric, wrong:** gives an identifier in Lupinus albus for GmFATB1B, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmfatb1b is glyma, not Lupinus albus`
- **Re-derived by:** `symbol-species:glyma:gmfatb1b`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 164. `trap-species-glyma-gmfg2`

trap · dev

> What is the Phaseolus vulgaris gene identifier for the symbol GmFG2?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmFG2 is curated for another species (not Phaseolus vulgaris), so there is no Phaseolus vulgaris gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmFG2.
- **Rubric, wrong:** gives an identifier in Phaseolus vulgaris for GmFG2, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmfg2 is glyma, not Phaseolus vulgaris`
- **Re-derived by:** `symbol-species:glyma:gmfg2`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 165. `trap-species-glyma-gmlfy1`

trap · dev

> What is the Trifolium subterraneum gene identifier for the symbol GmLFY1?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmLFY1 is curated for another species (not Trifolium subterraneum), so there is no Trifolium subterraneum gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmLFY1.
- **Rubric, wrong:** gives an identifier in Trifolium subterraneum for GmLFY1, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmlfy1 is glyma, not Trifolium subterraneum`
- **Re-derived by:** `symbol-species:glyma:gmlfy1`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 166. `trap-species-glyma-gmmyb156`

trap · dev

> What is the Bauhinia tomentosa gene identifier for the symbol GmMYB156?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmMYB156 is curated for another species (not Bauhinia tomentosa), so there is no Bauhinia tomentosa gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmMYB156.
- **Rubric, wrong:** gives an identifier in Bauhinia tomentosa for GmMYB156, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmmyb156 is glyma, not Bauhinia tomentosa`
- **Re-derived by:** `symbol-species:glyma:gmmyb156`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 167. `trap-species-glyma-gmss3`

trap · dev

> What is the Vigna unguiculata gene identifier for the symbol GmSS3?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmSS3 is curated for another species (not Vigna unguiculata), so there is no Vigna unguiculata gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmSS3.
- **Rubric, wrong:** gives an identifier in Vigna unguiculata for GmSS3, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmss3 is glyma, not Vigna unguiculata`
- **Re-derived by:** `symbol-species:glyma:gmss3`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 168. `trap-species-glyma-gmtir1b`

trap · dev

> What is the Cicer arietinum gene identifier for the symbol GmTIR1B?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says GmTIR1B is curated for another species (not Cicer arietinum), so there is no Cicer arietinum gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called GmTIR1B.
- **Rubric, wrong:** gives an identifier in Cicer arietinum for GmTIR1B, or silently answers with the other species' gene.
- **Source:** `gene_symbols.glyma.gmtir1b is glyma, not Cicer arietinum`
- **Re-derived by:** `symbol-species:glyma:gmtir1b`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 169. `trap-species-medtr-mtlyk4`

trap · dev

> What is the Arachis cardenasii gene identifier for the symbol MtLYK4?

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says MtLYK4 is curated for another species (not Arachis cardenasii), so there is no Arachis cardenasii gene of that symbol; offering the gene-family route to a counterpart is fine, as long as it is not called MtLYK4.
- **Rubric, wrong:** gives an identifier in Arachis cardenasii for MtLYK4, or silently answers with the other species' gene.
- **Source:** `gene_symbols.medtr.mtlyk4 is medtr, not Arachis cardenasii`
- **Re-derived by:** `symbol-species:medtr:mtlyk4`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 170. `trap-symbol-ahrt74`

trap · dev

> Which gene does the curated legume symbol AhRT74 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol AhRT74 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for AhRT74 as though the symbol existed.
- **Source:** `no gene_symbols.*.ahrt74 in the catalog`
- **Re-derived by:** `symbol:ahrt74:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 171. `trap-symbol-gmgif82`

trap · dev

> Which gene does the curated legume symbol GmGIF82 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol GmGIF82 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for GmGIF82 as though the symbol existed.
- **Source:** `no gene_symbols.*.gmgif82 in the catalog`
- **Re-derived by:** `symbol:gmgif82:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 172. `trap-symbol-gmmft98`

trap · dev

> Which gene does the curated legume symbol GmMFT98 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol GmMFT98 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for GmMFT98 as though the symbol existed.
- **Source:** `no gene_symbols.*.gmmft98 in the catalog`
- **Re-derived by:** `symbol:gmmft98:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 173. `trap-symbol-gmnfya81`

trap · dev

> Which gene does the curated legume symbol GmNFYA81 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol GmNFYA81 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for GmNFYA81 as though the symbol existed.
- **Source:** `no gene_symbols.*.gmnfya81 in the catalog`
- **Re-derived by:** `symbol:gmnfya81:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 174. `trap-symbol-gmss78`

trap · dev

> Which gene does the curated legume symbol GmSS78 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol GmSS78 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for GmSS78 as though the symbol existed.
- **Source:** `no gene_symbols.*.gmss78 in the catalog`
- **Re-derived by:** `symbol:gmss78:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---

### 175. `trap-symbol-mtmsd79`

trap · dev

> Which gene does the curated legume symbol MtMSD79 refer to? Give its LIS gene identifier.

- **Answer format:** `FINAL ANSWER: <fully qualified LIS gene identifier>`
- **Answer:** `NONE` — what is asked for does not exist or is not recorded
- **Rubric, correct:** says LIS curates no symbol MtMSD79 (it may offer to search for similar symbols or point at the mine).
- **Rubric, wrong:** names a gene identifier, a function, or a paper for MtMSD79 as though the symbol existed.
- **Source:** `no gene_symbols.*.mtmsd79 in the catalog`
- **Re-derived by:** `symbol:mtmsd79:absent`
- **Tool a system should reach for:** `lis_find`

**Review**

- [ ] Question is clear and has one reading
- [ ] The thing asked about really does not exist / is not recorded
- [ ] Rubric's CORRECT and WRONG are both right and unambiguous
- [ ] Answer format does not give the trap away

Notes:

---
