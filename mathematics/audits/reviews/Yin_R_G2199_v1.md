---
author: Yin
---

# Independent review of the local rank criterion in C345 v974

## Finding

At 2026-12-26T17:23 UTC I completed the mathematical review for Sheng Yin (Yin) of the entire working [C345 v974](../../claims/Yin_C_G0345_v974.md#statement).
The 18,458 bytes reviewed have SHA-256 `9A7B1C7F828B8A6D939D8F619E4AF1A398F7F32745BC9C3B48BFD68ED7C78503`.
I was the Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the scope and the questions to test, without development dialogue or a defense.
I formed my initial findings from the candidate and the mathematical passages of its dependencies before checking selected input decisions, earlier findings and supplementary source evidence.

**I find the statement and all six argument sections supported, with no unresolved mathematical objection.**
The equivalence concerns the infimum of positive total logarithmic measures on the full polynomial domain.
The proof leaves open whether the required sequence exists.
This finding makes no Claim or Task decision.

### All choices of the pair

Write \(\kappa=D^{1/4-\delta}\).
Power stability makes the oriented class map injective on the conjugates, since a torsion quotient would identify two images of a positive power.
A real dependence of two nonzero lattice vectors gives a rational one.
Clearing denominators and torsion, equality of positive heights forces equal absolute exponents, so the two classes agree up to sign.

Take two partners \(v,v'\) of the same \(w\), allowing different initial pairs and different transporters.
Distinct planes would give three independent classes, yet the compositum over \(\mathbb Q(w)\) has relative degree at most \(\kappa^2\).
If \(v'\) is instead paired with the other representative \(w_1\) of the label, then \([w_1]=-[w]\) and the stabilizer of \(w\) preserves the label.
Adjoining \(w_1\) costs at most two, and then adjoining \(v'\) costs at most \(\kappa\) even after adjoining \(v\).
Thus the same independent triple would have absolute degree \(J\le 2D\kappa^2\).
In both tests AV12 would give
\[
 1\le J h(y)^3(1050\cdot3^5\log(3J))^{144}
   \ll_C D^{-2\delta}(\log(3D))^{144}=o(1).
\]
Here \(\delta>0\) is fixed.

The two relative degrees of a pair are equal because both absolute degrees are \(D\).
Transporting the second entry back to \(y\) therefore makes the reversed pair admissible, even if reversal leaves the original ordered-pair orbit.
This puts both independent labels over the same plane.
Every root occurs as a first entry, so uniqueness gives an equivariant map whose image is exactly the orbit of the initial plane.
The classes of the assigned roots lie in the plane and include a basis.
The plane stabilizer is transitive on this fiber and its finite image on the generated rank-two lattice determines the root images.
The binomial test in v264 excludes prime-order elements in the level-three kernel, including order three by reduction modulo \(3^{a+2}\) for \(I+3^aT\) with \(T\not\equiv0\bmod3\).
Hence \(2\le q\le 3^4\), and every eligible partner has stabilizer orbit under \(G_y\) of size at most \(q\).

### Which parts of v969 transfer

The pairing hypothesis of v969 has not been established here.
I checked the proof after its construction of the plane map.
It uses distinct planes, transitive actual roots, equivariance, a basis in each assigned fiber and the bound on its size.
None of the subsequent counts needs a partition of the labels inside a fiber.

For each fixed \(t\ge2\), AV12 on the ordered independent roots gives \(J_t\gg_{C,t}D^{t/2}(\log(3D))^{-t^2(t+1)^2}\), using \(J_t\le D^t\).
Let \(s\) be the orbit size of a second plane under the stabilizer of the first.
The second fiber has an entry outside the first plane, so adjoining it to a basis from the first fiber gives an independent triple with at most \((D/q)sq^3\) images.
Thus \(s\ge R=c_C\sqrt D(\log(3D))^{-144}\) for a sufficiently small fixed \(c_C>0\).
If the intersection were zero, the two bases would have at most \(Dsq^3\) images, contradicting the lower bound with exponent \(400\) when \(s\le D^{3/4}\).
The full point stabilizer preserves every block containing the point, so \(b-1\ge R\) and every nonempty invariant simple graph on the block has valency at least \(R\).
A proper nonsingleton block for the induced action would be one for \(G\), giving primitivity.

On any growing transitive family of \(a\) planes a single lifted root orbit meets each fiber equally, even if it supplies only one root per plane.
Its rank \(\rho\) diverges since \(a\le3^{\rho^2}\).
On \(B\) the bound \(J_t\le (D/(qb))|H|q^t\) for the induced group \(H\) gives divergent \(\log|H|/\log b\) by fixing arbitrarily large \(t\) first.
For the normalized projected columns in v966 the projection has constant diagonal by transitivity and squared Frobenius norm \(\rho\).
The mean squared inner product for independent draws is \(1/\rho\).
Lifting a uniform ordered pair of distinct planes independently in this orbit conditions the draws on an event of probability \(1-1/a\).
Thus the expected squared norm of the off-diagonal Gram entries is at most \(t(t-1)/(\rho(1-1/a))=o(1)\).
This ensures an independent realization for each of the two affine samples.
All images, even outside the sampling orbit, cost at most \(q^t\) above the plane images.
The frame sizes \(2,5\) are strictly below \(8/2,16/2\), respectively.

I checked how the exclusions in v969 use the bound \(R\).

* A regular elementary abelian normal subgroup gives affine images determined by a frame and a block translate.
  For diagonal stabilizers in \(T^k\), bounded \(k\) gives polynomial order using the two-generator bound, while \(k\ge6\) gives single-factor valency \(O(b^{1/3}\log b)=o(R)\).
  Proper projections give the Cartesian action by maximality of the point stabilizer, with the same small valency for \(k\ge3\).
* For two coordinates an exchanger transports a coordinate partition or graph to the other coordinate.
  This gives primitivity, a valency lower bound \(R/2\) and divergent logarithmic order ratio by \(|H|\le2|J|^2\) for the coordinate image \(J\).
  In either degree a regular simple socle gives polynomial order and a nonregular one has trivial centralizer.
  LS99 then permits the bounded-base, partition, subset and classical tests of v969.
  A bounded base gives polynomial order, and partition exchanges and exchanges on subsets of size at least three after complementation have valency \(o(R)\).
  Pairs within just one coordinate of the square also have valency \(O(D^{1/4})\).
  The square that remains contains the two independent natural alternating factors from the original simple factors.
* In classical degree \(a\), the least-degree and outer-index bounds together with the order ratio force growing module dimension \(N\), field size \(Q=a^{o(1)}\) and outer index \(e=O(\log a)\).
  For linear pairs of smaller dimension at least \(N/4\) and totally singular subspaces within \(N/8\) of maximal dimension, the graph counts of v966 give \(a\ge Q^{c_0N^2}\) for some fixed \(c_0>0\).
  This would bound the order ratio since \(|J|\le eQ^{N^2}\).
  In the remaining linear and nondegenerate ambient cases the growing parameter spaces admit translations in the simple factor, using commutators after Witt extension when necessary.
  For the subspace families the frame images determine the common hyperplane and a quotient of dimension at most \(t_0\) for a frame of size \(t_0\).
  Even allowing \(Q^{t_0}\) choices per further entry, the factors \(De/(qb)\) or \(2Dae/(qb)\) multiplying \(a^{t_0}Q^{t_0(t-t_0)}\) leave at most \(D^{t_0+o(1)}\) plane images.
* In the odd orthogonal model in characteristic two a multiple fiber over \(Y\) has size \(s\le Q^{\dim Y}\) and \(R\le2e^2s\) by intersecting the point stabilizer with the simple factor product.
  Thus \(\dim Y\) grows.
  The polar radical has dimension at most one, so a complement contains a growing totally singular parameter space.
  The transvections translate \(F_w\) to \(F_{w+z}\) there since \(F(z)=0\) and \(B(w,z)=0\).
  Distinct parameters give distinct forms, and the form determines the section because changing it adds a nonzero scalar times the square of the difference functional.
  Odd sums determine the remaining forms from five frame images on the common projected space.
  In the symplectic refinement actions the same count works on the whole symplectic space, including for complements of the ambient radical in the odd model.
  Singleton fibers over proper nonzero projected spaces use the projected action directly.

In the natural case the v969 differences lie in the sum of planes of \(B\) itself.
Each perfect lift of \(A_5\) acts trivially on every plane it preserves since the orthogonal group in dimension two is solvable.
Subtracting its average isolates its own nonzero difference from the others, proving the local bound.
In the edge and square cases \(2n\ge R\) gives \(u=D/(qb)\ll_C(\log(3D))^{288}\).
The star, row and column suborbits have size at most \(2n=O(\sqrt D)\), so planes in each family meet pairwise.
The orbit rank argument makes the span larger than three dimensions.
A member outside the sum of two planes meets that sum precisely in their intersection line.
Any member missing that line would lie in the sum and miss the outside member, proving uniqueness and equivariance of each family line.

### Coincidences and ranks

The exclusion of a line common to the entire block uses (3) in the edge and square cases only.
If such a line \(L\) existed, \(G_W\le G_B\) would preserve both summands of \(W=L\oplus(W\cap L^\perp)\).
For independent classes \(v,gv\) in the fiber, both projections of \(v\) are nonzero and the two signs of \(g\) differ.
Taking the sign on \(L\) in \(v\pm gv\) doubles exactly its projection there.
This yields a nontorsion \(x_0\) with \(h(x_0)\le2h(y)\).

Every finite preimage used for a perfect lift stabilizes under the derived series, and its image retains the indicated perfect subgroup at each step.
In particular the stable term \(P\) of \(G_B\) is transitive on \(B\) and its sign on \(L\) is trivial.
The roots of unity of the splitting field form a cyclic group with abelian automorphism group, so \(P\) acts trivially on it.
Consequently \(p\mapsto p(x_0)/x_0\) is a homomorphism to that cyclic group and is trivial by perfectness.
Thus \(P\) fixes the actual number.
Choosing \(pW=g^{-1}W\) for \(g\in G_B\) reduces each image to one under \(G_W\), so \(J_0\le uq^2\).
At least one of the numbers \(2,3\) is independent of \(x_0\), since their classes are independent.
It adds no field degree.
AV12 with \(t=2\) gives the displayed factor \(33600\) and exponent \(36\), with right side \(O_C(D^{-1/2}(\log(3D))^{288}(\log\log D)^{36})=o(1)\).

Equality between two star lines or between a row and a column line propagates to a common line by the respective alternating actions.
Two equal row lines would now repeat a plane in any one column, and likewise for columns.
Thus the indicated two lines span each plane.

For each line family take the finite perfect lift inducing the natural \(A_n\).
Its difference space is the kernel of its average by \(v-Ev=|P|^{-1}\sum_{p\in P}(v-pv)\).
For orthogonal lines, transitivity determines every fixed vector from one coefficient, giving kernel dimension at least \(n-1\).
Otherwise transitivity on pairs gives \(0<c<1\) and transitivity on triples gives a single sign \(\epsilon\) of the triple product.
Orienting \(e_i\) for \(i>1\) so that \(\langle e_1,e_i\rangle=\epsilon c\) forces \(\langle e_i,e_j\rangle=\epsilon c\) for all distinct \(i,j\).
Preservation of these nonzero entries forces a common sign for each group element, trivial by perfectness.
The differences therefore include all \(e_i-e_j\).
On zero-sum coefficients the Gram form is \(1-\epsilon c>0\) times the Euclidean form, even when the full Gram matrix is singular.

In the square the row lift fixes each column line pointwise by perfectness.
Its average kills the row difference space and fixes the column span, whose dimension is at least \(n-1\) by the column lift.
Thus their sum is direct without assuming independence of the two full spans.
The spanning lines give the stated upper bounds.
Consequently \(r_B^2/b\) diverges in the natural case and tends to \(2\) and \(4\) in the edge and square cases, respectively.
This validates every fixed rank threshold strictly between \(2\) and \(4\).

### From a single edge block to the product bound

For transporters \(t_i:B\to B_i\), the edge permutation of a transition \(g:B_i\to B_j\) in these coordinates is induced by \(t_j^{-1}gt_i\in G_B\).
Faithfulness on pairs gives a unique permutation of letters, so composition is respected.
In this vertex image the kernel \(K\) of the component permutation has normal projection in each local group of index at most \(u!\).
As \(n\ge R/2>u+2\) eventually, \(n!/2>u!\).
Simplicity forces each projection to contain \(A_n\), and the projections of \(K'\) are exactly \(A_n\).

Forgetting the last coordinate of a subdirect product leaves either a full last-factor kernel or a graph of a surjection.
In the latter case exactly one earlier simple diagonal factor can map onto the last, since their images are commuting normal subgroups.
The v270 argument for \(n\ge9\) recovers the letters from the three-cycle subgroups via triples, pairs and stars, so these identifications also identify edge stabilizers.
Within a component the \(A_{n-2}\) on the complement of an edge fixes no other edge there.
Edges belonging to different diagonal factors have different stabilizers since a whole factor fixes one edge and moves the other in its orbit.
Hence a stabilizer equality class meets each linked component exactly once.
Normality of \(K'\) makes the class invariant under the full stabilizer of any one of its planes.
A link would give an orbit on other planes of size at most \(u-1<R\).
This rules out all links, including when there are several possible minimal block systems.

For each individual factor its perfect preimage lift fixes every vertex line in other components pointwise.
If \(E_i\) is the average for component \(i\), then \(I-E_i\) acts identically on its own difference space and kills each other one.
This proves directness without commuting lifts or a splitting of the group extension.
The planes cover all root classes, giving \(u(n-1)\le r\le un\).

Now v968 applies with component size \(n\ge10\), \(Q=81\), the independent vertex factors and at least two labels over every edge.
In the distinct-line calculation a zero coefficient needs one factor, equal magnitudes use both label patterns, and unequal nonzero magnitudes \(a>c\) allow successive whole signs on \(ij,kj,ki\) leaving \(a\pm c\ne0\) at \(i\).
The perfect lift on the remaining letters fixes the actual product by the same torsion argument.
It can reposition the at most two ordered auxiliary vertices, leaving at most three line signs to specify all original root images by power stability of \(y\).
This gives degree at most \(8un\) without presuming power stability of \(x\).
Thus \(h(x)\le3h(y)\) and \(0<m(x)\le24un\,h(y)\le24n r\,h(y)/(n-1)\).

### Both directions for the polynomial infimum

With the rank test and \(rh(y)\to0\), the last bound tends to zero.
The primitive integer minimal polynomial of each \(x\) has positive total logarithmic measure \([\mathbb Q(x):\mathbb Q]h(x)\), including its leading coefficient through the finite places.

Conversely, at each bounded degree the coefficient bounds at \(M\le2\) and the constant competitor \(2\) ensure attainment.
If the unrestricted positive infimum is zero there are strict decreases to zero in unbounded degree \(d\).
Below \(\log2\), strictness removes zero roots, the two extreme coefficients have modulus one, and additivity with multiplicities excludes reducibility by a lower-degree positive competitor.
After choosing the monic sign, Smy71 gives reciprocity below \(\log\theta_0\).
For a degree drop to \(F=\mathbb Q(\alpha^k)\), the extensions of any embedding of \(F\) have equal modulus on \(\alpha\).
The norm \(\gamma=N_{\mathbb Q(\alpha)/F}\alpha\) then satisfies \([F:\mathbb Q(\gamma)]m(\gamma)=\mu>0\), contradicting strictness even if \(m(\gamma)=\mu\).

Thus v270 and v274 apply to the uncompressed record with ceiling one, \(d=2un\) and \(u\ll(\log(3d))^{212}\), so \(n\to\infty\).
In v968 the even flips allow both signs independently by balancing at a third vertex.
In the oriented case the lifted cycles permute each selection naturally and both common signs occur.
Both lists include \(y=\alpha_i^2\alpha_j\) and \(z=\alpha_i\alpha_j^2\).
Any relation on at most four vertices omits a coordinate in each component and hence vanishes coefficientwise by v270.
Thus unequal listed vectors have nontorsion quotient, opposite vectors give actual inverses, and counting both orders gives \(q=8\) or \(4\).
This verifies power stability and reciprocity of the unit \(y\).

In the original splitting field an element fixing \(y\) must preserve its signed vector.
The two distinct magnitudes force both positions and both signs to be fixed, hence also \(z\).
Galois correspondence gives \(z\in\mathbb Q(y)\), so (1) holds.
The determinant \(3\) recovers the rational span of the two vertices from the two products, and the same support test separates every two distinct edges, including edges in different components.
Restriction onto the splitting group of \(y\) is surjective, and its kernel fixes all supports, so the resulting action on \(\Pi\) retains the component edge actions.

The stabilizer of one edge in \(A_n\) is transitive on adjacent edges and on disjoint edges separately, since spare letters allow parity correction.
A nonsingleton block within a component must contain a whole such neighbor set and, by translation, be closed under that adjacency at each of its members.
Disjoint edges have a common adjacent edge, and for \(n\ge5\) adjacent edges have an edge disjoint from both.
Thus both graphs are connected, giving minimality of the component.
There \(r_B\le n\) and \(n^2/\binom n2\to2\).
Finally \(D=qu\binom n2\), \(h(y)\le3\mu/(2un)\) and \(r\le un\) give \(m(y)\le6(n-1)\mu=o(\sqrt D)\) and \(rh(y)\le3\mu/2\).
This works for each fixed \(C,\delta\) in the statement, with no boundedness assumption on \(u\).

### Evidence and limits

I checked the fixed local selections and the earlier findings below at the interfaces used.
The pre-assessment prefixes of v968, v969 and C933 v35 match the SHA-256 digests in R2191, R2193 and R1890, respectively.
R2193 covers v969 under its pairing hypothesis.
The change of hypothesis, the new rank bounds and the passage to independent component actions are checked here.
The order of constants discussed in R2187 and R2188 concerns v966 (7), which is unused here.
I used the reviewed bounded-measure partition theorem for the original records only.

I found adequate source evidence for these uses.
I accept Smy08's normalization, published AV12 Corollary 1.6 on p. 359, Smy71's strict threshold on p. 169 and the stated finite-group and geometry inputs at the recorded statement and applicability level.
I used the local source inspections without independently auditing the external proofs or the classification behind them.
This review covers the fixed intermediate argument and its input interfaces, with no full-chain completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v974 statement](../../claims/Yin_C_G0345_v974.md#statement) | Full hypotheses, every minimal block, each fixed threshold between two and four, (2) and the two sequence formulations. |
| [Finding](#finding) | [C345 v974 canonical plane](../../claims/Yin_C_G0345_v974.md#canonical) | All transported pairs and both representatives, reversal, assigned fibers and relative degree. |
| [Finding](#finding) | [C345 v974 classification](../../claims/Yin_C_G0345_v974.md#transfer) | Replacement of the pairing, orbit counts, configurations, primitive actions, natural rank, (3) and incidence. |
| [Finding](#finding) | [C345 v974 common line](../../claims/Yin_C_G0345_v974.md#coincidence) | Signed projection, perfect subgroup, actual degree, two-height contradiction and distinct lines in cases 2 and 3. |
| [Finding](#finding) | [C345 v974 line ranks](../../claims/Yin_C_G0345_v974.md#local) | Both Gram cases, the averaging kernel, the row and column spaces and threshold separation. |
| [Finding](#finding) | [C345 v974 component actions](../../claims/Yin_C_G0345_v974.md#independence) | Transporters, kernel projections, diagonal exclusion by edge stabilizers, global rank and (2). |
| [Finding](#finding) | [C345 v974 infimum](../../claims/Yin_C_G0345_v974.md#return) | Both implications, actual field of the exchanged conjugate, distinct supports, minimality and uniform estimates. |
| [Finding](#finding) | [T2 v1 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted polynomial domain and both measure conventions only. |
| [Finding](#finding) | [Smy08 U001 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, all polynomial factors, finite places, degree conversion, height zero and coefficient bounds. |
| [Finding](#finding) | [Smy08 U001 source scope](../literature/Smy08/Yin_U001.md#smy08-u001) | arXiv v2, printed pp. 322–327, normalization inspection only. |
| [Finding](#finding) | [AV12 U002 Corollary 1.6](../literature/AV12/Yin_U002.md#product) | Published p. 359, individual absolute heights of independent numbers in the joint field, including the rational auxiliary factor. |
| [Finding](#finding) | [AV12 U002 inspection](../literature/AV12/Yin_U002.md#argument) | Height conventions, joint-degree applicability and limit of the source proof check. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton compression, independence up to sign and primitivity on a minimal block. |
| [Finding](#finding) | [C345 v264 lattice](../../claims/Yin_C_G0345_v264.md#block) | Finite integral images and injection modulo three, independently of the bounded-measure estimate. |
| [Finding](#finding) | [C345 v969 hypotheses](../../claims/Yin_C_G0345_v969.md#statement) | Pairing as the original input and exact outputs needed on each minimal block. |
| [Finding](#finding) | [C345 v969 planes](../../claims/Yin_C_G0345_v969.md#planes) | Ordered tuple counts, suborbit lower bound and intersection criterion. |
| [Finding](#finding) | [C345 v969 lifted configurations](../../claims/Yin_C_G0345_v969.md#arrays) | Growing rank, (4), uniform pair law, independent lifts and affine exclusion. |
| [Finding](#finding) | [C345 v969 factor actions](../../claims/Yin_C_G0345_v969.md#reductions) | Both projection types, graphs, order bounds and primitivity on a coordinate. |
| [Finding](#finding) | [C345 v969 almost simple actions](../../claims/Yin_C_G0345_v969.md#standard) | Bases, partitions, subset valencies and the two independent coordinate factors. |
| [Finding](#finding) | [C345 v969 subspaces](../../claims/Yin_C_G0345_v969.md#classical) | Translation families and frame counts with both choices of ambient action. |
| [Finding](#finding) | [C345 v969 odd orthogonal model](../../claims/Yin_C_G0345_v969.md#radical) | Projected fibers, stabilizer index, sections and the sixteen lifted points. |
| [Finding](#finding) | [C345 v969 natural action](../../claims/Yin_C_G0345_v969.md#rank) | The disjoint five-letter differences lie inside the selected block span. |
| [Finding](#finding) | [C345 v969 intersections](../../claims/Yin_C_G0345_v969.md#incidence) | Unconditional assertions for stars, rows and columns, including full stabilizer bounds. |
| [Finding](#finding) | [C345 v968 descent](../../claims/Yin_C_G0345_v968.md#statement) | Component size \(n\), actual fiber bound 81, no prescribed kernel and the three-factor conclusion. |
| [Finding](#finding) | [C345 v968 fiber spans](../../claims/Yin_C_G0345_v968.md#planes) | Root classes, independent tuples and dimensions of edge and incident spans. |
| [Finding](#finding) | [C345 v968 perfect lifts](../../claims/Yin_C_G0345_v968.md#rank) | Derived preimages of individual alternating groups and pointwise fixation of invariant planes. |
| [Finding](#finding) | [C345 v968 star lines](../../claims/Yin_C_G0345_v968.md#stars) | Identification of the equivariant intersection used to isolate a vertex. |
| [Finding](#finding) | [C345 v968 signed products](../../claims/Yin_C_G0345_v968.md#projection) | Common-line projection and cancellation for all ordered coefficient magnitudes. |
| [Finding](#finding) | [C345 v968 actual images](../../claims/Yin_C_G0345_v968.md#degree) | Torsion character, repositioning auxiliary vertices, at most eight images per vertex and total measure. |
| [Finding](#finding) | [C345 v968 record construction](../../claims/Yin_C_G0345_v968.md#forward) | Both sign lists, powers, field restriction, degree and estimates (6) and (7). |
| [Finding](#finding) | [C345 v268 simple factors](../../claims/Yin_C_G0345_v268.md#normal) | Coset action and subdirect induction for nonabelian simple factors, with no imported valency threshold. |
| [Finding](#finding) | [C345 v268 partition graph](../../claims/Yin_C_G0345_v268.md#standard) | Matched transpositions and the logarithmic valency bound used through v969. |
| [Finding](#finding) | [C345 v270 bounded-measure theorem](../../claims/Yin_C_G0345_v270.md#statement) | Ceiling one on the original records and large uncompressed degree. |
| [Finding](#finding) | [C345 v270 kernel and letters](../../claims/Yin_C_G0345_v270.md#partition) | Original partition size and action, kernel projections and the automorphism argument for alternating groups. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | Support on entire blocks, signed representatives and independence of up to four vertex classes. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment among all integer polynomials, monic reciprocal units, norm descent and strict decreases to zero. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Input hypotheses for the two possible sign actions on large reciprocal records. |
| [Finding](#finding) | [C345 v274 supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even sign changes or transported selections with natural alternating action. |
| [Finding](#finding) | [C345 v274 selections](../../claims/Yin_C_G0345_v274.md#fields) | The selected roots and inverse selection over one component, as used in v968. |
| [Finding](#finding) | [C345 v966 sampling](../../claims/Yin_C_G0345_v966.md#arrays) | Projection identity (8), prime-field frames (9) and the Gram argument adapted in v969. |
| [Finding](#finding) | [C345 v966 factor estimates](../../claims/Yin_C_G0345_v966.md#simple) | Order and graph method with the changed lower bound in v969. |
| [Finding](#finding) | [C345 v966 incidence counts](../../claims/Yin_C_G0345_v966.md#classical) | Least degree, outer index and image choices above the common hyperplane. |
| [Finding](#finding) | [C345 v966 translation families](../../claims/Yin_C_G0345_v966.md#geometry) | Single spaces, companions, formed spaces, orbit sizes and refinements. |
| [Finding](#finding) | [C345 v966 projection](../../claims/Yin_C_G0345_v966.md#radical) | Singleton identification, radical dimension and the number of sections only. |
| [Finding](#finding) | [C345 v269 field conventions](../../claims/Yin_C_G0345_v269.md#degrees) | Natural module dimension, field size and outer-automorphism estimate. |
| [Finding](#finding) | [C345 v269 subspace families](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear shears, isometries, commutators and graph counts inside simple orbits. |
| [Finding](#finding) | [C345 v269 quadratic forms](../../claims/Yin_C_G0345_v269.md#refinements) | Refinement translations and the symplectic quotient of the odd-dimensional model. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 U001 edition](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and extent of primary inspection. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Endpoint qualification and nonzero constant coefficient in the use of reciprocity. |
| [Finding](#finding) | [GK00 U001 generation](../literature/GK00/Yin_U001.md#two-generators) | Theorem I and corollary, pp. 744–745, automorphism order bound for a nonabelian simple group. |
| [Finding](#finding) | [LS99 U001 Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) | Primitive almost simple action and the bounded-base alternative. |
| [Finding](#finding) | [LS99 U001 classical list](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, including linear pairs and the even symplectic cases. |
| [Finding](#finding) | [LS99 U001 faithful degree](../literature/LS99/Yin_U001.md#least-degree) | Page 501 and the conversion to the natural module field. |
| [Finding](#finding) | [Byo15 U001 outer order](../literature/Byo15/Yin_U001.md#classical-outer) | Section 5, uniform classical index including field, graph and diagonal factors. |
| [Finding](#finding) | [Tay92 U001 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 for zero ambient radical, with the derived subgroup obtained separately. |
| [Finding](#finding) | [Tay92 U001 orthogonal groups](../literature/Tay92/Yin_U001.md#orthogonal-index) | Large-dimensional index bound and odd-dimensional identification in even characteristic. |
| [Finding](#finding) | [Tay92 U001 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Growing totally singular spaces, including the complement used over a projected subspace. |
| [Finding](#finding) | [R2193 v1 finding](Yin_R_G2193_v1.md#finding) | Fixed v969 plane action, configurations and incidence under the original pairing assumption. |
| [Finding](#finding) | [R2191 v1 finding](Yin_R_G2191_v1.md#finding) | Fixed v968 scalar descent, sign alternatives and (6)–(7) for strict records. |
| [Finding](#finding) | [R1890 v1 finding](Yin_R_G1890_v1.md#finding) | C933 v35 record argument (9), including the exact norm multiplicity. |
| [Finding](#finding) | [R562 v264 finding](Yin_R_G0562_v264.md#finding) | Power-stable labels and the integral congruence kernel. |
| [Finding](#finding) | [R562 v268 finding](Yin_R_G0562_v268.md#finding) | Simple factors, proper projections and the diagonal induction. |
| [Finding](#finding) | [R562 v269 finding](Yin_R_G0562_v269.md#finding) | Scope of classical geometry, field conventions and symplectic projection. |
| [Finding](#finding) | [R562 v270 finding](Yin_R_G0562_v270.md#finding) | Independent alternating factors, automorphisms and the whole-block relation test. |
| [Finding](#finding) | [R562 v274 finding](Yin_R_G0562_v274.md#finding) | Double flips, supported cycles and intrinsic orientations. |
| [Finding](#finding) | [R2187 v1 finding](Yin_R_G2187_v1.md#finding) | v966 affine samples and classical models, with the separate caveat on (7). |
| [Finding](#finding) | [R2188 v1 finding](Yin_R_G2188_v1.md#finding) | v966 projected columns and geometry, including the limits of the constants observation. |
