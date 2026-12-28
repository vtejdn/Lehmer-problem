---
author: Yin
---

# A linear length bound for unimodular segments of a cyclic orbit

<a id="origin"></a>
## Can the segment have unbounded length relative to the rank?

On 28 December 2026 UTC I investigated the [common list in S40](../strategies/Yin_S_G0040.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [graph case](Yin_C_G0958_v4.md#length) propagates a missing edge by translating every earlier edge of one subgraph.
I proposed applying the same idea inside any unimodular list, provided the missing column can be added in every surrounding unimodular configuration.
A delegate proved [simultaneous completion for a dense graph](Yin_C_G0958_v5.md#statement).
Here I show how to find such a graph with one prescribed deletion in any sufficiently long ordered list.
The resulting bound applies without a bound on the number of irreducible factors and without preserving degrees under powers.

<a id="statement"></a>
## Orbit length and the cost of the two forms

Let \(C\in\mathrm{GL}_r(\mathbb Z)\), \(r\ge1\), have spectral radius greater than one.
Let \(y_0\in\mathbb Z^r\) be cyclic, so that \(y_i=C^i y_0\) for \(0\le i<r\) form a rational basis.
For some \(N\ge r-1\) suppose \(y_0,\ldots,y_N\) are unimodular, meaning that every rational basis among them has absolute determinant one.
Then
\[
             N+1\le 5(r-2)\quad(r\ge4),\qquad N<5r\quad(r\ge1).       \tag{1}
\]
The same conclusion holds when all nonzero maximal minors have the same absolute value, in the coordinates of the first basis.
Indeed all coordinates in that basis are integral by replacement of one column at a time, and the matrix of \(C\) in this basis is the integral companion of its characteristic polynomial.

In the notation of [C958 v1](Yin_C_G0958_v1.md#statement), suppose an integer list \(E\) of full row rank satisfies \(H=EE^\top\) and that \([E\ v]\) is unimodular.
For arbitrary integral involutions \(S,T\) preserving \(H,H+vv^\top\), respectively, we have
\[
           \boxed{\quad m(\chi_{ST})>0
                    \ \Longrightarrow\ h=v^\top H^{-1}v>2^{1/5}-1 .\quad}     \tag{2}
\]
More generally (2) holds under the [common signed actions](Yin_C_G0958_v1.md#columns) if the [ratio of maximal determinants](Yin_C_G0958_v1.md#minors) there is one.
In the graph case [C958 v4](Yin_C_G0958_v4.md#statement) gives the larger threshold \(2^{1/4}-1\).

<a id="ordered"></a>
## An ordered graph with one edge to be recovered

Give a simple graph a linear order on its edges.
In each nonempty subgraph remove its last edge but keep all its vertices.
We seek a subgraph for which the result on \(n\ge5\) vertices has at least \(3(n-1)\) edges and stays connected after deleting any set of at most three vertices.
If there is no such subgraph, every subgraph on \(n\ge7\) vertices has at most
\[
                         f(n)=5(n-3)-1                                 \tag{3}
\]
edges.

Use induction on \(n\), keeping the ordinary bound \(\binom n2\) at smaller orders.
If the initial count is at most \(3(n-1)\), then (3) follows at once.
Otherwise after deleting the last edge there must be a set of \(k\le3\) vertices separating the remaining vertices into two nonempty parts with no edge between them.
Include the separating vertices on both sides to get two subgraphs of orders \(n_1,n_2<n\) with \(n_1+n_2=n+k\).

If both orders are at least seven, the initial count is at most \(1+f(n_1)+f(n_2)\le f(n)\).
If \(n_1\le6\) and \(n_2\ge7\), set \(a=n_1-k=n-n_2\ge1\).
In addition to the second subgraph there are at most
\[
                 1+\binom a2+ak\le 5a
\]
edges, since \(a\le6-k\) gives \(1/a+(a-1)/2+k\le1+(5+k)/2\le5\).
This gives (3) and also handles the reversed orders.

If both orders are at most six and \(n\ge10\), the bound \(1+2\binom62=31\le f(n)\) suffices.
For \(7\le n\le9\), at least \((n_1-k)(n_2-k)\) pairs are unavailable after the deletion.
This product is at least \((6-k)(n-6)\), since \((6-n_1)(6-n_2)\ge0\).
Hence the initial count is at most \(1+\binom n2-3(n-6)\), giving \(19,23,28\) at these three orders, respectively.
All three satisfy (3).

<a id="density"></a>
## Finding the ordered graph in a regular matroid

Let a simple unimodular list have a linear order, where simple excludes zero columns and parallel pairs.
The configuration we seek consists of an injective rational linear image of the edge differences of a simple graph, up to independent signs, with the inherited order.
Removing the last of these edges must leave the graph described before (3).
I claim that in the absence of this configuration the number \(m\) of columns satisfies
\[
        m\le 1,3,6\ \text{in ranks }1,2,3\text{ respectively},
        \qquad m\le 5(r-2)\quad(r\ge4).                              \tag{4}
\]
Every sublist in its span inherits unimodularity in the intersection lattice.
Indeed each basis of that span selected from the sublist extends to a lattice basis from the whole list.
The [binary representation and regularity argument](Yin_C_G0958_v5.md#regular) gives the bounds through rank three, since seven distinct nonzero binary triples would give the excluded Fano matroid.

Proceed by induction for \(r\ge4\).
The [separation consequence of Seymour's theorem](../audits/literature/Sey80/Yin_U001.md#decomposition) leaves four cases.

* A graphic representation can be taken in [incidence coordinates](Yin_C_G0958_v5.md#graphic) and is simple on removing unused vertices.
  If there is more than one component with edges, the component split is a separation of order one, handled below.
  Otherwise \(n=r+1\) and (3) gives the result when \(n\ge7\).
  At \(n=5,6\) simplicity gives \(10,15\) as required.
* For a [simple cographic matroid](Yin_C_G0958_v5.md#cographic) we have \(m\le3r-3\) or \(m=r\), by the count there with at least one nontrivial component or with none.
  Either bound suffices.
* The matroid \(R_{10}\) has ten elements, at most \(5(r-2)\).
* In a partition \(X,Y\) as in the separation conclusion write
  \[
               k=r_X+r_Y-r\le2,\qquad
                  |X|,|Y|\ge2^k ,
  \]
  with \(r_X,r_Y\) the ranks.
  Both ranks exceed \(k\) by the binary count, so both are less than \(r\).
  If both are at least four, induction bounds the sum by \(5(r+k-4)\le5(r-2)\).
  If \(r_X\le3\), the columns outside the span of \(Y\) are in \(X\) and there are at most
  \[
                         2^{r_X}-2^k\le5(r_X-k)
  \]
  of them, using the binary spans and their intersection of dimension \(k\).
  Membership in the span is the same over both fields by equality of ranks on sublists.
  The list of all columns in the span of \(Y\) has rank \(r_Y\).
  For \(r_Y\ge4\) induction on that list and the last bound give (4).
  When both ranks are at most three and at least one is at most two, the original partition has at most \(3+6=9\) elements.
  With both ranks three the direct bound is twelve, sufficient if \(r\ge5\).
  If \(r=4\), then \(k=2\), so there are at most four columns outside the span of \(Y\) and six inside.
  The same reasoning applies with \(X,Y\) interchanged.

This proves (4).

<a id="propagation"></a>
## Translating the earlier columns

The orbit in (1) has no zero or parallel columns, even after continuing indefinitely.
Indeed a parallel pair gives \(C^j y_0=b y_0\) for some \(j>0\) and rational \(b\ne0\).
By cyclicity \(C^j=bI\), so \(|b|=1\) by the determinant, contradicting the spectral radius.
If (4) failed for the initial segment, take the indicated ordered graph with last edge at index \(i\) and denote the graph after its deletion by \(H_0\).

For \(m>N\) assume inductively that the list through index \(m-1\) is unimodular.
Apply \(C^{m-i}\) to the copy of the graph.
The images of the edges of \(H_0\) occur up to signs in the current list, since every corresponding index \(j<i\) becomes \(m-i+j<m\).
This is an injective copy.
By [the completion theorem](Yin_C_G0958_v5.md#statement) the missing difference \(y_m\) can be adjoined while preserving unimodularity, regardless of the other columns.
The induction starts at \(m=N+1\).
Thus every finite initial segment is unimodular, impossible since the simple binary bound is \(2^r-1\) at this fixed rank.
This proves (1).

<a id="cost"></a>
## Applying the length bound

If \([E\ v]\) is unimodular, \(E\) is unimodular by full rank.
By [recovery of signed actions](Yin_C_G0958_v2.md#consequences), both involutions then give the signed permutations required in the common list argument.
The full determinant ratio is one.
Assume more generally these signed actions and ratio one, with \(m(\chi_{ST})>0\).
In the cyclic quotient of dimension \(r>0\) the first \(r\) columns are a basis and the [minor comparison](Yin_C_G0958_v1.md#minors) bounds all maximal minors by one in this basis.
They are integral by the recurrence of the monic integral unit polynomial of the quotient.
The quotient still has an exterior eigenvalue.
Applying (1) and the [length comparison of C958 v1](Yin_C_G0958_v1.md#length) gives
\[
              \frac{\log2}{\log(1+h)}\le N/r<5 ,
\]
which proves (2).
It excludes arbitrarily small cost in this class, even with repeated factors, roots of unity and arbitrary coincidences between powers.
The conclusion is a lower bound for the cost in these presentations.
A positive lower bound for the measure itself does not follow from the upper estimate by that cost.

## Assessment history

### Decision linear-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:25 |
| status | proved |
| reason | I accept the density induction, propagation in the full list and passage to the integral cyclic quotient after the independent check. The lower bound concerns cost and leaves the unrestricted gap open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Orbit and cost](#statement) | A cyclic expanding integral orbit and the two sufficient conditions on columns. |
| argument | [Ordered graph](#ordered) | The last edge and a connected subgraph on its vertices. |
| argument | [Density](#density) | The linear bound in the absence of such a graph. |
| argument | [Propagation](#propagation) | Extending the segment until boundedness contradicts expansion. |
| argument | [Cost](#cost) | Passage to the cyclic quotient and strict inequality. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#statement) | Conventions for the two forms. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#bound) | Direction of the comparison with logarithmic measure. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#columns) | Signed actions and quotient orbit. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#minors) | Ratio of maximal determinants and normalization. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#length) | Length required by small cost. |
| dependency | [C958 v2](Yin_C_G0958_v2.md#consequences) | Signed actions for unimodular lists. |
| dependency | [C958 v4](Yin_C_G0958_v4.md#statement) | The stronger bound in the graph case for comparison. |
| dependency | [C958 v4](Yin_C_G0958_v4.md#length) | Precedent for translating an ordered graph. |
| dependency | [C958 v5](Yin_C_G0958_v5.md#regular) | Binary rank bounds and regularity. |
| dependency | [C958 v5](Yin_C_G0958_v5.md#graphic) | Incidence coordinates. |
| dependency | [C958 v5](Yin_C_G0958_v5.md#cographic) | Size bound in the cographic case. |
| dependency | [C958 v5](Yin_C_G0958_v5.md#statement) | Adding the missing difference in the presence of all other columns. |
| support | [Sey80](../audits/literature/Sey80/Yin_U001.md#decomposition) | The small separation criterion and exceptional size. |
| review | [R2463](../audits/reviews/Yin_R_G2463_v1.md#finding) | Isolated independent review of the orbit theorem, both applications and the direct inputs at the stated depth. |

## Current assessment

[Selected decision](#decision-linear-orbit)
