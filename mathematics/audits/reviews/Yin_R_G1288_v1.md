---
author: Yin
---

# Review of integer linear separation of relative cyclotomic norms

On 2026-12-10 at 20:54 UTC I independently checked the author's completed five-section G0147 version 36 candidate.
I did not participate in developing the candidate that I first reviewed.
I had worked on the earlier full power-value estimates and checked their exact scope again for this review.
For the subsequent check of the final paragraph I was told in advance to test the reindexing at order \(2m\) and its attribution.
I derived the identity directly and compared both cited statements, including their restrictions on sample conductors.
At 21:03 UTC I checked the revised final text after the author corrected the attribution and adopted a smaller collision budget that I had suggested during review.
The separate finding below records my participation in that numerical sharpening.

<a id="finding"></a>
## The primitive rotation norms have a common congruence and the dyadic test uses only the minimum

Factoring over every original root of \(Q\) shows that the quotient defining \(E_j\) removes exactly the rotations of order dividing \(p^{j-1}\) from those of order dividing \(p^j\), with multiplicity.
The primitive rotation product is monic, integral by monic division, and has degree \(d\varphi(p^j)\).
For \(p\nmid m\), every automorphism of the \(p^j\)-th cyclotomic field extends over \(\mathbb Q(\zeta_m)\) by the Chinese remainder theorem.
Consequently the product, including its leading-coefficient phase, is the claimed relative norm, and \((\omega,z)\mapsto\omega z^{p^{J-j}}\) traverses the primitive upper orbit exactly once.
The substitutions \(z\mapsto z^{p^J}\) and \(z\mapsto z^{p^{J-1}}\) permute the lower orbit, which proves both expressions for \(\nu_j\), the zero mean for \(r\), and telescoping.
The normalized logarithms on the upper orbit are nonnegative by the nonzero integral resultant.
Every successive coefficient difference between \(Q_l\) and \(Q_{l-1}\) is divisible by \(p^{k+l-1}\), so all \(Q_l\) reduce to \(Q\) modulo \(p^k\).
Substitution in the exact quotient identity proves the polynomial congruence before evaluation.

For a nonzero integer vector, the two cleared monomials have the same degree \(dp^J\|v\|_1\) and the same reduction modulo \(p^k\).
The largest zero modulus among the primitive rotations of \(Q\) is \(R>1\), even if some rotations coincide.
After substitution this gives the strict increasing sequence \(R^{1/p^{J-j}}\) for \(B_j\).
Its first member equals the largest radius of \(A\) and exceeds that of \(D\).
At the greatest occupied index above one precisely one monomial can have the associated largest radius.
With only index one occupied, \(AB_1\) differs from \(D\) by that same strict radius comparison.
Hence every cleared difference is nonzero and has degree at most \(BJdp^J\).
The sum of \(\varphi(m)\) over the distinct cyclotomic factors of one difference is bounded by its degree, so the claimed common budget over at most \((2B+1)^J-1\) vectors is sufficient.
At a remaining order, taking the absolute norm after division by \(p^k\) gives a primitive mean logarithm at least \(k\log p\) for the difference.
The triangle inequality costs \(\log2\) in passing to the larger of the two log moduli.
Subtracting either of their means costs at most \(\|v\|_1V_{a,m}+\sum|v_j|\nu_j\).
Their pointwise log ratio is \(\sum v_j(b_j-r)\), including when the coefficient sum differs from zero.
Nonnegativity and telescoping give the aggregate loss in the statement.

In the fixed-target construction, \(s=\min(u,\log\log(3d))\) tends to infinity under the small-measure, degree-preserving descent.
The proposed \(J\) is asymptotic to \(\log s/(2\log p)\), so both \(J\) and \(B\) tend to infinity.
One has \(Bp^J\le s/(\log s)^2\), \(BJ=o(s)\), and the logarithm of the collision factor above \(d\) is \(O((\log s)^2)=o(s)\).
Since \(\log d\) is at least of order \(e^s\), the total collision budget is \(o(d\log(2d))\).
The chosen \(p^h\) is at most \(t/(\mu u)\), while \(p^{h+1}>t/(\mu u)\).
Rounding down to a multiple of \(p^h\) therefore loses at most \(t/u\) in measure and supplies the asserted exponent digit.
The all-power descent keeps the actual degree and reciprocity after this rounding.
The square-root count for a totient budget and the elementary count of multiples of \(p\) discard \(o(M)\) orders.
Normalizing the finite harmonic bound at \(K=\lceil(2L+1)\sqrt{d\log(2d)}\rceil\) gives \(O_L(1+b\mu)\), uniformly in the exponent \(b\).
The resulting error after multiplication by the coefficient and dimension parameters is \(o(u)\) in harmonic mean.
Normalization gives the ordinary totient comparison, and the harmonic-to-counting estimate gives the natural comparison for the Markov exceptional set.
These steps use one exceptional set for all signs and vectors.

On the largest level of the coordinate sum, distinct points differ by an admissible nonzero vector with sum zero.
There are at most \(BJ+1\) levels, giving the stated cardinality.
The common \(r\) cancels, and the two directional estimates add to the claimed mean absolute separation.
The triangle inequality excludes two observables from a ball with radius \((1-\epsilon)u\) for every fixed positive \(\epsilon\) and all sufficiently large indices.
Likewise at most one individual \(b_j\) can have norm below half the uniform pairwise lower bound.
Each \(\langle b_j\rangle_m=\nu_j=o(u)\) on the retained orders, so both one-sided means of each remaining individual meet the half-scale bound.
For a cyclotomic initial polynomial of conductor prime to \(p\) and \(a=1\), powering fixes its full list, making every relative quotient equal to \(D/A\) wherever defined.
The comparison with torsion is valid even when the individual logarithms fluctuate.

For \(p=2,J=2\), the monic \(B_2\) and \(B_1\) have degree \(2d\) and differ in their greatest zero moduli \(R\) and \(\sqrt R\).
Multiplication by a monic polynomial is injective over \((\mathbb Z/2^k\mathbb Z)[X]\) by comparison of leading terms, so \(B_2-B_1\) itself has divisible coefficients.
Its leading terms cancel, leaving a nonzero polynomial of degree at most \(2d-1\).
Its primitive norm gives the lower bound \(k\log2-\log2\) for the mean maximum after the triangle inequality.
The two quantities to be subtracted from this maximum are precisely \(\nu_1,\nu_2\).
Thus the quotient involving \(Q(iz),Q(-iz),Q(-z^2)\) has the two directional bounds stated on odd conductors outside the degree budget.
For the fixed prime, rounding loses at most one additional \(\log2\) in the bound with \(v_2(a)\) in place of \(k\).
The signed error is bounded by \(V_{4a,m}\), whose harmonic mean stays bounded at the chosen target.
The exceptional set has \(o(M)\) members, including after restriction to odd orders.
Choosing the target in the interior of the proposed interval puts the minima there eventually, and a fixed positive fraction of its odd orders cannot be contained in that exceptional set.
For a root \(\alpha\) of \(Q\), the rotated roots in the primitive dyadic fiber satisfy \(y^{2^{j-1}}=-\alpha^{2^{j-1}}\).
Their monic product after substitution is \(X^{2^{J-1}}+\alpha^{2^{j-1}}\), including \(j=1\).
Multiplying over \(\alpha\) gives exactly \(B_j=(-1)^dQ_{[2^{j-1}]}(-X^{2^{J-1}})\).
At \(J=2\) the common sign cancels and the quotient of moduli is that of \(Q_{[2]}/Q\) evaluated at \(-z^2\).
Squaring permutes the primitive \(m\)-th roots for odd \(m\), and multiplication by \(-1\) maps them bijectively to the primitive \(2m\)-th roots, including \(m=1\).
On that orbit the two-polynomial case of the finite Vandermonde estimate applies with powers \(a,2a\) and with no coprimality requirement on the conductor.
Subtracting the individual signed mean from the mean maximum gives either directional logarithmic estimate.
The earlier relative Weil-height estimate requires the sample conductor to be coprime to the Frobenius prime, so it provides a precedent at a different set of conductors.
The conclusion for corrected forms with all bounded integer coefficients and arbitrary intermediate depths is additional to these pair estimates.
I found no gap in the finite arithmetic statements with the directly checked \(2d-1\) dyadic collision allowance, the conditional asymptotic construction, the reindexing, or the sufficient interval criterion.
The smaller allowance in the final dyadic section is covered by the following separate finding.

<a id="collision-budget"></a>
## The reindexed dyadic collision allowance is \(d-1\)

I proposed this numerical refinement while checking the author's reindexing and checked its final implementation.
The equality \(m(Q_{[2]})=2m(Q)>m(Q)\) makes \(Q_{[2]}-Q\) nonzero.
The leading terms cancel because the two polynomials are monic of degree \(d\).
At odd order \(m\), \(B_2-B_1=(-1)^d(Q_{[2]}-Q)(-X^2)\) vanishes at a primitive point precisely when \(\Phi_{2m}\) divides \(Q_{[2]}-Q\).
These factors are distinct, and their degrees equal \(\varphi(2m)=\varphi(m)\), including at \(m=1\).
Summing degrees gives total excluded lower totient weight at most \(d-1\), also directly from the two-member collision budget of the earlier determinant estimate.
The smaller budget preserves the exceptional density and the interval conclusion.

<a id="dyadic-collisions"></a>
## Independent check of the exceptional totient weight at odd orders

On 2026-12-10 at 21:04 UTC a separate reviewer checked the final dyadic collision estimate against the two-polynomial determinant statement.
This reviewer had examined primitive norm identities elsewhere in the family, including a radical reindexing for mixed norms, and had not proposed or developed the numerical refinement in version 36.
The assignment identified the collision budget as the target and supplied no proposed value or argument for the refinement.
For \(F=Q_{[2]}-Q\), monicity and the full powered root list give equal degrees for the two summands, while their logarithmic measures are respectively \(2m(Q)\) and \(m(Q)>0\).
Thus \(F\ne0\) and \(\deg F\le d-1\).
The primitive fourth rotations give \(Q(iX)Q(-iX)=(-1)^d Q_{[2]}(-X^2)\), and the monic second rotation evaluated at \(X^2\) gives \((-1)^d Q(-X^2)\).
For every odd \(m\), the map \(z\mapsto-z^2\) takes the primitive \(m\)-th roots bijectively onto the primitive \(2m\)-th roots, including \(1\mapsto-1\).
Consequently equality of the two polynomial values at a primitive lower point is equivalent to \(\Phi_{2m}\mid F\).
The product of these distinct factors divides \(F\) over \(\mathbb Z\), and its degree is the sum of their \(\varphi(2m)=\varphi(m)\), proving the claimed \(d-1\) allowance over all odd lower orders simultaneously.
This counts exact polynomial collisions, so the norm of the scaled difference is nonzero off the excluded set even when the moduli of the two values happen to agree at a sample.
The same allowance follows by restricting the version 24 determinant estimate to two powers \(a,2a\) and orders \(2m\), since that estimate allows even sample orders.
The version 10 relative-height estimate cited in the claim assumes the sample order is prime to the Frobenius prime and therefore provides no bound at \(2m\) with Frobenius prime two.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Sharpened collision budget](#collision-budget) | self-reviewed |
| [Independent collision check](#dyadic-collisions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Independent collision check](#dyadic-collisions) | [Final dyadic bound](../../claims/Yin_C_G0147_v36.md#dyadic) | Monic signs, odd-order orbit bijection, nonzero difference and total excluded lower totient weight. |
| [Independent collision check](#dyadic-collisions) | [Pair collision budget](../../claims/Yin_C_G0147_v24.md#determinant) | Exact numerical specialization at the upper orders with consecutive dyadic powers. |
| [Independent collision check](#dyadic-collisions) | [Relative-height predecessor](../../claims/Yin_C_G0911_v10.md#relative) | Coprimality restriction on the conductors in the height estimate. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0147_v36.md#relative) | Primitive rotations, common field, congruence and both signed mean formulas. |
| [Finding](#finding) | [Integer forms](../../claims/Yin_C_G0147_v36.md#forms) | Distinct cleared monomials, collision budget and both one-sided estimates. |
| [Finding](#finding) | [Fixed-target intervals](../../claims/Yin_C_G0147_v36.md#interval) | Growing dimension, explicit rounding, three weights and quantifier uniformity. |
| [Finding](#finding) | [Relative profiles](../../claims/Yin_C_G0147_v36.md#profiles) | Balanced coefficient levels, individual norms, metric packing and torsion scope. |
| [Finding](#finding) | [Dyadic quotient](../../claims/Yin_C_G0147_v36.md#dyadic) | Monic cancellation, original \(2d-1\) collision allowance, sufficient interval test, exact rotation signs and primitive twice-order reindexing. |
| [Finding](#finding) | [Primitive rotation product](../../claims/Yin_C_G0147_v31.md#jumps) | Factorization over the full primitive rotation fiber. |
| [Finding](#finding) | [Frobenius differences](../../claims/Yin_C_G0911_v7.md#difference) | Coefficient precision for the successive full power polynomials. |
| [Finding](#finding) | [Degree-preserving descent](../../claims/Yin_C_G0911_v1.md#digits) | Genuine reciprocal minima and exact multiplication of the measure. |
| [Finding](#finding) | [Totient counting](../../claims/Yin_C_G0147_v23.md#density) | Number of distinct orders in a degree budget. |
| [Finding](#finding) | [Conductor normalization](../../claims/Yin_C_G0147_v21.md#window) | Three ordinary, natural and harmonic comparisons on the critical window. |
| [Finding](#finding) | [Finite norm bound](../../claims/Yin_C_G0147_v6.md#harmonic) | Uniform harmonic mean for full power norms at a fixed cutoff. |
| [Finding](#finding) | [Common-window transfer](../../claims/Yin_C_G0147_v24.md#window) | Passage from small relative harmonic error to one good set for three weights. |
| [Finding](#finding) | [Two-polynomial Vandermonde estimate](../../claims/Yin_C_G0147_v24.md#determinant) | Direct finite estimate at the primitive twice-order orbit, including even sample conductors. |
| [Finding](#finding) | [Relative Weil heights](../../claims/Yin_C_G0911_v10.md#relative) | Related height result at conductors coprime to the Frobenius prime. |
| [Finding](#finding) | [Full power-value comparison](../../claims/Yin_C_G0147_v24.md#pairs) | Scope of the earlier full-value separations. |
| [Finding](#finding) | [Cyclotomic profiles](../../claims/Yin_C_G0147_v27.md#profile) | Pure torsion comparison when the prime avoids the conductor. |
| [Sharpened collision budget](#collision-budget) | [Dyadic quotient](../../claims/Yin_C_G0147_v36.md#dyadic) | Refined total excluded lower totient weight \(d-1\). |
| [Sharpened collision budget](#collision-budget) | [Two-polynomial collision count](../../claims/Yin_C_G0147_v24.md#determinant) | Distinct monic equal-degree difference and its cyclotomic degree budget. |
