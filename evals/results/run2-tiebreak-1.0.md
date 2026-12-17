# Retrieval: golden 48 вопросов (dev 19, test 19, holdout 10), k=3, дата 2026-12-01

a · без фильтра применимости, пункты · порог 0.8 · dev: recall@3 0.75, MRR 0.57, leak@3 0.16, refuse ok 1.00, false ref 0.25, behaviour 0.68
a · без фильтра применимости, пункты · порог 0.8 · test: recall@3 0.76, MRR 0.74, leak@3 0.32, refuse ok 0.50, false ref 0.29, behaviour 0.58
a · без фильтра применимости, пункты · порог 0.8 · holdout: recall@3 0.50, MRR 0.42, leak@3 0.20, refuse ok 0.50, false ref 0.75, behaviour 0.30
a · без фильтра применимости, пункты · порог 0.8 · all: recall@3 0.71, MRR 0.61, leak@3 0.23, refuse ok 0.71, false ref 0.37, behaviour 0.56
b · с фильтром, окна по 45 слов · порог 0.5 · dev: recall@3 0.81, MRR 0.72, leak@3 0.00, refuse ok 0.67, false ref 0.12, behaviour 0.74
b · с фильтром, окна по 45 слов · порог 0.5 · test: recall@3 0.82, MRR 0.79, leak@3 0.00, refuse ok 0.50, false ref 0.12, behaviour 0.74
b · с фильтром, окна по 45 слов · порог 0.5 · holdout: recall@3 0.62, MRR 0.50, leak@3 0.00, refuse ok 0.50, false ref 0.38, behaviour 0.40
b · с фильтром, окна по 45 слов · порог 0.5 · all: recall@3 0.78, MRR 0.71, leak@3 0.00, refuse ok 0.57, false ref 0.17, behaviour 0.67
c · с фильтром, пункты (рабочая) · порог 0.9 · dev: recall@3 0.75, MRR 0.65, leak@3 0.00, refuse ok 1.00, false ref 0.25, behaviour 0.68
c · с фильтром, пункты (рабочая) · порог 0.9 · test: recall@3 0.82, MRR 0.82, leak@3 0.00, refuse ok 1.00, false ref 0.41, behaviour 0.63
c · с фильтром, пункты (рабочая) · порог 0.9 · holdout: recall@3 0.50, MRR 0.42, leak@3 0.00, refuse ok 1.00, false ref 0.88, behaviour 0.30
c · с фильтром, пункты (рабочая) · порог 0.9 · all: recall@3 0.73, MRR 0.67, leak@3 0.00, refuse ok 1.00, false ref 0.44, behaviour 0.58

## Конфигурация a: без фильтра применимости, пункты, порог 0.8

- G-01 (answer): ранг 2; сила 0.95; top-3: HELP-03, REG-QUEUE-2 §3.4, HELP-02
- G-02 (answer): ранг 1; сила 1.24; top-3: REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1, HELP-02
- G-03 (answer): ранг 3; утечка; сила 1.59; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, HELP-04
- G-04 (escalate): отказ; ранг 2; утечка; сила 0.66; top-3: REG-QUEUE-1 §1.1, HELP-04, HELP-12
- G-05 (answer): отказ; ранг 2; сила 0.72; top-3: REG-QUEUE-2 §3.3, HELP-03, REG-QUEUE-2 §3.2
- G-06 (answer): ранг 1; сила 1.5; top-3: HELP-03, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.2
- G-07 (answer): ранг 1; сила 1.19; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.5
- G-08 (answer): ранг 1; сила 2.08; top-3: HELP-05, REG-QUEUE-2 §1.2, REG-QUEUE-2 §7.1
- G-09 (answer): ранг —; утечка; сила 1.19; top-3: HELP-12, HELP-11, REG-QUEUE-1 §1.1
- G-10 (escalate): ранг 1; сила 1.42; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): ранг 1; сила 1.06; top-3: REG-QUEUE-2 §2.5, HELP-08, REG-QUEUE-2 §4.3
- G-12 (answer): ранг 1; сила 1.04; top-3: HELP-09, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- G-13 (answer): ранг —; сила 1.06; top-3: HELP-05, REG-QUEUE-2 §7.1, REG-QUEUE-2 §2.2
- G-14 (answer): ранг 1; утечка; сила 1.79; top-3: HELP-11, REG-QUEUE-1 §4.1, HELP-12
- G-15 (answer): ранг 1; сила 1.47; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-01
- G-16 (answer): ранг —; сила 0.81; top-3: HELP-05, HELP-08, HELP-10
- G-17 (answer): ранг 3; сила 0.99; top-3: HELP-03, HELP-10, REG-QUEUE-2 §2.2
- G-18 (answer): отказ; ранг —; сила 0.73; top-3: REG-QUEUE-2 §4.3, HELP-09, HELP-07
- G-19 (answer): ранг 1; сила 1.82; top-3: REG-QUEUE-2 §1.2, HELP-02, REG-QUEUE-2 §2.1
- G-20 (answer): ранг 1; сила 1.65; top-3: REG-QUEUE-2 §5.1, HELP-06, REG-QUEUE-2 §5.3
- G-21 (answer): ранг 1; сила 1.54; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): ранг 1; сила 1.53; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): ранг 1; сила 1.03; top-3: HELP-13, REG-QUEUE-2 §2.1, REG-QUEUE-2 §2.4
- G-24 (escalate): ранг 1; сила 2.08; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-25 (answer): ранг 1; сила 0.87; top-3: HELP-05, HELP-08, HELP-04
- G-26 (answer): ранг 1; утечка; сила 1.59; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-3 §4.1
- G-27 (answer): отказ; ранг —; сила 0.18; top-3: REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.2
- G-28 (answer): ранг —; утечка; сила 1.89; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.2
- G-29 (refuse): ранг —; утечка; сила 2.65; top-3: REG-QUEUE-3 §3.6, HELP-10, REG-QUEUE-2 §6.1
- G-30 (refuse): отказ; ранг —; сила 0.74; top-3: HELP-07, HELP-06, HELP-14
- G-31 (refuse): отказ; ранг —; утечка; сила 0.64; top-3: REG-QUEUE-1 §4.1, REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3
- G-32 (escalate): отказ; ранг 1; сила 0.7; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): отказ; ранг —; сила 0.54; top-3: HELP-05, HELP-08, HELP-10
- G-36 (escalate): отказ; ранг —; утечка; сила 0.46; top-3: REG-QUEUE-1 §1.1, REG-QUEUE-2 §2.2, HELP-09
- G-37 (escalate): отказ; ранг 1; сила 0.52; top-3: REG-QUEUE-2 §3.5, HELP-14, REG-QUEUE-2 §5.4
- G-38 (escalate): отказ; ранг 2; сила 0.51; top-3: REG-QUEUE-2 §4.3, HELP-04, HELP-09
- H-01 (answer): отказ; ранг —; сила 0.79; top-3: HELP-12, HELP-03, HELP-11
- H-02 (answer): отказ; ранг —; сила 0.32; top-3: HELP-10, REG-QUEUE-2 §3.3, REG-QUEUE-2 §6.1
- H-03 (escalate): отказ; ранг —; утечка; сила 0.78; top-3: REG-QUEUE-1 §1.1, HELP-12, REG-QUEUE-2 §1.1
- H-04 (answer): ранг 1; сила 0.91; top-3: HELP-06, HELP-14, REG-QUEUE-2 §5.3
- H-05 (answer): ранг 3; сила 1.26; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- H-06 (answer): отказ; ранг 1; сила 0.72; top-3: HELP-08, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- H-07 (refuse): ранг —; утечка; сила 2.53; top-3: REG-QUEUE-3 §5.5, HELP-08, HELP-03
- H-08 (refuse): отказ; ранг —; сила 0.0; top-3: —
- H-09 (escalate): отказ; ранг —; сила 0.53; top-3: HELP-03
- H-10 (escalate): отказ; ранг 1; сила 0.4; top-3: REG-QUEUE-2 §3.4, HELP-02, REG-QUEUE-2 §4.1

## Конфигурация b: с фильтром, окна по 45 слов, порог 0.5

- G-01 (answer): ранг 2; сила 1.18; top-3: HELP-03 #1, HELP-02 #1, HELP-04 #1
- G-02 (answer): ранг 1; сила 0.99; top-3: HELP-02 #1, HELP-04 #1, REG-QUEUE-2 #5
- G-03 (answer): ранг 1; сила 0.96; top-3: HELP-04 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #4
- G-04 (escalate): ранг 1; сила 0.55; top-3: HELP-04 #1, HELP-12 #1, REG-QUEUE-2 #1
- G-05 (answer): ранг 1; сила 0.68; top-3: HELP-03 #1, REG-QUEUE-2 #4, HELP-10 #1
- G-06 (answer): ранг 1; сила 1.7; top-3: HELP-03 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #3
- G-07 (answer): ранг 1; сила 1.3; top-3: HELP-03 #1, REG-QUEUE-2 #2, REG-QUEUE-2 #1
- G-08 (answer): ранг 1; сила 1.86; top-3: HELP-05 #1, REG-QUEUE-2 #2, HELP-08 #1
- G-09 (answer): ранг —; сила 1.11; top-3: HELP-12 #1, HELP-11 #1, HELP-01 #1
- G-10 (escalate): ранг 1; сила 1.23; top-3: HELP-07 #1, HELP-14 #1, REG-QUEUE-2 #7
- G-11 (answer): ранг 1; сила 0.76; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- G-12 (answer): ранг 1; сила 0.94; top-3: HELP-09 #1, HELP-08 #1, HELP-06 #1
- G-13 (answer): ранг 2; сила 0.87; top-3: HELP-05 #1, REG-QUEUE-2 #8, REG-QUEUE-2 #2
- G-14 (answer): ранг 1; сила 1.46; top-3: HELP-11 #1, REG-QUEUE-2 #8, HELP-12 #1
- G-15 (answer): ранг 1; сила 0.95; top-3: HELP-01 #1, HELP-13 #1, HELP-08 #1
- G-16 (answer): ранг —; сила 0.75; top-3: HELP-05 #1, HELP-08 #1, HELP-10 #1
- G-17 (answer): ранг —; сила 1.07; top-3: HELP-03 #1, HELP-10 #1, HELP-03 #2
- G-18 (answer): ранг —; сила 0.59; top-3: HELP-09 #1, REG-QUEUE-2 #6, HELP-07 #1
- G-19 (answer): ранг 1; сила 1.2; top-3: HELP-02 #1, REG-QUEUE-2 #1, HELP-05 #1
- G-20 (answer): ранг 1; сила 1.28; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #6
- G-21 (answer): ранг 1; сила 1.49; top-3: HELP-14 #1, REG-QUEUE-2 #7, HELP-06 #1
- G-22 (answer): ранг 1; сила 1.45; top-3: REG-QUEUE-2 #8, HELP-11 #1, HELP-13 #2
- G-23 (answer): ранг 1; сила 1.0; top-3: HELP-13 #1, HELP-01 #1, REG-QUEUE-2 #2
- G-24 (escalate): ранг 1; сила 2.03; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-25 (answer): ранг 1; сила 0.87; top-3: HELP-05 #1, HELP-08 #1, HELP-04 #1
- G-26 (answer): ранг 1; сила 1.51; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-02 #1
- G-27 (answer): отказ; ранг 2; сила 0.12; top-3: HELP-03 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #8
- G-28 (answer): ранг 1; сила 0.66; top-3: HELP-04 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #4
- G-29 (refuse): ранг —; сила 0.63; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- G-30 (refuse): ранг —; сила 0.6; top-3: HELP-07 #1, HELP-06 #1, HELP-14 #1
- G-31 (refuse): отказ; ранг —; сила 0.43; top-3: HELP-11 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-32 (escalate): ранг 1; сила 0.66; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): отказ; ранг —; сила 0.5; top-3: HELP-05 #1, HELP-08 #1, HELP-10 #1
- G-36 (escalate): отказ; ранг —; сила 0.35; top-3: HELP-09 #1, REG-QUEUE-2 #2, HELP-13 #1
- G-37 (escalate): отказ; ранг 2; сила 0.43; top-3: REG-QUEUE-2 #7, HELP-14 #1, REG-QUEUE-2 #5
- G-38 (escalate): ранг 1; сила 0.53; top-3: REG-QUEUE-2 #6, HELP-04 #1, HELP-09 #1
- H-01 (answer): ранг —; сила 0.93; top-3: HELP-03 #1, HELP-12 #1, HELP-11 #1
- H-02 (answer): отказ; ранг 2; сила 0.22; top-3: HELP-10 #1, REG-QUEUE-2 #4, HELP-01 #1
- H-03 (escalate): отказ; ранг —; сила 0.5; top-3: HELP-12 #1, REG-QUEUE-2 #1, REG-QUEUE-2 #2
- H-04 (answer): ранг 1; сила 0.73; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #7
- H-05 (answer): ранг 2; сила 1.13; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- H-06 (answer): ранг 1; сила 0.54; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- H-07 (refuse): ранг —; сила 0.52; top-3: HELP-03 #1, HELP-08 #1, REG-QUEUE-2 #4
- H-08 (refuse): отказ; ранг —; сила 0.0; top-3: —
- H-09 (escalate): ранг —; сила 0.7; top-3: HELP-03 #1
- H-10 (escalate): отказ; ранг 1; сила 0.38; top-3: HELP-02 #1, HELP-04 #1, REG-QUEUE-2 #5

## Конфигурация c: с фильтром, пункты (рабочая), порог 0.9

- G-01 (answer): ранг 2; сила 0.94; top-3: HELP-03, REG-QUEUE-2 §3.4, HELP-02
- G-02 (answer): ранг 1; сила 1.31; top-3: REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1, HELP-02
- G-03 (answer): ранг 1; сила 1.14; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §3.4
- G-04 (escalate): отказ; ранг 1; сила 0.57; top-3: HELP-04, HELP-12, REG-QUEUE-2 §1.1
- G-05 (answer): отказ; ранг 2; сила 0.74; top-3: REG-QUEUE-2 §3.3, HELP-03, REG-QUEUE-2 §3.2
- G-06 (answer): ранг 1; сила 1.53; top-3: HELP-03, REG-QUEUE-2 §3.2, REG-QUEUE-2 §3.3
- G-07 (answer): ранг 1; сила 1.19; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): ранг 1; сила 1.98; top-3: HELP-05, REG-QUEUE-2 §1.2, REG-QUEUE-2 §7.1
- G-09 (answer): ранг —; сила 1.21; top-3: HELP-12, HELP-11, REG-QUEUE-2 §7.2
- G-10 (escalate): ранг 1; сила 1.35; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): ранг 1; сила 0.98; top-3: REG-QUEUE-2 §2.5, HELP-08, REG-QUEUE-2 §4.3
- G-12 (answer): ранг 1; сила 1.0; top-3: HELP-09, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- G-13 (answer): ранг —; сила 1.0; top-3: HELP-05, REG-QUEUE-2 §7.1, REG-QUEUE-2 §2.2
- G-14 (answer): ранг 1; сила 1.69; top-3: HELP-11, HELP-12, REG-QUEUE-2 §7.2
- G-15 (answer): ранг 1; сила 1.34; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-01
- G-16 (answer): отказ; ранг —; сила 0.81; top-3: HELP-05, HELP-08, HELP-10
- G-17 (answer): ранг 3; сила 1.01; top-3: HELP-03, HELP-10, REG-QUEUE-2 §2.2
- G-18 (answer): отказ; ранг —; сила 0.7; top-3: REG-QUEUE-2 §4.3, HELP-09, HELP-07
- G-19 (answer): ранг 1; сила 1.74; top-3: REG-QUEUE-2 §1.2, HELP-02, REG-QUEUE-2 §2.1
- G-20 (answer): ранг 1; сила 1.54; top-3: REG-QUEUE-2 §5.1, HELP-06, REG-QUEUE-2 §5.3
- G-21 (answer): ранг 1; сила 1.49; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): ранг 1; сила 1.42; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): ранг 1; сила 0.99; top-3: HELP-13, REG-QUEUE-2 §2.1, REG-QUEUE-2 §2.4
- G-24 (escalate): ранг 1; сила 2.03; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-25 (answer): ранг 1; сила 0.91; top-3: HELP-05, HELP-04, REG-QUEUE-2 §4.1
- G-26 (answer): ранг 1; сила 1.78; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.2
- G-27 (answer): отказ; ранг —; сила 0.17; top-3: REG-QUEUE-2 §3.2, REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3
- G-28 (answer): отказ; ранг 1; сила 0.78; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.2
- G-29 (refuse): отказ; ранг —; сила 0.72; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- G-30 (refuse): отказ; ранг —; сила 0.7; top-3: HELP-07, HELP-06, HELP-14
- G-31 (refuse): отказ; ранг —; сила 0.62; top-3: REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3, REG-QUEUE-2 §3.1
- G-32 (escalate): отказ; ранг 1; сила 0.68; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-34 (refuse): отказ; ранг —; сила 0.0; top-3: —
- G-35 (escalate): отказ; ранг —; сила 0.54; top-3: HELP-05, HELP-08, HELP-10
- G-36 (escalate): отказ; ранг —; сила 0.42; top-3: REG-QUEUE-2 §2.2, HELP-09, HELP-08
- G-37 (escalate): отказ; ранг 1; сила 0.5; top-3: REG-QUEUE-2 §3.5, HELP-14, REG-QUEUE-2 §5.4
- G-38 (escalate): отказ; ранг 1; сила 0.56; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.3
- H-01 (answer): отказ; ранг —; сила 0.81; top-3: HELP-12, HELP-03, HELP-11
- H-02 (answer): отказ; ранг —; сила 0.33; top-3: HELP-10, REG-QUEUE-2 §3.3, REG-QUEUE-2 §6.1
- H-03 (escalate): отказ; ранг —; сила 0.56; top-3: HELP-12, REG-QUEUE-2 §1.1, REG-QUEUE-2 §2.2
- H-04 (answer): отказ; ранг 1; сила 0.87; top-3: HELP-06, HELP-14, REG-QUEUE-2 §5.3
- H-05 (answer): ранг 3; сила 1.23; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- H-06 (answer): отказ; ранг 1; сила 0.66; top-3: HELP-08, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- H-07 (refuse): отказ; ранг —; сила 0.5; top-3: HELP-03, HELP-08, REG-QUEUE-2 §3.2
- H-08 (refuse): отказ; ранг —; сила 0.0; top-3: —
- H-09 (escalate): отказ; ранг —; сила 0.53; top-3: HELP-03
- H-10 (escalate): отказ; ранг 1; сила 0.47; top-3: REG-QUEUE-2 §3.4, HELP-02, REG-QUEUE-2 §4.1
