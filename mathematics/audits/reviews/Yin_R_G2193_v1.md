---
author: Yin
---

# Independent review of the plane actions in C345 v969

## Finding

At 2026-12-26T16:52 UTC I completed an isolated independent review for Sheng Yin (Yin) of the entire working [C345 v969](../../claims/Yin_C_G0345_v969.md#statement).
The reviewed file had SHA-256 `3EF220AA993A06942DEDDDF28D1D49942DD8B64EB71CB4A89F9FC5A45E9D451D`.
I was the Codex reviewer in a fresh context and took no part in developing the proof.
The assignment identified v966 as an accepted input.
I formed my initial findings from v969 and the mathematical passages of the cited inputs before consulting their decision records, earlier reviews and supplementary source evidence.
I received no proof-development dialogue or author defense.

**I find the whole statement supported under (1), with no unresolved mathematical objection.**
The conclusions are necessary conditions for every inclusion-minimal nonsingleton block of the distinct planes, uniformly for each fixed \(C>0\).
The three alternatives concern the induced group on that block.
They require neither uniqueness of the block system nor independent actions on different blocks.
The common line in the natural case is conditional on the stated rank bound, whereas the star, row and column conclusions hold without it.

### Fibers, stabilizers and absolute degree

A collision of two distinct conjugates modulo torsion would make two conjugates of some positive power coincide and lower its degree.
Thus each oriented class specifies a root, and a label consists of at most the two opposite classes.
Two proportional classes in the real span would be rationally proportional by their lattice coordinates.
Taking absolute heights in the resulting relation up to torsion gives equality of the absolute exponents, hence the same label.
This uses the positive common height \(m(y)/D\), including finite places for nonintegral inputs.

The pairing assigns each root to one plane even if several pairs span it or the class lies in a second plane.
The assigned fiber spans that plane and is a single orbit under its stabilizer.
The finite image on the rank-two lattice of the fiber permutes the actual roots there.
The level-three kernel has no element of prime order by the binomial calculation of v264, so \(2\le q\le 3^4\).
In particular a single plane is impossible for large \(D\).

For \(t\ge2\) independent classes, apply AV12 to the actual roots over their joint field.
Its absolute degree \(J_t\) counts the ordered Galois images and is at most \(D^t\).
Consequently
\[
 J_t\ \ge\ C^{-t}D^{t/2}
 \big(1050t^5\log(3D^t)\big)^{-t^2(t+1)^2}.
\]
For \(W\ne W'\) the classes assigned to \(W'\) cannot all lie in \(W\) since they span \(W'\).
Adjoining one class outside \(W\) to a basis from the fiber of \(W\) gives the required independent triple even when the planes meet.
There are \((D/q)s\) images of the ordered pair of planes by orbit-stabilizer, with at most \(q^3\) choices above each.
Thus \(J_3\le Dsq^2\), and \(\log(3D^3)\le3\log(3D)\) permits
\[
 c_C=\big(81^2 C^3 (1050\cdot3^6)^{144}\big)^{-1}.
\]
This test includes \(s=1\).
If the intersection were zero, the two fiber bases give \(J_4\le Dsq^3\).
For \(s\le D^{3/4}\) the bound \(81^3D^{7/4}\) contradicts the lower bound of order \(D^2/(\log(3D))^{400}\) at fixed \(C\).
This verifies (3).

For any such block \(B\), the full \(G_W\) at \(W\in B\) preserves \(B\) by intersection of translates and maps onto \(H_W\).
Thus \(b-1\ge R\), and every invariant graph with an edge has valency at least \(R\).
A smaller nonsingleton block for the induced action would be one for \(G\), proving primitivity.

### Lifting an affine sample

For a transitive family of \(a\) planes one may take the preimage of the acting subgroup and any single root orbit \(X\) above the family.
Every fiber in \(X\) has size \(q'\), and \(s_X=|X|=aq'\le3^{r_0^2}\) by the lattice argument.
In particular the rank grows even if this orbit contributes just one root per plane.
On \(B\) this supplies \(t\) independent roots for each fixed \(t\) eventually.
Taking one transporter per block translate gives \(J_t\le (D/(qb))|H|q^t\).
The height bound yields \(\log |H|\ge(t/2-1)\log D-O_{C,t}(\log\log D)\).
Since \(\log b\le\log D\), fixing \(t\) arbitrarily large before increasing \(D\) proves the uniform divergence in (4).

Use one column per actual root of \(X\), allowing opposite vectors.
The kernel of the column map is permutation invariant, so the orthogonal projection \(P\) onto its orthogonal complement has diagonal \(r_0/s_X\).
The normalized columns \(\sqrt{s_X/r_0}\,P e_i\) have exactly the original relations.
Since \(\sum_{ij}P_{ij}^2=r_0\), two independent uniform draws including coincidences have mean squared inner product \(1/r_0\).
For each ordered pair of distinct sample positions, affine randomization followed by independent lifts gives probability
\[
 \frac{1}{a(a-1)(q')^2}
\]
to each ordered root pair over different planes.
This is the independent law conditioned on an event of probability \(1-1/a\).
By nonnegativity the expected squared Frobenius norm of the off-diagonal Gram part is at most \(t(t-1)/(r_0(1-1/a))=o(1)\).
A realization has operator norm of this part below one, giving an independent tuple.

The eight points for \(p\ge11\) are distinct, and for \(p<11\) growing cardinality forces at least four prime-field directions eventually, also for odd \(p\).
The full affine sampling group gives the required pair marginals by transitivity on nonzero differences.
Existence of one independent realization suffices because the subsequent image counts hold for every sampled frame.
The cost for all root lifts of an image is at most \(q^t\), even if it leaves \(X\).
The respective frame sizes \(2,5\) are below the degree exponents \(4,8\).
An abelian minimal normal subgroup would be elementary abelian by characteristic subgroups and regular by transitivity and faithfulness.
Its normalizer acts affinely by conjugation on translations and choice of origin, giving at most \((D/(qb))b^{t_0}\) plane arrays.
This excludes that case.

### Factor projections and coordinate groups

A nonabelian minimal normal subgroup \(N\) is transitive by primitivity.
The \(H\)-conjugates of a minimal normal subgroup of \(N\) generate \(N\) and commute pairwise when distinct.
They are centerless by minimality and nonabelianity, so the product is direct and each factor is simple by minimality in \(N\).
Write \(N=T^k\).
Its simple factors are conjugate already under \(H_x\), since \(H=NH_x\) and \(N\) normalizes each.
For \(L=N_x\) with proper projections, their product \(P_0\) is normalized by \(H_x\) and \(P_0H_x\cap N=P_0<N\).
Maximality forces \(P_0=L\).
Thus the cosets give the full Cartesian product, with independent factor actions and with \(H_x\) acting by coordinate bijections and permutations.
If the projections are onto, forgetting the last factor either removes a whole factor of \(L\) or exhibits the last projection as a map from earlier diagonal factors.
Exactly one of those factors can map onto \(T\), since their images are commuting normal subgroups.
A singleton diagonal would put every \(T_i\) in \(L\) by conjugacy, which is impossible.

For \(j\le k/2\) diagonals, \(b=|T|^{k-j}\).
The transitive centralizer bound and two generators for \(T\) give \(|H|\le b\,k!|T|^{2k}\le k! b^5\), sufficient for bounded \(k\).
For \(k\ge6\), \(|T|\le b^{1/3}\) and \(k\le2\log_2 b\).
The graph of single-factor moves has an edge since the factors generate \(N\), is undirected by inversion and is invariant by conjugation.
Its valency is bounded by \(k(|T|-1)\) for \(k\ge6\), while the Cartesian valency is \(k(b^{1/k}-1)\) for \(k\ge3\).
Both bounds are \(O(b^{1/3}\log b)=o(R)\) since \(b\le D\).
For one regular simple factor the order bound is \(b^3\).
For a nonregular simple factor a nontrivial centralizer would be transitive by primitivity and force the factor to act freely.

For \(k=2\) in the Cartesian case the valency is \(2(n-1)\), so \(2n\ge R\).
The two projections of \(H_0\) are conjugate via an exchanger \(\tau\).
A nontrivial invariant partition or an invariant graph for \(J\) transports to the other coordinate and back because \(\tau^2\in H_0\).
The product partition would violate primitivity, and the graph allowing a move in one coordinate at a time has twice the original valency.
Thus \(J\) is primitive with positive invariant valencies at least \(R/2\).
The inequality \(|H|\le2|J|^2\) and \(b=n^2\) give divergent logarithmic order ratio for \(J\).
Its transitive normal \(T\) acts faithfully by simplicity and is nonregular by the same \(n^3\) test.
The centralizer argument embeds \(J\) in \(\operatorname{Aut}(T)\) with socle \(T\).
The independence used here comes from the embedded \(T_1\times T_2\), with no assumption that \(H_0\) is a product of its projections.

### Almost simple alternatives

LS99 Theorem 1.3 now applies in either degree \(a=b\) or \(a=\sqrt b\).
A bounded base contradicts the order ratio.
For partitions of \(m=hs\) letters into \(h\) parts of size \(s\), both at least two, matched exchanges on disjoint pairs of parts give \(a\ge2^{(s-1)\lfloor h/2\rfloor}\ge2^{m/6}\).
The transposition graph is invariant even under the alternating group and has positive valency \(O(\log^2(2a))\).
Taking complements allows \(j\le m/2\) in the subset action.
For \(3\le j\le m/2\), \(\binom m3\le a\) and \(2^j\le a\) give \(j(m-j)=O(a^{1/3}\log a)=o(R)\).
For \(j=2\) the valency \(2(m-2)\) is \(O(D^{1/4})\) in the two-coordinate case.
In one coordinate the full bound \(R\) gives case 2 with \(n=m\) and \(2n\ge R\).
The natural action gives case 1 or, on two coordinates, case 3 since both independent simple factors then act as \(A_n\).

For the classical cases let \(N\) now denote the module dimension.
The LS99 least faithful degree uses \(Q=q_{\rm field}^2\) for the unitary module and \(Q=q_{\rm field}\) otherwise.
The bound \(a\ge Q^{N/4}\) also holds through the even-characteristic symplectic model of dimension \(N-1\) since \((N-1)/2\ge N/4\).
Byo15 gives \(e\ll N\log(2Q)\ll\log a\), including the graph and field factors.
Fixed exceptions cannot persist as \(a\to\infty\).
Since \(|J|\le eQ^{N^2}\), the divergent ratio forces \(N\to\infty\), \(Q=a^{o(1)}\) and excludes \(a\ge Q^{c_0N^2}\) for any fixed \(c_0>0\).

I checked the following hypotheses of the v269 and v966 constructions on the transitive \(T\)-orbit with stabilizer \(T\cap J_x\).

* Duality and determinant-one shears give the linear single-space family.
  In a complementary or incident pair of smaller dimension \(k<N/4\) the parameter dimensions are \(N-k\) or \(N-2k\), respectively, and the companion is distinguished by dimension.
  For \(k\ge N/4\) there are at least \(Q^{k(N-k)}/2\) configurations by transitivity on \(k\)-spaces, including unordered pairs.
* With zero ambient radical, a restricted radical of dimension at most one is unchanged by taking the perpendicular.
  On the smaller side a complement to the radical in the perpendicular has dimension at least \(N-k-1\), is nondegenerate and is disjoint from the variable subspace.
  The finite Witt indices give a growing totally singular parameter space there.
  The translations and linear changes on that space preserve the full restricted form, including quadratic values.
  Witt extension applies with zero ambient radical even for a degenerate restriction.
  Commuting a shear \(I+cE_{ij}\) with translation by \(e_j\) gives translation by \(c e_i\) for \(i\ne j\), realized projectively inside \(T\) by the unitary determinant, the symplectic action or \(O'=\Omega\).
* For a totally singular space the same construction applies with codimension at least \(N/8\) in a maximal singular extension.
  Otherwise \(k\ge N/4\) eventually.
  The hyperbolic graph counts use symmetric, zero-diagonal alternating or skew-Hermitian matrices for symplectic, quadratic or unitary forms respectively.
  Even alternating matrices over the unitary fixed field give \(Q^{k(k-1)/4}\) choices.
  The loss on passage to the simple orbit is at most \(2(Q+1)\) by the unitary determinant, the full symplectic image or the orthogonal index at most four, so splitting of the orbit causes no exception.
* In either even-characteristic symplectic refinement action, a totally singular parameter space has dimension at least \(N/2-1\).
  The symplectic transvections translate its refinements, and odd sums of frame functions are preserved by pullback.

The translating subgroup acts on the chosen coordinate alone via its simple factor, so its preimage acts transitively on the family of planes even in the product case.
For subspaces two distinct members already recover the common hyperplane.
The frame spans all remaining members modulo it since the affine coefficients sum to one.
The dimension over the natural field is at most \(t_0\) there, even if the prime-field directions become dependent, giving at most \(Q^{t_0}\) lines per remaining member.
Only \(T\) needs to preserve this incidence or the refinement identities.
Passing to \(J\) costs \(e\) by cosets.
In two coordinates the other coordinate stays constant throughout each image, giving at most \(a\) choices before allowing the exchange coset.
Hence the factors multiplying \(a^{t_0}Q^{t_0(t-t_0)}\) are bounded by \(De/(qb)\) and \(2Dae/(qb)\) respectively.
With \(b=a\) and \(b=a^2\) these give at most \(D^{t_0+o(1)}\) in both cases.

### Multiple lifts in the odd orthogonal model

In characteristic two normalize the radical generator to quadratic value one.
The discrepancy of a lifted symplectic transformation on a complement is the square of a linear functional over the finite field.
This gives a unique isometric correction, and the symplectic group is simple with trivial center in the growing dimensions.
Zero projection would give the fixed radical, and full projection of a proper subspace gives a complement parametrized by its quadratic refinement.
Singleton fibers over proper nonzero \(Y\) identify the orbit equivariantly with the projected one.
A totally singular lift is unique and projects to an isotropic space.
For a nondegenerate restriction or a nonsingular line the polar radical has dimension at most one since a square of a linear functional cannot be anisotropic in larger dimension.
Projection divides that radical by its intersection with \(R_0\).

For multiplicity \(s\ge2\) no lift in this orbit can contain \(R_0\), since that would force the full preimage by dimension.
The sections over \(Y\) give \(s\le Q^{\dim Y}\).
For two lifts at the same other coordinate, intersect the first point stabilizer with \(K=T\) or \(T_1\times T_2\).
This intersection preserves \(Y\) and fixes the other coordinate when present.
The orbit of the second point under it has size at most \(s-1\).
The index of the intersection in the point stabilizer is at most \([H:K]\le2e^2\), using \(|H|\le2|J|^2\) in the product case.
Thus \(R\le2e^2(s-1)\).
Since \(e=O(\log D)\) and \(Q=D^{o(1)}\), bounded \(\dim Y\) on any subsequence is impossible.

A complement of the polar radical in \(Y\) has nondegenerate polar form and dimension tending to infinity.
Choose a growing totally \(F\)-singular \(W\) in it.
For \(z,w\in W\) the transvection \(\tau_z(v)=v+B(v,z)z\) preserves \(Y\), fixes \(W\) pointwise and satisfies
\[
 F_w(\tau_z v)=F(v)+B(v,z)^2+B(v,w)^2=F_{w+z}(v)
 \qquad(v\in Y).
\]
Here \(F(z)=0\), and \(W\cap\operatorname{rad}(Y)=0\) makes the forms distinct.
Changing a section adds the square of its difference functional to the form, so the pair \((Y,F_w)\) determines the lift.
An isometry transports these pairs to a common projected image with forms pulled back by the inverse of the induced symplectic automorphism.
Thus the binary affine relations are odd sums on that common space, and the five frame images determine all sixteen lifts under \(T\).
The same degree contradiction applies even if the original fiber has order comparable to \(\sqrt D\).

### Rank and incidence

The generating three-cycles of \(A_5\) are conjugate to their inverses and have odd order, so \(A_5\) is perfect.
The derived series of each finite preimage therefore stabilizes at a perfect subgroup still mapping onto \(A_5\).
A perfect subgroup preserving a plane acts trivially there after averaging the inner product, because \(O(2)\) is solvable.
Moving the assigned plane moves the chosen oriented root class, so \(w_S\ne0\).
For \(S'\) disjoint from \(S\), \(P_{S'}\) fixes each of the two planes involved pointwise.
The average over \(P_S\) kills \(g_Sv_S-v_S\) by reindexing and fixes every other difference.
Subtracting the average isolates the coefficient of \(w_S\) in any relation, without a commutation assumption on the preimages.
This proves \(r\ge\lfloor b/5\rfloor\).

In the natural case \(r\le D^{2/3}\) implies \(b\le5r+4<D^{3/4}\) eventually.
For incident edges or two cells in a row or column the full stabilizer bounds are \(2(n-2)\) and \(2(n-1)\), respectively, both \(O(\sqrt D)\).
Thus (3) gives pairwise intersection in each asserted family.
Its size tends to infinity and a subgroup is transitive, using the vertex stabilizer in \(A_n\) for a star and the independent alternating factors for the array.
The root-orbit lattice bound forces span dimension greater than three eventually.
A plane meeting two members without containing their common line would be spanned by its two distinct lines of intersection and lie in their three-dimensional sum.
A member outside that sum meets it exactly in the line and would have zero intersection with the offending plane.
This proves uniqueness of the common line, and taking intersections commutes with transport of families.

### Sources and limits

I accept the established external inputs at statement and applicability level from the scoped source units and supporting inspection evidence below.
These cover Smy08's absolute-height convention, AV12 Corollary 1.6, GK00's generating-pair corollary, LS99 §1.1 and Theorem 1.3 with the least-degree estimate, Byo15's classical tables and the corrected Tay92 results on formed spaces.
I found no missing source support for a mathematical premise.
I used the recorded source inspections without opening private originals or re-auditing the external proofs and the classification behind them.
JT26b v1, pp. 21–22, is a comparison only.
The recorded evidence identifies the projection precedent in Lemma 9.2, and I made no separate original-text check of Lemma 9.3.
The exchange in v967 gives an example of the pairing under its own hypotheses, since unequal magnitudes can be exchanged equivariantly and do not agree up to sign.

The earlier findings were checked for their particular interfaces.
The correction about the constants before v966 (7) concerns an estimate unused here.
No bounded-measure exclusion, stronger suborbit bound or global product conclusion from earlier versions is needed.
This review establishes no bounded integral representation of the lines, degree control for torsion twists, or verdict on the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and materials](../../claims/Yin_C_G0345_v969.md#origin) | Pairing as hypothesis, exchange example, attribution and change of measure range. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v969.md#statement) | Power stability, total logarithmic measure, fixed constant, every minimal block and all conditional and unconditional conclusions. |
| [Finding](#finding) | [Plane fibers](../../claims/Yin_C_G0345_v969.md#planes) | Lattice image, triple and quadruple counts, stabilizer orbit bounds and (2)–(3). |
| [Finding](#finding) | [Lifted configurations](../../claims/Yin_C_G0345_v969.md#arrays) | Single transitive root orbit, conditional pair moment, independent sample, uniform (4) and affine exclusion. |
| [Finding](#finding) | [Normal subgroups](../../claims/Yin_C_G0345_v969.md#reductions) | Both projection types, all factor counts, exchange, primitivity, order and centralizer of the coordinate action. |
| [Finding](#finding) | [Almost simple actions](../../claims/Yin_C_G0345_v969.md#standard) | Base, partition and subset tests in both degrees and the independent natural socles. |
| [Finding](#finding) | [Classical actions](../../claims/Yin_C_G0345_v969.md#classical) | Dimension and outer index, translation families, incidence and counts in one or two coordinates. |
| [Finding](#finding) | [Odd orthogonal model](../../claims/Yin_C_G0345_v969.md#radical) | All projected dimensions, stabilizer index, growth, distinct sections and transported binary relations. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0345_v969.md#rank) | Perfect preimages, trivial plane restrictions, averaging and independence. |
| [Finding](#finding) | [Common lines](../../claims/Yin_C_G0345_v969.md#incidence) | Three family types, full stabilizers, growing span, unique intersection and equivariance. |
| [Finding](#finding) | [v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Independence up to sign, under power stability here, and primitivity on a minimal block. |
| [Finding](#finding) | [v264 lattice](../../claims/Yin_C_G0345_v264.md#block) | Injection modulo three and ordered images over one block translate. |
| [Finding](#finding) | [v267 affine model](../../claims/Yin_C_G0345_v267.md#affine) | Normalizer of regular translations only, through v966. |
| [Finding](#finding) | [v268 factors](../../claims/Yin_C_G0345_v268.md#normal) | Coset action, maximal stabilizer, subdirect induction, regularity and centralizers. |
| [Finding](#finding) | [v268 partitions](../../claims/Yin_C_G0345_v268.md#standard) | Transposition graph and exponential lower count on unordered partitions. |
| [Finding](#finding) | [v269 parameters](../../claims/Yin_C_G0345_v269.md#degrees) | Natural field, outer index, matrix order and least degree only. |
| [Finding](#finding) | [v269 common hyperplane](../../claims/Yin_C_G0345_v269.md#patch) | Parameterization (2) and incidence through v966. |
| [Finding](#finding) | [v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Duality, linear pairs, form-preserving extensions, translations and graph counts. |
| [Finding](#finding) | [v269 refinements](../../claims/Yin_C_G0345_v269.md#refinements) | Both symplectic types, isometric lifts and complement identification. |
| [Finding](#finding) | [v966 range](../../claims/Yin_C_G0345_v966.md#statement) | Compared its stronger hypothesis with (1) of v969. |
| [Finding](#finding) | [v966 lattice bound](../../claims/Yin_C_G0345_v966.md#suborbits) | Transitive rank inequality (4) and absolute ordered degree, excluding the estimate (7). |
| [Finding](#finding) | [v966 sampling](../../claims/Yin_C_G0345_v966.md#arrays) | Projection identity (8), prime-field frames (9) and the Gram argument adapted to actual roots. |
| [Finding](#finding) | [v966 primitive action](../../claims/Yin_C_G0345_v966.md#primitive) | Fixed tuple lengths and affine counting with the new fiber bound. |
| [Finding](#finding) | [v966 simple factors](../../claims/Yin_C_G0345_v966.md#simple) | Order and graph mechanisms with the new valency threshold. |
| [Finding](#finding) | [v966 classical estimates](../../claims/Yin_C_G0345_v966.md#classical) | Least degree, extension index, linear incidence and frame transport. |
| [Finding](#finding) | [v966 geometric cases](../../claims/Yin_C_G0345_v966.md#geometry) | Growing translation spaces, large orbits and quadratic functions. |
| [Finding](#finding) | [v966 projection](../../claims/Yin_C_G0345_v966.md#radical) | Radical, singleton fibers, section count and projected types only. |
| [Finding](#finding) | [v967 pairing convention](../../claims/Yin_C_G0345_v967.md#statement) | Scope of the weighted example only. |
| [Finding](#finding) | [v967 signed products](../../claims/Yin_C_G0345_v967.md#weighted) | Orbit (4), separated supports and permitted signs in the example. |
| [Finding](#finding) | [v967 exchange](../../claims/Yin_C_G0345_v967.md#exchange) | Equivariant fixed-point-free partner (5) for context only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Sections 1–4, primitive polynomial, finite places and natural logarithms. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, absolute degree, independence, constants and full logarithmic exponent. |
| [Finding](#finding) | [AV12 conventions](../literature/AV12/Yin_U002.md#argument) | Published pp. 355–356 and scope of the product inspection. |
| [Finding](#finding) | [GK00 U001](../literature/GK00/Yin_U001.md#two-generators) | Theorem I and corollary, pp. 744–745, applied to each nonabelian finite simple factor. |
| [Finding](#finding) | [LS99 Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) | Published pp. 499–500, bounded base alternative for primitive almost simple groups. |
| [Finding](#finding) | [LS99 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, pp. 497–498, all three stabilizer types. |
| [Finding](#finding) | [LS99 faithful degree](../literature/LS99/Yin_U001.md#least-degree) | Pages 501 and 508, group invariant and natural field convention. |
| [Finding](#finding) | [Byo15 U001](../literature/Byo15/Yin_U001.md#classical-outer) | Section 5, Tables 1–2, pp. 892–894, automorphism factors and fixed exceptions. |
| [Finding](#finding) | [Tay92 U001](../literature/Tay92/Yin_U001.md#tay92-u001) | April 2021 corrected edition and group conventions used through v966. |
| [Finding](#finding) | [Tay92 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 and projective derived group, pp. 57–58 and 136–137. |
| [Finding](#finding) | [Tay92 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Pages 69, 116–117 and 138–139, including the nondegenerate complement inside the projected space. |
| [Finding](#finding) | [Tay92 orthogonal groups](../literature/Tay92/Yin_U001.md#orthogonal-index) | Theorems 8.8, 11.9, 11.11 and Corollary 11.42 for the odd model and orbit index. |
| [Finding](#finding) | [JT26b comparison](../literature/JT26b/readme.md#normal-closures-and-limits) | Recorded projection precedent on p. 21 only, with the original passage identified in v969. |
| [Finding](#finding) | [v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected labels and lattice arguments. |
| [Finding](#finding) | [v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Original affine setting, separate from the present exclusion. |
| [Finding](#finding) | [v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Original hypotheses and selected structural arguments. |
| [Finding](#finding) | [v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Original finite-geometry scope and separate bounded-measure estimates. |
| [Finding](#finding) | [v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Selected arguments, two prior findings and the limited change concerning (7). |
| [Finding](#finding) | [v967 decision](../../claims/Yin_C_G0345_v967.md#decision-weighted-paired-orbits) | Weighted example and partner map at their stated scope. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Labels, congruence kernel and tuple images. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Identification of the affine normalizer. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Factor decomposition, automorphism bounds, LS99 scope and partition graph. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Field conventions, geometric constructions, index loss and projected subspace types. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Prior v966 review of projection, primitive groups, geometric counts, quotient identification and source passages. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Prior v966 checks of the affine frames, factor arguments, field conventions, geometric and source interfaces. |
| [Finding](#finding) | [R2190](Yin_R_G2190_v1.md#finding) | Signed orbit and exchange in the v967 example only. |
