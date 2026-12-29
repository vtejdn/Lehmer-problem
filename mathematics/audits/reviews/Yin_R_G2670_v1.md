---
author: Yin
---

# Later corrections over bounded extensions of the cyclotomic field

<a id="finding"></a>
## Independent review of the extraction and the cone estimate

At 2026-12-29T13:11 UTC I found the full statement and proof of [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) valid at SHA-256 684A2FEB2EABA3C1E74BB39DC1C30FF564AD6815173388797D24638A903C94D9.
Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I received the fixed unassessed candidate without prior verdicts, development discussion or author defenses.
I reported my first findings from the candidate and its necessary mathematical inputs before consulting their assessment decisions, earlier reviews and source evidence.

One subsequence suffices for all fixed cutoffs, with an eventual threshold for each cutoff.
Separation is eventual for each fixed nonzero group element.
The final holomorphy and zero restrictions hold on a common tail for every permitted coefficient specialization and every character.
The analytic bounds at one specialization may depend on it.

### Transfer of the two quotients

At each index the finitely many algebraic entries generate a number field over \(\mathbb Q\).
Any embedding extends to \(K_i\) by adjoining its countably many remaining elements successively and choosing roots of the transported minimal polynomials.
The same extension works starting at the field of a coefficient evaluation.
Thus the maximum measure hypothesis controls every embedding needed in C978 v5, and the zero measures of the actual old polynomials apply there.

Matching first terms gives \(J_i>r_i\), and the finite support of \(P\) gives \(r_i=O(\|e_i\|)=o(J_i)\).
For \(\Delta_i=[z^{J_i}](f_i-P_i/Q_i)\) the leading coefficients of \(U_i^*-1\) and \(V_i^*-1\) are \(\Delta_i\) and \(-(b_i/c_i)\Delta_i\) at orders \(J_i-r_i\) and \(J_i\).
Both series have integral coefficients by division at constant one.
The three old scalars survive eventually, so \(2r_i<J_i\) allows the second application in C978 v5 with the same nonzero product \(Z_i^*\) for both logarithms.
For each fixed \(m\), the smaller order is at least \(J_i/2\) eventually, so \(L=2m+2\) covers the entire indicated interval.
The union count is bounded independently of the embedding and of \(Z_i^*\), whereas the coefficient sum retains the logarithmic factor.

The diagonal choices fix the first indices, including possible coincidence, and distinguish equality of integer combinations from eventual strict sign.
The resulting sequence group is torsion-free and embeds the old lattice.
Every label has limiting weight at least one, with only finitely many labels of bounded weight.
Through \(MJ_i\) any actual word has at most \(\lfloor2M\rfloor\) letters drawn from finitely many fixed intervals.
Thus each chosen exponential coefficient is eventually a finite sum of products of bounded length with fixed rational denominators.
The pointwise estimates give the power of \(1+\log^-|\tau Z_i^*|\) required in C978 v2 separately for each sequence.
The exponential coefficients are integral already, and the logarithm coefficients become integral with the stated least common multiples.
Initial exceptions can be filled with zero, so a single extension accommodates the countable list while preserving the original evaluations.

Comparing the candidate words with all formal words of weight at most \(M+1\) requires only finitely many coefficients and index tests.
Words of greater limiting weight in this finite comparison eventually exceed the cutoff.
This proves agreement even for equal limiting weights and positions exactly at the cutoff.
For each fixed class a larger cutoff identifies its coefficient with the integral lift by clearing denominators and applying eventual nonvanishing.
The old shifts cost \(o(J_i)\), so the same test transfers the exact cleared identity and preserves the nonzero term of \(V-1\) at \([J_i]\).
Each old coset has one weight and contributes only finitely many terms.
The Laurent domain identity forces the projected nonconstant supports to coincide.
Every label occurs in a formal logarithm and is therefore a sum of exponents from the two nonconstant supports.
Replacing each exponent from \(V-1\) by one from \(U-1\) in its coset proves the claimed generation with \(\Lambda_0\).

The product \(abcZ^*D_{\rm old}\) is nonzero in the enlarged domain.
At each specialization where it survives, the old restriction exists and the approximating embeddings send \(Z_i^*\) to a sequence with nonzero limit.
Passing to the limit separately in each fixed interval gives (4), since \(\exp(C\log^3(2m+4)-sm/2)\) is summable in \(m\) for every \(s>0\).
Absolute expansion with either sign gives the nonvanishing exponentials, locally uniform convergence on the right half-plane and uniform approach to one over characters.

### Character fibers and rank

For (5) the monic root bound controls the positive log part on the product space.
The vertex bound controls the negative integral by that positive bound and the integrable logarithm of the selected coefficient.
The mean logarithm of the vertex modulus is nonnegative, proving (5).
If the measure is zero almost surely, the vertex bound forces each vertex modulus to be at most one almost surely and hence one everywhere by C978 v2.
This applies to each old polynomial since the excluded zero set of \(Z\) is null.
For a separating coordinate both extreme terms are then single monomials of modulus one at all transverse phases.
Jensen at both ends forces circle roots almost everywhere at each allowed specialization.
An off-circle root would persist on an open set by strict comparison on a small surrounding circle.

For a regular pair of specialization and old character, the cleared identity and the two exponentials give the two omissions and the regular limit \(h_0\).
Every old character extends by successive root choices, and characters of the countable quotient distinguish torsion as well.
The inverse branch near \(h_0\) works far to the right uniformly on this fiber.
In its disk lift only the linear term contributes at an indecomposable coset, giving \(h_0 U_{\alpha,\omega}(\chi)e^{-t\lambda(\alpha)}/\Pi'(0)\) up to a unit phase for the covering centered at \(h_0\).
The bounded lifts depend continuously on the phase by subsequential compactness for locally uniform convergence and uniqueness on that right half-plane.
The Fourier coefficient identity therefore continues to every positive depth.
Bessel's inequality on finite lists, passage to depth zero and Hempel's derivative estimate give the first square sum.

By (5) the logarithm of the geometric mean of any \(n\) listed moduli is integrable with nonnegative mean.
The square sum bounds that geometric mean by \(2(C+|\log|h_0||)/\sqrt n\), with finite expectation by (5) for both polynomials and scalars.
Concavity gives the asserted uniform bound on \(\sqrt n\).
Every proper decomposition decreases the integer part of each summand's weight, so finitely many indecomposable cosets generate all occupied ones by addition.
Finite generation and torsion-freeness now give freeness, and weight one at \([J_i]\) forces a rank increase.
Representatives on a basis preserve each fixed comparison and eventually agree on the entire old lattice by checking its finite basis.

### The estimate at the center

Saturation preserves the old measures by surjective restriction of characters and gives a free quotient that splits.
For a separating coordinate at least two of the three least orders agree at the minimum by the old relation.
In each displayed case \(B\) omits zero and one in the punctured disk by the root locations.
On the regular boundary the new identity gives both omissions for \(BW\), including \(1-BW=-cTV/(bPU)\) in the reciprocal case.
If all three orders agree, the least exponents coincide by separation, so the common monomial cancels and the center is independent of the transverse phase and avoids both omitted values.
In every case the extreme monomials have modulus one on the transverse torus, leaving \(k_\omega\) equal to the modulus of the indicated scalar ratio.

Countability permits one full-measure set on which every nonzero coefficient survives, so the supports and strict inequalities are fixed there.
I checked the analytic estimate (10) of C972 v6 before its arithmetic averaging.
At a regular center one lifts \(B\) on the disk itself, even for constant \(B\).
At zero the inverse germ exists by simplicity of the cusp, and agreement with that germ high in the half-plane gives periodic descent of the exponential of the lift.
On regular boundary arcs the fast lift gives the square sum including the constant index by character projection and passage to depth zero.
At a strict minimum all nonlinear orders are at least \(mr+\sum_j h_{v_j}>r+h_v\).
Thus division by \(x^{r+h_v}\) leaves a holomorphic coefficient with center value \(\beta_\omega H_{v,\omega}/\mathcal J'(q)\), including when the numerator vanishes at a transverse phase.
The bounded inverse germ on a disk of radius \(\min(|B|,|1-B|)\) gives a Cauchy estimate with at most polynomial growth at the finitely many exceptional boundary points by rationality.
For a finite vector the damping factors in C345 v1029 remove those points, preserve the unit boundary bound and tend to one at the center.
The constant term costs \(|q|^2\), giving the bound used before (6).

On the stated compact set the covering away from zero and simplicity at zero supply local inverse branches.
Shrinking each neighborhood before taking a finite subcover bounds \(|\mathcal J'(q)|\) on the selected lifts by an absolute constant.
This also covers \(r>0\) with \(q=0\).
For \(r=0\) write \(\alpha=B_\omega(0,\eta)\), so \(k_\omega=|\alpha|\).
If \(|1-\alpha|<1/2\), the orders for \(V\) equal those for \(U\) because \(p=t_0\).
Its leading coefficients are multiplied by \(-\alpha/(1-\alpha)\), so converting the estimate at \(1-\alpha\) back to \(U\) cancels the factor \(|1-\alpha|^{-2}\) and leaves \(O(k_\omega^{-2})\).
If \(|\alpha|>2\), the linear term of \(U^{-1}\) gives \(-H_v\) and all higher products have greater order at a listed index.
Every decomposition into at least two inverse coefficients expands into products of at least two original coefficients.
The sums are finite at that index, and cancellation can only increase the order, so strictness persists.
The center \(1/\alpha\) gives \(O(k_\omega^2)\).
Both transformed centers lie in the compact set, whose closed inequalities also cover the transition points.

Orthogonality bounds each integrated square below by the squared modulus of a fixed nonzero coefficient chosen before specialization.
For every finite nonempty list the geometric mean and then the logarithmic mean in (5) bound \(\log n\) by \(\log(2C_1)+2\mathbb E|\log k_\omega|\).
The latter expectation is finite because the two scalar logarithms are integrable.
This argument requires no integrability of \(k_\omega^{-2}\) and gives finiteness of the strict minima.

### The cone and the reduction hypotheses

Outside the strict minima some proper decomposition has order sum at most \(h_v\).
Induction on the integer part of the weight bounds the fast norm and the negative least order by constant multiples of the weight.
Both inequalities persist under inversion by addition of exponents.
The identity at a nonzero fast index gives simultaneous occupancy and \(\operatorname{ord}_x V_v-\operatorname{ord}_x U_v=p-t_0\), a fixed difference absorbed since each weight is at least one.
Both signs of a separating dual basis bound every slow component, proving (3).
For old rank zero the finite indecomposable set already gives (3) by addition, also when \(J_i\) stays bounded.

Convergence in the dual norm gives \(d_i(v)\ge J_i\lambda(v)/2\) simultaneously on the generated semigroup, including the logarithm labels.
Local finiteness and the fixed nonnegative old shifts give finite fibers and a fixed finite set of possible contributors through each bounded normalized degree.
Positive orders of all nonconstant corrections preserve the three initial terms.
Recovery through \(2MJ_i\) suffices through \(MJ_i\) for the full series since weights above \(2M+1\) contribute later.
Multiplication by the regular old quotients gives both divergent normalized orders, allowing infinite orders.

On each closed disk of radius \(e^{-\rho}<1\), (4) with \(s=\rho J_i/2\) gives absolute uniform convergence of the substituted logarithms at each allowed specialization for all characters.
Their exponentials have no zeros.
When the old rank is positive the primitive row of \(e_i\) separates the fixed supports eventually, and the twist, rotation and positive power substitution preserve the circle-root conclusion.
At old rank zero all old factors are constants.
The constant term of \(Q\) is one, giving the required holomorphy at zero as well.
Neither the cone threshold nor the old separation threshold depends on the specialization or character.
Finally \(N_i=J_i\ge1\), \(\|d_i\|=O(J_i)\), and the maximum measure sum bounds the required average over embeddings of a number field of definition.
These checks give all hypotheses inherited by C978 v4 from C978 v3.

### Evidence and limits

I found the recorded source evidence sufficient at the uses below.
I checked the cited decisions and relevant earlier findings after the initial review.
The mathematical texts before assessment history, with LF endings and a single final LF, match the reviewed digests for C978 v1–v6, C972 v6 and C345 v1025, v1026 after clarification, v1028, v1029, v1034 and v1035.
The cyclotomic input left for separate acceptance in R2663 has the same text accepted in C978 v1 with R2662.
I relied on the earlier findings for the underlying coefficient representation and pointwise logarithm estimates and checked their application here.
I did not reopen the original publications, independently audit their proofs, repeat all upstream derivations or review the subsequent rational reduction or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0978_v7.md#statement) | All hypotheses and conclusions, (1)–(3), subsequence, generation, rank, bounded discrepancy and both order limits. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0978_v7.md#transfer) | Both orders, controller, intervals, countable integral extension, finite recovery, identity, generation and convergence in (4). |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0978_v7.md#fiber) | Joint logarithmic integrability and (5), vertices, roots, primitive projections, finite rank and representatives. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0978_v7.md#minima) | Splitting, all centers, both omissions, uniform estimate (6), changes of correction and logarithmic averaging. |
| [Finding](#finding) | [Cone](../../claims/Yin_C_G0978_v7.md#cone) | Induction, signed coordinates, uniform thresholds, degree cutoffs, quotients, all twists and C978 v4 hypotheses. |
| [Finding](#finding) | [C978 v2 data](../../claims/Yin_C_G0978_v2.md#statement) | Coefficient fields, integral closures, both evaluations, probability and discriminants. |
| [Finding](#finding) | [C978 v2 extension](../../claims/Yin_C_G0978_v2.md#extend) | Countable integral sequences under (2), degree, separate tails, old evaluations and complex restriction. |
| [Finding](#finding) | [C978 v2 evaluation](../../claims/Yin_C_G0978_v2.md#evaluation) | Monic bound, eventual and almost sure nonvanishing, full support and approximating embeddings. |
| [Finding](#finding) | [C978 v2 moments](../../claims/Yin_C_G0978_v2.md#moment) | Integrable scalar logarithms, nonnegative mean and equality at every specialization. |
| [Finding](#finding) | [C978 v2 construction](../../claims/Yin_C_G0978_v2.md#construction) | Logarithmic alternative, representation on individual tails and preservation of old data. |
| [Finding](#finding) | [C978 v3 statement](../../claims/Yin_C_G0978_v3.md#statement) | Inherited scale, separation, formal supports, initial terms, finite sets, omissions and contact. |
| [Finding](#finding) | [C978 v4 statement](../../claims/Yin_C_G0978_v4.md#statement) | Modified coefficient ring, actual maps, averaging and simultaneous analytic hypotheses with the exceptional factor. |
| [Finding](#finding) | [C978 v5 statement](../../claims/Yin_C_G0978_v5.md#statement) | Estimate (2), count, pointwise sums, denominators and fixed-cutoff quantifiers. |
| [Finding](#finding) | [C978 v5 triples](../../claims/Yin_C_G0978_v5.md#triples) | Second application with three nonzero minors, bounded product and both cleared pairs. |
| [Finding](#finding) | [C978 v6 statement](../../claims/Yin_C_G0978_v6.md#statement) | Number fields of definition and extension of embeddings only. |
| [Finding](#finding) | [C972 v6 statement](../../claims/Yin_C_G0972_v6.md#statement) | Comparison with bounded absolute degree and the fixed limiting number field. |
| [Finding](#finding) | [C972 v6 logarithms](../../claims/Yin_C_G0972_v6.md#logarithms) | Normalized quotients in (6) and their first coefficients. |
| [Finding](#finding) | [C972 v6 transfer](../../claims/Yin_C_G0972_v6.md#transfer) | Labels, sign tests, finite words, equal weights, old shifts, generation and the use of (8). |
| [Finding](#finding) | [C972 v6 fibers](../../claims/Yin_C_G0972_v6.md#fiber) | Jensen from both ends, regular characters, first square sum and descent in weight. |
| [Finding](#finding) | [C972 v6 cone](../../claims/Yin_C_G0972_v6.md#cone) | Four order cases, analytic part of (10), strictness, induction and transfer to both series. |
| [Finding](#finding) | [C972 v6 phases](../../claims/Yin_C_G0972_v6.md#phases) | Degree inequality, convergence, all old phases and enlarged prefix. |
| [Finding](#finding) | [Vertex estimate](../../claims/Yin_C_G0345_v1026.md#least) | Opening Laurent logarithm argument, exposing a vertex and root persistence. |
| [Finding](#finding) | [Cusp coordinate](../../claims/Yin_C_G0345_v1025.md#lift) | Period two, simplicity at zero and inverse germs. |
| [Finding](#finding) | [Weighted fiber](../../claims/Yin_C_G0345_v1035.md#fiber) | First square sum at the weighted center. |
| [Finding](#finding) | [Character extension](../../claims/Yin_C_G0345_v1028.md#fiber) | Countable quotient, torsion and orthogonality. |
| [Finding](#finding) | [Disk lift](../../claims/Yin_C_G0345_v1028.md#bessel) | First row of (11)–(12), continuation and derivative normalization. |
| [Finding](#finding) | [Slow and fast lifts](../../claims/Yin_C_G0345_v1029.md#lift) | Continuation, finite inverse expansion and boundary square sum including the constant. |
| [Finding](#finding) | [Boundary damping](../../claims/Yin_C_G0345_v1029.md#orders) | Cauchy estimate, exceptional points and passage to the center. |
| [Finding](#finding) | [Regular center](../../claims/Yin_C_G0345_v1034.md#ends) | Omissions and lift at a nonzero center, including a constant ratio. |
| [Finding](#finding) | [Strict orders](../../claims/Yin_C_G0345_v1034.md#orders) | Nonlinear orders at zero and regular centers and square sum before arithmetic. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with unit-circle zeros allowed. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 for strict comparison around an off-circle root. |
| [Finding](#finding) | [Finite freeness](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.5 over the integers for the group and the quotient by the saturation. |
| [Finding](#finding) | [Covering](../literature/KRS11/Yin_U001.md#cover) | Ideal triangle in §2.3 and reflection for three omissions. |
| [Finding](#finding) | [Hempel](../literature/KRS11/Yin_U001.md#hempel) | Derivative estimate after Corollary 2.7 at the complex center. |
| [Finding](#finding) | [KRS11 inspection](../literature/KRS11/Yin_U001.md#inspection) | First arXiv edition and statement-level acceptance. |
| [Finding](#finding) | [Lifting facts](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02, §1.3, Propositions 1.33–1.34 for simply connected half-planes and disks. |
| [Finding](#finding) | [R2662](Yin_R_G2662_v1.md#finding) | Accepted cyclotomic premise of the coefficient representation. |
| [Finding](#finding) | [R2663](Yin_R_G2663_v1.md#finding) | Independent coverage of C978 v2 including the logarithmic hypothesis. |
| [Finding](#finding) | [R2664](Yin_R_G2664_v1.md#finding) | Identification of the inherited hypotheses in C978 v3. |
| [Finding](#finding) | [R2665](Yin_R_G2665_v1.md#finding) | Identification of the modified hypotheses in C978 v4. |
| [Finding](#finding) | [R2666](Yin_R_G2666_v1.md#finding) | Independent coverage of the pointwise estimates and the second comparison in C978 v5. |
| [Finding](#finding) | [R2667](Yin_R_G2667_v1.md#finding) | Extension of embeddings used in C978 v6. |
| [Finding](#finding) | [R2639](Yin_R_G2639_v1.md#finding) | Original scopes of the bounded degree transfer, projected square sum, strict minima and all phases. |
| [Finding](#finding) | [R2605](Yin_R_G2605_v1.md#finding) | Identification and original scope of the cusp coordinate. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Clarified text and original scope of the vertex and root calculations. |
| [Finding](#finding) | [R2611](Yin_R_G2611_v1.md#finding) | Identification of the character and projection arguments. |
| [Finding](#finding) | [R2612](Yin_R_G2612_v1.md#finding) | Identification of the two lifts and damping estimates. |
| [Finding](#finding) | [R2617](Yin_R_G2617_v1.md#finding) | Identification of the regular center and strict order arguments. |
| [Finding](#finding) | [R2618](Yin_R_G2618_v1.md#finding) | Identification of the weighted character fiber estimate. |
