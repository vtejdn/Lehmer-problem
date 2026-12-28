---
author: Yin
---

# Completing a dense graph inside a unimodular list

<a id="statement"></a>
## Adding all missing edge differences

On 28 December 2026 UTC I investigated the [common columns in S40](../strategies/Yin_S_G0040.md#tests) in working draft D66 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [the joint contract](../tasks/Yin_T_G0002_v1.md#contract).
In the [cyclic quotient](Yin_C_G0958_v1.md#columns) the [minor bound](Yin_C_G0958_v1.md#minors) with \(\Delta=1\) gives a unimodular list in the coordinates of the first orbit basis.
The [coincidence test](Yin_C_G0958_v1.md#collisions) alone allows collisions of distinct roots under powers.
The following extension property lets one propagate a graph configuration even when the surrounding list has no known graph representation.

Let \(F\) be a finite list of columns in a lattice \(L\) of rank \(d\), spanning \(L_{\mathbb Q}\).
Call \(F\) unimodular if every basis extracted from \(F\) is a lattice basis.
Let \(H\) be a finite simple graph on \(n\ge5\) vertices which stays connected after deleting any set of at most three vertices.
Assume
\[
                        |E(H)|\ge 3(n-1).
\]
Write \(e_u\) for the coordinate vector of \(u\) and \(V_H\) for the space of rational vectors on the vertices with sum zero.
Let \(D:V_H\to L_{\mathbb Q}\) be injective and linear.
Suppose \(F\) is unimodular and contains \(D(e_u-e_w)\) up to sign for every edge \(uw\) of \(H\).
Then adjoining all \(D(e_u-e_w)\) for distinct vertices \(u,w\) simultaneously preserves unimodularity.
These columns are integral by summation along paths.
The conclusion allows arbitrary codimension \(d-(n-1)\) and arbitrary further columns already in \(F\).

The proof tests each proposed basis in a quotient where the graph spans.
Vertex connectivity forces one side of each partition with span intersection of dimension at most two to span the graph.
After simplification the other side is too small for any of the sums in Seymour's decomposition.
The edge count then forces a graphic representation.

<a id="regular"></a>
## Regularity and small separations

The matroid of a column list records its linearly independent sublists.
A unimodular list represents the same matroid over every field by reducing its integer coordinates in a lattice basis.
Indeed the full bases are unchanged, and the independent sets are their subsets.
In particular the matroid is binary.
In a unimodular list every nonzero column is primitive since it extends to a basis.
Simplification removes zero columns and retains one representative of each parallel class, in which the columns agree up to sign.
The simplification is unimodular, and any rank \(k\) subset of its columns has at most \(2^k-1\) elements by binary representation.

For the regularity convention in [Seymour, §1, p. 306](../literature/pdf/Sey80--published.pdf#page=2), the Fano matroid and its dual must also be excluded as minors.
Rational representability passes to minors by deleting columns and taking quotients by the spans of contracted columns.
It passes to duals since the orthogonal complement of the row space gives a matrix whose bases are the complements of the original bases.
Indeed, writing the original matrix as \([I\ A]\) at any basis gives the dual matrix \([-A^\top\ I]\), and taking the orthogonal complement twice gives the converse.
The Fano matroid is represented by the seven nonzero binary triples.
In a rational representation, use the three coordinate points as a basis and rescale rows and columns to make the points labelled \(110,101\) equal to \((1,1,0),(1,0,1)\).
This is possible since each point has its prescribed support by its dependence with the coordinate points.
The projective line through \(110,101\) contains \(011\), which must therefore be represented by \((0,1,-1)\) up to scale.
But \(111\) lies on the lines through \(110,001\) and through \(101,010\), forcing a representative \((1,1,1)\), which cannot lie on the line through \(011,100\).
Thus the matroid of \(F\) is regular also in this convention.

We use the following consequence of [Seymour's decomposition, Theorem (14.3) and its proof, p. 354](../literature/pdf/Sey80--published.pdf#page=50), with [the rank conventions and scope of the source check](../audits/literature/Sey80/Yin_U001.md#decomposition).
A regular matroid \(M\) which is neither graphic nor cographic nor isomorphic to the ten-element \(R_{10}\) has a partition \(X,Y\) for which
\[
       k=r(X)+r(Y)-r(M)\in\{0,1,2\},\qquad \min(|X|,|Y|)\ge 2^k.
\]
Only this separation conclusion is needed below.

<a id="graphic"></a>
## Lattice coordinates for a graphic representation

Suppose the matroid of a unimodular list is graphic, so that its independent sets are the forests of a graph on the same edge labels.
There is a lattice isomorphism taking its columns to oriented edge differences, with loops represented by zero.
The target lattice consists of integer vectors summing to zero separately on each connected component.
It suffices to treat the simplification, since the deleted parallels can be restored with the appropriate signs.

Discard isolated vertices and split the graph into connected components.
Within a component having a cut vertex, split it at that vertex into two connected subgraphs with disjoint edge sets and just that vertex in common.
At each split a union of spanning trees of the pieces gives a maximal forest of the graph.
The corresponding bases of the pieces together form a lattice basis on the column side.
The tree differences also give a lattice basis on the graph side, since paths to a root in each component generate all the required differences.
Thus the two lattice decompositions are direct sums, and it suffices to handle a connected graph on \(a\ge2\) vertices without a cut vertex.

For each vertex \(z\), the edges avoiding \(z\) have rank \(a-2\), and any spanning tree of the graph with \(z\) deleted becomes a spanning tree of the full graph on adding any one edge incident to \(z\).
Choose a primitive integral functional \(f_z\) vanishing on that rank \(a-2\) span.
It takes value \(1\) or \(-1\) on every incident column by the lattice basis condition.
The \(a\) functionals on a space of dimension \(a-1\) satisfy a nontrivial linear relation.
Evaluating it on each edge shows that the coefficients at its endpoints have equal absolute values.
By connectedness they are all nonzero with the same absolute value.
Changing signs gives \(\sum_z f_z=0\).
The map with coordinates \(f_z\) now sends every edge column to a coordinate difference.
It is a lattice isomorphism since a spanning tree gives a lattice basis on both sides.

<a id="cographic"></a>
## Sparsity of simple cographic matroids

A simple cographic matroid of positive rank \(r\) on \(m\) elements satisfies \(m<3r\).
Write it as the dual of the forest matroid of a multigraph with \(a\) vertices and \(c\) components, allowing loops.
The dual rank is \(r=m-a+c\).
A set is independent in the dual exactly when its complement contains a spanning forest of the original graph, since dual bases are complements of bases.
Thus deleting any one or two edges preserves all components by simplicity.
In components with at least two vertices each vertex is incident to at least three nonloop edges.
If \(a_0\) is the number of vertices of those components and \(c_0\) their number, we have \(2m\ge3a_0\) and \(a-c=a_0-c_0\).
Consequently \(3r\ge m+3c_0\).
When \(c_0=0\) we have \(r=m>0\), which also proves strictness.

<a id="partition"></a>
## One side spans the graph

Partition the edges of \(H\) into red and blue.
Let \(c_R,c_B\) count the components of the two spanning subgraphs, including isolated vertices.
The ranks of their difference columns are \(n-c_R,n-c_B\) by the path description of each component span.
The dimension of the intersection of the two spans is therefore
\[
                  \ell=n+1-c_R-c_B .
\]
If \(\ell\le2\), at least one of the two spanning subgraphs is connected.

Indeed, form a bipartite multigraph \(J\) whose two parts consist of these red and blue components.
For every vertex of \(H\) put an edge between its two components.
Adjacent vertices of \(H\) give incident edges of \(J\), hence \(J\) is connected.
If both parts have at least two vertices, \(J\) has two disjoint edges.
Indeed, fix an edge \(ij\) and suppose that every edge meets it.
Another vertex in the part containing \(i\) must then have an edge to \(j\), and another vertex in the part containing \(j\) must have an edge to \(i\).
These two edges are disjoint.
Extend the two disjoint edges to a spanning tree of \(J\).
Delete the \(\ell\) edges outside the tree and one tree edge strictly between the two chosen edges.
The two edges survive in different components.
Deleting the at most three corresponding vertices of \(H\) therefore disconnects \(H\), since a path between the two surviving vertices would still give a chain of incident edges in \(J\).
This contradiction proves the assertion.

<a id="completion"></a>
## Testing a basis after contraction

First suppose that \(D(V_H)=L_{\mathbb Q}\).
Let \(M\) be the simple matroid from \(F\) after simplification, keeping the copy of the edges of \(H\) up to sign.
These edges are pairwise nonparallel by injectivity and simplicity of \(H\).
Here \(r(M)=n-1\ge4\), so the edge count excludes both \(R_{10}\) and [the cographic case](#cographic).
In a [partition of the stated size](#regular), color the edges of \(H\) according to their part \(X\) or \(Y\).
Their two spans intersect in dimension at most \(k\), the dimension of the intersection of the full spans of \(X,Y\).
By [the two-color argument](#partition), one part spans all of \(D(V_H)\).
The other part then has rank \(k\) and contains at most \(2^k-1\) columns, a contradiction.
Hence \(M\) is graphic.

Use [the lattice isomorphism](#graphic) to put \(F\) into incidence coordinates.
Composing \(D\) with this isomorphism takes every edge of \(H\) to a coordinate difference.
By [the missing incidence argument of C958 v4](Yin_C_G0958_v4.md#rigidity), the same holds for all vertex differences, since the deletion hypothesis there only requires three-vertex connectivity.
Both endpoints of each new difference lie in the same component of the representing graph because the difference has sum zero on every component.
The enlarged list is unimodular since a full independent set of edge differences is a spanning forest and gives a lattice basis.

Now let \(B\) be any rational basis selected from the enlarged list in arbitrary codimension and put \(U=D(V_H)\).
Select \(P\subset B\) projecting to a basis of \(L_{\mathbb Q}/U\).
All members of \(P\) come from \(F\), since each new column lies in \(U\).
They form part of a lattice basis by extending them within \(F\).
In the free quotient lattice \(L/\mathbb Z P\), the image of \(F\) is unimodular since every basis of images lifts together with \(P\) to a basis from \(F\).
The image of \(U\) is the whole rational quotient and the projection on \(U\) is injective by the choice of \(P\).
The spanning case applies there to the projected graph and list.
Thus the images of \(B\setminus P\) give a lattice basis in the quotient, so \(B\) itself is a lattice basis of \(L\).
This proves simultaneous completion.

<a id="boundary"></a>
## Three-vertex connectivity does not suffice

Take a clique on \(q\ge8\) vertices with distinct vertices \(s,t,u\).
Adjoin \(x,y\) and the edges \(xs,xt,xy,ys,yu\) to obtain \(H\).
The clique survives any two vertex deletions and each remaining new vertex has a path to it.
Indeed, if both clique neighbors of a new vertex were deleted, the other new vertex and one of its clique neighbors would survive.
The deletion of \(s,t,u\) separates \(x,y\) from the remaining clique.
The graph has \(\binom q2+5\) edges and rank \(q+1\), so the density ratio is unbounded.

In the integer lattice of sum zero take the edge differences of \(H\) and the extra column
\[
                     b=e_x+e_u-e_t-e_y .
\]
This list is unimodular.
To test a basis containing \(b\), the remaining edges must form a spanning forest with two components.
The determinant in absolute value equals the absolute sum of \(b\) on one component, since the forest spans the kernel lattice of that sum and an edge across the components has sum one up to sign.
A sum of absolute value two would put \(x,u\) in one component and \(t,y\) in the other.
Connecting \(x\) to \(u\) while avoiding \(t,y\) requires \(s\), and connecting \(y\) to \(t\) while avoiding \(x,u\) also requires \(s\).
The two components cannot both contain \(s\).
After adjoining the missing edge \(xu\), the two sets \(\{x,u\}\) and its complement are both connected.
Their spanning trees together with \(b\) give absolute determinant two.
Thus the surrounding columns matter even for arbitrarily dense three-connected graphs.

## Assessment history

### Decision dense-completion

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:16 |
| status | proved |
| reason | I accept the proof in every codimension and the counterexample for weaker connectivity. The only external structural result used is the separation alternative checked at the stated depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Completing the graph](#statement) | All missing edges at once for the stated density and vertex connectivity in arbitrary codimension. |
| argument | [Regularity](#regular) | Representation over every field, the Fano exclusion and the separation criterion. |
| argument | [Incidence coordinates](#graphic) | Lattice isomorphism by primitive functionals at vertices. |
| argument | [Cographic bound](#cographic) | Strict bound and its component refinement. |
| argument | [Two colors](#partition) | Component multigraph and deletion of at most three vertices. |
| argument | [Completion](#completion) | The spanning case and contraction for each possible basis. |
| argument | [Counterexample](#boundary) | Arbitrary density with only three-vertex connectivity. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Cyclic quotient motivating the test. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#minors) | Ratio of one for comparison. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#collisions) | Limits of the earlier power test. |
| support | [Sey80](../audits/literature/Sey80/Yin_U001.md#decomposition) | Regularity convention, size of the exceptional matroid and existence of a small separation. |
| dependency | [C958 v4](Yin_C_G0958_v4.md#rigidity) | The missing difference in a graphic representation. |
| review | [R2461](../audits/reviews/Yin_R_G2461_v1.md#finding) | Isolated independent review of the completion proof, its boundary and the precise use of the published theorem. |

## Current assessment

[Selected decision](#decision-dense-completion)
