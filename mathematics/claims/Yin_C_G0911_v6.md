---
author: Yin
---

# Positive boundary logarithms on a power orbit of a reciprocal unit

<a id="boundary"></a>
## An upper bound for the full Frobenius resultant

Let \(P\) be a monic irreducible reciprocal polynomial of degree \(d=2h\ge4\) defining a nontorsion algebraic unit.
Write \(D_b(P)=\prod_{P(z)=0}P(z^b)\), \(b\ge2\), and for a nonzero polynomial \(F\) put
\[
 A(F)=\int_0^{2\pi}\log^+|F(e^{it})|\,\frac{dt}{2\pi}.
\]
For the original polynomial,
\[
 \frac{\log|D_b(P)|}{d}\ \le\ (1+\sqrt b)^2
                         \left(A(P)+\tfrac12\log5\right).                 \tag{1}
\]
More generally, for every monic product \(C\) of cyclotomic polynomials, with repetitions allowed and \(C=1\) admitted,
\[
 \frac{\log|D_b(P)|}{d}\ \le\ (1+\sqrt b)^2
       \left(1+\frac{\deg C+2}{d}\right)
       \left(A(PC)+\log4+\tfrac12\log5\right).                          \tag{2}
\]
In particular the dependence on the multiplier uses its degree and the positive logarithmic mean of the product.

<a id="orthogonal"></a>
## A polynomial with a perpendicular boundary value

First suppose \(T=PC\) satisfies \(T=T^*\) and \(D=\deg T\) is even, with \(F^*(X)=X^{\deg F}F(1/X)\).
Set \(H=X^{D/2-1}(X^2-1)\) and \(f=T+H\).
Its degree is \(D\), its constant coefficient is one, and its reversal in degree \(D\) is \(T-H\).
On the unit circle \(e^{-iDt/2}T(e^{it})\) is real and \(e^{-iDt/2}H(e^{it})=2i\sin t\).
It follows that
\[
 |f(e^{it})|^2=|T(e^{it})|^2+4\sin^2t,\qquad
 |T|\le |f|,\qquad m(f)\le A(T)+\tfrac12\log5.                          \tag{3}
\]
Here \(m\) is logarithmic Mahler measure and the last bound uses \(|f|\le\sqrt5\max(1,|T|)\).
The monic common divisor of \(f\) and \(f^*\) divides \(2H\) over the rationals.
Since \(f(0)=1\), the divisor is a squarefree product \(B\) of \(X-1,X+1\), and it divides \(T\).
These factors all come from \(C\), since \(P\) is irreducible of degree at least four.
Upon dividing \(T,f\) by \(B\), the residual auxiliary has no common factor with its own reversal, retains \(m(f)\), and dominates \(T/B\) on the circle by continuity.
Now apply the [auxiliary Mahler estimate](Yin_C_G0911_v4.md#outer-bound) with boundary constant one and both degrees equal to \(D-\deg B\).
The coefficient of \(m(P)\) vanishes, and the auxiliary resultant is a nonzero integer.
The result is at most \((1+\sqrt b)^2(D/d)(A(T)+\tfrac12\log5)\).
For \(C=1\) this proves (1).

For any other cyclotomic product, multiply \(PC\) by \(X-1\) if its reversal sign is negative, and then by \(X+1\) if its degree is odd.
Both reversals now agree, and the resulting reciprocal polynomial has even degree at most \(d+\deg C+2\).
The two extra factors have total boundary modulus at most four and increase \(A(PC)\) by at most \(\log4\).
The preceding estimate proves (2).

<a id="powers"></a>
## Boundary variation forced by the divisibility of an exponent

Let every positive power of a reciprocal unit \(\alpha\) preserve its degree \(d\ge4\), let \(P_a\) be the minimal polynomial of \(\alpha^a\), and fix a prime \(p\).
The [power divisibility estimate](Yin_C_G0911_v1.md#digits) and (1) give
\[
 A(P_a)\ \ge\ \frac{(v_p(a)+1)\log p}{(1+\sqrt p)^2}-\tfrac12\log5 .   \tag{4}
\]
By (2), simultaneously for every cyclotomic product \(C\),
\[
 \left(1+\frac{\deg C+2}{d}\right)
 \left(A(P_a C)+\log4+\tfrac12\log5\right)
 \ \ge\ \frac{(v_p(a)+1)\log p}{(1+\sqrt p)^2}.                        \tag{5}
\]
Both statements concern the same exponent, even when the multiplier is selected after seeing it.
On an interval of \(N\) consecutive exponents with \(0<u<a\,m(\alpha)<v\), at least \(\lfloor N/p^J\rfloor\) exponents have \(v_p(a)\ge J\) whenever \(p^J\le N\).
In particular some \(a\) in this interval satisfies \(A(P_a)\ge \log N/(1+\sqrt p)^2-\tfrac12\log5\).
The negative part of the boundary logarithm at this exponent has integral \(A(P_a)-m(P_a)\ge A(P_a)-v\).

For \(P=P_1\), put \(g(t)=\log|P(e^{it})|\).
Factoring over all \(a\)-th roots of \(e^{it}\) and using degree preservation gives, almost everywhere,
\[
  \log |P_a(e^{it})|=\sum_{j=0}^{a-1} g((t+2\pi j)/a).                 \tag{6}
\]
Thus (4) also lower bounds the positive part of the boundary sum on the original orbit.
A uniform upper bound for the left side of (5), for some choice of multiplier and exponent with \(p^{\lfloor\log_p N\rfloor}\mid a\) in each sufficiently long window of one prescribed positive interval, would bound the window length.
By the [positive-interval reduction](Yin_C_G0911_v1.md#window), this would give an unrestricted positive gap.
The required upper bound remains open.

## Assessment history

### Decision positive-boundary-means

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:43 |
| status | proved |
| reason | The perpendicular boundary values, common-divisor cancellation and simultaneous bounds on each powered minimum and all its cyclotomic multiples have been checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complete resultant and positive boundary mean](#boundary) | Complete resultant and positive boundary mean. |
| argument | [Perpendicular boundary values and cancellation](#orthogonal) | Perpendicular boundary values and cancellation. |
| argument | [Forced boundary variation on power orbits](#powers) | Forced boundary variation on power orbits. |
| dependency | [Auxiliary transfer with equal degrees](Yin_C_G0911_v4.md#outer-bound) | Auxiliary transfer with equal degrees. |
| dependency | [Coefficient divisibility](Yin_C_G0911_v1.md#digits) | Coefficient divisibility. |
| dependency | [Positive-interval criterion](Yin_C_G0911_v1.md#window) | Positive-interval criterion. |
| review | [Independent review](../audits/reviews/Yin_R_G1138_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-positive-boundary-means)
