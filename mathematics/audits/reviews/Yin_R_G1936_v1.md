---
author: Yin
---

# Trace congruence for two powers and the lower bound on the last seven digits

<a id="finding"></a>
## Independent whole-proof finding on C926 v49

At 2026-12-15T17:43 UTC I completed the mathematical review for Sheng Yin of the [working text](../../claims/Yin_C_G0926_v49.md#statement) before any later assessment append.
I verified SHA-256 `D1E5413CAC67FD487918D0F9A080E353980F257110AB6D95678CB430E90674F0` before reading the claim.
I was a separate reviewing agent outside proof development, with no collaborator dialogue, author defense or role in a repair.
I received the assignment, fixed locator, digest and Task constraints.
I examined the statement, argument and necessary mathematical inputs and formed my first findings before reading the dependency verdicts.
I then compared the applicable decisions, review evidence and source inspections and checked the symmetric-polynomial reference below.
I found no local erratum affecting these inputs.

**The whole argument supports the stated estimates, example and conditional implications.**
The upper bound (17) and the analogous bound for the perpendicular variances remain unproved.
This finding covers the specified text only and makes no Claim or Task decision.

### Orders, coordinates and probabilities

Preservation of degree makes the powers of the original conjugates the complete lists without repetitions.
Inversion pairs them without fixed points, and the sums of positive log moduli are \(a\mu\) and \(2^ha\mu\).
In coefficient coordinates squaring the roots has entries \(c_i^2+2H_i(c)\) with integral \(H_i\).
It fixes integral inputs modulo two and gains one digit on differences already divisible by two.
At step \(j\) the exponent has valuation \(2k-1+j\), giving the claimed modulus \(2^{2k+j}\) even with repeated residue roots.
Monic division now identifies the two quotient rings by the generator class, hence also the inverses, trace classes and multiplication actions.
The original companion column contains the negatives of all nonleading coefficients, so its restriction to the \(n\) free reciprocal directions has zero kernel.
This verifies the arithmetic input requirement without inferring recovery from reduced observations.

The inversion automorphism fixes the trace field and moves the generator, whose quadratic equation gives degree two over that field.
The equation and integral inverse give the direct sum \(O=R\oplus\beta R\).
Multiplication sends \((U,V)\) to \((-V,U+\tau V)\), giving both equalities in (4) and index \(2^{bn}\) even at \(b=0,2k\).
The numerator tests \(V\), the denominator tests \(U\), and the ratio at consecutive levels gives the stated conditional probabilities since the metric remains fixed.
Zero has positive mass in every event and \(TO=O\), so the logarithms exist and \(D_0=0\).
The direct sum embeds \(R/2^{2k}R\) into the reduced order with its trace power basis.
Conditional on the preceding divisibility, summing the binary characters gives \(2^n\) exactly on the next zero vector and zero otherwise.
This proves positivity and the order of the four factors in (18), with the logarithm taken before averaging in \(r\).

### Metric, slopes and covariance

At a real trace with conjugate extensions both weights agree and \(H=0\).
Over a pair of conjugate nonreal traces each of the two extension labels contributes two real dimensions.
Thus \(\operatorname{tr}H_+=\operatorname{tr}H_-=u\), including all expanding pairs.
In the power-basis determinant each pair gives \(b_j\) and two different pairs contribute \(\lvert x_i-x_j\rvert^2\).
Multiplication by \(\prod_j c_j^2 a_j\) leaves covolume \(q^{-n}\) because \(\sum_j w_j=0\).
The time deformation preserves volume, commutes with the normal action and retains rational irreducibility on the deformed lattice.

I checked the slope input in v1 including its exterior-power argument.
Saturation gives primitive minima, projection gives submodularity, and the polygon bounds the log volume of a rank-\(l\) quotient above by \(l\) times the last slope.
In the common bases of the two flags the sum of the positive slope increases counts each cut with its crossing rank.
Choosing exactly those positions gives the unique maximal increase in that exterior degree.
Triangular changes cannot raise it, and orthogonalizing lifts with identity diagonal preserves that component.
Its primitive decomposable factors leave a nonzero integral scalar, so the semistable primal and dual bounds give the required norm lower bound.
Every proper cut is crossed in the irreducible case.
Mean slope zero therefore bounds the first and last slopes by \(-u\) from below and \(u\) from above, also for a single segment.
Duality with the quotient by the annihilator gives the lower bound \(-u\) for the normalized dual.

For v5 the Gaussian Fourier coefficients give the centered maximum and the two log Hessians give \(C(L)+C(L^*)=P_{\operatorname{span} L}\).
The sum and difference identity modulo \(2L\) gives the shifted covariance inequality by Cauchy–Schwarz and differentiation at equality.
Conditioning on cosets then proves inclusion for unequal ranks as well.
In the mass optimization the trace quotient vanishes at both ends and upper semicontinuity permits singular maximizers.
Stationarity on the image forces the support lattice to span it.
The normalized density has negative log Hessian at least \(4\pi\Phi I\) there, so integration in its positive rank \(l\) gives \(1\le\gamma^{-l}(2\Phi)^{-l/2}\).
The scalar test and convexity in squared inverse width give (6), with \(C=2\pi\operatorname{Cov}\).

Differentiating the log mass in \(t\) gives \(-\operatorname{tr}(HC(L_b))\), hence the positive sign in (7) after subtracting the endpoint.
The orthogonal factor of \(T\) preserves the endpoint mass and the two traces of \(H_\pm\) give the bound \(u\).
At fixed input the relevant positive scales stay bounded above and away from zero on the compact parameter rectangle.
Polynomial multiples of summable Gaussians dominate the differentiated sums there.
The \(r\)-derivative uses \(\epsilon(nD/u-I)\), with the negative sign of the length exponent on the dual models.
The endpoint correction for \(dr/2\) costs at most \(m/(4\gamma^2)\) since \(0\le G\le m/(2\gamma^2)\).
This gives (8) with \(m/n=2\) on the full dual and \(1\) on each trace model.
There is no exchange of a growing-degree limit with these derivatives.

Dualizing the inclusion of \(2^b e^{tH}O\) multiplies the normalized dual by \(\sqrt q/2^b\), giving (9).
The dual covariances increase, so bounding the absolute trace of each increment against \(H\) by its trace against \(\lvert H\rvert\) allows telescoping before the final estimate in (10).
At high precision the direct summand \(B\) is primitive.
Interpolation gives the trace dual \(S'(\tau)^{-1}R\), since testing the top coefficient of the remainders against successive powers is triangular with unit diagonal.
Euclidean conjugation and removal of the phases are placewise isometries.
The first column has length factor \(c_jv_j\), giving dual factor \(1/(d_jc_jv_j)\).
Dividing the absolute determinant by that length and multiplying by \(2^b\) gives \(2^bc_ja_jb_j/v_j\) on the projection.
The Gram matrix is real at a neutral real trace, and at nonreal traces the complex projection acts on both conjugate coordinates.
Thus (11) preserves the scalar action of \(\lvert H\rvert\) on each pair.

The auxiliary covolumes equal one for both signs.
On \((\beta-\beta^{-1})R\) the length factors are \(e^{\pm w_j}\sqrt{2b_j/d_j}\).
Passing to (11) costs at worst \(\sqrt{3/20}\,e^{-u}\) times the respective scale \(\sqrt q\) or \(2^b/\sqrt q\), since \(v_j\le e^u\).
This acts on every rank through the smallest singular value and combines with the initial slope bound to give (12).
The inclusions of \(B\) and \(Y_b^*=L_b^*\cap W^\perp\) yield the two covariance inequalities in the required directions.
The trace compression ratio starts at \(4/5\) on expanding pairs and increases with \(t\).
Testing the lower inequality against \(H_+\) and the upper against \(H_-\) gives (13) with two rank-\(n\) errors.
This checks the variable precision separately from v6's fixed modulus.

### Strict margins and reflection

At \(k\ge8\) both endpoints are in range and \(q\,2^{-2(k-4)}=2^{2(k+4)}/q=256\).
With the bounds in (14) the coarse fraction is at most \(85/2304\) and the fine fraction is at least \(2599603/3932160\).
Subtracting at most \(2\nu_0\le0.01\nu\) for the smaller power proves (2).

At level \(l=k-3\) the scaled full dual \(\gamma_l^{-1}L_l^*\) is weakly stable in dimension \(m=2n\ge2\), since every rank-\(j\) volume was at least \(\gamma_l^j\) before scaling.
At widths \(1,\sqrt2\) on the original dual the smaller argument of \(\psi\) is at least \(57.6/(4e)>21/4\).
The geometric tail after degree six bounds \(e\) by \(31967/11760<2.72\), and the degree-nine sum at \(21/4\) is \(30634457647/167772160>181\).
Hence \(\psi<1/180\) at both arguments.
Convexity gives \(-2f'(1)\le4(f(1/2)-f(1))\).
Using the improved mass and trace bounds in the integrated derivative gives \(2(4+1/2)/180=0.05\) with strict inequality for the normalized variation.
The two early variations together cost less than \(0.05025\nu\).
For the last seven digits only the larger power costs \(0.05\nu\) at the lower endpoint, with the entire smaller-power difference still bounded by \(0.01\nu\).
Thus the strict lower bound exceeds \(0.60\nu\) and at least one of these digits exceeds \(0.60\nu/7\).

The integral involution exchanges the two coordinates and intertwines \(T\) with \(T^{-1}\), which is normal.
The pullback preserves covolume and negates every log ratio.
Using \(e^{6/5}<10/3\) gives coarse and fine fractions bounded above by \(17/256\) and below by \(633523/1474560\), respectively.
Twice the difference exceeds \(0.724\).
In v27 the binary trace quintic is irreducible by the linear and quadratic tests on its reciprocal.
The signs at \(-2,-3/2,-1,0,1,2\) and infinity give four interior roots and one above two.
A negative discriminant at an interior embedding doubles the degree, and the sole expanding root has a singleton fibre over every positive power.
The polynomial changes sign between \(1\) and \(4/3\), and \(1+0.3+0.3^2/2>4/3\).
This verifies the example's range and the failure of the relaxed metric comparison only.

### Conditional affinity and variance

Scaling lengths and width together by \(\sqrt q\) preserves the laws and normalizes both covolumes.
The characteristic polynomials are distinct by their measures.
In v8 the congruence lattice has index \(q^d\), and its only nonzero proper invariant rational spaces are the axes by coprimality and irreducibility over \(\mathbb Q\).
Each axis intersection has slope \(\log q\), above the mean \((\log q)/2\), so every proper cut contributes.
I checked the determinant bound via the positive trace penalty on the maximizing support and the density integral with its exact value at zero.
Removing the penalty for fixed test matrices and applying the bound to successive graded lattices gives (D), since the second derivative is at most \(1/2\) and the slope variance at most \((\nu_0+\nu)^2/4\).
On each matched coset the Euclidean norm of the weights is bounded by their sum at width \(\sqrt2s\).
The denominator is at least \(s^d\) by the zero Fourier frequencies.
This yields (E) with factor \(3/\sqrt q\) at \(s=\sqrt q\) before the exponential.

Both event preimages contain \(qO_i\).
The centered maximum among \(2^{bn}\) translates gives probability at least \(2^{-bn}\) for either label, including probability one at \(b=0\).
Conditioning costs at most \(2^{bn}\) in affinity, with \(2^{b/2}\le4q^{1/4}\).
The base in (16) tends uniformly to zero as \(q\to\infty\) since \(\nu+\nu_0\le0.05025\).
The diagonal mass of any coupling is bounded by the sum of the pointwise minima, hence by the affinity.
This controls full residues at every indicated level and leaves next-digit agreement open.

For (19) the event defining \(L_b\) restricts the Gaussian on \(L_{b-1}\) with the same weights.
The positive semidefinite covariance differences telescope to \(C(L_0)-C(L_{2k})\preceq I-C(B)=Q+C(B^*)\).
Since \(\lvert H\rvert\) commutes with \(\Pi\), the compressed sums give (20) by \(17/(4\cdot0.12)<36\) and \(\operatorname{tr}(\lvert H\rvert Q)=u\).
The block difference \((5/4)\lvert H\rvert\Pi-H\) after division by \(\ell_j>0\) has nonnegative diagonal and determinant \(5c/4-1\ge0\), also at \(t=0\).
The same real blocks occur twice at a conjugate pair and neutral blocks vanish.
Thus the sign in \(\Delta_b=-\langle\operatorname{tr}(HA_b)\rangle\) gives (21), and \(QHQ\preceq0\) gives \(W_b\ge0\).
The mixed entries cost at most \((6/5)\sqrt{X_bZ_b}\) by positivity and blockwise Cauchy–Schwarz.
Summing and integrating costs at most \((6/5)\sqrt{36u^2/q}\) in addition to the trace contribution \(36u/q\), proving (22).

The record scale gives \(\nu_0\le1/(2q)<20\nu/q\).
For the smaller power, adding the sum of the negative parts once to the signed sum gives the positive sum, and adding it twice gives the absolute sum.
The resulting coefficients \(45+20(1+45/q)\) and \(36+20(1+90/q)\) are below \(66\) and \(57\) already at \(q=65536\) and decrease thereafter.
This proves (19) over all \(2k\) levels, with relative errors tending to zero.

### Record quantifiers and source limits

At bounded degree the coefficient bounds at \(M\le2\) give attainment, including the constant competitor \(2\).
A strict drop below \(\log2\) forces full degree, unit leading and constant coefficients up to sign, and irreducibility by removal of zero roots and factorization.
Smyth's strict threshold gives reciprocity on a shrinking tail.
For a degree-lowering power all extensions of a given embedding of its field \(L\) have equal modulus on \(\alpha\).
The norm \(\gamma\) then has \(m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0\) in smaller degree, contradicting strict minimality even at equality.
Thus gap failure yields eligible shrinking records, and any such sequence violates the unrestricted gap.
No code estimate from v35 enters this reduction.

The half-open intervals select a unique \(q=4^k\) with \(k\to\infty\).
Since \(\nu_0\le\sqrt\mu/2\to0\), the least \(h\) crossing the strict lower threshold tends to infinity and gives \(\nu\le1/20\), allowing equality.
All of (1) holds eventually.
The exact negation of (17) requires one shrinking record sequence on which every sufficiently late index has some \(b\in[k-3,k+4]\) with \(B_b>0.07\nu\), and that digit may vary.
The first digit satisfies (17) by (15), but the last seven cannot all satisfy it since \(7\cdot0.07=0.49<0.60\).
Thus (3) forces a violation on any such tail, while the gap would make (17) vacuous.
Simultaneous bounds \(W_{1,b}\le0.08\nu\) for the last seven digits would give at most \(0.56\nu+o(\nu)\) for their signed sum along the indicated subsequence by (19), also impossible by (3).
Neither the reflection example nor the overlap obstruction provides the required sequence or resolves G0001.

I found no unresolved source premise at these uses.
For the universal coefficient calculation I checked the retained Kea Books edition of Milne, *Fields and Galois Theory* (2022), pp. 99–101, Theorem 5.36 and Remark 5.37(b), including the leading-monomial proof.
Existence over \(\mathbb Z\) and uniqueness over \(\mathbb F_2\) justify the integral polynomials and the coefficientwise reduction.
I accept Smy71, printed p. 169, and [LRR26, arXiv:2610.29238v2, Corollary 4.4 (4.6), pp. 19–20](https://arxiv.org/pdf/2610.29238v2#page=19) at statement and applicability depth through the recorded primary inspections.
For the latter the width on the weakly stable lattice is \(s/\gamma\) and the Gaussian exponent uses \(\pi\).
I reused the source checks for the monic factor property, power-order dual, filtration, two flags and Gaussian comparisons at the scopes below.
The Grayson clarification concerns finite fibres, and the norm-descent finding in R515 is self-review.
I did not re-audit the complete external works or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two powers](../../claims/Yin_C_G0926_v49.md#statement) | Entire comparison under (1), total measures, fixed metric scale, (2)–(3) and the stated consequences. |
| [Finding](#finding) | [Integral data](../../claims/Yin_C_G0926_v49.md#residues) | All squarings, full companion rank, common quotient, (4) and conditional log increments. |
| [Finding](#finding) | [Embedding metric](../../claims/Yin_C_G0926_v49.md#metrics) | All place types, normality, covolume and the single-order range in (5). |
| [Finding](#finding) | [Covariances](../../claims/Yin_C_G0926_v49.md#proof) | Gaussian inputs, both derivatives, domination, signs and rank factors in (6)–(8). |
| [Finding](#finding) | [Full dual](../../claims/Yin_C_G0926_v49.md#coarse) | Normalized slopes, inclusion direction, total variation of the increments and (9)–(10). |
| [Finding](#finding) | [Trace and projection](../../claims/Yin_C_G0926_v49.md#fine) | Primitive summand, dual formula, both variable scales, slope transfer and compression in (11)–(13). |
| [Finding](#finding) | [Eight digits](../../claims/Yin_C_G0926_v49.md#endpoints) | Boundary levels, rational margins in (14) and subtraction for (2). |
| [Finding](#finding) | [Seven digits](../../claims/Yin_C_G0926_v49.md#first-digit) | Exponential estimate, rescaling, dimension, strict constants in (15) and both parts of (3). |
| [Finding](#finding) | [Reversed metric](../../claims/Yin_C_G0926_v49.md#reflection) | Integral involution, degree-ten input, constants and restriction to the relaxed comparison. |
| [Finding](#finding) | [Conditional laws](../../claims/Yin_C_G0926_v49.md#overlap) | Both event labels, every stated level, scaling, conditioning loss, (16) and coupling limit. |
| [Finding](#finding) | [Record criterion](../../claims/Yin_C_G0926_v49.md#criterion) | Record equivalence, choice of powers, simultaneous quantifiers, vacuity and exact negation of (17). |
| [Finding](#finding) | [Character sums](../../claims/Yin_C_G0926_v49.md#characters) | Common coordinates, conditional orthogonality, positivity and all four factors of (18). |
| [Finding](#finding) | [Variance and cancellation](../../claims/Yin_C_G0926_v49.md#variance) | Conditional covariance, block signs, (19)–(22), all-level errors, limits and alternative sufficient bound. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active scope of the assigned review only. |
| [Finding](#finding) | [Individual problem](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer competitors, natural logarithms, multiplicities and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December arithmetic observation requirement as context only. |
| [Finding](#finding) | [Reciprocal degree](../../claims/Yin_C_G0910_v16.md#statement) | Monic even-degree convention. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Free reciprocal perturbations and rational affine rank only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at two with exponent valuation increasing from the initial level. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient map, first binary congruence and one extra digit per iteration. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v1.md#statement) | Slope sign, normal lattice automorphisms, (1) on the matching lattice and (2) on each order. |
| [Finding](#finding) | [Primitive quotients](../../claims/Yin_C_G0926_v1.md#filtration) | Minima, semistability, extreme slopes, quotient volumes and duality. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0926_v1.md#crossings) | Common flags, maximal weight, integral component and norm bound for all cuts. |
| [Finding](#finding) | [Two summands](../../claims/Yin_C_G0926_v1.md#graph) | Invariant axes and their intersections only. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Width, dual in the span, covariance normalization and zero extension. |
| [Finding](#finding) | [Trace conventions](../../claims/Yin_C_G0926_v5.md#probabilities) | Real trace and centered covariance only. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, centered maximum, log Hessians, covariance duality and inclusion at unequal ranks. |
| [Finding](#finding) | [Mass and trace](../../claims/Yin_C_G0926_v5.md#slope) | Least slope, support conventions and both bounds in (3). |
| [Finding](#finding) | [Gaussian optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Attainment, variation on the image, density integral, scalar test and convexity estimate. |
| [Finding](#finding) | [Fixed modulus](../../claims/Yin_C_G0926_v6.md#statement) | Original congruence events and scope of the comparison at 1024. |
| [Finding](#finding) | [Mass variation](../../claims/Yin_C_G0926_v6.md#variation) | Sign and normalization in (5) for any sublattice. |
| [Finding](#finding) | [Metric model](../../claims/Yin_C_G0926_v6.md#metrics) | Trace decomposition and all weights in (6) with the new scale. |
| [Finding](#finding) | [Projected factors](../../claims/Yin_C_G0926_v6.md#projection) | Interpolation, real dual, conjugate places and column calculation behind (7). |
| [Finding](#finding) | [Volume and transfer](../../claims/Yin_C_G0926_v6.md#error-lattices) | Paired Vandermonde product, auxiliary metrics, singular value argument and exponential remainder. |
| [Finding](#finding) | [Weighted trace](../../claims/Yin_C_G0926_v6.md#averaging) | Covariance inequalities, signs and endpoint term with uniform probability measure. |
| [Finding](#finding) | [Affinity convention](../../claims/Yin_C_G0926_v7.md#statement) | Residue law, identification, normalization and orthogonal sum. |
| [Finding](#finding) | [Power bases](../../claims/Yin_C_G0926_v7.md#powers) | One-step presentation, integral inverses and reduction to a common modulus. |
| [Finding](#finding) | [Congruence lattice](../../claims/Yin_C_G0926_v7.md#gluing) | Index, axis intersections and range bound for the identified orders. |
| [Finding](#finding) | [Gaussian framework](../../claims/Yin_C_G0926_v8.md#statement) | Setting and lattice conventions in the determinant argument. |
| [Finding](#finding) | [Volume ratio](../../claims/Yin_C_G0926_v8.md#determinant-ratio) | Singular support and the zero sublattice. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | Estimate (B) on semistable pieces. |
| [Finding](#finding) | [Matrix supremum](../../claims/Yin_C_G0926_v8.md#variational-identity) | Supremum bound in (C) used for (B). |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Penalty, fixed support, stationarity, density, limit and scaling. |
| [Finding](#finding) | [Slope average](../../claims/Yin_C_G0926_v8.md#slopes) | Mean, multiplicities and range loss in (D). |
| [Finding](#finding) | [Graded mass](../../claims/Yin_C_G0926_v8.md#graded) | Projection fibres, determinant comparison, second derivative and variance. |
| [Finding](#finding) | [Residue hypotheses](../../claims/Yin_C_G0926_v8.md#affinity) | Covolume-one lattices, width and additive identification. |
| [Finding](#finding) | [Matched cosets](../../claims/Yin_C_G0926_v8.md#matched-cosets) | Kernel and product description used in the upper bound. |
| [Finding](#finding) | [Comparison (H)](../../claims/Yin_C_G0926_v8.md#affinity-comparison) | Upper bound and its normalization only. |
| [Finding](#finding) | [Fibre norms](../../claims/Yin_C_G0926_v8.md#fibres) | Sum of the Euclidean norms and the upper estimate by total mass. |
| [Finding](#finding) | [Affinity (E)](../../claims/Yin_C_G0926_v8.md#affinity-upper) | Distinct irreducible normal actions, intertwining, width and exponential loss. |
| [Finding](#finding) | [Proof of (E)](../../claims/Yin_C_G0926_v8.md#gluing) | Slope range, doubled rank, Gaussian width and zero-frequency denominator. |
| [Finding](#finding) | [LRR26](../../claims/Yin_C_G0926_v9.md#external) | Corollary 4.4 (4.6), version, hypotheses, exponent and statement-level use. |
| [Finding](#finding) | [Weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | Volume in every sublattice span under rescaling. |
| [Finding](#finding) | [Degree-ten example](../../claims/Yin_C_G0926_v27.md#lehmer) | Trace expansion, irreducibility, signature, degree preservation and strict measure interval. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), unrestricted attainment and descent, with no use of the code bounds. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equal moduli over each embedding, norm degree, unit and total measure in (17)–(19). |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, inspection method and endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative inequality and exact reciprocity. |
| [Finding](#finding) | [Monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1, pp. 2–3, applied to the trace quintic. |
| [Finding](#finding) | [Trace dual attribution](../literature/Con26g/readme.md#author-edition) | Author edition for Theorem 3.7, pp. 6–7, checked through R1586 and R1620. |
| [Finding](#finding) | [Slope conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Log covolume per rank, primitive quotient metric and scope of the isometry case. |
| [Finding](#finding) | [Grayson correction](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15, p. 608, saturation and finite fibres. |
| [Finding](#finding) | [Milne edition](../literature/Mil22/readme.md#editions) | Kea Books pagination, distinguished from the course notes. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Mil22.pdf#page=110) | Printed pp. 99–101, Theorem 5.36 over a commutative ring and its proof. |
| [Finding](#finding) | [Uniqueness](../../literature/pdf/Mil22.pdf#page=111) | Printed p. 101, Remark 5.37(b) applied over the binary field. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient polynomials and multiplicity-independent contraction. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Valuation and iteration in C911 (3). |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation space and rank convention only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Filtration, quotient bounds, common flags and simultaneous crossing estimate. |
| [Finding](#finding) | [R1491 clarification](Yin_R_G1491_v1.md#source-recheck) | Withdrawal of the earlier source caveat for Lemma 1.15. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Gaussian comparison, Fourier normalization, RS17 and LRR26 passages and v5 estimates. |
| [Finding](#finding) | [R1586](Yin_R_G1586_v1.md#finding) | Fixed-modulus variation, places, trace dual, projection, slopes and averaging. |
| [Finding](#finding) | [R1587](Yin_R_G1587_v1.md#finding) | Power-basis identification and slope argument on the finite congruence kernel. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | Determinant comparison, graded bound and upper affinity for the stated automorphisms. |
| [Finding](#finding) | [R1606](Yin_R_G1606_v1.md#finding) | LRR26 v2, pp. 1–3, 14–15 and 19–20, dimension convention and heat-sum normalization. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Conrad Theorem 3.7 for an integral generator, without maximality. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Degree-ten example only, including the singleton embedding fibre. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed direct product calculation for the norm. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent inspection of the strict-record reduction alone as used here. |
