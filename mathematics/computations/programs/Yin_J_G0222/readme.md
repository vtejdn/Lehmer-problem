---
author: Yin
---

# Four punctures determined by the golden ratio

<a id="statement"></a>
## Question and scope

I ran these tests for Sheng Yin on 29 December 2026 UTC for [S52](../../../strategies/Yin_S_G0052.md#golden) in [G0002](../../../tasks/Yin_T_G0002_v1.md#contract).
Can a nonzero odd meromorphic map of the disk into the sphere punctured at \(\pm(1+\sqrt5)/2,\pm(\sqrt5-1)/2\) with integral Taylor coefficients and order \(b\) at zero differ from both signs of \(t^b/(1+t^{2b})\)?
The [proof of the reduction](../../../claims/Yin_C_G0965_v17.md#statement) explains how the finite tests cover arbitrary orders.
The tests involve both generators of the exponents and the possible first difference from the model with one generator.

## Files

| File | Role |
| --- | --- |
| [branch.py](branch.py) | Computes a real odd contraction from six omitted lifts and encloses its series on the model. |
| [main.py](main.py) | Tests scalar and matrix inequalities, bounds the effect of the model at high indices and checks the tail estimate. |

<a id="run"></a>
## Reproduction

From the repository root I used Python 3.14.3, python-flint 0.9.0 with FLINT 3.6.0 and the standard library.
The following command uses the existing local environment.

~~~text
.venv/Scripts/python -B -u mathematics/computations/programs/Yin_J_G0222/main.py
~~~

There are no input data files, saved outputs or random choices.
The files use FLINT real and complex ball arithmetic at 512 bits and exact integer operations.
The proof relies on the enclosing operations of the library, including the gamma function, logarithms, power series arithmetic and reversion.
See the [real ball interface](https://python-flint.readthedocs.io/en/latest/arb.html) and the [complex polynomial and series operations](https://flintlib.org/doc/acb_poly.html).
I did not verify the library implementation.

The starting series use 900 terms with geometric tail bounds, followed by the [differential equations and lifts](../../../claims/Yin_C_G0965_v17.md#series).
The program keeps 8625 odd coefficients of the composition with the model and 80 odd coefficients of the original germ.
The [Schur and matrix tests](../../../claims/Yin_C_G0965_v17.md#tests) retain all integers in each enclosing interval.
A tested constant outside the closed unit interval or a negative earlier pivot eliminates a row.
The program stops with an error on an undecided strict denominator or pivot.
The output below requires all the checks to succeed.

<a id="results"></a>
## Results and limits

~~~text
Covering radius below 2043/1000
Derivative two eliminated at 2
Large numerator: 17 prefixes, last index 10
Initial six integers: [[1, 1, 0, 0, 0, 0]]
Large denominator eliminated at 3
Denominator 3 numerator and last index: [(1, 7), (2, 7), (4, 10), (5, 11), (7, 14), (8, 16), (10, 20), (11, 22), (13, 26)]
Denominator 5 numerator and last index: [(1, 7), (2, 9), (3, 11), (4, 13), (6, 15), (7, 17), (8, 18), (9, 19), (11, 22), (12, 24), (13, 26)]
Ordinary prefixes: 78 23 68
Model block bound below 3/100 from 65 with tail from 8600
Later departure eliminated at 24
~~~

All indices of scalar tests count from zero after removing the initial monomial and using the squared variable.
For the [two-generator test](../../../claims/Yin_C_G0965_v17.md#two), the large numerator case starts at 14 and the large denominator case at 7.
Each pair listed on a denominator line gives the numerator and the index at which no prefix remains.
The 23 remaining ordinary prefixes of length 78 have at least 68 initial entries agreeing with the model.
The [late test](../../../claims/Yin_C_G0965_v17.md#late) only needs 65.
The degree 24 in its final step refers to a matrix of size 25 for each sign, including a uniform allowance for the model coefficients from the second block.

The computation tests necessary conditions on disk maps.
It makes no direct estimate of the Mahler measures of polynomials.

<a id="even"></a>
## Supplement for even denominators

Later on 29 December 2026 UTC I tested the remaining reduced denominators for the [question without a parity assumption](../../../claims/Yin_C_G0965_v18.md#maps).
A surviving pair would require a new test before removing that assumption.
The earlier command, files and results on the odd case are unchanged.
The SHA-256 of the README as reviewed for the odd case is `3A344AB352DC0642AF2C96A1DFD435D3D74A03AEAFB3FAF62CF2936A52F1FC0D`, using LF and ending at the preceding paragraph with one newline.

With the same interpreter and packages I ran [even.py](even.py) from the repository root.

~~~text
.venv/Scripts/python -B mathematics/computations/programs/Yin_J_G0222/even.py
~~~

The supplement imports the two files above without using output from their earlier run.
It needs only the first 80 odd coefficients of the composition to recover 80 coefficients of the germ after removing the initial variable and passing to the squared variable.
It tests \(q=2,4,6\) for \(1\le p\le13\) coprime to \(q\), through index 39 or elimination of every row.
It uses the same initial conditions, ball precision, scalar recursion and support test.
The output lists the numerator and last index for each pair.

~~~text
Denominator 2 numerator and last index: [(1, 10), (3, 8), (5, 10), (7, 14), (9, 18), (11, 22), (13, 26)]
Denominator 4 numerator and last index: [(1, 7), (3, 10), (5, 13), (7, 15), (9, 18), (11, 22), (13, 26)]
Denominator 6 numerator and last index: [(1, 8), (5, 16), (7, 18), (11, 23), (13, 26)]
~~~

These are the 19 extra scalar exclusions used with the other bounds above.
The computation does not compare the original polynomial quotient with a disk map.
