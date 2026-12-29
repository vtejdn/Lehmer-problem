---
author: Yin
---

# Later corrections with varying coefficient fields

<a id="finding"></a>
## Independent review of C972 v6

At 2026-12-29T10:38 UTC I found the full statement and proof of [C972 v6](../../claims/Yin_C_G0972_v6.md#statement) valid at SHA-256 `F04FB7C640235078AD89732703F5CF6D30ACD692D0A5509E90ED40D03CE16C1C`.
I worked as an isolated review agent for Yin and took no part in developing the proof.
I read the unassessed candidate, including its introductory attribution, and the mathematical passages it uses.
I formed and reported my initial judgment before consulting earlier assessments, reviews and source records.
I received no development discussion or author defense.

One subsequence works for all fixed cutoffs and all the asserted phases.
The tail for recovery can depend on the cutoff, and separation from zero is eventual for each fixed nonzero lattice element.
The cone constant may depend on the chosen norm and the data.
The rank increase and both limits in (5) allow bounded \(J_i\).

### The common scale and field

After removing the indicated initial monomials, all three constant terms are one.
Jensen gives nonnegative measures, so each conjugate measure is at most \(D\mu_i\).
The fixed support bounds \(r_i\) by a constant times \(\|e_i\|\), and matching first terms gives \(J_i>r_i\).
Division by the initial units gives the two coefficients in (6), including the factor \(-b/c\) in the second.
Both coefficient sequences are integral by formal division, even if this scalar is nonintegral.

At each embedding the three old polynomials have no interior zeros after monomial removal.
Hence the row of quotients meets the hypotheses of C972 v2, with integral expansions, difference order \(J_i\) and eventually \(2r_i<J_i\).
In the product bound the common \(Q_i\) has radial logarithmic mean zero and the removed power costs at most \(r_i s\).
At \(s=1/(M j_i)\) for \(j_i\in\{J_i-r_i,J_i\}\) and each fixed integer \(M\ge2\), we have \(r_i s\le1/M\) eventually and \(1/(sJ_i)\le M\).
Thus the radial constant in C972 v1 is absolute, and each pair has mean measure sum at most \(\mu_i\).
Taking \(M=2L\) covers degrees through \(LJ_i\) for both logarithms.
Summing the two separate bounds covers the union in (7), with the same eventual finiteness of the possible entries.

On the diagonal subsequence each finite set of stabilized entries lies with \(K_0\) in all sufficiently late \(K_i\).
A finite set giving maximal field degree therefore generates \(K_1\) and witnesses its eventual containment.
Every embedding of \(K_1\) extends to each such field.
The factor \(D\) in passing from the mean to one extension suffices in (8) because exponential decay in the range number dominates the exponential of a cubic logarithm.
Absolute expansion of the two exponentials with either sign gives their inverses, and the same bounds give locally uniform convergence on the right half-plane and uniform approach to one at large depth.

### Exact recovery and generation

The simultaneous sign tests distinguish eventual equality from eventual strict sign for all finite combinations, including old shifts.
They give a torsion-free group with the old lattice embedded and all labels distinct, even when some limiting weights coincide.
Every label has weight at least one, and only finitely many labels of bounded weight occur.
A word contributing through \(LJ_i\) has at most \(\lfloor2L\rfloor\) letters from a fixed finite set of ranges.
Comparing these candidate words with all words of weight at most \(L+1\) requires only finitely many equality tests.
Words of greater limiting weight eventually exceed the degree cutoff, and the remaining sums collect exactly the same ordered terms with the same factorials, including at the cutoff.
Taking a strictly higher cutoff than a given weight identifies its coefficient with an algebraic integer in the original quotient.
Membership in \(K_1\) then gives integrality in \(\mathcal O_{K_1}\).

The old shifts are \(o(J_i)\), so a fixed enlargement of the comparison range retains the cleared identity and the nonzero term of \(V-1\) at \([J_i]\).
Each old coset has one weight and hence only finitely many terms.
The identity over the old Laurent domain forces the two nonconstant supports to project onto the same set \(E\).
Every label has a nonzero coefficient in at least one formal logarithm and is thus a sum of supported exponents.
This proves (3) without assuming a splitting of the old lattice.

### Finiteness on a character fiber

For each embedding and regular old character the weighted identity gives both omissions, with \(h_0\ne0,1\).
Characters extend by taking the appropriate roots when a multiple of an added generator is already prescribed.
The dual of the countable quotient distinguishes torsion too, so orthogonality selects entire cosets.
Uniform decay gives one inverse branch near \(h_0\) far to the right for the whole fiber.
The disk lifts are bounded and continuous in the phase by subsequential compactness and uniqueness there.
At an indecomposable coset only the linear term contributes, so the lifted Fourier coefficient at \(\alpha\) is
\[
 \frac{h_0}{\Pi'(0)}\,\widetilde\chi(g_\alpha)U_\alpha^\tau(\chi)e^{-t\lambda(g_\alpha)}
\]
for a disk covering \(\Pi\) centered at \(h_0\) and any extension \(\widetilde\chi\) of \(\chi\).
The identity continues holomorphically to positive depth by boundedness of the lifts and integration on compact contours.
Applying Bessel's inequality on finite subsets, letting the real depth decrease to zero and using Hempel's derivative estimate gives the stated square sum.

Successive Jensen inequalities retain the same vertex at each embedding and give logarithmic integrability, including for the constant old polynomials.
The field norm of its coefficient gives a nonnegative embedding average in (9).
Thus the mean logarithm of the geometric mean of any \(n\) selected coefficients is nonnegative after integration and averaging.
The square sum and concavity give the finite bound on \(\sqrt n\) since the two logarithms in the ratio defining \(h_0\) are integrable.
Each proper decomposition lowers the integer part of each summand's weight, so finitely many indecomposable cosets suffice.
Finite generation and torsion-freeness give a lattice, and \(\lambda([J_i])=1\) adds a direction independent of the old ones.
Representatives on a basis preserve every fixed comparison and eventually agree on the entire old lattice by checking its basis.

### Strict minima and all phases

When the old lattice has rank zero, the indecomposable cosets already generate the support by addition, and the weight-one term ensures a nonempty set.
For positive old rank, saturation preserves the old measures by surjectivity on characters.
For a separating coordinate the extreme coefficients are monomials with scalar moduli at most one by (9) and exactly one by the norm.
Jensen from both ends puts all remaining roots on the circle almost everywhere.
Any exception would persist by strict comparison on a small disk disjoint from the circle, giving a contradiction on an open set of phases.

In all four order cases \(B\) omits zero and one on the punctured disk.
The second identity and nonvanishing of both corrections give the same omissions for \(BW\) at regular boundary points, including \(1-BW=-cTV/(bPU)\) in the reciprocal case.
When all orders agree, separation forces a common least monomial, so its cancellation gives a fixed regular center for each embedding.
Otherwise the center is the simple zero of the cusp coordinate.
The two reflected strips in one period have disjoint half-plane images near the cusp, giving local injectivity after passage to the exponential coordinate.
For positive order the exponential of the slow lift agrees with the prescribed inverse germ high in the half-plane, which forces periodicity everywhere.
At a regular center the lift is defined on the disk itself, even for constant \(B\).
Both choices continue across regular boundary arcs.

At a fixed regular boundary point an imaginary change of depth only changes the fast phase.
Expanding the exponential of the fast lift far to the right, continuing its Fourier coefficients and applying Bessel's inequality bounds the squared norm including the constant index by one.
For a strict minimum each nonlinear contribution has order at least \(kr+\sum_j h_{v_j}>r+h_v\), even for \(r=0\).
The normalized coefficient therefore has center value \(\beta_\tau H_v^\tau/J'(q_\tau)\), including when it vanishes.
The inverse germ is bounded by one on the disk about \(B\) of radius \(\min(|B|,|1-B|)\) by lifting there.
Cauchy's estimate and rationality bound the finite vector by powers of inverse distance near the exceptional points.
For each phase and finite vector, damping as in C345 v1029 removes those points while preserving the boundary bound and tending to one at the center.
The constant index costs \(|q_\tau|^2\), giving (10) after integration.

The set of strict minima and the choice of a nonzero coefficient of each \(H_v\) are common to all embeddings.
Orthogonality and the norm give at least one per index after averaging the squared moduli, so (10) bounds the size of every finite subset.
Outside this set a decomposition with order sum at most \(h_v\) suffices for induction on the integer part of the weight.
The fast norm bound and slow lower bound persist under addition and hence inversion.
The order difference \(p-t_0\) transfers the bounds between corrections since each nonconstant weight is at least one.
Using both signs of a separating dual basis proves (4) and its extension to the semigroup.

Dual norm convergence now gives the lower bound \(J_i\lambda/2\) simultaneously throughout this semigroup.
Every label lies there, so (8) gives locally uniform convergence of the specialized logarithms at all embeddings and characters, with constant term zero.
The exponentials have constant one and no zeros.
Separation on the finite old supports and the origin preserves nonnegativity and initial orders under twisting.
For positive old rank the primitive row in the direction of \(e_i\) gives the all-phase root conclusion above, and the positive power substitution preserves it.
For old rank zero the old factors are constants.
The finitely many old translates preserve finite fibers and the fixed finite sets of possible contributors through \(LJ_i\).
Recovery at \(2L\) retains all terms of weight at most \(2L+1\), and every higher weight specializes above \(LJ_i\).
At the inclusion and trivial character multiplication by the old regular quotients thus gives agreement through \(\lfloor LJ_i\rfloor\) for each fixed \(L\), proving both limits in (5).

### Sources and limits

I found the recorded source evidence sufficient for the uses below.
I accepted the probability convention of Den09 and the centered formula of Hay59, Part I, §1.2, (1.2), with boundary zeros allowed.
The perturbation of an isolated off-circle root satisfies the strict disk inequality of Sha23, Corollary 7.44.
KRS11 in its first arXiv edition supplies the three-omission covering in §2.3 and the derivative bound after Corollary 2.7 for the holomorphic disk covering at the actual complex center.
Hat02, §1.3, Propositions 1.33–1.34, as recorded in R1504, applies to the simply connected disks and half-planes here, with holomorphic lifts by local inversion.

I checked the selected decisions and the relevant passages of the earlier independent findings for the ten cited claim versions.
The mathematical texts preceding assessment history, with LF endings and one final LF, match their reviewed digests, using the clarified version for C345 v1026.
I relied on R2633 and R2634 for the underlying analytic estimates and checked the adaptations of the integer arguments above.
I did not reopen the original publications, re-audit their proofs or repeat the full derivations of the earlier estimates.
The comparison with C345 v1036 covers the correction and order limit only.
A bounded rational presentation, existence of a suitable relation and Task completion lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v6.md#statement) | All hypotheses, subsequence and field, (1)–(5), rank, phase, fiber and order quantifiers, including bounded discrepancies. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0972_v6.md#logarithms) | Both normalized pairs in (6), radial costs, common range, absolute constant and finite lists in (7). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0972_v6.md#transfer) | Diagonal choices, common field, group, (8), both exponentials, finite words, integrality, identity and support generation. |
| [Finding](#finding) | [Character fibers](../../claims/Yin_C_G0972_v6.md#fiber) | Vertex bound (9), all-phase roots, primitive projections, averaged logarithms, finite rank and representatives. |
| [Finding](#finding) | [Cone](../../claims/Yin_C_G0972_v6.md#cone) | Rank zero, saturation, four centers, both lifts, strict orders, damping, (10), embedding average, inversion and signed directions. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0972_v6.md#phases) | Simultaneous degree bound, convergence, twists, orders, finite fibers, cutoffs and both limits. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_G0972_v2.md#statement) | Normalization, determinant order and absolute estimate (1) at all positive depths. |
| [Finding](#finding) | [Logarithm bound](../../claims/Yin_C_G0972_v1.md#statement) | Mean and radial hypotheses, enlarged cutoff, (1) and finite sets without growth of the initial order. |
| [Finding](#finding) | [Field](../../claims/Yin_C_G0972_v1.md#labels) | Finite subsets of bounded degree with the fixed old field adjoined. |
| [Finding](#finding) | [Earlier extraction](../../claims/Yin_C_G0345_v1035.md#relative) | Comparison of normalized quotients, first coefficients, shared cosets and the replacement of integer Euler products. |
| [Finding](#finding) | [Joint construction](../../claims/Yin_C_G0345_v1028.md#group) | Half-scale ranges, marked indices, sign tests and weights, adapted to logarithms. |
| [Finding](#finding) | [Word comparison](../../claims/Yin_C_G0345_v1028.md#transfer) | Candidate lists, ties, finite shifts, coefficient collection and support under logarithms. |
| [Finding](#finding) | [Vertex](../../claims/Yin_C_G0345_v1026.md#least) | Successive Jensen bounds, integrability, separating rows and persistence of roots at exceptional phases. |
| [Finding](#finding) | [Weighted center](../../claims/Yin_C_G0345_v1035.md#fiber) | First square sum for the weighted ratio and comparison of the count before embedding averages. |
| [Finding](#finding) | [Extensions](../../claims/Yin_C_G0345_v1028.md#fiber) | Countable character extension, torsion in the quotient and orthogonality. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0345_v1028.md#bessel) | First row of (11)–(12), lift continuity, primitive classes, continuation and derivative normalization. |
| [Finding](#finding) | [Saturation](../../claims/Yin_C_G0345_v1029.md#end) | Splitting, measure preservation, separating coordinates and inversion. |
| [Finding](#finding) | [Four centers](../../claims/Yin_C_G0345_v1034.md#ends) | Four choices of ratio, both omissions, regular center and reciprocal. |
| [Finding](#finding) | [Cusp](../../claims/Yin_C_G0345_v1025.md#lift) | Period two, simple zero and descent by exponentiation. |
| [Finding](#finding) | [Slow and fast lifts](../../claims/Yin_C_G0345_v1029.md#lift) | Germs, continuation, finite Taylor coefficients (4) and boundary estimate (5). |
| [Finding](#finding) | [Damping](../../claims/Yin_C_G0345_v1029.md#orders) | Local Cauchy estimate, growth at the finite exceptional set and passage to the center. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0345_v1034.md#orders) | Strict inequalities at both centers, square sum before integrality and weak induction outside the minima. |
| [Finding](#finding) | [Both supports](../../claims/Yin_C_G0345_v1029.md#cone) | Induction, inversion, order shift, dual basis and uniform lower bound. |
| [Finding](#finding) | [Old factors](../../claims/Yin_C_G0345_v1033.md#slow) | Twisting on a subgroup, initial orders, finite translates and all-phase specialization. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0345_v1036.md#increase) | Role of recovery through fixed multiples before the new presentation, for comparison only. |
| [Finding](#finding) | [Logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and invariance under monomial factors. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and integrable circle zeros. |
| [Finding](#finding) | [Root persistence](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison around an isolated off-circle root. |
| [Finding](#finding) | [Covering](../literature/KRS11/Yin_U001.md#cover) | Ideal triangle and reflection for three infinite orders. |
| [Finding](#finding) | [Hempel estimate](../literature/KRS11/Yin_U001.md#hempel) | Derivative bound, complex center and gamma constant. |
| [Finding](#finding) | [Source scope](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and limits of the statement checks. |
| [Finding](#finding) | [Lifting facts](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 lifting and uniqueness on simply connected domains. |
| [Finding](#finding) | [Logarithm review](Yin_R_G2633_v1.md#finding) | Prior independent coverage of C972 v1, including the ordered estimate, doubling and field argument. |
| [Finding](#finding) | [Row review](Yin_R_G2634_v1.md#finding) | Prior independent coverage of C972 v2, including radial integration, contraction and row recovery. |
| [Finding](#finding) | [R2605](Yin_R_G2605_v1.md#finding) | Reviewed text of C345 v1025 and comparison of the simple cusp. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Reviewed text of C345 v1026 and comparison of the separating direction after clarification. |
| [Finding](#finding) | [R2611](Yin_R_G2611_v1.md#finding) | Reviewed text of C345 v1028 and comparison of the joint transfer and fiber projection. |
| [Finding](#finding) | [R2612](Yin_R_G2612_v1.md#finding) | Reviewed text of C345 v1029 and comparison of the lifting and damping. |
| [Finding](#finding) | [R2616](Yin_R_G2616_v1.md#finding) | Reviewed text of C345 v1033 and comparison of the slow specialization. |
| [Finding](#finding) | [R2617](Yin_R_G2617_v1.md#finding) | Reviewed text of C345 v1034 and comparison of the regular center and strict minima. |
| [Finding](#finding) | [R2618](Yin_R_G2618_v1.md#finding) | Reviewed text of C345 v1035 and comparison of the later extraction. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | Reviewed text of C345 v1036 and role of the order limit in rank increase. |
