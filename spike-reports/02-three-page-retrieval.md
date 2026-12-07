# Three-page PDF retrieval and linked evidence

## Setup

The synthetic PDF had three pages, 12 headings, and 1,145 words of section text. The runner extracted the text, kept page and section IDs, and split the example answers into 24 claims. Labels were 12 supported, eight contradicted, and four insufficient. SQLite FTS5 ranked section titles and bodies with BM25. DeBERTa evaluated each claim against the first section, using the cutoff from the short-excerpt baseline.

A second run appended a section referenced by the first hit when the reference was also in the retrieval results. It used a sentence window if the full linked section would exceed the 256-token pair budget.

## Findings

| Retrieval result | Claims with labeled evidence |
|---|---:|
| First hit contained at least one required section | 19/20 |
| First hit contained all required sections | 13/20 |
| Top three contained all required sections | 18/20 |
| First hit plus a linked excerpt contained all required sections | 18/20 |

The first-hit verifier approved 2 of 12 supported claims and 0 of 12 unsupported claims, with 11 of 24 exact labels and a median of 86 ms per claim. Appending linked evidence increased coverage and reduced calibrated approvals to 0 of 12 supported claims. It also reduced exact labels to 6 of 24. The runner appended material on 18 of 24 claims.

**Pros.** Heading-based retrieval supplies page-level evidence and usually finds a relevant passage. Explicit references recover some rules and exceptions split across sections.

**Cons.** First-hit retrieval often supplies incomplete evidence. Broader context made this small verifier less decisive even when the source coverage improved. Evidence coverage and approval quality need separate measurements.

Run record in the temporary workspace was `three-page-deberta-result.json`.
