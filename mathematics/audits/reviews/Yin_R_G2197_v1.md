---
author: Yin
---

# Independent review of faithful row actions and the degree of the endpoint product

## Finding

At 2026-12-26T17:09 UTC I found **no unresolved gap in the full statement and argument of [C345 v973](../../claims/Yin_C_G0345_v973.md#statement)** under the stated hypotheses.
The finite conclusion gives a complete directed bipartite graph over each allowed arc of the graph of blocks.
The arithmetic conclusion includes the actual degree bounds in (4), with the possible loss in (11).
The formal example attains the upper orbit bound and rules out the proposed inference of small total cost from the listed formal data alone.
It supplies no arithmetic realization.
This is an intermediate proof review and makes no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I was the isolated Codex reviewer, with no role in developing or repairing the proof.
I checked the entire 48,513-byte working candidate with SHA-256 `A357A15E8FAC27D2BFE2D23CA764F39E15D4ED1E6E7EBF7E9552D6D66AE7DF5F`, through the final scope of the test.
The assignment identified questions to challenge and mentioned the status of v969, and the candidate itself identifies earlier reviews of inputs.
I used neither v969 nor its review.
I formed my initial findings from v973 and the mathematical passages of its actual inputs before opening the selected decisions, earlier findings and supplementary source inspection records.
I used no development discussion, author defense, drafts or global summaries.

### Passage to an induced primitive group

For large degree, the two commutators in the candidate prove simplicity of the alternating group.
The first has support of size at most six and is nonidentity because the two triple supports differ.
For the second, \((j\,s\,t)(i\,t\,s)\) cycles \(i,j,s\) and fixes \(t\), and the required spare fixed letters exist.
Conjugacy of three-cycles follows by correcting parity off the support.
A permutation preserving every triple as a set fixes each letter by intersecting the triples containing it.

The inverse image of the row alternating group gives a subgroup mapping onto \(A_b\).
Faithfulness on rows makes the finest partition kernel trivial.
For two successive partitions of the rows, an invariant block system inside a coarse part transports independently of the choice of transporter, by invariance under the full part stabilizer.
Maximality therefore gives primitive induced groups.
Restriction maps the group fixing each coarser part into the product of those primitive groups.
Its kernel consists precisely of the elements fixing each finer part.
If \(U\) maps onto \(A_b\) and \(K\) is normal in the ambient group, the image of \(U\cap K\) is normal in \(A_b\).
Surjectivity there gives a section in \(K\), and triviality gives one in \(UK/K\).
Applying this first along the kernels and then to coordinate projections of a product locates the section in an actual primitive constituent \(J\).
This works for subgroups of the product and requires no composition-factor assertion about \(G\).
The order forces \(n\ge b\), so \(ts=u/n\le u/b=b^{o(1)}\).

For a minimal normal \(M\) of \(J\), primitivity gives transitivity and hence \(|C_J(M)|\le n\).
The generator bound in v973 would give \(\log |J|=O(\log^2 n)\) for \(|M|\le n^2\), contradicting \(\log |J|\gg b\log b\).
This disposes of regular and abelian \(M\).
The distinct conjugates of a minimal normal subgroup of \(M\) commute, generate \(M\) and are centerless, so each intersects the product of the others trivially and is simple.
Since \(J=MJ_o\), the point stabilizer permutes the factors transitively.

With full projections, removing a coordinate in a subdirect product leaves either a full kernel in that factor or the graph of a surjection from the remaining diagonal factors.
Only one can map nontrivially, by normality and commutation of their images.
A singleton diagonal in \(M_o\) would force every factor into \(M_o\).
Thus the full case gives \(|M_o|\le |M|^{1/2}\), contrary to \(|M|>n^2\).
With proper projections their product \(P_0\) satisfies \(P_0J_o\cap M=P_0<M\), so maximality forces \(P_0=M_o\).
For \(j\ge2\) the resulting product of coset spaces gives \(\log |J|\le j a\log a+j\log j=O(\sqrt n\log^2 n)=o(b\log b)\).
The remaining simple nonregular \(M\) has trivial centralizer, since a transitive centralizer would force \(M_o=1\).

LS99 Theorem 1.3 now applies to this faithful primitive almost simple action.
An ordered base of bounded length would bound the order by a fixed power of \(n\).
For subsets of size at least two after complementation, \(m=O(\sqrt n)\).
For partitions, the \(2^{c-1}\) choices per matched pair of parts account exactly for complementing the choices.
Even permutations reach all these partitions since a transposition inside an original part corrects parity.
Thus \(\log n\ge (m/6)\log 2\).
Both bounds on \(m\) contradict the required order.
For every classical exception the least faithful degree bounds this very action, including the linear pairs and the orthogonal stabilizers in even characteristic.
Writing \(Q\) for the module field size gives \(n\ge Q^{d/4}\) outside fixed exceptions, allowing \(Q=q^2\) for unitary groups.
Consequently \(d^2\log Q=O(\log^2 n)\), and applying the elementary automorphism bound to the socle gives \(\log|J|=O(\log^4 n)\).
The finite exceptions have bounded order.
Only the natural action or its complementary copy survives.

### Kernels, repeated stabilizers and directions

The finer kernel \(K\) embeds in \(S_s^{tn}\) and has no \(A_b\) section.
The normal image of \(K\cap G_R\) on \(R\) therefore intersects \(A_b\) trivially and centralizes it, so is trivial.
For \(P\in R\) this gives \(K_P=K\cap G_R\) and \(|KP|\le s\).
The orbit is \(G_P\)-invariant, so (1) excludes every point in it other than \(P\).
Faithfulness on \(\Pi\) kills \(K\).

Each projection of the coarse kernel \(F\) is normal of index at most \(t!\) in its induced group, hence contains \(A_n\).
The sign kernels give \(N=F\cap A_n^t\) normal in \(G\), with \([G:N]\) dividing \(2^t t!\).
The projections of \(F'\) contain \(A_n\), so \(N\) is subdirect, a product of simple diagonals and perfect, whence \(N=F'\).
I checked the relabeling argument in v270.
For \(n\ge9\) the centralizer ratio \(3^{j-1}j!(n-3j)!/(n-3)!\) is below one for \(j\ge2\) disjoint three-cycles.
Thus automorphisms preserve the cyclic subgroups generated by three-cycles.
For two distinct supports with intersection size \(i\), the \(\binom{n-6+i}{3}\) triples disjoint from both distinguish \(i=0,1,2\).
The largest cliques of triples meeting pairwise in two letters recover pairs, and the largest intersecting families of pairs recover letters.
Faithfulness on triples gives the claimed relabeling, unique by the trivial centralizer.
This makes transport compatible with composition even across linked coordinates.

At a finer part above \(v\), all the factors of its \(N\)-stabilizer, including \(A_{n-1}\), are too large to act nontrivially on the \(s\) rows there.
Thus \(N_R\) equals that stabilizer.
Its image in the row action has index at most \(2^t t!<b!/2\) and is perfect, so equals \(A_b\).
Exactly one simple factor maps isomorphically to this image.
Equality of orders gives \(n-1=b\) for the factor fixing \(v\), or \(n=b\) for a different factor.
Relabeling identifies the second letter in either case.

The pointwise stabilizer of \(v,w\) in \(N\) is exactly \(N_P\), and the remaining alternating actions fix no further letter.
Accordingly equal stabilizers detect the unordered pair, even across different copies of a row letter.
There are at most \(ts\) rows per first letter and at most one point in a row for a specified second letter.
The full equality class has size at most \(2ts\le 2u/b\) and is \(G_P\)-invariant.
By (1) it is a singleton.
Within one factor the double transposition exchanging \(v,w\) and two spare letters would give a different first letter with the same stabilizer.
Across factors the independent groups fill the entire ordered rectangle, so the singleton test excludes both repeats and the opposite arc.
The \(N_R\)-orbit fills precisely the row stated in (2).

The group acts transitively on the coarser parts and hence on the diagonal factors.
Point transitivity gives arc transitivity.
Counting both ends gives the common \(k\), with \(2k\le\ell-1\), \(u=\ell k b\) and \(|\Pi|=\ell k b^2\).
Faithfulness on edges gives faithfulness on vertices and the block action gives \([G:N]\mid 2^\ell\ell!\).
Commuting with \(N\) preserves every point stabilizer in \(N\), so fixes every point.
A normal subgroup of \(N\) contains each factor to which it projects nontrivially, by commutators with that factor.
Factor transitivity makes \(N\) minimal normal in \(G\), and a normal subgroup disjoint from \(N\) centralizes it.
This proves uniqueness and excludes nontrivial normal \(p\)-subgroups of \(G\).

### From actual roots to vertex lines

The conjugates of \(y^a\) are the distinct \(a\)-th powers of the conjugates of \(y\).
Thus power stability is precisely injectivity of the class map on \(\Omega\).
A dependence of two nonzero classes gives equal powers up to torsion, and the common positive height forces equal absolute exponents.
This proves independence for distinct labels.
Merging equal spans still gives an equivariant map with spanning fibers, and the proof works for the more general surjection in the statement.

Transitivity restricts to the assigned roots over each plane.
Their classes generate a free lattice of rank two.
Trivial action on that lattice fixes every assigned root, even if other roots might lie in the same geometric plane.
For a prime-order element \(I+3^aT\) in the congruence kernel with \(T\) nonzero modulo three, the linear term in the power survives modulo \(3^{a+1}\) for primes other than three and modulo \(3^{a+2}\) for three.
Hence the finite lattice image injects modulo three, giving \(2\le q\le 3^4\).

Clearing denominators and killing torsion identifies rational independence with multiplicative independence.
The degree of the field generated by an ordered tuple counts its images since each embedding extends to the splitting field.
For two distinct planes choose three independent generators from their assigned roots.
Both fibers occur and the positions are fixed in advance.
Writing \(s_0=|G_P Q|\), the bound \(J_3\le|\Pi|s_0 q^3=Dq^2s_0\) allows arbitrary motion in both fibers.
With \(h(y)\le C/\sqrt D\), (6) at \(j=3\) and \(J_3\le D^3\) gives (7) with exponent \(144\).
The resulting \(D^{1/2-o(1)}\) lower bound beats \(2u/b=D^{o(1)}\) uniformly.
Also \(u=b^{1+o(1)}\), so the finite result gives \(\ell k=u/b\).

An image of the first edge leaves at most \(2\cdot 2kb\) choices for the second incident edge, counting both directions.
A rank-four sum would give \(J_4\le 4Dkbq^3\), hence \(J_4h(y)^4\le4C^4u q^3/D=D^{-1/2+o(1)}\).
The exponent \(400\) on the logarithmic factor in (6) cannot offset this decay.
Distinct incident planes therefore meet in a line.
The incident lattice image surjects onto the incident edge action, which contains the target alternating group of an outgoing row.
Its order is at least \(b!/2>3^9\) eventually, excluding dimension at most three.

Two of the planes span a three-space.
An incident plane outside that space exists by the dimension bound and meets both initial planes, so its intersection with the space is exactly their common line.
Any incident plane missing that line lies in the three-space by its two distinct intersection lines and would meet the outside plane trivially.
This proves a common rational line for the entire incident family, equivariant by intrinsic intersection.

### Signs, actual field degree and distinctness

An edge stabilizer fixes both endpoints individually.
In the averaged inner product it acts by signs on the source line and its orthogonal complement in the real edge plane, even before the endpoint lines have been distinguished.
Both components of each assigned class are nonzero by transitivity and spanning.
Thus the sign image acts freely and transitively on the fiber of classes, of size \(q=2\) or \(4\).
Independence requires opposite signs for some element.
Equation (8) doubles the nonzero source component using integral exponents.
For \(q=2\) the signs determine the two actual factor images.
For \(q=4\) the choice \((+,-)\) interchanges the actual factors since its square fixes the class of \(z\) and hence \(z\).
The sign kernel also fixes the factors, giving \(|H_e x|\le2\) in both cases.
The count uses power stability for \(y\) alone.

Every derived term of \(\pi^{-1}(A)\) surjects onto the perfect \(A\), so the stable term \(P(A)\) is a perfect lift.
When it preserves \(L_v\) its sign there is trivial.
Its action on the finite cyclic \(\mu(L)\) is trivial as well, since the automorphism group is abelian.
Consequently \(p\mapsto p(x)/x\) is a homomorphism to \(\mu(L)\) and vanishes by perfectness.
This fixes \(x\) itself.
When \(G_e\) normalizes \(A\), the subgroup \(\pi^{-1}(G_e A)\) equals \(H_eP(A)\) since \(\ker\pi\subset H_e\).
Its orbit on \(x\) is just \(H_e x\).
For \(A=\operatorname{Alt}(B_c)\), the target block is preserved by \(G_e\), and transitivity of \(A\) on the row gives \(G_e A=G_R\).
This gives \(d_x\le 2u\) by counting cosets without assuming that \(\pi\) splits.

A coincidence in one block propagates by double transitivity.
Across blocks, varying the first vertex alone has the same effect.
All lifts of \(N\) would then preserve the common line and (10) would give \(d_x\le2|\Pi|/b^2=2\ell k=D^{o(1)}\).
Two independent conjugates of \(x\) would contradict (6), since its right side at \(j=2\) is at most
\[
  4C^2d_x^2 D^{-1}\big(33600\log(3d_x^2)\big)^{36}=o(1).
\]
Otherwise equal heights leave at most the two classes \(\pm[x]\).
For common class size \(f\), products over the classes have distinct images because equality up to torsion of two products would identify their underlying classes.
Each product has height \(f h(x)\), so compression gives degree \(d_x/f\le2\) with the same positive measure, at most \(4C\ell k/\sqrt D\).
The primitive coefficients are bounded by \(4\exp(1)\) once the measure is at most one, precluding this limit.
Both exclusions are uniform.
Thus the lines are distinct, and the opposite signs identify the second endpoint line as the other eigenspace, orthogonal to the first.

### Rank, normal subgroups and cost

The vertex lines span the real extension of \(V\).
The sign action of \(\ker\pi\) there is faithful since fixing every spanning vector fixes all root classes, then all roots, then the splitting field.
It embeds the kernel into a product of groups of order two.
All normal \(p\)-subgroups of \(H\) map trivially into \(G\), proving the claimed assertions for every prime.

On a block of rank \(d\), transitivity on subsets makes every \(d\) columns independent.
Projection of the relation space \(I\) of all \(b\) columns onto any \(b-d\) coordinates is injective by independence on the complement, hence bijective.
If \(2\le d\le b-2\), the signed action on the formal basis induces the same permutation on the restricted dual coordinate lines.
The smaller configuration then has rank \(j\le b/2\) with every \(j\) points independent.
Its projective points are distinct and any \(j+1\) form a frame.
Fixing the frame forces a diagonal map in the first \(j\) columns to be scalar by the last column's nonzero entries.
A lifted three-cycle on the remaining letters contradicts this, so \(\dim I\le1\).

The perfect lift of the block factor fixes each outside vector by triviality of its sign character.
Its fixed space in the formal block coordinates has dimension at most one by transitivity.
The block contribution of any global relation is fixed because it is the negative of the fixed outside contribution.
If \(I\ne0\), perfectness fixes this line pointwise, so it exhausts the fixed space.
Averaging lifts then gives zero fixed space in the quotient, forcing the restricted coefficient vector into \(I\).
If \(I=0\), injectivity of the column map makes that coefficient vector itself fixed.
The absolute coefficients are constant there.
One omission per block therefore gives \(\ell(b-1)\) independent vectors and all \(\ell b\) vectors span.
This proves (3), independence on any four distinct vertices eventually, the two intersection assertions and exclusion of an assigned root from every other plane.
Rational ranks agree with the real ranks by minors.

The conjugates of \(x\) visit exactly \(\ell b\) distinct lines.
On each rational line equal positive heights allow at most two classes, opposite when both occur, so transitivity gives a common \(w\in\{1,2\}\) and uniform class size \(f\).
Thus \(d_x=wf\ell b\) and \(wf\le2k\).
If \(y^{-1}\) is conjugate to \(y\), every label has two roots and \(q=4\).
For \(q=4\) the sign change on the source gives \(w=2\), hence \(f\le k\).
Class compression preserves total measure by the preceding calculation.

The absolute height inequalities give \(h(x)\le2h(y)\), and a signed product of units is a unit.
Using \(D=q\ell k b^2\), I obtain
\[
  0<m(x)\le 2wf\ell b\,h(y)\le4u h(y)=\frac{4m(y)}{qb},
  \qquad
  2wf\ell b\,h(y)\le\frac{2wfb}{b-1}r h(y).
\]
Since \(u=k\ell b\le kb r/(b-1)\), these give (4) and (11).
Thus \(k r h(y)\to0\) suffices for positive total measures tending to zero, as does \(r h(y)\to0\) with bounded \(f\).
Squaring the rank bounds gives the factors \((1-1/b)^2\) and \(1\) multiplying \(\ell/(qk)\) in \(r^2/D\).
Thus the square-root rank bound controls \(\ell/k\) while permitting unbounded \(k\) at the level of these estimates.

### Exclusion of bounded covers

There are exactly two labels per plane, from two independent classes for \(q=2\) or the four signs modulo simultaneous negation for \(q=4\).
The directed edge stabilizer has two distinct orbits of size \(b-1\) obtained by varying just the source or just the target within its block.
Each is invariant because the endpoints are fixed separately.
Every other edge has a new endpoint, which the corresponding alternating factor can move to at least \(b-1\) letters while fixing the original edge.
Hence these are orbits of minimum off-point size.

Suppose the same acting group gives a second equivariant map from labels to unordered edges as specified, with fibers bounded by \(M\).
The at most two edges related to a fixed plane through its labels lead back to at most \(2M\) planes.
This set is invariant under the full preimage of the plane stabilizer and contains the plane, so is eventually a singleton.
Thus each unordered edge determines a plane and at most two unordered edges give the same plane.
This uses neither equality of the two action kernels nor constancy of the original edge map on a plane.

For bounded \(m\ge3\), all graphs meeting one such fiber give at most \(2\binom m2\) planes in a stabilizer-invariant set.
There are at least two since a single graph has more than two edges.
For \(m\to\infty\), the unordered edge stabilizer has one orbit of \(2(m-2)\) neighbors, using even permutations fixing both endpoints and an even permutation exchanging them.
There are \(\binom{m-2}2\) disjoint edges in the same graph in a single orbit, and an orbit outside contains at least \(\binom m2\) edges by independence.
Both counts are larger for \(m\ge8\).
An invariant fiber of size at most two through an edge must be a singleton, giving an equivariant bijection that would preserve the number of minimum off-point orbits.
This contradicts the directed count.
These cases also exclude a sequence with varying \(m\) by passage to a subsequence.
The comparison retains the incidence requirement in v968 and makes no inference from a pairing alone.

### Formal example

In each free block the relation lattice is generated by the primitive all-ones vector.
A difference supported on at most four letters vanishes in the quotient only for the zero list.
Thus free images recover signs and endpoints, with direction fixed by the layers, and positive powers preserve the root orbit size.
The two labels span exactly the indicated plane.
Sums yield \(2(e_v+c\delta)\), and varying \(c\) gives \(2\delta\), generating the full torsion summand for odd \(p\).
These sums also span the free quotient rationally, giving \(r=4p(b-1)\).

In (13) the correction on a block sum vanishes since \(p\mid b\).
The induced maps on the torsion subgroup and free quotient are invertible, and the finite signed permutations admit only finitely many torsion corrections.
For the source term the coefficient of \(\delta\) is \(\epsilon_{i+1}t_{i+1}+\lambda c=\epsilon_{i+1}c'\).
At the target it is \(\epsilon_i t_i+\lambda a=\epsilon_i a'\) by period two, including the wraparound.
Layer rotation and the independent letter permutations preserve the lists.
For fixed \(\lambda\), the two signs prescribe root signs and the two translations independently prescribe the block images.
This gives root transitivity, and varying \(\lambda\) realizes all automorphisms on the indicated cyclic torsion.
Simultaneous negation can fix the vertices.
Fixing all rows fixes every source vertex and hence every plane, proving faithfulness for the permutation image.
The target alternating factor acts in the row.

There are \(4p^2\) arcs, \(4p^2b^2\) planes and \(D=16p^2b^2\) roots.
Since \(\log D\sim 2p\log 2\), the minimum off-point size \(b-1\) is of order \(\sqrt D/\log D\) and eventually exceeds \(8p^2=2u/b\).
Both \(u\) and \(b\) are \(D^{1/2+o(1)}\).
For \(X\) the displayed list in the candidate is stable, and the opposite-parity translation and sign range freely after the target vertex is set.
The free quotient separates the \(4pb\) vertices and both signs, and multiplication by two is injective on the \(p\) twists.
This gives exactly \(8p^2 b=2u\) images with \(f=p=k\) and \(w=2\), also for the other endpoint.

Centering removes precisely the constant lists and commutes with the signed block permutations.
The centered absolute sum of one coordinate is \(2(1-1/b)\).
Consequently \(H_*(Y)=H_*(X)=2/(p^2 b)\), giving \(M_*(Y)=32b\), \(M_*(X)=16\), \(\sqrt D H_*(Y)=8/p\) and \(rH_*(Y)=8(b-1)/(pb)\).
For a nonconstant integral block the centered absolute sum is at least the range, hence at least one.
Centering prevents distinct permutations from being identified by a constant shift unless their lists agree.
A value of multiplicity \(a\) gives at least \(\binom ba\) images by subset transitivity.
Two nonconstant blocks give at least \(b^2\) images.
A single one with \(2\le a\le b-2\) gives at least \(\binom b2\), and all distinct entries give \(b!/2\).
The weakest of these bounds divided by \(2(1-1/b)p^2 b\) gives \(b/(4p^2)\to\infty\).

The remaining case is \(Z=m e_v+d\delta\), \(m\ne0\).
The \(4pb\) vertex choices give cost at least \(4|m|/p\), sufficient when \(p\mid m\).
Otherwise the translation at the other parity changes the torsion coefficient bijectively through all residues at each fixed vertex and sign, even with the original \(d\delta\).
This gives cost at least \(4|m|\).
Thus every element of positive norm satisfies the claimed lower bound, including all integral monomials of positive norm.

For independent root tuples at least \(j\) vertices occur.
When \(2\le j\le b/2\), prescribing images of \(j\) selected vertices leaves two spare letters per block for parity, and the ordered root images recover all prescribed images.
Thus \(J_jH_*(Y)^j\ge p^{-2j}\).
Since \(\log(3J_j)\ge j\log(b/2)\) and \(\log(b/2)\sim p\log 2\), the parenthesis in (6) exceeds \(p\) uniformly and the exponent exceeds \(2j\).
For \(j>b/2\) the logarithm of the full correcting factor is at least \(j^4\), exceeding \(j\log(1/H_*(Y))=O(j\log b)\) uniformly.
This checks the numerical inequalities on the specified tuples only.
The chosen norm and torsion action give no absolute heights or number fields realizing them.

### Source evidence and scope

I accept the external inputs for these uses on the retained statement and applicability evidence.
Smy08 U001 records the height normalization from arXiv:math/0701397v2, including the leading coefficient via finite places, invariance under field extension and positivity for nonzero nontorsion inputs.
Inversion follows by reversing the primitive polynomial, and the local formula gives the product and power inequalities.
AV12 U002 records the published height conventions on pp. 355–356 and Corollary 1.6 on p. 359 for the product of individual absolute heights in a field of absolute degree \(J_j\).
The factor is \((1050j^5\log(3J_j))^{j^2(j+1)^2}\) in (6), and replacing \(J_j\) by an upper bound increases the right side there.
LS99 U001 records the journal subspace definition on pp. 497–498, Theorem 1.3 on pp. 499–500, the group invariant on p. 501 and the field convention on p. 508.
I used the cited local source evidence and the applicable passages of the earlier reviews.
I did not reopen the original publications or independently audit the external proofs, their classification inputs or the derivation of the height constants.

I checked the six selected local decisions and the prior findings below at the indicated interfaces after my initial mathematical assessment.
The order bound (5) supplies the exclusions here independently of earlier bounded-measure or sub-square-root hypotheses.
The order-of-constants issue recorded for v966 concerns its earlier orbit estimate, unused here.
The first 22,949 bytes of v968 match the digest in R2191.
Its strict-record construction and equivalence concern the unordered-edge family only.
I checked the adaptations in v973 directly and used no earlier finding as a review of this candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v973 scope](../../claims/Yin_C_G0345_v973.md#origin) | Question, provenance of the adaptations and limits of the example. |
| [Finding](#finding) | [v973 statement](../../claims/Yin_C_G0345_v973.md#statement) | Both sets of hypotheses, the more general plane map, (1)–(4), descent, exclusion of covers and formal scope. |
| [Finding](#finding) | [v973 sections](../../claims/Yin_C_G0345_v973.md#section) | Simplicity, primitive chain, extension and product argument for subgroup quotients, and (5). |
| [Finding](#finding) | [v973 primitive group](../../claims/Yin_C_G0345_v973.md#primitive) | Minimal normal subgroup, both projection cases, order bounds and all exceptional actions. |
| [Finding](#finding) | [v973 kernels](../../claims/Yin_C_G0345_v973.md#normal) | Finer kernel, projections, index, diagonal identifications, row action and the two factor choices. |
| [Finding](#finding) | [v973 edges](../../claims/Yin_C_G0345_v973.md#edges) | Equal stabilizers, the two orientations, multiplicity, row and arc counts, faithfulness and normal subgroups. |
| [Finding](#finding) | [v973 orbits](../../claims/Yin_C_G0345_v973.md#orbits) | Power stability, lattice bound on assigned roots, joint absolute degree and uniform (6)–(7). |
| [Finding](#finding) | [v973 incident edges](../../claims/Yin_C_G0345_v973.md#stars) | Four-root count in both directions, rank of the incident span and common rational line. |
| [Finding](#finding) | [v973 signed product](../../claims/Yin_C_G0345_v973.md#projection) | Free sign orbit, possible fiber sizes, integral exponents and the actual two-image bound (8)–(9). |
| [Finding](#finding) | [v973 degree](../../claims/Yin_C_G0345_v973.md#degree) | Perfect lifts, action on roots of unity, coset argument (10) and the target factor. |
| [Finding](#finding) | [v973 distinct lines](../../claims/Yin_C_G0345_v973.md#distinct) | Both collision cases, small-degree contradiction, class products, orthogonality and components. |
| [Finding](#finding) | [v973 rank](../../claims/Yin_C_G0345_v973.md#rank) | Kernel on roots, normal prime-power subgroups, dual frame, global signed relations and all plane intersections. |
| [Finding](#finding) | [v973 cost](../../claims/Yin_C_G0345_v973.md#cost) | Degree and height in (4) and (11), reciprocal case, rank ratio, class compression and limits of descent. |
| [Finding](#finding) | [v973 bounded covers](../../claims/Yin_C_G0345_v973.md#comparison) | Two labels, invariant relation, minimum off-point orbits and all common complete graph sizes at least three. |
| [Finding](#finding) | [v973 formal group](../../claims/Yin_C_G0345_v973.md#example) | Layers, rows, free quotient, four signed roots (12), pairing, span and torsion generated. |
| [Finding](#finding) | [v973 formal action](../../claims/Yin_C_G0345_v973.md#action) | Automorphisms in (13), period two, transitivity, row faithfulness, torsion action and parameters. |
| [Finding](#finding) | [v973 formal orbit](../../claims/Yin_C_G0345_v973.md#twists) | Full list for either endpoint, distinctness, orbit size, classes and twists. |
| [Finding](#finding) | [v973 formal norm](../../claims/Yin_C_G0345_v973.md#norm) | Centering, (14), normalized costs and the exhaustive positive-norm bound, including arbitrary twists. |
| [Finding](#finding) | [v973 formal test](../../claims/Yin_C_G0345_v973.md#test) | Uniform root tuple inequalities in both ranges and absence of an arithmetic realization. |
| [Finding](#finding) | [v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Equal-height independence and the degree and height of a class product, also for nonunits. |
| [Finding](#finding) | [v264 integral images](../../claims/Yin_C_G0345_v264.md#block) | Torsion-free congruence kernel at three and faithfulness on the actual assigned roots. |
| [Finding](#finding) | [v264 sections](../../claims/Yin_C_G0345_v264.md#permutations) | Subgroup quotient convention and preservation of section exclusion by extensions and products. |
| [Finding](#finding) | [v268 normal subgroups](../../claims/Yin_C_G0345_v268.md#normal) | Simple factors, stabilizer projections, product of coset spaces, subdirect induction and centralizers. |
| [Finding](#finding) | [v268 partitions](../../claims/Yin_C_G0345_v268.md#standard) | Complementary exchanges and the lower degree for equal-sized partitions. |
| [Finding](#finding) | [v269 classical degree](../../claims/Yin_C_G0345_v269.md#degrees) | Matrix order bound and least faithful degree with the natural module field. |
| [Finding](#finding) | [v270 relabeling](../../claims/Yin_C_G0345_v270.md#partition) | Automorphisms of alternating groups in degree at least nine and transport of stabilizers. |
| [Finding](#finding) | [v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | Dual signed configuration, frame argument and perfect lifts in global relations. |
| [Finding](#finding) | [v966 primitive reduction](../../claims/Yin_C_G0345_v966.md#simple) | Structural case split and exceptional actions only. |
| [Finding](#finding) | [v968 unordered family](../../claims/Yin_C_G0345_v968.md#statement) | Exact label and vertex action assumptions for the comparison. |
| [Finding](#finding) | [v968 tuple bounds](../../claims/Yin_C_G0345_v968.md#planes) | Joint degrees via assigned roots on incident edges, with new counts in v973. |
| [Finding](#finding) | [v968 common line](../../claims/Yin_C_G0345_v968.md#stars) | Lattice image and the line forced by pairwise intersection and span of dimension at least four. |
| [Finding](#finding) | [v968 signs](../../claims/Yin_C_G0345_v968.md#projection) | Two-sign calculation for a stabilized line in an edge plane. |
| [Finding](#finding) | [v968 perfect lift](../../claims/Yin_C_G0345_v968.md#degree) | Fixing a product through its class and the action on roots of unity. |
| [Finding](#finding) | [v968 strict records](../../claims/Yin_C_G0345_v968.md#forward) | Unordered supports in the earlier construction, for comparison only. |
| [Finding](#finding) | [v968 infima](../../claims/Yin_C_G0345_v968.md#equivalence) | Scope of the earlier sequence equivalences and their incidence hypothesis. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute normalization, finite places, positive height, powers and coefficient finiteness. |
| [Finding](#finding) | [AV12 U002 product](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, independence, joint degree, constants and exponents. |
| [Finding](#finding) | [AV12 U002 scope](../literature/AV12/Yin_U002.md#argument) | Recorded edition, height conventions and limits of the source proof inspection. |
| [Finding](#finding) | [LS99 U001 base](../literature/LS99/Yin_U001.md#base) | Definition of a base for the specified permutation action only. |
| [Finding](#finding) | [LS99 U001 Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) | Primitive almost simple hypothesis, bounded base and exceptional actions. |
| [Finding](#finding) | [LS99 U001 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | All three classical families in section 1.1. |
| [Finding](#finding) | [LS99 U001 least degree](../literature/LS99/Yin_U001.md#least-degree) | Least faithful degree as a group invariant, finite exceptions and unitary field conversion. |
| [Finding](#finding) | [v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection for compression, lattice actions and sections. |
| [Finding](#finding) | [v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selection for primitive group structure and partitions. |
| [Finding](#finding) | [v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Selection for the classical degree comparison. |
| [Finding](#finding) | [v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection for automorphisms and signed rank. |
| [Finding](#finding) | [v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Selection of the simple-factor argument and scope of the constants correction. |
| [Finding](#finding) | [v968 decision](../../claims/Yin_C_G0345_v968.md#decision-descent-from-incident-pairs) | Selection of the unordered-edge proof and its incidence restrictions. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class-product fibers, reduction modulo three and the extension test for sections. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Simple-factor projections, subdirect argument, LS99 scope and partition count. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Least faithful degree, classical exceptions and module field convention. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Triple-support automorphism proof and signed relation calculation. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | v966 primitive cases, source scope and location of the constants issue. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | v966 simple factors, base theorem and limits of the earlier growth estimates. |
| [Finding](#finding) | [R2191](Yin_R_G2191_v1.md#finding) | v968 reviewed prefix, edge incidence, projection, actual product, comparison and source limits. |
