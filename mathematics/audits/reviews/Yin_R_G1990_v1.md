---
author: Yin
---

# Complementary subspaces and congruences at arbitrary units in C933 v51

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:21 UTC I found the [theorem](../../claims/Yin_C_G0933_v51.md#statement), [joint determinant estimate](../../claims/Yin_C_G0933_v51.md#joint) and [unit corollary](../../claims/Yin_C_G0933_v51.md#units) supported in full, including (1)–(11).
I accept the equal-field relative Jacobian inequality (J) as external mathematics at the scope below.
I found no unresolved dependency for these assertions.
The finiteness is along the given sequence and allows recurrence of different spaces.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, without collaborator dialogue, proposer discussion or defense.
I received the fixed input, digest, Task and allocation scope, source authorization and review instructions.
Before inspection I verified SHA-256 `5E1F555167A363A5AD38AB087092AFF24047E040B44E9CD29FF2C21BA148EC83`.
I reviewed those 21,859 working bytes through line 358, before any assessment append.
I read the applicable rules and Task materials, then the candidate with its own provenance and citations, the needed mathematical inputs and the retained declarations and definitions.
I formed my first findings before consulting prior project verdicts and their bindings.
I then compared the relevant decisions, reviews, published verification evidence and source passages.
I found no `mathematics/erratum.md` at inspection.
This finding makes no Claim or Task decision.

### The source of the placewise estimate

I checked Ope26u at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` against the retained originals.
The inspected U001 has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
`RelativeJacobian.lean` declares `relativeJacobianBound` with a proof term applying relative transfer to the rational Jacobian bound obtained from the joint radical bound.
The precise proposition is `RelativeJacobianBound` in `Transfer-JacobianInequalities.lean`, lines 47–65.
The solution for relative Theorem B applies `HigherAbc.of_relativeJacobian` to this very theorem.
The argument in v51 uses the input directly and requires no assertion about exceptional equations.

Take the source function field to be \(L\), the ultrafilter to be the one fixed in (4), and \(F_l=E_l=K_l\) with the identity algebra structure.
The relative degree is one and every relative ramification index is one, so the charge vanishes.
The absolute degree is unrestricted.
The constant rate \(r_l=u>0\) in lines 42–45 works for every fixed function \(C\), since \(C(u)d_l^u(1+\delta_{K_l})/H_l\to0\) with \(\delta_K=d^{-1}\log|\operatorname{disc}K|\).
The eventual set may depend on \(C\).
The height constant likewise may depend on the individual field element.
The source takes a fixed finite nonempty list of tuples in \((L^\times)^m\), each with nonzero determinant of the \(d\log f=f^{-1}df\) in the same basis.
For each fixed positive error, the eventual quantifier **precedes** the universal quantifier over place assignments.
Thus the maximum in (6) may use a different tuple at every place and index.

The original place, step and height definitions give
\[
 |z|_v=p^{-\operatorname{ord}_{\mathfrak p}(z)/e_v},\qquad
 w_v=e_v f_v/d,\qquad
 w_v s_v=\log N\mathfrak p/d
\]
at a finite prime above \(p\).
Indeed the Mathlib value \((N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(z)}\) is raised to \(1/(e_v f_v)\) and \(N\mathfrak p=p^{f_v}\).
At infinity the real and complex multiplicities are one and two, so the infinite weights sum to one.
The pinned tuple height takes local maxima, with reciprocal generated ideal norm as the finite product for a nonzero integral tuple, even with zero entries.
The logarithm is divided by the degree once.
The affine height used in the evaluation hypothesis adjoins one and computes in the generated subfield.
Each embedding extends with the relative degree in total and the sum of relative \(ef\) over a finite prime is that degree.
This proves agreement in \(K_l\), including for ratios by the product formula.

### Specialization and the determinant

Spanning makes both quantities in (1) finite.
For a nonzero covector, evaluation on \(z\) with \(yz\ne0\) bounds every presentation cost below by \(|yz|_v/(\#\mathcal L_v\,\|z\|_v)\).
Both norms are homogeneous and reduce to coordinate maxima at ordinary finite places, giving finite sums and global scale invariance.
The argument uses the stated infimum even at infinity.

The cofinite filter has a maximal proper extension by the chain union argument in Tao07.
It contains no finite set and selects a member of every finite cover.
Thus ordinary pivots can be fixed simultaneously for all problems.
Inversion of pivot matrices identifies the generated fields.
Each ordinary pivot chart entry has height at most the Plücker height by restricting to the pivot minor and a replacement minor.
The field \(L\) is the fraction field of a finitely generated rational algebra, hence essentially of finite type in characteristic zero.
Its representatives satisfy the four `IsEval` laws separately for each fixed input.
A nonzero element stays nonzero on a member by the inverse identity.
The product, sum and reciprocal bounds in the proof thus give the required \(O_{x,\mathcal U}(H)\) for each fixed rational expression without an intersection over all of \(L\).

The differential presentation in The26b gives generation by the \(dP\) entries, since the field operations introduce only their linear combinations.
The two matrices of restricted basis vectors, on the pivot coordinates for \(x\) and on their complement for \(y\), are invertible over \(\mathscr K\).
As \(dP_I=0\), inverting these two changes recovers the differentials of all nonpivot entries from (3).
Under \(P\mapsto PT\) the extra term vanishes by \(yP=0\) and the coefficient column changes by \(T^{-1}\).
This proves spanning and chart invariance after extension of scalars.

For (5) specialize the coefficients in the fixed differential basis first.
Only finitely many minors, chart changes, function values, differential coordinates and determinant identities are involved, including the zero determinants.
They have the required simultaneous specializations on one member.
The row identity then allows arbitrary local presentations by linearity over \(K_v\).
No local coefficient or specialized algebraic number is differentiated.
The determinant \(D_l\) of the original rows is in \(K_l^\times\) on a member because its class is nonzero over \(\mathscr K\).
The source requirement of membership in \(L^\times\) applies to the fixed functions and their \(J_a\) in (6), and imposes no such restriction on \(D_l\).
When \(m>0\), ordinary charts supply a spanning list even after discarding zero functions and replacing \(dG\) by \(G\,d\log G\), so some such determinant exists.
Multilinearity in the specialized rows leaves only products of coefficients times specialized \(J_a\), since a zero logarithmic determinant still vanishes on the common member.
Transposition preserves the determinant and reordering can change only its sign.

For (7) the active restrictions span the dual of the subspace, and replacing a row of a maximizing minor multiplies it by \(G^I_{ji}\).
Comparison with the changed tolerance product gives exactly the stated ratio, also when the replacement determinant vanishes.
The ratio cancels the pivot tolerance in \(\ell_{I_i}(x)\), leaving (8) for every coefficient separately.
Outside \(S\) at a finite place all these ratios are one, so one can keep the extra factor \(|G^I_{ji}|_v\le1\).
In a nonzero determinant term with any nonunit function at that place, at least one such factor is at most \(\exp(-s_v)\).
This accounts for the single tuple penalty in (6).
Inside \(S\) the omitted penalty is at most \(s_v\) for the entire term, irrespective of how many rows come from different problems.
The ultrametric bound preserves this cost on taking the maximum.
At infinity the number of terms is bounded in the fixed dimensions and lists.

The left side of (9) and the maximum (6) are independent of every presentation.
One may approach the positive infima simultaneously for the finitely many rows, using the same approximants for repeated covectors.
No attainment or compatibility between places is needed.
For each index on the common member the finite list and global entries give finite support outside infinity and \(S\).
Summing (9) uses the product formula for \(D_l\) and (J) for the maximizing selection.
The only additional costs are \(\rho\) and \(O(1)\).
Taking half the requested error in (J) absorbs the latter and proves (4).

For a single space each term \(-B(x)-B^\vee(y)\) in (4) is at least \(\Gamma\).
On a subsequence of pairwise distinct spaces, \(m>0\) would give \(m\Gamma-\rho\ge(m-1)\rho+m\eta H\) by (2), a contradiction even for unbounded \(\rho/H\).
For \(m=0\), The26b, Lemma 10.158.1 applies to the finitely generated field extension.
Each chart entry satisfies a fixed rational polynomial on a member and hence takes values in a finite root set there.
Their simultaneous possibilities give finitely many spaces on an infinite set, again impossible.
In the joint assertion an algebraic chart contributes only zero rows.

### The unit congruences

I checked v50 (6) in the full space used here.
In real dimension \(Nd\), block minima numbered \((i-1)d+1\) suffice for \(i\) independent vectors over \(K\), by restriction of scalars.
The embedding maximum is bounded by the Euclidean length.
Averaging each block and applying Hen02, Theorem 1.3 with the inscribed cube gives the upper log error \((N/2)\log(Nd)\) after division by \(d\).
Conversely, independent minimizing columns map \(O^N\) to a full sublattice.
The determinant bound at each embedding costs at most the product of the column bounds \(\sqrt N\exp r_i\), squared at a complex pair.
The matching real coordinates with factor \(\sqrt2\) give the covolume \(|\operatorname{disc}K|^{N/2}\) for \(O^N\).
Thus the error is \(O_N(1+\log d+\delta_K)=o(H)\) independently of the index, since \(\log d=O_u(d^u)\).
This calculation includes \(d=1\) and \(N=2\).

Both kernels have full rank, so discreteness and extension of independent sets at each radius give the indicated simultaneous minima, including ties.
Their logs are nonnegative by the norm of any nonzero integral entry.
The two residue maps are onto by \(U_1=1\) and by setting \(a_1=0\), respectively.
The log indices divided by \(d\) are \(M\) and \((N-1)M\).
Every pairing belongs to \(A\) by reduction to \(a_1 f(Dc)\).
Dimensions summing to \(N+1\) force a nonzero pairing, giving each complementary lower bound \(M-\log N\).
The complementary sums total \(NM+o(H)\), so fixed \(N\) gives (11) termwise without a bound on \(M/H\).

Use \(i=k+1\) in (11) and subtract (10).
Then \(t_k+b_{N-k}<M-\log N\) eventually, forcing all the required pairings to vanish.
The inverse diagonal scaling preserves them and the dimensions give the full annihilator.
The height estimate follows from integrality, \(t_k=O(H)\), the sum of the fixed number of unit heights and expansion of the minors.
The infinite tolerances cancel the diagonal factors in both norms.
At primes of \(A\) the coefficients \(U_i^{-1}a_i-a_1\) lie in \(A\) and \(|a_1|_v\le1\).
Thus the redundant form gives dual cost at most \(q_v\) even for a nonprimitive tuple, while the congruence for \(c\) gives \(\|Dc\|_v\le1\).
Since \(\sum_{v\mid A} w_v\log q_v=-M\), (2) follows with margin \(\eta/2\).

If \(f|_Z\ne0\), extending its restriction by coordinate restrictions yields a nonzero \(F\in A\), including for \(k=1\).
Multiplication of each minor by a unit preserves the generated ideal.
This ideal contains the principal ideal of any nonzero original minor, giving \(g\le\sum_{i\le k}t_i+\log(k!)\).
At infinity the sum of at most \(N\) signed minors gives \(M\le L_K(FO)\le g+h([Z])+\log N\).
Finiteness gives bounded absolute height across fields.
The omitted \(N-k\) minima contribute at least \((N-k)\eta H\), contradicting the first sum of (11) on any infinite subsequence of failures.
This establishes eventual exactness without the power-specific nonvanishing argument of v50.

### Sources and limits of reliance

I found the source identifications and applicability sufficient.
The mathematical prefixes of v50, v45 and C910 v16 match the respective digests in R1987, R1978 and R1668.
I used their evidence only for the scopes below and checked the changes of hypotheses directly.
Removing the later bounded-extension and Jacobian sections in memory reproduces the U001 digest in R1812 and R1818.
Those findings cover earlier applications of relative Theorem B and normalization, without independent coverage of (J).

The two retained challenge copies match the SHA-256 in U001.
The placeholder belongs to the challenge.
Sut26 identifies the solution revision, Lean v4.34.1 and the Mathlib pin consistent with the manifest.
The Comparator configuration names only `sharp_higher_abc` and allows `propext`, `Quot.sound` and `Classical.choice`.
The judge log records four external kernel acceptances and the default kernel acceptance.
The standalone log records package warnings, separate exports and success.
The report describes the Mathlib comparison and successful module replays separately from the bundled reader's inability to read that export.
The Comparator rejection concerns `MinimalFourTermException`, unused here.
This evidence supports the solution invoking (J).
It supplies no separate challenge comparison for (J).
I found no concrete objection to reliance at the inspected statement, direct proof interface and applicability depth.
I did not replay Lean, verify the external build environment independently or audit the full transitive external proof.

EF13 concerns fixed data and serves only as a comparison.
In the marked application the last multiplication column gives every nonleading coefficient up to sign, hence rank \(g\) on the reciprocal directions of degree \(2g\).
The number of coefficients is unrestricted, while the congruence length and available lists remain fixed.
The result gives neither a supply of suitably short relations on shrinking records nor either alternative of the unrestricted Lehmer problem.
Failure of a proposed supply condition alone would not refute the positive gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v51.md#statement) | All hypotheses, norms and dual infima in (1), height, gap (2) and finiteness after scalar extension. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0933_v51.md#joint) | Common fields and places, independent local choices, (3), spanning, all basis selections in (4) and the ultrafilter error. |
| [Finding](#finding) | [Field and differentials](../../claims/Yin_C_G0933_v51.md#proof) | Ultraproduct evaluations, heights, finite generation, both restricted bases and changes of chart. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0933_v51.md#charts) | All charts, local presentations in (5), the two determinant fields, the fixed list and (6). |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0933_v51.md#local) | Weighted pivots, (7)–(9), repeated rows, infima, prime costs and infinite constants. |
| [Finding](#finding) | [Global argument](../../claims/Yin_C_G0933_v51.md#sum) | Product formula, (J), arbitrary errors and both cases \(m=0\) and \(m>0\) on the distinct subsequence. |
| [Finding](#finding) | [Arbitrary units](../../claims/Yin_C_G0933_v51.md#units) | Both kernels and norms, minima, (10), finite set and eventual exactness. |
| [Finding](#finding) | [Proof for units](../../claims/Yin_C_G0933_v51.md#unit-proof) | Uniform (11), complementary bases, heights, all tolerances, generated ideal and final contradiction. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v51.md#provenance) | Identification of the earlier problem and direct use of (J), without checking development history. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v51.md#limits) | Fixed lists, comparison, full polynomial input and absence of a supply assertion. |
| [Finding](#finding) | [Cofinite extension](../../claims/Yin_C_G0933_v51.md#proof) | [Tao07, Proof 1](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/comment-page-1/) for the maximal filter argument. |
| [Finding](#finding) | [Differential presentation](../../claims/Yin_C_G0933_v51.md#proof) | [The26b, §10.131](https://stacks.math.columbia.edu/tag/00RM) through Definition 10.131.2 and Lemma 10.131.3 for generators, relations and the universal derivation. |
| [Finding](#finding) | [Vanishing of differentials](../../claims/Yin_C_G0933_v51.md#sum) | [The26b, Lemma 10.158.1](https://stacks.math.columbia.edu/tag/031U) for finite generation and finite separability. |
| [Finding](#finding) | [Twisted heights](../../claims/Yin_C_G0933_v51.md#limits) | [EF13, p. 570](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=58), Theorem 16.1, (16.2)–(16.3) for fixed data only. |
| [Finding](#finding) | [Earlier hypotheses](../../claims/Yin_C_G0933_v50.md#statement) | Original power and scale assumptions compared with the general inputs of v51. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0933_v50.md#dual) | Embedding maximum and independence over \(K\), with the two kernels replaced in v51. |
| [Finding](#finding) | [Higher ranks](../../claims/Yin_C_G0933_v50.md#obstruction) | Origin of the question only, including the normalization of the short span. |
| [Finding](#finding) | [Embedding convention](../../claims/Yin_C_G0933_v50.md#proof) | Field error notation and averaging, with the scale now assumed directly. |
| [Finding](#finding) | [Volume estimate](../../claims/Yin_C_G0933_v50.md#volumes) | Both sides of (6) at full dimension, including complex pairs and index independence. |
| [Finding](#finding) | [Complementary minima](../../claims/Yin_C_G0933_v50.md#pairing) | The index and pairing proof of (7) checked with the new residue maps. |
| [Finding](#finding) | [Minor argument](../../claims/Yin_C_G0933_v50.md#minors) | Unit scaling and the determinant and height bounds in (11)–(13) when the sum restriction is nonzero. |
| [Finding](#finding) | [v50 decision](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Selection of the preceding arguments and R1987 only. |
| [Finding](#finding) | [Marked input](../../claims/Yin_C_G0933_v45.md#statement) | Entire polynomial and multiplication in the power basis. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Absolute norm and one radical term per prime ideal. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0933_v45.md#lattices) | Original orders and embedding convention for the comparison. |
| [Finding](#finding) | [Height and norm identities](../../claims/Yin_C_G0933_v45.md#proof) | Principal norms, common ideal, all embeddings and normalized extension. |
| [Finding](#finding) | [Real coordinates](../../claims/Yin_C_G0933_v45.md#field) | Discriminant and determinant conversion at conjugate pairs only. |
| [Finding](#finding) | [v45 decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected conventions and R1978. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Degree and domain of the observation comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the rational perturbations including the middle coefficient. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the deficient-rank warning and R1668. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling text at the digest above, limited to the following uses. |
| [Finding](#finding) | [Relative Jacobian estimate](../literature/Ope26u/Yin_U001.md#jacobian) | All hypotheses and quantifiers of (J), fixed tuples, determinant and arbitrary selection. |
| [Finding](#finding) | [Equal-field substitution](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Essential finite type, rate, evaluation, weights, step and penalty. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct theorem use and limits of the outside checks. |
| [Finding](#finding) | [Absolute heights](../literature/Ope26u/Yin_U001.md#normalization) | Projective part of (2), normalized maxima and the generated ideal. |
| [Finding](#finding) | [Field terms](../literature/Ope26u/Yin_U001.md#equal-field) | Identity extension and normalized discriminant only. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Solution and challenge distinction, checks and limitations for Theorem B. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision, source modules and pins. |
| [Finding](#finding) | [Jacobian theorem](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 3–12, imports, proposition and proof term through rational transfer and the joint radical bound. |
| [Finding](#finding) | [Exact proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and full relative quantifier order, distinguished from the rational case. |
| [Finding](#finding) | [Evaluation and charges](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55 for the four eventual laws and one step per selected tuple. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40 for inverse scaling and recovery of \(dG\). |
| [Finding](#finding) | [Cost and charge](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22 for base cost and relative ramification. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189 for the normalized logarithm. |
| [Finding](#finding) | [Evaluation height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47 for the generated field, degree and adjoining one. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186 for primes, local degrees, absolute values and weights. |
| [Finding](#finding) | [Tuple convention](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, single division by the degree and distinction from the tuple penalty. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, actual invocation of the relative Jacobian theorem. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, use through the generic bound, extraction and reduction. |
| [Finding](#finding) | [Theorem B proposition](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30 compared with the solution and challenge. |
| [Finding](#finding) | [Specification](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, challenge definitions, theorem and placeholder. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Lean v4.34.1. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Identification of both pinned Mathlib height files. |
| [Finding](#finding) | [Mathlib tuple heights](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274 for local maxima and logarithm. |
| [Finding](#finding) | [Number field heights](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133, 149–159 and 169–209 for multiplicities, degree and integral tuples with zero entries. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Verification report of 12 December 2026 at 21:39 UTC and its retained files. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision and common checks at lines 54–75, module identification, reported comparisons and reader limitation at lines 311–312 and 394–405. |
| [Finding](#finding) | [Checked challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | SHA-256 comparison with the retained Ope26u specification. |
| [Finding](#finding) | [Configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Selected modules, sole theorem, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–17 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Standalone log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 1–46 and 68–69, warnings, separate exports, solution acceptance and exit status. |
| [Finding](#finding) | [Local degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | Finite separable extensions at a discrete valuation. |
| [Finding](#finding) | [Degree formula](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, all primes including ramified ones. |
| [Finding](#finding) | [Orders and norms](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, absolute norm and the valuation extending that of the rational prime. |
| [Finding](#finding) | [Hen02 edition](../literature/Hen02/readme.md#edition) | Preprint pagination and identity. |
| [Finding](#finding) | [Minkowski bound](../literature/Hen02/Yin_U001.md#minima) | Euclidean ball and inscribed cube for the full lattice. |
| [Finding](#finding) | [Successive minima](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Definition 1.1 for a symmetric convex body and a full lattice. |
| [Finding](#finding) | [Product of minima](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Theorem 1.3 in real dimension \(Nd\). |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on field norms and multiplicativity. |
| [Finding](#finding) | [Prime ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for prime and extended ideals. |
| [Finding](#finding) | [Additive index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for integral ideals in the full ring of integers. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the positive generator and absolute principal norm. |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent v50 coverage of (6), (7) and the original minor argument through (13). |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 coverage of the marked input, weights, heights and real coordinates. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 coverage of the reciprocal observation space. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Earlier independent check of the equal-field unit triple, normalization and external evidence. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Earlier independent check of the triple and quadruple conventions and evidence, excluding (J). |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and scope of completion for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full coefficient observation requirement of 15 December 2026 only. |
