"""Search over the support corpus: applicability filter -> BM25 -> refusal threshold.

The order matters: first drop the editions that do not apply (archived, draft, not yet in force),
and only then rank. If you rank everything and filter the top-k afterwards, a draft with "similar
words" takes a place and pushes out the norm in force (see evals: the "no filter" configuration).
"""
from __future__ import annotations

from dataclasses import dataclass

try:  # run both as a package (python -m tools.support.ask) and as a script
    from .bm25 import BM25, tokens
    from .corpus import Chunk, applicable, build
except ImportError:  # pragma: no cover
    from bm25 import BM25, tokens  # type: ignore
    from corpus import Chunk, applicable, build  # type: ignore

# Refusal threshold: the minimum BM25 score of the best chunk per one significant word of the
# question. Tuned on the dev part of evals/golden.yaml (see evals/results/threshold.md), never
# tuned on test.
REFUSE_BELOW = 0.8


@dataclass
class Hit:
    chunk: Chunk
    score: float


@dataclass
class Result:
    hits: list[Hit]
    refused: bool
    strength: float  # the best score per query word


def norm_date(date: str) -> str:
    return date + "T23:59:59Z" if len(date) == 10 else date


class Retriever:
    def __init__(self, mode: str = "points", use_filter: bool = True, date: str = "2026-12-01"):
        self.mode, self.use_filter, self.date = mode, use_filter, norm_date(date)
        all_chunks = build(mode)
        self.chunks = [c for c in all_chunks if applicable(c, self.date)] if use_filter else all_chunks
        self.index = BM25([c.text for c in self.chunks])

    def search(self, query: str, k: int = 3, refuse_below: float = REFUSE_BELOW) -> Result:
        scores = self.index.scores(query)
        order = sorted(range(len(scores)), key=lambda i: (-scores[i], self.chunks[i].cid))
        hits = [Hit(self.chunks[i], scores[i]) for i in order[:k] if scores[i] > 0]
        q = max(len(tokens(query)), 1)
        strength = (hits[0].score / q) if hits else 0.0
        return Result(hits, strength < refuse_below, strength)
