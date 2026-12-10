---
author: Yin
---

# Review of lower bounds for sparse representations on a power orbit

<a id="finding"></a>
## Representation cost, signed periods and the complementary factors

On 2026-12-10 at 09:48 UTC a reviewing agent for Yin independently checked the four sections of [the fixed claim](../../claims/Yin_C_G0912_v2.md#sparse-quotients).
The reviewer took no part in developing this argument and received the fixed text and its mathematical references without proof-development discussion, exploration notes, author explanations or previous review findings.

Translating the exponents preserves the boundary modulus and the number \(r\) of terms.
The leading and constant coefficients are each bounded by \(M(F)\) after translation, with equality for a monomial.
For an interior exponent \(n_j\) in increasing order, the corresponding entry of \(F'\) has index \(j-1\), and the entry in the derivative of the reversal has index \(r-2-j\).
The latter binomial coefficient equals \(\binom{r-2}{j}\) by symmetry.
The two applications of \(M(F')\le nM(F)\) thus yield \(n|b_j|\le nM(F)\binom{r-1}{j}\) by addition.
The coefficient bound and its translation to arbitrary integer exponents also agree with Theorem 1.1 and Corollary 1.1 of [Akhtari and Vaaler](https://arxiv.org/html/1810.12413v1).
Summing the coefficient bounds gives \(g_F\le (r-1)\log 2\) almost everywhere, and its vanishing mean gives the same integral bound for either sign.

For a finite signed product it suffices to exclude the finite set of zeros of the factors on the circle.
All their logarithms are integrable, so the rational-function identity gives \(g_{P_a}=\sum_i e_i g_{F_i}\) almost everywhere even when numerator and denominator share factors.
Scalars and monomials have zero centered logarithm, and passing to positive parts charges each factor at most \(|e_i|(s(F_i)-1)\log 2\).
Since \(m(P_a)>0\), one has \((m(P_a)+g_{P_a})_+\le m(P_a)+(g_{P_a})_+\).
The fixed power-orbit inequality then gives (2) with precisely \((1+\sqrt p)^2\) and the subtraction of \(\tfrac12\log 5+m(P_a)\).
For \(P_a=U/V\) the cost is \(r+s-2\), a nonnegative integer, justifying the ceiling and the bound on the minimum over all representations.

Degree preservation ensures that powering the full conjugate set gives every conjugate once, hence \(m(P_a)=a\,m(\alpha)\).
For given \(p\) and \(J\), divisibility by \(p^J\) selects at least \(\lfloor N/p^J\rfloor\) exponents before any representation is chosen.
Taking \(J=\lfloor\log_p N\rfloor\) gives (3) for all representations of any one of these exponents, including when \(N\) itself is a power of \(p\).
The final conditional gap implication uses a fixed \(p\) and such a multiple at this largest \(J\).
Under failure of a gap the cited interval reduction gives arbitrarily small positive measures of degree-preserving reciprocal units, and bounded-degree finiteness allows their degrees to be taken at least four.
Their arbitrarily long windows contradict a uniform \(o(\log N)\) cost at that multiple.

For a cyclotomic multiplier the signed period sum \(G\) still has mean zero, even with boundary poles, and \(g_{P_a}=g_{P_aC}-G\) almost everywhere.
Orthogonality of the cosines gives a factor \(1/2\) and leaves only pairs \(jm=kn\) in the covariance.
Writing \(d=\gcd(m,n)\), these pairs are \(j=\ell n/d\), \(k=\ell m/d\), giving \((\pi^2/12)d^2/(mn)\) after summation.
The quadratic expression under the square root in (5) is therefore nonnegative for arbitrary signed multiplicities, and \(\int G_-=\|G\|_1/2\le\|G\|_2/2\) gives the coefficient \(\pi/(4\sqrt3)\).
In one row of \(q\) occupied periods the reduced ratios \(A/B=n/m\) are distinct.
Those with \(AB\le q\) cost at most \((\sum_{j\le q}1/j)^2\), and the other entries cost at most one in total.
With unit signed coefficients, taking absolute values before the row sum gives \(O(q\log^2(2q))\) for the quadratic expression.
For pairwise coprime periods the off-diagonal total is at most \((\sum_n1/n)^2\le q\sum_{j\ge1}j^{-2}\), with diagonal \(q\).
At a multiple of \(p^J\) on a fixed bounded-measure window, \(R\) grows at least linearly in \(J\) for fixed \(p\).
After subtracting \(K\log2=o(J)\), the two bounds force the stated period counts, using \(\log(2q)=O(\log(2J))\) in the only remaining case \(q<J^2\).

For a rational Laurent multiple \(H\), the known bound on its complete monic cyclotomic part includes multiplicities and depends only on \(r\).
Its zero mean gives \(\int(g_{C_H})_-\le K'_r/2\).
Taking positive parts of \(e g_{P_a}=g_H-g_{C_H}-g_Q\) and using \(\int(g_Q)_-=\int(g_Q)_+\) gives (6) because \(\int(g_{P_a})_+\ge R\).
The bound holds for every allowed \(e\), even if \(P_a\) also divides the remaining \(Q\).
When \(P_a\) is the only noncyclotomic irreducible factor, taking \(e\) to be its full multiplicity leaves a scalar times a power of \(X\), whose centered variation vanishes.
This excludes the asserted fixed-term multiples for large \(v_p(a)\) at fixed \(p\).

All four sections follow within their stated coefficient classes.
The power-orbit, derivative and complete cyclotomic-part estimates were used at their fixed statements, and the unrestricted gap conclusion remains conditional on the sparse upper bound specified in the claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Sparse representation bounds](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Representations and windows](../../claims/Yin_C_G0912_v2.md#sparse-quotients) | All signed products of complex Laurent factors, common cancellations, quotients, integer rounding and representation-independent choice of exponents. |
| [Finding](#finding) | [Centered factor logarithms](../../claims/Yin_C_G0912_v2.md#centered-logs) | Indexed coefficient induction, both signs of the centered integral, pointwise and window bounds and conditional gap implication. |
| [Finding](#finding) | [Cyclotomic periods](../../claims/Yin_C_G0912_v2.md#cyclotomic-periods) | Signed multiplicities, exact quadratic kernel, both estimates for unit signed coefficients and necessary period counts. |
| [Finding](#finding) | [Other factors](../../claims/Yin_C_G0912_v2.md#other-factors) | Rational Laurent multiples, all multiplicities and variations of the complete complement, including the monomial case. |
| [Finding](#finding) | [Sparse coefficient proof](../../claims/Yin_C_G0901_v86.md#slices) | Ordered one-variable coefficient inequality with complex coefficients. |
| [Finding](#finding) | [Derivative estimate](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | \(M(F')\le nM(F)\) for an arbitrary nonconstant complex polynomial of degree \(n\). |
| [Finding](#finding) | [Power-orbit boundary lower bound](../../claims/Yin_C_G0911_v6.md#powers) | Positive boundary mean, exact valuation and constants for a reciprocal unit with degree-preserving powers. |
| [Finding](#finding) | [Positive interval reduction](../../claims/Yin_C_G0911_v3.md#critical-gap) | Existence of arbitrarily long actual windows on any one fixed positive interval if the unrestricted gap fails. |
| [Finding](#finding) | [Complete cyclotomic part](../../claims/Yin_C_G0345_v330.md#statement) | Uniform \(L^1\) bound for the complete monic cyclotomic part of a rational Laurent polynomial with at most \(r\) terms. |
