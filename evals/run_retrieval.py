#!/usr/bin/env python3
"""Retrieval evaluation of the support bot on evals/golden.yaml.

    uv run --with pyyaml evals/run_retrieval.py              # summary of three configurations -> evals/results/
    uv run --with pyyaml evals/run_retrieval.py --gate       # regression gate for CI (configuration "c")

Configurations (the "how RAG breaks" experiment):
  a  no applicability filter, chunks = clauses     (the archived and draft editions take part in ranking)
  b  with the filter, fixed-length chunks (windows)  (a clause is cut and glued to its neighbours)
  c  with the filter, chunks = reglament clauses    (the working configuration)

Metrics (k = 3):
  recall@k  — the share of answer/escalate questions where the top-k holds a chunk of the edition
              in force covering an expected clause;
  MRR       — the mean reciprocal rank of the first such chunk (0 if none);
  leak@k    — the share of questions where a chunk of an archived or draft edition got into top-k;
  refuse ok — the share of refuse questions on which the search refused;
  false ref — the share of answer/escalate questions on which the search refused by mistake;
  behaviour — the share of questions where the search behaviour is right as a whole:
              for answer/escalate — no refusal and a top-k hit; for refuse — a refusal.
The refusal threshold is tuned ONLY on dev and separately for each configuration.
test was seen during debugging (the first run printed the summary for all parts) — the only honest
evaluation is holdout: it was added after the first run and before any search changes, and nothing
is tuned on it.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "support"))
from retrieve import Retriever  # noqa: E402

K = 3
DATE = "2026-12-01"
CONFIGS = {
    "a": dict(mode="points", use_filter=False, label="no applicability filter, clauses"),
    "b": dict(mode="fixed", use_filter=True, label="with the filter, 45-word windows"),
    "c": dict(mode="points", use_filter=True, label="with the filter, clauses (working)"),
}
THRESHOLDS = [round(0.1 * i, 1) for i in range(31)]
GATE_FILE = ROOT / "evals" / "gate.yaml"


def load_golden():
    return yaml.safe_load((ROOT / "evals" / "golden.yaml").read_text(encoding="utf-8"))


def evaluate(retr: Retriever, items, threshold: float):
    rows = []
    for it in items:
        res = retr.search(it["q"], k=K, refuse_below=threshold)
        expected = set(it.get("points") or [])
        rank = next(
            (
                i + 1
                for i, h in enumerate(res.hits)
                if h.chunk.status == "active" and h.chunk.points & expected
            ),
            None,
        )
        leak = any(h.chunk.status != "active" for h in res.hits)
        rows.append(
            dict(
                id=it["id"],
                expect=it["expect"],
                refused=res.refused,
                rank=rank,
                leak=leak,
                strength=round(res.strength, 2),
                top=[h.chunk.cid for h in res.hits],
            )
        )
    return rows


def metrics(rows):
    pos = [r for r in rows if r["expect"] != "refuse"]
    neg = [r for r in rows if r["expect"] == "refuse"]
    ok = [(not r["refused"] and r["rank"] is not None) for r in pos] + [r["refused"] for r in neg]
    return {
        "n": len(rows),
        "recall@3": sum(r["rank"] is not None for r in pos) / len(pos) if pos else 0,
        "MRR": sum(1 / r["rank"] for r in pos if r["rank"]) / len(pos) if pos else 0,
        "leak@3": sum(r["leak"] for r in rows) / len(rows),
        "refuse ok": sum(r["refused"] for r in neg) / len(neg) if neg else 0,
        "false ref": sum(r["refused"] for r in pos) / len(pos) if pos else 0,
        "behaviour": sum(ok) / len(ok),
    }


def tune(retr, dev):
    """The refusal threshold on dev: maximum behaviour; on a tie - maximum balanced accuracy of the
    "refuse / answer" decision (the mean of refuse ok and 1 - false ref); then the lower threshold.

    The first version broke ties towards 1.0 "out of habit" and on the plateau 0.1...0.9 picked 0.9 -
    half of the answerable holdout questions got a false refusal (evals/results/run2-tiebreak-1.0.md).
    """

    def key(t):
        m = metrics(evaluate(retr, dev, t))
        return (round(m["behaviour"], 6), round((m["refuse ok"] + 1 - m["false ref"]) / 2, 6), -t)

    return max(THRESHOLDS, key=key)


METRICS = ["recall@3", "MRR", "leak@3", "refuse ok", "false ref", "behaviour"]


def fmt(m):
    return ", ".join(f"{k} {m[k]:.2f}" for k in METRICS)


def detail_line(r):
    parts = ["refused"] if r["refused"] else []
    parts.append(f"rank {r['rank'] or '-'}")
    if r["leak"]:
        parts.append("leak")
    parts.append(f"strength {r['strength']}")
    top = ", ".join(r["top"]) or "—"
    return f"- {r['id']} ({r['expect']}): " + "; ".join(parts) + f"; top-3: {top}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gate", action="store_true", help="compare configuration c against the thresholds in evals/gate.yaml")
    a = ap.parse_args()
    golden = load_golden()
    dev = [g for g in golden if g["split"] == "dev"]
    test = [g for g in golden if g["split"] == "test"]
    holdout = [g for g in golden if g["split"] == "holdout"]

    out = ROOT / "evals" / "results"
    out.mkdir(exist_ok=True)
    lines = [
        f"# Retrieval: golden {len(golden)} questions (dev {len(dev)}, test {len(test)}, "
        f"holdout {len(holdout)}), k={K}, date {DATE}\n"
    ]
    detail = []
    results = {}
    for key, cfg in CONFIGS.items():
        retr = Retriever(mode=cfg["mode"], use_filter=cfg["use_filter"], date=DATE)
        thr = tune(retr, dev)
        for part, items in (("dev", dev), ("test", test), ("holdout", holdout), ("all", golden)):
            rows = evaluate(retr, items, thr)
            m = metrics(rows)
            results[(key, part)] = m
            lines.append(f"{key} · {cfg['label']} · threshold {thr:.1f} · {part}: {fmt(m)}")
            if part == "all":
                detail.append(f"\n## Configuration {key}: {cfg['label']}, threshold {thr:.1f}\n")
                detail.extend(detail_line(r) for r in rows)
    (out / "retrieval.md").write_text("\n".join(lines) + "\n" + "\n".join(detail) + "\n", encoding="utf-8")
    print("\n".join(lines))

    if a.gate:
        gate = yaml.safe_load(GATE_FILE.read_text(encoding="utf-8"))
        m = results[("c", "all")]
        failed = []
        for name, bound in gate["min"].items():
            if m[name] < bound:
                failed.append(f"{name} = {m[name]:.2f} < {bound}")
        for name, bound in gate.get("max", {}).items():
            if m[name] > bound:
                failed.append(f"{name} = {m[name]:.2f} > {bound}")
        if failed:
            print("\nGATE FAILED (configuration c, the whole set):\n  " + "\n  ".join(failed))
            return 1
        print("\ngate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
