---
author: Yin
---

# Independent review of placewise approximation for matrices and injective images of a diagonal

## Finding

I find the full mathematical argument of [C928 v29](../../claims/Yin_C_G0928_v29.md#statement) valid at its stated scope.
The matrix thresholds and supremum (2)–(3) are unconditional.
For several sites, the impossibility of (12) along an unbounded sequence, the local bounds by \(B_u\), (5) and the multiplication bounds (22) follow under the hypotheses in the candidate's price section.
The source comparison has one pagination slip in the Hay59 reference, detailed below.
This is an intermediate proof review and makes no Task decision.

I performed this review for Sheng Yin at 2027-01-01T04:30 UTC in a fresh isolated agent context with no role in developing the proof.
I checked the entire working file Yin_C_G0928_v29.md at SHA-256 `2297185F721D74D546B7CDFB0C988CE4179D5AF1DCC99F540952991D1CBFFD43`.
I first read the candidate and the relevant mathematical bodies with assessment histories withheld and formed my findings, including an independent integer calculation for the degree-ten example.
I then compared the applicable fixed input decisions, review passages and original source evidence, including the discriminant passage that follows the history in C399 v1.
I received no proof development discussion or author defense.
The earlier reviews below concern input interfaces only.
I take responsibility for the checks of the present argument.

### The two-site threshold

At a finite prime above \(p\), multiplying \(-\operatorname{ord}_v(c)\log p/e_v\) by \(e_v f_v/[F:\mathbb Q]\) gives exactly the negative contribution of that prime to the normalized log norm of the principal fractional ideal.
The local degree \(e_v f_v\) also follows by counting the quotient of the local integer ring by \(p\) using its free \(\mathbb Z_p\)-rank and the \(e_v\) successive residue quotients of size \(p^{f_v}\).
The embedding sum cancels the finite sum, with both members of a complex pair counted.
Over each old finite place the relative degree sum applies to the localization of the old integer ring and the finite separable extension.
Over a real place each new complex pair supplies two extensions, and above a complex pair both old embeddings have the same number of extensions.
Thus the weights add, the entry norms agree on old arrays and the heights descend.
Comparison with a single nonzero entry proves the required nonnegativity.

At infinity the orthonormal lists of Axler 7.70 extend to bases of the two spaces, including for rectangular maps.
At finite places each maximal pivot bounds the elimination multipliers by one and the new block by the old maximum.
Both the operations and their inverses preserve the maximum norm, and all their exterior operations have integral entries.
The determinant inner product makes exterior changes unitary at infinity.
Only one entry survives in the rank-order exterior diagonal, which gives (6) without a multiplicity factor.
The same isometries on powers allow the rank budget to be tested on word blocks.

For \(0<\rho<\log r\), the logarithmic factorial estimate is uniform over types, including zero counts.
Keeping all types below \(\rho-\varepsilon\) costs at most a polynomial in \(k\) times \(\exp(k(\rho-\varepsilon))\), eventually within the floored budget.
The omitted blocks contribute their squared lengths with multiplicity at infinity and their largest entry at a finite place.
The finite construction stays over \(F\), and approximating both factors through the budget space over \(F\) preserves the rank bound at infinity.
For a rounded type of entropy above \(\rho\), the budget divided by its multiplicity \(N\) tends exponentially to zero.
Compression to this square block leaves a kernel of dimension at least \(N-R_k\) for the compressed approximant.
The diagonal acts there with norm ratio \(t\) on every vector.
Summing on an orthonormal kernel basis gives the squared lower bound \((N-R_k)t^2\), and a vector normalized by a largest coordinate gives the finite lower bound \(t\).
Mixing with the uniform distribution closes the entropy boundary from above, and compactness closes the upper estimate from below.
This proves the error exponent and permits one common starting power for any finite list with strict slack.

At rank budget one the positive-entropy types are dense for \(r>1\).
The unrestricted maximum is the log maximum modulus at finite places and the log Frobenius norm at infinity by the probability vector proportional to \(s_i^2\).
A larger discount forces the zero matrix, which also handles rank one at every positive discount.
At the other endpoint only the uniform type remains in the limit.
For unequal moduli moving mass toward the larger modulus gives positive first variation of the linear term and zero first variation of entropy.
Consequently each positive limiting threshold strictly exceeds the threshold at that place for every fixed positive discount.
Equal moduli give limiting rate zero.
Almost all finite places have integral entries and a unit maximal minor, so every positive limiting rate can be approached with a single discount on a finite set.
Summation gives (3), including the empty set, the scalar top exterior power in the invertible case and the vanishing rates for \(I_r\).

### The price assumptions and the exact boundary

The implication uses one price over the fixed field \(L\) on all finite placements in the given Euclidean space, with the same values on tensors over \(F\).
It needs product additivity, the stated scalar and zero conventions, grouping and unit invariance, restriction monotonicity, the diagonal value and ordinary sum bound, translation invariance, positive homogeneity and joint convexity through coincidences.
The Gaussian normalization gives the segment length by the mean positive part of a standard normal.
The arithmetic input is (8) for fixed signed arrays with \(L\)-approximants at one actual place \(u\), including the factor \(n_u\).
Paper I states this implication for an ordinary extension of an admissible rational Euclidean price.
The review leaves existence of such prices and the proof of that arithmetic theorem outside the conclusion.

In (9) the old basis indices are retained, so their readings can be added and discarded locally.
The exponent sum is \(s(q-1)+g-h-\sum_{j=2}^s v_j+(s-1)v_1\) and lies in \([0,2s(q-1)]\).
Interpolation at distinct nonzero rationals is a restriction using a single shared evaluation label.
On the resulting support the first sum of local weights equals \((g-h)^2\).
After it vanishes the equation for the \(v_j\) gives the second sum \(\sum_{j=2}^s(v_j-v_1)^2\).
For each specialization the total degrees on a power lie between zero and \(nB_0\), even with negative individual weights.
Only factors of degree zero can contribute to degree zero, and extracting this coefficient costs at most the fixed placement width times \(\log(nB_0+1)\) beyond the input price.
Division by \(n\) removes this cost.
The free common \(v_j\) returns a diagonal on \(C\), and applying the construction to \(q^n\) labels removes the size factor in the first interpolation.
A single reader uses a wire, an existing reader permits local duplication and a one-valued label requires only a unit leg.

For (10) the signed sum of normals uniquely maximizes projection in its own chamber, since every other sign pattern loses a strictly positive term.
The coordinate normals give a lower bound of one before dilation.
Local duplication at the original positions preserves the tensor price, and at the poles the full tuple permits reversible conversion to a \(K\)-label with the sign handled once.
Midpoint convexity and dilation give the claimed upper bound at \(tp+y_j\), including collisions.
Each extra reader enlarges the available set and the copying costs telescope.
At every outer pole the incoming subtuple decodes exactly one support element.
Its sign at one pole cancels the original coefficient, and erasure sums one contribution for each decoded label.
For a generic direction the competing poles lose a quantity growing linearly in \(t\).
The limiting width increment for leg \(j\) is therefore \(g\cdot(p-y_j)\) if selected and zero otherwise.
The uniform bound by the largest pole norm plus the largest leg position norm permits integration, also in dimension one where both sphere points are generic.
The input alphabet product is \(K\) in each chamber, cancelling the pole term and giving (10).

For the box, a supplying copy at \(y-e_i\) precedes the receiving copy at \(y-e_{i_*}\) by the positive projection difference \(g\cdot(x_{i_*}-x_i)\).
Each check solves for a symbol with coefficient one modulo \(Q\), including composite \(Q\).
Independent relabelings at both ends are bijections and every solution carries a single sign.
Thus every incoming word completes uniquely for every chamber with the same relabelings, even when physical positions coincide.
There are \(m(M-N)\) boundary ports, of which \(A=(m-1)(M-N)\) are inputs.
Distinct translates give \(M>N\) and the added faces give \(M-N\le mR^{m-1}\).
The \(Q^A\) signed entries give height \(A\log Q/2\).
Subtracting the internally supplied inputs from all check inputs leaves \(N\max_i g\cdot x_i\) plus linear terms after division by \(\log Q\).
Symmetry kills the linear terms, and the resulting lower bound matches the price of the translated copies before local contractions.
This proves the exact equality in (11) for every signed permutation choice.

### Error control and the fixed target in the height test

For the all-error contraction the finite-place maximum inequality applies term by term with \(N\) factors bounded by \(e^{-ak}\).
At infinity the output permutations with signs are isometries.
Any two distinct input words differ at a port whose independent signs annihilate their expected inner product.
The independent permutations take each word uniformly through the input alphabet, so the common diagonal of the expected Gram matrix is \(\|C_0\|_u^2/b\), also for complex coefficients with the adjoint.
The two transformations on an internal edge are independent, leaving the next input transformation independent of all processed nodes.
Tensoring the Gram matrix with identities on the waiting factors gives the conditional squared Frobenius multiplier in (15).
Starting at \(Q^A\), the checks contribute one each and the error copies contribute at most \(e^{-2ak}\) each.
Some choice therefore gives (14), and the ideal array for exactly that choice still satisfies (11).

Using identical maps for the ideal and expanded copies makes \(B-B'\) precisely the all-error contraction.
Every retained term saves at least \(\delta k\) from a \(Z\) and pays at most \(Nw(S)\log 2\) for the other factors by subtraction.
Summing at most \(2^N\) terms adds at most \(NW\log 2\).
This gives (16) on the original boundary without reading any label from the approximate support.

The order of choices is essential.
Fix \(u,a,\delta,C\), then take \(R\) so \(n_u aN>AC\), possible since \(A/N\le m(m-1)/R\).
With \(N,A,W\) fixed, select one large available \(k\) and freeze \(Q,B,B'\) and the permutations.
A word with at least half \(B'\) saves at least \(lG_k/2\) before the charges from the errors and the sum, together bounded by \(2lW\log 2\).
Every discarded word has more than half error factors, and the bound \(\|B'\|_u\le2\|B\|_u\) and the number of words cost at most \(2l\log 2\) in the log norm.
The resulting discount and rate are positive constants as \(l\) grows.
The weighted rate exceeds \(ACk/2\ge h(B)\), contradicting (8) for this one fixed target.
This excludes (12) for varying alphabets of at most exponential size.
A nonzero tensor restricts to a nonzero scalar, so the zero price for rank one also precludes a positive rate.

### Recovery over the splitting field

The injective maps and their left inverses over \(L\) give \(H(T)=w(S)\log r\).
For \(r=1\) multiplicativity of the column norms gives \(B_u=0\).
For larger \(r\), the uniform mean log modulus in leg \(j\) is \(b_j\) by (6).
The closed lower tail ending at \(b_j-\varepsilon\) misses the unique entropy maximizer.
Counting types and taking a common positive exponent over the finitely many nonempty tails gives (17), with zero defects on empty tails.
Inverting on the retained coordinates bounds the operator norm in each leg by \(e^{-k(b_j-\varepsilon)}\).
Application along fibers gives (18), and inserting the bound from (1) leaves exponent \(\eta_u\log D/2-k(a_v-B_u-m\varepsilon)\) in (19).

At infinity at least one untouched leg distinguishes the diagonal summands orthogonally when a single complementary projection is applied.
The squared error there is the trace \(c_j\), and all other projections contract.
Telescoping gives the relative bound \(me^{-ck/2}\).
The target alone then gives \(B_u\ge0\) on taking \(k\) to infinity before sending \(\varepsilon\) to zero.
If \(a_v>B_u\), positive \(\gamma\) leaves exponential slack.
For each fixed power the local inverse maps can be approximated separately by matrices over \(L\) by density and continuity on the given approximant.
These maps preserve the required price inequality by restriction and leave any fixed positive rate below \(\min(\gamma,c/2)\) for large \(k\).

At a finite place the kernel of inclusion followed by quotient by the row space of \(Q_j\) loses at most \(c_j\) dimensions on the preceding coordinate set.
Normalizing a maximal-modulus full minor produces identity columns on \(J_j\) and integral coefficients elsewhere by the replaced-column determinants.
Every retained row is fixed on the right by \(Q_j\).
After restriction to rows indexed by \(J_m\), a column in \(J_m\) gives the same basis vector in every leg.
A column removed at step \(j\) can occur off the identity only in leg \(j\), since the removed sets are disjoint.
At least one other leg kills it.
This proves (21) over \(L\) with integral output maps, hence also the diagonal identity after reduction.
The added maps contract the maximum norm, giving \(B_u\ge0\) from the exact target.
The ratio \(D'/D\ge1-\sum_j c_j/D\) tends to one, so replacing \(D\) by \(D'\) leaves at least half the price saving for large powers.
Both recoveries contradict (12) under a strict excess.
Assigning \(a_v\) to every place above \(v\) and using nonnegativity elsewhere now gives (5) with the original weights.

### Multiplication and the dimension example

Monic reduction is integral and the identity slice forces unit maximum at every prime.
For coefficient columns, evaluation followed by coordinatewise multiplication and interpolation has coefficients \(\sum_s V_{si}V_{sj}(V^{-1})_{ls}\).
Thus the two input legs use transposes, and the output uses the inverse.
The Vandermonde determinant is nonzero by squarefreeness.
The product of determinant moduli is \(|\det V|_u^2|\det V|_u^{-1}=|\Delta|_u^{1/2}\).
At \(p\) its log is \(-\operatorname{ord}_p(\Delta)\log p/2\), and at infinity the log is \(\log\Delta/2\).
Division by \(d\) with the subtraction in \(B_u\) yields precisely the two signs in (22).
The scalar exterior heights vanish globally.
The argument uses the polynomial discriminant and includes degree one, reducible squarefree inputs and products with distinct coprime cyclotomic factors after recomputing all data.

For \(P_{10}\) I computed the columns by \(v_t=-\sum_{j=0}^9 a_j v_{t-10+j}\) from the ten basis vectors.
All nine displayed rows agreed, with squared lengths \(8,5,4,4,4,7,7,14,14\).
Summing over the hundred ordered input pairs gave \(330\).
Fraction-free elimination on the matrix with column \(k\) equal to \(\sum_{j=1}^{10}j a_j v_{j-1+k}\) for \(0\le k<10\) gave determinant \(-1332031009\).
This is multiplication by \(P_{10}'\), so the nonzero determinant excludes repeated roots and the Vandermonde product gives discriminant \((-1)^{45}(-1332031009)=36497^2\).
This checks the two cited values independently and gives the conditional zero rate at two and total upper bound \(\frac12\log 33\).

For the companion matrix the determinant is a unit and the squared Frobenius norm is \(d+\sum_{j=1}^{d-1}a_j^2\).
Formula (3) gives the displayed supremum, including \(d=1\).
Substitution in \(P_{10}\) preserves the seven interior squares and gives degree \(10n\).
The sign at one and growth on the positive axis give a root above one.
Each root gives \(n\) roots counting multiplicity with the same combined log contribution, and the leading coefficient is unchanged.
For \(n>1\) distinct lifts of a nonzero root have a common \(n\)-th power.
The example has fixed positive total measure as the companion supremum tends to zero.
The result leaves the same-lift arithmetic construction and the case of noninjective legs unresolved.

### Source completeness and limits

I checked the cited primary passages against their local records at the scopes below.
The archived Paper I, VII.A and VII.B files match the recorded SHA-256 values for revision `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
Paper I uses natural logarithms and permits separate approximants under a common fixed saving.
The convexity specialization uses a coupling with all legs choosing the same endpoint, and the shared-label value in natural units is the width times \(\ln Q\).
I checked the copying, pole, box, signed averaging and repetition arguments as adapted here.
The earlier planar inspections and the supremum in Ope26j supply no fixed price for this proof.
The local laws and the section comparisons serve only the stated comparisons.
I accept the standard valuation, ideal norm, singular value and centered Jensen inputs at their stated scopes.
I did not audit the complete source proofs or any companion formalizations.

There is one locator correction in the [dimension discussion](../../claims/Yin_C_G0928_v29.md#scope).
Hay59 printed pages 3–4 are PDF pages 7–8.
The candidate gives PDF pages 8–9, which are printed pages 4–5.
Its link correctly reaches (1.2) on printed page 4, PDF page 8.
I checked the rendered formula and the boundary argument.
After removing zeros at the center, the interior correction adds \(\log(1/|\alpha|)\) per interior root to the log modulus at zero, and boundary roots give integrable logarithms and zero correction.
This yields the stated root sum with the leading coefficient and the empty sum for constants.
The pagination slip leaves the mathematical input resolved.

### Hay59 citation clarification

At 2027-01-01T04:37 UTC I checked only the Hay59 citation in C928 v29 at SHA-256 `82F2FC855689857FE1169301A9757B2AEA68E6840B21D190E38A5A7AEC83EDD9`.
Reversing the single change from PDF pages 8–9 to 7–8 reproduced the original candidate digest recorded above.
The corrected range matches printed pages 3–4 and retains the link to (1.2) on PDF page 8.
This clarification preserves the proof, all estimates and the mathematical finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v29.md#statement) | I checked all quantifiers, norms, prices, thresholds and conclusions (1)–(5). |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0928_v29.md#origin) | I checked the scope of the comparison and its dependence on the alphabet size. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_G0928_v29.md#norms) | I checked extension weights, isometries, exterior bases and (6). |
| [Finding](#finding) | [Rank budget](../../claims/Yin_C_G0928_v29.md#rates) | I checked (7), truncation, density, the kernel bound and both budget endpoints. |
| [Finding](#finding) | [Small discounts](../../claims/Yin_C_G0928_v29.md#limit) | I checked strictness, simultaneous attainability and the finite support of (3). |
| [Finding](#finding) | [Price hypotheses](../../claims/Yin_C_G0928_v29.md#axioms) | I checked the single price, Gaussian normalization and the precise use of (8). |
| [Finding](#finding) | [Copying](../../claims/Yin_C_G0928_v29.md#copy) | I checked both local weight identities, interpolation and the power limit in (9). |
| [Finding](#finding) | [Determining indices](../../claims/Yin_C_G0928_v29.md#flux) | I checked the pole construction, signed decoding and the integral limit in (10). |
| [Finding](#finding) | [Box](../../claims/Yin_C_G0928_v29.md#box) | I checked every sweep, the input count, height and both price inequalities in (11). |
| [Finding](#finding) | [Boundary error](../../claims/Yin_C_G0928_v29.md#error) | I checked (12)–(16), endpoint independence, the complex Gram identity and the price of the sum. |
| [Finding](#finding) | [Fixed target](../../claims/Yin_C_G0928_v29.md#power) | I checked the order of choices, word bounds and the contradiction at one place. |
| [Finding](#finding) | [Partial inverses](../../claims/Yin_C_G0928_v29.md#inverse) | I checked the entropy defects, norm product and exponent in (17)–(19). |
| [Finding](#finding) | [Infinite places](../../claims/Yin_C_G0928_v29.md#infinite) | I checked the trace computation, (20) and approximation over the fixed field. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0928_v29.md#finite) | I checked the nested row spaces, integrality, (21), retained discount and summation. |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_G0928_v29.md#algebra) | I checked the dual legs, determinant product and each inequality in (22). |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0928_v29.md#ten) | I recomputed the remainder vectors, discriminant and norm. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_G0928_v29.md#scope) | I checked the companion formula, substitution, root convention and remaining limitations. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0928_v29.md#sources) | I checked the cited statements and limits of their use. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I used the relative degree and ideal norm calculation and checked the Euclidean norm extension separately. |
| [Finding](#finding) | [C928 v7 multiplication](../../claims/Yin_C_G0928_v7.md#multiplication) | I checked the quotient product and distinct-root evaluation as the underlying maps. |
| [Finding](#finding) | [C928 v7 controls](../../claims/Yin_C_G0928_v7.md#controls) | I matched the degree-ten polynomial alone. |
| [Finding](#finding) | [C399 v1](../../claims/Yin_C_G0399_v1.md#lehmer-compact-complete-enumeration) | I compared the polynomial discriminant with the derivative determinant. |
| [Finding](#finding) | [C1021 v6](../../claims/Yin_C_G1021_v6.md#lehmer) | I matched the polynomial and the exact discriminant. |
| [Finding](#finding) | [C928 v1](../../claims/Yin_C_G0928_v1.md#minor) | I checked the role of the common minor for prescribed errors. |
| [Finding](#finding) | [C928 v10](../../claims/Yin_C_G0928_v10.md#statement) | I checked the one-sided comparison in the historical reference. |
| [Finding](#finding) | [C928 v8](../../claims/Yin_C_G0928_v8.md#statement) | I checked that the triangle conclusion concerns charges for wire representations. |
| [Finding](#finding) | [C928 v28](../../claims/Yin_C_G0928_v28.md#gap) | I checked the earlier finite-place gap under its local price assumptions. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the measure and unrestricted degree objective. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the leading coefficient, multiplicities and full integer class. |
| [Finding](#finding) | [S12](../../strategies/Yin_S_G0012.md#mechanism-and-obstacle) | I identified the comparison between matrix and placed tensor prices. |
| [Finding](#finding) | [S13](../../strategies/Yin_S_G0013.md#target-and-mechanism) | I checked the proposed three-site quotient multiplication object. |
| [Finding](#finding) | [S17](../../strategies/Yin_S_G0017.md#target-and-mechanism) | I checked the remaining single-lift requirement only. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion between ideal orders and normalized absolute values. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum including ramified primes in a separable extension. |
| [Finding](#finding) | [Ope26af price](../literature/Ope26af/readme.md#price) | I matched admissibility and the placewise test to the exact field and price. |
| [Finding](#finding) | [Ope26af local laws](../literature/Ope26af/readme.md#local) | I checked the elementary divisor comparison at distance one. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#ope26i-u001) | I checked the field and planar scope of the earlier inspection. |
| [Finding](#finding) | [Ope26i copying](../literature/Ope26i/Yin_U001.md#shapes) | I compared the interpolation and returned diagonal in the four-shape inspection. |
| [Finding](#finding) | [Ope26j U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | I checked the planar supremum and two-error hypotheses as context. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability normalization. |
| [Finding](#finding) | [Den09 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the one-variable deduction and its attribution. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center restriction, boundary zeros and sign in (1.2). |
| [Finding](#finding) | [Ope26y U001](../literature/Ope26y/Yin_U001.md#euclidean-product-formula) | I checked the asserted system and its algebraic integer scope. |
| [Finding](#finding) | [Ope26ag sections](../literature/Ope26ag/readme.md#sections) | I compared the generic quotients and disjoint products. |
| [Finding](#finding) | [Ope26ah contacts](../literature/Ope26ah/readme.md#specialization) | I compared the joint kernel with the displayed contact construction. |
| [Finding](#finding) | [BGH21](../../literature/pdf/BGH21.pdf#page=4) | I checked the absolute values and embedding sum in Section 2. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | I checked the norm identities in Lecture 6, pages 4–5, used in C933 v4. |
| [Finding](#finding) | [Axl24](../../literature/pdf/Axl24--fourth.pdf#page=287) | I checked 7.70 on printed page 273 for rectangular real and complex maps. |
| [Finding](#finding) | [Paper I definitions](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I checked the two-site value, sum rule and norm conventions on pages 13–14. |
| [Finding](#finding) | [Paper I Theorem 2.2](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked the singleton specialization of (2.3)–(2.4). |
| [Finding](#finding) | [Paper I repetition](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=17) | I compared the fixed-power word selection in Section 2.5. |
| [Finding](#finding) | [Paper I local laws](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked Theorem 3.1 and Example 3.2 at unit distance. |
| [Finding](#finding) | [Ope26i convexity](../../literature/pdf/Ope26i.pdf#page=14) | I checked Proposition 3.3 on pages 14–15 for simultaneous motions. |
| [Finding](#finding) | [Ope26i copying proof](../../literature/pdf/Ope26i.pdf#page=23) | I checked Proposition 5.2 on pages 23–24 for exact shared labels. |
| [Finding](#finding) | [Ope26i width](../../literature/pdf/Ope26i.pdf#page=25) | I checked Theorem 5.3 and the normalized sphere measure. |
| [Finding](#finding) | [Ope26j planar bound](../../literature/pdf/Ope26j.pdf#page=2) | I checked Theorem 1.1 on pages 2–3 for the role of the supremum. |
| [Finding](#finding) | [Ope26j flux](../../literature/pdf/Ope26j.pdf#page=22) | I compared the determining support and pole argument on pages 22–26. |
| [Finding](#finding) | [Ope26j box](../../literature/pdf/Ope26j.pdf#page=28) | I compared the unscaled single-label adaptation and random maps with pages 28–30. |
| [Finding](#finding) | [Ope26y laws](../../literature/pdf/Ope26y.pdf#page=124) | I checked the logarithm conversion and Theorem 3.27 on pages 124–125. |
| [Finding](#finding) | [Paper VII.A](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I checked Theorem 1.1 on pages 3–4 under its word hypotheses. |
| [Finding](#finding) | [Paper VII.B](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=335) | I checked the intersection of the sums of kernels in (45.1). |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | I checked the definition on pages 1–2. |
| [Finding](#finding) | [Hay59 boundary](../../literature/pdf/Hay59--tifr17.pdf#page=7) | I checked the argument on printed pages 3–4 against PDF pages 7–8. |
| [Finding](#finding) | [Hay59 formula](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the centered display on printed page 4 and its continuation. |
| [Finding](#finding) | [Stacks 09E8](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | I checked the degree formula in Remark 15.113.6 of the retained HTML. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the ramification and residue multipliers for C933 v4. |
| [Finding](#finding) | [R1676](Yin_R_G1676_v1.md#finding) | I checked the recorded scope for the polynomial and multiplication in C928 v7. |
| [Finding](#finding) | [R607](Yin_R_G0607_v1.md#whole-lehmer-core-independent-finding) | I compared the discriminant cited for C399 v1. |
| [Finding](#finding) | [R3156](Yin_R_G3156_v1.md#finding) | I compared the degree-ten discriminant in the first C1021 v6 review. |
| [Finding](#finding) | [R3157](Yin_R_G3157_v1.md#finding) | I compared the same value in the second C1021 v6 review. |
