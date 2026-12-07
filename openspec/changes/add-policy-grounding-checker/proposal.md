# Proposal

## Why

A support answer can mix policy-backed statements with plausible details the policy never establishes. A small local checker will show which claims the supplied policy supports and make its evidence easy to inspect.

## What Changes

- Add a one-command Python CLI that accepts a reference text file and an answer text file and prints a verdict for each sentence in answer order.
- Retrieve one relevant policy paragraph per sentence and score the pair with MiniCheck RoBERTa-Large on CPU. Show the passage used for each check, when available.
- Include three original examples covering a supported answer, an unsupported answer, and a mixed answer. Run all three in an automated test using the actual model.
- Document how to run the CLI and tests, the first-run model download, and the main limitation of sentence-level checks.

## Capabilities

### New Capabilities

- `policy-grounding` checks answer sentences against a reference policy and reports their verdicts and evidence.

### Modified Capabilities

## Impact

The project gains a CLI, example inputs, a test, and a short README. It uses Python's SQLite FTS5 support for retrieval and local MiniCheck inference. The checkpoint is downloaded into a local cache on first use. Inference runs locally with the cached weights.
