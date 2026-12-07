# Local policy grounding spikes

The checker takes a reference policy and a customer-facing answer, then shows which factual claims the policy supports. The priority is to avoid approving unsupported claims while recovering as many supported claims as the local resource budget allows.

## Findings

**FactCG with retrieved evidence is the strongest precision-first candidate in these runs.** It approved 9 of 12 supported claims with zero false approvals on the three-page test. MiniCheck RoBERTa approved 8 with one false approval and ran in about half the time. Quantized DeBERTa approved only 2 with zero false approvals, but its smaller footprint and native three-way labels remain useful when latency or memory is tight.

**Relevant evidence matters as much as the verifier.** On the three-page policy, the first retrieved section contained some evidence for 19 of 20 claims with labeled evidence, but supplied every required section for only 13. The top three covered all required sections for 18. Linked evidence increased coverage for DeBERTa while reducing its approvals. Supplying both known sections to FactCG supported two of three true claims with zero false approvals among the three negative controls.

**The complete compact PDF improved recall and increased false approvals.** Every tested specialized verifier approved more supported claims and more unsupported claims with the full compact policy. The experiment changed both passage selection and policy wording, so the measurements are evidence for the tested configurations.

## Verifier comparison

The three-page test used 24 synthetic claims with 12 supported, eight contradicted, and four insufficient. Models received the first retrieved section or the full compact two-page policy. Approval cutoffs came from a separate calibration set. False approvals count both contradictions and claims with missing evidence. Timings are observed local CPU medians per claim, and peak RAM is the highest recorded process peak across the cited runs for that model.

| Verifier | Retrieved correct / false approvals | Full policy correct / false approvals | Retrieved time | Peak RAM |
|---|---:|---:|---:|---:|
| Quantized DeBERTa-v3-xsmall | 2 / 0 | — | 86 ms | 0.46 GiB on the short-excerpt run |
| FactCG DeBERTa-v3-Large | **9 / 0** | 11 / 2 | 1.27 s | 2.44 GiB |
| MiniCheck RoBERTa-Large | 8 / 1 | 10 / 2 | 0.66 s | 1.96 GiB |
| MiniCheck Flan-T5-Large | 9 / 1 | 11 / 2 | 1.09 s | 5.16 GiB |
| LettuceDetect ModernBERT Base | 3 / 0 | 6 / 1 | 0.30 s | 1.27 GiB |

## Implications for the checker

1. **Check factual clauses.** A sentence can combine a supported fee and an invented refund deadline. The tested fitted router classified 36 of 38 sentences correctly and skipped no material sentences on that fixture. Case-specific facts still need an order, account, or action record as evidence.
2. **Retrieve policy sections with page references.** Use the retrieved passage as the normal verification input, and include linked evidence when a rule depends on an exception or another section.
3. **Use FactCG to gate approvals.** Present claims it cannot approve as unresolved unless a separate check finds an explicit conflict. The FactCG and MiniCheck scores cover binary support. The quantized NLI spike offers three-way labels, with limited recall and some label errors.
4. **Use LettuceDetect as an optional highlighting aid.** It found an invented posting deadline inside a mixed sentence, and it missed a false final-sale statement in the same answer.

These tests used small, hand-written synthetic fixtures. Zero false approvals on 12 unsupported claims leaves the real-world error rate unmeasured. A representative held-out set of support answers is needed to calibrate approvals and estimate how often errors reach customers.

## Reports

| Report | What it tested |
|---|---|
| [Short excerpts and quantized DeBERTa](01-short-excerpt-baseline.md) | Lightweight NLI and lexical retrieval baselines |
| [Three-page PDF retrieval and linked evidence](02-three-page-retrieval.md) | Evidence coverage and accuracy as sections are added |
| [Three-page PDF context budget](03-pdf-context-budget.md) | Token counts and explicit versus default capacity |
| [Sentence and clause checking](04-sentence-and-clause-checking.md) | Courtesy filtering and mixed factual sentences |
| [Fitted local sentence router](05-fitted-sentence-routing.md) | Routing courtesy, policy claims, and case claims |
| [MiniCheck RoBERTa-Large](06-minicheck-roberta.md) | Binary verification on retrieved and complete policy text |
| [DeBERTa with a MiniCheck fallback](07-minicheck-fallback.md) | Recall recovered with fewer calls to the larger verifier |
| [Full context from a compact two-page policy](08-compact-two-page-policy.md) | Complete compact text compared with retrieved evidence |
| [FactCG DeBERTa-v3-Large](09-factcg.md) | Precision-first approvals and two-section evidence |
| [MiniCheck Flan-T5-Large](10-minicheck-flan-t5.md) | Binary verification with a larger CPU memory footprint |
| [LettuceDetect claim scores and span highlighting](11-lettucedetect.md) | Claim approvals and highlighting unsupported phrases |

The reports include measured results and point to the original run filenames. The scripts, fixtures, and raw outputs were produced under `/tmp/groundtruth-policy-spike` during the experiments.
