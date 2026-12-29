---
author: Yin
---

# Cyclic specialization of every integral divisor of a given multiple

<a id="finding"></a>
## The comparison and its limits

At 2026-12-29T01:26 UTC an isolated Codex reviewer for Sheng Yin checked all of [C147 v302](../../claims/Yin_C_G0147_v302.md#statement) at SHA-256 `8BE623CDA055E7A09B0E57E72BC955B3380BA7D0C307019F2DEE415206C66B64`.
The reviewer had no part in developing the argument and reported initial findings from the fixed text and necessary mathematical inputs before consulting prior project reviews or assessments.
The subsequent check covered the cited comparisons, source evidence and the applicability of the inputs.
The proof establishes (1) through (9) with absolute constants under the stated hypotheses.

### Fibers and logarithms

After monomial shifts the two widths add separately, so a collision in any divisor requires a difference of \(Y\)-exponents divisible by \(g\) and strictly smaller in modulus than \(g\).
Thus the two \(Y\)-exponents agree and then the two \(X\)-exponents agree, preserving the coefficients for either sign of \(a\).
At \(p=0\) the measure is unchanged by powering, which also handles \(V=0\) and the only possible case with \(a=0\).
For integrability, the translation argument of C904 v276 removes one term at a cost of \(8t/\delta\) while retaining an intersection of measure at least \(\delta^2/2\).
Its positive sublevel exponent suffices for each polynomial separately, so the final estimates incur no support-dependent constant.
Iterated Jensen gives nonnegativity for each integral factor and hence \(m(P)\le H\).

A shifted irreducible \(Q\) of positive \(Y\)-degree is primitive over \(\mathbb Z[X]\), so clearing denominators by Gauss's lemma gives irreducibility over \(\mathbb Q(X)\).
Separability and the nonzero end coefficients leave only finitely many exceptional base points.
The simple roots continue along cut arcs, and a zero of \(W\) would yield a zero of the nonzero specialization since powering by \(a\) permutes the \(g\)-th roots of unity.
The conditional average in (3) therefore uses all \(g\) points once and \(\lvert y^g-X^a\rvert=\lvert W\rvert\).
The positive parts are bounded by \(\log 2+g\log^+|y|\), and subtracting the integrable signed sum from twice the positive sum gives (4).
The ratio in the text bounds each contribution to the difference between \(-\log 2\) and \(\log 2+\log^-|W|\).

### Counting levels and bounding derivatives

The Sylvester rows give the asserted bidegree bounds even for negative \(a\).
At the chosen \(X_0\) the two root lists are finite and avoid zero, so reversal in \(U\) preserves the degree and common roots require one of finitely many products or quotients.
This proves both generic nonvanishing assertions even if several branches have the same \(W\).
The resultant in \(U\) has degree at most \(2qd\) in \(X\), and the extra factor \(q\) covers all branches over each base point.
Constant pieces contribute zero variation and the exceptional levels have measure zero.
On the countably many monotonicity intervals, nonnegative integration permits summing over intervals and angular translates even at singular endpoints.
The radial weight integrates to \(\pi\) and the angular period has length \(2\pi\).
Since \(\dot W/W=\dot u+i\dot v\), multiplying the weighted variation density by \((1+|u|)^2\) bounds the modulus of this derivative.
Concavity with branch weights \(1/q\) gives (5) using \(qd\le B^3\), (4) and \(\log(1+m(Q))\le m(Q)\).

Distinct monomial weights exclude \(Q\mid\Delta Q\), including \(\Delta Q=0\).
Modulo \(Q\) precisely the terms differentiating each copy once survive in \(\Delta^e f\), so the resultant with \(G\) is nonzero.
Its logarithmic measure is \((\deg_Y G)m(A)+\int\sum_y\log|G(X,y)|\).
The length bound controls the positive parts, and the leading coefficient cost is at most \(V m(A)\), giving (6) even for a drop in degree.
All estimates involving \(\log^-|G|\) are almost everywhere, since zeros on the branches lie over finitely many resultant zeros.

Implicit differentiation yields \(i g\dot y+a y=i y\dot Z/Z\), and the two derivatives of order \(e\) carry the same factorial.
When \(|W|\le1/2\), the factors from \(|Z|^{-e}\) and \(\max(1,|y|)^V\) cost at most \(2^e(3/2)\le4^e\).
Elsewhere \(\log^-|W|\le\log 2\).
In (8) the term \(e q\,m(Q)\) is absorbed by \(V m(Q)\), and multiplication by \(e_P/e\) charges at most \(e_P qH\) and \(e_P V m(Q)\) in the corresponding terms.
Summation thus works simultaneously for every divisor without bounding its coefficient length.

### Transfer and source scope

The lower bound at the second pair gives (2) with the upper bound at the first.
In reverse order the loss is \(O(V(H+\log B')/g'+p/g)\).
For a nontorsion root of the first image, its primitive minimal polynomial divides the shifted image integrally and has degree \(D\le B^2\).
Voutier's Corollary 2 gives \(2/\log^3(3D)\) as a strict lower bound on its total logarithmic measure for \(D\ge2\), including nonintegral roots.
The rational case gives measure at least \(\log 2\), so (9) with sufficiently small absolute \(c\) leaves strictly positive measure.
Primitivity excludes a nonunit content multiplying a product of cyclotomic factors and a monomial.

The five source records below suffice for the stated uses, with Voutier accepted at statement scope from the recorded inspection of the author edition, Section 1, pp. 1 and 4.
The reviewer checked the source statements and normalizations in those records without rereading the original publications or auditing their proofs.
The related project results were checked only at the cited interfaces, with the integrability and fiber arguments verified directly.
No prior verdict substitutes for a step of this proof.
The comparison concerns complete divisor images and supplies neither a rule selecting their zeros by orders nor a solution of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v302.md#origin) | Mathematical comparisons and intended use, excluding draft history. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v302.md#statement) | Every integral Laurent divisor, both coprime pairs, (1), its absolute consequence and (2). |
| [Finding](#finding) | [Fiber](../../claims/Yin_C_G0147_v302.md#fiber) | Simple branches, exceptional fibers, (3), (4) and both signs of the difference. |
| [Finding](#finding) | [Logarithmic derivative](../../claims/Yin_C_G0147_v302.md#logder) | Both eliminations, multiplicities, variation, integration and (5). |
| [Finding](#finding) | [Direction](../../claims/Yin_C_G0147_v302.md#direction) | Resultant, (6) through (8), repeated factors and summation for arbitrary divisors. |
| [Finding](#finding) | [Positivity](../../claims/Yin_C_G0147_v302.md#positivity) | Transfer under (9), primitivity, degree one and the limitation for selections. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v295.md#orders) | Intended application to multiplicities selected by orders only. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v294.md#variation) | Dependence on the term count in the earlier small-value estimate. |
| [Finding](#finding) | [Fiber averaging](../../claims/Yin_C_G0345_v161.md#norm) | Unregularized grid identity at phase zero with either sign of the second frequency. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0963_v5.md#projection) | Weighted differentiation and removal of repeated components as a method comparison. |
| [Finding](#finding) | [Sublevels](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction and integrability of each nonzero integral Laurent polynomial. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Probability Haar measure, natural logarithms and the one-variable Jensen formula. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma over the integer and polynomial coefficient rings. |
| [Finding](#finding) | [Jha and Thangadurai](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant product and leading coefficient convention only. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the individual nontorsion algebraic number of degree at least two. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, rational height and the cyclotomic criterion with multiplicities. |
