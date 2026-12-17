"""BM25 Okapi with no external dependencies + crude token normalisation for English text.

No models, no embeddings: deterministic, reproducible, explainable in a lecture.
Stemming trims one frequent ending and cuts the word down to PREFIX letters ("prefix stemming").
That is not morphology; it is a cheap way to make "book", "books", "booking", "booked" match.
"""
from __future__ import annotations

import math
import re
from collections import Counter

STOP = set(
    [
        "a", "an", "the", "and", "or", "but", "if", "of", "to", "in", "on", "at", "by", "for",
        "from", "with", "without", "about", "as", "is", "are", "was", "were", "be", "been", "am",
        "do", "does", "did", "have", "has", "had", "will", "would", "shall", "should", "can",
        "could", "may", "might", "must", "not", "no", "yes", "i", "me", "my", "we", "us", "our",
        "you", "your", "he", "him", "his", "she", "her", "it", "its", "they", "them", "their",
        "this", "that", "these", "those", "there", "here", "what", "when", "where", "who", "whom",
        "whose", "why", "how", "which", "so", "than", "then", "too", "very", "just", "also",
        "still", "already", "only", "even", "up", "out", "off", "over", "under", "again", "any",
        "some", "all", "each", "other", "such", "own", "same", "both", "more", "most", "much",
        "many", "few", "one", "two", "please", "hello", "hi", "thanks", "thank", "tell", "say",
        "question", "help", "possible", "allowed", "cant", "cannot", "dont", "doesnt", "im", "ive",
        "id", "ill", "whats", "hows", "lets", "get", "got", "make", "need",
    ]
)
# "can"/"allowed" are deliberately in the stop list: they sit in almost every question and do not
# tell clauses apart.
PREFIX = 4
ENDINGS = sorted(
    ["ations", "ation", "ments", "ment", "ings", "ing", "edly", "ies", "ied", "ies", "es", "ed",
     "ly", "ers", "er", "s", "y", "e"],
    key=len, reverse=True,
)


def stem(word: str) -> str:
    w = word.lower()
    if not re.fullmatch(r"[a-z]+", w):
        return w
    for end in ENDINGS:
        if len(w) - len(end) >= 3 and w.endswith(end):
            w = w[: -len(end)]
            break
    return w[:PREFIX]


def tokens(text: str) -> list[str]:
    raw = re.findall(r"[a-z0-9]+", text.lower())
    return [stem(t) for t in raw if t not in STOP and len(t) > 1]


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        self.toks = [tokens(d) for d in docs]
        self.k1, self.b = k1, b
        self.n = len(docs)
        self.avg = sum(map(len, self.toks)) / max(self.n, 1)
        df = Counter(t for d in self.toks for t in set(d))
        self.idf = {t: math.log(1 + (self.n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.tf = [Counter(d) for d in self.toks]

    def scores(self, query: str) -> list[float]:
        q = tokens(query)
        out = []
        for tf, d in zip(self.tf, self.toks, strict=True):
            s = 0.0
            for t in q:
                if t in tf:
                    f = tf[t]
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * len(d) / self.avg))
            out.append(s)
        return out

    def coverage(self, query: str) -> float:
        """Share of the query's idf mass that actually occurs in the corpus (0…1).

        Used for refusal: if the question's words are almost absent from the corpus, there is no
        source.
        """
        q = set(tokens(query))
        if not q:
            return 0.0
        known = sum(self.idf.get(t, 0.0) for t in q)
        unknown = sum(math.log(1 + (self.n + 0.5) / 0.5) for t in q if t not in self.idf)
        return known / (known + unknown) if known + unknown else 0.0
