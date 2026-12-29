---
author: Yin
---

# Independent review of the inverse trace construction

<a id="finding"></a>
## Range, ordered lists and their coefficient fields

At 2026-12-29T17:26 UTC I completed an independent review for Sheng Yin of [the fourth version](../../claims/Yin_C_G0985_v4.md#statement), including all four sections and (1)–(7).
The file before assessment had SHA-256 `E6BFED735A03BBF8D2E8E8B96BF993CE9A3EC53AF2E73DF2BF657C6E1F5F00B3`.
I worked in isolation and took no part in developing the argument.
I reported my initial judgment from the fixed text and the two earlier mathematical inputs before consulting their assessment tables, review records or source units.
I found the full claim proved for every real monic reciprocal \(P\) of degree \(n\ge2\) and every real \(t\) with \(|t|>1\).
The degree bound concerns the field generated jointly by the entries of each list obtained from a summand over \(K\), where \(K\subseteq\mathbb R\) contains \(t\) and the coefficients of \(P\).

### Recovering the list

For length zero the constant terms force the identity.
Prepending a factor gives the stated upper row, and reversal gives the lower row because \(R_j U=zR_{j-1}U\) for the shorter polynomials.
The quotient \(zR_{j-1}B'/A'\) is analytic through the closed disk with boundary modulus strictly below one, so the new \(A\) stays stable.
The determinant acquires the factor \(z(1-a^2)\).
Conversely for \(j\ge1\) the coefficient of \(z^j\) in the Laurent difference in (5) is \([z^j]A\), since \(A(0)=1\) and \(B(0)=0\).
Thus \([z^j]A=0\), and the forced first parameter \(a=[z^j]B\) is the value of \(R_jB/A\) at zero, strictly inside the disk.
The two numerators in the inverse step have zero coefficients at degree \(j\) and constant terms \(1-a^2,0\).
The same modulus bound makes \(A'\) stable, and the determinant gives the positive constant \(c/(1-a^2)\) for the shorter matrix.
This proves uniqueness in the indicated order, including zero parameters, using only operations in the coefficient field.

The two diagonal entries after multiplication by the exceptional factor sum to \(A+tB+zR_r(A+tB)\).
Stability of \(H=A(t+B/A)\) follows for either sign of \(t\).
Expansion cancels the mixed terms in (6), giving \(h=(t^2-1)c>0\).
The equality \(Q(0)=1\) ensures \(Q\) is nonzero, so \(I(0)\) is finite even if \(Q\) vanishes on the circle.
For \(0\le y\le1\) the integrand lies between its integrable endpoint values almost everywhere.
This gives continuity at zero, and strict increase and divergence give a unique positive \(h\) precisely when \(M(Q)<|t|\).
Convexity applied to \(\log|Q|^2\) gives \(2I(h)\ge\log(M(Q)^2+h)\), proving the first inequality in (4).

For \(k>0\) the polynomial defining the roots has both outer coefficients equal to \(q\ne0\).
Strict positivity on the circle leaves exactly \(k\) exterior roots with multiplicities, closed under conjugation.
Their real polynomial times its reversal has the same zeros with the same orders as the given polynomial, and comparison on the circle after division by \(z^k\) fixes a positive ratio.
The nonzero constant term of a stable factor forces its degree by the outer Laurent coefficient.
The sign choice and centered logarithmic mean therefore fix a unique \(H\) with \(H(0)=t\).
For \(k=0\) one has \(Q=1\), \(H=t\) and \(h=t^2-1\).
Inverting the linear system gives \(A(0)=1\), \(B(0)=0\), and \(|A|^2-|B|^2=h/(t^2-1)\) on the circle.
The strict disk bound on \(Q/H\) ensures stability of \(A\), so the two constructions are inverse.

### The minimum and the strict threshold

I checked the accepted minimum in [the reciprocal sum](../../claims/Yin_C_G0980_v2.md#minimum) with \(N=n\) and \(\deg Q<N\).
In its lower bound the circle factor contributes zero logarithmic measure, and when there are no disk roots of \(Q\) the strict interior reversal bound excludes disk roots of \(P\).
Otherwise the squared modulus difference \((\lambda^2-1)|u-v|^2\) and the two normalized zero-free factors give \(m(P)\le\operatorname{arcosh}M(Q)\).
For positive \(\mu\), the cross coefficient \(g+g^{-1}=-2\sigma_0\cosh\mu\) in the construction gives the required sum, retaining the circle factor with its multiplicities.
For \(\mu=0\), the derivative construction has \(Q/P\) of positive real part in the disk and hence \(M(Q)=1\).
This establishes attainment for both cases and gives the second inequality in (4).
Since \(h>0\), equality at the threshold is impossible.
Elimination over \(K\) and density of the rationals approximate the minimizing summand within the affine space.
The reversal \(R_n Q\) remains monic of degree \(n\) and has the same measure, so continuity preserves the strict inequality even when \(\deg Q\) changes.
This also covers \(n=2\) and imposes no sign condition at one.

### Descent and degree

For \(k>0\), independent inversions make the Laurent expression for \(D\) a polynomial in the traces by the recurrence for \(\alpha^j+\alpha^{-j}\).
Permutation invariance makes it symmetric, and division of the trace polynomial by its fixed leading coefficient \(q\) puts its elementary symmetric data in \(K[y]\).
The leading coefficient of \(H_y\) is \(q/H_y(0)\), so the exterior product is \((-1)^k\exp(2I(y))/q\).
Every other selection of \(k\) roots from the full multiset replaces at least one exterior root by an interior one and strictly decreases the modulus.
Thus \(D(h)=0\) and \(D\) has no root in \(0<y<h\), proving in particular that it is nonzero.
At \(h\) every automorphism over \(K(h)\) preserves the exterior multiset by its unique product, even with repeated roots.
The splitting field is Galois in characteristic zero, so normalization at \(t\) puts \(H\) in \(K(h)[z]\).
Recovery of the ordinary factors and the reverse formula \(h=(t^2-1)\prod_i(1-a_i^2)\) prove equality of the two fields.

Boundedness on each fixed exterior annulus forces all exterior roots to escape as \(y\) grows.
The leading asymptotic then gives uniform comparability with \(y^{1/k}\), so a factor with \(j\) exterior choices is \(O(y^{\max(0,2j-k)/k})\).
For \(j>k/2\) the contribution to the degree bound is \(\binom{k-1}{j-1}-\binom{k-1}{j}\).
Summation and symmetry give (7), including \(k=1\), and Pascal's identity gives the bound at \(r\).
The constant case has degree one over \(K\).
A list over \(K\) gives both \(Q\) and \(h\) over \(K\), and the equality of fields proves the converse.
The criterion does not establish rational lists throughout the strict range.

### Source scope and limits

The two earlier claims have adopted decisions for the inputs used here.
The earlier cyclic product supplies the comparison for odd length, \(a_0=-1-\varepsilon\), \(0<\varepsilon\le1\) and \(F(1)<0\).
The inversion uses none of its arithmetic restrictions or its proof of the upper bound.
I checked the recorded source identifications and applicability in the units below.
Den09, Section 1, uses total logarithmic measure with normalized arc measure.
Hay59, Part I, Section 1.2, formula (1.2), applies to the polynomials analytic through the closed disk with nonzero center values and permits integrable logarithms at boundary zeros.
DR10, Section 1, page 2 of the author survey, supports the scalar Fejér–Riesz attribution for the strictly positive Laurent polynomial.
The proof here supplies the real normalization and field descent.
I found no unresolved source issue for these uses.
I did not re-audit the original publications, the earlier arithmetic obstructions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0985_v4.md#statement) | All stated real targets and exceptional parameters, (1)–(4), ordered bijection and joint degree bound. |
| [Finding](#finding) | [Ordinary factors](../../claims/Yin_C_G0985_v4.md#ordinary) | Both directions of (5), stability, determinant, uniqueness and field preservation for every length. |
| [Finding](#finding) | [Stable completion](../../claims/Yin_C_G0985_v4.md#completion) | Trace, (6), boundary logarithms, both signs, constant summands, inverse and approximation over the base field. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_G0985_v4.md#field) | Polynomiality, smallest positive root, multiplicities, descent, (7), degree at length \(r\) and base field criterion. |
| [Finding](#finding) | [Cyclic product](../../claims/Yin_C_G0985_v1.md#product) | Comparison of the trace convention and earlier upper bound in its original parameter range. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0980_v2.md#minimum) | The minimum over real summands of degree strictly below the degree of the reciprocal target. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0980_v2.md#bound) | Disk root cases and logarithmic comparison for that minimum. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0980_v2.md#equality) | Positive and zero logarithmic measure, repeated circle roots and continuity via monic reversal. |
| [Finding](#finding) | [Earlier minimum review](Yin_R_G2683_v1.md#finding) | Prior coverage of the minimum and continuity inspected after the initial judgment. |
| [Finding](#finding) | [Earlier trace review](Yin_R_G2706_v1.md#finding) | Prior coverage of the comparison at odd length only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure, natural logarithm and root product including circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz name, degree and root pairing for a positive Laurent polynomial. |
