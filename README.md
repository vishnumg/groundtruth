# Grounded or not

Groundtruth checks a support answer against a plain-text policy. It reports a verdict for each sentence and shows the policy paragraph it scored.

## Run it

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run this from the repository root.

```sh
uv run python checker.py examples/policy.txt examples/mixed.txt
```

The mixed example splits one five-sentence answer into five checks. It retrieves a different section of the 13-section retail policy for each sentence.

Replace the two paths with your own UTF-8 text files. Separate policy paragraphs with blank lines. The first run installs the Python dependencies and downloads the roughly 1.4 GB MiniCheck checkpoint and the NLTK sentence tokenizer data. Model weights use the Hugging Face cache. Tokenizer data uses `~/.groundtruth-nltk` by default and respects `NLTK_DATA`. Inference runs on CPU. After the first successful run, you can run offline from the caches.

```sh
HF_HUB_OFFLINE=1 uv run --offline python checker.py examples/policy.txt examples/mixed.txt
```

## Test it

```sh
uv run python -m unittest -v
```

The example test runs the real model on three original answers against two fictional policies of more than 1,100 words each. It checks the verdict and the retrieved passage for every sentence in answer order. A second test checks that a passage exceeding the model’s token limit yields an unverified verdict.

| Answer | Policy | Expected verdicts in order |
|---|---|---|
| [Supported](examples/supported.txt) | [Retail](examples/policy.txt) | Supported, supported, supported |
| [Unsupported](examples/unsupported.txt) | [Studio membership](examples/membership-policy.txt) | Unsupported, unsupported, unsupported |
| [Mixed](examples/mixed.txt) | [Retail](examples/policy.txt) | Supported, unsupported, supported, unsupported, supported |

## How it works

SQLite FTS5 finds the best matching policy paragraph for each sentence. The official MiniCheck library scores the retrieved text with RoBERTa-Large and returns the excerpt it used. A support score of at least 0.5 yields `supported`. The `unsupported` verdict means the checker could not verify the sentence from the evidence it checked. [MiniCheck library](https://github.com/Liyan06/MiniCheck)

## What I’d change

One sentence can contain a supported fee and an invented deadline, and this checker gives the whole sentence one verdict. I’d split mixed sentences into separate claims so the reviewer can see which part holds up. A top-paragraph lookup can also miss an exception elsewhere in the policy.
