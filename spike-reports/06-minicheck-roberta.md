# MiniCheck RoBERTa-Large

## Setup

The local CPU run used the official `lytang/MiniCheck-RoBERTa-Large` checkpoint at revision `74c8919` with two PyTorch threads. The binary verifier scored a passage and a claim joined with the model’s separator. The support cutoff selected on 24 calibration pairs was 0.5. The full-policy run held that cutoff fixed. Complete full-policy inputs were 430–449 tokens, within the 512-token limit.

## Findings

| Context | Supported approved | False approvals | Median per claim | Peak RAM |
|---|---:|---:|---:|---:|
| Top section from the three-page policy | 8/12 | 1/12 | 0.66 s | 1.93 GiB |
| Complete compact two-page policy | 10/12 | 2/12 | 2.66 s | 1.96 GiB |

The false approvals were contradictions. The full-policy run approved an opened-item size exchange with proof of purchase and a 90-day expiration for purchased gift cards. The checkpoint was 1.42 GB on disk.

**Pros.** It recovered six additional supported claims over quantized DeBERTa on the same retrieved sections. It was the faster of the two main claim-level candidates, RoBERTa and FactCG, on those sections.

**Cons.** The binary output combines explicit contradiction and missing evidence. Longer input raised latency and added one false approval alongside the additional correct approvals.

Run records in the temporary workspace were `minicheck-result.json` and `roberta-grounding-result-full.json`. [Official checkpoint](https://huggingface.co/lytang/MiniCheck-RoBERTa-Large)
