# MiniCheck Flan-T5-Large

## Setup

The local two-thread CPU run used `lytang/MiniCheck-Flan-T5-Large` at revision `96eafd0`. It used the official passage and claim input format and one decoder step to score the two support labels. The runner disabled the tokenizer file’s serialized 256-token truncation default and verified a full input length of 464–485 tokens. The results below are from the corrected run, with a fixed 0.5 approval cutoff.

## Findings

| Context | Supported approved | False approvals | Median per claim |
|---|---:|---:|---:|
| Top section from the three-page policy | 9/12 | 1/12 | 1.09 s |
| Both labeled sections | 2/3 | 0/3 | 2.03 s |
| Complete compact two-page policy | 11/12 | 2/12 | 3.08 s |

It approved an opened-item size exchange on the retrieved-section test. With the full policy, it approved the same incorrect handoff window and final-sale exception as FactCG. It used 5.16 GiB peak RAM across the run, with a 3.13 GB checkpoint on disk.

**Pros.** It recovered 9 of 12 supported claims with retrieved evidence and 11 with complete context. The single-step inference avoids generating a free-form response.

**Cons.** It used the most RAM of the compared verifiers and made one more false approval than FactCG on retrieved evidence. Its binary score supplies no separate contradiction verdict. Serialized tokenizer defaults can silently invalidate a full-context comparison.

Run record in the temporary workspace was `flan-grounding-result.json`. [Official checkpoint](https://huggingface.co/lytang/MiniCheck-Flan-T5-Large) · [MiniCheck inference code](https://github.com/Liyan06/MiniCheck/blob/main/minicheck/inference.py)
