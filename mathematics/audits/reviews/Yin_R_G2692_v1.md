---
author: Yin
---

# Descent of the optimal direction to a real number field

<a id="finding"></a>
## Independent review of the descent criterion

At 2026-12-29T15:44 UTC an isolated agent for Sheng Yin who took no part in developing the proof reviewed the [complete claim](../../claims/Yin_C_G0980_v11.md#statement) through (6).
The reviewed body preceded any assessment and had SHA-256 `0C2A93A8D2115DCA5C070A5262C136D605B150B42184FBD2E2379BE29EB74367`.
I formed and reported my initial findings from this text and the mathematics in versions 2 and 9 before consulting their assessments and the source records.
I checked the cited arguments at the interfaces below without relying on earlier review verdicts.

**Conclusion.** The proof establishes (1)–(6) for every monic reciprocal integral \(P\) of positive logarithmic measure, including repeated roots, with real interval endpoints.
The field criterion holds for each number field \(k\subset\mathbb R\) in its given embedding.
The bound over abelian fields concerns exact attainment and gives no conclusion here about directions that only approximate the maximum.
This review covers an intermediate result and leaves the full Lehmer problem open.

### The field and the two degrees

Among submultisets of \(d\) roots, the absolute value of the inverse product has a unique maximum on the disk roots and a unique minimum on the exterior roots.
The strict inequalities separating their moduli from one ensure uniqueness even with repeated roots.
An automorphism fixing \(X\) therefore sends \((G,g)\) to itself or to \((R_dG/g,1/g)\).
Both pairs give the same \(B\), and the combined interior and exterior factors determine \(C\).
This gives a number field for the projective coefficients, regardless of which nonzero coefficient normalizes the direction.

For that field \(K\), the normalized gcd with \(P\) recovers \(C\) even if \(C(1)=0\).
After division, the direction is nonzero at one and isolates \(T^2\) by evaluation there.
On the line \(T^2+t(P/C-T^2)\), distinct square members have pairwise coprime degree-\(d\) square roots dividing the same nonzero polynomial of degree at most \(4d-2\).
There are at most three such members, one for \(T^2\) and a distinct one for each conjugate of \(X\) over \(K\).
The normalization \(T(0)=1\) recovers \(T\) over \(K\).

When \(X\notin k\) and \(K\subseteq k\), the involution of \(\mathbb Q(X)/K\) sends \(r\) to \(1/r\).
Evaluation at one gives \(r^2=Y'/Y\), excluding \(0,1,-1\) for \(r\).
The two invariant factors \(A_\pm\) of \(T^2\) cannot share a root since this would force both \(B\) and \(B^\sharp\) to vanish.
Coprimality and constant terms one give squares over \(K\) of equal half-degree with \(LJ=T\).
At one \(J\) is nonzero, so reversal fixes \(J\) and negates \(L\).
Thus the leading terms cancel in \(D\), and \(B=D(D+rE)\) excludes zeros of \(D\) on the closed disk.
Expansion gives \(a=rY\) and \(b=-\sigma X+Y'\), both fixed by the involution.
For \(X\in k\) the stable factor in (4) directly gives the quadratic.

### Transfer, converse and rational cases

For every admissible \(D\), the function \(E/D\) vanishes at zero and has modulus one on the circle.
The maximum principle and reciprocal symmetry place every root of the degree-\(e\) polynomial \(E-wD\) on the circle for each \(|w|=1\).
This proves surjectivity and excludes circle roots of the descended polynomial.
It also preserves all the required pencil members, even with repeated roots at an endpoint.

The roots of each degree-\(e\) factor \(D-\alpha_iE\) are roots of \(P\) and thus algebraic units.
The constant term one makes the coefficients integral over \(\mathbb Z\) by the symmetric functions of the inverse roots.
Its leading coefficient gives integrality of \(\alpha_i\), and \(1/\alpha_i\) is also among the inverse roots of \(\Phi\).
The two strict modulus cases put all factor roots on the prescribed side, giving \(\log^+|\alpha_i|\) for the logarithmic measure.
For every embedding of \(k\), extend it to \(k(\alpha_1,\ldots,\alpha_f)\).
The two end coefficients bound the conjugated factor's measure from below even when the conjugated \(D\) loses stability.
Since \(C^\iota\) is monic, summing proves the claimed upper bound.

In degree two the absolute middle coefficient equals \(X\), proving necessity for this choice of degree.
In degree four the ratio \((b+2)/a=(1+w^2)/w\) recovers the direction over \(k\) when \(w\ne0\), and \(w=0\) gives the middle monomial.
A positive rescaling can clear the chosen projective denominator while preserving orientation.
The pullback is nonzero by surjectivity, and the factors \(E\) and \(D\) in every term remove the constant and top coefficients respectively.
The slit map fixes the ratio by the disk zero product \(e^{-\mu}\) and forces uniqueness at equality by the maximum principle.
Equality of the two measures therefore identifies the pulled-back direction and proves \(K\subseteq k\).

For rational descent with \(2<X<3\) the sign and norm tests leave trace one and \(YY'=1\), hence \(a=\pm1\) and \(b=3\).
At \(X=3\) one may use the quadratic with middle coefficient \(\pm3\).
Primitivity of \(lE\) makes every \((\alpha_i-\alpha_j)/l\) integral over \(\mathbb Z\).
The squared difference sums are \(4(1-6)-1=-21\) and \(2(9-2)-9=5\), both squarefree up to sign.
Thus \(l=1\), and stability forces \(D=1\).
The circle factor is integral by rationality and monicity as a divisor of \(P\).
The quartic factorization in version 9, sign change, and the quadratic root formula verify both rows for all \(e\ge1\) and all allowed integral \(C\).

### Heights and source coverage

For an irreducible monic factor \(F\) of multiplicity \(n_F\), the exterior roots contribute at most \(n_Fd_Fm(F)/\deg F\) to the height bound for the product.
Summation gives \(h(M)\le\theta\mu\) with the absolute height normalization.
Adjoining \(X\) to \(AK\) costs at most two in degree, and \(M\) satisfies \(u^2-Xu+1=0\).
Thus \([A(M):A]\le4D_A\) without any disjointness assumption.
Since \(M>1\), the rank-one theorem applies uniformly over every finite abelian \(A/\mathbb Q\) for every \(\epsilon>0\), absorbing \(4^{-1-\epsilon}\) in the constant.

The recorded editions and passages support the uses below.
I used Deninger for the measure convention, Smyth for the normalized height, and the accepted rank-one specialization of Amoroso and Masser, Theorem 2.1, credited there to Amoroso and Zannier.
I checked these source records and the hypothesis matches without rereading the original papers or auditing the external proofs.
I found no missing substantive source for these steps.
The other results of versions 2 and 9, including rational approximation and interval scale estimates, lie outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0980_v11.md#statement) | All stated projective fields, representations, embeddings and rational cases through \(X=3\). |
| [Finding](#finding) | [Field recovery](../../claims/Yin_C_G0980_v11.md#field) | Extremal multisets, fixed factors, both parts of (1) and recovery of \(T\). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0980_v11.md#descent) | Both degrees, invariant squares, reversal signs, stability, coefficients (5) and circle exclusion. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0980_v11.md#transfer) | Integrality, original and conjugate measures, quadratic necessity and converse via the pencil. |
| [Finding](#finding) | [Rational classification](../../claims/Yin_C_G0980_v11.md#small) | Trace, signs, denominators, both values of \(X\) and all realizations in (3). |
| [Finding](#finding) | [Abelian bases](../../claims/Yin_C_G0980_v11.md#relative) | All multiplicities, relative degree, uniformity in (6) and exact attainment. |
| [Finding](#finding) | [Stable transform](../../claims/Yin_C_G0980_v2.md#bound) | Formula (2), strict degree drop and closed disk nonvanishing for the normalized disk factor. |
| [Finding](#finding) | [Equality construction](../../claims/Yin_C_G0980_v2.md#equality) | Normalized circle and disk factors, sign, measure and reversal identity at positive measure. |
| [Finding](#finding) | [Interval problem](../../claims/Yin_C_G0980_v9.md#interval) | Real reciprocal targets of positive measure, positive endpoints, multiplicities and the exact ratio. |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0980_v9.md#slit) | Upper bound and uniqueness up to positive scaling from the normalized disk map. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0980_v9.md#direction) | Formula (5), attainment for \(P\) and for the real polynomial \(\Phi\). |
| [Finding](#finding) | [Square count](../../claims/Yin_C_G0980_v9.md#field) | Normalized gcd, evaluation at one, conjugate squares and their degree bound. |
| [Finding](#finding) | [Rational threshold](../../claims/Yin_C_G0980_v9.md#threshold) | Sign, trace and norm restrictions for \(2<X<3\) and the quartic equality example. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and one-variable root formula including circle roots. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height \(m(F)/\deg F\) and invariance under field enlargement. |
| [Finding](#finding) | [Amoroso and Masser](../literature/AM16/Yin_U002.md#am16-u002) | Theorem 2.1 at rank one for a nontorsion algebraic unit over varying finite abelian fields. |
