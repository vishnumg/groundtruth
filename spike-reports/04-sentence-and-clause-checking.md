# Sentence and clause checking

## Setup

Five synthetic customer answers of seven or eight sentences produced 38 labeled sentences. Thirteen were courtesy, 20 contained policy claims, and five described customer-specific facts or actions. A sentence splitter separated the answer. A small allowlist matched complete courtesy phrases. The verifier received the first retrieved section for each labeled policy sentence and for manually isolated clauses from two mixed sentences.

## Findings

- The exact-phrase allowlist skipped 6 of 13 courtesy sentences and zero of 25 material sentences.
- DeBERTa gave 11 of 20 policy sentences the correct label, with one supported approval, zero false approvals, and a median of 53 ms per policy sentence.
- Splitting the prepaid-label and refund sentence allowed the verifier to support the $6 fee and mark the 24-hour bank posting promise as insufficient.
- Splitting the size and color exchange sentence still produced a false rejection of the supported size-exchange clause. The verifier correctly marked the free color-exchange clause as contradicted.

**Pros.** Checking clauses can preserve the supported half of a mixed sentence. An exact courtesy allowlist is inexpensive and easy to audit. A separate customer-specific route makes the evidence source explicit for claims such as “I already emailed your label.”

**Cons.** The allowlist catches fewer than half of the courtesy sentences here. The regex splitter and manually chosen clause boundaries leave automatic extraction untested. A policy PDF cannot establish whether a particular customer action happened.

Run record in the temporary workspace was `response-routing-result.json`.
