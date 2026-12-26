---
author: Yin
---

# Concentration of the field discriminant and the relative degree bound in C345 v970

## Finding

At 2026-12-26T17:00 UTC I independently reviewed the entire working [C345 v970](../../claims/Yin_C_G0345_v970.md#statement) for Sheng Yin.
The SHA-256 of the reviewed file was `06D8AF3DECA655317028D313FA74C9AE774BE23DB434508709E2C03C66BD4D32`.
I was the isolated Codex reviewer and took no part in developing the proof.
I formed my first findings from the candidate and the relevant mathematical passages of its inputs before consulting their selected decisions, prior findings and source inspection reports.
I received no proof-development dialogue or defenses.

**I find no mathematical gap in (1)–(6) at the stated scope.**
The concentration test, its application to each nontorsion factor of the primitive cubic sections and the first test for the relative degree require no spectral hypothesis.
The second test requires (H) at every assigned integer.
I verified (6) for unrestricted positive total measure with the stated requirement on the tests when (4) holds.
This finding concerns the intermediate proof only.

### One field for all integers

In the faithful action of \(Q\), transitivity on embeddings implies transitivity on blocks.
For large \(b\), each natural \(A_b\) is nonabelian simple and perfect.
A normal subgroup intersecting \(P\) nontrivially contains a factor by taking commutators with a factor on which the intersection projects nontrivially.
Conjugation then gives all factors.
A normal subgroup meeting \(P\) trivially centralizes it.
Each of its elements preserves the support of every factor and every three-cycle support there, so fixes every letter.

Even for infinite \(\mathcal H\), the restriction image from \(\mathcal H\Omega/\mathcal H\) has fixed field \(\Omega\cap\mathcal H\) in \(\Omega\).
That intersection is normal over \(\mathbb Q\), so the image is normal in \(Q\).
The orbit of the inclusion of \(F\) has size \([\mathcal H F:\mathcal H]\), at least \(b\) if the image contains \(P\).
Failure of containment forces the image to be trivial.

Finitely many input normal closures then have compositum \(N\) containing \(\Omega\).
The restriction \(\operatorname{Gal}(N/\mathbb Q)\to Q\) is onto.
The kernels of restriction to the individual normal closures are normal with trivial intersection.
If all their images were nontrivial, each would contain \(P\).
Their successive commutator would lie in the intersection and still map onto a subgroup containing \([P,P]=P\).
With a single input the kernel itself is trivial.
Hence one kernel fixes \(\Omega\), proving \(\Omega\subseteq\widetilde K_i\) before choosing any integer.
The index need not be unique.

### The local comparison and the discriminant restriction

Now work in \(\widetilde K_i\) itself.
Both embedding actions are transitive, the action on the embeddings of \(K_i\) is faithful, and the image on the embeddings of \(F\) is \(Q\).
This gives the kernel inclusion in v964 in the required direction.
For \(A=K_i,F\), let \(Z_A\) denote its embeddings and \(c_v\) the exponent of the local different in uniformizer units.
A fraction \(e_v f_v/[A:\mathbb Q]\) of the embeddings induce \(v\), and the normalized valuation is \(c_v\log p/e_v\).
Thus the untruncated contribution is
\[
 \frac{\log p}{[A:\mathbb Q]}\sum_{v\mid p} f_v c_v
 =\frac{\operatorname{ord}_p(\Delta_A)\log p}{[A:\mathbb Q]}
 =\sum_{j\ge0}\frac{|I_j|\log p}{|I_0|}
       \mathbb E_{g\in I_j} f_{Z_A}(g),
\]
where \(f_{Z_A}\) is the fraction moved.
Indeed v965 (6) subtracts the lower group orders for the embedding stabilizer from those for the decomposition group.
Averaging \(1-1/|I_j z|\) over embeddings \(z\) gives the displayed expectation by orbit–stabilizer.
The two fields use the same prime upstairs and the same lower groups, including repeated wild levels.
An unramified prime upstairs contributes zero.

Apply v964 (1) to each element before averaging.
For \(p\nmid q\) this retains at least \(1-\epsilon\) of the contribution for \(F\) in \(E_{K_i}(q)\).
For \(p\mid q\) the contribution to \(E_{K_i}(q)\) is nonnegative.
Omitting these primes from the sum for \(D_F\) removes exactly \(B_F(q)\).
This proves (1), including \(q=1\), without interchanging truncation and averaging.

The body in v383 has volume \(2^{r_1}(\pi/2)^{r_2}t^n/n!\) and the integer lattice has covolume \(2^{-r_2}\sqrt{\Delta_F}\).
For \(t<n\) the half-sized body injects modulo that lattice, since a nonzero lattice difference would have absolute norm at most \((t/n)^n<1\).
Comparing volumes and letting \(t\uparrow n\) gives \(\sqrt{\Delta_F}\ge(\pi/4)^{r_2}n^n/n!\) for arbitrary discriminant.
As \(\log(\pi/4)<0\) and \(2r_2\le n\), integral comparison gives \(D_F\ge\beta_0-O(\log n/n)\).
Under the degree drop, (1) at the selected \(q_i\) yields
\[
 B_F(q_i)\ge \delta-O(\log n/n)
                   -(\beta_0-\delta)\epsilon/(1-\epsilon).
\]
Since \(n=ub\ge b\), the right side is at least \(\delta/2\) uniformly for large \(b\) at fixed deficit.
This excludes \(q_i=1\).
Bounding the weighted sum by the largest exponent times \(\sum_{p\mid q_i}\log p\le\log q_i\) gives (2).

### Individual cubic factors

Taking \(s\) as the second exponent, coprimality and \(s/a\to\infty\) give the primitive directions with \(\max(a,s)\to\infty\) required by v383 and the growing ratio required by v385.
For each nontorsion irreducible factor, reciprocity gives two distinct conjugates \(x,x^{-1}\) over its trace.
The quadratic \(X^2-(x+x^{-1})X+1\) therefore gives degree two over \(F\).
The trace distinguishes the inverse pairs, and v383 gives the natural \(A_n\) on the \(n\) embeddings of this factor's trace field.

The ambient polynomial has leading coefficient of modulus one and the sum of the absolute values of its coefficients is at most six.
The circle bound and the root formula therefore give multiplicative measure at most six for each monic factor.
Elementary symmetric expansion bounds each coefficient of the degree-\(2n\) minimal polynomial by \(6\cdot 2^{2n}\).
A bounded-degree subsequence would repeat one minimal polynomial.
It has an exterior root \(z\), since otherwise the monic integer polynomials with roots the powers of its conjugates would have uniformly bounded coefficients, forcing repetition among the powers of the nonzero root.
The identity \(-Tg+(1-T)B=1\) excludes a vanishing denominator at a solution.
The quotient \(-g(z^a)/B(z^a)\) tends to one as \(a\to\infty\) and has only finitely many remaining possible values for bounded admissible \(a\).
It cannot equal \(z^s\) along the subsequence since \(s\to\infty\).
Thus \(n\to\infty\) for any choices of factors.

The exponents in v385 (1) concern field discriminants.
In v385 a residue class of \(k\) trace labels accounts for \(2k\) roots in at most two residue classes.
The total root multiplicity excess of at most six from v383 therefore bounds the total trace excess by three.
Inertia orbits refine the trace residue classes, with \(f\) orbits of size \(e\) per place.
Thus \(\sum f(e-1)\le3\) across the factors and \(e\le4\).
The extra term \(fe\operatorname{ord}_p(e)\) summed above \(p\) is at most eight for \(p=2\) and three for \(p=3\), and vanishes for \(p\ge5\).
Indeed an index four uses the whole deficit, indices two have total residue degree at most three, and an index three can occur only once with residue degree one.
Every individual exponent is bounded by the joint sum because field discriminant exponents are nonnegative.
The baseline of three per distinct prime and the two possible excesses give (3), even with repeated prime divisors of \(q\).
Since \(F\subseteq\mathbb Q(x)\), a drop below \(n=b\) for \(x\) gives the same strict inequality for the trace field.
Now (1) and (3) give the asserted bound for an index \(i\) that may depend on the factor but works at all \(q\).
The uniform condition \(\sup_j\log q_j=o(n)\) forces \(B_F(q_j)=o(1)\) for every possible selection, contradicting (2) at a fixed deficit.

### Growing total measure

In the second application \(x\) denotes the class product.
For class size \(f\) it is \(\alpha^f\) times a root of unity, fixed by the stabilizer of \(\alpha\).
Class products of distinct classes have nontorsion quotient.
Thus the degree falls by a factor of \(f\) and the height rises by the same factor, including the finite places, so \(m(\alpha)=d h(x)\).
The cosets of the stabilizer of the label of \(x\) identify the embeddings of \(F\) with the labels.
The stabilizer orbit of \(x\) is its entire label, giving \([L_x:F]=w\le2\).
The faithful image on the labels is the Galois group of the normal closure of \(F\).

Put \(L=\log(3d)\), \(l=\log(2L)\), \(A=\log^+m\).
Under (4), \(A\le\tfrac12\log d\), so \(E=(A+l)^{3/4}l^{1/4}\le2U\) eventually.
Thus v966 (2)–(3) give the independent factors and both bounds in (5), since \(e^A=\max(1,m)\).
The selected constants have \(C_0\ge2C_1+1\).
For \(m\ge1\) the second bound gives \(b\ge\sqrt d\,e^{(C_0-2C_1)U}\).
For \(m<1\) it gives \(b\ge d e^{-2C_1U}\), also at least \(\sqrt d\,e^U\) eventually since \(U=o(\log d)\).
Consequently \(r<b\) implies \([\mathcal H F:\mathcal H]<b\) in the range of (2).
Test 1 imposes \(B_F(q_j)<\delta/2\) for every \(j\) under the uniform deficit below \(\beta_0\), contradicting (2) at the selected \(i\).

For test 2, the relative different is trivial for \(w=1\) and at split places for \(w=2\).
At a nonsplit finite place in the quadratic case use the integral local generator \(x\) or \(x^{-1}\) from v965.
The valuation of the minimal polynomial derivative bounds the different valuation from above and equals the local proximity of \(x\) to its other conjugate \(x'\) over \(F\).
For \(y=x/x'\) the finite sum is bounded by \(L_1(y)+2h(x)\), since the excess over the ratio term is at most \(\big|\log |x|_v\big|\) at each place.
Here \(y\) has infinite order and \(h(y)\le2h(x)\).
In v730 (1) the coefficient of \(L_1\) is one and all remaining terms are nonnegative, giving
\[
 0\le D_{L_x}-D_F
 \le\frac{\log t}{t-1}+\left(\frac{2(t+1)}3+2\right)h(x)
 =O(d^{-1/4}\log d)
\]
for \(t=\lceil d^{1/4}\rceil\), using only \(h(x)\le d^{-1/2}\).
This uses the finite estimate before the bounded-measure optimization in v965.

The local positive part is increasing and \(1\)-Lipschitz, so the tower of differents costs at most this same error for every \(q_j\).
By (4) and \(q_j\le\sqrt d\,e^{C_0 U/2}\), we have \(q_j h(x)\le e^{-C_0 U/2}\).
With (H) this gives \(E_F(q_j)\ge\kappa-\eta_d\) for a uniform \(\eta_d=o(1)\).
If \(r<b\), apply v965 (7) to the selected index with the same \(q_i\) in both fields.
Its additive loss is \(2\epsilon\sum_p\operatorname{ord}_p(q_i)\log p=2\epsilon\log q_i\) from the initial portions of the ramification filtrations.
Hence
\[
 E_{K_i}(q_i)\ge(1-\epsilon)(\kappa-\eta_d)-2\epsilon\log q_i
                 \ge\kappa-o(1),
\]
since \(\log q_i=O(\log d)\) and \(\epsilon=O(d^{-1/6}e^{-U/3})\).
This contradicts the fixed deficit.
The relative factor multiplies a bounded lower estimate, avoiding any need for \(\epsilon m=o(1)\).

### Removing the measure ceiling

Choose \(C_2\ge\max(C_0,2C_1)\) in v970.
Outside (4) its square-root term gives (6) immediately, without either test.
Inside (4) the applicable test gives \(r\ge b\).
For \(m\ge1\) the second bound of (5) gives \(d/r\le m e^{2C_1U}\).
For \(0<m<1\) the first gives
\[
 d/r\le m^2 L^{36}/c_1\le m L^{36}/c_1\le m e^{C_2U}
\]
eventually because \(\log L=o(U)\).
These estimates include equality in (4) and allow a single absolute \(C_2\), with the onset depending on the fixed deficit.
Replacing \(r\) by the relative degree of \(\alpha\) can only decrease the right side, since \(x\in\mathbb Q(\alpha)\) and \(d\) remains the compressed degree.
At \(r=d\) the bound tends to zero.
The proof gives neither a degree-independent positive gap nor a construction of arbitrarily small positive total measures.

### Input and source scope

I checked the selected proved decisions and the indicated prior findings at their actual interfaces.
I used v964 for the simultaneous movement comparisons, v965 for its local formulas, field selection and finite estimates, and v966 for the action in the growing range.
I checked the current order of constants in v966 against the qualification in R2187 and R2188.
The clarification recorded in v965 about a sufficient construction does not enter these deductions.
I did not repeat the upstream classification proofs.

I accepted the field discriminant, residue and circle formulas at the scope of the cited source units.
The height normalization issue in Den09 does not affect the circle identity.
I checked the two cited statements directly in JT26b, arXiv:2612.33963v1.
The second assertion of Theorem 1.2 with \(K=L_x\) and \(k=q_j\) is precisely (H), with strict sign and \(\kappa=0.215788318572119\), assuming [29, Theorem 2.1].
The Ope26w inspection leaves that spectral premise outside its proved deductions.
Theorem 9.1 assumes the same premise and a common \(N\) with \(E_K(N)\le\varepsilon<\kappa/3\).
Its least power degree \(n(x)\) equals \(d\) for the compressed \(x\), since distinct conjugates remain distinct after every positive power.
Thus its reported factor \(n(x)/r\) has the stated interpretation, without the cutoff in (6).
I used that theorem only for comparison.
I did not verify the spectral inequality, the numerical enclosure or the external proofs anew.
I found no unresolved source dependency in the stated implications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v970.md#statement) | Normalization, action, quantifiers over fields and integers, and both conclusions (1)–(2). |
| [Finding](#finding) | [Concentration test](../../claims/Yin_C_G0345_v970.md#selection) | Normal images, common index, movement at each prime, signature bound and fixed deficit. |
| [Finding](#finding) | [Cubic factors](../../claims/Yin_C_G0345_v970.md#cubic) | Individual trace actions, uniform degree growth, field exponents in (3) and relative degrees. |
| [Finding](#finding) | [Growing range](../../claims/Yin_C_G0345_v970.md#relative) | Class product, (4)–(5), both tests, the additional (H) and uniform losses. |
| [Finding](#finding) | [Unrestricted measure](../../claims/Yin_C_G0345_v970.md#bound) | All cases of (6), replacement of the relative degree, comparison and limits. |
| [Finding](#finding) | [v964 movement](../../claims/Yin_C_G0345_v964.md#statement) | Both estimates in (1), uniformity in the action sizes and the same threshold in (2). |
| [Finding](#finding) | [v964 normal subgroups](../../claims/Yin_C_G0345_v964.md#structure) | Simplicity, minimal normal product and trivial centralizer. |
| [Finding](#finding) | [v964 truncation](../../claims/Yin_C_G0345_v964.md#layers) | Prefix and tail at twice the threshold in v965 (7). |
| [Finding](#finding) | [v965 local weights](../../claims/Yin_C_G0345_v965.md#normalization) | Local valuation scale, trace index and embeddings over each place. |
| [Finding](#finding) | [v965 local fields](../../claims/Yin_C_G0345_v965.md#local) | Local degree as ramification index times residue degree. |
| [Finding](#finding) | [v965 local generator](../../claims/Yin_C_G0345_v965.md#generator) | Integral generation over intermediate fields for the lower group calculation. |
| [Finding](#finding) | [v965 towers](../../claims/Yin_C_G0345_v965.md#dual) | Derivative bound, different in a tower and (4) at every integer. |
| [Finding](#finding) | [v965 ramification](../../claims/Yin_C_G0345_v965.md#hilbert) | Subtraction for the embedding stabilizer and common lengths in (6). |
| [Finding](#finding) | [v965 field comparison](../../claims/Yin_C_G0345_v965.md#statement) | Finite inequality (7) for transitive actions with kernel inclusion. |
| [Finding](#finding) | [v965 same integer](../../claims/Yin_C_G0345_v965.md#transfer) | Application of (7) to the selected field, with no bound on total measure. |
| [Finding](#finding) | [v965 action hypotheses](../../claims/Yin_C_G0345_v965.md#group) | Order of the embedding kernels and summation of the local charges. |
| [Finding](#finding) | [v965 label field](../../claims/Yin_C_G0345_v965.md#application) | Stabilizer, degree, faithful permutation action and labels only. |
| [Finding](#finding) | [v965 single index](../../claims/Yin_C_G0345_v965.md#selection) | Restriction, finite subcompositum and perfect subgroup argument before any choice of integer. |
| [Finding](#finding) | [v965 local charts](../../claims/Yin_C_G0345_v965.md#discriminants) | Local generator or its inverse for the derivative estimate. |
| [Finding](#finding) | [v965 quadratic estimate](../../claims/Yin_C_G0345_v965.md#quadratic) | Finite inequality for arbitrary auxiliary integer, before optimization. |
| [Finding](#finding) | [v965 height premise](../../claims/Yin_C_G0345_v965.md#height) | Numerical (H) for the compressed number as an additional hypothesis. |
| [Finding](#finding) | [v966 action](../../claims/Yin_C_G0345_v966.md#statement) | Exact range (1), independent natural factors (2) and both block bounds (3). |
| [Finding](#finding) | [v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Order of the constants and uniform separation in (7). |
| [Finding](#finding) | [v966 product](../../claims/Yin_C_G0345_v966.md#product) | Independent factors in the faithful label action. |
| [Finding](#finding) | [v264 compression](../../claims/Yin_C_G0345_v264.md#labels) | Class size, degree and height including finite places, and nontorsion quotients. |
| [Finding](#finding) | [v383 trace fields](../../claims/Yin_C_G0345_v383.md#statement) | Reciprocity and the natural action on each individual set of inverse pairs. |
| [Finding](#finding) | [v383 collisions](../../claims/Yin_C_G0345_v383.md#inertia) | Total excess of at most six at any residue characteristic used by v385. |
| [Finding](#finding) | [v383 Minkowski body](../../claims/Yin_C_G0345_v383.md#subfields) | Volume, lattice covolume and norm argument extended to arbitrary discriminant. |
| [Finding](#finding) | [v383 inverse pairs](../../claims/Yin_C_G0345_v383.md#pairs) | Uniform large-parameter scope and identification of the trace action. |
| [Finding](#finding) | [v385 discriminants](../../claims/Yin_C_G0345_v385.md#statement) | Joint bounds (1) for the absolute field discriminants and their individual implications. |
| [Finding](#finding) | [v385 polynomial identity](../../claims/Yin_C_G0345_v385.md#resultant) | The identity excluding a zero denominator on a solution. |
| [Finding](#finding) | [v385 trace inertia](../../claims/Yin_C_G0345_v385.md#local) | Deficit of three, local degree weights and wild terms at two and three. |
| [Finding](#finding) | [v730 finite places](../../claims/Yin_C_G0345_v730.md#statement) | The coefficient-one term of (1) for a nontorsion ratio, including nonunits. |
| [Finding](#finding) | [v730 powers](../../claims/Yin_C_G0345_v730.md#auxiliary) | Normalization by the number of pairs and nonnegativity in (1). |
| [Finding](#finding) | [v730 ratio identity](../../claims/Yin_C_G0345_v730.md#ratio) | Finite-place excess and the height charge for denominators. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2 of arXiv:0905.0604v1, circle integral and root formula with circle zeros. |
| [Finding](#finding) | [Den09 height finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | The separate degree normalization issue does not enter the measure bound. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | Definition 4.1, Theorem 4.8 and (4.12) for the different, ideal norm and wild upper bound. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tags 09EC and 09ED for inertia and residue surjectivity in the local formula. |
| [Finding](#finding) | [Ope26w spectral premise](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | Identification of the absolute spectral height inequality, Theorem 2.1, p. 9. |
| [Finding](#finding) | [Ope26w U001](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | Theorem 3.3 and the two-layer deductions use the spectral input. |
| [Finding](#finding) | [Ope26w scope](../literature/Ope26w/Yin_U001.md#audit-scope) | Conditional extent of the recorded inspection of the 14 December 2026 edition. |
| [Finding](#finding) | [JT26b edition](../literature/JT26b/readme.md#overview) | Preprint version and inspection limits. |
| [Finding](#finding) | [JT26b comparison](../literature/JT26b/readme.md#normal-closures-and-limits) | Identification of Theorem F with Theorem 9.1 for comparison. |
| [Finding](#finding) | [JT26b p. 2](../../literature/pdf/JT26b--arxiv-v1.pdf#page=2) | Truncated different, least power degree and the conditional second assertion of Theorem 1.2. |
| [Finding](#finding) | [JT26b p. 20](../../literature/pdf/JT26b--arxiv-v1.pdf#page=20) | Common integer, fixed ceiling, spectral assumption and relative degree in Theorem 9.1. |
| [Finding](#finding) | [v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected evidence for class products and labels. |
| [Finding](#finding) | [v383 decision](../../claims/Yin_C_G0345_v383.md#decision-cubic-inertia-reviewed) | Selected primitive cubic action and inertia argument. |
| [Finding](#finding) | [v385 decision](../../claims/Yin_C_G0345_v385.md#decision-cubic-ramification-reviewed) | Selected discriminant exponent bound and scope in the ratio of exponents. |
| [Finding](#finding) | [v730 decision](../../claims/Yin_C_G0345_v730.md#decision-simultaneous-cyclotomic-norms-reviewed) | Selected finite-place inequality and ratio calculation. |
| [Finding](#finding) | [v964 decision](../../claims/Yin_C_G0345_v964.md#decision-simultaneous-movement-comparison) | Selected uniform movement and truncation results. |
| [Finding](#finding) | [v965 decision](../../claims/Yin_C_G0345_v965.md#decision-truncated-differents-in-normal-closures) | Selected finite comparison, field selection, discriminant estimates and conditional scope. |
| [Finding](#finding) | [v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Selected growing range and clarification of the constant order. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Prior independent coverage of compression and the label size. |
| [Finding](#finding) | [R562 v408](Yin_R_G0562_v408.md#cubic-inertia-review) | Prior independent coverage of uniform reciprocity, finite inertia and the individual trace action. |
| [Finding](#finding) | [R562 v418](Yin_R_G0562_v418.md#finding) | Prior independent checks of the identity, joint exponents and signature bound. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | Prior independent coverage of the finite norm inequality and ratio excess. |
| [Finding](#finding) | [R2185](Yin_R_G2185_v1.md#finding) | Prior independent coverage of both movement comparisons and the common coupling. |
| [Finding](#finding) | [R2186](Yin_R_G2186_v1.md#finding) | Prior independent coverage of local formulas, field selection, ratio costs and conditional height use. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Prior independent coverage of the product action, both estimates and order of constants. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Second independent check of the uniform margin and independent alternating factors. |
