"""Check the sentences in a support answer against a plain-text policy."""

import argparse
from contextlib import closing
from dataclasses import dataclass
import os
from pathlib import Path
import re
import sqlite3

import nltk
from rich.console import Console
from rich.padding import Padding
from rich.text import Text
import torch


MAX_TOKENS = 512
PARAGRAPH_BREAK = re.compile(r"\r?\n[ \t]*\r?\n")
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+|\r?\n[ \t]*\r?\n")
WORD = re.compile(r"[^\W_]+")
STOP_WORDS = frozenset(
    "a an and are as at be by can for from in is it of on or that the to with you your".split()
)


# MiniCheck checks for Punkt on import. NLTK uses punkt_tab to tokenize.
configured_cache = os.environ.get("NLTK_DATA", "").split(os.pathsep)[0]
data_dir = Path(configured_cache or Path.home() / ".groundtruth-nltk")
nltk.data.path.insert(0, str(data_dir))
for package, directory in (("punkt", "punkt"), ("punkt_tab", "punkt_tab/english/")):
    try:
        nltk.data.find(f"tokenizers/{directory}", paths=[str(data_dir)])
    except LookupError:
        data_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        nltk.download(package, download_dir=str(data_dir), quiet=True, raise_on_error=True)

from minicheck.minicheck import MiniCheck

torch.set_num_threads(2)
scorer = MiniCheck(model_name="roberta-large")


@dataclass(frozen=True)
class Result:
    sentence: str
    verdict: str
    passage: str | None = None
    reason: str | None = None


def check_passage(passage: str, sentence: str) -> Result:
    """Score a sentence against a retrieved passage within MiniCheck's token limit."""
    tokenizer = scorer.model.tokenizer
    text = passage + tokenizer.eos_token + sentence
    if len(tokenizer.encode(text, truncation=False, verbose=False)) > MAX_TOKENS:
        return Result(sentence, "unsupported", reason="Passage and claim exceed 512 tokens.")

    _, scores, chunks, chunk_scores = scorer.score(
        docs=[passage], claims=[sentence], chunk_size=MAX_TOKENS
    )
    verdict = "supported" if scores[0] >= 0.5 else "unsupported"
    best_chunk = int(chunk_scores[0].argmax())
    return Result(sentence, verdict, chunks[0][best_chunk])


def index_policy(index: sqlite3.Connection, reference: str) -> None:
    """Index the policy's blank-line-separated paragraphs for full-text search."""
    paragraphs = [part.strip() for part in PARAGRAPH_BREAK.split(reference) if part.strip()]
    index.execute("CREATE VIRTUAL TABLE policy USING fts5(body, tokenize='porter unicode61')")
    index.executemany("INSERT INTO policy(body) VALUES (?)", [(p,) for p in paragraphs])


def retrieve(index: sqlite3.Connection, sentence: str) -> str | None:
    """Return the top matching paragraph, or None if there is no match."""
    words = dict.fromkeys(WORD.findall(sentence.casefold()))
    query = " OR ".join(f'"{word}"' for word in words if word not in STOP_WORDS)
    if not query:
        return None
    match = index.execute(
        "SELECT body FROM policy WHERE policy MATCH ? ORDER BY rank, rowid LIMIT 1",
        (query,),
    ).fetchone()
    return match[0] if match else None


def check(reference: str, answer: str) -> list[Result]:
    """Return one grounding verdict per sentence, in answer order."""
    sentences = [part.strip() for part in SENTENCE_BREAK.split(answer) if part.strip()]
    results = []
    with closing(sqlite3.connect(":memory:")) as index:
        index_policy(index, reference)
        for sentence in sentences:
            passage = retrieve(index, sentence)
            if passage is None:
                results.append(Result(sentence, "unsupported", reason="No matching policy passage."))
                continue
            results.append(check_passage(passage, sentence))
    return results


def main() -> None:
    """Read the policy and answer files and print their sentence verdicts."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path, help="reference policy text file")
    parser.add_argument("answer", type=Path, help="answer text file")
    args = parser.parse_args()

    try:
        policy = args.policy.read_text(encoding="utf-8")
        answer = args.answer.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    console = Console()
    for result in check(policy, answer):
        color = "green" if result.verdict == "supported" else "yellow"
        console.print(Text.assemble((f"[{result.verdict}]", f"bold {color}"), " ", result.sentence))
        if result.passage:
            detail = Text.assemble(("Policy passage: ", "dim"), result.passage)
        else:
            detail = Text(result.reason or "", style="dim")
        console.print(Padding(detail, (0, 0, 1, 2), expand=False))


if __name__ == "__main__":
    main()
