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
| priority | Determine how much of the arithmetic lower bound must already be paid at lengths proportional to the degree. Test real prediction and a common boundary density at that scale. |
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
