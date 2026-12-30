---
author: Yin
---

# Finite tests for the exterior roots using integral Euler exponents

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Decide whether small total expansion can be realized by extracting an integer polynomial from finitely many exterior observations, or exclude such observations by an arithmetic estimate. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with arithmetic control of the long interval after the first large power sums for shrinking lists. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="threshold"></a>
## What the criteria decide

On 28 December 2026 UTC I paused this route in full.
[One finite block](../claims/Yin_C_G0909_v14.md#test) suffices for extraction under quantitative bounds, and a [fixed exterior list](../claims/Yin_C_G0909_v16.md#statement) admits exact realization precisely when the squared distances are summable.
The latter uses [linear rank control](../claims/Yin_C_G0909_v15.md#linear) and [estimates beyond the approximation interval](../claims/Yin_C_G0933_v207.md#statement).
Neither statement supplies the observations at arbitrarily small positive total expansion.
A [necessary lower bound at one cutoff](../claims/Yin_C_G0917_v245.md#threshold) rules out stopping the finite test near the first large power sums.
The remaining question concerns the long intervals after this threshold.
Resume with a way of enforcing the integral exponent conditions there for shrinking lists, or with an obstruction valid across every such interval.
The [count of possible outputs](Yin_S_G0046.md#prediction) is a separate test, since even a sparse family might suffice for existence.

<a id="prefix"></a>
## Can a finite list of observations suffice for existence?

On 28 December 2026 UTC I selected a finite version of the [exterior multiset question](../claims/Yin_C_G0909_v8.md#test) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
For a finite nonempty conjugation-invariant multiset of exterior points \(\Lambda\) put
\[
 \mu=\sum_{\lambda\in\Lambda}\log|\lambda|,\qquad
 r_n=\frac1n\sum_{\lambda\in\Lambda}(\lambda^n-\bar\lambda^{-n}),\qquad
 H_N^2=\sum_{n=1}^N\left|r_n-\sum_{a\mid n}\frac{k_{n/a}}{a}\right|^2
\]
with integral \(k_j\).
A bounded \(H_N\) at all lengths with compatible exponents gives a realization by the [integral germ argument](../claims/Yin_C_G0909_v8.md#arithmetic).
For a single point \(>1\) use the [corrected characterization](../claims/Yin_C_G0909_v9.md#criterion).
There is already a [large initial cost](../claims/Yin_C_G0909_v8.md#scales) with nearest integer exponents.
[Rational examples](../claims/Yin_C_G0909_v8.md#controls) caution against stopping at a fixed initial interval, and [separate eventual congruences](../claims/Yin_C_G0909_v12.md#countermodel) can discard necessary information.

The desired extraction would guarantee an integer polynomial of small positive measure when \(N\) is sufficiently large relative to the recorded cost and the exterior data.
The polynomial could have different roots from the starting real or complex parameters.
For the construction alternative one must also produce qualifying data with \(\mu\) tending to zero.
For an exclusion one needs estimates applying to every possible shrinking realization.
The strategy delegate is testing extraction through finite Hankel matrices.
I assigned the search for qualifying finite examples separately, and asked for a test at the quadratic endpoint of the [rearrangement condition](../claims/Yin_C_G0909_v9.md#criterion).
I will check whether an obstruction to a long accurate prefix can be obtained from the arithmetic of the implied rational approximation, and compare the required scales before extending these tests.
