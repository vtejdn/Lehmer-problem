---
author: Yin
---

# Prime multiplicities and cancellation for a fixed tuple of units

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:39 UTC I found [C933 v54](../../claims/Yin_C_G0933_v54.md#statement) supported throughout at its stated scope.
This covers (1)–(17), the equivalence with (18), its quantifier negation and the examples and limitations in the final sections.
The proof gives neither the lower bound (18) nor its negation.
It leaves the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest, review scope, Task selection and source authorization.
Before inspection I verified SHA-256 `26C99EF8D5CB2EF9403AA9FD545BE0EC0AFC8F1B87908C4C05D32B92AC50BCE8` for the 37,732 working bytes through line 609, before any assessment append.
I read the applicable rules and Task materials, then the candidate including its own provenance, its necessary mathematical inputs and the direct source interfaces.
I formed my first findings before reading the earlier project verdicts on those inputs.
I then compared the selected decisions, review relationships, bindings and evidence limits with the actual uses below.
I found no local mathematics erratum.
This is a mathematical review of that fixed argument only.

### The source inequality and its specialization

I accept (J) in Ope26u-U001 at statement and applicability depth for revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The retained declaration of `relativeJacobianBound` has a proof term and is the input used by the solution for relative Theorem B.
The proposition permits every place assignment **after** the eventual index condition, for each fixed finite nonempty list and fixed positive error.
The base and extension here are both \(E_l\), with relative degree one and zero relative charge.
The constant rate \(u\) works for every function \(C\) in the source since its value \(C(u)\) is fixed and \(D^u(1+\delta_E)/H\to0\).
No bound on the absolute degree is required.

The rational function field is a localization of a finitely generated algebra.
For each fixed expression only finitely many denominators and nonzero numerators need survive.
Escape gives this eventually, including for any prescribed sum or product of presentations.
If an equation over a number field vanishes, the nonzero rational polynomial formed by multiplying its coefficient conjugates vanishes too.
Escape also passes to a subtuple.
The height inequalities for a product, an inverse and a sum bound every fixed evaluation by \(O(H)\) with a constant allowed to depend on the expression.
Localization of polynomial differentials followed by diagonal rescaling gives the stated basis and the columns \((\partial_i a_j/a_j)_i\).

The height of \((1,z)\) computed in its generated field agrees with that in \(E\) by embedding multiplicities and the sum of relative \(ef\) over each finite prime.
There is one division by the absolute degree.
The finite absolute value of \(z\) is \(p^{-v_{\mathfrak p}(z)/e_v}\), so multiplication by \(w_v=e_v f_v/D\) converts the logarithm into \(-v_{\mathfrak p}(z)\ell_{\mathfrak p}\) and the one step into \(\ell_{\mathfrak p}\).
Complex places have multiplicity two, the infinite weights sum to one and their penalty vanishes.
The coordinate tuple gives zero everywhere, so each local maximum is nonnegative.
All selected entries and determinants are eventually nonzero and have finite prime support at each such index.
A subsequence with a sum at least \(\eta H\) retains every fixed evaluation law and height estimate along a nonprincipal ultrafilter extending the cofinite filter there.
Maximizing separately at every place contradicts (J) with \(\varepsilon=\eta/2\).
This gives the ordinary little-oh in (6) for any fixed finite enlargement.

### The induction and the charge at a common prime

Replacing one coordinate by \(A\) gives the indicated logarithmic derivative.
An integral combination has order at least the minimum component order, while at infinity the triangle inequality costs at most the fixed logarithm in (8).
Taking the maximum with zero therefore controls the positive parts in (7) and (8).
Only nonzero derivatives enter the list.

Removing monomial factors changes no finite order.
Unique factorization and localization leave the two polynomials coprime over the rational function field in the earlier variables, since neither has the removed variable as a factor.
The Bézout identity is used over that field in one variable.
After clearing denominators the coefficients evaluate integrally and the eliminated value has order at least the minimum of the two orders.
In rank one the integer on the right costs at most its log absolute value over all primes, even for varying \(E\).
In higher rank subadditivity of the minimum against a sum allows each factor of \(R\) with its fixed multiplicity, choosing whichever of \(f,g\) is coprime to it.
Fixed contents contribute \(O(1)\).

For such an irreducible \(q\), shifting the minimum exponent in a variable of positive width to zero makes \(\partial_j q\) nonzero and strictly narrower.
Widths add, so \(q\) cannot divide it.
The induction hypothesis applies over the same \(E\) to \(q,\partial_jq\).
Since positive orders are integers, it bounds the sum of the weights of their common primes by \(o(H)\).
At any remaining prime of \(q\) the two replacements have determinant \((\partial_jq/q)(f_{i+1}/f_i)\), with a single penalty even when both entries are nonunits.
The weighted gain is at least \((v(f_i)-v(f_{i+1}))\ell_{\mathfrak p}\).
At a common prime of \(q,\partial_jq\), the difference between \((v(f_i)-v(f_{i+1}))_+\) and the positive part in (7) is at most one.
Thus (11) suffices for (12) regardless of the order of \(\partial_jq\).

Some coefficient \(c_{k_*}\) is coprime to \(q\).
For \(s>1\) every derivative used has a surviving nonzero exponent and the transposed Vandermonde matrix has nonzero integer determinant \(V\).
The adjugate gives \(\min_i v(f_i)\le v(c_{k_*})+v(V)\), since \(x_r\) is a unit.
The sum of successive positive drops bounds the loss from \(v(f)\) to that minimum.
Truncating at \(v(q)\) therefore leaves the lower-dimensional coprime pair, at most \(\log|V|\) and the finitely many losses from (12).
For \(s=1\) the matrix is the identity and there are no drops.
Both uses of induction decrease the variable count, proving (4) without assuming a radical estimate.

### Heights, excess and uniformity

A monomial has projective height zero and its coefficient costs \(O(1)\).
Otherwise a fixed integral direction separates the support weights of \(F\) and separately those of each factor, by avoiding finitely many roots of nonzero polynomials.
Inverting the resulting Vandermonde matrix bounds each monomial by a fixed multiple of the largest derivative value.
Telescoping the positive logarithms in (8) bounds the negative logarithmic loss relative to that monomial maximum in weighted mean.
The opposite sign costs at most the logarithm of the coefficient sum in absolute values.
The product formula then gives (3), also for repeated factors and for sublinear monomial height.

Divisibility of a nonmonomial irreducible \(q\) into its derivative would force a constant quotient by both exponent extremes in each variable, contrary to the distinct weights.
For squarefree \(F\) the product rule thus gives coprimality with \(\partial F\).
The local excess inequality follows by separating \(v(F)\le v(\partial F)\) from \(v(F)>v(\partial F)\).
Its two sums are controlled by (4) and (7), giving (1) by subtraction.
The same nonnegative total excess bounds the error for every set in (2) and every depth selection in (16), even after evaluation.
At a prime of total order \(a\ge2\) the entire order is at most \(2(a-1)\).
This counts distinct prime ideals separately and makes no uniformity assertion over changing polynomials.
Additivity of \(L_E\) gives the second line of (16) and the stated contribution of each repeated factor.
Fixed denominators or content change the corresponding totals by at most their log absolute values.
The four displayed linear factors are distinct noncoordinate irreducibles, and the two trinomial supports give the same maximum, including ties.

### Conjugates, degrees and field costs

The marked power basis retains the entire original polynomial.
The last column is the negative nonleading coefficient vector, injective on the \(d/2\) reciprocal directions including the middle one.
The ideals are taken in the full ring of integers.
Full observation alone gives no estimate on the radical.

Two distinct roots cannot have torsion quotient, since a common positive power would then identify them and lower the degree.
A nontrivial relation between roots from distinct inverse pairs would force equal nonzero absolute exponents by their common positive height.
This would give a torsion quotient between one root and either the other root or its inverse, both distinct from the first.
Thus the torsion classes are singletons and the labels in C345 v270 are inverse pairs.
At \(M=1\) every nontrivial block has size \(\gg d/\log^{212}(3d)\).
The signed relation argument forces a nonzero restriction to have constant nonzero absolute coordinates on the entire block.
Thus a selection omitting at least one label in each block of the partition is independent for every choice of representatives.
I checked the partition and rank argument and used the selected antecedent findings for the primitive alternatives and exclusions.
In particular R562 v270 leaves the classical exclusion to the separate R562 v269, which covers all three cases.
This dependence enters removal of the independence assumption in higher ranks, including the growing-rank discussion.

AV12, Corollary 1.6 uses the product of individual absolute heights of independent numbers in a field of degree \(D\).
Applied before powering it gives (13) since \(D\le d^r\) and replacing \(\log(3D)\) by the larger logarithm weakens the lower bound.
Each powered root generates its original field by inclusion and equality of degrees.
In any adjunction order the relative degrees multiply to \(D\), with each of the other \(r-1\) degrees at most \(d\).
This gives (14), including \(33600\) and exponent \(36\) in rank two.
For fixed \(r\) each degree diverges, with degree \(d\) directly in rank one.
After shifting minimum exponents to zero, a nonzero coefficient in the last variable survives by the earlier width bounds, and the last degree is too small for vanishing.
This covers vertical and horizontal equations and all fixed curves even with one exponent equal to one.

The integral spanning products admit a rational basis of size \(D\).
Its squared absolute embedding determinant is at least the absolute discriminant since the integral index is a positive integer.
The row bound contributes \(\frac12\log D+(d-1)r\mu/d\) in mean by equal extension counts.
Squaring gives (15).
Voutier yields \(H>2d^\kappa/\log^3(3d)\), whereas \(D^{\kappa/(2r)}\le d^{\kappa/2}\).
Thus the field cost is \(o(H)\) for fixed \(r,\kappa\), with every coordinate height at most \(H\).
All these arguments allow a new choice of roots and powers at each index.

### Records and the logical force of the lower bound

At bounded degree the coefficient bounds at measure at most two give attainment among all integer competitors.
Failure of the gap forces infinitely many strict drops tending to zero.
Below \(\log\theta_0<\log 2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus one.
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth gives reciprocity at the strict threshold.
If \(L=\mathbb Q(\alpha^n)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would agree in modulus on \(\alpha\).
For \(\gamma=N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit has positive measure at most the record value, a contradiction even at equality.
Conversely a shrinking record sequence violates the full gap.

For \(n=d^2,m=1\) the scale is \(H=d\mu\) and the projective height lies between \(H\) and \(H+\mu/d\).
The relative difference is at most \(d^{-2}\).
The fixed trinomial is squarefree and eventually nonzero on every allowed pair.
Selecting offending pairs along any infinite sequence of failures would contradict the corollary.
Hence (17) is uniform, also after discarding all primes of order greater than one by (16).

A gap \(\delta>0\) gives (18) with \(c=\delta/2\) sufficiently far out, vacuously if the tail is empty.
If the gap fails, the shrinking records give \(R_E/d=(1+o(1))\mu\to0\) uniformly, defeating every fixed \(c>0\).
The exact negation requires for every \(c>0\) and every \(d_0\) a record of degree at least \(d_0\) where **every** allowed pair has zero value or radical strictly below \(cd\) at a nonzero value.
By the equivalence this negation would disprove a positive gap.
Failure to gain a fixed fraction of \(H\) from repeated orders, or a single failure of the supply test, does not establish that negation.
The asymptotic retains the factor \(\mu\).

### Limits and examples

In the quartic example the trace roots are \((1\pm\sqrt{13})/2\).
A negative conjugate discriminant excludes a square over the real quadratic field and the larger trace lies strictly between \(2\) and \(5/2\).
There is exactly one exterior root, below two.
A torsion quotient between distinct roots would give two exterior roots after conjugation.
Thus the powers preserve degree while one fixed coordinate can still annihilate its minimal polynomial at bounded degree.
The square and inverse-coordinate examples both double the individual orders with only one radical, giving excess \(H+o(H)\).
In the inverse case the univariate escape follows from height growth, while the pair satisfies a fixed equation.

For \(r=o((\log d/\log\log d)^{1/4})\), the logarithm of \(B_r(d)\) is \(O(r^4\log(r\log(3d)))=o(\log d)\) and the block sizes exceed \(r\).
This gives the varying width test only.
If the number of pairs tends to infinity and \(N\le d^C\), a fixed \(s\) with \(su>C\) forces \(D^u/H\ge d^{su-C+1}/B_s(d)^u\to\infty\).
For \(N\ge d^{1+cr}\), the upper estimate from (15) and Voutier tends to zero since \(d^{cr/2}\) dominates the linear factor in \(r\) and the logarithmic factors.
Neither argument varies the fixed list or dimension in (J).

In the quadratic field example the finitely many linear weights \(b+jc\) eventually separate for each fixed equation.
At the real embedding the largest monomial dominates by a factor at least \(a^{s_j}\).
Yet evaluation makes the two targets equal, with nonzero polynomial difference after substituting \(T_2=1\).
In the conjugate example substitution at \(T_1=1\) leaves \(P(T_2)\ne0\) as a polynomial while \(P(\beta)=0\).
Both pairs consist of nonassociate irreducibles linear in one variable with constant leading coefficient.
In each case the common value has log norm and radical \(H+o(H)\) by the fixed one-variable estimate, giving the asserted excess for the product.
The sum of the absolute coefficients of \(P\) is at most \(2^d e^\mu\), and \(d=o(d^2\mu)\) by Voutier.
Thus small logarithmic coefficient cost alone also fails to give uniformity.

### Source completeness and review limits

I found adequate identification and applicability for the cited inputs.
I checked the local Stacks lemmas, Hungerford's factorization statements, Mahler's determinant inequality and the published AV12 statement and deduction at the passages below.
I used the existing inspections for the other established results at their specified scopes.
The mathematical prefixes of C933 v35, v45, v51 and C910 v16 match the respective candidate digests in R1890, R1978, R1990 and R1668.
The Ope26u unit matches the digest in R1990.
I checked the extension of the two-generator calculation directly and used the earlier record review only for strict minima and power descent.
The comparisons with fixed-field results supply no premise of the induction.

The external kernel and Comparator reports concern the SharpHigherABC solution.
The Comparator names only `sharp_higher_abc`, and the placeholder warning concerns the challenge.
These checks support a solution invoking the direct Jacobian theorem and provide no separate comparison against a challenge for (J).
I did not replay Lean, audit transitive Lean proofs or independently reprove the external literature.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v54.md#statement) | All sequence hypotheses, Laurent units, support height, normalizations and quantifiers of (1)–(4). |
| [Finding](#finding) | [Corollary](../../claims/Yin_C_G0933_v54.md#conjugates) | Power preservation, marked order, inverse pairs, positive exponents with the stated maximum, fixed ranks and (5). |
| [Finding](#finding) | [Logarithmic Jacobians](../../claims/Yin_C_G0933_v54.md#proof) | Rational evaluations, basis, local normalization, place choice, ultrafilter and (6). |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_G0933_v54.md#single) | Integral linear combinations, positive parts and both (7) and (8). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v54.md#gcd) | Rank one, localization, cleared identity (9), contents, multiplicities and reduction to (10). |
| [Finding](#finding) | [Shared primes](../../claims/Yin_C_G0933_v54.md#shared) | Derivative width, lower-rank (11), determinant, bad primes and (12). |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0933_v54.md#coefficients) | Vandermonde inversion, adjugate, successive losses, truncation and the single-term case. |
| [Finding](#finding) | [Heights and radical](../../claims/Yin_C_G0933_v54.md#multiplicities) | Archimedean absolute loss, product formula, squarefreeness, excess and uniform (2). |
| [Finding](#finding) | [Independence](../../claims/Yin_C_G0933_v54.md#independence) | Two-root argument and omission of a label per block at higher rank. |
| [Finding](#finding) | [Successive degrees](../../claims/Yin_C_G0933_v54.md#degrees) | Unpowered height product, (13)–(14), equality of fields and width induction. |
| [Finding](#finding) | [Curves](../../claims/Yin_C_G0933_v54.md#curves) | Both coordinate directions, general equations and quartic example at bounded degree. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0933_v54.md#field) | Integral products, index, mean row bound in (15), scale and all height hypotheses. |
| [Finding](#finding) | [Several targets](../../claims/Yin_C_G0933_v54.md#sharing) | All selections in (16), repeated factors, fixed denominators, four linear forms and failures of hypotheses. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v54.md#records) | Reduction, uniformity of (17), simple orders, both directions and exact negation of (18). |
| [Finding](#finding) | [Varying complexity](../../claims/Yin_C_G0933_v54.md#growth) | Growing ranks, both field-cost regimes and both moving-polynomial examples. |
| [Finding](#finding) | [Source use](../../claims/Yin_C_G0933_v54.md#inputs) | External dependencies, earlier scopes, comparisons and outstanding lower bound. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v54.md#provenance) | Mathematical comparisons and roles of the cited inputs only. |
| [Finding](#finding) | [Original decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question for comparison with the conclusion. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer competitors and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the arithmetic data of the original polynomial. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on reciprocal directions, including the middle coefficient. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the deficient-rank result only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the observation convention and rank threshold. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v45.md#weights) | Principal ideals, integer orders, degree divisor and excess. |
| [Finding](#finding) | [Two generators](../../claims/Yin_C_G0933_v45.md#field) | Embedding determinant and two-generator field error in (5)–(6). |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected field calculation and ideal conventions only. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent bindings for the weights and original two-generator argument. |
| [Finding](#finding) | [R1978 arithmetic](Yin_R_G1978_v1.md#arithmetic-data-and-uniformity) | Index, embedding counts and original field cost before extension to more generators. |
| [Finding](#finding) | [Cofinite extension](../../claims/Yin_C_G0933_v51.md#proof) | [Tao07, Proof 1](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/comment-page-1/) and the height and differential conventions. |
| [Finding](#finding) | [Earlier source use](../../claims/Yin_C_G0933_v51.md#provenance) | Use of the same (J), independently of the subspace result. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Source selection for the direct Jacobian inequality. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent check of (J), normalizations, cofinite extension and limits of the outside evidence. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Bounded positive measure, sufficiently large compressed degree, blocks and omission criterion. |
| [Finding](#finding) | [Block selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selected supporting argument and inputs for block size and independence. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Size bound, natural actions, exclusion of diagonal ties and independent factors. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0345_v270.md#rank) | Projective frame argument and signed invariants for arbitrary representatives. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent partition and rank review, with the classical exclusion checked separately. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | Class products and torsion quotient or product labels. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Pair orbit bound and exponent 212 for every nontrivial block. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent compression, label and two-height evidence. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 at rank two for the block size exponent only. |
| [Finding](#finding) | [Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Actual permutation action and the three classical cases. |
| [Finding](#finding) | [Subdirect groups](../../claims/Yin_C_G0345_v268.md#normal) | Diagonal decomposition by projecting away one factor. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent coverage of the primitive alternatives and subdirect argument. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | All three types for the same compressed labels at fixed measure ceiling. |
| [Finding](#finding) | [Exclusion selection](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Actual adopted exclusion and its separate review. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Independent coverage of all three exclusions used by v270. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, reciprocity, irreducibility, norm descent and shrinking sequences. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adopted strict-record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and exact record bindings. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All integer competitors, strict drops and all-power field preservation. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm and multiplicities of embeddings for the degree drop. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm identity, checked directly here. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0396_v1.md#statement) | Identity of the polynomial and trace values only. |
| [Finding](#finding) | [R599](Yin_R_G0599_v1.md#current-quartic-infinite-core-finding) | Self-review of the quartic identification and discriminant only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between declaration and solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling unit at the digest in R1990, restricted to the following sections. |
| [Finding](#finding) | [Relative Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | All hypotheses and quantifiers of (J), nonzero determinants and place selections. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Evaluation, degree, rate, local values, weights and single penalty. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | External statement and applicability only, with no separate challenge for (J). |
| [Finding](#finding) | [Absolute heights](../literature/Ope26u/Yin_U001.md#normalization) | Projective maxima, generated ideal and embeddings in (2). |
| [Finding](#finding) | [Field conventions](../literature/Ope26u/Yin_U001.md#equal-field) | Identity extension and normalized discriminant. |
| [Finding](#finding) | [Reported evidence](../literature/Ope26u/Yin_U001.md#evidence) | Scope of the external comparison and reported kernel checks for Theorem B. |
| [Finding](#finding) | [Jacobian theorem](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 3–12, theorem declaration and proof term. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and exact order of quantifiers. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual laws and the charge per tuple. |
| [Finding](#finding) | [Differentials](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse scaling of the universal differential. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, division of the logarithm by the absolute degree. |
| [Finding](#finding) | [Evaluation height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, generated subfield and adjoining one. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values, degrees and weights. |
| [Finding](#finding) | [Projective convention](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple height normalization and separate radical. |
| [Finding](#finding) | [Theorem B solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, invocation of the relative Jacobian theorem. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Identification of the retained external verification evidence. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Sole theorem name, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge report](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16, reported kernel acceptances. |
| [Finding](#finding) | [Comparator report](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–46 and exit, challenge warning, separate exports and reported acceptance. |
| [Finding](#finding) | [Local degree](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8, sum of relative ramification times residue degrees. |
| [Finding](#finding) | [Localization](../../literature/pdf/The26b--algebra-20261002.pdf#page=331) | [The26b, §10.131](https://stacks.math.columbia.edu/tag/00RM), Lemma 131.8(2), Tag 00RT, chapter revision ed88ff78. |
| [Finding](#finding) | [Polynomial basis](../../literature/pdf/The26b--algebra-20261002.pdf#page=333) | The26b, Lemma 131.14, Tag 00RX, free basis of polynomial differentials. |
| [Finding](#finding) | [Orders and norms](../literature/BGH21/Yin_U001.md#normalization) | Integer valuation, absolute ideal norm and absolute height. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and total measure divided by degree for height. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for reciprocity of the record minimizer. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for total measure at degree at least two. |
| [Finding](#finding) | [Polynomial division](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 for Bézout over a field in one variable. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6, Lemmas 6.11–13 and Theorem 6.14, printed pp. 162–164, contents and unique factorization. |
| [Finding](#finding) | [Polynomial ring](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 before inverting monomials. |
| [Finding](#finding) | [Laurent localization](../../claims/Yin_C_G0934_v1.md#identity) | Earlier factorization argument, adjusting the coefficient domain. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Earlier independent coverage of the Hun74 factorization passages. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99, §2.1, (2.1), p. 5, transpose, sign and leading coefficient. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Earlier independent coverage of the Vandermonde attribution and argument. |
| [Finding](#finding) | [Hadamard inequality](../../literature/pdf/Mah64--reprint.pdf#page=2) | Mah64, Lemma 1, original p. 257, complex determinant on transposing. |
| [Finding](#finding) | [AV12 edition](../literature/AV12/readme.md#published) | Published article and page correspondence. |
| [Finding](#finding) | [AV12 height](../../literature/pdf/AV12--published.pdf#page=1) | Printed pp. 355–356, torus embedding and absolute Weil height. |
| [Finding](#finding) | [AV12 normalization](../../literature/pdf/AV12--published.pdf#page=2) | Printed p. 356, logarithmic convention. |
| [Finding](#finding) | [AV12 product](../../literature/pdf/AV12--published.pdf#page=5) | Corollary 1.6, p. 359, individual heights, containing degree, rank and explicit constants. |
| [Finding](#finding) | [AV12 deduction](../../literature/pdf/AV12--published.pdf#page=24) | Printed pp. 378–379, derivation from Corollary 1.5, without re-auditing preceding theorems. |
| [Finding](#finding) | [Earlier rank two use](../../claims/Yin_C_G0933_v23.md#proof) | Comparison of the AV12 constant and exponent only. |
| [Finding](#finding) | [R1868](Yin_R_G1868_v1.md#finding) | Earlier independent AV12 check in rank two only. |
| [Finding](#finding) | [Twisted powers](../../claims/Yin_C_G0933_v4.md#statement) | Common exponent and permitted twists for comparison. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Earlier common-power scope only, with no coverage of (J). |
| [Finding](#finding) | [CZ05](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, p. 7, fixed field and places, comparison only. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Theorem 3.3, arXiv v3, p. 13, fixed data outside the selected places, comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities for AV12, Kra99, Mah64, The26b, Tao07, Ope26u and Sut26. |
