---
author: Yin
---

# Independent review of pairwise resultants and simultaneous reductions in C147 v278

## Finding

At 2026-12-20T22:39 UTC I found [Theorem 1](../../claims/Yin_C_G0147_v278.md#statement) and [Theorem 2](../../claims/Yin_C_G0147_v278.md#reductions) supported under the stated tower and strict price hypotheses.
I found no proof gap or unresolved mathematical premise in their derivation.
One wording qualification concerns irreducibility in the power operation below.

I reviewed for Sheng Yin in a fresh isolated Codex context with no role in developing or repairing the proof.
I checked the entire 322-line working file before any decision append, of length 19,315 bytes and SHA-256 `6B74B0F974A29844A6B6B8D3B5C5FD8A2C66360EC5E438A7E759E2A9172D3FEB`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical texts before consulting assessment histories and earlier review findings.
I then checked the selected decisions, finding relationships, exact bindings and source limits for the uses below.

### Strict witnesses and finite approximation

The full degree hypothesis makes the powering maps injective on the conjugates of the unit at every positive exponent.
The conjugates remain closed under inversion, so \(F\) is monic reciprocal irreducible of degree \(d\) and satisfies the hypotheses for the strict lattice with \(x=1+X_0\).
The integer degrees below \(aW\) are precisely those below \(\lceil aW\rceil\).
The circle mean gives \(b\ge m(F)\ge1\), and \(s>b\) supplies a witness even if the infimum is unattained.
Removing factors \(X\) preserves the length and decreases the degree, so omitting \(X\) leaves the infima used here unchanged.
One witness bounds all the infima \(t_R\) from above, giving finite support and \(T(\mathcal T)<W\).
Additivity with nonnegative contributions from integral content and any extra copies of \(F\) gives \(m(B)\le m(G)/a<s\).
For the preceding \(\lfloor j/2\rfloor\) levels in \(\mathcal E_j\) the weighted estimate of v252 costs \(O(j)\) and each index weight is at least \(j/2\).
On the other part every factor has measure per degree at least \(1/d\) by the unit rotation calculation.
These give the two \(O(d)\) contributions in v266 (1).

At a tested nonzero algebraic point its root multiplicity equals the order of its primitive minimum by separability.
Increasing the exponent to the actual order at \(F\) preserves both strict inequalities and leaves all other ratios between their infima and their former values.
Raising to common exponent \(a_0\) preserves those ratios, with a positive common length margin by finiteness.
At each point the coefficient of the least Taylor order in the proposed sum is a nonzero polynomial in the integer parameter of degree at most \(k-1\).
The union of the forbidden sets has size at most \((k-1)\) times the test size, independently of \(n\).
The bounded choice of parameter gives a fixed length multiplier absorbed by \(\exp(na_0\sigma_0)\) for large \(n\).
The degree stays strictly below \(na_0 D\), and success at one point already excludes the zero polynomial.
This also covers a test consisting solely of conjugates of \(F\).
The resulting ratios realize the list minima simultaneously, so one sufficiently large \(n\) for each decreasing tolerance suffices at fixed input.

### Powered factors and the two rows

The rotation product is integral by Galois invariance and integrality of roots of unity.
Reduction at a prime above any rational prime preserves a nonzero product for primitive input since the rotations are units.
It follows that both this product and the powered polynomial are primitive.
The single-orbit conclusion at line 151 uses irreducibility of \(R\), as holds for every factor of \(B\) including \(F\).
Taken for arbitrary primitive polynomials it would be false already for \((X-1)(X-2)\) at \(h=1\).
All uses of \(Q_R\) are on irreducibles, where conjugacy gives equal fiber size \(e_R\), and primitivity and positive leading coefficient give \(R_{[h]}=Q_R^{e_R}\) exactly.
In particular \(e_F=1\) and \(Q_F=P_{j+i}\).
For a general witness the proof uses the powered root list with multiplicities, integrality, degree and length, all valid without irreducibility.

For nonempty positive support, all preimages of it and its negative form a finite test.
The normalized orders of the powered witnesses there converge by summing over each fiber.
Primitive gcd cancellation leaves integral coprime rows.
The normalized order at \(y\) in the first residual row is the positive part of the difference of the original normalized orders at \(y\) and \(-y\), and equals the normalized order at \(-y\) in the second residual row.
Zeros at zero cancel, and positive limiting weight ensures a positive degree sum eventually.
This sum is at most \(2aD\).
Before cancellation the logarithmic maximum is at most \(haC\) by the rotation product length bound.
Cancellation subtracts the log modulus of the gcd almost everywhere.
Its circle mean is nonnegative even with boundary zeros or powers of \(X\).
Thus the integrated Sylvester estimate gives at most \(2ha^2DC\) for the residual log absolute resultant.
The positive support is invariant under algebraic conjugation and disjoint from its negative.
Each retained ordered pair therefore gives a nonzero integral resultant, and omitted factors including contents contribute nonnegative logarithms.
Division by \(a^2\) and passage to the limit in this fixed finite sum give (6), with the empty case immediate.

### Uniform degree on good scales

For a fixed root \(\xi\) of \(F\), the preimages of \(-\xi^{2^i}\) are exactly its rotations by roots of unity of order \(2^{i+1}\).
An intersection from different conjugates would give a torsion quotient, contradicting full degree at a suitable power.
For the same conjugate the exact orders distinguish the indices.
Each rotated root is a unit, and raising to the rotation order gives the same powered orbit as for \(\xi\), with uniform fiber sizes in each list.
Its minimum thus has measure per degree \(m(F)/d\).
The weights over the \(d\) conjugates agree, giving \(m(F)\sum_i B_i(-\xi^{2^i})\le m(B)\le C\) without double counting.
A bad index requires a term strictly greater than \(1/2\) since \(B_i(\xi^{2^i})\ge1\).
This gives the claimed exception count and leaves a good index when \(m>2C\).

Failure of a uniform lower bound in (7) gives a sequence with \(j\to\infty\), \(n(u_i)/W\to0\) and one fixed good index by finiteness.
For \(S=A_h-A_{2h}\), splitting the \(2h\) rotations into the two fibers gives the coefficient \((B_i(z^h)-B_i(-z^h))/(2h)\).
Each fiber has \(h\) points, so each sign has degree \(n(u_i)/2\).
Primitive factorization of both products leaves no unaccounted logarithm of a scalar.
Multiplication by \(4h\) gives \(\lambda=2u_i(P_{j+i})\ge1\), \(q(Z)=0\) and combined degree at most \(4h n(u_i)=o(W)\) for the remaining lists.
Their measures are each at most \(4hC\) by domination by the corresponding uncancelled list.

For \(0\le\eta\le D\sigma\), rotation averages preserve mass and contract the density supremum and the square root of the energy.
Consequently \(\nu=2D\sigma+S^*\eta\) is positive of mass \(2D\) with \(E(\nu)\le4E(\eta)\).
The density in v269 (11) has energy at most \(2WC\) at the actual strict infima.
Polarization of the logarithmic kernel identity and Cauchy–Schwarz apply since the bounded densities make the mixed logarithmic integral absolutely convergent.
Integrating (11) against \(\nu\) and subtracting \(2D m(B)\ge0\) gives
\[
 4h\int Sg_B\,d\eta\le 4h\big(2DC+\sqrt{8WC E(\eta)}\big).
\]
This gives v269 (6) uniformly since \(W\le D\) and \(h\le 2^{m-1}\).

The rotations at levels at least \(j\) in \(U\) cost at most \(d m(U)\) in degree.
At the earlier levels \(U\le 4h A_h B\) and the normalized orders of \(J\) dominate those of \(h A_h B\).
The extra factor \(G\) ensures \(F^a\mid J\), and v252 permits additional copies.
Its degree charge is at most \((1+h)(1+X_0)\) and its length charge lies between \(1\) and \((1+h)C\).
The first estimate in v252 (4) has no further smallness hypothesis, so the weighted earlier sum is \(O_{m,C,c_2}(j)\).
The factor four in the comparison and \(k+1\ge j/2\) on the required range give degree \(O(d)\) there.
Thus v269 (5) holds through \(\lfloor j/2\rfloor\to\infty\).
The signed proposition excludes the sequence even with varying lists and arbitrarily small positive \(s-b\).

### Selection and reductions

Summing \(e_R a_R\) at each \(Q_R=Q\) gives \(u_i(Q)\), and \(e_R n_Q=n_R\) preserves the total degree.
Multiplicativity gives both fiber factors in (8).
Keeping the row of \(P_{j+i}\) in (6) costs at most a factor two by goodness, yielding (9) independently of the size of \(a_F\).
Disjoint signs give all required coprimalities, including the diagonal and the comparison with \(F\).

Since \(d/W=1/X_0\to0\), removing \(F\) and the exceptional list costs \(o(W)\).
The small ratios cost at most \(\rho W\) in the \(a_R\) weights, and on the remainder the costs of restoring \(t_R\) are at most \(\rho^{-2}\) and \(\rho^{-1}\) in (8) and (9).
Here \(D/W\to1\), so the latter estimate has scale \(W\).
Rows exceeding \(K n_R\) cost at most \(2hDC/(\rho^2 K)\) in compulsory degree, and factors with \(m(R)>Kn_R/W\) cost at most \(CW/K\).
The positive degree left by the ratio test implies \(N_s>0\) in v259 (6).
With \(\epsilon=s-b\) the logarithm in the cutoff is positive for large \(j\) since \(0<\epsilon\le C\).
The full squarefree degree bound makes the small weights cost at most \(2\rho' w(s)\le2\rho' W\).
Choosing \(\rho\) small, then \(K\) large and \(\rho'\) small preserves a fixed positive fraction of \(W\) independently of \(\epsilon\).
All summands are nonnegative, so the bounds persist simultaneously on the same family.

The homogeneous Sylvester map has size \(n_A+n_B\), with determinant the ordinary resultant up to sign.
Both reductions are nonzero by primitivity, and divisibility by their homogeneous gcd imposes codimension \(\gamma_p\) in degree \(n_A+n_B-1\).
Subtracting lifts of combinations of independent columns gives at least \(\gamma_p\) columns divisible by \(p\) without changing the determinant.
Only primes dividing the nonzero determinant contribute, so (10) gives (3) directly from the row bound without using an upper bound on \(t_R\).

At two all dyadic rotations reduce to one and substitution of \(X^h\) is injective over the residue field.
The powered reduction equals the original, also after homogenizing in the original degree, and the sign disappears.
Thus the diagonal contributes \(t_R n_R\log 2\), giving the pending upper bound, and every full homogeneous divisibility in the example contributes the same degree \(n_R\).
Over the algebraic closure, counting each projective root through its successive multiplicities includes zero and infinity.
Summing the layer weights gives \(T(\mathcal U)\), and summing their squares counts pairwise minima of multiplicities, bounded by a constant times \(T(\mathcal U)\) by (3) after weighting the rows.
The number of occupied layers is the sum of the maximum multiplicities, exactly \(L_2(\mathcal U)\).
Cauchy–Schwarz gives (4) for every nonempty subfamily, and both sides vanish for the empty one.

### Evidence and limits

I used the selected independent findings only at the interfaces below.
The mathematical prefixes of C147 v252, v254, v255, v259, v269 and v275 match their recorded SHA-256 values through lines 521, 432, 400, 363, 408 and 480 respectively.
For v266 I reproduced the R2090 digest through line 391 by omitting in memory only the final empty TeX group on line 54 identified in its decision.
That spacing change leaves the exceptional set unchanged.
I checked the current analytic inequality and determinant argument of C345 v366 directly.
I used the retained source inspections at their recorded depths without a new audit of the original publications or of all transitive proofs.
The strategy reference is motivational and was outside the review inputs.

This is an independent key-step review with no adoption or completion decision.
The family may vary with the index, tower input and strict threshold.
The argument gives no linear bound for the entire compulsory set, no existence of the assumed price regime and no resolution of either alternative for positive total logarithmic Mahler measure over all nonzero integer polynomials.
A full-chain completion review lies outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original normalization and separate key-step and full-chain obligations only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the active question and unrestricted alternatives only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both total measure alternatives as scope limits only. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v278.md#origin) | Comparison with the powered rows in v275 and the role of v269, without independent verification of development history. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v278.md#statement) | All tower and witness hypotheses, exceptional factors, scale count, uniformity, weights, measures, nonvanishing and (1)–(2). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v278.md#reductions) | Original degrees, homogeneous gcd and lcm, all rational primes, simultaneous subfamilies, (3)–(4) and the divisibility example. |
| [Finding](#finding) | [Finite approximation](../../claims/Yin_C_G0147_v278.md#approximation) | Single witness bound (5), exact exponent, all finite nonempty tests, strict margins and simultaneous normalized limits. |
| [Finding](#finding) | [Interaction](../../claims/Yin_C_G0147_v278.md#proof) | Primitive products, irreducible orbits, both residual rows, omitted factors and ordered sum (6), including empty support. |
| [Finding](#finding) | [Good scales](../../claims/Yin_C_G0147_v278.md#scales) | Disjoint rotations, exception count, signed degrees, energy, both exceptional lists and uniform contradiction proving (7). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0147_v278.md#selection) | Pushforward, (8)–(9), both row scales, all losses and order of choices on a common family. |
| [Finding](#finding) | [Homogeneous common divisors](../../claims/Yin_C_G0147_v278.md#local) | Sylvester rank and valuations in (10), dyadic reduction, diagonal, full divisibility and all projective multiplicity layers. |
| [Finding](#finding) | [Remaining obstruction](../../claims/Yin_C_G0147_v278.md#scope) | Dependence of the selection, possible sparse overlaps and absence of an unrestricted conclusion. |
| [Finding](#finding) | [v269 tower](../../claims/Yin_C_G0147_v269.md#statement) | Power stability, strict bounds, degree scale and compatibility of the exceptional list after omitting the zero-root factor. |
| [Finding](#finding) | [v269 signed proposition](../../claims/Yin_C_G0147_v269.md#lists) | List measure (4), signed pairing and all simultaneous hypotheses and quantifiers of (5)–(6). |
| [Finding](#finding) | [v269 contradiction](../../claims/Yin_C_G0147_v269.md#proof) | Variation on the finite box, negative list allowance and contradiction by the matrix bound for arbitrary prescriptions. |
| [Finding](#finding) | [v269 operations](../../claims/Yin_C_G0147_v269.md#operators) | Products and lengths in (10), equilibrium bound (11) and adjoint estimates for the two averages used here. |
| [Finding](#finding) | [v269 rotations](../../claims/Yin_C_G0147_v269.md#rotation) | Monicity, uniform conjugate fibers and measure per degree for rotations at and above the designated level. |
| [Finding](#finding) | [v266 exceptional set](../../claims/Yin_C_G0147_v266.md#statement) | Both parts of the exceptional set and the upper bound in (1) with the fixed comparison constants. |
| [Finding](#finding) | [v266 threshold proof](../../claims/Yin_C_G0147_v266.md#threshold) | Weighted earlier orders and unit rotations in the exceptional upper estimate. |
| [Finding](#finding) | [v266 prescription bound](../../claims/Yin_C_G0147_v266.md#matrix) | Range and conclusion of (4) as used inside the signed proposition. |
| [Finding](#finding) | [v266 decision](../../claims/Yin_C_G0147_v266.md#decision-degree-beyond-the-power-comparisons) | Recorded spacing difference and selection of R2090. |
| [Finding](#finding) | [v275 projective conventions](../../claims/Yin_C_G0147_v275.md#statement) | Original-degree binary forms, geometric multiplicities and empty maximum only. |
| [Finding](#finding) | [v275 comparison](../../claims/Yin_C_G0147_v275.md#single) | Powered rows and sign cancellation as antecedents only, without invoking the single-factor estimate. |
| [Finding](#finding) | [v254 strict lattice](../../claims/Yin_C_G0147_v254.md#statement) | Ceiling, normalization, allowed cofactors and separate infima. |
| [Finding](#finding) | [v254 common exponent](../../claims/Yin_C_G0147_v254.md#proof) | Finite choice of witnesses and common powering with slack, with the Taylor test checked separately in v278. |
| [Finding](#finding) | [v254 count](../../claims/Yin_C_G0147_v254.md#count) | Positive attained count in (4) at fixed strict threshold behind v269 (11). |
| [Finding](#finding) | [v255 pair kernel](../../claims/Yin_C_G0147_v255.md#energy) | Identity (6), polarization, positive frequencies and absolute integrability for bounded densities. |
| [Finding](#finding) | [v255 equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Prescribed positive mass and contact inequalities (7)–(8) behind the signed estimate. |
| [Finding](#finding) | [v255 density](../../claims/Yin_C_G0147_v255.md#density) | Domination by probability arclength times the degree bound and contact on the support. |
| [Finding](#finding) | [v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Coordinate variations and the energy relation at the strict infima. |
| [Finding](#finding) | [v255 tests](../../claims/Yin_C_G0147_v255.md#two-sided) | Density and charge in (5) for the actual optimizer. |
| [Finding](#finding) | [v252 earlier orders](../../claims/Yin_C_G0147_v252.md#statement) | First estimate of (4) at two, both normalized charges and extra powers of the designated factor. |
| [Finding](#finding) | [v252 mixed resultants](../../claims/Yin_C_G0147_v252.md#proof) | Earlier index weight from (7) in the unequal-power comparison. |
| [Finding](#finding) | [v252 weighted estimate](../../claims/Yin_C_G0147_v252.md#multiplicities) | Two telescopes and the independence of the first estimate from the additional exponent condition. |
| [Finding](#finding) | [v259 hypotheses](../../claims/Yin_C_G0147_v259.md#statement) | Reciprocal minimum, positive measure and the same strict degree allowance. |
| [Finding](#finding) | [v259 cutoff](../../claims/Yin_C_G0147_v259.md#rank) | Full product in (6) at the actual positive slack, without any endpoint limit. |
| [Finding](#finding) | [v259 count tests](../../claims/Yin_C_G0147_v259.md#proof) | Density and equality on the whole squarefree product in (9) used in the cutoff proof. |
| [Finding](#finding) | [v259 squarefree estimate](../../claims/Yin_C_G0147_v259.md#product) | Discriminant bound, rank chord and strict constant in (6) for the entire product. |
| [Finding](#finding) | [C345 v366 integral inequality](../../claims/Yin_C_G0345_v366.md#statement) | Coprime complex rows with positive degree sum and normalized Haar measure in (1) only. |
| [Finding](#finding) | [C345 v366 boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Exterior roots and analytic multiplier in the strictly positive case. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Column dimensions, determinant normalization, truncated multiplication and limiting integral. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm with multiplicities and leading coefficient, excluding the disputed height normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, proof and centered corollary (1.2) after removing powers of X, including boundary zeros despite the display errors. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 conventions with the explicit product normalization of U001, without using a congruence theorem. |
| [Finding](#finding) | [R2093](Yin_R_G2093_v1.md#finding) | Independent coverage of v269 signed lists, proposition, rotation products, actual energy estimate and rotation multiplicities. |
| [Finding](#finding) | [R2090](Yin_R_G2090_v1.md#finding) | Independent coverage of v266 exceptional estimates and the matrix input at the verified spacing difference. |
| [Finding](#finding) | [R2100](Yin_R_G2100_v1.md#finding) | Independent coverage of v275 projective definitions and powered-row comparison only. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 common exponent, strict lattice and count at positive slack. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 pair identity, equilibrium, density and variation at the actual infima. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of v252 mixed valuations and unconditional weighted earlier sum. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent coverage of v259 full squarefree product and strict cutoff, separate from the later capacity argument. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of the analytic inequality, boundary factor and exact Sylvester coefficient in C345 v366. |
