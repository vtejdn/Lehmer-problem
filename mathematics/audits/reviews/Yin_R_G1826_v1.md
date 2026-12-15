---
author: Yin
---

# Independent review of row supports and norms of integral Frobenius lifts

<a id="finding"></a>
## Finding on G0926 v29

At 2026-12-15T08:16 UTC I found the entire [statement and argument](../../claims/Yin_C_G0926_v29.md#statement) mathematically supported at the stated scope.
This covers (1)–(14), both limits in (5), the comparison in (6), the two different target orders, the tensor example and the exact quantifiers of the proposed gap criterion.
I found no blocking premise or circular use of that criterion.
The bounds do not decide whether a shrinking sequence exists.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `185C209010A4EDE568D71B0793F8AC141974114FE4A23D608AA24798C698D5BD`.
The input ends at line 397 before any assessment append.
I read the assignment, rules, contracts and current allocation, then the candidate, its necessary arguments and source statements.
The candidate itself identifies earlier methods and review locators.
I formed my first mathematical findings before consulting the earlier Claim decisions and project review verdicts, then checked their coverage and the source passages below.
There was no project erratum file at review time.
This is a mathematical review of that input only, with no formal verification, adoption or Task completion decision.

### The order, the support and the divisibility estimate

Monicity and reciprocity give constant coefficient one and an integral inverse for \(A\).
Irreducibility and positive measure exclude both fixed points \(1,-1\) of inversion, so \(d\) is even and at least two.
In the power basis the final column records every coefficient below the leading one with the opposite sign.
In particular its restriction to the reciprocal perturbations has rank \(d/2\).
The proof uses the full integral companion and all embeddings of \(K\), so the loss of information at rank below \(d/2\) in C910 v16 does not arise.

Starting at \(B(1)\), the intertwining congruence gives \(B(\alpha^m)\equiv\alpha^{pm}\) for every \(m\ge0\), including \(m=d\).
Linearity and the characteristic-\(p\) power identity give Frobenius on the entire quotient, and Frobenius gives both congruences back.
This works at \(p=2\), with ramification or nilpotents, and requires no invertible reduction.
Since \(1\notin pL\), the map is nonzero.
Conjugating the rational matrix by \(V\) makes the Galois action simultaneous on its two indices.
Transitivity gives constant row counts and constant column counts, equal by summation.

The height of each conjugate is \(h=\mu/d\), with zero finite contributions.
Multiplication by torsion preserves height, so \(ph\ne h\) rules out torsion in \(x_i^p/x_j\).
A torsion ratio of distinct conjugates would identify two images of a positive power, violating its degree.
Since \(A\) is diagonal in the embedding coordinates, \(D_{ij}=(x_i^p-x_j)b_{ij}/p\) has the same zero pattern as \(B\), and in particular \(D\ne0\).
For a nontorsion unit \(z\), every difference in the nonzero Vandermonde on \(1,z,\ldots,z^{N-1}\) contains \(1-z\) integrally.
The normalized log norm of the determinant is thus at least \(\binom N2\ell_E(1-z)\).
The sum of the row exponents is \((N-1)\binom N2\), and the row length factors contribute \(N\log N/2\).
Division gives precisely (8), also at \(N=2\).
Factoring out a unit and using inversion and subadditivity gives (9).

In (10) the coefficients of \(G_i\) multiply the embedded outputs after applying \(B\).
The sum vanishes over \(E\) because \(G_i(x_j)=0\) for every occupied column \(j\).
Reduction of the same sum puts the nonzero \(G_i(x_i^p)\) in \(p\mathcal O_E\).
Its norm is therefore divisible by \(p^{[E:\mathbb Q]}\), giving (2) without dividing by any residue difference or assuming the \(b_{ij}\) integral.
In (11) the quotient polynomial kills precisely the other occupied terms.
Its coefficients are integral and \(D(L)\subseteq L\), so the isolated product has nonnegative normalized log norm, with empty product one when \(k=1\).
Subtracting the bounds for its \(k-1\) ordinary differences and its one powered difference gives the stated lower bound \(c\) for \(\ell_E(b_{ij})\).

### The two operator estimates

The occupied set is invariant, so summing \(\ell_E(b_{ij})\) recovers the sum of the ordinary log moduli on all \(dk\) positions even when they form several orbits.
Normality makes the distinct eigenlines orthogonal after Hermitian complexification.
Real conjugation equates the weights on conjugate lines, counting two real dimensions for each nonreal pair.
Equality of covolumes gives equality of the two products of length multipliers relative to the same unweighted coordinates.
Consequently the product of \(t_i/s_j\) on the support is \((\prod_i t_i/\prod_j s_j)^k=1\).
The sum of the squared weighted entries is at least \(dk e^{2c}\) by arithmetic and geometric means and at most \(d\|B\|_{s\to t}^2\) by the column bounds.
The real and complex norms agree by adding the squared norms on real and imaginary parts.
This yields (3) for independently varying metrics.

For (4) I checked C926 v1 (2) and the filtration bounds used in both metrics.
Saturation and discreteness of integral wedges give attained primitive minima.
Projection gives submodularity of log covolume, hence nesting of the vertex minimizers, and the polygon bounds the sublattice and primitive quotient slopes by its first and last slopes respectively.
In the common splitting of the two rational flags, each upward permutation position contributes the jumps it crosses.
Taking the exterior degree equal to the number of upward positions makes their set the unique selection attaining the sum of all positive increases.
The triangular changes cannot increase weight, and the change to orthogonal lifts has identity diagonal blocks.
The maximal component thus retains its integral minors and its decomposable rank-one factors.
Primitive generators leave a nonzero integral scalar, so semistability on the graded pieces and the dual quotient bounds give the exponential of the sum as a lower norm bound.
Normality bounds the exterior norm by \(e^\mu\), and irreducibility forces a crossing at every proper cut.
This gives spread at most \(\mu\), including zero spread for a single segment.

The two diagonal changes preserve reality and normality of the original \(A\).
Their log determinants on the source and target are \(\mu\) and \(-p\mu\), so the means are \(h\) and \(-ph\).
The kernel \(J\) is primitive because \(L/J\simeq DL\) is torsion-free.
For \(r=\operatorname{rank}D>0\), the image has log volume at least \(r(-ph-\mu)\) even if unsaturated, and the orthogonal quotient has log volume at most \(r(h+\mu)\).
The quotient isomorphism has volume factor at most \(\|R_t^{-1}DR_s^{-1}\|_{s\to t}^{r}\) by orthogonal representatives.
Taking the \(r\)-th root yields the lower bound \(e^{-2\mu-(p+1)h}\).
On the left of \(B\) both \(R_t^{-1}A^p\) and \(R_t^{-1}\) are contractions in \(t\), and on the right both \(R_s^{-1}\) and \(AR_s^{-1}\) are contractions in \(s\).
The upper bound is therefore \(2\|B\|_{s\to t}/p\).
The slope estimate uses \(A\) in each metric, with no expansion cost \(p\mu\) in either spread.

### Limits and alternating blocks

Bounded degree and bounded measure give only finitely many integral minima by the coefficient bound \(2^d e^\mu\).
Thus \(d\to\infty\) along a shrinking sequence.
For each fixed \(C,a>0\), the two terms of \(\sqrt{d/\log d}\,\omega_N(ah)\) at \(N=\lceil C\sqrt{d\log d}\rceil\) tend to \(1/(2C)\) and zero respectively.
For fixed \(p\), (2) gives \(\liminf k/\sqrt{d/\log d}\ge2C\log p\), hence divergence as \(C\) is arbitrary.
In particular \(\liminf\log k/\log d\ge1/2\).
With a uniform norm bound, (3) gives \(k\omega_N((p+1)h)\ge(\log k)/2+O(1)\) since \(2\le p+1\).
Division by \(\log d\) gives \(\liminf k/\sqrt{d\log d}\ge C/2\) for every fixed \(C\).
Neither step exchanges a limit with a varying \(C\).

All quotient classes are singletons and a torsion product forces the second root to equal the first root's inverse.
Hence C345 v270 applies at compressed degree \(d\), with \(d/2\) labels, for every fixed ceiling \(M\) on the positive total measure.
There is no record-minimum assumption.
I checked the uniform block bound and the natural action in (1) of v270.
For distinct labels in a block, independence and absolute joint degree at most \(2db\) give \(b\gg_M d/(\log(3d))^{212}\) by the two-height bound with exponent \(2(3(3!)^2-2)=212\).
This forces uniqueness since competing minimal block systems would have \(bb'\le d/2\).
The rank estimate modulo three permits the growing number of independent roots in v264.
Their relative degree is bounded by \(2^j u\) times the induced order for \(j\) roots.
For the choice in v264, both \(\log c_2(j)\) and \(\kappa_2(j)\) are at most \((\log d)^{1/3}\), excluding order at most \(d^{j/2}\).
I checked the ordinary-pair and affine exclusions, the reduction in v268 and the matching classical exclusion in v269, using their separate reviews at the scopes below.
In particular v270's review leaves the proof of the classical exclusion to the v269 review, which covers both linear configurations and the even-characteristic cases as well as individual subspaces.

For the resulting natural actions the block kernel projects with index at most \(u!\), so its derived group surjects on each \(A_b\).
The subdirect decomposition and the identification of natural point stabilizers by three-cycle supports at \(b\ge9\) rule out diagonal links.
Such a link would make equal point stabilizers define a block of size between two and \(u\), below the block bound.
Thus the label image contains each three-cycle within a single block whose support avoids \(\lambda_i\).
A lift may interchange the two roots above \(\lambda_i\), but its square fixes \(x_i\) and induces the inverse three-cycle.
These squares act transitively on the other \(b-1\) labels of the same block or the \(b\) labels of a different block.
Invariance of the row gives at least one column above each such label, without any prescribed signs.
For \(p\) fixed, \(N=\lceil\sqrt d\rceil\) makes \(2\omega_N((p+1)M/d)\to0\), excluding \(k\le2\) by (2) uniformly in the stated range.
Thus (6) eventually applies to every row, and its lower bound dominates both scales in (5) without a norm hypothesis.

### Prescribed support and the canonical lift

Stabilizer invariance and integrality put both \(G\) and \(P/G\) in \(\mathcal O_K[X]\).
With target \(\mathcal O_K\) the power congruences in the identity embedding give necessity of (12) in that ring.
For sufficiency, monic division factors the remainder map through \(\mathbb Z[X]/(P)\).
Evaluation at \(y\) preserves the unit, and \(Xr_f-([X^{k-1}]r_f)G\) is the remainder of \(Xf\), giving exactly (14) even for \(k=1\) or a zero coefficient.
The interpolation weights are nonzero since \(G(y)\ne0\) and the nodes are simple in characteristic zero.
Uniqueness of the row expansion gives exact support, with Galois translates in all other rows.
For this construction on \(L\) both the image and the divided defect must belong to \(L\) on the power basis.
The maximal-order condition alone supplies no such assertion.

The tensor assignment is linear on the designated basis and invariant under factor permutations.
Multiplication gives the canonical lift with \(G=P\), since \(P(\alpha^p)\in pL\).
The divided defect has just one nonzero column, \(P(\alpha^p)/p\), while interpolation and (7) give all \(d^2\) occupied entries for both maps.
This distinguishes rank one from small row support even at primes of singular reduction.

### Scope of the test at three

The canonical lift and a rescaled embedding metric make the infimum finite and (4) bounds it away from zero for each input.
If the unrestricted gap fails, remove zero roots and use multiplicativity with content and multiplicities.
Each nonzero trailing and leading coefficient of an irreducible factor is bounded in modulus by its measure.
Below \(\log2\) a positive contribution must therefore come from a monic unit factor up to sign.
At a degree drop of index \(e>1\), the \(e\) extensions of each power-field embedding have equal moduli on the generator.
Their product gives the corresponding embedding of the norm unit \(\gamma\).
For \(f=[\mathbb Q(\alpha^n):\mathbb Q(\gamma)]\) at this step, each embedding of the norm field occurs \(f\) times, giving degree \(d/(ef)\) and total logarithmic measure \(\mu/f>0\).
Iteration terminates and preserves the shrinking property.
Smyth's strict threshold applies to the endpoint, a nonzero algebraic integer different from one with measure eventually below \(\theta\).
This gives exact reciprocity there without requiring its preservation during descent.

Along any such sequence (4) gives \(c_3(P)\ge(3/2)e^{-2\mu-4h}\), hence \(\liminf c_3(P)\ge3/2\).
A subsequence with a norm upper limit strictly below \(3/2\) for the chosen lifts would force a smaller lower limit for the infima.
Conversely a smaller lower limit gives a fixed positive margin on a subsequence, and approximation within half that margin suffices even without attainment.
The negation of the universal assertion requires **existence** of a shrinking sequence with \(\liminf c_3(P)\ge3/2\).
The conditional lower bound alone proves no such existence and gives neither the proposed upper estimate nor a resolution of G0001.

### Sources and limits of reliance

I checked the retained pages of Xia24 for heights, Smy08 for the discriminant inequality, Gra84 for polygon conventions and Smy71 for the reciprocal threshold.
I accept Smy71 at statement and applicability depth without a fresh review of its proof.
The other three passages identify conventions or estimates justified in the project arguments.
Grayson's Lemma 1.15 says finite-to-one, as the later R1491 source check confirms.
The simultaneous spread bound is the project deduction in C926 v1.
Only the normal coordinates of v10 enter, while v4 and v28 supply methods rederived here.
No squarefree matching, period estimate or bounded inverse is imported.
C152 identifies the canonical example, C910 specifies the observation space and C917 supplies a comparison only.
The reduction uses the factor selection in C911, the norm descent in C231 and the strict Smy71 threshold independently of the open window estimate.

For the block theorem I used the recorded external statements at their checked editions and scopes, without re-auditing the original proofs.
I also verified Kelly's planar argument in Cox48 and the alternating automorphism identification in Byo15.
For the subdirect step I checked the attribution to Scott's lemma against Dominik Hans Bernhardt, [*Constructive aspects of wreath products and quasiprimitive permutation groups*](https://publications.rwth-aachen.de/record/850253), RWTH Aachen dissertation (2022), [Lemma 2.2.17, p. 11](https://publications.rwth-aachen.de/record/850253/files/850253.pdf#page=26).
The factors here are copies of one nonabelian simple group and all projections are onto.
The local induction in v268 already proves the decomposition, so this is attribution only.
The dissertation is absent from the shared bibliography and needs registration outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v29 statement](../../claims/Yin_C_G0926_v29.md#statement) | Full hypotheses, (1)–(6), both metrics, all primes, every integer N at least two and the auxiliary assertions. |
| [Finding](#finding) | [C926 v29 coordinates](../../claims/Yin_C_G0926_v29.md#coordinates) | Rational map in embedding coordinates, simultaneous Galois action, counts, all powers modulo p, unit heights and (7). |
| [Finding](#finding) | [C926 v29 chord](../../claims/Yin_C_G0926_v29.md#chord) | Full integral divisor, determinant at every embedding, normalized norms and (8)–(9). |
| [Finding](#finding) | [C926 v29 detection](../../claims/Yin_C_G0926_v29.md#detection) | Equation (10) through degree d, divisibility in the full ideal and (2) for singular reductions. |
| [Finding](#finding) | [C926 v29 entries](../../claims/Yin_C_G0926_v29.md#entries) | Equation (11), nonzero isolated products, orbit averaging, conjugate dimensions, independent weights and (3). |
| [Finding](#finding) | [C926 v29 metrics](../../claims/Yin_C_G0926_v29.md#metrics) | Signs of both log determinants, spreads, quotient and image volumes, contractions and (4) for all positive ranks. |
| [Finding](#finding) | [C926 v29 limits](../../claims/Yin_C_G0926_v29.md#limits) | Degree divergence, both fixed-parameter limits, logarithmic lower bound and both conclusions of (5). |
| [Finding](#finding) | [C926 v29 blocks](../../claims/Yin_C_G0926_v29.md#blocks) | Singleton compression, uniform block estimates, squares fixing the row root, two block cases and eventual (6). |
| [Finding](#finding) | [C926 v29 division](../../claims/Yin_C_G0926_v29.md#division) | Both directions of (12), (13)–(14), interpolation and the extra original-order checks. |
| [Finding](#finding) | [C926 v29 tensor](../../claims/Yin_C_G0926_v29.md#tensor) | Basis dependence, multiplication, one nonzero defect column and full support of both maps. |
| [Finding](#finding) | [C926 v29 scope](../../claims/Yin_C_G0926_v29.md#scope) | Full companion observation, unrestricted reduction, infimum, strict subsequence quantifiers and precise unresolved alternatives. |
| [Finding](#finding) | [C926 v29 origin](../../claims/Yin_C_G0926_v29.md#origin) | Separation of methods, comparisons and earlier evidence from the proof reviewed here. |
| [Finding](#finding) | [C926 v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total expansion and (2) on an irreducible rational module. |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, sublattice and quotient bounds, duality and decomposable wedges. |
| [Finding](#finding) | [C926 v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Rational flags, simultaneous increases, integral component and orthogonal compression. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Embedding and conjugation convention for the power order. |
| [Finding](#finding) | [C926 v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | Normal diagonal rescaling and real volume multiplicities only. |
| [Finding](#finding) | [C926 v4 local](../../claims/Yin_C_G0926_v4.md#local) | Vandermonde mechanism of (9) only. Its local matching requires simple reduction. |
| [Finding](#finding) | [C926 v28 metrics](../../claims/Yin_C_G0926_v28.md#metrics) | Two-metric argument (5) as provenance for the direct application of v1. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes, independence, label fibers and minimal blocks. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | Joint degree, exponent 212 for every nontrivial block and faithful finite lattice action. |
| [Finding](#finding) | [C345 v264 order](../../claims/Yin_C_G0345_v264.md#order) | Growing rank and uniform superpolynomial induced group order. |
| [Finding](#finding) | [C345 v266 ordinary](../../claims/Yin_C_G0345_v266.md#ordinary) | Projective ordinary line and large remaining stabilizer orbits. |
| [Finding](#finding) | [C345 v266 pairs](../../claims/Yin_C_G0345_v266.md#pairs) | Short orbits for nontrivial subset and Cartesian actions. |
| [Finding](#finding) | [C345 v267 statement](../../claims/Yin_C_G0345_v267.md#statement) | Trivial radical for the induced action on a block. |
| [Finding](#finding) | [C345 v267 affine](../../claims/Yin_C_G0345_v267.md#affine) | Odd characteristic and the binary quartet after projection. |
| [Finding](#finding) | [C345 v267 normal](../../claims/Yin_C_G0345_v267.md#normal) | Reduction of a nontrivial radical to a regular elementary abelian subblock. |
| [Finding](#finding) | [C345 v268 statement](../../claims/Yin_C_G0345_v268.md#statement) | Uniform primitive alternatives on the actual labels. |
| [Finding](#finding) | [C345 v268 graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Sparse invariant graph and matching exclusions. |
| [Finding](#finding) | [C345 v268 normal](../../claims/Yin_C_G0345_v268.md#normal) | Simple factors, subdirect induction and primitive reduction. [Scott’s lemma in Bernhardt, Lemma 2.2.17](https://publications.rwth-aachen.de/record/850253/files/850253.pdf#page=26) identifies the equal-factor case. |
| [Finding](#finding) | [C345 v268 standard](../../claims/Yin_C_G0345_v268.md#standard) | Bounded bases, subset sizes and partitions of equal size. |
| [Finding](#finding) | [C345 v269 statement](../../claims/Yin_C_G0345_v269.md#statement) | Exclusion of all three classical action types under the same measure ceiling. |
| [Finding](#finding) | [C345 v269 degrees](../../claims/Yin_C_G0345_v269.md#degrees) | Least degree, outer index, projections and joint degree estimates. |
| [Finding](#finding) | [C345 v269 patch](../../claims/Yin_C_G0345_v269.md#patch) | Independent triples or quartets and orbit bounds. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear configurations, form types, translations and large orbit counts. |
| [Finding](#finding) | [C345 v269 refinements](../../claims/Yin_C_G0345_v269.md#refinements) | Orthogonal stabilizers in even characteristic and the odd-dimensional model. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion (1) for bounded positive measure, sufficiently large compressed degree and independent actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, number and size of blocks, subdirect structure, relabeling and exclusion of linked factors. |
| [Finding](#finding) | [C152 v1 canonical lift rank one](../../claims/Yin_C_G0152_v1.md#canonical-lift-rank-one) | Power basis convention and (1)–(2) at every prime, rechecked directly. |
| [Finding](#finding) | [C910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal setting and scope of the rank restriction. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank and dimension of the reciprocal perturbations. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Primitive unit selection and reduction to a reciprocal degree-preserving endpoint only. |
| [Finding](#finding) | [C231 v1 all positive power existence descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Direct product proof of (17)–(19), degree, positivity, unit preservation and termination. |
| [Finding](#finding) | [C917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Scale of the growing-prime comparison only. |
| [Finding](#finding) | [C917 v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Unproved powered-difference upper estimate for comparison only. |
| [Finding](#finding) | [Xia24 heights](../literature/Xia24/Yin_U001.md#almost) | Local degree weighting and projective height only. |
| [Finding](#finding) | [Xia24 v3](../../literature/pdf/Xia24--arxiv-v3.pdf#page=7) | Section 2.1, p. 7, absolute values and the height of the point \((1:z)\). |
| [Finding](#finding) | [Smy08 bound](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Complex-polynomial discriminant inequality and the row estimate. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=15) | Section 9.1, (33), printed p. 336 for the monic polynomial on the powers. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Sign of slopes, lower polygon and scope of the isometry observation. |
| [Finding](#finding) | [Gra84 finite fibers](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 and the distinction between span, saturation and index. |
| [Finding](#finding) | [Gra84 scan](../../literature/pdf/Gra84.pdf#page=7) | Printed pp. 605–610, quotient metric, slopes, submodularity, finite fibers, canonical filtration and isometry case. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic minimum, excluded roots and exact reciprocity below the strict bound. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Published theorem on printed p. 169 at statement and applicability depth. |
| [Finding](#finding) | [Two heights](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent coordinates with absolute joint degree. |
| [Finding](#finding) | [Relative heights](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6 for independent triples, quartets and the growing rank with its explicit constants. |
| [Finding](#finding) | [Reduction modulo three](../literature/AD22/Yin_U001.md#power-field) | Finite integral group injection used in Lemma 2.2 only, proved in v264. |
| [Finding](#finding) | [Ordinary line](../literature/Cox48/readme.md#yin) | Kelly’s planar argument in Coxeter as used in v266. |
| [Finding](#finding) | [Cox48 original](../../literature/pdf/Cox48--january-issue.pdf#page=32) | Printed p. 28, minimum positive distance and attribution. |
| [Finding](#finding) | [Two generators](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and its corollary at a nonabelian finite simple group. |
| [Finding](#finding) | [Primitive groups](../literature/LS99/Yin_U001.md#ls99-u001) | Source unit for the scoped inputs of v268 and v269. |
| [Finding](#finding) | [Bounded bases](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3 and the exceptional actions. |
| [Finding](#finding) | [Classical actions](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, all three cases and permissible linear pairs. |
| [Finding](#finding) | [Least faithful degree](../literature/LS99/Yin_U001.md#least-degree) | Printed pp. 501 and 508 including the unitary convention and finite exceptions. |
| [Finding](#finding) | [Outer index](../literature/Byo15/Yin_U001.md#classical-outer) | Section 5, uniform bound including graph and field factors. |
| [Finding](#finding) | [Byo15 original](../../literature/pdf/Byo15.pdf#page=10) | Printed p. 892, proof of Lemma 5.3, alternating automorphism order outside degree six, used for attribution. |
| [Finding](#finding) | [Witt extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 at zero ambient radical and the orthogonal derived group. |
| [Finding](#finding) | [Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Finite alternating, Hermitian and quadratic spaces. |
| [Finding](#finding) | [Orthogonal index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation and the odd-dimensional identification in even characteristic. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Slope estimate, proof and amended source evidence. |
| [Finding](#finding) | [C926 v4 decision](../../claims/Yin_C_G0926_v4.md#decision-fixed-field-leading-cost) | Earlier local hypothesis and corresponding review. |
| [Finding](#finding) | [C926 v10 decision](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Normal-coordinate interface and review. |
| [Finding](#finding) | [C926 v28 decision](../../claims/Yin_C_G0926_v28.md#decision-two-normal-metrics) | Earlier volume argument and review. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Label and block estimates and selected review. |
| [Finding](#finding) | [C345 v266 decision](../../claims/Yin_C_G0345_v266.md#decision-ordinary-lines-reviewed) | Ordinary pair and short orbit arguments. |
| [Finding](#finding) | [C345 v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Affine and normal-orbit exclusions. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Primitive alternative and subdirect argument. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Separate adoption of all classical exclusions. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | First conclusion, inputs and selected review. |
| [Finding](#finding) | [C152 v1 decision](../../claims/Yin_C_G0152_v1.md#decision-current-local-trace-proof-homes) | Canonical columns and rank-one identity only. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation convention and selected review. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Factor reduction only. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm descent and its self-review. |
| [Finding](#finding) | [C917 v111 decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Scope of the comparison and its review. |
| [Finding](#finding) | [R1491 v1](Yin_R_G1491_v1.md#finding) | Independent filtration and crossing checks and Taylor’s common basis attribution. |
| [Finding](#finding) | [R1491 v1 correction](Yin_R_G1491_v1.md#source-recheck) | Correction of the attribution concerning Grayson’s Lemma 1.15. |
| [Finding](#finding) | [R1620 v1](Yin_R_G1620_v1.md#finding) | Independent normal coordinates, conjugate multiplicities and rescaling check. |
| [Finding](#finding) | [R1496 v1](Yin_R_G1496_v1.md#finding) | Independent squarefree comparison and Xia24 and Smy08 source checks only. |
| [Finding](#finding) | [R1823 v1](Yin_R_G1823_v1.md#finding) | Earlier independent two-metric slope and volume check. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent labels, two heights, rank and growth of the induced order. |
| [Finding](#finding) | [R562 v266](Yin_R_G0562_v266.md#finding) | Independent ordinary-pair and short-orbit arguments. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Independent affine and normal-orbit exclusions. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent primitive alternatives and subdirect induction. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate independent proof check for the classical exclusions. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent uniform partition and product check relying on v269 at statement scope. |
| [Finding](#finding) | [R1611 v1](Yin_R_G1611_v1.md#finding) | Additional checks of the antecedents of v270 and Kelly attribution only. |
| [Finding](#finding) | [R1815 v1](Yin_R_G1815_v1.md#finding) | Additional comparison of the inverse-pair specialization and v269 coverage only. |
| [Finding](#finding) | [R370 v1](Yin_R_G0370_v1.md#integer-frobenius-lift-whole-independent-finding) | Independent verification of the canonical lift and defect only. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Independent review of the observation rank convention. |
| [Finding](#finding) | [R1126 v1](Yin_R_G1126_v1.md#finding) | Independent unit selection, descent and small-measure endpoint. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of (17)–(19), checked directly here. |
| [Finding](#finding) | [R1693 v1](Yin_R_G1693_v1.md#finding) | Earlier growing-prime comparison and lack of the proposed upper estimate only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual objective for comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain, total measure and both completion alternatives. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full observation requirement and boundaries only. |
| [Finding](#finding) | [Frobenius strategy](../../strategies/Yin_S_G0016.md#threshold) | Context of the lift question only. |
