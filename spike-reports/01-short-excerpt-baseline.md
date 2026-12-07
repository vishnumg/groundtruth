# Short excerpts and quantized DeBERTa

## Setup

The first CPU baseline used 48 synthetic policy passage and claim pairs, split evenly between calibration and held-out evaluation. Each split had eight supported, eight contradicted, and eight insufficient-evidence claims. The verifier received the labeled passage directly. A separate retrieval check indexed the passages with SQLite FTS5 and ranked keyword matches with BM25.

The verifier was a quantized DeBERTa-v3-xsmall NLI model, run with ONNX Runtime on one CPU thread. The passage was the premise and the answer claim was the hypothesis. The runner mapped entailment to supported, contradiction to contradicted, and neutral to insufficient, using a 256-token pair budget. It sent low-confidence support predictions to review.

## Findings

| Held-out result | Supported approved | False approvals | Correct three-way labels | Sent to review |
|---|---:|---:|---:|---:|
| Highest-scoring label | 5/8 | 2/16 | 17/24 | 0 |
| Calibration cutoff of 0.727 | 3/8 | 1/16 | 15/24 | 3 |

Warm inference was 21 ms median and 25 ms p95. Peak process RAM was 473 MiB, and the ONNX weights were 87 MB. The remaining false approval said an opened item could be exchanged with proof of purchase.

FTS5 found the labeled passage first for 31 of 32 claims with evidence and in the top three for all 32. The top hit was correct for all 16 held-out claims with evidence. The short passages had strong keyword overlap with the synthetic claims.

**Pros.** Small footprint, low latency, and a native distinction between conflicting and missing evidence. FTS5 provides a local, inspectable retrieval baseline.

**Cons.** A conservative cutoff sacrificed already limited recall and still let one contradiction through. The excerpt-level retrieval results offer limited evidence about long policies and paraphrases.

Run records in the temporary workspace were `deberta-result.json` and `retrieval-result.json`.
