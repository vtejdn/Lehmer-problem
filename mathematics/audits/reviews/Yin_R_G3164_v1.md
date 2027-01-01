---
author: Yin
---

# Independent review of placewise matrix rates and images of a common diagonal

## Finding

I found no mathematical gap in the full argument of [C928 v29](../../claims/Yin_C_G0928_v29.md#statement) at the stated scope.
The matrix thresholds and supremum are unconditional.
The several-site bounds, including the multiplication example, follow for the single price on the fixed extension satisfying the listed assumptions.
The proof gives neither existence of that price nor a verdict on either Lehmer Task.

I performed this isolated agent review for Sheng Yin at 2027-01-01T04:27 UTC in a fresh context with no role in developing the proof.
I checked the entire working file with SHA-256 `2297185F721D74D546B7CDFB0C988CE4179D5AF1DCC99F540952991D1CBFFD43`.
The hash covers the whole file, and the mathematical scope runs from the opening comparison through the final source discussion.
I received the fixed candidate, review instructions and the Task scope without proposer discussion or defenses.
I formed my first findings from the proof and the relevant mathematical texts with assessment histories withheld, including an independent calculation of the discriminant.
I then compared the selected input decisions, the relevant portions of their reviews, the cited passage of C399 following its history and the source evidence below.
I used no earlier verdict to establish a step of v29.

### Norms and attainable matrix rates

The finite weight times the log modulus of a scalar is \(-f_v\operatorname{ord}_v(c)\log p/[F:\mathbb Q]\), since \(p\) has order \(e_v\) and the local degree is \(e_v f_v\).
Indeed the quotient of the local integer ring by \(p\) has \(e_v\) successive residue quotients of dimension \(f_v\) over \(\mathbb F_p\).
By the principal ideal norm identity the finite sum equals \(-\log|N_{F/\mathbb Q}(c)|/[F:\mathbb Q]\), which cancels the sum over embeddings counting both members of a complex pair.
In an extension the relative \(ef\) sum over a fixed prime is the extension degree, and counting extensions of embeddings gives the same weight identity at infinity.
Every extended modulus agrees on the original entries.
This proves invariance for the specified array heights, and comparison with one nonzero entry gives nonnegativity.
The infinite norm is the Euclidean norm of all entries even for complex arrays.

Axler's two orthonormal lists give the required rectangular diagonal over each infinite completion.
At a finite place maximum pivots keep both changes and their inverses integral even when the pivots have denominators.
Taking minors preserves this integrality, and the determinant inner product makes the increasing wedges orthonormal at infinity.
The exterior array of order equal to the rank therefore has norm equal to the product of the positive diagonal moduli, with no factorial or ambient dimension factor.
Products of the changes are still isometries on powers.

For \(0<\rho<\log r\), the multinomial estimate is uniform including zero counts.
Keeping all types below \(\rho-\varepsilon\) costs at most a polynomial in \(k\) times \(e^{k(\rho-\varepsilon)}\), within the integer budget eventually.
The remaining types contribute their maximum modulus at finite places and a sum of squared moduli with multiplicities at infinity.
The latter produces exactly the half entropy in (2).
At infinity approximating both factors of a factorization through the budget dimension by \(F\)-matrices preserves the rank inequality and approximates the error arbitrarily closely.

For the converse, rounding any type of entropy strictly above \(\rho\) gives a square block of size \(N\) with \(R_k/N\) exponentially small.
Restriction of any approximant has a kernel of dimension at least \(N-R_k\).
On its orthonormal vectors the diagonal block has length \(t\), giving squared error at least \((N-R_k)t^2\).
A finite-place kernel vector scaled by a largest coordinate gives entry error at least \(t\) by the ultrametric inequality.
These arguments allow arbitrary off-diagonal entries and impose no size or denominator bounds elsewhere.
Mixing with the uniform vector approaches the entropy boundary from above, and compactness gives convergence of the upper maxima as \(\varepsilon\) decreases to zero.
Thus the error exponent has a limit along all powers.
Strict slack allows actual approximants for every sufficiently large power, with one starting power for a finite set of places.

At budget one the positive-entropy lower bound reaches the unrestricted maximum by continuity for \(r>1\).
That maximum is the log of the largest modulus at a finite place and the log Euclidean norm at infinity by taking \(q_i=s_{v,i}^2/\sum_h s_{v,h}^2\) and applying \(\log x\le x-1\) to \(q_i/p_i\) for any competing distribution \(p\) on its positive coordinates.
Below budget one only zero is allowed, which also handles rank one at every positive discount.
As the discount decreases to zero the feasible sets shrink to the uniform distribution.
For unequal moduli the first variation toward a larger modulus is positive there while the entropy derivative vanishes.
This excludes equality with a positive limiting rate at every fixed discount.
For a strict finite list one first chooses a common small discount and only then lets the common power grow.
Integral entries and a unit maximal minor force all moduli to be one away from finitely many finite places.
Summing therefore yields (3), including the empty choice when all thresholds vanish.

### Exact support and the price of the boundary

The assumed geometry applies to the same price at all intermediate placements, including collisions.
The Gaussian normalization gives length on a segment by the mean positive part of one standard normal coordinate.
For (9) the local exponents total \(s(q-1)+g-h+(s-1)v_1-\sum_{j=2}^s v_j\) in the interval from zero to \(2s(q-1)\).
Distinct rational evaluations suffice over \(L\).
After imposing the linear relation the first weight is \((g-h)^2\), and imposing its zero set makes the second weight \(\sum_{j=2}^s(v_j-v_1)^2\).
Each specialization on powers has only linearly many interpolation summands because the total weight on the current support is nonnegative and bounded per factor.
The price overhead divided by the power tends to zero.
The free common \(v_j\) returns the old diagonal, and repeating with \(q^n\) labels removes the size factor from interpolation.
The singleton, repeated-site and one-label cases use local duplication, a single wire or a unit leg as appropriate.

For (10) the signed sums of normals separate chambers strictly, and the coordinate normals guarantee the required projection margin even in dimension one.
The replicated tensor carries each coefficient once.
Local duplication is reversible at the old positions, and at the chamber points the complete tuples give a reversible encoding of the \(K\) labels with the sign handled at one point.
Convexity and homogeneity on these same legs bound the price at the sum of the placements.
Copying each determining index to the outer points telescopes the width increments.
Bijectivity permits decoding the complete tuple at each outer point and erasure of the original legs without multiplicity.
For almost every direction every competing point loses a strictly positive projection times \(t\).
The width difference integrands are bounded by the sum of the two maximum radii, so integration of their limits is valid.
The determining dimensions multiply to \(K\), canceling exactly the term \(w(P)\log K\).

I checked the sweep with unrelated permutations at every port, including both ends of each contraction.
Inverting each incoming permutation recovers the node's own symbols, and the additive check solves for one missing symbol in any cyclic group.
The outgoing permutations then specify the wire values uniquely.
Every supplying copy precedes the receiving level strictly, so ties and coincident physical positions introduce no feedback.
The unique internal assignment contributes a single sign for each incoming word in every chamber with the same transformations.
There are \(M-N\) unconnected ports of each kind and \(A=(m-1)(M-N)\) inputs.
This gives \(Q^A\) support points and height \(A\log Q/2\) by the infinite weights.
Subtracting the internally supplied ports leaves only \(N\max_i g\cdot x_i\) after discarding linear terms under the integral.
The resulting lower bound matches the construction cost \(Nw(S)\log Q\).

### Arbitrary errors and order of choices

At a finite place each contracted summand contains all \(N\) small factors and the maximum bound survives addition.
At infinity two distinct input words differ at a port whose independent signs kill their Gram entry, and the product permutations distribute a fixed word uniformly.
The output permutations cancel in the Gram matrix formed with the conjugate transpose.
With each input transformation independent of the processed nodes, inserting the conditional Gram matrix tensored with the identity on unused factors multiplies the expected squared norm by one at a check and at most \(e^{-2ak}\) at an error copy.
Starting from squared norm \(Q^A\) gives a single choice meeting (14).
The exact price and support count hold for that choice independently of the sweep used for averaging.

Subtracting the all-error contraction leaves at most \(2^N\) terms each saving \(\delta k\) on at least one copy before the additive costs in (16).
The other copies cost at most \(w(S)\log Q+w(S)\log 2\) by subtraction.
No support reading, interpolation or decoding is applied to an approximant.
The fixed positive \(n_u\) allows choosing \(R\) with \(n_u aN>AC\) since \(A/N\le m(m-1)/R\).
With \(R\) fixed, \(W\) is fixed and one available large \(k\) makes both the saving \(G_k/2-2W\log 2\) and the rate \(akN/2-2\log 2\) positive with weighted rate exceeding \(A\log Q/2\).
Each kept word has at least \(l/2\) copies of \(B'\), and each discarded word has more than \(l/2\) errors.
The two norm losses come from at most \(2^l\) words and the bound \(\|B'\|_u\le2\|B\|_u\).
Only \(l\) now grows, so (8) applies to a single fixed signed tensor and gives the contradiction.
This also covers varying alphabets under the stated exponential cap.

### Inverse maps at each extension place

The injections and their left inverses over \(L\) give the target price by restrictions in both directions.
For rank one the norms multiply and every nonzero tensor restricts to a scalar, ruling out a positive saving with a nonzero approximant.
For higher rank, the discarded types for each inverse lie in a compact set separated from the unique entropy maximizer by the fixed loss \(\varepsilon\) in average log modulus.
This gives a common exponential defect bound for the finitely many legs, with zero defect allowed.
Transport back uses the domain basis of each map separately.
The fiber estimates bound the norm of the tensor product of inverses by the product of their operator bounds, so the transformed error in (1) has exponent at most \(\eta_u\log r/2-(a_v-B_u-m\varepsilon)\) per power.

At infinity the other legs distinguish the diagonal summands orthogonally since \(m\ge2\).
Consequently applying one complementary projection gives squared norm precisely its trace \(c_j\) in any domain basis obtained by the unitary or orthogonal change.
Telescoping with contractions costs at most \(\sum_j\sqrt{c_j}\) in norm, without requiring that the projections commute on a shared index space.
On the target this gives \(B_u\ge0\) by first taking large powers and then decreasing \(\varepsilon\).
Under a strict rate violation the resulting relative error decays exponentially.
For each fixed approximant and power, density permits replacing the individual completion maps by \(L\)-maps within the extra error allowance in the proof.
Only the resulting restrictions over \(L\) need a price, and there is no uniform bound required on the original approximants.

At a finite place elimination stays in \(L\), and conjugating the coordinate projection by the integral domain change gives an integral idempotent.
Restricting the quotient map modulo its row space to the coordinates in \(J_{j-1}\) loses at most \(c_j\) dimensions.
A largest nonzero maximal minor normalizes the intersection basis over \(L\), with all other entries integral by the replaced-column determinant ratios.
The rows are fixed under right multiplication by \(Q_j\).
An index removed at step \(j\) was an identity column in every earlier step and lies outside the allowed support at every later step.
Restricting to the rows indexed by \(J_m\) drops its pivot row in each earlier leg.
Since \(m\ge2\), at least one other leg kills this column, and the common surviving columns are identity columns in the same order.
This proves (21) exactly and after reduction even over the two-element field.
The original minor need never be inverted in the residue field.

The extra integral maps are contractions, so the norm-one diagonal gives \(B_u\ge0\) also here.
Since \(D'/D\to1\), the price loss \(w(S)\log(D/D')\) is eventually smaller than \(k\delta/2\), and \(2\le D'\le r^k\) eventually.
Both local contradictions therefore use precisely the flexible statement (12).
The field and price remain fixed for all powers.
Giving the old rate to every place above a tested place requires no simultaneous choice of inverse maps across places.
The nonnegative bounds elsewhere and the weight identity give (5).

### Arithmetic specialization and exact checks

Evaluation on distinct roots is invertible, with determinant \(\prod_{i<j}(\alpha_j-\alpha_i)\) by alternation, degree and leading monomial.
The two inputs use transposes and the output uses the inverse, so the product of determinant moduli is \(|\Delta|_u^{1/2}\).
Monic reduction is integral and the identity slice forces maximum modulus one at every finite prime.
This gives the finite valuation term \(\operatorname{ord}_p(\Delta)\log p/(2d)\) and the archimedean correction \(-\log\Delta/(2d)\) in (22).
The three top exterior arrays are scalars of height zero.
The calculation includes degree one and reducible squarefree polynomials, with all data recomputed upon adjoining distinct cyclotomic factors coprime to the original polynomial.

For the displayed \(P_{10}\) I computed the determinant of the \(19\) by \(19\) Sylvester matrix with nine shifted coefficient rows of \(P_{10}\) followed by ten of its derivative in descending order.
Fraction-free elimination with exact divisions gives resultant \(-1332031009\), hence discriminant \((-1)^{45}(-1332031009)=36497^2\).
It is nonzero and odd, so (22) forces zero precision at two under the price hypotheses.
I divided each monomial through degree eighteen directly by the monic polynomial and compared every coordinate of the nine displayed rows.
Their squared lengths are \(8,5,4,4,4,7,7,14,14\).
Summing over the hundred ordered input pairs gives \(55+275=330\), hence height \(\tfrac12\log330\) and bound \(\tfrac12\log33\).

For the companion matrix with unit constant term the determinant is a unit and the squared Euclidean norm is \(d+\sum_{j=1}^{d-1}a_j^2\).
The seven interior terms of \(P_{10}(z^n)\) yield the stated supremum tending to zero.
Since \(P_{10}(1)=-1\), there is a real root above one.
Each root contributes the same total after substitution, including multiplicities, and the leading coefficient is unchanged.
For the circle formula one removes zero roots before applying centered Jensen at radius one, and boundary zeros have integrable logarithms and zero correction.
The total natural logarithmic measure stays positive and fixed in this example.
The shrinking matrix supremum supplies no shrinking measure or general lower bound.

### Source coverage and limits

I found the cited evidence sufficient for the mathematical uses above.
I accepted the standard singular value, valuation, ideal norm, degree and centered Jensen inputs at the stated interfaces.
I checked the indicated source units and selected original passages, including the orthonormal-list argument, the ideal identities and the boundary-zero calculation.
The integral normalization comes from Den09 v1 and the explicit one-variable root sum follows by the indicated deduction using Hay59.
The fixed Claim decisions and reviews for C933 v4, C928 v7, C399 v1 and C1021 v6 agree with the uses of field weights, the power basis and the degree-ten data.
The earlier single-minor comparison is used only in its one-sided scope.
The wire calculation, the separate finite-place law and the strategy references serve as context.

I compared the statements and adaptations on the cited pages of Ope26i and Ope26j, including the exact decoding and the signed permutation calculation.
The planar source units have narrower scopes than the present assumptions.
I checked the price convention, the one-place specialization of Theorem 2.2, the repetition step and the distance-one matrix formula in Ope26af.
The three December 30 papers use the archived revision `a2bbc6fd79ca59f967fa6599169d1e688ca75185` identified by their source notes.
Ope26y converts its base-two charges by multiplication by \(\log 2\).
The generic disjoint-subword quotients in VII.A and the intersected contact kernels in VII.B supply no power-basis identification here.
The review uses no existence assertion, transfer between different price systems, or general theorem on noninjective splittings.
I did not re-audit the complete external proofs or the unrelated conclusions of the cited Claims.

At 2027-01-01T04:38 UTC I checked only the Hay59 citation clarification in C928 v29 with SHA-256 `82F2FC855689857FE1169301A9757B2AEA68E6840B21D190E38A5A7AEC83EDD9`.
Restoring the previous PDF page range in memory reproduced the original candidate digest recorded above.
Printed pages 3–4 correspond to PDF pages 7–8, with the boundary-zero argument spanning both pages and formula (1.2) on PDF page 8.
This correction preserves the proof, all estimates and the original finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0928_v29.md#origin) | I separated the earlier rank and wire comparisons from the present optimization problem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v29.md#statement) | I checked (1) through (5), the quantifiers, the local thresholds, the common discount, the splitting assumption and the stated applications. |
| [Finding](#finding) | [Heights and bases](../../claims/Yin_C_G0928_v29.md#norms) | I checked the product formula, extension weights, entry norms and (6) in both local settings. |
| [Finding](#finding) | [Rank budget](../../claims/Yin_C_G0928_v29.md#rates) | I checked the count estimates, feasible truncations, approximation over the original field, arbitrary kernel bounds and endpoint budgets. |
| [Finding](#finding) | [Common discount](../../claims/Yin_C_G0928_v29.md#limit) | I checked strictness, simultaneous attainment below the limiting rates, finite support and the supremum. |
| [Finding](#finding) | [Geometric hypotheses](../../claims/Yin_C_G0928_v29.md#axioms) | I checked the width normalization and the required properties of one price, including (8) at a single weighted place. |
| [Finding](#finding) | [Copying](../../claims/Yin_C_G0928_v29.md#copy) | I checked the interpolation degree, both nonnegative total weights and the two uses of powers in (9). |
| [Finding](#finding) | [Determining indices](../../claims/Yin_C_G0928_v29.md#flux) | I checked the chamber construction, placement inequality, exact decoding, domination and cancellation in (10). |
| [Finding](#finding) | [Box](../../claims/Yin_C_G0928_v29.md#box) | I checked all signed port permutations, the sweep, physical collisions and the support, height and price in (11). |
| [Finding](#finding) | [Boundary error](../../claims/Yin_C_G0928_v29.md#error) | I checked (12) through (16), independence on each edge, the complex Gram average and the price of the retained sum. |
| [Finding](#finding) | [Fixed target](../../claims/Yin_C_G0928_v29.md#power) | I checked the choice of box before power and the two strict exponents for repetition of one signed boundary. |
| [Finding](#finding) | [Truncated inverses](../../claims/Yin_C_G0928_v29.md#inverse) | I checked the basis transport, entropy defect, operator bounds and exponent in (17) through (19). |
| [Finding](#finding) | [Infinite places](../../claims/Yin_C_G0928_v29.md#infinite) | I checked (20), the trace argument, nonnegativity and the approximation of local maps by field maps. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0928_v29.md#finite) | I checked the nested pivot sets, disjoint discarded supports, reduction of (21), retained discount and summation over places. |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_G0928_v29.md#algebra) | I checked both dual inputs, interpolation, discriminant factors and all three bounds in (22). |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0928_v29.md#ten) | I recomputed the discriminant, the table, the squared tensor norm and the height comparison. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0928_v29.md#scope) | I checked the companion cost, the power substitutions and the unchanged total measure. |
| [Finding](#finding) | [Source comparisons](../../claims/Yin_C_G0928_v29.md#sources) | I checked the scope of the price laws, normalization conversions and the two section-map comparisons. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the original unrestricted degree and logarithmic objective as context only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain, multiplicities and leading coefficient in the total measure. |
| [Finding](#finding) | [C928 v1](../../claims/Yin_C_G0928_v1.md#minor) | I checked the single common minor used for the historical comparison. |
| [Finding](#finding) | [C928 v10](../../claims/Yin_C_G0928_v10.md#statement) | I checked the one-sided interpretation of the earlier estimate. |
| [Finding](#finding) | [C928 v8](../../claims/Yin_C_G0928_v8.md#statement) | I checked the distinct formulation using sums of restrictions of wire products. |
| [Finding](#finding) | [C928 v28](../../claims/Yin_C_G0928_v28.md#gap) | I checked the separate finite-place argument under its local domination and sum hypotheses as a comparison. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked the relative valuation and degree calculation, using only the field and ideal identities. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order, residue norm, normalized valuation and place weights in the v5 conventions. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for all primes above a fixed prime of a finite separable extension. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | I checked Lecture 6, pages 4–5, Propositions 6.6 and 6.7, Theorem 6.10 and Corollary 6.11 for ideal norms. |
| [Finding](#finding) | [Axl24](../../literature/pdf/Axl24--fourth.pdf#page=287) | I checked the fourth edition, Section 7E, result 7.70 on printed page 273 for rectangular real and complex maps. |
| [Finding](#finding) | [Ope26af price notes](../literature/Ope26af/readme.md#price) | I compared the prescribed price, field, weights, norms and fixed-power hypotheses. |
| [Finding](#finding) | [Paper I conventions](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I checked Section 2.1 and the norms on pages 13–14, including the two-site rank formula. |
| [Finding](#finding) | [Paper I height test](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked Theorem 2.2, equations (2.3) and (2.4), at a single place for the assumed price. |
| [Finding](#finding) | [Paper I repetition](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=17) | I checked the selection of words at a fixed power in Section 2.5. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#shapes) | I checked the two weights and the limited field and shape context of the earlier inspection. |
| [Finding](#finding) | [Ope26i convexity](../../literature/pdf/Ope26i.pdf#page=14) | I compared Proposition 3.3 on pages 14–15 with the simultaneous placement assumption. |
| [Finding](#finding) | [Ope26i copying](../../literature/pdf/Ope26i.pdf#page=23) | I compared Proposition 5.2 on pages 23–24 with the interpolation and returned diagonal in (9). |
| [Finding](#finding) | [Ope26i width](../../literature/pdf/Ope26i.pdf#page=25) | I checked the width and common-label formula in Theorem 5.3. |
| [Finding](#finding) | [Ope26j U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | I checked the planar supremum, two-error setting and limits of the recorded theorem inspection. |
| [Finding](#finding) | [Ope26j boundary](../../literature/pdf/Ope26j.pdf#page=22) | I compared the exact replicated placements, determining legs and distant decoding in Lemma 7.1 on pages 22–26. |
| [Finding](#finding) | [Ope26j box](../../literature/pdf/Ope26j.pdf#page=28) | I checked the sweep, port counts and averaging in Section 8.2 on pages 28–30 against the single-label adaptation. |
| [Finding](#finding) | [C928 v7 multiplication](../../claims/Yin_C_G0928_v7.md#multiplication) | I checked the quotient multiplication map used here on the full power basis. |
| [Finding](#finding) | [C928 v7 control](../../claims/Yin_C_G0928_v7.md#controls) | I checked the displayed degree-ten polynomial only. |
| [Finding](#finding) | [C399 v1](../../claims/Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration) | I compared the polynomial discriminant with my signed resultant calculation. |
| [Finding](#finding) | [C1021 v6](../../claims/Yin_C_G1021_v6.md#lehmer) | I checked the matching polynomial and discriminant independently of the trace tests. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and the probability normalization in Section 1 of v1. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked how the leading coefficient and roots enter the one-variable formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses for centered Jensen and the treatment of zeros on the circle. |
| [Finding](#finding) | [Hay59](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the boundary argument and (1.2) on printed pages 3–4 in the TIFR edition. |
| [Finding](#finding) | [Ope26af local notes](../literature/Ope26af/readme.md#local) | I checked the separate role of the local laws. |
| [Finding](#finding) | [Paper I local formula](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked Theorem 3.1 and Example 3.2 at distance one as a comparison only. |
| [Finding](#finding) | [Ope26y U001](../literature/Ope26y/Yin_U001.md#euclidean-product-formula) | I checked the Euclidean system and finite-prime laws at their stated scope. |
| [Finding](#finding) | [Ope26y](../../literature/pdf/Ope26y.pdf#page=124) | I checked the base conversion and Theorem 3.27 on pages 124–125. |
| [Finding](#finding) | [Ope26ag notes](../literature/Ope26ag/readme.md#sections) | I checked the restrictions on the generic section statement. |
| [Finding](#finding) | [Paper VII.A](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I compared the quotient and disjoint-subword product in Theorem 1.1 on pages 3–4. |
| [Finding](#finding) | [Ope26ah notes](../literature/Ope26ah/readme.md#specialization) | I checked the contact-kernel description in Section 45. |
| [Finding](#finding) | [Paper VII.B](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=335) | I checked the intersection of tensor kernel sums in (45.1). |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the recorded coverage of C933 v4 weights and the degree and ideal norm inputs. |
| [Finding](#finding) | [R1676](Yin_R_G1676_v1.md#finding) | I compared the coverage of the v7 multiplication map and degree-ten input. |
| [Finding](#finding) | [R607](Yin_R_G0607_v1.md#whole-lehmer-core-independent-finding) | I checked the discriminant recorded for C399 v1. |
| [Finding](#finding) | [R3156](Yin_R_G3156_v1.md#finding) | I compared the degree-ten discriminant check for C1021 v6. |
| [Finding](#finding) | [R3157](Yin_R_G3157_v1.md#finding) | I compared the second degree-ten discriminant check for the same fixed input. |
