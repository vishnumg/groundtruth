# Three-page PDF context budget

## Setup

The run extracted the SentencePiece tokenizer from the local EmbeddingGemma 2 text 270M LiteRT-LM bundle and counted the normalized text from each PDF page. It evaluated how to set MediaPipe DecisionMaker’s `max_num_tokens` for the full extracted PDF with an answer claim.

## Findings

| Input or configuration | Tokens |
|---|---:|
| Page 1 | 495 |
| Page 2 | 515 |
| Page 3 | 482 |
| Complete extracted policy | 1,492 |
| Explicit small budget | 512 |
| Explicit double-policy budget | 2,984 |
| DecisionMaker default with the option omitted | 4,096 |

The 512-token setting was smaller than the policy text alone. The 2,984-token and default settings both allowed room above the measured text length. The policy-only token count excludes the claim, input labels, decision schema, and any runtime formatting. A result returned by the runtime does not establish that all input text reached the model.

**Pros.** Counting with the model’s own tokenizer makes it possible to plan the context budget before scoring. Omitting the parameter simplifies the configuration when the default fits.

**Cons.** Doubling the document token count is a sizing heuristic. It leaves headroom without measuring the final serialized input. A larger budget establishes capacity rather than grounding quality.

Token counts came from the temporary runner `pdf_token_budget.py`. [MediaPipe DecisionMaker Python options](https://developers.google.com/edge/mediapipe/solutions/decision/decision_maker#python)
