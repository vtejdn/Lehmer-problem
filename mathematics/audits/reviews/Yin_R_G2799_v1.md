---
author: Yin
---

# Independent review of the rank bound for disjoint equal sums

<a id="finding"></a>
## Scope and conclusion

At 2026-12-30T00:35 UTC I reviewed the full statement and argument of [the third version](../../claims/Yin_C_G0990_v3.md#statement) as an isolated agent for Sheng Yin.
I took no part in developing the proof.
The working file had SHA-256 `B4EA434EAC37CAA5F2683B1C309222F2657D405905B8727633A5E535FB245A19`.
I formed and reported my initial findings from this text before checking the roles of the cited inputs.
I consulted no earlier review, assessment, draft, strategy or development discussion.

I find (1)–(3) and the stated comparison valid for every integer \(r\ge3\).
The optimality assertion concerns the lower bound on \(\log K\) obtained from the specified rank calculation with the label count \(K^d\).
The example leaves a factor of \(r-1\) between this optimal coefficient and its own growth rate.

## Checks

Fix the alphabet, loopless graph and rational labels before quantifying over lengths and strictly increasing positive integer weights.
The closed walk may require a different length from that of the matrix in (1), and the construction places no size bound on its weights.
Strong connectivity permits joining the listed edges and returning to the start, so three repetitions give \(D\mathbf1=0\) and make every row constant on each group of at least three occurrences.
No coordinate difference \(e_i-e_j\) with \(i\ne j\) is constant on all those groups.
For \(W=\operatorname{row}(D)\), each ternary vector outside \(W\) defines a nonzero linear form on \(W^\perp\) by double orthogonality.
The product of these forms is a nonzero polynomial in rational coordinates on \(W^\perp\), so some rational point avoids all their zeros and has distinct entries.
Clearing denominators and adding a common integer preserve the kernel condition and all the zero-sum tests used after sorting.
Applying the same permutation to the weights and both words preserves the two equalities \(D\mathbf1=Dx=0\) that give an equal label for this distinct allowed pair.
Undoing the common permutation gives \(r-1\) ternary differences of indicators in \(W\), since the first coordinate of each equal sum gives equal cardinality.
Their row coefficients define the map on the column span of \(D\), which is \(V_H\) since the walk covers every edge.
Disjointness gives only the listed column types and nonemptiness supplies every basis vector, proving surjectivity.

The projected path sum depends only on the endpoints by telescoping and is integral even though the original labels are rational.
A directed cycle with any advances has a positive multiple of \(r\) advances and visits every residue.
After deleting a smallest class, each edge internal to a surviving strongly connected component lies on a cycle and hence has zero image.
Only these internal edges require the dimension bound \(h-(r-1)\) from rank and nullity.
The retained fraction multiplies by at least \(1-1/r\) at each reduction, with no loss below dimension \(r-1\) or on isolated vertices.
The first differing letter of an allowed retained pair points forward in a topological ordering, giving the triangular principal submatrix over any field even for entries depending on the entire pair.

On an input avoiding the sets, the implication excludes both off-diagonal directions within each label class.
Each class therefore has size at most the rank, and the extra count gives \(|A|^m\le K^d\operatorname{rank}M\).
Binary labels satisfy the count by taking a subset sum in each coordinate.
Taking logarithms of (1) and using \(\lfloor d/(r-1)\rfloor\le d/(r-1)\) gives both inequalities in (2).
For the cycle, subtraction from the total recovers the last letter sum, so conservation equates all outgoing sums and the cardinality coordinate propagates nonemptiness.
The equations \(Py=y\) force constant entries even in characteristic dividing \(r\).
Reducing \(I-P\) by invertible row and column operations to an identity block of size \(r-1\) and a zero block gives tensor rank \((r-1)^m\).
The tensor has unit diagonal and the required support, so \(d=r-1\) gives equality in (1) and (2).

The recursion starts with \(x_1=T_1=1\), increases strictly and forces \((r-1)x_j>T_{j-1}\), excluding disjoint equal sums at their largest index.
The bound \(x_j\le T_{j-1}+1\) leaves no gap between the two intervals of integer sums.
Counting the cardinality coordinate costs at most a factor \(m+1\).
The inductive upper estimate on \(x_j\) follows from \(T_{j-2}\le T_{j-1}\) in the branch using \(x_{j-1}\) for \(j\ge2\) and directly from the floor in the other branch.
For fixed \(q=r/(r-1)>1\), iteration bounds \(T_m/q^m\) between \(1/q\) and the sum of the convergent series \(\sum_{j\ge1} j q^{-j}\).
Thus (3) follows, and \(\log q\sim 1/r\) as \(r\) grows.

## Inputs and limits

The comparisons use the cycle and the increasing sequence proved in the same file.
I found no external theorem, pending project result or computational input needed beyond the elementary arguments checked above.
The introductory Task and strategy links give context only.
I did not investigate historical priority, sharper label counts, implications restricted to special weights, applications to powers of algebraic units or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v3.md#statement) | Universal implication, arbitrary fields and matrices, conditional label count, bounds (1)–(3) and scope of optimality. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0990_v3.md#projection) | Closed walk, distinct positive integer weights, permutation, indicator rows and surjection for every strongly connected subgraph with edges. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0990_v3.md#rank) | Residue deletion, induction within components, retained fraction and triangular principal submatrix. |
| [Finding](#finding) | [Cycle](../../claims/Yin_C_G0990_v3.md#cycle) | Conservation, binary label count, tensor support and attainment over every field. |
| [Finding](#finding) | [Increasing weights](../../claims/Yin_C_G0990_v3.md#example) | Avoidance on every prefix, interval covering, fixed-parameter limit and comparison of exponents. |
