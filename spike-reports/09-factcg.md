# FactCG DeBERTa-v3-Large

## Setup

The local CPU run used `yaxili96/FactCG-DeBERTa-v3-Large` at revision `0430e35` with two PyTorch threads. The model received the passage and claim in the repository’s published yes/no question format. The positive-class softmax was compared with a 0.5 approval cutoff fixed on 24 separate calibration pairs.

FactCG’s multi-hop training motivated a check on six claims that required two policy sections. In that control, the runner supplied both labeled sections directly.

## Findings

| Context | Supported approved | False approvals | Median per claim |
|---|---:|---:|---:|
| Top section from the three-page policy | **9/12** | **0/12** | 1.27 s |
| Both labeled sections | 2/3 | 0/3 | 1.99 s |
| Complete compact two-page policy | 11/12 | 2/12 | 3.74 s |

The full-policy false approvals were a 14-day handoff window and eligibility for an unopened final-sale return. The retrieved run used 2.21 GiB peak RAM, rising to 2.44 GiB with the compact policy. The checkpoint was 1.74 GB on disk.

**Pros.** It recovered the most supported claims among the measured configurations with zero false approvals on the retrieved-section test. Its binary output fits an approval gate.

**Cons.** It takes over a second per retrieved claim in this CPU setup and needs substantially more RAM than the quantized baseline. It still made contradictory approvals with full context. The small control with known sections does not establish automatic multi-section retrieval accuracy.

Run records in the temporary workspace were `factcg-grounding-result.json` and `factcg-grounding-result-full.json`. [FactCG repository and inference format](https://github.com/derenlei/FactCG)
