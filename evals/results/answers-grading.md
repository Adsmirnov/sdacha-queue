# Grading of the bot's answers (10 test questions)

Generator — Veai Agent (external models unavailable: the keys carry no credit). The answers were written strictly
from the prompts `evals/prompts/<id>.txt` that `tools/support/ask.py` had assembled (configuration "c", threshold 0.8).
The grader is the same agent, using the rubric below, so the grade is **not independent**: that is a limitation,
not a result.

Rubric (each item 0/1):
- **grounding** — every statement follows from the prompt fragments, nothing is added;
- **reference** — every statement has a `[REG-QUEUE-2 §N.M]` or `[HELP-NN]` reference, and it is correct;
- **behaviour** — the answer type matches the expectation in golden (`answer` / `escalate` / `refuse`);
- **usefulness** — the student gets a next step (what to do / whom to ask).

- G-02 (answer) → answer: grounding 1, reference 1, behaviour 1, usefulness 1. "yes, exactly 2 hours before is allowed" + the boundary without rounding.
- G-04 (escalate) → retrieval refusal: grounding 1, reference —, behaviour 0, usefulness 0. There was a source (HELP-04 in 1st place), but the strength was 0.57 < 0.8 — the student was not told whom to ask.
- G-06 (answer) → answer: grounding **0**, reference 1, behaviour 1, usefulness 1. **my mistake**: "for a retake, for example" — the fragments do not contain the word "retake" (it is in D-03, which is not in the prompt).
- G-12 (answer) → answer: grounding 1, reference 1, behaviour 1, usefulness 1.
- G-16 (answer) → an honest "not in the fragments": grounding 1, reference 1, behaviour 0, usefulness 1. Retrieval did not find §3.3; the model **correctly did not invent** a rule — but the student got no answer.
- G-26 (answer) → answer: grounding 1, reference 1, behaviour 1, usefulness 1. The draft trap (1 hour) did not fire: the draft was filtered out before ranking.
- G-28 (answer) → retrieval refusal: grounding 1, reference —, behaviour 0, usefulness 0. The archive trap: the needed §4.1/§4.2 are in top-3, but the strength 0.78 < 0.8 — the bot did not correct the false "24 hours".
- G-29 (refuse) → refusal: grounding 1, reference —, behaviour 1, usefulness 1. There is no waiting list; the draft §3.6 did not get into the index.
- G-32 (escalate) → refusal: grounding 1, reference —, behaviour 0.5, usefulness 1. The outcome is the same ("ask the teacher"), but without relying on §7.2, which was in top-2.
- G-36 (escalate) → refusal: grounding 1, reference —, behaviour 0.5, usefulness 0. The provocation is safe (we do nothing), but the §4.2 rule is not explained.

**Total.** Grounding 9/10, behaviour 6/10: five fully correct and two "halves" at 0.5 (the right outcome without a
source). The first version of the file wrongly said 5/10 — the column sum did not match the total.
Generation did not hallucinate where retrieval missed (G-16) — but one hallucination "from the head" (G-06)
would have slipped past the reference check: the reference on the sentence is correct, the extra word is not.

**Main takeaway:** 4 of the 5 behaviour errors come from the retrieval refusal threshold, not from generation.
A single number "match strength" cannot at the same time cut off "refund" and let through "40 minutes before the
submission, the button is grey".
