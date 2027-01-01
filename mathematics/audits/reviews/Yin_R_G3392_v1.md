---
author: Yin
---

# Common prime orders, square classes and the obstruction in two rows

## Finding

At 2027-01-01T17:48 UTC I independently reviewed the entire working [C1035 v2](../../claims/Yin_C_G1035_v2.md#statement) for Sheng Yin.
Its SHA-256 was `3225D73BE3CCD10B833F1F594B01BBE6655F96FC5751820636EA1A0B773C712B`.
I found the statements through (11) and their proofs mathematically supported under (1), with the external input (J) accepted at the scope below.
The argument leaves open the case of simultaneous matches with repeated targets.
This finding concerns the intermediate Claim alone and makes no Task decision.

I worked in a fresh Codex context and took no part in developing or repairing the proof.
I received the fixed locator and digest, the objective, the assigned scope and the review instructions.
I first read the candidate and the necessary mathematical passages with assessment histories withheld, including the statements and definitions needed to test the source hypotheses.
I formed my initial findings before consulting the selected decisions, earlier project findings and reported verification evidence.
I received no proof discussion or author defense.
I compared the cited Claim, review and source-unit passages with local revision `71a3a43593022098052e1c3552c47eba2d42cf43`.
The earlier reviews supply evidence only for their own inputs.

### Records, orientations and heights

The leading term contributes \(\log|a_n|\) even for constants.
Removing a power of the variable preserves the boundary modulus and makes the center value nonzero.
The centered Jensen formula adds the interior corrections to the logarithm of that value, with integrable boundary zeros contributing no correction.
At bounded degree the coefficient bounds at measure at most \(\log 2\) give a finite set and the constant two supplies a competitor.
Thus shrinking positive measures would give strict drops in unbounded degree, with monic minimizers after adjusting the sign.
A proper factor of positive measure or a removable zero would contradict strict descent, and the endpoint coefficients have absolute value one below \(\log 2\).
A root of the irreducible minimum is an algebraic integer different from zero and one, so \(\exp\mu<\theta_0\) gives reciprocity by Smyth.
For a root \(\alpha\), the embeddings above each embedding of \(\mathbb Q(\alpha^n)\) agree on the modulus of \(\alpha\).
Writing \(E=\mathbb Q(\alpha^n)\) and \(\gamma=\mathrm N_{\mathbb Q(\alpha)/E}\alpha\), this gives \(m(p_\gamma)=\mu/[E:\mathbb Q(\gamma)]>0\).
A proper power subfield would violate strict descent even at equality.
This rules out distinct roots of torsion quotient and leaves exactly the inverse pairs as labels.

At ceiling one the fixed block theorem gives \(b=d/(2u)\to\infty\) and alternating factors acting separately on the blocks.
The fourth power of a lift preserves its three-cycle and kills all inversions outside the triple since the cube belongs to the sign kernel.
In the oriented case each half product has degree at most \(2u<d\) and height at most \(b\mu/d\).
Its measure is therefore at most \(\mu\), so strict minimality forces torsion.
For (12) one may replace any representative by its inverse and negate its exponent.
In canonical orientations the stabilizer of an index of maximal absolute exponent averages the other exponents on its block, and all other blocks contribute torsion after taking the product over the stabilizer and the other alternating factors.
The resulting absolute exponent per group element is at least \(\max_i |m_i|(1-(r-1)/(b-1))\).
In the inversion case correlation with one sign kills every other summand since uniform even signs have zero pair correlations for \(b\ge3\).
Averaging absolute embedding logarithms of units gives twice their height in that argument.
These checks recover (12) for every choice of representatives.

Consequently Bilu's strictness holds for a single root and for two roots from different pairs, with projective height at most \(2\mu/d\).
The full embedding average has the required orbit law.
The fixed bounded test preceding (13) gives \(Y/N\to\kappa>0\), and multiplying by \(x^N\) costs at most \(N\mu/d\).
For a fixed nonzero character in (14) the signs of the exponents allow both powered moduli to be at least one, at least one strictly larger, on a neighborhood avoiding one in either coordinate.
The positive mass of a continuous minorant there bounds the archimedean contribution below even with negative powers.
The finite contributions are nonnegative and the remaining unit factors cost \(o(1)\) after division by \(N\).
This gives (A) separately for each fixed character.
A subsequence of violating choices would satisfy the same hypotheses, giving uniformity for every fixed test and for the subsequent fixed lists of polynomials.

### Field costs and prime estimates

The relative degree sum gives \(\sum_{\mathfrak q\mid\mathfrak p}e_{\mathfrak q}\ell_F(\mathfrak q)=\ell_K(\mathfrak p)\).
Orders and their pairwise minima scale by the same ramification index, so both \(M\) and \(G\) are invariant under extension.
The principal norm identity bounds \(M\) by height for integral inputs.
At ramified lifts the lost simple weight is at most \(2\delta_F\) because \(e_{\mathfrak q}\le2(e_{\mathfrak q}-1)\) and the absolute different exponent dominates the relative index minus one.
Trace transitivity puts the extended inverse different of the base inside the upper inverse different, giving the stated monotonicity on inversion.

The products of an integral basis with the first \(r\) powers starting at zero span a full integral lattice.
Its squared absolute embedding determinant includes the square of its index, so dropping the index gives the upper bound in (18).
Grouping by base embedding contributes \(|\operatorname{disc}K|^r\) to this square and leaves the squared Vandermonde determinants.
Hadamard's inequality on the transpose gives \(\log r+2(r-1)h(\xi)\) after normalization, including \(r=1\).
For \(r=2\) and \(\xi^2=D\) the squared determinant is exactly \(4|\sigma D|\), giving (19).

Each original root costs at most \(B_d=\log d+2\mu\) over any starting field.
For at most four roots the degree is at most \(d^4\), hence the cost at rate \(1/4\) is at most \(d(1+4B_d)=o(N)\).
For all roots the discriminant increment alone is at most \(dB_d=o(Y)\), also over the field of the quotient.
Both comparisons use \(N/(d\log d)\to\infty\) and \(Y\sim\kappa N\).
This also gives \(N>2d\) eventually and \(d=o(N)\), and \(N=2d^2\) satisfies every required growth condition.

The coordinates are integral and their nonunit prime weight is bounded by the sum of the heights of the corresponding anchor differences from one, hence is \(O(1)\).
Thus the one- and two-coordinate applications of C933 v58 have scale \(N\), slow constant coefficients and fixed supports.
For \(4+T\) the common order has total mass at most \(\log 4\) and vanishes at odd primes.
The support height is \(h(X_e)\), unchanged by a repeated coordinate one.
Equations (B) and (C) give both total masses in (3) and remove repeated additional orders at cost \(o(Y)\).
Discarding dyadic primes costs at most \(\log 2\) in radical weight and lifting to \(L\) loses \(o(Y)\) by (21).
For different anchor pairs the two linear polynomials are coprime in the Laurent ring by reduction at \(T_1=-4\).
The common-order term in (E) is at most \(\log 4\), so (D) and (E) give the claimed gcd estimate without a field cost for \(L\).

For equal anchors the quotient of the bases is \(x/z\).
For inverse anchors it is \(-ax/z\), whose three signed occurrences cannot cancel on every pair.
Degree preservation in the first case and (12) in the second exclude torsion, so the difference \(q^N-1\) is nonzero.
At a shared odd prime \(X_f\) is a unit, giving the minimum-order bound by this difference.
Above two the comparison in \(\mathbb Q(a)\) separates order zero from order at least \(N>v(4)\), and extension preserves that strict comparison.
For each fixed label the sum in (22) therefore costs \(O(N\mu+d)=o(Y)\) even across both complete inverse rows.
This proves distinctness by comparison with the individual masses and controls all losses from requiring uniqueness.
Disjoint unique primes give the lower estimate in (5), and the sum of the individual masses gives the upper estimate with uniform error per label.

### Quotients and disjoint cycles

The two disjoint simple prime sets detect each of the three nontrivial square classes.
Since \(N\) is even, the displayed quadratic formula expresses either inverse unit in the corresponding quadratic field, and neither value is \(1\) or \(-1\).
Each separate sign change moves the quotient, and simultaneous inversion could fix it only if it were the rational number \(1\) or \(-1\).
The quotient has trivial stabilizer in the biquadratic group, so \(L(y_e/y_f)=F\) for either choice at both labels.
Over each unique prime a square root forces every relative index to be even, so the absolute different contributes at least half the lifted mass.
The two disjoint sets give \(\delta_F\ge Y-o(Y)\), and two uses of (19) give \(\delta_F-\delta_L\le Y+o(Y)\).
Equation (21) removes \(\delta_L\) and bounds the loss in passing to \(\mathbb Q(y_e/y_f)\).
The simultaneous proximity assertion uses a positive-measure neighborhood of one, including both \(z\) and \(z^{-1}\) for inverse anchors.
On this neighborhood the uniform root bound gives \(|X|\le2^{-N}\), and \((|X|+\sqrt{|X|(4+|X|)})/2\le2\sqrt{|X|}\) controls either branch.

Parity is additive and Galois action preserves prime norms.
Thus the two differences in (23) cost at most four times the original weight.
For disjoint triples the lifts commute on roots and only labels meeting both triples can survive, at most \(2\cdot6^2=72\).
The uniform bounded-size estimate rules out any nonempty such difference under (7)'s small-weight hypothesis.
With four unused pairs per block the two triples can be chosen disjoint even inside a single block.
If a label joins different inverse pairs \(P_1,P_2\), the four unordered endpoint sets consist of one of \(P_1,gP_1\) and one of \(P_2,hP_2\).
They are distinct, so the four images of the labels between \(P_1,P_2\) are disjoint.
Each image has the same positive size, so division by four gives (6).
If all labels are loops, a single difference gives two disjoint copies of the loops on a chosen occupied pair.
The condition passes to every nonempty subset, so its product has odd order at some prime and cannot be a square.

### Two rows and every change of anchor

For \(W(S)=O(Y)\) the difference of the two row weights is \(O(Y)\).
Along a subsequence on which the total size tends to infinity, (5) forces both sizes to diverge with ratio tending to one and excludes inverse anchors.
In the even inversion case the second flipped pair can avoid both anchor pairs.
Then \(a\) stays fixed, \(c\) goes to \(c^{-1}\), and changing \(I\) costs at most four labels.
The triangle inequality would bound the distance between the second row and its inverse transport by \(2W(S)+O(Y)\).
By (5) that distance is \(2|J|(Y+o(Y))\).
This contradiction leaves bounded sizes on any subsequence with a fixed proportional deficit below \(Y\), also impossible by (5).
Under (8) even a bounded subsequence is excluded, including the case of one empty row.

In the oriented case each pure cycle avoiding the two anchor pairs changes at most twelve labels in total.
By (5) this difference must vanish, and transitivity on each remaining half determines \(U,V\) uniquely.
The two own-pair corrections and the unions disappear under the mixed difference since each corresponding row is fixed by the other cycle.
The cross-pair corrections have four disjoint images with distinct ordered labels, including when both signs occur in each direction.
Equation (7) forces both cross-pair corrections to vanish.
The two unions are eventually nonempty, and at most two deletions per row give the bound \(b-2\).

Write \(P_p=\mathcal P_p(I(p))\) and \(Q_q=\mathcal P_q(J(q))\).
For different blocks the two images can be prescribed independently.
In one block and over different target pairs, prescribing the two pair images leaves two spare images for a parity correction.
The pure lift acts in parallel on a half and its inverse, so it sends each own-pair correction to the same signs at the new anchor.
This works for anchors on the same half and for anchors on opposite halves.
Relabeling which half is called positive changes none of these transports.
It requires no independent flip of one pair in the oriented case.

For distinct target pairs the distance between \(P_p\) and \(Q_q\) is exactly \(W(S)\).
For \(P_p,P_{p'}\) choose a \(Q_q\) avoiding both pairs, and reverse the roles for two members of the second family.
The distance within either family is therefore at most \(2W(S)\).
For a common target pair choose \(p'\) over another pair and go from \(P_p\) through \(P_{p'}\) to \(Q_q\), at cost at most \(3W(S)\).
This covers both \(q=p^{-1}\) and \(q=p\) without demanding a permutation that identifies two distinct pairs.
The former would give two inverse rows of weight \((k+|J|)(Y+o(Y))\), excluding opposite halves.
The latter forces the single row with index difference \(I(p)\triangle J(p)\) to vanish by (5).
Equality off the pair of \(p\) identifies the whole halves in the two unions, and equality on it then identifies both sign sets.
Finally the intersection of at most \(2b\) sets loses at most \(6bW(S)=o(kY)\) from \(P_a\) since \(k\ge b-2\).
This verifies (9) and (10) with all choices made simultaneously.

### Bijections and the remaining limitation

For fixed \(R\) the upper truncation is harmless eventually and the lower truncation majorizes the singular logarithm.
The diagonal of the second moment costs \(O_R(1/b)\).
Two distinct roots of the same half come from different inverse pairs, giving \(m_R^2+o(1)\) uniformly before averaging.
Thus \(Z_R\) tends to \(m_R\) in mean square and the positive part is Lipschitz.
Integrality of \(T_C\) now gives \(\limsup h(T_C)/b\le(m_R)_+\).
After this limit, integrability and the zero circle mean for \(1-X\) give \(m_R\to0\).

For every bijection the multiplied congruence uses each target exactly once, including for equal or inverse halves.
All primes for fixed \(C,H\) therefore divide the same \(Z\) in (25).
If \(Z=0\), the absolute norm gives \(|P(1)|^{bn_L N/d}=4^{bn_L}\), impossible eventually since \(|P(1)|\) is a positive integer and \(N/d\to\infty\).
The target product is torsion, so the resulting weight bound \(Nh(T_C)+b\log4+\log2=o(bY)\) is uniform and requires no union bound over bijections.
On \(\mathcal T\) odd row parity supplies at least one match per anchor.
With one uncorrected half as the target, either \(k=b\) or \(|J|=b\) and \(k/b\to1\).
Deleting the bijective weight therefore leaves almost all the intersection weight.
Every remaining choice repeats a target.
Such repetitions can change the product with the prime, and the argument supplies no general proportional deficit for (10) or simultaneous uniqueness among all labels.

### Source completeness and depth of reliance

I found adequate identification and support for the invoked results at their stated scopes.
I checked the normalization, strictness, degree sum and different against the cited source units, the norm statements directly on [Sut21c](../literature/Sut21c/readme.md) pp. 4–5 and 7, and the complex column inequality on the rendered [Mah64 facsimile](../literature/Mah64/readme.md) at original p. 257.
The record hypothesis numbered (13) in C933 v58 appears in its records section immediately before the cited character argument.
I used the fixed block and orientation findings within their recorded hypotheses, including the separately reviewed primitive-action input.
I did not re-audit the underlying classification literature or the original equidistribution proof.

For C933 v58 the 72,296 bytes through the last mathematical sentence, after omitting the later attribution at lines 755–757 in memory, reproduce the SHA-256 in R1999.
The Ope26u unit also matches the digest recorded there.
I checked the relevant derivation of (B)–(E), (H) and R1999's bindings.
The original logarithmic basis tuple has determinant one and negligible total penalty.
Adding back that penalty makes the local maxima nonnegative.
One-column replacements give the slow logarithmic derivatives, so differentiation of a shortest relation over the slow field would force a slow nontrivial character.
This justifies holding the coefficients fixed in the subsequent derivatives.
At a good common prime the pole order of \(\partial_j q/q\) in the triangular determinant is at least one, which pays the single step in (J).
The small-set estimate controls exceptional primes with their full additional orders, and the product formula gives the support height.
These steps apply to the particular linear polynomials used here.

I accept the relative Jacobian inequality as external mathematics at statement and applicability depth for Ope26u family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I checked the theorem entry, proposition and relevant definitions in the retained Lean sources.
The finitely generated field is essentially of finite type over \(\mathbb Q\), and representatives preserve each fixed sum and product and the constants zero and one eventually.
Every fixed field element has height \(O(N)\) along the ultrafilter by the height inequalities for rational expressions and survival of nonzero denominators.
Taking the same number field twice gives relative degree one and zero relative charge.
The constant rate \(1/4\) works for each function in the cost hypothesis separately since its value there is fixed.
For a fixed finite nonempty list of tuples with all entries and logarithmic determinants nonzero and for each fixed positive error, the eventual bound holds for every place selection.
The finite weight \(ef/n_K\) times the single step \(\log p/e\) gives \(\ell_K\) once for a selected tuple containing any nonunit.
The infinite step is zero and the height counts both complex embeddings with one degree normalization.

The solution entry invokes this intermediate theorem.
The cited configuration and logs report kernel acceptance and comparison of `sharp_higher_abc` with its challenge, with a placeholder warning on the challenge and package warnings in the standalone log.
They provide no separate challenge comparison for (J).
I performed no local build, kernel replay or transitive Lean proof audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1035_v2.md#origin) | I checked the provenance boundary and the stated fixed revision. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G1035_v2.md#statement) | I checked (1)–(7), all normalizations, both choices of units and uniformity. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G1035_v2.md#rows) | I checked (8)–(11), all transported choices and prime-dependent bijections. |
| [Finding](#finding) | [Record and block hypotheses](../../claims/Yin_C_G1035_v2.md#records) | I checked degree preservation, (12), supported lifts and torsion. |
| [Finding](#finding) | [Character heights](../../claims/Yin_C_G1035_v2.md#heights) | I checked strictness, bounded tests, (13) and both signs in (14). |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G1035_v2.md#fields) | I checked (15)–(21), including the explicit growth condition. |
| [Finding](#finding) | [Laurent applications](../../claims/Yin_C_G1035_v2.md#primes) | I checked the fields, height scale, simple orders and gcd errors. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G1035_v2.md#inverses) | I checked noncancellation, the dyadic bound, (22) and uniqueness. |
| [Finding](#finding) | [Quotient field](../../claims/Yin_C_G1035_v2.md#quotient) | I checked the sign orbit, both discriminant bounds and proximity. |
| [Finding](#finding) | [Disjoint triples](../../claims/Yin_C_G1035_v2.md#cycles) | I checked (23), the bound of 72, fresh pairs and loops. |
| [Finding](#finding) | [Even inversions](../../claims/Yin_C_G1035_v2.md#inversions) | I checked the size argument and the uniform lower bound by subsequences. |
| [Finding](#finding) | [Exceptional indices](../../claims/Yin_C_G1035_v2.md#halves) | I checked transitivity off the anchors and elimination of both cross corrections. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G1035_v2.md#transport) | I checked (24), coincident pairs and the loss in (10). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G1035_v2.md#matching) | I checked the two limits, (25), nonvanishing and repeated targets. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G1035_v2.md#sources) | I checked the cited editions, hypotheses and evidence limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1035_v2.md#limits) | I checked the extent of the necessary conditions and the unresolved intersection bound. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used (9), the strict threshold and relative norm descent. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the record reduction. |
| [Finding](#finding) | [C933 v58 estimates](../../claims/Yin_C_G0933_v58.md#statement) | I checked (1)–(3) and (A)–(E) for one and two coordinates. |
| [Finding](#finding) | [C933 v58 records](../../claims/Yin_C_G0933_v58.md#records) | I matched its (13) to the eventual strict records here. |
| [Finding](#finding) | [C933 v58 characters](../../claims/Yin_C_G0933_v58.md#galois) | I checked (H) under both actions and all representative choices. |
| [Finding](#finding) | [Slow field](../../claims/Yin_C_G0933_v58.md#proof) | I checked the height inequalities and ultrafilter formulation for (A). |
| [Finding](#finding) | [Evaluation field](../../claims/Yin_C_G0933_v58.md#evaluation-field) | I checked finite generation, evaluation and height hypotheses. |
| [Finding](#finding) | [Placewise estimates](../../claims/Yin_C_G0933_v58.md#jacobians) | I checked the single penalty and maximum over the fixed list. |
| [Finding](#finding) | [Slow elements](../../claims/Yin_C_G0933_v58.md#slow) | I checked closure and the shortest-relation argument. |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0933_v58.md#derivatives) | I checked differentiation before evaluation with coefficients fixed. |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G0933_v58.md#small-sets) | I checked (G) for sets of negligible weight. |
| [Finding](#finding) | [Coprimality](../../claims/Yin_C_G0933_v58.md#gcd) | I checked the elimination step leading to (D). |
| [Finding](#finding) | [Common orders](../../claims/Yin_C_G0933_v58.md#shared) | I checked the triangular determinant and single step. |
| [Finding](#finding) | [Laurent heights](../../claims/Yin_C_G0933_v58.md#heights) | I checked the product formula, simple orders and restoration of common orders. |
| [Finding](#finding) | [C933 v58 sources](../../claims/Yin_C_G0933_v58.md#inputs) | I checked which formulation of (J) is used. |
| [Finding](#finding) | [C933 v58 decision](../../claims/Yin_C_G0933_v58.md#decision-varying-laurent-coefficients-and-product-fields) | I confirmed selection of the estimates and their review. |
| [Finding](#finding) | [R1999 v1](Yin_R_G1999_v1.md#finding) | I verified independent coverage of the relevant v58 inputs and its reliance on (J). |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the block size and independent factors at ceiling one. |
| [Finding](#finding) | [Minimal blocks](../../claims/Yin_C_G0345_v270.md#partition) | I checked the independent natural actions and their range. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | I confirmed the selected block theorem and its review scope. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the signed alternatives for reciprocal units. |
| [Finding](#finding) | [Canonical lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked supported double flips and pure actions in both halves. |
| [Finding](#finding) | [Oriented products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the lower degree and measure bound at a strict drop. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | I confirmed the selected dichotomy and descent. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I used the independent block review with its stated primitive-action inputs. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked coverage of the lifts and least-degree product calculation. |
| [Finding](#finding) | [C933 v45](../../claims/Yin_C_G0933_v45.md#field) | I checked the determinant and lattice index method used in (18). |
| [Finding](#finding) | [C933 v45 decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | I checked selection of the determinant calculation only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention at the cited v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient and the zero circle mean for the linear factor. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with the center nonzero and boundary zeros allowed. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, absolute height and torsion criterion. |
| [Finding](#finding) | [Smy71 via C933 v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 and the exclusions. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope for the published edition. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders and the absolute residue norm. |
| [Finding](#finding) | [Bil97](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 in dimensions one and two. |
| [Finding](#finding) | [Bilu inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | I confirmed the published edition and statement-level use. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for finite separable extensions at the base prime. |
| [Finding](#finding) | [Con26g](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace dual, Theorem 4.8 and the lower bound in (4.12). |
| [Finding](#finding) | [Sut21c norms](../../literature/pdf/Sut21c.pdf#page=4) | I checked Propositions 6.6 and 6.7 for principal ideals and products. |
| [Finding](#finding) | [Prime norm](../../literature/pdf/Sut21c.pdf#page=5) | I checked Theorem 6.10 and the residue degree. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | I checked the positive index in Section 6.4. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | I checked Lemma 1 for complex columns on printed page 257. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I matched family 383 to the pinned release and solution entry. |
| [Finding](#finding) | [Ope26u (J)](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the exact equal-field statement and all place choices. |
| [Finding](#finding) | [Ope26u heights](../literature/Ope26u/Yin_U001.md#normalization) | I checked projective maxima and division by degree. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the evaluation, constant rate and local weights. |
| [Finding](#finding) | [Solution evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the reported final comparison and kernel acceptance. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the limits of the intermediate theorem evidence. |
| [Finding](#finding) | [Jacobian entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | I checked the theorem and proof entry on lines 10–12. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | I checked every quantifier and the cost condition on lines 42–65. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | I checked the cost and relative charge on lines 13–22. |
| [Finding](#finding) | [Local penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | I checked the four evaluation laws and the single step on lines 41–55. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | I checked the inverse scaling on lines 24–40. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | I checked the normalization on lines 188–189. |
| [Finding](#finding) | [Affine height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | I checked the generated field and adjoining one on lines 26–47. |
| [Finding](#finding) | [Place weights](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | I checked lines 40–58, 77–83, 95–126 and 170–186 for the local degrees and absolute values. |
| [Finding](#finding) | [Theorem B entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I checked the use of the Jacobian theorem on lines 11–25. |
| [Finding](#finding) | [Individual context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation solely to identify the objective. |
| [Finding](#finding) | [Joint context](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted total measure convention and scope. |
