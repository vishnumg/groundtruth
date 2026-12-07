# Full context from a compact two-page policy

## Setup

The three-page synthetic policy was condensed to two pages for the same 24 claims. The compact fixture retained rules and exceptions needed to judge those claims. The policy text was 407 tokens with the GLiNER tokenizer and 427 with the Gemma tokenizer. Exact counts varied by verifier. For example, the complete MiniCheck inputs, including the claim and required formatting, were 430–449 tokens for RoBERTa and 464–485 for Flan-T5.

The comparison used the first retrieved section of the three-page policy and the full text of the compact two-page policy. Each model kept the same approval cutoff across both settings.

## Findings

| Verifier | Retrieved section, correct / false approvals | Full compact policy, correct / false approvals |
|---|---:|---:|
| FactCG DeBERTa-v3-Large | 9 / 0 | 11 / 2 |
| MiniCheck RoBERTa-Large | 8 / 1 | 10 / 2 |
| MiniCheck Flan-T5-Large | 9 / 1 | 11 / 2 |
| LettuceDetect ModernBERT Base | 3 / 0 | 6 / 1 |

All four approved more supported claims with the compact policy and also approved more unsupported claims. The full-policy false approvals in these four runs were all contradicted by the policy.

**Pros.** A small complete policy makes exceptions available without requiring retrieval. It fits inside the tested input limits when the full formatted input is counted.

**Cons.** This comparison changes both the amount of context and the wording through compaction. It cannot isolate which change caused each verdict shift. Full context improved recall at the cost of approval precision and longer median CPU inference in all four comparisons.

See the individual reports for [FactCG](09-factcg.md), [RoBERTa](06-minicheck-roberta.md), [Flan-T5](10-minicheck-flan-t5.md), and [LettuceDetect](11-lettucedetect.md).
