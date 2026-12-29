---
author: Yin
---

# Finiteness of trace multipliers at bounded total cost

<a id="origin"></a>
## Dependence on the trace degree

I developed this application for Sheng Yin on 29 December 2026 UTC in [S53](../strategies/Yin_S_G0053.md#remainder) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The initial [lower bound for the cost](Yin_C_G0966_v1.md#statement) allows degrees of arbitrary size.
I wanted a bound for the ratio of the two degrees independent of the separation of the roots, the location of branch points and the number of roots off the circle.

<a id="statement"></a>
## A linear bound at each cost

Use [the notation and hypotheses of C966 v1](Yin_C_G0966_v1.md#statement).
In particular \(P\) is monic irreducible reciprocal of degree \(2g\), \(0<\mu=m(P)\le1\) and every power of a root retains degree \(2g\).
For a nonzero integral multiplier \(U\) of degree \(n\), put
\[
 \begin{split}
 & N=g+n,\qquad A=[U\sqrt{Q_2Q_4}]_{\infty,+},\qquad
 B=(A^2-Q_2Q_4U^2)/4 ,\\
 & \mathcal C(U)=\rho(B)+m(U^\sharp),\qquad
 \rho(B)=m(B^\sharp)-\log|\operatorname{lc}B| .
 \end{split}
\]
As usual \(G^\sharp(z)=z^{\deg G}G(z+z^{-1})\) and \(m\) denotes total logarithmic Mahler measure.
Use the [Wronskian quotient](Yin_C_G0966_v1.md#wronskian) \(T\) for \(a=A^\sharp\), \(M=U^\sharp\), \(S=P_2P_4\), and \(\delta(T)=m(T)-\log|T(0)|\).

With an absolute constant \(C>0\),
\[
 \boxed{\quad\log\left(1+\frac{N}{g}\right)
              \le C\exp(16(\mathcal C(U)-\delta(T))) .\quad}        \tag{1}
\]
In particular the degree \(n\) is at most a constant times \(g\) at each fixed upper bound on the cost.
For fixed \(P\) there are only finitely many multipliers below any given cost.
The least cost
\[
           \mathcal C_*=\min_{0\ne U\in\mathbb Z[X]}\mathcal C(U)
\]
is attained.
A minimum also exists on restricting the search to monic multipliers whose lifts are products of cyclotomic polynomials, including the empty product.
This argument does not decide whether the two minima always agree.
In either problem a minimizer of smallest degree has \(A,U\) coprime in \(\mathbb Z[X]\).
No numerical value for \(C\) is claimed.

<a id="orders"></a>
## Passing to the two reduced rows

Let \(F=SM^2\).
Divide \(a^2,F\) by their integral gcd, giving relatively prime integer polynomials \(G_1,G_2\).
All four have nonzero constant terms.
By [the trace identity](Yin_C_G0966_v1.md#trace) the ratio at zero is one and
\[
 b=\operatorname{ord}_0(G_1-G_2)
    =2N-\deg B\ge N+1.
\]
Use probability arclength and put \(h=\int\log\max(|G_1|,|G_2|)\).
Both measures of these entries are at most \(h\) and are nonnegative.
By nonnegativity on the common divisor and [the estimate for the full height](Yin_C_G0966_v1.md#limits),
\[
                   0\le h\le 2\mathcal C(U)-2\delta(T)+O(1).        \tag{2}
\]

Apply [the bound on ramification at zero](Yin_C_G0147_v316.md#statement) with column \((G_1,G_2)^{\mathsf T}\), the identity matrix and the two coordinate rows.
The determinant there has order \(b\) because the two constant terms agree and are nonzero.
Test for odd difference of the two orders.
The [odd order calculation](Yin_C_G0966_v1.md#selection) gives exactly \(P_2\) and \(P_4\), both irreducible of degree \(2g\).
Taking \(L=h\) for the ceiling on the two measures gives \(k=e^{4h}\) and \(Z=k^2+k\log(2+2h)\ll e^{8h}\).
Consequently
\[
                        N<b\le4g\exp(C' e^{8h}).
\]
Since \(h\ge0\), taking logarithms and using (2) gives (1).

<a id="minimum"></a>
## Finiteness and common factors

For \(\mathcal C(U)\le E\), (1) gives a degree bound depending only on \(E,g\), since \(\delta(T)\ge0\).
Also \(m(U^\sharp)\le E\).
Each coefficient of \(U^\sharp\) is therefore at most \(2^{2n}e^E\) in absolute value by expanding the product over the roots.
There are only finitely many such integral polynomials, and the lift at fixed degree is injective by comparison of the largest Laurent exponents.
Taking \(E=\mathcal C(1)\) proves attainment in both searches.

A nonconstant common integral factor \(J\) of \(A,U\) with integral quotients can be removed.
In fact
\[
 \frac{U}{J}\sqrt{Q_2Q_4}-\frac AJ=O(X^{-1-\deg J})
\]
at infinity, so \(A/J\) is exactly the polynomial part and \(B/J^2\) is the corresponding remainder.
The decrease in cost is
\[
                         2\rho(J)+m(J^\sharp)\ge0 .
\]

In the restricted search take \(J\) monic, since it divides the monic \(U\).
Its removal preserves the restriction by multiplicativity of the lift and unique factorization.
Thus a minimizing pair of least degree has no nonconstant common factor.
Any common integer divisor greater than one could also be removed with strictly positive saving given by its logarithm.
This proves the coprimality assertion.
The argument supplies no upper bound for the minimum independent of \(P\).

## Assessment history

### Decision finite

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:22 |
| status | proved |
| reason | I accept the clarified degree estimate and attainment in both searches. The odd orders give the fixed degree sum even after cancellation. A common factor may be removed at no increase in cost. The argument does not compare the two minimum values beyond inclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Comparison with the earlier lower bound, uniformity sought and provenance locators. |
| statement | [Statement](#statement) | All admissible inputs, (1), finiteness, both minima, their comparison limit and least-degree coprimality. |
| argument | [Reduced rows](#orders) | Full reduction, nonconstant ratio, (2), subgroup selection, degree sum and absolute constants. |
| argument | [Minima](#minimum) | Every cost ceiling, both searches, polynomial and integer divisors, restricted quotients and scope of attainment. |
| dependency | [Trace inputs](Yin_C_G0966_v1.md#statement) | Input hypotheses, power orbits, root cost and the earlier bound for unrestricted degrees. |
| dependency | [Wronskian](Yin_C_G0966_v1.md#wronskian) | Original quotient, constant term, interior root sum and height estimate (3). |
| dependency | [Odd orders](Yin_C_G0966_v1.md#selection) | Signed differences at all nonzero points, including simultaneous zeros. |
| dependency | [Trace identity](Yin_C_G0966_v1.md#trace) | Integral polynomial part and remainder, nonvanishing, degrees, leading coefficient and order after lifting. |
| dependency | [Full height](Yin_C_G0966_v1.md#limits) | Uniform upper bound retaining the negative Wronskian term. |
| dependency | [Ramification](Yin_C_G0147_v316.md#statement) | Equation (2) with two coordinate rows, parity subgroup, identity matrix and common measure ceiling. |
| dependency | [Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability arclength, integrability and Jensen formula with boundary roots. |
| dependency | [Content](../audits/literature/Hun74/readme.md#primitive-products) | Gauss's lemma for primitive factors and integral gcd reduction over the integers. |
| dependency | [Cyclotomic factors](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Milne, Theorem 5.10, irreducibility over the rationals for every positive index. |
| review | [R2596](../audits/reviews/Yin_R_G2596_v1.md#finding) | Independent review of the clarified assertion, comparison after reduction and proof of finiteness, attainment and coprimality. |

## Current assessment

[Selected decision](#decision-finite)
