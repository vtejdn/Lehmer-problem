---
author: Yin
---

# Finite Gram determinants and real prediction on strict records

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an upper bound on the determinant of shifts on a subsequence of every hypothetical shrinking record sequence. Use the original polynomial or jointly estimate its determinants and the determinants of its prime powers. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test upper bounds at twice the degree through the original coefficients and through the groups obtained by permuting a recurrence block. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="volumes"></a>
## The finite determinant test

2026-12-27T11:34 UTC.
In [S33](Yin_S_G0033.md#arithmetic) a delegate used powers to increase the necessary length of the interval between two signed tails.
The same [arithmetic comparison](../claims/Yin_C_G0933_v178.md#statement) gives a separate route to the original contradiction.
For a shrinking strict record \(P\) of degree \(d\) and positive total logarithmic measure \(\mu\), let
\[
  \gamma_s(P)=d^{-1}\log D_s(P)-2(s/d-1)\mu,
\]
where \(D_s(P)\) is the determinant of the Gram matrix of \(s-d\) consecutive shifts.
Choose an even \(k\sim(2/\mu)^{1/3}\), set \(S=k^2/2,\ N=d(k+S),\ H=Np_S,\ \tau=k\log k\), with \(p_S\) the \(S\)-th prime.
Write \(P_q\) for the minimal polynomial of the \(q\)-th power of a root of \(P\).
The [record reduction](../claims/Yin_C_G0933_v35.md#records) retains degree \(d\).
Then
\[
      \gamma_H(P)\ge(1-o(1))\tau,\qquad
      \gamma_{d+dk/2}(P)+\frac1{2S}\sum_{q\le p_S,\ q\ {\rm prime}}\gamma_N(P_q)
                  \ge(3/2-o(1))\tau.
\]
It would suffice to save a fixed proportion in either bound on a subsequence.
The [terms in a single determinant](../claims/Yin_C_G0933_v178.md#inputs) are logarithms of prediction minima after subtracting \(2\mu\).
An upper construction for them may use real coefficients.
The power comparison must charge the measure of each power and use the same record throughout.
It gives no independent resumption of [the integral cofactor problem](Yin_S_G0022.md#mechanism-and-duality).

<a id="short"></a>
## The cost at twice the degree

2026-12-27T12:59 UTC.
Write \(G=\gamma_{2d}(P)\) and \(q=\log(D_{2d+1}/D_{2d})-2\mu\).
The [comparison of lengths](../claims/Yin_C_G0933_v181.md#linear) yields
\[
  \gamma_{d+dk/2}(P)\ge(1/2-o(1))\tau,\qquad
  G+(512+o(1))q\log k\ge(1-o(1))\tau,\qquad
  G\ge (1/512-o(1))k.
\]
Thus one cannot use a subsequence on which the first of these costs is negligible relative to \(\tau\).
The [comparison with displaced roots](../claims/Yin_C_G0933_v183.md#length) works in both directions up to absolute constants and an additive constant.
The [low frequencies](../claims/Yin_C_G0933_v186.md#statement) through a constant times \(d/G\) retain a lower bound even on removing the multiples of any one integer greater than one.
These are tests for a prospective approximation by integer polynomials.
The [small positive exponents](../claims/Yin_C_G0933_v182.md#records) still detect a large cost after a growing number of the closest distances have been discarded within the stated range.

A real derivative gives a [small perturbation](../claims/Yin_C_G0933_v184.md#derivative).
Scaling and correcting it requires integrality of all the resulting coefficients.
The [successive corrections](../claims/Yin_C_G0933_v189.md#statement) test a specific bound at every occupied exponent.
The bound suffices analytically but precludes any nonzero integral choice on the shrinking inputs.
Defer this choice unless there is a source of joint integer solutions or a new estimate for cancellation beyond the individual bounds.
The [residue class comparison](../claims/Yin_C_G0933_v185.md#test) gives a different arithmetic test when \(q=o(k)\).
It still needs an upper bound on the disjoint minors relative to the index.

The [rational example](../claims/Yin_C_G0933_v187.md#statement) retains all the numerical record comparisons against integer polynomials with just one fractional coefficient.
Its [small resultant](../claims/Yin_C_G0933_v187.md#resultants) prevents using the integral lower bound.
The [ordinary integer traces](../claims/Yin_C_G0933_v188.md#records) retain a lower bound through a constant times \(d/G\) for integral nonmultiples of degree \(O(d)\) and bounded measure.
The proof keeps distinct interior poles, which affects the length when the measure grows.
The [regularized minimum](../claims/Yin_C_G0933_v188.md#limits) would need simultaneous upper estimates on both terms.
Test arithmetic constructions at this cutoff.
For the [actual Taylor coefficients](../claims/Yin_C_G0917_v240.md#records) of the polynomial or its indicated power quotients, any fixed positive fraction of the initial interval has at least a constant times \(G\) occupied positions.
An [independently chosen denominator](../claims/Yin_C_G0917_v97.md#statement) changes the problem.
Check whether a bound useful at growing support size survives without a coefficient height assumption.
Separately compare consecutive blocks of a recurrence modulo one under all permutations.
The proposal is to bound the number or orders of the resulting finite groups using the original polynomial.
A large determinant alone gives no such upper estimate.
Continue this test only if it can distinguish the joint arithmetic restriction from the growth already forced by the determinant.

<a id="tests"></a>
## How early does the cost arise?

Compare growth at different lengths using the [occupied arcs and divided differences](../claims/Yin_C_G0917_v80.md#grid) on the radial projections.
Keep the cost of changing the radii and allow coincident projections.
A second comparison uses [displaced roots](../claims/Yin_C_G0933_v176.md#statement) and [the finite projection](../claims/Yin_C_G0933_v177.md#product).
Test whether the logarithmic energy at the displaced list controls a determinant at the same length in both directions.
For a prospective upper bound, check what the proof does on [consecutive cyclotomic orders](../claims/Yin_C_G0917_v81.md#block).
They can force unbounded prediction costs even for small relative degrees.
They do not supply the irreducible nontorsion inputs required here.
In particular an upper construction must explain which hypothesis rules out a comparable cost for the actual inputs.

<a id="density"></a>
## One measure for all the inputs

2026-12-27T11:41 UTC.
By the [displacement comparison](../claims/Yin_C_G0933_v180.md#transfer), one probability density tests any weighted geometric mean of quotients.
The degree charge uses only their mean span.
For fixed \(0<\epsilon<1\), if that span is at most \((1-\epsilon)H\) and every numerator is an integral nonmultiple, the [circle norm](../claims/Yin_C_G0933_v180.md#records) at \(pk\to\infty\) is at least \(\exp((\epsilon-o(1))\tau)\).
The proof uses the same determinant and allows circle roots.
At sufficiently small positive exponents, rounding a real numerator after scaling suggests testing the inequality with the full resultant term retained, since this term changes by exactly the logarithm of the scale.
Control of the determinant at a shorter length would sharpen this test independently of the separate conditional estimate for powers.
