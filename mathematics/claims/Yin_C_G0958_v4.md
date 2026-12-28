---
author: Yin
---

# A uniform resistance bound for graph incidence columns

<a id="statement"></a>
## Positive measure forces a large resistance

On 28 December 2026 UTC I tested the [common list in S40](../strategies/Yin_S_G0040.md#tests) in working draft D65 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [the common contract](../tasks/Yin_T_G0002_v1.md#contract).
For graph incidence columns the [power test in C958 v1](Yin_C_G0958_v1.md#collisions) requires new coincidences of powers of eigenvalues as the ratio of orbit length to dimension grows.
The argument below bounds this ratio even when such coincidences occur.

Let \(E\) be the matrix of oriented incidence columns of a finite connected graph on \(d+1\ge2\) vertices with one vertex row deleted.
Allow parallel edges and let \(v\) be the incidence column of an additional edge on the same vertices, with the same row deleted.
Set \(H=EE^\top\) and \(h=v^\top H^{-1}v\), the effective resistance between the new endpoints with unit conductance on each original edge.
Suppose \(S,T\in\mathrm{GL}_d(\mathbb Z)\) are involutions and \(S^\top,T^\top\) permute the columns of \(E,[E\ v]\), respectively, up to signs.
Then
\[
           m(\chi_{ST})>0 \quad\Longrightarrow\quad h>2^{1/4}-1 .       \tag{1}
\]
Thus \(h\le 2^{1/4}-1\) forces \(\rho(ST)=1\), since \(|\det ST|=1\).
This also applies to arbitrary integral involutions preserving the respective forms \(H,H+vv^\top\) by [C958 v2 on unimodular lists](Yin_C_G0958_v2.md#consequences) and the [incidence minor calculation](Yin_C_G0958_v1.md#collisions).
The proof under the stated signed permutation hypotheses uses only C958 v1.

<a id="contraction"></a>
## A simple graph on the quotient

Assume positive measure and take the [cyclic quotient of C958 v1](Yin_C_G0958_v1.md#columns), reviewed in [R2452](../audits/reviews/Yin_R_G2452_v1.md#finding).
The quotient by the span \(W\) of the other permutation cycles has dimension \(r>0\).
The map \(C\) induced by \((ST)^\top\) is invertible and has an exterior eigenvalue.
The signed columns on the cycle containing the extra label project to
\[
                 y_i=C^i y_0\quad(0\le i\le N),
\]
where the first \(r\) vectors form a basis and \(y_N\) is the image of \(v\).
Continue the orbit by the same formula for all \(i>N\).
No two orbit vectors agree up to sign, since such an agreement would give \(C^k y_0=\pm y_0\) for some \(k>0\), hence \(C^{2k}=I\) on the orbit basis.
All are nonzero.

Restore the deleted coordinate as the negative sum of the others, so each incidence is a difference of two coordinate vectors.
Partition the vertices into the components of the graph of edges spanning \(W\) from the other cycles, including isolated vertices.
Summing the coordinates in each component has kernel \(W\), since differences within a component are sums along paths and span all vectors of sum zero on that component.
This identifies the quotient with the space of vectors of sum zero on \(r+1\) components.
Consequently \(y_0,\ldots,y_N\) are the oriented incidences of a simple graph \(G\) on these \(r+1\) vertices.
Indeed, loops would give zero vectors and parallel edges would agree up to sign.

<a id="rigidity"></a>
## Recovering a missing incidence

Let \(B\) be a simple graph on \(b\ge4\) vertices that stays connected after deleting any set of at most two vertices.
Write \(e_x\) for the coordinate vector of a vertex \(x\).
Suppose \(D\) is an injective linear map from the rational vectors of sum zero on these vertices to the vectors of sum zero on a finite set.
Suppose that \(D\) sends every edge difference of \(B\) to a difference of two distinct coordinate vectors.
Then it does so for every pair of distinct vertices of \(B\).

This is the vertex star argument in the three-connected case of Whitney's theorem, with the signs of the missing difference included.
For attribution I checked the theorem in §3 and the first paragraph of its proof on p. 240 of [A. K. Kel'mans, Russian Mathematical Surveys 43 (1988), no. 5, 239–241](https://www.mathnet.ru/eng/rm2017).
The [edition note](../audits/literature/Kel88/readme.md#edition) identifies the translation used here.
The proof below supplies the needed assertion directly.

The image edges of \(B\) form a connected graph on their used vertices, and the same holds for the image edges of \(B-x\) for each vertex \(x\).
Indeed, in each source graph two distinct incident edges lie on a simple cycle, by joining their other endpoints after deleting the shared vertex.
The cycle columns have a dependence with every coefficient nonzero, and every proper subset is independent by successively removing leaves from a forest.
Injectivity preserves this minimal dependence.
Its image edges lie in one connected component, since otherwise the relation would split over disjoint supports.
Chains of incident edges now give the connectedness assertion.

A connected graph on \(a\) vertices has incidence span equal to the space of sum zero on them, of dimension \(a-1\), by summing along paths.
Thus the image of \(B\) uses \(b\) vertices and the image of \(B-x\) omits exactly one of them, say \(x'\).
Every edge at \(x\) has image incident to \(x'\), since its column lies outside the span of \(B-x\).
The stars at distinct vertices of \(B\) differ, as every vertex has at least three neighbors by the deletion hypothesis.
Therefore the omitted vertices \(x'\) are pairwise distinct, since the edges at \(x\) are exactly those with images at \(x'\).

For distinct \(u,w\), the difference \(e_u-e_w\) belongs to the span of \(B-x\) for every \(x\ne u,w\).
Its image is therefore supported on \(u',w'\), since it belongs to the image span of \(B\).
Write the difference as a sum along a simple path from \(u\) to \(w\).
Only the first edge contributes at \(u'\), giving coefficient \(1\) or \(-1\).
The total sum is zero, proving the assertion.

<a id="length"></a>
## The last edge of every subgraph

In any subgraph of \(G\) on \(n\ge4\) vertices with at least one edge, delete the edge of largest orbit index \(j\), keeping all its vertices.
The remaining graph cannot be three-connected.
Otherwise, for \(m>N\) assume inductively that all \(y_i\) with \(0\le i<m\) are coordinate differences on the quotient vertices.
Restrict \(D=C^{m-j}\) to the space of sum zero supported on the subgraph vertices.
Each remaining edge \(y_i\) has \(i<j\), so its image \(y_{m-j+i}\) is a coordinate difference.
By [the missing incidence argument](#rigidity), \(y_m=Dy_j\) is also a coordinate difference.
This proves the induction starting at \(m=N+1\).
The finite set of coordinate differences cannot contain the whole orbit, a contradiction.

Every subgraph on \(n\ge1\) vertices now has at most
\[
                         f(n)=4\max(1,n-2)-1
\]
edges.
For \(n\le3\) this follows from simplicity.
For \(n\ge4\) and a nonempty edge set, after the last edge is deleted a set of \(k\le2\) vertices separates the rest into two nonempty parts with no edge between them.
Include the separating vertices on both sides, obtaining subgraphs of orders \(n_1,n_2<n\) with \(n_1+n_2=n+k\).
By induction the original number of edges is at most \(1+f(n_1)+f(n_2)\).
If both orders are at least three this is \(4(n+k-4)-1\le f(n)\).
If one order is at most two, the bound is at most \(1+3+f(n-1)=f(n)\).

In particular \(N+1\le f(r+1)<4r\).
The [length inequality (5) of C958 v1](Yin_C_G0958_v1.md#length) gives
\[
                   \frac{\log 2}{\log(1+h)}\le \frac Nr<4 ,
\]
which proves (1).
The argument uses the order of the columns after contraction and needs no vertex action on the original graph.
It excludes a sequence of positive measures with \(h\to0\) for these graph data.
Recovering the missing incidence uses the representation by coordinate differences and leaves the case of arbitrary unimodular lists open.

## Assessment history

### Decision resistance

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:13 |
| status | proved |
| reason | I accept the resistance threshold without a restriction on the power degrees or the factorization of the quotient. The proof uses the graph description after contraction and needs no vertex action on the original graph. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Graph bound](#statement) | Finite connected graphs with the indicated additional incidence and the two integral involutions. |
| argument | [Contraction](#contraction) | Quotient by components and simplicity of the remaining edges. |
| argument | [Rigidity](#rigidity) | Recovering the vertex stars and the signs of missing differences. |
| argument | [Length](#length) | Extension of the orbit, recursive count and strict lower bound. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#collisions) | Power test for comparison, incidence minors and resistance. |
| dependency | [C958 v2](Yin_C_G0958_v2.md#consequences) | Recovery of signed actions from integral isometries. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Ordered orbit in the quotient and the periodic complement. |
| support | [Kel88](../audits/literature/Kel88/readme.md#edition) | Attribution only of the vertex star argument. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#length) | Lower bound on length from the leverage of the extra edge. |
| review | [R2460](../audits/reviews/Yin_R_G2460_v1.md#finding) | Isolated independent review of the graph bound, the extension to isometries and the input scopes. |

## Current assessment

[Selected decision](#decision-resistance)
