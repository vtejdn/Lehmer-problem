---
author: Yin
---

# Independent review of simultaneous completion in a unimodular list

## Finding

At 2026-12-28T08:15 UTC I found no gap in the statement, proof or counterexample of [C958 v5](../../claims/Yin_C_G0958_v5.md#statement).
I checked the working file before assessment at SHA-256 `DEC595B16D52521AAC6C1CA1056085291EF8AEAFC191D0C40E89C0608F04242E`.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and received no draft, development discussion or author defense.
I formed and reported my first findings from the candidate, the three cited mathematical passages of C958 v1 and the rigidity argument of C958 v4 before reading earlier assessments, reviews, source notes or strategy material.
I then checked the relevant decisions, findings and bindings, the cited context and the source evidence.
The mathematical texts of v1 and v4 before the appended assessments match the hashes in R2452 and R2460.

### The separation bound

Every maximal minor of the original list in lattice coordinates is zero or a unit, so every field gives the same bases and hence the same independent sets.
Every nonzero column extends to a lattice basis, which makes parallel columns equal up to sign.
In the simplification the binary representatives in any rank \(k\) restriction are distinct nonzero vectors in a \(k\)-space, including the empty restriction for \(k=0\).
Rational representation survives contraction by taking the quotient and duality by taking the orthogonal complement of the row space.
In a putative rational Fano representation the two independent row ratios normalize the points \(110,101\) as in the proof.
The line through them forces opposite last two coordinates at \(011\), whereas the two lines determining \(111\) force all three coordinates equal and nonzero.
The line through \(011,100\) then misses \(111\).
This excludes both forbidden minors in Seymour's definition of regularity.

I checked [the separation deduction](../literature/Sey80/Yin_U001.md#decomposition) against the published scan of P. D. Seymour, *Decomposition of Regular Matroids*, pp. 305–306, 308, 325, 328, 337 and 353–354.
For a separation of order \(j=1,2\), the rank excess \(k\) is nonnegative and at most \(j-1\), so the lower bound \(j\) on each side suffices for \(2^k\).
In the absence of both separations the matroid is three-connected.
Outside the graphic and cographic cases, (14.2) gives an \(R_{10}\) or \(R_{12}\) minor.
The splitter definition and (7.4) exclude the former unless the whole matroid is \(R_{10}\), which has ten elements by Figure 1.
For the latter, (9.2) gives an exact three-separation with at least four elements on each side.
Thus \(k=2\) comes with the required fourth element, which the definition of a three-separation alone would not ensure.
This agrees with the opening of the proof of (14.3).
I accept (7.4), (9.2) and (14.2) at statement depth and checked the deduction and its application here.
I did not audit the proofs of those three results or repeat the appendix case checks.

### Why the spanning case is graphic

In the bipartite graph of color components each vertex of \(H\) contributes one edge and every component vertex is incident to an edge.
Connectedness of \(H\) gives connectedness of this multigraph, whose number of edges outside a spanning tree is \(n+1-c_R-c_B\), the dimension of the intersection of the two incidence spans.
If both colors are disconnected, each part has at least two vertices.
Either some edge misses both endpoints of a fixed edge or the other vertices of the two parts supply two disjoint edges meeting its opposite endpoints.
These disjoint edges extend to a spanning tree with a separating edge strictly between them.
Removing that edge and all edges outside the tree leaves the chosen edges in different components.
Even if a color component splits upon deletion, any surviving path in \(H\) would still give a chain of incident edges in the forest left by these removals.
An intersection of dimension at most two would therefore give a forbidden deletion of at most three vertices.

In the spanning case simplification retains every edge of \(H\), since injectivity preserves their distinct lines.
Their rank is \(r=n-1\) and their number is at least \(3r\ge12\).
For a simple cographic matroid, independence of every set of at most two elements in the dual of the forest matroid forces at least three nonloop incidences at every vertex of a nonsingleton component.
Hence \(3r=3m-3a_0+3c_0\ge m+3c_0\), with strict inequality over \(m\) also when all components are singletons and \(r=m>0\).
The density therefore excludes both cographic matroids and \(R_{10}\), including equality at the density threshold.
The two colored edge spans lie inside the respective part spans of a putative separation.
Their intersection has dimension at most \(k\), so a connected color spans the whole space and the opposite part has rank \(k\).
The binary bound \(2^k-1\) contradicts the separation bound for each \(k=0,1,2\).

### Lattice coordinates and missing edges

Splitting at cut vertices preserves the lattice direct sum because the trees of the pieces unite to a basis on each side, and every edge of a piece lies in its own tree span.
For a connected piece without a cut vertex, a spanning tree of the deletion of \(z\) together with any edge at \(z\) is a lattice basis, even for the two-vertex piece where the tree has no edges.
The primitive annihilator of the tree therefore takes values \(\pm1\) on the incident edges.
Evaluating a nonzero relation of the vertex functionals on each edge propagates equal absolute coefficients throughout the piece.
Signing the functionals to make their sum zero gives opposite entries at the two endpoints, and the tree basis verifies integral invertibility.
Zeros and signed repeats restore the discarded labels.

I checked the [rigidity argument](../../claims/Yin_C_G0958_v4.md#rigidity) directly.
In the graph and in each single-vertex deletion, incident edges lie on a common cycle because deleting their shared endpoint still leaves a connected graph.
Injectivity preserves minimal cycle dependence, whose image cannot split over disjoint supports.
The images are therefore connected on their used vertices, and the rank drop upon deleting \(x\) removes exactly one such vertex \(x'\).
The edges at \(x\) are precisely those using \(x'\), since every incident edge lies outside the span of the deletion.
Minimum degree at least three distinguishes the stars, so the omitted vertices exhaust the used vertices without repetition.
Membership in every deletion span except those for \(u,w\) restricts the image difference to \(u',w'\), and a simple path contributes exactly one unit up to sign at \(u'\).
The graph here meets the stronger deletion hypothesis and the incidence lattice lies in the ambient space of sum zero required by this argument.
Component sums then place both endpoints of each added difference in one component, so every resulting full forest is still a lattice basis.

### Arbitrary codimension and the boundary example

Paths in \(H\) give integrality of all proposed columns before any quotient is taken.
In each basis of the enlarged list choose any subset projecting to a basis modulo \(D(V_H)\).
All its columns are original since the new ones project to zero.
Its rational span complements \(D(V_H)\), and extension in the original list shows that its integral span is a direct summand.
Every quotient basis from the original list lifts with that subset to a lattice basis.
The projected graph still embeds and now spans, so the spanning case applies to all added columns together.
Lifting the remaining basis vectors proves the assertion even for bases containing several new columns and for arbitrary further original columns.

For \(q\ge8\), the boundary graph meets the density bound since \(\binom q2+5-3(q+1)=(q^2-7q+4)/2>0\).
Deleting two vertices cannot separate a surviving new vertex from the clique, since losing both its clique neighbors leaves a route through the other new vertex.
Deleting \(s,t,u\) does separate the new pair.
For a basis containing \(b\), the forest of the other columns spans the kernel lattice of the sum on one of its two components.
The absolute determinant can exceed one only if the two signs of \(b\) are separated into their respective pairs.
Both connecting paths would then require \(s\), which is impossible for disjoint components.
After adding \(xu\), the complement of \(\{x,u\}\) remains connected through \(ys\) and the remaining clique, so the two trees with \(b\) attain absolute determinant two.

### Comparisons and limits

In C958 v1 the first \(r\) orbit vectors give the coordinate basis, and the monic integral recurrence gives integral coordinates through the extra occurrence.
Dividing each enlarged determinant by the same basis determinant bounds every maximal minor by \(\Delta\), so \(\Delta=1\) gives precisely unimodularity in these coordinates.
The power test (8)–(9) requires a collision in its stated range and supplies no general injectivity under powers.
These comparisons impose no orbit hypotheses on the completion theorem.
I used the recorded Kel'mans edition check only for attribution of the star argument and did not reread that translation.
I found no unresolved source issue affecting this use.
This finding covers the intermediate completion theorem and its boundary example only.
It does not establish that an arbitrary orbit contains a graph satisfying the hypotheses or decide either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0958_v5.md#statement) | All finite spanning unimodular lists, every stated graph and rational linear injection, arbitrary codimension, integrality and simultaneous completion. |
| [Finding](#finding) | [Regularity](../../claims/Yin_C_G0958_v5.md#regular) | Simplification, all fields, binary bound, both excluded minors and the separation criterion. |
| [Finding](#finding) | [Graphic coordinates](../../claims/Yin_C_G0958_v5.md#graphic) | Components, cut vertices, two-vertex pieces, functional signs and lattice bases with zeros and repeats. |
| [Finding](#finding) | [Cographic bound](../../claims/Yin_C_G0958_v5.md#cographic) | Strict bound at every positive rank, with loops and singleton components allowed in the representing graph. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0958_v5.md#partition) | All two-colorings, including isolated vertices and parallel edges in the component multigraph. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0958_v5.md#completion) | Spanning case, all separation orders, application of rigidity and lifting every candidate basis. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0958_v5.md#boundary) | Every clique size at least eight, connectivity, density, original determinants and the determinant after adding one edge. |
| [Finding](#finding) | [Sey80](../literature/Sey80/Yin_U001.md#decomposition) | Definitions, (7.4), (9.2), (14.2) and separation deduction in (14.3) at the depth stated above. |
| [Finding](#finding) | [Sey80 edition](../literature/Sey80/readme.md#edition) | Published scan and printed page correspondence for the inspected passages. |
| [Finding](#finding) | [C958 v4](../../claims/Yin_C_G0958_v4.md#rigidity) | Full local proof for every graph and injective map in the lemma, including signs and unused target coordinates. |
| [Finding](#finding) | [C958 v4 decision](../../claims/Yin_C_G0958_v4.md#decision-resistance) | Selection of rigidity and independent review. |
| [Finding](#finding) | [R2460](Yin_R_G2460_v1.md#finding) | Independent finding and bindings on the rigidity argument. |
| [Finding](#finding) | [Kel88](../literature/Kel88/readme.md#edition) | Recorded English edition and vertex star attribution only. |
| [Finding](#finding) | [C958 v1 quotient](../../claims/Yin_C_G0958_v1.md#columns) | Cyclic basis and integral remainder coordinates for the comparison. |
| [Finding](#finding) | [C958 v1 minors](../../claims/Yin_C_G0958_v1.md#minors) | Determinant normalization and the case of unit maximal minor bound. |
| [Finding](#finding) | [C958 v1 collisions](../../claims/Yin_C_G0958_v1.md#collisions) | Scope and direction of (8)–(9) for comparison only. |
| [Finding](#finding) | [C958 v1 decision](../../claims/Yin_C_G0958_v1.md#decision-square-cost) | Selection of the three comparisons and independent review. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Relevant independent coverage of the orbit, minor bound and power test. |
| [Finding](#finding) | [Common list](../../strategies/Yin_S_G0040.md#tests) | Context of the common columns only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the unrestricted question for comparison only. |
