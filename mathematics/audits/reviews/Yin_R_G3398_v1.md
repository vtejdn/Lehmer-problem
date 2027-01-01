---
author: Yin
---

# Independent review of prime weights and square classes for conjugate-root labels

## Finding

At 2027-01-01T17:59 UTC I found the full argument of [C1035 v2](../../claims/Yin_C_G1035_v2.md#statement) mathematically supported under (1), with the external inputs at the scope specified below.
This includes the uniform conclusions (3)–(7), the necessary conditions (8)–(10) for two arbitrary rows and the exact bijection bound (11).
The repeated-target problem remains open.
This finding concerns an intermediate Claim and makes no Claim assessment or Task completion decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed locator, digest, mathematical objective, requested checks and review boundaries.
I read the candidate and the relevant mathematical bodies with assessment histories withheld, including the cited local source statements where used directly.
I formed my initial findings before consulting the selected decisions, the earlier review and the source audit findings.
I received no proposer discussion or defense.
I checked the entire 41,355-byte working file of 1 January 2027 with SHA-256 `3225D73BE3CCD10B833F1F594B01BBE6655F96FC5751820636EA1A0B773C712B`.
The bound project inputs in Markdown agree with local revision `71a3a43593022098052e1c3552c47eba2d42cf43`.
The local PDF and Lean sources have the editions identified below.

### Measures, records and actions

The circle average uses Haar probability and the natural logarithm.
Removing a power of the variable preserves the integral, and centered Jensen adds the interior zero corrections to the logarithm of the remaining constant term.
Boundary singularities are integrable and contribute zero correction.
This gives the total measure including the leading coefficient, all multiplicities and the empty root sum for constants.
Only the absolute height of an algebraic number divides the measure of its primitive minimal polynomial by its degree.

The coefficient bound at the ceiling \(\log 2\) makes the positive minimum at each bounded degree attainable.
A failure of the full gap would give infinitely many strict drops with minima tending to zero, with minimizers of the new degree.
Below \(\log 2\) the integer endpoint coefficients have modulus one after excluding a removable zero root, and additivity excludes a proper factor of positive measure.
Smyth applies below \(\log\theta_0\) to the resulting nonzero nontorsion algebraic integer.
Reciprocity pairs all roots without fixed points and bounds every conjugate modulus between \(e^{-\mu}\) and \(e^\mu\).
If a power lowered the degree, the conjugates over the power field would have equal modulus.
Writing \(E\) for the power field and \(\gamma\) for the relative norm, the minimal polynomial of \(\gamma\) would have positive total measure \(\mu/[E:\mathbb Q(\gamma)]\) in smaller degree, contradicting the previous minimum.
This excludes torsion quotients of distinct roots and establishes the inverse-pair interpretation of the compressed labels.

The ceiling one in C345 v270 applies eventually and gives \(b=d/(2u)\to\infty\).
A lift of a three-cycle has cube in the inversion kernel, so its fourth power keeps the cycle and fixes both roots outside its triple.
C345 v274 supplies either the individual double inversions or the pure alternating action on each oriented half and its inverse.
In the latter case \(2u<d\) and \(2ub\,h(a)=\mu\) force every half product to have measure zero, hence to be torsion.
For (12) the even sign average cancels every cross term against a fixed sign.
In the oriented case the point stabilizer averages the other \(b-1\) entries while the other blocks contribute torsion.
At a maximal coefficient the other entries in its block have sum of absolute values at most \((r-1)\max_i|m_i|\).
This gives the stated factor \((b-r)/(b-1)\) and strict independence for \(r<b\).

### Heights and field costs

Bilu applies in fixed dimensions one and two since the projective height is at most the sum of the coordinate heights and (12) gives strictness for different pairs.
Every joint embedding occurs with equal multiplicity in a containing field.
For a fixed bounded continuous test a sequence of violating choices would contradict convergence on that subsequence.
The capped positive logarithm agrees with the required test on the eventual disk of radius two and is positive on an arc about \(-1\).
Thus \(Y\sim\kappa N\) with \(\kappa>0\), and multiplying by \(x^N\) costs at most \(N\mu/d\) in height, even for \(x=a^{\pm1}\).
In particular \(X_e=-4\) is eventually impossible.
For any fixed nonzero character in (14), choose the coordinate near \(-1\) for a positive exponent and near \(1\), away from \(1\) itself, for a negative exponent.
The product of powered moduli exceeds \(1+\eta\) on an open set of positive limiting lower frequency.
This bounds the archimedean contribution below by a positive constant, and the unit factors cost at most \((|m|+|n|)\mu/d\) after dividing by \(N\).
The character bound can depend on the fixed exponents.

For (15) the residue degree multiplies the logarithmic norm and the ramification index multiplies each order and each minimum.
The relative degree sum cancels the change of denominator, also in a nonnormal extension.
The principal norm identity bounds \(M_F\) by the height on nonzero integers of \(F\).
The absolute different exponent dominates the relative index minus one, so lost simple weight is at most \(2\delta_F\) by \(e\le2(e-1)\) for \(e>1\).
Trace transitivity puts the extended inverse different of the base inside the inverse different upstairs, giving the stated monotonicity on inversion.

The integral lattice in (18) has full rank and its squared determinant includes the square of its index.
Factoring the embedding matrix leaves the base discriminant to the power \(r\) and one squared Vandermonde modulus per base embedding.
Hadamard applied to the transpose costs \(\log r+2(r-1)h(\xi)\) after normalization.
For \(r=2\) and \(\xi^2=D\) the squared modulus is \(4|\sigma D|\), giving exactly the factor one half in (19).
Each root adjunction costs at most \(B_d\), including over \(\mathbb Q(v)\).
Thus \(n_K^{1/4}(1+\delta_K)\le d(1+4B_d)=o(N)\) for at most four roots, and the total cost of adjoining all roots is at most \(dB_d=o(Y)\).

### Simple primes, common orders and quotients

C933 v58 applies separately to one label and to two labels from different anchor pairs at scale \(N\) and rate \(1/4\).
The supports and coefficients are fixed and each coordinate has nonunit support of weight at most \(M_K(1-a)=O(1)\) for its anchor.
The linear polynomial is squarefree, and setting \(T_1=-4\) leaves a domain with \(4+T_2\ne0\), proving coprimality in two variables.
The common orders are nonnegative and total at most \(\log 4\) for each polynomial.
Hence (B) gives both required main terms and (C) bounds the weight of additional orders at least two by their excess.
Above two the prime weight is at most \(\log 2\), and elsewhere additional orders are actual orders.
The loss in \(L\) is \(o(Y)\) by (16) and (21).
For two coordinates (D) controls the corrected minimum and (E) restores the original minimum with a bounded main term.
The subsequence test gives uniformity for single comparisons.

For equal anchors the quotient of the bases is \(x/z\), and for inverse anchors it is \(-ax/z\).
In the latter case three signed occurrences cannot cancel on every pair, so (12) excludes torsion even when some pairs coincide.
At a common odd prime \(X_f\) is a unit, so the minimum order is bounded by the order of \(q^N-1\).
Its total cost is at most \(3N\mu/d+\log 2\).
Above two the order of \(4\) in the anchor field is at most \(2d<N\), precluding equality with a positive order of \((1-a)^N\).
Extension preserves the comparison and the dyadic cost is at most \(\log 4\).
Summing over at most \(2d-1\) competitors costs \(O(N\mu+d)=o(Y)\).
This proves (22) and excludes equal radicands at distinct labels because equality would have gcd weight \(Y+o(Y)\).
For a bounded collection or the two inverse rows the loss of simple primes per label is \(o(Y)\).
Disjoint unique sets give the lower estimate in (5), and the sum of the \(M_L\) gives the upper estimate with uniform relative error.
Repeated occurrences of one label cancel in pairs.

For distinct labels a unique odd prime for each detects both independent square classes.
The two sign changes invert the respective units because \(N\) is even and \(X_eD_e\ne0\).
Each moves the quotient, so that quotient cannot be \(1\) or \(-1\), and their product moves it as well.
This gives the degree-four field for either choice of each root.
At the two disjoint sets of simple unique primes every relative index is even.
The different therefore contributes at least half the combined weight to \(\delta_F\), while (19) twice bounds the increment by \(\log 4+(M_L(D_e)+M_L(D_f))/2\).
Equation (21) removes \(\delta_L\) and controls descent to \(\mathbb Q(y_e/y_f)\).
The simultaneous proximity assertion uses a two-coordinate neighborhood for distinct pairs and a single neighborhood stable under taking inverses for the other cases.
There \(|X|\le2^{-N}\) at the embedding, and \((|X|+\sqrt{|X|(4+|X|)})/2\le2\cdot2^{-N/2}\) controls either branch and keeps the denominator away from zero.

### Arbitrary subsets and two rows

Parity of orders is additive under symmetric difference and Galois transport preserves prime weights.
Two disjoint supported cycles commute and their double difference kills every label missing either triple.
Only the two directions between two six-root sets survive, giving at most 72 labels regardless of \(|S|\).
Uniform (5) and the upper bound \(4W(S)\) force (7) for all these cycles at once.

For (6) an occupied edge between distinct pairs permits four distinct unused partners even in one block.
Only the labels between those two occupied pairs survive the double difference.
Their four copies have different endpoint pairs and the same size between one and eight, so division by four gives the required bound.
When all labels are loops on pairs, a single difference gives two disjoint copies of one to four labels, including both choices of the second root at a fixed anchor.
Every nonempty subset inherits the unused pairs, and an odd valuation obstructs a square, proving simultaneous independence.

For arbitrary rows the absolute difference of their individual weights is bounded by the weight of their symmetric difference.
When \(W(S)=O(Y)\) and the total size diverges, division by the total size times \(Y\) forces the two proportions to tend to one half.
An empty row or inverse anchors cannot persist in that case by (5).
A double inversion moving \(c\) to \(c^{-1}\) and fixing \(a\) changes at most four indices of the first row.
The triangle inequality then bounds the distance between the second row and its inverted image by \(2W(S)+O(Y)\), while (5) gives \(2|J|(Y+o(Y))\).
Any fixed deficit below \(Y\) in the inversion case thus forces bounded sizes on the offending subsequence, again impossible by (5).
Under (8) even a bounded subsequence is excluded, proving the orientation and size assertions.

A pure cycle avoiding both anchor pairs changes at most twelve labels, so (5) forces both rows to be invariant under all such cycles.
At least \(b-2\ge3\) pairs remain in each block, so these cycles act transitively on the remaining roots of each half and determine the two unions uniquely.
The double difference around the two anchor pairs annihilates each union with its own sign exceptions because the other cycle fixes that row.
The cross exceptions would yield four disjoint copies even when both anchors lie in one block.
Equation (7) therefore removes exactly those cross exceptions.
Both unions must be nonempty by growth of both rows, and either row can lose at most two indices from its union.

For different target pairs, independent block actions or parity correction on two unused images realize the simultaneous transport in (24).
The unions are preserved and each sign exception follows its own anchor, so row sizes stay constant.
A member of the other family avoiding two prescribed pairs bounds distances within a family by \(2W(S)\).
One more step covers opposite families on the same pair with \(3W(S)\).
Taking inverse roots would contradict the inverse-row lower bound.
Taking the same root when the halves coincide forces equal index sets by the single-row estimate, hence equal unions off that pair and equal signs on it.
The intersection loses at most \(6bW(S)=o(kY)\) since \(k\ge b-2\).
This accounts for all transported rows without assuming a rate beyond (8).

### Bijections and the scope of the conclusion

For fixed \(R\) the capped test majorizes the logarithm on the eventual disk.
The diagonal of its averaged second moment costs \(O_R(1/b)\) and all off-diagonal expectations converge uniformly to \(m_R^2\) by distinct inverse pairs.
The resulting mean absolute deviation tends to zero, so integrality bounds \(\limsup h(T_C)/b\) by \((m_R)_+\).
Only after this limit does \(R\) tend to infinity, using integrability and the zero circle mean for \(1-X\).
This proves \(h(T_C)=o(b)\) uniformly without applying weak convergence to a singular test.

For fixed halves, including coincident or inverse halves, every bijection uses the same product \(\beta_H\).
Thus all primes in (11) divide the same algebraic integer in (25), even for a prime-dependent bijection.
Vanishing would force \(|P(1)|^{N/d}=4\) by the absolute norm, impossible eventually for the positive integer \(|P(1)|\) since \(N/d\to\infty\).
Torsion of \(\beta_H\) gives the bound \(Nh(T_C)+b\log4+\log2=o(bY)\).
At a prime of the intersection each transported row has a positive order somewhere.
For a single target half with no sign exceptions, an injective selection would be bijective.
Here the corresponding row size is \(b\) and the other size is asymptotic to \(b\), so deleting the exceptional weight leaves \(bY+o(bY)\) requiring repetition.
Repeated targets can change the product, and individual pair errors need not sum to a negligible loss over growing arbitrary families.
The argument supplies necessary conditions and leaves the proposed proportional deficit and the unrestricted gap undecided.

### Source evidence

I checked the cited decisions for C933 v35 and v58 and C345 v270 and v274 against their mathematical uses.
I used the determinant calculation of C933 v45 as a method reference and checked the relative version directly.
R1999 covers the fixed Laurent estimates and character bound at its own recorded scope.
The later fourth-moment attribution for (15) of C933 v58 is outside this use.
I checked the local proof interfaces for (A)–(E), including the use of the identity tuple to make the maximum nonnegative, differentiation before specialization and the single charge in the two-column determinant.
The degree and character bounds used here are those for one or two coordinates with \(H=N\).
The current proof requires no application of the Laurent theorem in the full splitting field.

I accept the relative Jacobian inequality (J) at the stated external theorem and applicability scope of Ope26u, family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I checked the declaration and its proof entry, definitions and use in the solution against the source unit, whose SHA-256 agrees with R1999.
The generated field for each fixed finite coefficient list satisfies the eventual evaluation laws and the height bound for each fixed rational expression.
Equal base and extension give relative degree one and zero relative charge.
The constant rate \(1/4\) absorbs each fixed multiplier by (20).
The eventual assertion permits every place assignment from the fixed finite list.
A tuple with several nonunits still costs one step, whose weight is \((ef/n_K)(\log p/e)=\ell_K(\mathfrak p)\).
The recorded kernel acceptances and separate exports support the solution invoking `relativeJacobianBound`.
The Comparator configuration names only `sharp_higher_abc`.
The placeholder belongs to the challenge, and the standalone log also reports package warnings.
I found no separate challenge comparison for (J) in this evidence.
I performed no Lean build, kernel replay, independent comparison run or audit of the full transitive Lean proof.

I used the cited source inspections for normalization, Jensen, reciprocity, Bilu, the degree sum and the different within their recorded limits.
I also read the relevant pages of Sut21c and inspected the scanned complex determinant inequality in Mah64 directly.
I found the source identifications and applicability adequate for these uses.
This review adds no independent proof audit of Bilu or of the external number-field theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G1035_v2.md#origin) | I checked the scope and the fields named in the comparison. |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G1035_v2.md#statement) | I checked (1)–(7), all label choices and the two cardinality regimes. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G1035_v2.md#rows) | I checked (8)–(11), the sign exceptions and the dependence of the bijection on the prime. |
| [Finding](#finding) | [Root actions](../../claims/Yin_C_G1035_v2.md#records) | I checked the reduction, (12), the supported lifts and the half products. |
| [Finding](#finding) | [Height limits](../../claims/Yin_C_G1035_v2.md#heights) | I checked strictness, uniform tests and the fixed-character quantifier in (13)–(14). |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G1035_v2.md#fields) | I checked (15)–(21), including the relative determinant and the simple-prime loss. |
| [Finding](#finding) | [Laurent applications](../../claims/Yin_C_G1035_v2.md#primes) | I checked the field cost, corrected orders and return to integral gcd weights. |
| [Finding](#finding) | [Related anchors](../../claims/Yin_C_G1035_v2.md#inverses) | I checked the signed quotient, dyadic orders, (22), repetitions and uniqueness. |
| [Finding](#finding) | [Unit quotient](../../claims/Yin_C_G1035_v2.md#quotient) | I checked the orbit, ramification, both discriminants and simultaneous proximity. |
| [Finding](#finding) | [Disjoint cycles](../../claims/Yin_C_G1035_v2.md#cycles) | I checked (23), the 72-label bound, disjoint copies and the loop case. |
| [Finding](#finding) | [Double inversions](../../claims/Yin_C_G1035_v2.md#inversions) | I checked the size argument and the uniform lower bound for arbitrary rows. |
| [Finding](#finding) | [Oriented exceptions](../../claims/Yin_C_G1035_v2.md#halves) | I checked invariance away from the anchors and elimination of cross exceptions. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G1035_v2.md#transport) | I checked (24), coincident pairs and the accumulated intersection loss. |
| [Finding](#finding) | [Exact matching](../../claims/Yin_C_G1035_v2.md#matching) | I checked both moments, the order of limits, (25), nonvanishing and forced repetition. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G1035_v2.md#sources) | I checked the pinned statements, uses and evidence limits. |
| [Finding](#finding) | [Remaining problem](../../claims/Yin_C_G1035_v2.md#limits) | I checked the limits of pairwise summation and of the bijection argument. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Equation (9) includes all integer competitors and the relative norm descent. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The decision covers the strict-record reduction. |
| [Finding](#finding) | [Determinant method](../../claims/Yin_C_G0933_v45.md#field) | The integral index and row bound in (5) supply the method for (18). |
| [Finding](#finding) | [Laurent theorem](../../claims/Yin_C_G0933_v58.md#statement) | I matched (1)–(3) and (A)–(E) to the fields and coordinates used here. |
| [Finding](#finding) | [Slow elements](../../claims/Yin_C_G0933_v58.md#proof) | I checked the height inequalities and the control of nonunit support. |
| [Finding](#finding) | [Evaluation field](../../claims/Yin_C_G0933_v58.md#evaluation-field) | I checked finite generation and the evaluation and height hypotheses. |
| [Finding](#finding) | [Jacobian choices](../../claims/Yin_C_G0933_v58.md#jacobians) | I checked the identity tuple and the placewise maximum in (5). |
| [Finding](#finding) | [Slow coefficients](../../claims/Yin_C_G0933_v58.md#slow) | I checked the shortest-relation use of (F) under (A). |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0933_v58.md#derivatives) | I checked the coefficient field and the single-step loss in (6). |
| [Finding](#finding) | [Small sets](../../claims/Yin_C_G0933_v58.md#small-sets) | The adjugate estimate controls additional orders on exceptional primes. |
| [Finding](#finding) | [Coprime values](../../claims/Yin_C_G0933_v58.md#gcd) | I checked the reduction to common primes of a factor in fewer variables. |
| [Finding](#finding) | [Shared step](../../claims/Yin_C_G0933_v58.md#shared) | I checked the two-column determinant used to pay one prime step. |
| [Finding](#finding) | [Order estimates](../../claims/Yin_C_G0933_v58.md#heights) | I checked the support height, excess, restored minima and sequential quantifiers. |
| [Finding](#finding) | [Record hypothesis](../../claims/Yin_C_G0933_v58.md#records) | The strict drops eventually meet (13) with the full measure. |
| [Finding](#finding) | [Character height](../../claims/Yin_C_G0933_v58.md#galois) | I checked (H) under both actions for support smaller than a block. |
| [Finding](#finding) | [Source interface](../../claims/Yin_C_G0933_v58.md#inputs) | I checked the dependence on (J) and the scope of the Galois inputs. |
| [Finding](#finding) | [Laurent decision](../../claims/Yin_C_G0933_v58.md#decision-varying-laurent-coefficients-and-product-fields) | The decision selects the estimates used here and R1999. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | I checked the ceiling, compression, block size and independent actions in (1). |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the uniqueness and independence arguments for the pair partition. |
| [Finding](#finding) | [Relation support](../../claims/Yin_C_G0345_v270.md#rank) | I checked the whole-block restriction used in the signed alternatives. |
| [Finding](#finding) | [Block decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | The decision covers the natural independent alternating actions. |
| [Finding](#finding) | [Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the unit, degree, measure and quotient hypotheses. |
| [Finding](#finding) | [Pure lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported double flips and compatible lifts on oriented halves. |
| [Finding](#finding) | [Block norms](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and measure bounds for each product. |
| [Finding](#finding) | [Sign decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | The decision covers the dichotomy and oriented descent. |
| [Finding](#finding) | [R1999](Yin_R_G1999_v1.md#finding) | I checked its relationship, bindings and limits for C933 v58 and (J). |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The continuation identifies the unrestricted objective. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked normalization and the scope of the reduction only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The Haar probability convention is the one used in §1 of arXiv:0905.0604v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the monomial and boundary cases. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) supplies centered Jensen with the boundary argument. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, height and measure-zero criterion. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The theorem on p. 169 gives reciprocity in the record reduction. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue degrees and absolute prime norms. |
| [Finding](#finding) | [Bil97 edition](../literature/Bil97/Yin_U001.md#bil97-u001) | I used the published Theorem 1.1 at statement and applicability depth. |
| [Finding](#finding) | [Bilu’s hypotheses](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, projective height and bounded continuous tests in dimensions one and two. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 gives the full degree sum for finite separable extensions. |
| [Finding](#finding) | [Con26g](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Definition 4.1, Theorem 4.8 and the lower bound in (4.12). |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | I identified MIT 18.785, Fall 2021, Lecture 6. |
| [Finding](#finding) | [Principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 give compatibility and multiplicativity. |
| [Finding](#finding) | [Prime norm](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 gives the residue-degree exponent. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4 identifies the positive generator with the index. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | I identified the 2019 Selecta facsimile. |
| [Finding](#finding) | [Hadamard](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 on printed p. 257 applies to the complex transpose. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I checked the pinned family 383 declaration and solution locators. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | The identity extension has relative degree one and zero relative charge. |
| [Finding](#finding) | [Height convention](../literature/Ope26u/Yin_U001.md#normalization) | I checked the single degree normalization of the projective height. |
| [Finding](#finding) | [Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the hypotheses and order of quantifiers in (J). |
| [Finding](#finding) | [Prime step](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the evaluation, height and place conventions and the single penalty. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the stated limits of the intermediate theorem evidence. |
| [Finding](#finding) | [Solution evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked which theorem was compared and what the reported checks establish. |
| [Finding](#finding) | [Proof entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12 supply the declaration and proof term for the relative bound. |
| [Finding](#finding) | [Proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65 give the cost, field and selection quantifiers. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22 define the cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189 define the normalized log discriminant. |
| [Finding](#finding) | [Penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55 give the eventual laws and tuple penalty. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40 define logarithmic differentiation. |
| [Finding](#finding) | [Element height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47 define the normalized height with one adjoined. |
| [Finding](#finding) | [Place weights](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186 specify the local conventions. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25 invoke the relative Jacobian theorem. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 45–64 locate the specification and placeholder. |
| [Finding](#finding) | [Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | I checked the sole theorem name and permitted axioms. |
| [Finding](#finding) | [Judge](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41 report solution checks and exit status. |
| [Finding](#finding) | [Comparison log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69 show the warnings, separate exports and outcome. |
