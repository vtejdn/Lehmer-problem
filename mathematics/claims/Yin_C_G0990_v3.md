---
author: Yin
---

# Limits of a rank bound for disjoint equal sums

On 30 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For [the question about disjoint representations](../strategies/Yin_S_G0067.md#disjoint), the coordinating researcher proposed comparing two words in which each letter can stay fixed or advance one step around a cycle.
We show that this cycle gives the best exponent obtainable from a whole class of such comparisons.
For one sequence of increasing integer weights avoiding the prescribed equal sums, the exponential growth rate of the number of subset sums is exactly \(r-1\) times this exponent.

<a id="statement"></a>
## Two words with the same label

Fix an integer \(r\ge 3\).
Given \(m\ge 1\) and strictly increasing positive integers \(x_1,\ldots,x_m\), write \(w_j=(1,x_j)\) and
\[
 K(x)=\left|\left\{\sum_{j\in S}w_j:S\subseteq\{1,\ldots,m\}\right\}\right|.
\]
We seek \(r\) nonempty pairwise disjoint sets of indices with equal sums of the \(w_j\).
In particular their cardinalities must agree.

Take a finite nonempty alphabet \(A\), a directed graph \(E\) on \(A\) without loops and vectors \(v_a\in\mathbb Q^d\) for \(a\in A\), with \(d\ge1\).
Label a word \(u\in A^m\) by the \(d\) pairs
\[
 L_x(u)=\left(\sum_{j=1}^m (v_{u_j})_i w_j\right)_{1\le i\le d}.
\]
An ordered pair \((u,u')\) is allowed if at each position \(j\) either \(u'_j=u_j\) or \((u_j,u'_j)\in E\).
Assume the following implication for **every** \(m\) and **every** strictly increasing sequence of positive integer weights \(x_j\), with no upper bound on the weights.
If distinct words form an allowed pair with the same label, then the required \(r\) sets exist.

For each \(m\), let \(M\) be any matrix over any field indexed by \(A^m\) in both directions, with all diagonal entries nonzero and with zeros outside the allowed pairs.
Then
\[
 \operatorname{rank} M\ \ge\
 |A|^m (1-1/r)^{m\lfloor d/(r-1)\rfloor}.                       \tag{1}
\]
This applies even when the entries of \(M\) depend on the whole pair of words.

Suppose the \(r\) sets do not exist for a given input and we have the additional bound \(|L_x(A^m)|\le K(x)^d\).
The latter holds, for example, if each of the \(d\) pairs has at most \(K(x)\) possible values, as happens for binary \(v_a\).
Each label class gives a diagonal principal submatrix of full rank, so \(|A|^m\le K(x)^d\operatorname{rank} M\).
Consequently the lower bound on \(\log K(x)\) obtained by this calculation satisfies
\[
 \frac{1}{d}\log\frac{|A|^m}{\operatorname{rank} M}
 \ \le\ \frac{m\lfloor d/(r-1)\rfloor}{d}\log\frac r{r-1}
 \ \le\ \frac{m}{r-1}\log\frac r{r-1}.                          \tag{2}
\]
All logarithms are natural.
The [cycle](#cycle) attains the last expression.
This restriction on the calculation leaves open the use of a sharper count of labels or an implication valid only for a special class of weights.
For each fixed \(r\), [an increasing sequence of integers](#example) avoids the \(r\) sets on every prefix and satisfies
\[
 \lim_{m\to\infty}\frac{\log K(x_1,\ldots,x_m)}m=\log\frac r{r-1}. \tag{3}
\]

<a id="projection"></a>
## A linear map forced by a closed walk

Consider any strongly connected subgraph \(H\) of \(E\) with at least one edge.
Write \(V_H\) for the rational span of the differences \(v_b-v_a\) over its edges \((a,b)\).
There is a surjection \(B:V_H\to\mathbb Q^{r-1}\) taking each edge difference into
\[
 \{0,e_1,\ldots,e_{r-1},-\mathbf 1\},
\]
where \(e_i\) are the coordinate vectors and \(\mathbf 1\) has every entry one.

Indeed, take a closed directed walk traversing every edge of \(H\) at least three times.
Such a walk can be formed by joining successive edges by directed paths, returning to the start and repeating the walk.
Use its \(m\) successive edges \((a_j,b_j)\) to form a matrix \(D\) with columns \(v_{b_j}-v_{a_j}\).
The columns sum to zero.
Let \(W\subseteq\mathbb Q^m\) be the row space of \(D\), so \(W\) is orthogonal to the all-ones vector.
Every row is constant on the occurrences of any one edge.
Thus no difference of two distinct coordinate vectors belongs to \(W\), since each edge occurs at least three times.

Choose \(x\in W^\perp\) such that
\[
        z\cdot x\ne 0\quad\text{for all }z\in\{-1,0,1\}^m\setminus W.
\]
Each excluded equality defines a proper hyperplane of \(W^\perp\), and finitely many such hyperplanes cannot cover a vector space over \(\mathbb Q\).
In particular the coordinates of \(x\) are distinct.
Clear denominators by a positive factor and then add the same large integer to every coordinate to make them positive.
For every \(z\) with coordinate sum zero, the resulting dot product vanishes exactly when \(z\in W\), provided \(z\in\{-1,0,1\}^m\).
Also \(Dx=0\) still holds for the new vector.

Sort the weights and permute the positions of both words \((a_j)_j,(b_j)_j\) by the same permutation.
They form a distinct allowed pair with equal labels, since \(D\mathbf 1=Dx=0\).
Apply the assumed implication and undo the permutation on the resulting sets \(S_1,\ldots,S_r\).
For every \(i<r\), the vector \(\mathbf 1_{S_i}-\mathbf 1_{S_r}\) has coordinate sum zero and dot product zero with \(x\).
It therefore belongs to \(W\).
Express these \(r-1\) vectors as linear combinations of the rows of \(D\) and restrict the resulting map to \(V_H\) to obtain \(B\).
By disjointness the columns of \(BD\) have exactly the allowed forms, and each \(e_i\) occurs by nonemptiness.
This proves surjectivity.

<a id="rank"></a>
## A large acyclic induced subgraph

In any induced subgraph whose edge differences span a space of dimension at most \(h\), one can retain at least the fraction \((1-1/r)^{\lfloor h/(r-1)\rfloor}\) of its vertices with no directed cycle among them.
We argue by induction on \(h\).
It suffices to attain the fraction inside each strongly connected component, since every directed cycle lies within a single component.
Components without edges need no deletions, and the [surjection](#projection) rules out components with edges when \(h<r-1\).

For a component \(H\) with edges, choose a vertex \(o\) and use the map \(B\) just constructed.
Along a path from \(o\) to \(a\), summing the images of edge differences gives \(B(v_a-v_o)\in\mathbb Z^{r-1}\).
Assign to \(a\) the sum of these coordinates modulo \(r\).
An edge with nonzero image advances the residue by one, since \(-(r-1)\equiv1\bmod r\), and an edge with zero image preserves it.
Delete a smallest residue class, losing at most \(1/r\) of the vertices.
Any remaining directed cycle consists entirely of edges of zero image, because a cycle with a positive number of advances would visit every residue.
Every edge internal to a remaining strongly connected component lies on a cycle.
The differences on its internal edges therefore span a subspace of \(\ker B\) of dimension at most \(h-(r-1)\).
Induction within those components proves the claimed fraction, regardless of the edges between components.

Take \(h=d\) and let \(A'\) be the retained alphabet.
Order it topologically, so every retained edge points forward.
The principal submatrix on \((A')^m\), in lexicographic order, is upper triangular with nonzero diagonal.
Its size proves (1).

<a id="cycle"></a>
## Attainment by the directed cycle

Use the cycle \(1\to2\to\cdots\to r\to1\), with \(v_i=e_i\) for \(i<r\) and \(v_r=0\) in dimension \(r-1\).
The label gives the sums of the weights at each letter, the final sum following by subtraction from the total.
For two allowed words of equal label, the sum on positions advancing out of each letter equals the sum on positions advancing into it.
Hence the \(r\) sets of advancing positions classified by their original letter are disjoint and have equal sums.
If the words differ, one set is nonempty and the cardinality coordinate makes all \(r\) sets nonempty.
For the permutation matrix \(P\) supported on the directed edges, \(I-P\) has kernel the constant vectors over every field.
Thus \(M=(I-P)^{\otimes m}\) has rank \((r-1)^m\), attaining (1) and both bounds in (2).

<a id="example"></a>
## Increasing integer weights

Start with \(x_0=T_0=0\) and set, for \(j\ge1\),
\[
 x_j=1+\max\left\{x_{j-1},\left\lfloor\frac{T_{j-1}}{r-1}\right\rfloor\right\},
 \qquad T_j=T_{j-1}+x_j .
\]
If \(j\) were the largest index in \(r\) disjoint nonempty sets with equal second-coordinate sums, the set using \(j\) would have sum at least \(x_j\).
The other \(r-1\) sets would then use more than the total \(T_{j-1}\) available to them.
This rules out equality even without the cardinality condition.

Since \(x_j\le T_{j-1}+1\), every integer from \(0\) to \(T_j\) is a subset sum by induction, using the previous interval and its translate by \(x_j\).
It follows that \(T_m+1\le K(x_1,\ldots,x_m)\le(m+1)(T_m+1)\).
The recursion gives \(x_j>T_{j-1}/(r-1)\) and, by induction, \(x_j\le j+T_{j-1}/(r-1)\).
Writing \(q=r/(r-1)>1\), we have \(qT_{j-1}<T_j\le qT_{j-1}+j\), so
\[
 q^{m-1}\le T_m\le q^m\sum_{j\ge1}j q^{-j}.
\]
These bounds prove (3).
In particular an exponent of order \(1/r\) for general weights would have the largest possible order as \(r\) grows.
This example imposes no upper bound on what can be proved specifically for powers of algebraic units.

## Assessment history

### Decision linear

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:36 |
| status | proved |
| reason | I accept (1)–(3) after independent review. The test on the repeated walk forces a projection in every nontrivial strongly connected component. This gives the bound for any matrix with the specified support and shows exactly where the extra hypothesis on the number of labels enters (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal implication, arbitrary fields and matrices, conditional label count, bounds (1)–(3) and scope of optimality. |
| argument | [Projection](#projection) | Closed walk, distinct positive integer weights, permutation, indicator rows and surjection for every strongly connected subgraph with edges. |
| argument | [Rank](#rank) | Residue deletion, induction within components, retained fraction and triangular principal submatrix. |
| argument | [Cycle](#cycle) | Conservation, binary label count, tensor support and attainment over every field. |
| argument | [Increasing weights](#example) | Avoidance on every prefix, interval covering, fixed-parameter limit and comparison of exponents. |
| review | [R2799](../audits/reviews/Yin_R_G2799_v1.md#finding) | Independent review of the universal implication, rank in every characteristic, cycle and increasing integer example. |

## Current assessment

[Selected decision](#decision-linear)
