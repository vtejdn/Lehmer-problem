---
author: Yin
---

# Review of short-interval averages for zero-omitted primitive resultants

At 2026-12-10T18:38 UTC the reviewer independently examined the three mathematical sections of registered G0147 physical version 8, which matched the candidate supplied for review.
The reviewer previously reviewed the finite harmonic upper bound in version 6, took no part in developing the short-interval proof, and received the completed text without its derivation.

<a id="finding"></a>
## Mean absolute convergence, the cubical truncation error and the retained factor

The short-progression conclusion holds for each fixed nonzero integral Laurent polynomial, fixed positive integer step \(q\) and fixed \(c>0\).
For a primitive root \(x\) of order \(m\) the Laurent value belongs to \(\mathbb Z[x]\), since \(x\) is a unit, and all the primitive points are one Galois orbit.
Either all of the values vanish or their product is a nonzero rational integer.
Clearing a Laurent monomial has absolute value one on this orbit, so each nonvanishing \(mB_m(n)\) is the stated logarithm of an absolute resultant and \(B_m(n)\ge0\) in both cases.
For the displayed example the unit-argument equation is \(2\cos\phi=4\cos\theta+3\), which gives real arcs when \(-1<\cos\theta<-1/4\).
Its monic quadratic in \(Y\) has constant one, and near \(X=1\) the middle parameter exceeds two, so the fiber logarithmic measure is positive there and nonnegative elsewhere.

For a character \(x^ay^b\) the primitive sum at order \(m\) is the Ramanujan sum at \(a+bn\).
The divisor expansion from version 7 bounds the absolute integral against the full weighted measure by \(2D_M(a+bn)/M\), including at a zero argument.
For \(b=0\) and nonzero \(a\) there are boundedly many relevant divisors.
For \(b\ne0\) the congruence \(m\mid a+b(n_0+qj)\) has either no solutions or one residue class modulo \(m/\gcd(bq,m)\).
Among \(H\) consecutive indices its frequency is at most \(\gcd(bq,m)/m+1/H\), uniformly in \(n_0\).
Summing this over \(m\le M\) gives \(O_{b,q}(\log(2M)/M+1/H)\) after division by \(M\).
The constant character gives \(\sum_{m\le M}\varphi(m)/(Mm)\to1/\zeta(2)\), and the masses are uniformly bounded.
Approximating a fixed continuous function uniformly by a finite trigonometric polynomial therefore yields convergence of the mean of the absolute deviations, with the Haar integral multiplied by \(1/\zeta(2)\).

I checked the new Dim16 source interface against equation (B) and Theorem 1 on printed pages 5 and 6 of the retained paper.
For a fixed nonzero integral Laurent polynomial the normalization is the full grid size \(m^2\), with exactly the zeros excluded from the logarithmic sum, and the theorem covers all \(m\to\infty\). [Dimitrov, Theorem 1 and equation (B)](https://arxiv.org/pdf/1611.04664v2#page=5)
After clearing monomials a nonzero coefficient in \(Y\) limits the number of exceptional first coordinates to a fixed number, even if \(F\) is independent of \(Y\).
Their entire fibers contribute \(O_F(m)\) zero points, and the other \(m\) fibers each have at most \(\deg_Y F\) zeros.
At a zero, the declared \(g=0\) and the continuous \(f_T=-T\) yield \(E_T=f_T-g+2T=T\).
Away from zeros \(E_T=f_T-g\).
The vanishing density of exact zero points and the cubical and continuous limits give the nonnegative tail limit \(\int f_T-m(F)\) for the full grid, for each fixed \(T\).
It tends to zero as \(T\) increases by integrability of \(\log|F|\).

At a fixed primitive \(x\) of order \(m\), the progression powers have repetition period \(m/\gcd(m,q)\).
The number of occurrences of any specified \(y\in\mu_m\) is at most \(H\gcd(m,q)/m+1\), including when it is absent altogether.
Following the original mass \(1/(Mm)\) through this bound gives coefficient at most \((q+M/H)/(Mm^2)\).
Extending the resulting sum from primitive \(x\) to all \(x\in\mu_m\) is valid for the nonnegative error \(E_T\).
The Cesàro means of the cubical errors converge for fixed \(T\), and \(H\ge cM\) keeps the prefactor uniformly bounded by \(q+1/c\).
The triangle inequality first for fixed \(T\), then the limit \(T\to\infty\), proves (1) uniformly in both starting point and length.
This step uses a full-grid theorem only after averaging over the progression.

For \(F_n=C_nP_n\) the nontorsion irreducible factor is nonzero on every primitive orbit.
Where \(C_n\) vanishes the omitted contribution from \(F_n\) is zero and \(P_n\) has a nonnegative log resultant.
On the other orders its log resultant equals that of \(F_n\) minus that of \(C_n\).
For each possible \(C\), (1) for \(F(X,Y)=C(X)\) makes its omitted-zero, nonnegative contribution divided by \(M\) tend to zero, since the expression is independent of \(n\) and the cyclotomic product has measure zero.
Taking the maximum over the stipulated finite list makes the loss uniform on the subset admitting that factorization.
There is no assumption that the subset itself has positive density.

Markov's inequality makes the number failing the positive lower bound on \(U_M\) equal to \(o(H)\), measured against the full progression.
For the good factorized inputs, the resultant sum for \(P_n\) is at least a fixed positive multiple of \(M\) eventually.
With \(M\asymp\sqrt{N\log(2N)}\) and \(d=\deg P_n\asymp N\), one has \(d\log M=O(M^2)\) with uniform comparison constants.
Choose a sufficiently large fixed \(A\ge2\) and then take \(N\) sufficiently large, so \(\log\lceil AM\rceil\le2\log M\).
The first term in the harmonic estimate for \(K=\lceil AM\rceil\) then uses arbitrarily little of the linear lower bound, and its second term gives \(m(P_n)\gg M/K>0\) uniformly in the good inputs for that choice of \(A\).
The conclusion does not assert uniformity for varying \(q,F\), convergence on every cyclic orbit, or a relative exceptional proportion inside an arbitrary sparse factorized subset.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Short progressions](../../claims/Yin_C_G0147_v8.md#intervals) | Primitive-norm positivity, zero convention, example, mean absolute deviation and uniform fixed-step quantifiers. |
| [Finding](#finding) | [Continuous and singular averaging](../../claims/Yin_C_G0147_v8.md#averaging) | Congruence frequencies, finite approximation, zero correction, grid normalization, multiplicity majorant and order of limits. |
| [Finding](#finding) | [Retained arithmetic factor](../../claims/Yin_C_G0147_v8.md#factors) | Finite cyclotomic losses, vanishing conductors, degree scale, measure lower bound and scope of the exceptional count. |
| [Finding](#finding) | [Weighted primitive measure](../../claims/Yin_C_G0147_v7.md#sampling) | Mass normalization and uniform Ramanujan-sum bound, including zero character argument. |
| [Finding](#finding) | [Harmonic inequality](../../claims/Yin_C_G0147_v6.md#harmonic) | Positive-measure implication at \(K=\lceil AM\rceil\) with \(a=1\). |
| [Finding](#finding) | [Cubical torsion theorem](../literature/Dim16/Yin_U002.md#dim16-u002) | Theorem statement and application for all square grids, including the full denominator and exact zero omission. |
