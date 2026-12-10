---
author: Yin
---

# Review of the linear test for short-depth exterior-power completions

At 2026-12-10T14:48 UTC the reviewer independently examined the submitted fractional-completion section of G0923 physical version 3 and the interfaces identified below.
The reviewer did not participate in developing this section or the three other sections of the submission.
The formal finding is for the fractional comparison; the short-depth bounds and the Salem example were read to check exactly what transfers to the linear statistic.

<a id="finding"></a>
## Multiplicative comparison, the signs of the trace equations and the gap quantifiers

For every monic integral seed \(P\) of degree \(d\ge2\) and constant term \(\pm1\), all four quantities in the displayed comparison have the asserted order at every integer depth \(k\ge1\).
The factor \(1+k^3\) is independent of \(d\), the coefficients and the degrees of the labelled exterior powers.

For each exterior-power seed \(Q\), its target \(b=(b_1,\ldots,b_k)\) is an integer vector and its column at \(m\) has entries \({\bf1}_{j\mid m}\mu_{\rm M}(m/j)\).
If \(b\ne0\) then some \(|b_j|\ge1\).
For every feasible nonnegative real vector \(x\), the triangle inequality gives \(|b_j|\le\sum_m |a_{jm}|x_m\le\sum_m\varphi(m)x_m\), including \(m=1,2\).
Thus its linear optimum \(L_Q(k)\) is at least one.
If \(b=0\) the zero multiplicities give zero for both optima.
The fixed additive error \(0\le D_Q(k)-L_Q(k)\le k^3\) therefore implies \(L_Q(k)\le D_Q(k)\le(1+k^3)L_Q(k)\), also for zero coordinates.
Taking the Euclidean norm of the vectors with these coordinates and two additional unit coordinates proves the comparison of \(B_P\) and \(B_P^{\rm lin}\).
There is no summation of \(d-1\) separate additive errors at this step.

I checked the lower bound independently in the finite primal problem.
The target is for \(1/Q^*\), so \(\sum_{j\mid n}j b_j=-s_n(Q)\) for \(n\le k\).
For each retained column,
\[
      \sum_{j\mid n}j a_{jm}
       =\sum_{j\mid(n,m)}j\mu_{\rm M}(m/j)=c_m(n),
\]
by inclusion and exclusion on the primitive \(m\)-th roots.
In particular the equation at \(m=1\) uses the usual constant-one reversal \(1-z\).
Linearity now gives \(-s_n(Q)=\sum_m c_m(n)x_m\) for arbitrary feasible real multiplicities.
Each Ramanujan sum is a sum of \(\varphi(m)\) complex numbers of modulus one, so \(|s_n(Q)|\le L_Q(k)\) after minimizing.
No integrality of the fractional solution or common choice of solution across exterior powers is required.
With \(Q=Q_j\), \(s_k(Q_j)\) is the sum of the \(j\)-fold labelled products of the \(k\)-th powers of the roots of \(P\).
Repeated products retain their multiplicities; the corresponding coefficient of \(P_{[k]}\) has the factor \((-1)^j\).
The two end coefficients have modulus one.
Consequently \(B_P^{\rm lin}(k)\ge\|P_{[k]}\|_2\ge e^{k m(P)}\) by Parseval, Jensen and the root-product formula.

At \(k=d\), a uniform positive gap gives the linear exponential lower bound directly.
Conversely, a sequence of these irreducible noncyclotomic units with measures tending to zero has \(\log B_P(d)/d\to0\) by the stated short-depth result, and \(B_P^{\rm lin}\le B_P\).
At the specified depth \(k=\lceil d\mu\log^2(1/\mu)\rceil\) the same order transfers for the quantitative upper bound, with \(k\to\infty\) and \(k=o(d)\).
For the existential subdegree criterion in either statistic a sequence with \(\log B_P^{\rm lin}(k)=o(k)\) forces \(\mu\to0\) by the pointwise lower bound.
More generally the two normalized logarithms differ by at most \(\log(1+k^3)/k\).
Thus at all diverging depths the difference tends to zero, including the depths of the bounded-positive-measure Salem example.
The transfer does not require the earlier condition \(\log d=o(k)\), or any preservation of power degrees.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fractional completion at short depth](../../claims/Yin_C_G0923_v3.md#fractional) | All-depth inequalities, zero and nonzero integral targets, dimension-independent factor, Ramanujan-sum lower bound and the two gap criteria. |
| [Finding](#finding) | [Aggregate degree statistic](../../claims/Yin_C_G0923_v3.md#aggregate) | Interface for coefficient norms of the full powered list, including multiplicities and the two endpoint coordinates. |
| [Finding](#finding) | [Short-depth criteria](../../claims/Yin_C_G0923_v3.md#shallow) | Exact degree and specified subdegree depth, the direction of the upper-bound transfer, and the vanishing-measure quantifiers. |
| [Finding](#finding) | [Bounded-positive-measure Salem example](../../claims/Yin_C_G0923_v3.md#salem) | Its diverging depths as an interface for the normalized-log comparison. |
| [Finding](#finding) | [Finite linear dual](../../claims/Yin_C_G0923_v2.md#dual) | Signs, finite column set, primal nonnegativity, endpoints and equality of the linear primal optimum with its stated dual. |
| [Finding](#finding) | [Uniform additive rounding](../../claims/Yin_C_G0923_v2.md#rounding) | Coordinatewise bound \(D_Q-L_Q\le k^3\), identical norm normalization and the limitation of the previous additive comparison. |
| [Finding](#finding) | [Integral completion coordinates](../../claims/Yin_C_G0923_v1.md#completion) | Negative seed traces in the Euler target from the inverse reversal. |
| [Finding](#finding) | [Exterior-power completion statistic](../../claims/Yin_C_G0923_v1.md#exterior) | Labelled products, integer unit seeds, the coefficient identities, Parseval and the Mahler lower bound. |
