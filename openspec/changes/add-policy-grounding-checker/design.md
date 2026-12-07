# Design

## Context

The repository contains spike reports and has no checker implementation yet. In the [MiniCheck spike](../../../spike-reports/06-minicheck-roberta.md), the retrieved-section run approved eight of 12 supported claims, made one false approval, and took 0.66 s median per claim on CPU. Scoring the compact policy in full added one false approval and took 2.66 s per claim.

## Goals / Non-Goals

**Goals**

- A small Python entry point that runs on CPU and shows the exact passage scored for each sentence.
- A single model and one retrieval pass per answer sentence.

**Non-Goals**

- The take-home stretches, including omission detection and finer verdict categories.
- PDF ingestion, account-specific evidence, and automatic clause splitting.

## Decisions

1. **One entry point.** Use `checker.py` with a small reusable checking function and a CLI wrapper. Declare dependencies with `uv` so `uv run python checker.py examples/policy.txt examples/mixed.txt` sets up the Python environment and runs the checker. Use CPU PyTorch and load the model once per run.
2. **One scored passage per sentence.** Split the reference on blank lines and the answer on sentence boundaries. Index paragraphs in memory with SQLite FTS5. Build a query from normalized claim terms, rank with BM25, and break ties by document order. Paragraphs are small enough to show directly in the CLI. Full-policy scoring was slower and made more false approvals in the spike.
3. **Reuse the scoring format from the spike.** Pin `lytang/MiniCheck-RoBERTa-Large` at `74c8919`, join the passage and claim using the model separator, and approve scores at or above 0.5. Use the default model cache for the roughly 1.4 GB weight download. Check the formatted pair against the 512-token limit before scoring. A pair that cannot fit yields an unverified verdict with a short reason.
4. **One real-model test.** Use a shared fictional policy and three answer files. The test loads the checkpoint once and checks the expected sentence verdicts for all three cases. Document the test command, the download, and offline use after caching.

## Risks / Trade-offs

- Keyword retrieval can miss paraphrases and exceptions in another paragraph. Showing the scored paragraph lets the reviewer inspect what the model had available.
- A mixed sentence may combine a supported fee with an invented deadline. Clause-level checking is the first improvement to call out in the README.
- The threshold came from a small synthetic set. Keep it fixed for the submission examples so the test checks the chosen approach.
