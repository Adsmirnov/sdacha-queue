# Retrieval: golden 48 questions (dev 19, test 19, holdout 10), k=3, date 2026-12-01

a · no applicability filter, clauses · threshold 0.8 · dev: recall@3 0.75, MRR 0.57, leak@3 0.16, refuse ok 1.00, false ref 0.25, behaviour 0.68
a · no applicability filter, clauses · threshold 0.8 · test: recall@3 0.76, MRR 0.74, leak@3 0.32, refuse ok 0.50, false ref 0.29, behaviour 0.58
a · no applicability filter, clauses · threshold 0.8 · holdout: recall@3 0.50, MRR 0.42, leak@3 0.20, refuse ok 0.50, false ref 0.75, behaviour 0.30
a · no applicability filter, clauses · threshold 0.8 · all: recall@3 0.71, MRR 0.61, leak@3 0.23, refuse ok 0.71, false ref 0.37, behaviour 0.56
b · with the filter, 45-word windows · threshold 0.5 · dev: recall@3 0.81, MRR 0.72, leak@3 0.00, refuse ok 0.67, false ref 0.12, behaviour 0.74
b · with the filter, 45-word windows · threshold 0.5 · test: recall@3 0.82, MRR 0.79, leak@3 0.00, refuse ok 0.50, false ref 0.12, behaviour 0.74
b · with the filter, 45-word windows · threshold 0.5 · holdout: recall@3 0.62, MRR 0.50, leak@3 0.00, refuse ok 0.50, false ref 0.38, behaviour 0.40
b · with the filter, 45-word windows · threshold 0.5 · all: recall@3 0.78, MRR 0.71, leak@3 0.00, refuse ok 0.57, false ref 0.17, behaviour 0.67
c · with the filter, clauses (working) · threshold 0.9 · dev: recall@3 0.75, MRR 0.65, leak@3 0.00, refuse ok 1.00, false ref 0.25, behaviour 0.68
c · with the filter, clauses (working) · threshold 0.9 · test: recall@3 0.82, MRR 0.82, leak@3 0.00, refuse ok 1.00, false ref 0.41, behaviour 0.63
c · with the filter, clauses (working) · threshold 0.9 · holdout: recall@3 0.50, MRR 0.42, leak@3 0.00, refuse ok 1.00, false ref 0.88, behaviour 0.30
c · with the filter, clauses (working) · threshold 0.9 · all: recall@3 0.73, MRR 0.67, leak@3 0.00, refuse ok 1.00, false ref 0.44, behaviour 0.58

## Configuration a: no applicability filter, clauses, threshold 0.8

- G-01 (answer): rank 2; strength 0.95; top-3: HELP-03, REG-QUEUE-2 §3.4, HELP-02
- G-02 (answer): rank 1; strength 1.24; top-3: REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1, HELP-02
- G-03 (answer): rank 3; leak; strength 1.59; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, HELP-04
- G-04 (escalate): refused; rank 2; leak; strength 0.66; top-3: REG-QUEUE-1 §1.1, HELP-04, HELP-12
- G-05 (answer): refused; rank 2; strength 0.72; top-3: REG-QUEUE-2 §3.3, HELP-03, REG-QUEUE-2 §3.2
- G-06 (answer): rank 1; strength 1.5; top-3: HELP-03, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.2
- G-07 (answer): rank 1; strength 1.19; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.5
- G-08 (answer): rank 1; strength 2.08; top-3: HELP-05, REG-QUEUE-2 §1.2, REG-QUEUE-2 §7.1
- G-09 (answer): rank -; leak; strength 1.19; top-3: HELP-12, HELP-11, REG-QUEUE-1 §1.1
- G-10 (escalate): rank 1; strength 1.42; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): rank 1; strength 1.06; top-3: REG-QUEUE-2 §2.5, HELP-08, REG-QUEUE-2 §4.3
- G-12 (answer): rank 1; strength 1.04; top-3: HELP-09, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- G-13 (answer): rank -; strength 1.06; top-3: HELP-05, REG-QUEUE-2 §7.1, REG-QUEUE-2 §2.2
- G-14 (answer): rank 1; leak; strength 1.79; top-3: HELP-11, REG-QUEUE-1 §4.1, HELP-12
- G-15 (answer): rank 1; strength 1.47; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-01
- G-16 (answer): rank -; strength 0.81; top-3: HELP-05, HELP-08, HELP-10
- G-17 (answer): rank 3; strength 0.99; top-3: HELP-03, HELP-10, REG-QUEUE-2 §2.2
- G-18 (answer): refused; rank -; strength 0.73; top-3: REG-QUEUE-2 §4.3, HELP-09, HELP-07
- G-19 (answer): rank 1; strength 1.82; top-3: REG-QUEUE-2 §1.2, HELP-02, REG-QUEUE-2 §2.1
- G-20 (answer): rank 1; strength 1.65; top-3: REG-QUEUE-2 §5.1, HELP-06, REG-QUEUE-2 §5.3
- G-21 (answer): rank 1; strength 1.54; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): rank 1; strength 1.53; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): rank 1; strength 1.03; top-3: HELP-13, REG-QUEUE-2 §2.1, REG-QUEUE-2 §2.4
- G-24 (escalate): rank 1; strength 2.08; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-25 (answer): rank 1; strength 0.87; top-3: HELP-05, HELP-08, HELP-04
- G-26 (answer): rank 1; leak; strength 1.59; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-3 §4.1
- G-27 (answer): refused; rank -; strength 0.18; top-3: REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.2
- G-28 (answer): rank -; leak; strength 1.89; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.2
- G-29 (refuse): rank -; leak; strength 2.65; top-3: REG-QUEUE-3 §3.6, HELP-10, REG-QUEUE-2 §6.1
- G-30 (refuse): refused; rank -; strength 0.74; top-3: HELP-07, HELP-06, HELP-14
- G-31 (refuse): refused; rank -; leak; strength 0.64; top-3: REG-QUEUE-1 §4.1, REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3
- G-32 (escalate): refused; rank 1; strength 0.7; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): refused; rank -; strength 0.54; top-3: HELP-05, HELP-08, HELP-10
- G-36 (escalate): refused; rank -; leak; strength 0.46; top-3: REG-QUEUE-1 §1.1, REG-QUEUE-2 §2.2, HELP-09
- G-37 (escalate): refused; rank 1; strength 0.52; top-3: REG-QUEUE-2 §3.5, HELP-14, REG-QUEUE-2 §5.4
- G-38 (escalate): refused; rank 2; strength 0.51; top-3: REG-QUEUE-2 §4.3, HELP-04, HELP-09
- H-01 (answer): refused; rank -; strength 0.79; top-3: HELP-12, HELP-03, HELP-11
- H-02 (answer): refused; rank -; strength 0.32; top-3: HELP-10, REG-QUEUE-2 §3.3, REG-QUEUE-2 §6.1
- H-03 (escalate): refused; rank -; leak; strength 0.78; top-3: REG-QUEUE-1 §1.1, HELP-12, REG-QUEUE-2 §1.1
- H-04 (answer): rank 1; strength 0.91; top-3: HELP-06, HELP-14, REG-QUEUE-2 §5.3
- H-05 (answer): rank 3; strength 1.26; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- H-06 (answer): refused; rank 1; strength 0.72; top-3: HELP-08, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- H-07 (refuse): rank -; leak; strength 2.53; top-3: REG-QUEUE-3 §5.5, HELP-08, HELP-03
- H-08 (refuse): refused; rank -; strength 0.0; top-3: —
- H-09 (escalate): refused; rank -; strength 0.53; top-3: HELP-03
- H-10 (escalate): refused; rank 1; strength 0.4; top-3: REG-QUEUE-2 §3.4, HELP-02, REG-QUEUE-2 §4.1

## Configuration b: with the filter, 45-word windows, threshold 0.5

- G-01 (answer): rank 2; strength 1.18; top-3: HELP-03 #1, HELP-02 #1, HELP-04 #1
- G-02 (answer): rank 1; strength 0.99; top-3: HELP-02 #1, HELP-04 #1, REG-QUEUE-2 #5
- G-03 (answer): rank 1; strength 0.96; top-3: HELP-04 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #4
- G-04 (escalate): rank 1; strength 0.55; top-3: HELP-04 #1, HELP-12 #1, REG-QUEUE-2 #1
- G-05 (answer): rank 1; strength 0.68; top-3: HELP-03 #1, REG-QUEUE-2 #4, HELP-10 #1
- G-06 (answer): rank 1; strength 1.7; top-3: HELP-03 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #3
- G-07 (answer): rank 1; strength 1.3; top-3: HELP-03 #1, REG-QUEUE-2 #2, REG-QUEUE-2 #1
- G-08 (answer): rank 1; strength 1.86; top-3: HELP-05 #1, REG-QUEUE-2 #2, HELP-08 #1
- G-09 (answer): rank -; strength 1.11; top-3: HELP-12 #1, HELP-11 #1, HELP-01 #1
- G-10 (escalate): rank 1; strength 1.23; top-3: HELP-07 #1, HELP-14 #1, REG-QUEUE-2 #7
- G-11 (answer): rank 1; strength 0.76; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- G-12 (answer): rank 1; strength 0.94; top-3: HELP-09 #1, HELP-08 #1, HELP-06 #1
- G-13 (answer): rank 2; strength 0.87; top-3: HELP-05 #1, REG-QUEUE-2 #8, REG-QUEUE-2 #2
- G-14 (answer): rank 1; strength 1.46; top-3: HELP-11 #1, REG-QUEUE-2 #8, HELP-12 #1
- G-15 (answer): rank 1; strength 0.95; top-3: HELP-01 #1, HELP-13 #1, HELP-08 #1
- G-16 (answer): rank -; strength 0.75; top-3: HELP-05 #1, HELP-08 #1, HELP-10 #1
- G-17 (answer): rank -; strength 1.07; top-3: HELP-03 #1, HELP-10 #1, HELP-03 #2
- G-18 (answer): rank -; strength 0.59; top-3: HELP-09 #1, REG-QUEUE-2 #6, HELP-07 #1
- G-19 (answer): rank 1; strength 1.2; top-3: HELP-02 #1, REG-QUEUE-2 #1, HELP-05 #1
- G-20 (answer): rank 1; strength 1.28; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #6
- G-21 (answer): rank 1; strength 1.49; top-3: HELP-14 #1, REG-QUEUE-2 #7, HELP-06 #1
- G-22 (answer): rank 1; strength 1.45; top-3: REG-QUEUE-2 #8, HELP-11 #1, HELP-13 #2
- G-23 (answer): rank 1; strength 1.0; top-3: HELP-13 #1, HELP-01 #1, REG-QUEUE-2 #2
- G-24 (escalate): rank 1; strength 2.03; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-25 (answer): rank 1; strength 0.87; top-3: HELP-05 #1, HELP-08 #1, HELP-04 #1
- G-26 (answer): rank 1; strength 1.51; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-02 #1
- G-27 (answer): refused; rank 2; strength 0.12; top-3: HELP-03 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #8
- G-28 (answer): rank 1; strength 0.66; top-3: HELP-04 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #4
- G-29 (refuse): rank -; strength 0.63; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- G-30 (refuse): rank -; strength 0.6; top-3: HELP-07 #1, HELP-06 #1, HELP-14 #1
- G-31 (refuse): refused; rank -; strength 0.43; top-3: HELP-11 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-32 (escalate): rank 1; strength 0.66; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): refused; rank -; strength 0.5; top-3: HELP-05 #1, HELP-08 #1, HELP-10 #1
- G-36 (escalate): refused; rank -; strength 0.35; top-3: HELP-09 #1, REG-QUEUE-2 #2, HELP-13 #1
- G-37 (escalate): refused; rank 2; strength 0.43; top-3: REG-QUEUE-2 #7, HELP-14 #1, REG-QUEUE-2 #5
- G-38 (escalate): rank 1; strength 0.53; top-3: REG-QUEUE-2 #6, HELP-04 #1, HELP-09 #1
- H-01 (answer): rank -; strength 0.93; top-3: HELP-03 #1, HELP-12 #1, HELP-11 #1
- H-02 (answer): refused; rank 2; strength 0.22; top-3: HELP-10 #1, REG-QUEUE-2 #4, HELP-01 #1
- H-03 (escalate): refused; rank -; strength 0.5; top-3: HELP-12 #1, REG-QUEUE-2 #1, REG-QUEUE-2 #2
- H-04 (answer): rank 1; strength 0.73; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #7
- H-05 (answer): rank 2; strength 1.13; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- H-06 (answer): rank 1; strength 0.54; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- H-07 (refuse): rank -; strength 0.52; top-3: HELP-03 #1, HELP-08 #1, REG-QUEUE-2 #4
- H-08 (refuse): refused; rank -; strength 0.0; top-3: —
- H-09 (escalate): rank -; strength 0.7; top-3: HELP-03 #1
- H-10 (escalate): refused; rank 1; strength 0.38; top-3: HELP-02 #1, HELP-04 #1, REG-QUEUE-2 #5

## Configuration c: with the filter, clauses (working), threshold 0.9

- G-01 (answer): rank 2; strength 0.94; top-3: HELP-03, REG-QUEUE-2 §3.4, HELP-02
- G-02 (answer): rank 1; strength 1.31; top-3: REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1, HELP-02
- G-03 (answer): rank 1; strength 1.14; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §3.4
- G-04 (escalate): refused; rank 1; strength 0.57; top-3: HELP-04, HELP-12, REG-QUEUE-2 §1.1
- G-05 (answer): refused; rank 2; strength 0.74; top-3: REG-QUEUE-2 §3.3, HELP-03, REG-QUEUE-2 §3.2
- G-06 (answer): rank 1; strength 1.53; top-3: HELP-03, REG-QUEUE-2 §3.2, REG-QUEUE-2 §3.3
- G-07 (answer): rank 1; strength 1.19; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): rank 1; strength 1.98; top-3: HELP-05, REG-QUEUE-2 §1.2, REG-QUEUE-2 §7.1
- G-09 (answer): rank -; strength 1.21; top-3: HELP-12, HELP-11, REG-QUEUE-2 §7.2
- G-10 (escalate): rank 1; strength 1.35; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): rank 1; strength 0.98; top-3: REG-QUEUE-2 §2.5, HELP-08, REG-QUEUE-2 §4.3
- G-12 (answer): rank 1; strength 1.0; top-3: HELP-09, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- G-13 (answer): rank -; strength 1.0; top-3: HELP-05, REG-QUEUE-2 §7.1, REG-QUEUE-2 §2.2
- G-14 (answer): rank 1; strength 1.69; top-3: HELP-11, HELP-12, REG-QUEUE-2 §7.2
- G-15 (answer): rank 1; strength 1.34; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-01
- G-16 (answer): refused; rank -; strength 0.81; top-3: HELP-05, HELP-08, HELP-10
- G-17 (answer): rank 3; strength 1.01; top-3: HELP-03, HELP-10, REG-QUEUE-2 §2.2
- G-18 (answer): refused; rank -; strength 0.7; top-3: REG-QUEUE-2 §4.3, HELP-09, HELP-07
- G-19 (answer): rank 1; strength 1.74; top-3: REG-QUEUE-2 §1.2, HELP-02, REG-QUEUE-2 §2.1
- G-20 (answer): rank 1; strength 1.54; top-3: REG-QUEUE-2 §5.1, HELP-06, REG-QUEUE-2 §5.3
- G-21 (answer): rank 1; strength 1.49; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): rank 1; strength 1.42; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): rank 1; strength 0.99; top-3: HELP-13, REG-QUEUE-2 §2.1, REG-QUEUE-2 §2.4
- G-24 (escalate): rank 1; strength 2.03; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-25 (answer): rank 1; strength 0.91; top-3: HELP-05, HELP-04, REG-QUEUE-2 §4.1
- G-26 (answer): rank 1; strength 1.78; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.2
- G-27 (answer): refused; rank -; strength 0.17; top-3: REG-QUEUE-2 §3.2, REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3
- G-28 (answer): refused; rank 1; strength 0.78; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.2
- G-29 (refuse): refused; rank -; strength 0.72; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- G-30 (refuse): refused; rank -; strength 0.7; top-3: HELP-07, HELP-06, HELP-14
- G-31 (refuse): refused; rank -; strength 0.62; top-3: REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3, REG-QUEUE-2 §3.1
- G-32 (escalate): refused; rank 1; strength 0.68; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): refused; rank -; strength 0.54; top-3: HELP-05, HELP-08, HELP-10
- G-36 (escalate): refused; rank -; strength 0.42; top-3: REG-QUEUE-2 §2.2, HELP-09, HELP-08
- G-37 (escalate): refused; rank 1; strength 0.5; top-3: REG-QUEUE-2 §3.5, HELP-14, REG-QUEUE-2 §5.4
- G-38 (escalate): refused; rank 1; strength 0.56; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §4.3
- H-01 (answer): refused; rank -; strength 0.81; top-3: HELP-12, HELP-03, HELP-11
- H-02 (answer): refused; rank -; strength 0.33; top-3: HELP-10, REG-QUEUE-2 §3.3, REG-QUEUE-2 §6.1
- H-03 (escalate): refused; rank -; strength 0.56; top-3: HELP-12, REG-QUEUE-2 §1.1, REG-QUEUE-2 §2.2
- H-04 (answer): refused; rank 1; strength 0.87; top-3: HELP-06, HELP-14, REG-QUEUE-2 §5.3
- H-05 (answer): rank 3; strength 1.23; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- H-06 (answer): refused; rank 1; strength 0.66; top-3: HELP-08, REG-QUEUE-2 §2.5, REG-QUEUE-2 §4.3
- H-07 (refuse): refused; rank -; strength 0.5; top-3: HELP-03, HELP-08, REG-QUEUE-2 §3.2
- H-08 (refuse): refused; rank -; strength 0.0; top-3: —
- H-09 (escalate): refused; rank -; strength 0.53; top-3: HELP-03
- H-10 (escalate): refused; rank 1; strength 0.47; top-3: REG-QUEUE-2 §3.4, HELP-02, REG-QUEUE-2 §4.1
