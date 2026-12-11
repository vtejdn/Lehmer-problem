---
author: Yin
---

# Partial integral interlacers for the Boyd trace inputs

<a id="moving"></a>
## Disjoint gap masks and endpoint costs

The [partial search](partial_search.py) reads the same [45 certified Boyd rows](../Yin_J_G0164/readme.md#inputs) as the [full-cover census](readme.md#census).
For each proposed torsion-trace factor it reuses the exact open gap mask returned by [the full-cover enumerator](search.py).
It retains one conductor tuple per reachable mask and computes the maximum number of occupied gaps both without restriction and with the last gap empty.
It separately checks every full product, the two interior convex certificates, and, at a still relevant rank where all products contain the endpoint at two, every product and every possible endpoint-unit cofactor.
The [interpretation of the bounds](../../../claims/Yin_C_G0147_v110.md#costs) specifies the three minimization problems.
The columns give the trace degree, the two coverage maxima, and the certified cost ranges for either seed sign, negative seed constant, and strict projective scalability, in that order.
A single number is an attained optimum.

| Boyd row | Degree | Maximum | Empty last | Either sign | Negative | Strict scalability |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 5 | 4 | 3 | 1 | 1 | 1 |
| 2 | 9 | 8 | 7 | 1 | 1 | 2 |
| 3 | 7 | 6 | 5 | 1 | 1 | 2 |
| 4 | 7 | 6 | 4 | 1 | 1 | 2-3 |
| 5 | 5 | 4 | 3 | 1 | 1 | 1 |
| 6 | 9 | 8 | 7 | 1 | 1 | 2 |
| 7 | 5 | 4 | 3 | 1 | 1 | 1 |
| 8 | 10 | 9 | 8 | 1 | 1 | 1 |
| 9 | 11 | 10 | 9 | 1 | 1 | 2 |
| 10 | 8 | 7 | 6 | 1 | 1 | 1 |
| 11 | 13 | 12 | 10 | 1 | 1 | 3 |
| 12 | 6 | 5 | 4 | 1 | 1 | 1 |
| 13 | 9 | 8 | 7 | 1 | 1 | 2 |
| 14 | 10 | 9 | 8 | 1 | 1 | 2 |
| 15 | 7 | 6 | 4 | 1 | 1 | 2-3 |
| 16 | 9 | 8 | 7 | 1 | 1 | 2 |
| 17 | 12 | 11 | 9 | 2 | 2 | 2 |
| 18 | 11 | 10 | 9 | 2 | 2 | 2 |
| 19 | 5 | 4 | 3 | 1 | 1 | 1 |
| 20 | 13 | 12 | 11 | 2 | 2 | 2 |
| 21 | 7 | 6 | 5 | 1 | 1 | 2 |
| 21.5 | 11 | 10 | 8 | 2 | 2 | 2 |
| 22 | 4 | 3 | 2 | 1 | 1 | 1 |
| 23 | 13 | 11 | 10 | 2-3 | 2-3 | 2-3 |
| 24 | 10 | 9 | 8 | 2 | 2 | 2 |
| 25 | 9 | 8 | 7 | 1 | 1 | 2 |
| 26 | 13 | 12 | 11 | 2 | 2 | 2 |
| 27 | 15 | 14 | 12 | 2-3 | 2-3 | 2-3 |
| 28 | 15 | 13 | 12 | 3 | 3 | 3 |
| 29 | 15 | 13 | 12 | 2-3 | 2-3 | 2-3 |
| 30 | 13 | 12 | 10 | 3 | 3 | 3 |
| 31 | 22 | 18 | 17 | 5 | 5 | 5 |
| 32 | 15 | 13 | 12 | 3 | 3 | 3 |
| 33 | 17 | 16 | 15 | 2 | 2 | 2 |
| 34 | 9 | 8 | 7 | 1 | 2 | 2 |
| 35 | 13 | 12 | 11 | 2 | 2 | 2 |
| 36 | 12 | 11 | 10 | 2 | 2 | 2 |
| 37 | 10 | 9 | 8 | 1 | 1 | 2 |
| 38 | 5 | 4 | 3 | 1 | 1 | 1 |
| 39 | 9 | 8 | 7 | 1 | 1 | 2 |
| 39.5 | 17 | 14 | 13 | 4 | 4 | 4 |
| 40 | 11 | 10 | 9 | 2 | 2 | 2 |
| 41 | 14 | 13 | 11 | 1 | 1 | 2-3 |
| 41.5 | 18 | 15 | 14 | 3-4 | 3-4 | 3-4 |
| 42 | 13 | 12 | 10 | 2-3 | 2-3 | 2-3 |

<a id="run"></a>
## Reproduction

From the project root, run the commands below with assertions enabled and SymPy installed.
The retained run used Python 3.14.3 and SymPy 1.14.0.
The last two output columns supply one conductor tuple attaining each of the two combinatorial maxima.
The two explicit strict certificates and all root comparisons are verified by exact rational polynomial computations.

~~~text
python mathematics/computations/programs/Yin_J_G0200/partial_search.py
python mathematics/computations/programs/Yin_J_G0200/partial_search.py --row 31
~~~
