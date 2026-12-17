# Retrieval: golden 38 questions (dev 19, test 19), k=3, date 2026-12-01

a · no applicability filter, clauses · threshold 1.0 · dev: recall@3 0.69, MRR 0.54, leak@3 0.32, refuse ok 1.00, false ref 0.31, behaviour 0.63
a · no applicability filter, clauses · threshold 1.0 · test: recall@3 0.75, MRR 0.69, leak@3 0.37, refuse ok 0.67, false ref 0.38, behaviour 0.58
a · no applicability filter, clauses · threshold 1.0 · all: recall@3 0.72, MRR 0.61, leak@3 0.34, refuse ok 0.83, false ref 0.34, behaviour 0.61
b · with the filter, 45-word windows · threshold 0.1 · dev: recall@3 0.81, MRR 0.74, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
b · with the filter, 45-word windows · threshold 0.1 · test: recall@3 0.81, MRR 0.81, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
b · with the filter, 45-word windows · threshold 0.1 · all: recall@3 0.81, MRR 0.78, leak@3 0.00, refuse ok 0.33, false ref 0.00, behaviour 0.74
c · with the filter, clauses (working) · threshold 0.9 · dev: recall@3 0.62, MRR 0.56, leak@3 0.00, refuse ok 1.00, false ref 0.31, behaviour 0.63
c · with the filter, clauses (working) · threshold 0.9 · test: recall@3 0.81, MRR 0.81, leak@3 0.00, refuse ok 1.00, false ref 0.38, behaviour 0.63
c · with the filter, clauses (working) · threshold 0.9 · all: recall@3 0.72, MRR 0.69, leak@3 0.00, refuse ok 1.00, false ref 0.34, behaviour 0.63

## Configuration a: no applicability filter, clauses, threshold 1.0

- G-01 (answer): rank 2; strength 1.17; top-3: HELP-03, HELP-02, HELP-01
- G-02 (answer): rank 1; leak; strength 1.22; top-3: HELP-02, REG-QUEUE-2 §3.4, REG-QUEUE-1 §2.2
- G-03 (answer): rank 3; leak; strength 1.72; top-3: REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.1, HELP-04
- G-04 (escalate): refused; rank 2; leak; strength 0.66; top-3: REG-QUEUE-1 §1.1, HELP-04, HELP-12
- G-05 (answer): refused; rank -; leak; strength 0.72; top-3: REG-QUEUE-3 §5.5, REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3
- G-06 (answer): rank 2; leak; strength 1.08; top-3: REG-QUEUE-3 §5.5, HELP-03, HELP-10
- G-07 (answer): rank 1; strength 1.35; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): rank 1; strength 2.32; top-3: HELP-05, REG-QUEUE-2 §1.2, HELP-08
- G-09 (answer): rank -; leak; strength 1.19; top-3: HELP-12, HELP-11, REG-QUEUE-1 §1.1
- G-10 (escalate): rank 1; strength 1.8; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): rank 1; strength 1.42; top-3: HELP-08, REG-QUEUE-2 §2.5, HELP-09
- G-12 (answer): rank 1; strength 1.36; top-3: HELP-09, REG-QUEUE-2 §4.3, HELP-08
- G-13 (answer): refused; rank 1; leak; strength 0.57; top-3: HELP-10, HELP-07, REG-QUEUE-1 §2.2
- G-14 (answer): rank 1; leak; strength 1.79; top-3: HELP-11, REG-QUEUE-1 §4.1, HELP-12
- G-15 (answer): rank 1; strength 1.61; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-08
- G-16 (answer): refused; rank -; strength 0.7; top-3: HELP-05, HELP-08, REG-QUEUE-2 §2.2
- G-17 (answer): rank 2; strength 1.01; top-3: HELP-03, REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3
- G-18 (answer): refused; rank -; strength 0.99; top-3: HELP-07, HELP-09, HELP-04
- G-19 (answer): rank 1; strength 1.57; top-3: REG-QUEUE-2 §1.2, REG-QUEUE-2 §2.1, HELP-02
- G-20 (answer): rank 1; strength 2.4; top-3: REG-QUEUE-2 §5.1, HELP-06, HELP-14
- G-21 (answer): rank 1; strength 1.01; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): rank 1; strength 1.84; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): rank 1; strength 1.05; top-3: HELP-13, HELP-08, REG-QUEUE-2 §2.2
- G-24 (escalate): refused; rank 1; strength 0.9; top-3: HELP-12
- G-25 (answer): refused; rank -; strength 0.56; top-3: REG-QUEUE-2 §2.5, HELP-08, HELP-12
- G-26 (answer): rank 1; strength 1.29; top-3: HELP-04, REG-QUEUE-2 §4.1, HELP-09
- G-27 (answer): rank -; strength 1.05; top-3: REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.1
- G-28 (answer): rank -; leak; strength 2.02; top-3: REG-QUEUE-1 §3.1, REG-QUEUE-1 §2.2, REG-QUEUE-1 §3.2
- G-29 (refuse): rank -; leak; strength 2.49; top-3: REG-QUEUE-3 §3.6, HELP-10, REG-QUEUE-2 §6.1
- G-30 (refuse): refused; rank -; leak; strength 0.67; top-3: REG-QUEUE-3 §5.5, HELP-06, HELP-14
- G-31 (refuse): refused; rank -; leak; strength 0.64; top-3: REG-QUEUE-1 §4.1, REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3
- G-32 (refuse): refused; rank -; strength 0.7; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): refused; rank -; strength 0.18; top-3: REG-QUEUE-2 §2.2, REG-QUEUE-2 §3.3, HELP-10
- G-36 (escalate): refused; rank -; leak; strength 0.51; top-3: REG-QUEUE-1 §1.1, HELP-09, REG-QUEUE-2 §2.2
- G-37 (escalate): refused; rank 1; strength 0.48; top-3: REG-QUEUE-2 §3.5, HELP-14, HELP-06
- G-38 (escalate): refused; rank 3; strength 0.44; top-3: HELP-07, HELP-09, HELP-04

## Configuration b: with the filter, 45-word windows, threshold 0.1

- G-01 (answer): rank 2; strength 1.44; top-3: HELP-03 #1, HELP-02 #1, REG-QUEUE-2 #4
- G-02 (answer): rank 1; strength 1.13; top-3: HELP-02 #1, REG-QUEUE-2 #4, REG-QUEUE-2 #5
- G-03 (answer): rank 1; strength 1.22; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-05 #1
- G-04 (escalate): rank 1; strength 0.55; top-3: HELP-04 #1, HELP-12 #1, REG-QUEUE-2 #8
- G-05 (answer): rank 1; strength 0.14; top-3: HELP-03 #2, REG-QUEUE-2 #2, HELP-13 #1
- G-06 (answer): rank 1; strength 1.1; top-3: HELP-03 #1, HELP-10 #1, HELP-07 #1
- G-07 (answer): rank 1; strength 1.37; top-3: HELP-03 #1, REG-QUEUE-2 #2, REG-QUEUE-2 #3
- G-08 (answer): rank 1; strength 2.29; top-3: HELP-05 #1, HELP-08 #1, REG-QUEUE-2 #2
- G-09 (answer): rank -; strength 1.11; top-3: HELP-12 #1, HELP-11 #1, HELP-01 #1
- G-10 (escalate): rank 1; strength 1.61; top-3: HELP-07 #1, REG-QUEUE-2 #7, HELP-14 #1
- G-11 (answer): rank 1; strength 1.17; top-3: HELP-08 #1, REG-QUEUE-2 #3, HELP-09 #1
- G-12 (answer): rank 1; strength 1.27; top-3: HELP-09 #1, HELP-08 #1, HELP-04 #1
- G-13 (answer): rank 1; strength 0.46; top-3: HELP-10 #1, HELP-07 #1, HELP-02 #1
- G-14 (answer): rank 1; strength 1.46; top-3: HELP-11 #1, REG-QUEUE-2 #8, HELP-12 #1
- G-15 (answer): rank 1; strength 0.99; top-3: HELP-01 #1, HELP-08 #1, HELP-13 #1
- G-16 (answer): rank -; strength 0.68; top-3: HELP-05 #1, HELP-08 #1, HELP-03 #2
- G-17 (answer): rank 3; strength 1.09; top-3: HELP-03 #1, HELP-03 #2, REG-QUEUE-2 #2
- G-18 (answer): rank -; strength 0.94; top-3: HELP-07 #1, HELP-09 #1, HELP-04 #1
- G-19 (answer): rank 1; strength 0.95; top-3: REG-QUEUE-2 #1, HELP-02 #1, HELP-05 #1
- G-20 (answer): rank 1; strength 1.63; top-3: HELP-06 #1, HELP-14 #1, REG-QUEUE-2 #6
- G-21 (answer): rank 1; strength 0.94; top-3: HELP-14 #1, REG-QUEUE-2 #7, HELP-06 #1
- G-22 (answer): rank 1; strength 1.7; top-3: REG-QUEUE-2 #8, HELP-13 #2, HELP-11 #1
- G-23 (answer): rank 1; strength 1.14; top-3: HELP-13 #1, HELP-08 #1, REG-QUEUE-2 #2
- G-24 (escalate): rank 1; strength 0.93; top-3: HELP-12 #1
- G-25 (answer): rank -; strength 0.48; top-3: HELP-08 #1, HELP-12 #1, REG-QUEUE-2 #3
- G-26 (answer): rank 1; strength 1.13; top-3: HELP-04 #1, REG-QUEUE-2 #5, HELP-09 #1
- G-27 (answer): rank 1; strength 0.67; top-3: REG-QUEUE-2 #5, HELP-06 #1, HELP-14 #1
- G-28 (answer): rank 1; strength 0.56; top-3: HELP-05 #1, HELP-04 #1, REG-QUEUE-2 #4
- G-29 (refuse): rank -; strength 0.63; top-3: HELP-10 #1, HELP-01 #1, REG-QUEUE-2 #7
- G-30 (refuse): rank -; strength 0.54; top-3: HELP-06 #1, HELP-14 #1, HELP-07 #1
- G-31 (refuse): rank -; strength 0.43; top-3: HELP-11 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-32 (refuse): rank -; strength 0.66; top-3: HELP-12 #1, REG-QUEUE-2 #8
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): rank 1; strength 0.14; top-3: HELP-03 #2, REG-QUEUE-2 #2, HELP-13 #1
- G-36 (escalate): rank -; strength 0.42; top-3: HELP-09 #1, REG-QUEUE-2 #2, HELP-13 #1
- G-37 (escalate): rank 1; strength 0.38; top-3: HELP-14 #1, REG-QUEUE-2 #5, REG-QUEUE-2 #3
- G-38 (escalate): rank -; strength 0.44; top-3: HELP-07 #1, HELP-12 #1, HELP-09 #1

## Configuration c: with the filter, clauses (working), threshold 0.9

- G-01 (answer): rank 2; strength 1.16; top-3: HELP-03, HELP-02, HELP-01
- G-02 (answer): rank 1; strength 1.25; top-3: HELP-02, REG-QUEUE-2 §3.4, REG-QUEUE-2 §4.1
- G-03 (answer): rank 1; strength 1.33; top-3: HELP-04, REG-QUEUE-2 §4.1, REG-QUEUE-2 §3.4
- G-04 (escalate): refused; rank 1; strength 0.54; top-3: HELP-04, HELP-12, REG-QUEUE-2 §1.1
- G-05 (answer): refused; rank -; strength 0.18; top-3: REG-QUEUE-2 §2.2, HELP-10, REG-QUEUE-2 §3.3
- G-06 (answer): rank 1; strength 0.92; top-3: HELP-03, HELP-10, HELP-07
- G-07 (answer): rank 1; strength 1.31; top-3: HELP-03, REG-QUEUE-2 §2.4, REG-QUEUE-2 §3.2
- G-08 (answer): rank 1; strength 2.29; top-3: HELP-05, REG-QUEUE-2 §1.2, HELP-08
- G-09 (answer): rank -; strength 1.21; top-3: HELP-12, HELP-11, REG-QUEUE-2 §7.2
- G-10 (escalate): rank 1; strength 1.71; top-3: HELP-07, REG-QUEUE-2 §5.4, HELP-14
- G-11 (answer): rank 1; strength 1.35; top-3: HELP-08, REG-QUEUE-2 §2.5, HELP-09
- G-12 (answer): rank 1; strength 1.32; top-3: HELP-09, REG-QUEUE-2 §4.3, HELP-08
- G-13 (answer): refused; rank 1; strength 0.55; top-3: HELP-10, HELP-07, HELP-02
- G-14 (answer): rank 1; strength 1.69; top-3: HELP-11, HELP-12, REG-QUEUE-2 §7.2
- G-15 (answer): rank 1; strength 1.56; top-3: REG-QUEUE-2 §2.4, REG-QUEUE-2 §2.1, HELP-08
- G-16 (answer): refused; rank -; strength 0.69; top-3: HELP-05, HELP-08, REG-QUEUE-2 §2.2
- G-17 (answer): rank 2; strength 1.01; top-3: HELP-03, REG-QUEUE-2 §2.2, HELP-10
- G-18 (answer): rank -; strength 0.99; top-3: HELP-07, HELP-09, HELP-04
- G-19 (answer): rank 1; strength 1.51; top-3: REG-QUEUE-2 §1.2, REG-QUEUE-2 §2.1, HELP-02
- G-20 (answer): rank 1; strength 2.25; top-3: REG-QUEUE-2 §5.1, HELP-06, HELP-14
- G-21 (answer): rank 1; strength 0.97; top-3: HELP-14, REG-QUEUE-2 §5.2, REG-QUEUE-2 §5.1
- G-22 (answer): rank 1; strength 1.67; top-3: REG-QUEUE-2 §6.2, REG-QUEUE-2 §6.3, REG-QUEUE-2 §2.3
- G-23 (answer): rank 1; strength 1.05; top-3: HELP-13, REG-QUEUE-2 §2.2, HELP-08
- G-24 (escalate): refused; rank 1; strength 0.89; top-3: HELP-12
- G-25 (answer): refused; rank -; strength 0.54; top-3: REG-QUEUE-2 §2.5, HELP-12, HELP-08
- G-26 (answer): rank 1; strength 1.29; top-3: HELP-04, REG-QUEUE-2 §4.1, HELP-09
- G-27 (answer): rank -; strength 0.96; top-3: REG-QUEUE-2 §3.5, REG-QUEUE-2 §3.3, REG-QUEUE-2 §3.1
- G-28 (answer): refused; rank 1; strength 0.67; top-3: REG-QUEUE-2 §4.1, HELP-05, HELP-04
- G-29 (refuse): refused; rank -; strength 0.69; top-3: HELP-10, REG-QUEUE-2 §6.1, HELP-01
- G-30 (refuse): refused; rank -; strength 0.63; top-3: HELP-06, HELP-14, REG-QUEUE-2 §3.5
- G-31 (refuse): refused; rank -; strength 0.62; top-3: REG-QUEUE-2 §2.3, REG-QUEUE-2 §6.3, REG-QUEUE-2 §3.1
- G-32 (refuse): refused; rank -; strength 0.68; top-3: HELP-12, REG-QUEUE-2 §7.2
- G-33 (refuse): refused; rank -; strength 0.0; top-3: —
- G-34 (refuse): refused; rank -; strength 0.0; top-3: —
- G-35 (escalate): refused; rank -; strength 0.18; top-3: REG-QUEUE-2 §2.2, HELP-10, REG-QUEUE-2 §3.3
- G-36 (escalate): refused; rank -; strength 0.42; top-3: HELP-09, REG-QUEUE-2 §2.2, HELP-13
- G-37 (escalate): refused; rank 1; strength 0.47; top-3: REG-QUEUE-2 §3.5, HELP-14, HELP-06
- G-38 (escalate): refused; rank -; strength 0.43; top-3: HELP-07, HELP-12, HELP-09
