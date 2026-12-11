---
author: Yin
---

# Complete one-direction integral interlacers for the 45 Boyd Salem traces

<a id="census"></a>
## Exact endpoint and conductor census

For [the Lehmer Task](../../../tasks/Yin_T_G0001_v1.md#contract), the [enumerator](search.py) gives all 181 monic integral complements of one removed trace direction for the 45 [fixed trace inputs and positive-root orientation](../Yin_J_G0164/readme.md#inputs).
It reconstructs the trace polynomials and compares real roots using the [existing exact input routines](../Yin_J_G0164/search.py).
It enumerates primitive torsion-trace polynomials by the totient bound and covers the strict gaps once each by disjoint sets of roots.
Rational isolating intervals are refined until disjoint whenever the initial ones overlap.
The listed decimal values serve only in the inherited rational input-orientation check.
The [endpoint criterion](../../../claims/Yin_C_G0147_v108.md#criterion) gives every integer content and norm from the recorded two ratios.

There are 72 complements on 22 rows with a strict negative-constant seed and 32 on 15 rows with a strict negative unit seed.
A simple root at the negative endpoint gives a seed after division by \(z+1\) for 69 complements on 24 rows, including 39 complements on 19 rows with unit norm.
Taking the union across both endpoint cases gives 74 complements on 24 rows and 50 complements on 21 rows, respectively.
Counts in different endpoint columns can overlap for different contents of the same complement.

| Boyd row | All complements | Strict | Strict unit | Negative endpoint equality | Endpoint equality unit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 10 | 9 | 3 | 9 | 6 |
| 2 | 10 | 1 | 1 | 1 | 1 |
| 3 | 5 | 2 | 0 | 2 | 0 |
| 4 | 3 | 3 | 0 | 3 | 1 |
| 5 | 11 | 7 | 2 | 7 | 4 |
| 6 | 10 | 1 | 1 | 1 | 1 |
| 7 | 6 | 5 | 5 | 4 | 1 |
| 8 | 4 | 2 | 2 | 1 | 0 |
| 9 | 4 | 1 | 0 | 1 | 1 |
| 10 | 9 | 2 | 1 | 2 | 1 |
| 11 | 1 | 1 | 0 | 1 | 1 |
| 12 | 6 | 5 | 2 | 3 | 0 |
| 13 | 4 | 1 | 0 | 1 | 0 |
| 14 | 3 | 2 | 1 | 1 | 1 |
| 15 | 3 | 2 | 0 | 2 | 1 |
| 16 | 9 | 1 | 1 | 1 | 1 |
| 17 | 1 | 0 | 0 | 0 | 0 |
| 18 | 2 | 0 | 0 | 0 | 0 |
| 19 | 12 | 8 | 3 | 8 | 6 |
| 20 | 2 | 0 | 0 | 0 | 0 |
| 21 | 11 | 3 | 1 | 3 | 1 |
| 21.5 | 1 | 0 | 0 | 0 | 0 |
| 22 | 7 | 6 | 5 | 6 | 4 |
| 23 | 0 | 0 | 0 | 0 | 0 |
| 24 | 2 | 0 | 0 | 0 | 0 |
| 25 | 4 | 1 | 0 | 1 | 0 |
| 26 | 1 | 0 | 0 | 0 | 0 |
| 27 | 3 | 0 | 0 | 0 | 0 |
| 28 | 0 | 0 | 0 | 0 | 0 |
| 29 | 0 | 0 | 0 | 0 | 0 |
| 30 | 1 | 0 | 0 | 0 | 0 |
| 31 | 0 | 0 | 0 | 0 | 0 |
| 32 | 0 | 0 | 0 | 0 | 0 |
| 33 | 1 | 0 | 0 | 0 | 0 |
| 34 | 1 | 0 | 0 | 0 | 0 |
| 35 | 2 | 0 | 0 | 0 | 0 |
| 36 | 2 | 0 | 0 | 0 | 0 |
| 37 | 3 | 0 | 0 | 1 | 1 |
| 38 | 13 | 8 | 3 | 8 | 5 |
| 39 | 8 | 1 | 1 | 1 | 1 |
| 39.5 | 0 | 0 | 0 | 0 | 0 |
| 40 | 3 | 0 | 0 | 0 | 0 |
| 41 | 2 | 0 | 0 | 1 | 1 |
| 41.5 | 0 | 0 | 0 | 0 | 0 |
| 42 | 1 | 0 | 0 | 0 | 0 |
| total | 181 | 72 | 32 | 69 | 39 |

<a id="ratios"></a>
## Every primitive complement and its signed endpoint ratios

Each entry gives the conductor list followed by `→` and the exact pair `F(2)/B(2), F(-2)/B(-2)`.
Conductor 1 denotes the trace polynomial \(y-2\).
The fixed trace input \(B\) and the product \(F\) are monic.
An endpoint ratio of zero at \(2\) includes the resulting complement in the interlacing census but precludes a negative-constant seed.
The [complete existence and unit lists](../../../claims/Yin_C_G0147_v108.md#census) apply the integer conditions to these data.

| Boyd row | Conductors and signed ratios |
| --- | --- |
| 1 | (1,3,5 → 0, -4) · (3,5,6 → -15, -3) · (5,8 → -10, -2) · (5,10 → -5, -5) · (3,7 → -21, -1) · (3,9 → -9, -1) · (3,4,12 → -6, -2) · (16 → -2, -2) · (3,18 → -3, -3) · (30 → -1, -1) |
| 2 | (1,3,4,5,6,10 → 0, -120) · (5,6,10,18 → -5, -45) · (1,4,13 → 0, -8) · (4,14,16 → -4, -28) · (3,4,6,22 → -6, -66) · (3,6,10,24 → -3, -15) · (4,6,10,30 → -2, -30) · (34 → -1, -17) · (4,6,36 → -2, -6) · (60 → -1, -1) |
| 3 | (1,3,4,7 → 0, -8) · (7,14 → -7, -7) · (3,4,6,18 → -6, -18) · (3,6,24 → -3, -3) · (10,30 → -1, -5) |
| 4 | (9,18 → -3, -3) · (8,16 → -4, -4) · (8,24 → -2, -2) |
| 5 | (1,3,5 → 0, -4) · (3,5,6 → -15, -3) · (1,4,5 → 0, -8) · (4,5,6 → -10, -6) · (5,10 → -5, -5) · (3,9 → -9, -1) · (4,9 → -6, -2) · (3,14 → -3, -7) · (4,14 → -2, -14) · (16 → -2, -2) · (24 → -1, -1) |
| 6 | (1,4,5,8,10 → 0, -80) · (5,6,10,18 → -5, -45) · (9,10,18 → -3, -15) · (1,8,11 → 0, -8) · (4,8,12,14 → -4, -28) · (1,4,13 → 0, -8) · (4,6,28 → -2, -6) · (4,6,10,30 → -2, -30) · (34 → -1, -17) · (48 → -1, -1) |
| 7 | (1,3,5 → 0, -4/5) · (5,10 → -5, -1) · (3,4,8 → -12, -4/5) · (3,6,8 → -6, -6/5) · (4,18 → -2, -6/5) · (6,18 → -1, -9/5) |
| 8 | (1,5,7,14 → 0, -28/11) · (1,3,5,9,10 → 0, -20/11) · (5,6,10,30 → -5, -15/11) · (38 → -1, -19/11) |
| 9 | (1,3,5,8,16 → 0, -16) · (1,3,17 → 0, -4) · (8,40 → -2, -2) · (50 → -1, -5) |
| 10 | (5,10,14 → -5, -35/3) · (1,3,8,9 → 0, -8/3) · (6,9,18 → -3, -3) · (1,4,11 → 0, -8/3) · (4,8,10,12 → -4, -20/3) · (4,10,20 → -2, -10/3) · (4,26 → -2, -26/3) · (4,28 → -2, -2/3) · (6,10,30 → -1, -5) |
| 11 | (16,48 → -2, -2) |
| 12 | (3,4,6,10 → -6, -30/7) · (5,6,10 → -5, -15/7) · (1,4,7 → 0, -8/7) · (4,16 → -4, -4/7) · (4,6,18 → -2, -18/7) · (22 → -1, -11/7) |
| 13 | (1,3,4,7,8 → 0, -16) · (3,6,9,18 → -9/5, -9) · (3,5,6,15 → -3, -3) · (3,6,8,24 → -6/5, -6) |
| 14 | (1,5,7,9 → 0, -2) · (4,8,12,24 → -2, -2) · (54 → -1/2, -3/2) |
| 15 | (8,16 → -4, -4) · (8,24 → -2, -2) · (10,30 → -1, -5) |
| 16 | (1,4,7,14 → 0, -56) · (1,3,4,9,12 → 0, -8) · (9,10,18 → -3, -15) · (1,4,13 → 0, -8) · (4,14,16 → -4, -28) · (4,6,12,24 → -2, -6) · (4,6,10,30 → -2, -30) · (34 → -1, -17) · (40 → -1, -1) |
| 17 | (46 → -1, -23/3) |
| 18 | (1,3,7,8,14 → 0, -56) · (6,14,42 → -1, -21) |
| 19 | (1,3,5 → 0, -4) · (1,4,5 → 0, -8) · (5,8 → -10, -2) · (5,10 → -5, -5) · (1,7 → 0, -4) · (3,9 → -9, -1) · (4,9 → -6, -2) · (3,6,12 → -3, -3) · (4,6,12 → -2, -6) · (16 → -2, -2) · (20 → -1, -1) · (30 → -1, -1) |
| 20 | (1,3,6,7,9,18 → 0, -36) · (1,3,4,8,9,16 → 0, -32) |
| 21 | (1,3,5,10 → 0, -20) · (1,3,6,7 → 0, -12) · (7,14 → -7, -7) · (1,3,4,6,8 → 0, -48) · (4,8,14 → -4, -28) · (1,3,4,9 → 0, -8) · (3,6,10,12 → -3, -15) · (3,6,15 → -3, -3) · (4,6,20 → -2, -6) · (26 → -1, -13) · (36 → -1, -1) |
| 21.5 | (6,14,42 → -1, -21) |
| 22 | (1,3,4 → 0, -8/3) · (3,4,6 → -6, -2) · (3,10 → -3, -5/3) · (4,5 → -10, -2/3) · (4,8 → -4, -4/3) · (4,12 → -2, -2/3) · (18 → -1, -1) |
| 23 | none |
| 24 | (1,3,5,6,8,10 → 0, -120/19) · (1,3,6,7,14 → 0, -84/19) |
| 25 | (3,6,9,18 → -9/5, -9) · (1,3,4,11 → 0, -8) · (3,5,6,15 → -3, -3) · (3,6,8,24 → -6/5, -6) |
| 26 | (1,3,6,7,21 → 0, -12) |
| 27 | (3,5,6,10,15,30 → -5/3, -15) · (4,5,6,10,20,30 → -10/9, -30) · (5,10,50 → -5/9, -25) |
| 28 | none |
| 29 | none |
| 30 | (18,54 → -1, -9) |
| 31 | none |
| 32 | none |
| 33 | (1,4,29 → 0, -8) |
| 34 | (1,4,5,8,10 → 0, -80/41) |
| 35 | (1,3,4,6,12,13 → 0, -24) · (1,3,4,7,21 → 0, -8) |
| 36 | (1,3,7,9,14 → 0, -14) · (46 → -1/2, -23/2) |
| 37 | (1,4,5,7,12 → 0, -8) · (3,4,6,12,20 → -2, -6) · (4,12,36 → -2/3, -2) |
| 38 | (1,3,5 → 0, -4) · (5,10 → -5, -5) · (1,7 → 0, -4) · (1,3,8 → 0, -8) · (8,10 → -2, -10) · (3,9 → -9, -1) · (3,4,12 → -6, -2) · (3,6,12 → -3, -3) · (3,14 → -3, -7) · (16 → -2, -2) · (3,18 → -3, -3) · (20 → -1, -1) · (24 → -1, -1) |
| 39 | (1,4,13 → 0, -8) · (1,3,4,6,16 → 0, -48) · (1,7,16 → 0, -8) · (3,6,10,24 → -3, -15) · (4,6,28 → -2, -6) · (4,6,10,30 → -2, -30) · (34 → -1, -17) · (40 → -1, -1) |
| 39.5 | none |
| 40 | (1,3,4,5,6,8,12 → 0, -48/5) · (1,4,5,8,16 → 0, -32/5) · (6,14,42 → -1, -21/5) |
| 41 | (4,16,48 → -4/3, -4) · (4,20,60 → -2/3, -2) |
| 41.5 | none |
| 42 | (6,12,18,36 → -1, -9) |

<a id="run"></a>
## Reproduction

Run from the repository root using Python 3.10 or later with SymPy and assertions enabled.
The retained run used Python 3.14.3 and SymPy 1.14.0.
The script reads the fixed [Boyd table](../Yin_J_G0164/inputs/boyd.tsv) and writes tab-separated results to standard output.

```text
python mathematics/computations/programs/Yin_J_G0200/search.py
python mathematics/computations/programs/Yin_J_G0200/search.py --details
python mathematics/computations/programs/Yin_J_G0200/search.py --row 1 --details
```

The default run reproduces the count table.
The detailed run also prints the smallest content and then smallest norm witnessing each endpoint class, or a dash when there is none.
Its unit flags test whether any content gives norm one in the indicated class.
Use the signed ratios with the endpoint criterion to recover every pair, including infinite sets of contents.
The [partial interlacing table](moving.md#moving) gives bounds for the minimum moving subspace dimension on each of the same 45 inputs.
The [rational endpoint certificates](certificates.md#bounds) determine every strict projective minimum left open by that table.
The [bounded-mass exclusions](bounded-mass.md#trials) determine the remaining attainable dimensions for integer seeds of either sign, including the [three-dimensional case](bounded-mass.md#quadratics).
The [final distributions](../../../claims/Yin_C_G0147_v114.md#two) give all three costs for the panel.
