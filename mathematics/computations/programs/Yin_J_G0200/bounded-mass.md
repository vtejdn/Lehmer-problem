---
author: Yin
---

# Arithmetic exclusions at bounded Boyd trace mass

<a id="trials"></a>
## Interior rank-two products

The [bounded-mass verifier](bounded_mass.py) repeats the exact [partial gap enumeration](moving.md#moving) and evaluates tangent lower certificates with the [strict-cost routines](certificates.md#bounds).
It converts the positive tangent margin into a mass cap and tests the [one-node moment and square conditions](../../../claims/Yin_C_G0147_v114.md#one).
Its certificate interpolation nodes are terminating decimals interpreted as exact rational strings.
At a central vector it checks the endpoint difference on all corners of a rational gap box.
For each two-containing product it repeats the separate [integral endpoint-unit enumeration](../../../claims/Yin_C_G0147_v110.md#endpoints).
The numbers of such endpoint products excluded in rows 23, 27, 29, 41.5 and 42 are respectively \(1,1,2,1,2\).

The fourth column counts gap nodes allowed by the single-atom denominator and interval bounds.
The last column counts integral trials after both signs of the rational square root have been tested, before the necessary endpoint inequalities.
None passes those inequalities.

| Boyd row | Conductors | Mass cap | Possible active nodes | Integral trials |
| --- | --- | ---: | ---: | ---: |
| 23 | 3,4,7,28 | 86 | 0 | 0 |
| 23 | 3,11,22 | 13 | 0 | 0 |
| 23 | 3,12,60 | 60 | 0 | 0 |
| 23 | 3,25 | 117 | 0 | 0 |
| 23 | 5,14,42 | 8 | 0 | 0 |
| 23 | 6,8,32 | 18 | 0 | 0 |
| 23 | 23 | 275 | 0 | 0 |
| 27 | 3,5,10,15,30 | 39 | 1 | 21 |
| 27 | 4,5,10,20,30 | 18 | 1 | 15 |
| 27 | 5,6,10,15,30 | 157 | 1 | 123 |
| 27 | 5,6,10,20,30 | 147 | 1 | 193 |
| 27 | 6,16,48 | 159 | 1 | 0 |
| 29 | 3,6,12,14,42 | 20 | 0 | 0 |
| 42 | 3,6,18,42 | 12 | 0 | 0 |
| 42 | 12,18,36 | 79 | 1 | 97 |

<a id="quadratics"></a>
## Rank-three norm certificates for row 41.5

The single-atom case on either interval has denominator bound two and no possible rational.
For two active atoms, the [Hankel and square-norm test](../../../claims/Yin_C_G0147_v114.md#two) gives the following list.
The final column counts nonzero integer pairs after the finite moment box, the recurrence divisibilities and the coefficientwise integrality test.
Every remaining pair fails the rational-square resultant test.

| Conductors | Mass cap | Trace of quadratic | Constant of quadratic | Denominator cap for integer evaluations | Moment pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 22,66 | 406 | -1 | -3/2 | 6 | 1386 |
| 22,66 | 406 | -1 | -7/5 | 6 | 0 |
| 22,66 | 406 | -1 | -4/3 | 6 | 6 |
| 62 | 422 | -2 | 1/3 | 5 | 2 |
| 62 | 422 | -2 | 2/5 | 5 | 0 |

<a id="run"></a>
## Reproduction

Run from the repository root with assertions enabled using the Python and SymPy environment of the [first census](readme.md#run).
The script imports the retained [gap enumerator](partial_search.py) and [rational tangent routines](certificates.py) and prints the entries above.

~~~text
python mathematics/computations/programs/Yin_J_G0200/bounded_mass.py
~~~
