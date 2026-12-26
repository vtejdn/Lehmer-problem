---
author: Yin
---

# Natural blocks of planes and the fields of the two projections

## Finding

At 2026-12-26T17:45 UTC I completed an isolated independent review for Sheng Yin of the entire working [C345 v977](../../claims/Yin_C_G0345_v977.md#statement).
The 32,175 bytes reviewed have SHA-256 `1368B7CF66126DD66142DDB7CC127C4A4C330E4E6CCB9B147113A294F825272A`.
Sheng Yin is the human record author.
I was the Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, scope and questions to test.
I formed my initial findings from the candidate and the mathematical passages of its dependencies with assessment histories withheld.
Only then did I compare the selected input decisions, relevant prior findings and local source inspections.
I used no development dialogue, author defense, drafts or project summaries.

**I find the statement and all eleven argument sections supported under the stated hypotheses.**
The classification assumes at least one natural minimal block and applies to either entrance.
It yields exactly two minimal block systems, the asserted field and rank conclusions and sufficient conditions for descent.
The estimates still allow simultaneous growth of the multiplicities.
This is an intermediate proof review and gives no Task verdict.

### Assigned fibers and uniform estimates

Power stability makes the class map injective on the actual conjugates.
Two rationally proportional classes give a relation of powers up to torsion, and equality of the positive heights forces equal absolute exponents.
Thus different labels are independent.
Ranks and equality of rational spans survive real scalar extension by the minor criterion.

In the paired entrance each assigned fiber contains a basis even if spans have been merged.
In the other entrance set \(\kappa=D^{1/4-\delta}\).
If two admissible partners of the same first root produced different planes, the three roots would be independent and their joint degree would be at most \(D\kappa^2\).
Allowing the other representative of the first label costs at most another factor two, by the label stabilizer orbit.
The upper bound in the height product test is then \(O_C(D^{-2\delta}\Lambda^{144})=o(1)\).
Reversal preserves the relative degree since the roots both have absolute degree \(D\).
This gives a unique plane assigned equivariantly to each label by the admissible pairs, with both labels of every admissible pair in its fiber.

In either entrance the plane stabilizer is transitive on its assigned roots.
Its finite image on their rank-two lattice injects modulo three and determines their permutation by power stability.
This gives \(2\le q\le81\).
In the paired case the stabilizer of \(y\) preserves the plane, so the partner has relative degree at most \(q\).
One can fix \(\delta=1/8\) here to identify the assignments without adding a parameter to the first entrance.

Use AV12 with the joint degree of the ordered actual roots.
The classes assigned to a different plane span it, so some such class extends a basis of the first plane.
For a second-plane orbit of size \(s_0\) the triple has at most \((D/q)s_0q^3\) images.
Since \(\log(3J_t)\le t\Lambda\) for \(J_t\le D^t\), the two relevant tests give
\[
  1\le Dq^2s_0 h^3(1050\cdot3^6\Lambda)^{144},
  \qquad 1\le J_2 h^2(33600\log(3J_2))^{36},\qquad J_2\le Dq
\]
where the pair is a basis in a single fiber.
The first gives exactly the stated \(c_C\) and \(s_0\ge R\) before any choice of rectangles.
The second gives \(h\ge D^{-1/2}(67200\Lambda)^{-18}/9\), hence \(r=o(\sqrt D\,\Lambda^{18})\).

The point stabilizer preserves every block through the point.
Thus \(R\le b-1\), and v969's disjoint five-letter differences give \(b\le5r+4\) also under the transfer in v974.
With \(u=D/(qb)\) these bounds give \(b,u=D^{1/2+o(1)}\).
Distinct systems of minimal blocks have intersections of size at most one since a nonempty intersection is a block and a shared part generates the same system.
Consequently \(bb'\le D/q\).
For a competing edge or square action the neighbors sharing one vertex or coordinate have size at most \(2n\) and contain a full off-point orbit.
Hence \(n\ge R/2\) and \(b'\ge R^2/16\), contradicting \(R^3/16>D/q\) eventually.
The exhaustion used here is precisely v969 for pairs and v974 for the canonical surjection.

### Actions on the two sets of letters

In the faithful case \(2u/b\le 2D/(qR^2)=o(R)\) and \(u=b^{1+o(1)}\).
The row hypotheses of v973 therefore hold in the permutation image.
Its arithmetic formulation expressly allows the spanning surjection.
It gives (2), including distinct rational lines and the exclusion of loops and opposite arcs.
The same vertex can occur in either role, so each alternating factor contributes to the rank just once.

In the other case all projections of the row kernel \(K\) are nontrivial by transitivity and faithfulness on planes.
Each is normal in \(A_b\) or \(S_b\).
A trivial intersection with \(A_b\) would force centralization and hence triviality.
Thus \(K'\) is subdirect in \(A_b^u\).
Forgetting the last coordinate either splits off that simple factor or attaches it by an isomorphism to exactly one earlier diagonal, since the images of the earlier factors commute.
The factors of \(K'\) are permuted by conjugation and their supports have equal row counts.
For \(b\ge9\) the v270 relabeling argument matches natural point stabilizers within a diagonal.
Different diagonals cannot have equal point stabilizers in \(K'\) since one factor moves the first point and fixes the second.
This proves the rectangle and column construction without importing v270's exclusion of links.

For \(\ell=1\) only the five-letter argument of v971 is needed.
In each perfect lift an element moving the assigned cell moves the chosen class.
The other lifts preserve both involved planes and act trivially on them since the orthogonal group in dimension two is solvable.
Subtracting the average for one lift isolates its nonzero difference, with no commutation assumption.
Thus \(r\ge g\lfloor b/5\rfloor\ge D/(10q)\) eventually, impossible.
Now \(\ell\ge2\) and the separate transport of rows and columns and the supported column factors meet all rectangle hypotheses of v971 with \(A=C\).
This gives (3), the \(gb\) distinct column lines and the row-line count.
All lines are intrinsic intersections, so their permutations factor through \(G\).
The column product fixes each row line and moves each column line, excluding any equality across sides.

The conjugate classes of the row projection in v971 have the same nonzero norm in the invariant inner product.
On a given line they therefore agree up to sign, and multiplying them by the common size of a torsion-quotient class preserves this correspondence.
The class product has degree \(n\le d\le2n\) with labels exactly the row lines.
Restriction from \(H\) realizes the entire compressed label action.
Since \(d\gg_C\sqrt D\,\Lambda^{-144}\) and \(m(\gamma)\ll_C\Lambda^{144}\), the ratio \(m(\gamma)/d^{1/4}\) is \(O_C(D^{-1/8}\Lambda^{180})\).
The fixed saving \(1/4\) suffices for v966.
Its block bound gives \(a\gg\sqrt d/\log^{36}(3d)\gg_C D^{1/4}\Lambda^{-108}\), using \(d\le2u\).

The column image maps onto \(J/J_0\) by choosing a lift and reducing its row-line action modulo the image of the column kernel.
The kernel of this map contains \(A_b^g\).
The resulting order bound \(2^g g!<a!/2\) follows since \(g=O_C(\Lambda^{288})\) and eventually \(a\ge 2g+4\).
Every simple \(A_a\) therefore lies in \(J_0\).
The combined line action is faithful on \(G\) because the two assigned lines span their unique plane.
Thus the two products act independently there, even if a row line recurs in several rectangles.

Each incident pair of blocks now supplies every letter pair once, and transitivity on planes implies edge transitivity.
There are no isolated blocks.
Each column line belongs to just one rectangle and each row line occurs there at most once, giving \(\ell=d_2a\).
Fixing a right letter and varying the left one within a grid gives a block, so \(a-1\ge R\).
In both descriptions \(a_1,a_2\ge R\), whence
\[
 e=\frac{D}{qa_1a_2}\le\frac{\Lambda^{288}}{2c_C^2}.
\]

### Minimal systems and ranks

The two partitions are separately transported because the graph action preserves the two roles.
Each part is minimal by double transitivity on the varying letters.
For two distinct planes \(P,Q\) of a minimal block there is an endpoint of \(Q\) absent from \(P\), using simplicity and, in the directed case, absence of the reverse arc.
A three-cycle on that endpoint and two spare letters in its block fixes \(P\) and moves \(Q\) within one part.
The translate of the block agrees with it because both contain \(P\).
The intersection with that part now contains two planes, so minimality forces equality.
This exhausts the systems, which are distinct since both side lengths grow.
In the directed case every letter occurs as source and as target, so either system has faithful action on its parts.
In the bipartite case the factor on the varying side lies in the kernel.

For a family of \(j\) lines the perfect lift induces \(A_j\).
If the lines are orthogonal, an invariant vector is determined by one coefficient.
Otherwise the common absolute inner product \(c\) of distinct unit representatives satisfies \(0<c<1\).
Transitivity on triples makes the sign \(\sigma\) of the triple product constant.
Orienting each later vector to have inner product \(\sigma c\) with the first gives common off-diagonal entry \(\sigma c\).
Each group element then has just one common sign, trivial by perfectness.
On zero-sum coefficients the Gram form is \(1-\sigma c>0\) times the Euclidean form.
Thus in both cases the kernel of averaging, spanned by differences, has dimension at least \(j-1\).
The other families are fixed pointwise by this lift, so subtracting its average proves directness of the difference spaces.
This use of v974 needs no independence of the full spans.
Counting all spanning lines gives the upper rank bound in (4), while the direct sum has dimension at least \(s(a-1)+g(b-1)\).
Within a minimal part the fixed line is orthogonal to each varying line by the opposite signs in the plane stabilizer.
The local dimension is consequently \(j\) or \(j+1\).

In (2) one has \(r^2/D\ge(1-1/b)^2\ell/(qk)\) with \(2k<\ell\).
In (4) the lower bound is at least \(2(1-1/\min(a,b))\sqrt{sgab}\) and \(sg\ge e\).
Since \(q\le4\), both give \(r\gg\sqrt D\), hence \(\sqrt D\,h\to0\) and (5).
All estimates preceding the split are independent of the chosen block and assignment.
Any failures of eventual applicability along varying choices would give a subsequence in one entrance and branch satisfying the same input bounds, contradicting the corresponding fixed theorem.
This permits the stated onset dependence, with fixed positive \(\delta\) in the second entrance.

### Root field and the two products

The ordered endpoints determine \(P\) in both actions, so \(H_P=H_{v_1}\cap H_{v_2}\) and \(F_P=F_{v_1}F_{v_2}\).
Both components of \([y]\) are nonzero since the fiber is a spanning orbit.
The sign image acts freely on this vector, so the kernel of the sign map on \(H_P\) is \(H_y\) by power stability.
An image consisting of scalar signs would span only one line.
For \(q=2\) exactly one coordinate is flipped, with either position allowed by this argument.
For \(q=4\) both signs occur independently.
Thus \(\epsilon_1\epsilon_2=q\), precisely two labels occur, and \(H_y\) is normal in \(H_P\) and fixes every fiber root.
This gives the Galois group of \(\mathbb Q(y)/F_P\).
For \(Q\ne P\), the \(q\) cosets of \(H_y\) in \(H_P\) cover \(H_P Q\) by translates of \(H_y Q\).
A root above \(Q\) has relative degree at least \(\lvert H_y Q\rvert\ge R/q>D^{1/4-\delta}\) eventually.
Every fiber root belongs to \(\mathbb Q(y)\) and generates it by equality of degrees.
This proves (6), the assertion on all rational automorphisms and the relative degree one assertion.

For \(q=2\) the two short products are \(yy'\) and \(y/y'\), respectively fixed and inverted by the nonidentity fiber action.
They equal the symmetric choices with the specified orientations.
For \(q=4\) let \(p_i^-\) denote the product of the two roots with the opposite \(i\)-component to \(y\).
The other-coordinate flip interchanges the two factors of \(p_i\).
A flip of coordinate \(i\) sends \(p_i\) to \(p_i^-\), with opposite class.
Only \(p_i p_i^-\in\mu(E)\) is needed here.
Without inversion closure the symmetric choice is \(x_i=p_i/p_i^-\), so \([x_i]=2[p_i]\) and the flip inverts \(x_i\) exactly.
Under inversion closure the opposite representatives are actual inverses by power stability, and \(x_i=p_i\) works.
In each case \([p_i]\) is twice the nonzero component, and the stabilizer in \(H_P\) of either product is the positive-sign subgroup for that component.
This checks both roles of v973's projection and the use of v971's symmetric pair without assuming that closing classes under negation closes roots under inversion.
Products and inverses preserve units.

### Compression, composita and intersections

For either \(t_i\), permuting the whole class fixes \(\gamma_i\), and fixing \(\gamma_i\) fixes \(f_i[t_i]\) and hence \([t_i]\).
Thus the stabilizer of \(\gamma_i\) is the positive-sign kernel in \(H_{v_i}\), since conjugates have equal norm and the lines distinguish the letters.
It is the same for both choices.
Its index in \(H_{v_i}\) is \(w_i\in\{1,2\}\), divisible by \(\epsilon_i\).
The full class consists of \(f_i\) conjugates and the class product is a torsion multiple of \(t_i^{f_i}\).
It follows that
\[
 F_{B_i}\subseteq F_{v_i}\subseteq K_i\subseteq\mathbb Q(t_i)
 \subseteq\mathbb Q(y),\qquad
 [K_i:\mathbb Q]=n_iw_i,\qquad [\mathbb Q(t_i):K_i]=f_i.
\]
Only the elementary label-stabilizer calculation of v965 is used here.
Fixing both \(\gamma_i\) fixes the two letters and both signs, hence \(y\).
Conversely \(H_y\) fixes both actual products and therefore their class products.
This proves the two compositum identities even for mixed choices.

Write \(L=H_{B_1}\cap H_{B_2}\), so \(E^L=F\) and \([H:L]=e\).
The stable derived subgroup of the preimage of the opposite alternating factor surjects onto it since the factor is perfect.
This perfect lift acts trivially both on the line at \(v_i\) and on the finite cyclic group \(\mu(E)\), since the respective sign and cyclotomic actions have abelian image.
The map \(p\mapsto p(t_i)/t_i\) is then a homomorphism to \(\mu(E)\) and is trivial by perfectness.
For \(\tau\in L\cap H_{v_i}\) choose such a \(p\) sending the opposite letter to its image by \(\tau^{-1}\).
Then \(\tau p\in H_P\) has the same sign at \(v_i\) and the same effect on \(t_i\) as \(\tau\).
It follows that \(L\cap H_{\gamma_i}\) fixes \(t_i\).
The orbit of \(v_i\) under \(L\) has size \(a_i\), and its stabilizer has sign image of order \(\epsilon_i\).
Consequently
\[
 \mathbb Q(t_i)\subseteq K_iF=K_iF_{B_{3-i}},\qquad
 [K_iF:F]=a_i\epsilon_i,\qquad
 [K_iF:K_i]=\frac{d_i\epsilon_i}{w_i}.
\]
The last degree is a multiple of \(f_i\) and divides \(d_i\).
In particular \(\epsilon_i=1,\ w_i=2\) would require even \(d_i\).
The compositum of \(K_1F,K_2F\) has degree \(qa_1a_2\) over \(F\), exactly the product of the relative degrees.
This proves linear disjointness over \(F\) and hence \(\mathbb Q(t_1)\cap\mathbb Q(t_2)\subseteq F\), without normality of \(F/\mathbb Q\).

### The largest small subfield

The product on all blocks of letters is normal by transport.
The stable derived subgroup \(U\) of its preimage is normal in \(H\), perfect and still surjective onto the product.
The letter kernel embeds in a product of sign groups since fixing every line pointwise fixes all root classes and then all roots.
The \(U\)-orbit of \(P\) is its whole grid, so \(L=H_P U\).
For \(M=E^U\cap\mathbb Q(y)\) the fixing subgroup is \(H_y U\).
Modulo \(U\) it is normal in \(L/U\) since \(H_y\) is normal in \(H_P\).
Thus \(H_P/H_y\) surjects onto \(L/(H_y U)\), giving \([M:F]\mid q\).
Also \(\langle H_P,H_y U\rangle=L\), giving \(M\cap F_P=F\).

Here \(qe\le c_C^{-2}\Lambda^{288}<R\le j=\min(a_1,a_2)\) eventually.
For any degree \(m<j\) subfield of \(\mathbb Q(y)\), let \(U\) permute its embeddings, which all land in \(E\).
After quotienting the image by the image of the abelian letter kernel, every simple factor maps trivially since its order is at least \(j!/2>m!\).
The image is abelian and perfect, hence trivial.
This fixes the subfield pointwise, even when it is nonnormal.
Restriction to any abelian extension of \(\mathbb Q\) inside \(\mathbb Q(y)\) likewise gives trivial image.
Thus \(M\) has degree less than \(j\) and contains every such small subfield as well as every abelian subextension, including the fields generated by roots of unity in \(\mathbb Q(y)\).
Intersecting with \(F_P\) shows that \(F\) is the largest subfield of \(F_P\) of degree less than \(j\).

### Neighbor partitions and actual twists

For a fixed letter in a fixed role the opposite perfect lift fixes the actual symmetric product.
Equivariance of its inverse pair therefore gives one pair per neighboring block before equalities are identified.
A lift of the letter's own alternating factor changes the letter while preserving every neighbor, so equality of two pairs is independent of the chosen letter.
The block stabilizer is transitive on its neighbors by edge transitivity.
All parts have the same size, proving \(S_i\mid d_i\), with \(S_1=S,\ S_2=T\) in the rectangle case.
In the directed case the counts are separate for the two roles.

The datum of the block and the part containing the opposite block has \(s_iS_i\) images and is fixed by \(L\).
This gives \(F_{B_i}\subseteq A_i\subseteq F\) with \([A_i:F_{B_i}]=S_i\).
Fixing \(x_i\) fixes its letter and this datum.
Conversely fixing the oriented line and the datum fixes the inverse pair and selects its unique member in that direction.
This proves \(\mathbb Q(x_i)=K_iA_i\).
The nonzero class of either entry determines the letter, so pairs over different letters are distinct.
Each of the \(n_i S_i\) pairs is reached by transport and contributes one or two values, giving (9).

If \(w_i=\epsilon_i\), then
\[
 [K_i:F_{B_i}]=a_iw_i=[K_iF:F]
 \le [K_iA_i:A_i]\le [K_i:F_{B_i}].
\]
Thus \(K_i,F\) are linearly disjoint over \(F_{B_i}\), and \([K_iA_i:K_i]=S_i\).
Also \([K_iF:K_iA_i]=[F:A_i]\), ruling out an intersection with \(F\) larger than \(A_i\).
For \(q=4\) this applies twice, giving degree \(2n_i S_i\) and, by (7), the exact intersection \(A_1\cap A_2\) of the two symmetric product fields.

For \(q=2\) the flipped side satisfies (10).
On the unchanged side \(yy'\) is a single equivariant value independent of the starting root.
Partitioning by these values instead gives \(S_i^+\mid d_i\) by the same transport.
Fixing the letter and that part is necessary and sufficient for fixing the value, so \(\mathbb Q(x_i)=F_{v_i}A_i^+\) has degree \(n_iS_i^+\).
Dividing by \(s_i S_i^+\) gives relative degree \(a_i\), unchanged on extending the base from \(A_i^+\) to \(F\) by (7).
Thus the intersection with \(F\) is \(A_i^+\) and \(w_i f_i=S_i^+\).
In particular the argument does not infer a trivial sign on the whole letter stabilizer from a trivial sign on the plane stabilizer.

### Costs and limits

The absolute logarithmic height includes the finite places, is subadditive on products and is unchanged by inversion.
Nonzero classes give positive height.
Using \(h(p_i)\le2h\), \(h(x_i)\le4h\) and the separate degree counts proves the first two bounds of (11) with \(f_i\) now for \(p_i\).
The geometric mean of the two upper bounds \(2\epsilon_i e a_i h\) equals \(2h\sqrt{eD}\), proving the last bound.
In the directed case \(n_i=\ell b\le rb/(b-1)\) and \(w_i f_i\le\epsilon_i k\le2k\), giving the displayed sharper estimate.

Both rank bounds imply \(n_i\le r a_i/(a_i-1)\le2r\) eventually.
Also \(f_i,S_i\le d_i\) and \(d_1d_2=e^2/(s_1s_2)\le e\) by simplicity.
This gives \(k\ll_C\Lambda^{144}\) or \(ST\le e,\ gT\le e\) as appropriate.
In particular \(m(p_i)\le8rh f_i\) and \(m(x_i)\le16rh S_i\).
Either stated vanishing condition therefore yields primitive integer polynomials of positive total measure tending to zero.
Bounded \(g\) suffices via \(S\le g\).

Conversely the common lower bound \(\eta\) forces \(f_i\ge\eta/(8rh)\), \(S_i\ge\eta/(16rh)\) and the corresponding lower bounds for \(d_i\) and \(s_{3-i}\ge d_i\).
Squaring the last inequality of (11) gives \(e\ge\eta^2D/(4m(y)^2)\to\infty\) by (5).
Compression still multiplies the short product height by \(f_i\) and preserves total measure.
The formal rectangles have \(k^2\) grids and \(k\) distinct twists on each side since \(k\) is odd.
The directed model has \(4p^2\) grids and all \(p\) translations at either endpoint since \(2\) is invertible modulo \(p\).
Both monomial bounds use assigned norms.
The strict-record implication in v974 gives the unordered-edge action conditional on failure of the gap.
None of these comparisons constructs the required arithmetic sequence in the natural case.

### Source evidence and prior coverage

I accept the normalization in Smy08 U001, arXiv:math/0701397v2, and the individual height product bound in published AV12, Corollary 1.6 on p. 359, at the recorded statement and applicability scope.
The primitive integer convention includes the leading coefficient, and independent classes give multiplicatively independent numbers after clearing denominators and torsion.
The exponents for two and three entries are \(36\) and \(144\).
I found no unresolved source issue affecting these uses.
I did not re-audit the external proofs or repeat the underlying finite-group classification of the fixed inputs.

The mathematical prefixes of v969, v971, v973 and v974 through their last sentence and one final newline match the digests in R2193, R2198, R2197 and R2199.
I used R2198 for the isolated rectangle review in view of the disclosure in R2195.
The current v966 prefix differs from the digest in R2187 and R2188.
I checked the corrected order of constants directly.
The estimate in v966 (6) is uniform for \(C_0\ge1\), so fixing \(C_2\) first and then taking \(C_0\ge2C_2+1\) gives the margin in (7) for \(m\ge1\).
For \(m<1\) one has \(E=l\) in that notation and \(U=o(\log d)\), which also suffices.
The earlier findings support the fixed input interfaces only.
The extensions and field calculations in v977 were checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v977 Origin and scope](../../claims/Yin_C_G0345_v977.md#origin) | Attribution and the distinction between the classification and the open arithmetic question. |
| [Finding](#finding) | [v977 Statement](../../claims/Yin_C_G0345_v977.md#statement) | Both entrances, the chosen natural block, (1)–(5), uniformity and field conclusions. |
| [Finding](#finding) | [v977 Initial sizes](../../claims/Yin_C_G0345_v977.md#scale) | Fiber and tuple counts, explicit constants, comparison of assignments, scales and competing blocks. |
| [Finding](#finding) | [v977 Faithful action](../../claims/Yin_C_G0345_v977.md#faithful) | Hypotheses of v973 on the permutation image, directed grids and counting bound. |
| [Finding](#finding) | [v977 Row kernel](../../claims/Yin_C_G0345_v977.md#rectangles) | Normal projections, diagonals, column transport, one-row exclusion and v971 hypotheses. |
| [Finding](#finding) | [v977 Two line actions](../../claims/Yin_C_G0345_v977.md#bipartite) | Compression threshold, quotient index, independent factors, simple grids and rank in (4). |
| [Finding](#finding) | [v977 All minimal systems](../../claims/Yin_C_G0345_v977.md#systems) | Exhaustion by the two partitions, kernels, local dimensions and (5). |
| [Finding](#finding) | [v977 Root field](../../claims/Yin_C_G0345_v977.md#root) | Ordered stabilizers, both sign cases, automorphisms, canonical pairing and (6). |
| [Finding](#finding) | [v977 Actual products](../../claims/Yin_C_G0345_v977.md#products) | Short and symmetric choices, signs, inversion, torsion, heights and units. |
| [Finding](#finding) | [v977 Compressed fields](../../claims/Yin_C_G0345_v977.md#fields) | Individual and joint stabilizers, perfect lifts, inclusions, divisibilities and disjointness in (7)–(8). |
| [Finding](#finding) | [v977 Small subfields](../../claims/Yin_C_G0345_v977.md#small) | Normal perfect subgroup, quotient, intersection, all small fields and abelian subextensions. |
| [Finding](#finding) | [v977 Neighbor partitions](../../claims/Yin_C_G0345_v977.md#neighbors) | Equivariance, valencies, (9)–(10), exact intersections and the unchanged component for two roots. |
| [Finding](#finding) | [v977 Degree costs](../../claims/Yin_C_G0345_v977.md#cost) | All estimates in (11), sufficient conditions, converse lower bounds and comparison limits. |
| [Finding](#finding) | [v264 Class products and labels](../../claims/Yin_C_G0345_v264.md#labels) | Height and degree after compression, independence of distinct labels and class stabilizers. |
| [Finding](#finding) | [v264 Integral image](../../claims/Yin_C_G0345_v264.md#block) | Only the prime-order exclusion in the level-three kernel. |
| [Finding](#finding) | [v268 Subdirect products](../../claims/Yin_C_G0345_v268.md#normal) | Induction for surjective projections to nonabelian simple factors. |
| [Finding](#finding) | [v270 Block intersections and relabeling](../../claims/Yin_C_G0345_v270.md#partition) | Intersection count and natural stabilizers within a diagonal, stopping before exclusion of links. |
| [Finding](#finding) | [v965 Label fields](../../claims/Yin_C_G0345_v965.md#application) | Only the stabilizer and embedding calculation before the bounded-measure application. |
| [Finding](#finding) | [v966 Growing measure](../../claims/Yin_C_G0345_v966.md#statement) | Range (1), independent factors (2) and the first lower bound in (3) at fixed saving one quarter. |
| [Finding](#finding) | [v966 Orbit estimate](../../claims/Yin_C_G0345_v966.md#suborbits) | Uniform witness in (6), corrected choice before (7) and two-label estimate. |
| [Finding](#finding) | [v966 Label action](../../claims/Yin_C_G0345_v966.md#product) | Supported alternating factors on the compressed labels. |
| [Finding](#finding) | [v969 Paired entrance](../../claims/Yin_C_G0345_v969.md#statement) | Power-stable paired labels and the three possible induced actions. |
| [Finding](#finding) | [v969 Assigned fibers](../../claims/Yin_C_G0345_v969.md#planes) | Finite lattice action, spanning tuples, joint degree and off-point bound. |
| [Finding](#finding) | [v969 Natural rank](../../claims/Yin_C_G0345_v969.md#rank) | Five-letter lifts and independent differences inside a natural block. |
| [Finding](#finding) | [v971 Rectangles](../../claims/Yin_C_G0345_v971.md#statement) | Separate transport, full column factors, (1)–(4) and actual multiplicities. |
| [Finding](#finding) | [v971 Three-root count](../../claims/Yin_C_G0345_v971.md#suborbits) | Explicit constant in (7) independent of rectangle hypotheses. |
| [Finding](#finding) | [v971 Rectangle lines](../../claims/Yin_C_G0345_v971.md#lines) | Incidence and intrinsic intersections in the two partitions. |
| [Finding](#finding) | [v971 Symmetric pairs](../../claims/Yin_C_G0345_v971.md#products) | Product (9), equivariance and the inversion-closed convention. |
| [Finding](#finding) | [v971 Perfect lifts](../../claims/Yin_C_G0345_v971.md#rank) | Disjoint supports even with one row and actual fixation through torsion. |
| [Finding](#finding) | [v971 Column fibers](../../claims/Yin_C_G0345_v971.md#twists) | Counting distinct inverse pairs and the bound on the number of rectangles times the multiplicity. |
| [Finding](#finding) | [v971 Coincidences](../../claims/Yin_C_G0345_v971.md#coincident) | Exclusion of a common axis at a cell before counting lines. |
| [Finding](#finding) | [v971 Distinct axes](../../claims/Yin_C_G0345_v971.md#distinct) | Orthogonality, uniqueness across rectangles, degrees and measure in (12). |
| [Finding](#finding) | [v971 Row projection](../../claims/Yin_C_G0345_v971.md#row-rank) | Compressed degree, label identification, restriction to the label image and application of v966. |
| [Finding](#finding) | [v971 Formal rectangles](../../claims/Yin_C_G0345_v971.md#model) | Block and grid parameters in (14)–(15). |
| [Finding](#finding) | [v971 Formal row and column twists](../../claims/Yin_C_G0345_v971.md#translations) | Two independent counts from (16) with odd modulus. |
| [Finding](#finding) | [v971 Assigned height](../../claims/Yin_C_G0345_v971.md#height-model) | Definition of the centered norm in the formal example. |
| [Finding](#finding) | [v971 Formal lower bound](../../claims/Yin_C_G0345_v971.md#monomials) | Scope of the integral monomial comparison only. |
| [Finding](#finding) | [v973 Faithful rows](../../claims/Yin_C_G0345_v973.md#statement) | Finite hypotheses (1), general spanning surjection, directed action, ranks and product estimates (2)–(4). |
| [Finding](#finding) | [v973 Alternating groups](../../claims/Yin_C_G0345_v973.md#section) | Simplicity, perfectness and centralizer for large degrees. |
| [Finding](#finding) | [v973 Primitive constituent](../../claims/Yin_C_G0345_v973.md#primitive) | Scope of the order comparison leading to the natural row constituent. |
| [Finding](#finding) | [v973 Normal projections](../../claims/Yin_C_G0345_v973.md#normal) | The two possible factors acting on a row in the faithful case. |
| [Finding](#finding) | [v973 Directed action](../../claims/Yin_C_G0345_v973.md#edges) | Stabilizer classes, no repeats, loops or reverse arcs and independent factors. |
| [Finding](#finding) | [v973 Arithmetic transfer](../../claims/Yin_C_G0345_v973.md#orbits) | Triple estimate in the surjective plane setting. |
| [Finding](#finding) | [v973 Vertex intersections](../../claims/Yin_C_G0345_v973.md#stars) | Common rational line including incoming and outgoing roles. |
| [Finding](#finding) | [v973 Short products](../../claims/Yin_C_G0345_v973.md#projection) | Sign choice in (8) and the actual fiber orbit in (9) for either endpoint. |
| [Finding](#finding) | [v973 Fixation through torsion](../../claims/Yin_C_G0345_v973.md#degree) | Stable derived lift, cyclotomic action and the actual product stabilizer. |
| [Finding](#finding) | [v973 Vertex lines](../../claims/Yin_C_G0345_v973.md#distinct) | Distinct lines and orthogonal splitting at each edge. |
| [Finding](#finding) | [v973 Signed action](../../claims/Yin_C_G0345_v973.md#rank) | Faithful sign kernel on spanning lines and rank counted once per vertex block. |
| [Finding](#finding) | [v973 Directed cost](../../claims/Yin_C_G0345_v973.md#cost) | Actual class multiplicity in (11) and rank compared with degree. |
| [Finding](#finding) | [v973 Formal graph](../../claims/Yin_C_G0345_v973.md#example) | Four layers, directed valency and endpoint formulas. |
| [Finding](#finding) | [v973 Formal translations](../../claims/Yin_C_G0345_v973.md#action) | Independent translation choices and the two parities. |
| [Finding](#finding) | [v973 Endpoint orbits](../../claims/Yin_C_G0345_v973.md#twists) | Full multiplicity on both ends for odd primes. |
| [Finding](#finding) | [v973 Formal monomial cost](../../claims/Yin_C_G0345_v973.md#norm) | Assigned norm and scope of the lower bound. |
| [Finding](#finding) | [v974 Second entrance](../../claims/Yin_C_G0345_v974.md#statement) | Fixed positive exponent saving, independence, local actions and rank assumptions. |
| [Finding](#finding) | [v974 Canonical assignment](../../claims/Yin_C_G0345_v974.md#canonical) | Uniqueness for both representatives and all partners, reversal and spanning fibers. |
| [Finding](#finding) | [v974 Transfer to planes](../../claims/Yin_C_G0345_v974.md#transfer) | Counts, exhaustive actions and natural rank without assuming a pairing. |
| [Finding](#finding) | [v974 Difference spaces](../../claims/Yin_C_G0345_v974.md#local) | Both Gram cases, the averaging kernel and the lower dimension for a family of lines. |
| [Finding](#finding) | [v974 Independent contributions](../../claims/Yin_C_G0345_v974.md#independence) | Isolation by subtracting an average once supported factors are available. |
| [Finding](#finding) | [v974 Strict records](../../claims/Yin_C_G0345_v974.md#return) | Conditional unordered-edge construction and its limited bearing on the natural case. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Source edition and recorded inspection of the normalization. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer polynomials, natural logarithms, all places and positivity. |
| [Finding](#finding) | [AV12 Corollary 1.6](../literature/AV12/Yin_U002.md#product) | Published p. 359, joint fields, individual heights and constants for two and three independent entries. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Height conventions, recorded source passages and proof inspection limits. |
| [Finding](#finding) | [v264 Selected input](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the class and lattice calculations. |
| [Finding](#finding) | [v268 Selected input](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selection of the subdirect induction. |
| [Finding](#finding) | [v270 Selected input](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the partition and automorphism argument. |
| [Finding](#finding) | [v965 Selected input](../../claims/Yin_C_G0345_v965.md#decision-truncated-differents-in-normal-closures) | Selection of the elementary label-field passage within the application. |
| [Finding](#finding) | [v966 Selected input](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Product action, numerical range and clarification of the constant order. |
| [Finding](#finding) | [v969 Selected input](../../claims/Yin_C_G0345_v969.md#decision-primitive-actions-on-planes) | Pairing hypotheses, primitive alternatives and rank. |
| [Finding](#finding) | [v971 Selected input](../../claims/Yin_C_G0345_v971.md#decision-multiplicities-on-row-and-column-lines) | Rectangle hypotheses, actual products, formal scope and choice of evidence. |
| [Finding](#finding) | [v973 Selected input](../../claims/Yin_C_G0345_v973.md#decision-directed-edges-from-a-faithful-row-action) | Finite classification, arithmetic transfer and formal comparison. |
| [Finding](#finding) | [v974 Selected input](../../claims/Yin_C_G0345_v974.md#decision-local-rank-recognition) | Canonical assignment, transfer, rank arguments and strict-record comparison. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class sizes, all-place height and lattice injection. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Subdirect induction only. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Intersection test, automorphisms and matched point stabilizers. |
| [Finding](#finding) | [R2186](Yin_R_G2186_v1.md#finding) | Label stabilizer, relative degree and embedding action. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Order-of-constants qualification and independent factors in v966. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Uniform constants, fixed saving, orbit bound and global label action. |
| [Finding](#finding) | [R2193](Yin_R_G2193_v1.md#finding) | Paired input, triple constant, primitive alternatives and disjoint differences. |
| [Finding](#finding) | [R2195](Yin_R_G2195_v1.md#finding) | Disclosure and revision identification only. |
| [Finding](#finding) | [R2198](Yin_R_G2198_v1.md#finding) | Isolated coverage of the v971 rectangle theorem, compression and source scope. |
| [Finding](#finding) | [R2197](Yin_R_G2197_v1.md#finding) | Faithful action, general map, actual products, degree, rank and formal limits. |
| [Finding](#finding) | [R2199](Yin_R_G2199_v1.md#finding) | Canonical map, transfer without a pairing, signed rank and conditional edge comparison. |
