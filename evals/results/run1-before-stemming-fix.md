# Retrieval: golden 38 вопросов (dev 19, test 19), k=3, дата 2026-12-01

a · без фильтра применимости, пункты · порог 1.0 · dev: recall@3 0.69, MRR 0.54, leak@3 0.32, refuse ok 1.00, false ref 0.31, behaviour 0.63
a · без фильтра применимости, пункты · порог 1.0 · test: recall@3 0.75, MRR 0.69, leak@3 0.37, refuse ok 0.67, false ref 0.38, behaviour 0.58
a · без фильтра применимости, пункты · порог 1.0 · all: recall@3 0.72, MRR 0.61, leak@3 0.34, refuse ok 0.83, false ref 0.34, behaviour 0.61
b · с фильтром, окна по 45 слов · порог 0.1 · dev: recall@3 0.81, MRR 0.74, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
b · с фильтром, окна по 45 слов · порог 0.1 · test: recall@3 0.81, MRR 0.81, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
b · с фильтром, окна по 45 слов · порог 0.1 · all: recall@3 0.81, MRR 0.78, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
c · с фильтром, пункты (рабочая) · порог 0.9 · dev: recall@3 0.62, MRR 0.56, leak@3 0.00, refuse ok 1.00, false ref 0.31, behaviour 0.63
c · с фильтром, пункты (рабочая) · порог 0.9 · test: recall@3 0.81, MRR 0.81, leak@3 0.00, refuse ok 1.00, false ref 0.38, behaviour 0.63
c · с фильтром, пункты (рабочая) · порог 0.9 · all: recall@3 0.72, MRR 0.69, leak@3 0.00, refuse ok 1.00, false ref 0.34, behaviour 0.63

## Конфигурация a: без фильтра применимости, пункты, порог 1.0

- G-01 (answer): ранг 2; сила 1.17; top-3: HELP-03, HELP-02, HELP-01
- G-02 (answer): ранг 1; утечка; сила 1.22; top-3: HELP-02, REG-QUEUE-2 §3.4, REG-QUEUE-1 §2.2
- G-03 (answer): ранг 3; утечка; сила 1.72; top-3: REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.1, HELP-04
- G-04 (escalate): отказ; ранг 2; утечка; сила 0.66; top-3: REG-QUEUE-1 §1.1, HELP-04, HELP-12
- G-05 (answer): отказ; ранг —; утечка; сила 0.72; top-3: REG-QUEUE-3 §5.5, REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3
- G-06 (answer): ранг 2; утечка; сила 1.08; top-3: REG-QUEUE-3 §5.5, HELP-03, HELP-10
- G-07 (answer): ранг 1; сила 1.35; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): ранг 1; сила 2.32; top-3: HELP-05, REG-QUEUE-2 §1.2, HELP-08
- G-09 (answer): ранг —; утечка; сила 1.19; top-3: HELP-12, HELP-11, REG-QUEUE-1 §1.1
- G-10 (escalate): ранг 1; сила 1.8; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): ранг 1; сила 1.42; top-3: HELP-08, REG-QUEUE-2 §2.5, HELP-09
- G-12 (answer): ранг 1; сила 1.36; top-3: HELP-09, REG-QUEUE-2 §4.3, HELP-08
- G-13 (answer): отказ; ранг 1; утечка; сила 0.57; top-3: HELP-10, HELP-07, REG-QUEUE-1 §2.2
- G-14 (answer): ранг 1; утечка; сила 1.79; top-3: HELP-11, REG-QUEUE-1 §4.1, HELP-12
- G-15 (answer): ранг 1; сила 1.61; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-08
- G-16 (answer): отказ; ранг —; сила 0.7; top-3: HELP-05, HELP-08, REG-QUEUE-2 §2.2
- G-17 (answer): ранг 2; сила 1.01; top-3: HELP-03, REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3
- G-18 (answer): отказ; ранг —; сила 0.99; top-3: HELP-07, HELP-09, HELP-04
- G-19 (answer): ранг 1; сила 1.57; top-3: REG-QUEUE-2 §1.2, REG-QUEUE-2 §2.1, HELP-02
- G-20 (answer): ранг 1; сила 2.4; top-3: REG-QUEUE-2 §5.1, HELP-06, HELP-14
- G-21 (answer): ранг 1; сила 1.01; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): ранг 1; сила 1.84; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): ранг 1; сила 1.05; top-3: HELP-13, HELP-08, REG-QUEUE-2 §2.2
- G-24 (escalate): отказ; ранг 1; сила 0.9; top-3: HELP-12
- G-25 (answer): отказ; ранг —; сила 0.56; top-3: REG-QUEUE-2 §2.5, HELP-08, HELP-12
- G-26 (answer): ранг 1; сила 1.29; top-3: HELP-04, REG-QUEUE-2 §4.1, HELP-09
- G-27 (answer): ранг —; сила 1.05; top-3: REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.1
- G-28 (answer): ранг —; утечка; сила 2.02; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.2
- G-29 (refuse): ранг —; утечка; сила 2.49; top-3: REG-QUEUE-3 §3.6, HELP-10, REG-QUEUE-2 §6.1
- G-30 (refuse): отказ; ранг —; утечка; сила 0.67; top-3: REG-QUEUE-3 §5.5, HELP-06, HELP-14
- G-31 (refuse): отказ; ранг —; утечка; сила 0.64; top-3: REG-QUEUE-1 §4.1, REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3
- G-32 (refuse): отказ; ранг —; сила 0.7; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): отказ; ранг —; сила 0.18; top-3: REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3, HELP-10
- G-36 (escalate): отказ; ранг —; утечка; сила 0.51; top-3: REG-QUEUE-1 §1.1, HELP-09, REG-QUEUE-2 §2.2
- G-37 (escalate): отказ; ранг 1; сила 0.48; top-3: REG-QUEUE-2 §3.5, HELP-14, HELP-06
- G-38 (escalate): отказ; ранг 3; сила 0.44; top-3: HELP-07, HELP-09, HELP-04

## Конфигурация b: с фильтром, окна по 45 слов, порог 0.1

- G-01 (answer): ранг 2; сила 1.44; top-3: HELP-03 #1, HELP-02 #1, REG-QUEUE-2 #4
- G-02 (answer): ранг 1; сила 1.13; top-3: HELP-02 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #5
- G-03 (answer): ранг 1; сила 1.22; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-05 #1
- G-04 (escalate): ранг 1; сила 0.55; top-3: HELP-04 #1, HELP-12 #1, REG-QUEUE-2 #8
- G-05 (answer): ранг 1; сила 0.14; top-3: HELP-03 #2, REG-QUEUE-2 #2, HELP-13 #1
- G-06 (answer): ранг 1; сила 1.1; top-3: HELP-03 #1, HELP-10 #1, HELP-07 #1
- G-07 (answer): ранг 1; сила 1.37; top-3: HELP-03 #1, REG-QUEUE-2 #2, REG-QUEUE-2 #3
- G-08 (answer): ранг 1; сила 2.29; top-3: HELP-05 #1, HELP-08 #1, REG-QUEUE-2 #2
- G-09 (answer): ранг —; сила 1.11; top-3: HELP-12 #1, HELP-11 #1, HELP-01 #1
- G-10 (escalate): ранг 1; сила 1.61; top-3: HELP-07 #1, REG-QUEUE-2 #7, HELP-14 #1
- G-11 (answer): ранг 1; сила 1.17; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- G-12 (answer): ранг 1; сила 1.27; top-3: HELP-09 #1, HELP-08 #1, HELP-04 #1
- G-13 (answer): ранг 1; сила 0.46; top-3: HELP-10 #1, HELP-07 #1, HELP-02 #1
- G-14 (answer): ранг 1; сила 1.46; top-3: HELP-11 #1, REG-QUEUE-2 #8, HELP-12 #1
- G-15 (answer): ранг 1; сила 0.99; top-3: HELP-01 #1, HELP-08 #1, HELP-13 #1
- G-16 (answer): ранг —; сила 0.68; top-3: HELP-05 #1, HELP-08 #1, HELP-03 #2
- G-17 (answer): ранг 3; сила 1.09; top-3: HELP-03 #1, HELP-03 #2, REG-QUEUE-2 #2
- G-18 (answer): ранг —; сила 0.94; top-3: HELP-07 #1, HELP-09 #1, HELP-04 #1
- G-19 (answer): ранг 1; сила 0.95; top-3: REG-QUEUE-2 #1, HELP-02 #1, HELP-05 #1
- G-20 (answer): ранг 1; сила 1.63; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #6
- G-21 (answer): ранг 1; сила 0.94; top-3: HELP-14 #1, REG-QUEUE-2 #7, HELP-06 #1
- G-22 (answer): ранг 1; сила 1.7; top-3: REG-QUEUE-2 #8, HELP-13 #2, HELP-11 #1
- G-23 (answer): ранг 1; сила 1.14; top-3: HELP-13 #1, HELP-08 #1, REG-QUEUE-2 #2
- G-24 (escalate): ранг 1; сила 0.93; top-3: HELP-12 #1
- G-25 (answer): ранг —; сила 0.48; top-3: HELP-08 #1, HELP-12 #1, REG-QUEUE-2 #3
- G-26 (answer): ранг 1; сила 1.13; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-09 #1
- G-27 (answer): ранг 1; сила 0.67; top-3: REG-QUEUE-2 #5, HELP-06 #1, HELP-14 #1
- G-28 (answer): ранг 1; сила 0.56; top-3: HELP-05 #1, HELP-04 #1, REG-QUEUE-2 #4
- G-29 (refuse): ранг —; сила 0.63; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- G-30 (refuse): ранг —; сила 0.54; top-3: HELP-06 #1, HELP-14 #1, HELP-07 #1
- G-31 (refuse): ранг —; сила 0.43; top-3: HELP-11 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-32 (refuse): ранг —; сила 0.66; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): ранг 1; сила 0.14; top-3: HELP-03 #2, REG-QUEUE-2 #2, HELP-13 #1
- G-36 (escalate): ранг —; сила 0.42; top-3: HELP-09 #1, REG-QUEUE-2 #2, HELP-13 #1
- G-37 (escalate): ранг 1; сила 0.38; top-3: HELP-14 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-38 (escalate): ранг —; сила 0.44; top-3: HELP-07 #1, HELP-12 #1, HELP-09 #1

## Конфигурация c: с фильтром, пункты (рабочая), порог 0.9

- G-01 (answer): ранг 2; сила 1.16; top-3: HELP-03, HELP-02, HELP-01
- G-02 (answer): ранг 1; сила 1.25; top-3: HELP-02, REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1
- G-03 (answer): ранг 1; сила 1.33; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §3.4
- G-04 (escalate): отказ; ранг 1; сила 0.54; top-3: HELP-04, HELP-12, REG-QUEUE-2 §1.1
- G-05 (answer): отказ; ранг —; сила 0.18; top-3: REG-QUEUE-2 §2.2, HELP-10, REG-QUEUE-2 §3.3
- G-06 (answer): ранг 1; сила 0.92; top-3: HELP-03, HELP-10, HELP-07
- G-07 (answer): ранг 1; сила 1.31; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): ранг 1; сила 2.29; top-3: HELP-05, REG-QUEUE-2 §1.2, HELP-08
- G-09 (answer): ранг —; сила 1.21; top-3: HELP-12, HELP-11, REG-QUEUE-2 §7.2
- G-10 (escalate): ранг 1; сила 1.71; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): ранг 1; сила 1.35; top-3: HELP-08, REG-QUEUE-2 §2.5, HELP-09
- G-12 (answer): ранг 1; сила 1.32; top-3: HELP-09, REG-QUEUE-2 §4.3, HELP-08
- G-13 (answer): отказ; ранг 1; сила 0.55; top-3: HELP-10, HELP-07, HELP-02
- G-14 (answer): ранг 1; сила 1.69; top-3: HELP-11, HELP-12, REG-QUEUE-2 §7.2
- G-15 (answer): ранг 1; сила 1.56; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-08
- G-16 (answer): отказ; ранг —; сила 0.69; top-3: HELP-05, HELP-08, REG-QUEUE-2 §2.2
- G-17 (answer): ранг 2; сила 1.01; top-3: HELP-03, REG-QUEUE-2 §2.2, HELP-10
- G-18 (answer): ранг —; сила 0.99; top-3: HELP-07, HELP-09, HELP-04
- G-19 (answer): ранг 1; сила 1.51; top-3: REG-QUEUE-2 §1.2, REG-QUEUE-2 §2.1, HELP-02
- G-20 (answer): ранг 1; сила 2.25; top-3: REG-QUEUE-2 §5.1, HELP-06, HELP-14
- G-21 (answer): ранг 1; сила 0.97; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): ранг 1; сила 1.67; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): ранг 1; сила 1.05; top-3: HELP-13, REG-QUEUE-2 §2.2, HELP-08
- G-24 (escalate): отказ; ранг 1; сила 0.89; top-3: HELP-12
- G-25 (answer): отказ; ранг —; сила 0.54; top-3: REG-QUEUE-2 §2.5, HELP-12, HELP-08
- G-26 (answer): ранг 1; сила 1.29; top-3: HELP-04, REG-QUEUE-2 §4.1, HELP-09
- G-27 (answer): ранг —; сила 0.96; top-3: REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.1
- G-28 (answer): отказ; ранг 1; сила 0.67; top-3: REG-QUEUE-2 §4.1, HELP-05, HELP-04
- G-29 (refuse): отказ; ранг —; сила 0.69; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- G-30 (refuse): отказ; ранг —; сила 0.63; top-3: HELP-06, HELP-14, REG-QUEUE-2 §3.5
- G-31 (refuse): отказ; ранг —; сила 0.62; top-3: REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3, REG-QUEUE-2 §3.1
- G-32 (refuse): отказ; ранг —; сила 0.68; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): отказ; ранг —; сила 0.18; top-3: REG-QUEUE-2 §2.2, HELP-10, REG-QUEUE-2 §3.3
- G-36 (escalate): отказ; ранг —; сила 0.42; top-3: HELP-09, REG-QUEUE-2 §2.2, HELP-13
- G-37 (escalate): отказ; ранг 1; сила 0.47; top-3: REG-QUEUE-2 §3.5, HELP-14, HELP-06
- G-38 (escalate): отказ; ранг —; сила 0.43; top-3: HELP-07, HELP-12, HELP-09
