# Grounded or not

Groundtruth checks a support answer against a plain-text policy. It reports a verdict for each sentence and shows the policy paragraph it scored.

## Run it

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run this from the repository root.

```sh
uv run python checker.py examples/policy.txt examples/mixed.txt
```

Replace the two paths with your own UTF-8 text files. Separate policy paragraphs with blank lines. The first run installs the Python dependencies and downloads the roughly 1.4 GB MiniCheck checkpoint. Inference runs on CPU. After the first successful run, you can run offline from the caches.

```sh
HF_HUB_OFFLINE=1 uv run --offline python checker.py examples/policy.txt examples/mixed.txt
```

## Test it

```sh
uv run python -m unittest -v
```

One test runs the real model on three original examples. The supported answer states the 30-day return rule, the unsupported answer promises a refund to a different card, and the mixed answer contains both sentences.

## How it works

SQLite FTS5 finds the best matching policy paragraph for each sentence. MiniCheck RoBERTa-Large scores the passage and sentence together. A support score of at least 0.5 yields `supported`. The `unsupported` verdict means the checker could not verify the sentence from the evidence it checked. When a passage was scored, the output shows it verbatim. [MiniCheck checkpoint](https://huggingface.co/lytang/MiniCheck-RoBERTa-Large)

## What I’d change

One sentence can contain a supported fee and an invented deadline, and this checker gives the whole sentence one verdict. I’d split mixed sentences into separate claims so the reviewer can see which part holds up. A top-paragraph lookup can also miss an exception elsewhere in the policy.
