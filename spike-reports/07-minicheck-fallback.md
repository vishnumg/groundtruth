# DeBERTa with a MiniCheck fallback

## Setup

The cascade reused the 20 whole policy sentences and first retrieved passages from the [sentence and clause spike](04-sentence-and-clause-checking.md). Eight were supported and 12 were unsupported. It used quantized DeBERTa first and consulted MiniCheck RoBERTa-Large at its fixed 0.5 cutoff when DeBERTa returned insufficient or review. A DeBERTa contradiction ended the check.

The benchmark scored the entire set with MiniCheck once and replayed the cascade decisions from those scores. Fallback calls are the number the policy would make during a live run.

## Findings

| Approach | Supported approved | False approvals | MiniCheck calls |
|---|---:|---:|---:|
| DeBERTa alone | 1/8 | 0/12 | 0 |
| MiniCheck alone | 7/8 | 0/12 | 20 |
| DeBERTa then fallback | 6/8 | 0/12 | 10 |

The cascade missed one supported claim that MiniCheck alone accepted. DeBERTa had classified the proof-of-purchase requirement for exchanges as contradicted, so MiniCheck was never consulted for that sentence.

**Pros.** The cascade recovered five extra supported claims over DeBERTa alone and cut simulated MiniCheck calls in half versus scoring everything with MiniCheck.

**Cons.** First-stage mistakes can block recovery. A deployment still needs access to both models, and the replay measured neither end-to-end latency nor concurrent memory use.

Run record in the temporary workspace was `minicheck-fallback-result.json`.
