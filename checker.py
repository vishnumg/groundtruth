"""Check the sentences in a support answer against a plain-text policy."""

import argparse
from contextlib import closing
from dataclasses import dataclass
from functools import cache
from pathlib import Path
import re
import sqlite3


MODEL_ID = "lytang/MiniCheck-RoBERTa-Large"
MODEL_REVISION = "74c8919647e61ed0f71bc177d94f10930f090068"
MAX_TOKENS = 512
SUPPORT_THRESHOLD = 0.5
PARAGRAPH_BREAK = re.compile(r"\r?\n[ \t]*\r?\n")
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+|\r?\n[ \t]*\r?\n")
WORD = re.compile(r"[^\W_]+")
STOP_WORDS = frozenset(
    "a an and are as at be by can for from in is it of on or that the to with you your".split()
)


@dataclass(frozen=True)
class Result:
    sentence: str
    verdict: str
    passage: str | None = None
    reason: str | None = None


@cache
def load_model():
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    torch.set_num_threads(2)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, revision=MODEL_REVISION)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_ID,
        revision=MODEL_REVISION,
        use_safetensors=False,
        weights_only=True,
    ).eval()
    return tokenizer, model


def support_score(passage: str, sentence: str) -> float | None:
    import torch

    tokenizer, model = load_model()
    text = passage + tokenizer.eos_token + sentence
    inputs = tokenizer(text, truncation=False, return_tensors="pt", verbose=False)
    if inputs["input_ids"].shape[-1] > MAX_TOKENS:
        return None
    with torch.inference_mode():
        return model(**inputs).logits.softmax(dim=-1)[0, 1].item()


def retrieve(index: sqlite3.Connection, sentence: str) -> str | None:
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
    paragraphs = [part.strip() for part in PARAGRAPH_BREAK.split(reference) if part.strip()]
    sentences = [part.strip() for part in SENTENCE_BREAK.split(answer) if part.strip()]
    results = []
    with closing(sqlite3.connect(":memory:")) as index:
        index.execute("CREATE VIRTUAL TABLE policy USING fts5(body, tokenize='porter unicode61')")
        index.executemany("INSERT INTO policy(body) VALUES (?)", [(p,) for p in paragraphs])
        for sentence in sentences:
            passage = retrieve(index, sentence)
            if passage is None:
                results.append(Result(sentence, "unsupported", reason="No matching policy passage."))
                continue
            score = support_score(passage, sentence)
            if score is None:
                results.append(Result(sentence, "unsupported", reason="Passage and claim exceed 512 tokens."))
                continue
            verdict = "supported" if score >= SUPPORT_THRESHOLD else "unsupported"
            results.append(Result(sentence, verdict, passage))
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path, help="reference policy text file")
    parser.add_argument("answer", type=Path, help="answer text file")
    args = parser.parse_args()

    try:
        policy = args.policy.read_text(encoding="utf-8")
        answer = args.answer.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    for result in check(policy, answer):
        print(f"[{result.verdict}] {result.sentence}")
        if result.passage:
            print(f"  Policy passage: {result.passage}")
        else:
            print(f"  {result.reason}")


if __name__ == "__main__":
    main()
