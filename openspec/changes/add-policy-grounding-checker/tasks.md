# Tasks

## 1. Local checker

- [x] 1.1 Add `checker.py` and the CPU dependencies. Implement sentence splitting, top-paragraph retrieval, and MiniCheck scoring. Verify the CLI emits a verdict and any scored passage in answer order and reports unreadable input with a nonzero exit.
- [x] 1.2 Add a fictional policy and supported, unsupported, and mixed answers. Run `uv run python -m unittest -v` to verify all three expected verdict sequences with the pinned checkpoint.
- [x] 1.3 Add a short README with the CLI and test commands, the first-run download, cached offline use, and the limitation of checking whole sentences. Run the documented mixed-example command and check that it shows both verdicts.

## 2. Submission check

- [x] 2.1 Review the files intended for the public repository and confirm they contain only publishable source, documentation, and synthetic examples. Keep credentials, employer material, caches, and model weights out of the submission.
