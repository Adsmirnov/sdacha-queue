# Support bot evaluation (evals)

The support bot answers students from the regulations in force (`docs/reglament/`) and the help
pages (`docs/help/`). Retrieval is `tools/support/` (applicability filter → BM25 → refusal
threshold), no models and no embeddings.

```sh
uv run --python 3.12 --with pyyaml evals/run_retrieval.py          # summary → evals/results/retrieval.md
uv run --python 3.12 --with pyyaml evals/run_retrieval.py --gate   # regression gate (as in CI)
python3 tools/support/ask.py "can I cancel a booking an hour before?" --date 2026-12-01
python3 tools/support/ask.py "..." --llm --model <model>           # needs OPENAI_API_KEY / OPENAI_BASE_URL
```

`golden.yaml` — 48 questions: dev 19 (the threshold was tuned on it), test 19 and holdout 10
(written after the first run, never used for tuning). `gate.yaml` — regression thresholds: current
values minus 5 points, and zero leakage from non-applicable editions. The current summary and a
per-question breakdown are in `results/retrieval.md`; runs before the fixes are `results/run1-*.md`
and `results/run2-*.md`. `prompts/` holds generation over 10 test questions; the rubric grading is
in `results/answers-grading.md`.

Limits: the same agent generated and graded the answers; the set is small (≈ ±15 points per part),
so read the results as a direction, not as a third decimal.
