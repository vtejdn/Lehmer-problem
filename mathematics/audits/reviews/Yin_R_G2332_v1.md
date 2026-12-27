---
author: Yin
---

# Independent review of the cubic congruence and derivative interpolation

## Finding

I found the statements and arguments of [C345 v998](../../claims/Yin_C_G0345_v998.md#statement) valid under the stated hypotheses.
The rational construction works in every sufficiently large degree for each fixed admissible input.
Its denominator must diverge as \(g\) tends to infinity under (2) and (5), even when the unit varies.
The estimates apply to the prescribed return and count the full primitive output after all cancellations.

Sheng Yin is the human record author.
I completed this review at 2026-12-27T15:39 UTC as a delegated AI reviewer for Yin in a fresh isolated context with no role in proof development or repair.
I checked the entire working file `mathematics/claims/Yin_C_G0345_v998.md` with SHA-256 `8B94378C75074221937EF915092B7255E13770C553E83463F2ECAEFFFC356029`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then compared the relevant decisions, source inspections and earlier findings on those inputs.
I received no proposer dialogue, defense or earlier verdict on this candidate.
This is an intermediate proof review and makes no adoption or Task completion decision.

### Powered roots and the primitive factor

The field equality at each \(n\) gives \(d\) distinct images of \(\alpha^n\).
Inversion pairs them without fixed points by nontorsion, giving even degree, constant one and reciprocity.
The sum of the positive logarithms scales by \(n\).
On shrinking strict records, the coefficient bound at multiplicative measure at most two gives finiteness at each bounded degree.
Strict decrease excludes zero roots and a factorization into lower degrees, since some factor would have positive measure at most the record.
Below \(\log 2\) both endpoints have modulus one, and Smyth's strict threshold eventually gives reciprocity.
For \(K=\mathbb Q(\alpha)\) and \(E=\mathbb Q(\alpha^n)\), all extensions of a given embedding of \(E\) have the same modulus on \(\alpha\).
Thus the unit \(\gamma=N_{K/E}\alpha\) satisfies \(m(P_1)=[E:\mathbb Q(\gamma)]m(\gamma)\), using the minimal polynomial for \(m(\gamma)\).
A proper subfield \(E\subsetneq K\) would give a lower-degree positive competitor even at equality.

The prescribed image has degree \(d\), so the reduced map is nonconstant.
Coprimality excludes common complex zeros, and joint primitivity fixes the pair up to sign.
Consequently \(V(x)\ne0\) and \(T=\prod_i(U-\alpha_i^j V)\) is a nonzero integer polynomial vanishing at \(x\).
Dividing by its positive content preserves that zero.
Monic division by \(P_q\) removes exactly one copy in (1), so all further copies remain in \(H\).

### The three rotations and the costs

Multiplying the three linear factors above \(u\) gives \(t^3-u^3\).
Monic division, reversal and rotation invariance give the asserted \(J\) and \(m(J)=2g\mu\).
Distinct cubes exclude every common root of \(Q\) and \(J\), including at inverse nodes.
The rotated factors are exchanged by conjugation of the coefficient field, so the coefficients of \(b^3Y\) are rational algebraic integers.
Grouping their exponents gives integral Laurent rows after scaling by \(b^3\).

At the three rotations of \(\beta\) the values of \(Y\) are \(L(\beta^{-1}),L(\beta),L(\beta)\), since the congruence holds also at the rotations of \(\beta^{-1}\).
Each of the two nontrivial Fourier components equals one third of the difference between the first and second values, giving both nonzero weighted rows in (3).
Orthogonality gives the mean of the three squared moduli, which agree on the circle by reality of \(L\).
This gives the sum of squares with coefficient one.

The two exponent classes of \(F\) are disjoint, so \(F\) is nonzero.
The difference \(Y(\omega t)-Y(\omega^2t)\) has the factor \(L(t)\) times the inversion-invariant difference in the proof.
The factors of \(t\) in \(F(t)/(tF(1/t))\) give exactly \(t^{-3}\) in (9).
Under \(RR^\iota=1\), multiplying the denominator on the left by \(-A_1(z)/A_2(1/z)\) gives the numerator.
Rotation invariance would imply \(L(t)L(\omega^2/t)=L(\omega t)L(1/t)\).
Specializing this polynomial identity after clearing Laurent powers gives \(L(\beta)=L(\beta^{-1})\), without dividing by a value of \(L\) at a node.

A prime dividing \(bL\) coefficientwise divides its remainder \(b\) on monic division by \(J\), contradicting minimality of the denominator.
For the two shifted rows, division by the primitive polynomial gcd preserves integrality since the reduction of a product of two primitive polynomials is nonzero modulo every prime.
The second row at \(y\) is nonzero, so cancellation of \(sG\) preserves the return.
The monomial shift has unit modulus, and cubing and rotation preserve probability arclength.
Taking logarithms of the Euclidean row bound costs \(3m_b-\log s-m(G)\), with integrable singularities even at common circle zeros before reduction.
The maximum norm is bounded by the Euclidean norm.
For each \(U-uV\), Cauchy–Schwarz adds \(\tfrac12\log(1+|u|^2)\le\tfrac12\log 2+\log^+|u|\) to the logarithmic bound.
Summing and subtracting \(\log c\) gives (10), then (4) by nonnegativity of the removed costs.
The remaining measure is at most \(3d m_b+(d/2)\log 2-2g\mu\).

### Length, thresholds and degree

The polynomial \(P_n\) supplies an annihilator, so the positive integer lengths have a minimum \(\lambda_n\ge2\) since a monomial cannot vanish there.
Taking the integer budget \(L=\lambda_n\) in v208 (1) gives both inequalities (11) under the field equality at that exponent alone.
Their constants are independent of degree, measure and unit.
For any integer presentation, \(AV=BU\) gives \(A(x)=\alpha^jB(x)\) even if both entries vanish.
Since \(0<j/e<q/e\), the two supports in the relation at \(\alpha^e\) are disjoint, giving length exactly \(S\).
The embedding sending \(\alpha\) to \(\alpha^{-1}\) gives \(A(x^{-1})=\alpha^{-j}B(x^{-1})\).
When \(RR^\iota\ne1\), the nonzero difference \(AA^\iota-BB^\iota\) vanishes at \(x\) and has length at most \(S^2\) by convolution.
Shifting it to a polynomial preserves that length.
This verifies \(\Lambda\le S\) without the evaluability hypothesis used in v994.
The stricter \(S<\lambda_q\) already precludes \(B(x)=0\).

For \(g\to\infty\) with \(g\mu=O(1)\), we have \(\mu\to0\), so a bounded-degree subsequence would contradict finiteness at bounded measure.
A bounded subsequence of \(M\) would therefore meet the two fixed ceilings and eventually the degree threshold of v993, Theorem 1, with source \(P_g\).
The resulting bounded \(S\) is eventually below \(\lambda_{3g}\) and contradicts \(\lambda_g\to\infty\).
For integral \(L\) a bounded \(m(L)\) would give precisely this bounded \(M\) by (4).

For v995 the source is \(P_j\), with total measure \(j\mu\) and \(\delta=D_j^{-1/2}\).
Its upper estimate holds for every \(M\) at sufficiently large \(D_j\).
The constants in v995 can be chosen with \(aC<1/2\), and only the branch \(M\le a\log\log D_j\) uses its presentation in (2).
Taking two logarithms of \(\Lambda\le S\le\exp(\exp(C(1+M)))\) is legitimate since \(\Lambda\ge2\).
The other branch gives the first entry of the minimum directly.
This proves (6), and substitution of \(e=g\), \(RR^\iota\ne1\) and (4) gives (12) with the error subtracted.

When \(q\to\infty\) and \(q\mu=o(d)\), a bounded-degree subsequence would force \(\mu\to0\) there, again impossible.
Replacing \(j\) by \(q\) in the denominator of \(D_j\) gives a uniform lower bound tending to infinity.
By (11), either \(e\to\infty\) or eventual failure of the reciprocal identity forces \(\Lambda\to\infty\).
Subtracting \(q\mu/d=o(1)\) preserves divergence in (1).
At every degree the two individual length bounds of C147 v203 sum to at most twice its bound, absorbed by increasing the absolute constant since \(h\ge0\).
Thus \(\lambda_g\le S\) and \(h\le3m_b\) give (7) with no threshold on \(D_g\).
From (11), \(\log Z_g\le O(1)+4\log\lambda_g\), so \(\log\log Z_g\le\log\log\lambda_g+O(1)\), including \(g=1\).

In (13), both shifted rows use exponents of \(Y\) translated by \(n\), hence lie in degrees zero through \(3n\).
The first vanishes at \(\beta\) and the second does not, giving the required integral divisibility and nondivisibility by \(Q\).
At each point of the circle, \(\max(|X_1(t)|,|X_2(t)|)\le\sqrt2\,b^3\prod_{l=0}^2 |L(\omega^l t)|\) by (3) and the two-term Cauchy–Schwarz inequality.
The resulting bound on the joint height is \(3m_b+\tfrac12\log2\).
For any \(p^v\mid g\), all tower levels above \(\alpha^{g/p^v}\) have degree \(d\), including level zero.
At level \(v\), the polynomial is \(Q\), and C147 v225 allows \(k=1\) even with higher multiplicity or common factors.
Both factors on the left of its inequality are nonnegative, so replacing the degree cost by \(6n/d\) and the height by its upper bound gives (13).

### Derivative interpolation after cancellation

C345 v360 has an open selected decision and states its construction for odd exponents.
I used its interpolation display only for provenance.
For every \(q\ge2\), v998 derives the formula directly with weights \(\alpha_i^j\), reversing the overall sign of the numerator in v360.
Galois invariance and integrality give integer coefficients, and evaluation at \(y_i\) leaves only the term \(\alpha_i^r P_q'(y_i)\).
The derivative is nonzero at every node, so no common factor cancels a node.

In the reversal of formal degree \(d-1\), the product omitting \(y_i\) gains \(-1/y_i\).
Inversion of the indices therefore gives \(-W_{q-r}\), even if the actual degree drops.
The diagonal terms in (14) cancel since \(x_iw_i=y_i\).
The two cross terms for each pair give \(y_i+y_l-x_iw_l-x_lw_i=(x_i-x_l)(w_i-w_l)\).
At a node of maximal modulus, division by \(y_i-y_l\) gives exactly the indicated summand.
Degree preservation at \(j,q-j,q\) excludes all three singular cases in the displayed fractional identity.
For tied moduli the real part is zero, and for a smaller modulus it is positive since the reciprocal of a number of positive real part has positive real part.
There is a smaller modulus by \(\mu>0\) and the unit product.
Thus the residue cannot vanish, including for \(q=2\) and for \(2j=q\).
This disproves the reciprocal identity in the function field, which is unchanged by reduction.
The common bound \(\Lambda\ge\sqrt{\lambda_q}\) and the uniform lower bound on \(D_j\) give both divergences simultaneously for all \(j\) after removing pullback content.

### Rational polynomials and the endpoint conditions

At zero the series for \(E\) sums to \(4-1=3\).
Uniform convergence on the disk, correction of that constant and rational approximation of the other coefficients give arbitrarily small uniform error.
Multiplication by the fixed bounded \(J\) preserves convergence, so the positive minimum modulus of \(\exp((\log 4)J)\) ensures zero exclusion for \(A\).
Reciprocity permits the product over \(1-\gamma t\), and reflection of each exterior \(\gamma\) extracts exactly its modulus on the circle.
Each reflected factor in \(JD_r\) costs at most \(r^{-1/2}\) by the squared identity, even for a circle root.
There are \(2d\) factors, so the bound is \(e^{m(J)}r^{-d}/2\).
The strict hypothesis permits \(r<1\) close enough to one for this to be less than one.
For that fixed \(r\), conjugate pairing gives real coefficients and uniform geometric convergence.
The positive minimum modulus of \(D_r\) and the strict margin in (15) survive rational polynomial approximation with constant \(1/2\).

Now \(B(0)=2\), and \(N>\deg B=2d+\deg A+\deg D\) ensures that the reversed term is polynomial, divisible by \(J\) and zero at zero.
It gives leading coefficient two while \(A\) supplies constant four.
On the boundary reality gives \(|t^NB(1/t)|=|B(t)|<|A(t)|\).
Both summands are entire, so Rouché gives the same interior zero count for \(A\) and \(L_N\), namely zero, and the same strict inequality excludes boundary zeros.

Multiplying equality at \(u,u^{-1}\) by \(u^N\) gives (16) with constant term \(-B(u)\).
At least one of the two arguments lies in the closed disk and both avoid the zeros of \(J\), so the two extreme coefficients cannot vanish together.
This includes the case of a linear or constant equation and the case \(|u|=1\).
Nontorsion makes \(N\mapsto u^N\) injective.
With \(A,D\) fixed, the union of excluded degrees has size at most \(2d\), so a single threshold works for every conjugate of this input.

Condition (5) alone gives \(m(L)=\log4\) by the root product.
The primitivity argument for an integral solution also uses the congruence in (2).
For example, \(4+2t\) satisfies (5) alone and has content two.
Under both conditions a rational splitting into positive degrees yields integer factors by primitivity.
Each absolute constant exceeds its absolute leading coefficient, so leading moduli two and one force constant product at least six.
Monic division also gives the asserted integral \(K\) with constant three and leading coefficient two.

The term \(3d\log b\) is the cost in the upper estimate before cancellation.
The necessity of growing \(b\) follows separately from (7), (11) and \(m_b=\log4+\log b\).
For a fixed input the construction even allows a common denominator for all large \(N\), by clearing the coefficients of \(A,B\) together.
On shrinking records the largest eligible dyadic \(g\) eventually satisfies \(1/(6\mu)<g\le1/(3\mu)\), giving \(2g\mu\le2/3<\log2\).
This supplies rational solutions, while any deduction of integral solutions along such records would contradict (7).
For example, \(1/R_j\) is defined at \(x\) and takes the distinct value \(\alpha^{-j}\), another root of \(P_j\), so divisibility by \(P_q\) alone cannot specify the image.
The estimates leave bounded primitive cost per source root undecided for other maps with \(RR^\iota=1\) and bounded \(\gcd(j,q)\).

### Sources and limits of verification

I found the recorded source evidence sufficient for the uses here.
I accept Den09, arXiv:0905.0604v1, §1, pp. 1–2, for total logarithmic measure with probability arclength, including the leading scalar and integrable circle zeros.
The questioned normalized height sentence is unused.
I accept Hay59, TIFR electronic edition, Part I §1.2, (1.2), p. 4, for centered Jensen with \(L(0)=4\).
The malformed general display is unused.
I accept Sha23, Princeton notes of May 14, 2023, Corollary 7.44, p. 83, for the strict disk comparison above.
For the record implication I checked the strict multiplicative threshold in Smy71, printed p. 169, for the monic irreducible minimum with root distinct from zero and one.
I used the local source inspections without reopening the publications or independently auditing the external proofs.

After the initial checks I verified the selected decisions and compared [R1890](Yin_R_G1890_v1.md#finding) on strict records and [R1610](Yin_R_G1610_v1.md#finding) on joint normalization.
I compared [R562 v208](Yin_R_G0562_v208.md#short-power-exponent) on the uniform exponent bound and [R2329](Yin_R_G2329_v1.md#finding) on the transfer with evaluable rows.
I checked the primitive presentation thresholds against [R2326](Yin_R_G2326_v1.md#finding) and [R2330](Yin_R_G2330_v1.md#finding), including the possibility of common factors.
I checked [R1480](Yin_R_G1480_v1.md#finding) at its normalized arclength restriction and [R2033](Yin_R_G2033_v1.md#finding) for the tower inequality with arbitrary cofactors.
I used the established inputs at these interfaces and did not repeat a recursive review of their entire dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v998 origin](../../claims/Yin_C_G0345_v998.md#origin) | I checked the mathematical description of the two constructions and the stated costs. |
| [Finding](#finding) | [C345 v998 statement](../../claims/Yin_C_G0345_v998.md#statement) | I checked the input class, returns, normalizations, quantifiers and conclusions (1)–(8). |
| [Finding](#finding) | [C345 v998 sections](../../claims/Yin_C_G0345_v998.md#sections) | I checked the three rotations, the Laurent rows, (3) and the contradiction from (9). |
| [Finding](#finding) | [C345 v998 primitive](../../claims/Yin_C_G0345_v998.md#primitive) | I checked denominator minimality, both row cancellations, integrability and the full cost in (10). |
| [Finding](#finding) | [C345 v998 length](../../claims/Yin_C_G0345_v998.md#length) | I checked (11), transfer through vanishing common factors and the bounded source argument. |
| [Finding](#finding) | [C345 v998 bounds](../../claims/Yin_C_G0345_v998.md#bounds) | I checked both threshold branches, (6), (7), (12), the explicit growth estimate and uniform limits. |
| [Finding](#finding) | [C345 v998 degree](../../claims/Yin_C_G0345_v998.md#degree) | I checked the two shifted supports, height, multiplicity and constants in (13). |
| [Finding](#finding) | [C345 v998 derivative](../../claims/Yin_C_G0345_v998.md#derivative) | I checked the weights, reversal, residue in (14), tied moduli and uniformity after reduction. |
| [Finding](#finding) | [C345 v998 disk](../../claims/Yin_C_G0345_v998.md#disk) | I checked both rational approximations, (15), the reversed polynomial and simultaneous exclusion in (16). |
| [Finding](#finding) | [C345 v998 endpoints](../../claims/Yin_C_G0345_v998.md#endpoints) | I checked the measure, integral factorization, denominator growth and the implications for strict records. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict degree comparison in (9), eventual reciprocity and the norm argument for every power. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the jointly primitive coprime pair and the full polynomial with its positive content removed. |
| [Finding](#finding) | [C345 v208 statement](../../claims/Yin_C_G0345_v208.md#statement) | I applied (1) at the minimum integer length with field equality for each relevant exponent. |
| [Finding](#finding) | [C345 v994 statement](../../claims/Yin_C_G0345_v994.md#statement) | I checked the evaluability and joint budget required for (5). |
| [Finding](#finding) | [C345 v994 transfer](../../claims/Yin_C_G0345_v994.md#transfer) | I compared the disjoint supports and the inverse embedding in (5) and (8) with the direct argument in v998. |
| [Finding](#finding) | [C345 v993 statement](../../claims/Yin_C_G0345_v993.md#statement) | I checked the two fixed ceilings and the uniform length conclusion of Theorem 1 for the source at exponent \(g\). |
| [Finding](#finding) | [C345 v995 statement](../../claims/Yin_C_G0345_v995.md#statement) | I checked the unconditional upper estimate (1) at large \(D\) and the threshold for the joint presentation in (2). |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | I used the two length bounds in (1) at the joint height for probability arclength without a degree restriction. |
| [Finding](#finding) | [C147 v225 statement](../../claims/Yin_C_G0147_v225.md#statement) | I checked the logarithmic maximum defining the pair height. |
| [Finding](#finding) | [C147 v225 cost](../../claims/Yin_C_G0147_v225.md#cost) | I checked the admissible triple in (1) with prescribed multiplicity one and the normalized sum of degrees. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | I used Theorem 1 (2) at level \(v\) for every indicated prime power divisor. |
| [Finding](#finding) | [C345 v360 interpolation](../../claims/Yin_C_G0345_v360.md#interpolation) | I compared the sign and node weights for attribution only and checked the general identity directly in v998. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, total root formula, circle singularities and Laurent shifts in §1. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 for the open disk count under strict comparison of the two polynomial terms. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) with a nonzero constant and no zeros in the closed disk. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold used within the record argument in C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the unit's edition identification and the scope of the coefficient lemma qualification for that threshold. |
