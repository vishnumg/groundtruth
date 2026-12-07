# LettuceDetect claim scores and span highlighting

## Setup

The CPU run used the English base ModernBERT checkpoint at revision `bbd7783` with two PyTorch threads. LettuceDetect predicts unsupported text at answer-token level. The 24-claim fixture had no customer questions, so it used the model’s summarization prompt. The benchmark converted its highest unsupported-token score into a binary support score by subtracting it from one. The calibration-derived approval cutoff was approximately 0.998. The separate highlighting demo used a synthetic customer question and a token threshold of 0.5.

## Findings

| Context | Supported approved | False approvals | Median per claim |
|---|---:|---:|---:|
| Top section from the three-page policy | 3/12 | 0/12 | 0.30 s |
| Both labeled sections | 2/3 | 0/3 | 0.51 s |
| Complete compact two-page policy | 6/12 | 1/12 | 0.96 s |

The default token threshold translated to a 0.5 binary support cutoff and yielded four false approvals on retrieved sections. The stricter claim cutoff eliminated those false approvals and accepted fewer supported claims. Peak process RAM was 1.27 GiB and weights were 598 MB.

With the compact policy and an eight-sentence support answer, the model highlighted “your refund will post within 24 hours” within a mixed sentence. It left the supported $6 label fee and courtesy text alone. It missed the same answer’s false claim that an unopened final-sale item was returnable.

**Pros.** It can point a reviewer at part of a mixed sentence. It used the least RAM of the four specialized verifiers in the full-context comparison.

**Cons.** Turning token scores into a conservative claim approval cut recall substantially. The span output can miss important unsupported statements and does not distinguish contradiction from missing evidence.

Run records in the temporary workspace were `lettuce-grounding-result.json` and `lettuce-eight-sentence-demo.json`. [LettuceDetect repository](https://github.com/KRLabsOrg/LettuceDetect) · [English base checkpoint](https://huggingface.co/KRLabsOrg/lettucedect-base-modernbert-en-v1)
