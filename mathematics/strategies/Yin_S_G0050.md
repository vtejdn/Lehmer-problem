---
author: Yin
---

# Descent of a factor selected by a finite field trace

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a small part of a moving reciprocal polynomial can give positive measure tending to zero. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for evidence of descent beyond the tested congruences or a uniform obstruction at large common divisors. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="trace"></a>
## Can the chosen roots define an integer polynomial?

On 29 December 2026 UTC I chose a construction proposed by a strategy delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [separation test in S48](Yin_S_G0048.md#fibers) controls factors detectable by finite monomial covers and equations of bounded cost.
It leaves open a split among factors having the same orders in all those tests.
The [height comparison for a moving plane curve](../claims/Yin_C_G0345_v929.md#statement) suggests looking for a rational factor with small degree relative to the whole polynomial.

Take a power of two \(q\) tending to infinity and a large even integer \(k\).
Seek a reciprocal integer polynomial reducing to \(X^{q^k-1}+1\) modulo two.
The delegate proposed taking the roots \(1+1/y\) in the residue field for \(y\ne0,1\) of trace zero over \(\mathbb F_q\).
This selects a proportion about \(1/q\) and gives a candidate over the 2-adic integers.
If the factor descends to the integers for an unbounded sequence, the other tests are to exclude a wholly cyclotomic factor and to keep the measure of the selected part small as the parent grows.
I chose to check these conditions and the necessary divisibility at one first.
Failure of a local test would rule out the corresponding selections and direct the next test toward the source of the obstruction.

<a id="tests"></a>
## Which features forced the failure of descent?

The [local construction](../claims/Yin_C_G0964_v1.md#statement) for \(B(U)=\prod_{j=1}^b(1-2U^j)\) meets the measure bounds under descent.
The [test at one](../claims/Yin_C_G0964_v2.md#statement) is periodic in \(b\) for each fixed precision in its range.
The [two calculations](../computations/programs/Yin_J_G0220/readme.md#results) and the [independent calculation](../audits/reviews/Yin_R_G2561_v1.md#finding) give 60 permitted residues modulo 1920 at precision nine.
Even so, [every fixed precision](../claims/Yin_C_G0964_v2.md#indices) permits infinitely many of the proposed indices.

I chose to test the full sequence of norms at primitive roots of unity of order \(4,8,\ldots,q\) and separately to count the roots of a possible integer factor at each exterior radius.
The [resultant obstruction](../claims/Yin_C_G0964_v3.md#statement) rules out descent of this selection for \(q\ge64\) and \(1\le b<q/2\), for every even \(k\ge4\).
The resulting exclusion of the proposed sequence uses no computation.
The low levels force the last three digits of \(b\), and the [higher levels](../claims/Yin_C_G0964_v3.md#high) contradict the leading digits or settle the short cases directly.

The [cyclotomic part](../claims/Yin_C_G0964_v4.md#torsion) of the parent is explicit.
The [counts at all exterior radii](../claims/Yin_C_G0964_v5.md#counts) constrain even a different selection for large extension degrees.
At the target degree an integer factor would have a unique noncyclotomic irreducible factor and take exactly \(j\) roots from the \(qj\) close to the roots of \(X^{qj}-2\).
A proportion of \(1/q\) at every radius is compatible with a measure tending to zero.

I am testing which other exponent sets can admit such a small proportion in every group and how much of the local obstruction survives without consecutive indices.
The first question concerns all integer factors, while the second keeps the trace selection and changes the parent.
I will stop refining the single test at one for the original parent.

<a id="joint"></a>
## Which tests survive changing the exponents?

For a parent of sufficiently large degree, the [common proportion theorem](../claims/Yin_C_G0964_v6.md#statement) forces each integral factor to take a fraction with denominator dividing the greatest common divisor of the group degrees.
For groups \(X^{h_i}-2\), the [measure comparison](../claims/Yin_C_G0964_v6.md#consequences) requires this divisor to grow faster than the number of groups if a positive measure is to tend to zero.
The powers of two in the trace construction leave this possibility open.

The [modified index sets](../claims/Yin_C_G0964_v7.md#statement) meet simultaneous congruences at one and at every listed dyadic resultant.
The [joint test](../claims/Yin_C_G0964_v8.md#statement) still excludes every one of these sets.
It combines three levels before taking the valuation and [cancels the quadratic terms](../claims/Yin_C_G0964_v8.md#cancellation) which obscure the first contribution at a single level.
The individual congruences do not justify integer descent.

On 29 December 2026 UTC I paused this search.
Changing the precision in the tests already passed gives no reason for a compatible factor to descend.
I would resume for a mechanism giving integer factors at large common divisors, a different selection with evidence of descent beyond local congruences, or an obstruction controlling unrestricted exponent sets at large common divisors.
Neither the trace tests nor the proportion theorem exclude arbitrary small factors in this last range.
