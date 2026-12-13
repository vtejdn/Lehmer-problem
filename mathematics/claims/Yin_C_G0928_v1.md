---
author: Yin
---

# Matrix tests for place-dependent errors and a shared-index tensor restriction

<a id="statement"></a>
## A product formula bound with a rank at every place

The [S14 proposal](../strategies/Yin_S_G0014.md#placewise-adelic-gluing) combines a different subtraction at each prime with a [residue-field test in S15](../strategies/Yin_S_G0015.md#witt-jet-decoding).
We give a direct implication for **each** division of the tensor sites into two groups.
In particular, when a proposed gain in a common index is visible as an unbounded factor of matrix rank, a scalar minor already gives a contradiction under the specified height conditions.
One must count all additional indices on both sides of that comparison.

Use natural logarithms and the [absolute values, weights and entry norms of Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001).
We need only rational inputs, or their extensions to \(K=\mathbb Q(i)\).
Write \(n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]\) for \(v\) over \(v_0\), using \(K=\mathbb Q\) as well.
At finite places normalize by \(|p|_v=1/p\) over \(p\), and at infinity use the ordinary modulus.
For arrays in chosen bases use \(F_v\) equal to the maximum entry modulus at finite places and the Euclidean norm of the entries at infinity.
In particular \(\sum_v n_v\log|c|_v=0\) for \(0\ne c\in K\).

<a id="data"></a>
**Definition.**
Let \(X\ne0\) be an array over \(K\), and for each place take a decomposition \(X=E_v+Y_v\) with \(E_v\ne0\) from a fixed finite family of decompositions over \(K\).
Let \(\mathscr L\) be a \(K\)-linear map from the array space to a matrix space, with \(\mathscr L(X)\ne0\).
Use \(k=\operatorname{rank}\mathscr L(X)\), \(r_v=\operatorname{rank}\mathscr L(Y_v)\), and \(r_*=\max_v r_v\).
Define \(\lambda_v\) to be the logarithm of the norm of \(\mathscr L\) from \(F_v\) to matrix operator norm, using the Euclidean vector norms at infinity and maximum vector norms at finite places.
Write
\[
 e_v=\log F_v(E_v),\quad x_v=\log F_v(X),\quad
 d_E=-\sum_v n_v e_v,\qquad h_X=\sum_v n_v x_v,\qquad
                  c_{\mathscr L}=\sum_v n_v\lambda_v .
\]
The three sums are finite since each nonzero array or linear map has maximum entry norm one at all but finitely many finite places, and the local norm of the map at a finite place is its maximum coefficient modulus by testing single-entry inputs.
The product formula applied to any nonzero entry of \(X\) or any nonzero coefficient of \(\mathscr L\) gives \(h_X,c_{\mathscr L}\ge0\), since even at infinity the norms dominate the indicated modulus.

We have
\[
 \boxed{\quad
   \sum_v n_v (k-r_v)_+ (x_v-e_v)_+
                 \le k(h_X+c_{\mathscr L}).
 \quad}                                                               \tag{1}
\]
In particular, if \(d_E>0\),
\[
 \boxed{\qquad
       \frac{r_*}{k}\ \ge\ \frac{d_E-c_{\mathscr L}}{d_E+h_X}.
 \qquad}                                                              \tag{2}
\]
For a flattening into a matrix by grouping indices, the cost \(c_{\mathscr L}\) is zero, since rearrangement preserves the entry norms and operator norm is at most Euclidean entry norm at infinity.
Testing a single entry gives equality of the map norm with one.

Suppose now that the following height conditions from [Ope26l-U001, Proposition 9.3](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) hold for some \(\sigma>0,\ h>2\log(2)/\sigma\):
\[
      d_E\ge\sigma h,\qquad
      \max\left(\sum_v n_v(e_v)_+,\ \sum_v n_v\log^+ F_v(Y_v)\right)
                                                        \le10h .      \tag{3}
\]
Use \(\log^+0=0\).
Here \(h_X\le20h+\log2\), by the triangle inequality at infinity and the strong triangle inequality at finite places.
For each flattening,
\[
               k\le\left(1+\frac{20h+\log2}{\sigma h}\right)r_*
                          <\left(\tfrac32+20/\sigma\right)r_* .       \tag{4}
\]
The maximizing place may be different for different flattenings.

The coordinating agent for Yin developed this calculation for [G0001](../tasks/Yin_T_G0001_v1.md#contract) on 2026-12-13 UTC.
The placement conventions and first hypothesis in (3) are suggested by the source units above.
We assume only the numerical hypotheses and prove the rank implications below without invoking existence of a global tensor functional, any approximation theorem for it or any assertion about Witt polynomials.

<a id="minor"></a>
## One common minor

Choose a nonzero \(k\)-rowed minor of \(\mathscr L(X)\) and denote its determinant by \(c\).
Use the same indices at every place.
On this square block, write \(A=\mathscr L(X)|_{\rm block}\), \(B=\mathscr L(E_v)|_{\rm block}\), so \(\operatorname{rank}(A-B)\le r_v\).
We have
\[
      \log|c|_v\le
          k(\lambda_v+x_v)-(k-r_v)_+(x_v-e_v)_+.                      \tag{5}
\]
At infinity every singular value of \(A\) is at most \(\exp(\lambda_v+x_v)\).
At least \((k-r_v)_+\) are at most \(\exp(\lambda_v+e_v)\), since on the kernel of \(A-B\) the norm is bounded by the latter constant.
This follows by intersecting that kernel with the span of right singular vectors exceeding the proposed bound.
Multiply these estimates, keeping the smaller bound where available.

At a finite place the determinant expansion first gives the bound \(\exp(k(\lambda_v+x_v))\) for the modulus.
If \(e_v<x_v\), the entries of \(A-B\) are also bounded by \(\exp(\lambda_v+x_v)\).
Expand the determinant by columns from \(B\) and \(A-B\).
Every nonzero term must use at least \((k-r_v)_+\) columns from \(B\), with entries bounded by \(\exp(\lambda_v+e_v)\).
The maximum of the estimates on the terms suffices and gives (5).
Applying the product formula to \(c\) proves (1).

For \(r_*<k\), the left side in (1) is at least
\[
          (k-r_*)\sum_v n_v(x_v-e_v)\ =\ (k-r_*)(h_X+d_E).
\]
This gives (2).
For \(r_*\ge k\) the inequality already follows from \(h_X,c_{\mathscr L}\ge0\).
The estimate of \(h_X\) above now proves (4).

One extreme case has a stronger conclusion.
Suppose \(\mathscr L\) is a flattening and a \(k\)-rowed minor of \(\mathscr L(X)\) is a permutation matrix.
At a place with \(F_v(E_v)<1\), this minor remains nonsingular in \(\mathscr L(Y_v)\) because the corresponding error matrix has operator norm less than one.
Indeed a nonzero kernel vector would have its norm preserved by the permutation and strictly decreased by the error.
For \(d_E>0\) one such place exists and works simultaneously for every flattening with this property.

<a id="cuts"></a>
## Accounting for every shared index

Use the [placed tensors, restrictions and shared indices of Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), now with natural logs.
Let \(S\) be a finite set of at least two distinct points in the plane.
For a nonempty \(I\subseteq S\), \(D_I(t)=\sum_{j=1}^t\bigotimes_{i\in I} e_j\) has unit factors at all other sites.
The integer \(t\ge1\) counts the available labels.
Write \(\Delta(I)\) for half the perimeter of the convex hull, using length for a segment and zero for a point.

Use a nonempty proper subset \(C\subset S\) as one side of a matrix flattening, and write \(R_C\) for its rank.
An index on \(I\) crosses \(C\) if \(I\) meets both \(C\) and its complement.
The flattening rank of \(D_I(t)\) is \(t\) when the index crosses and one otherwise, over any field.
In the first case its nonzero submatrix is a permutation matrix after deleting zero rows and columns, and in the other case the tensor factors across the cut.
Flattening ranks multiply under tensor products, are subadditive under sums, and cannot increase under separate linear maps at the sites.
The last assertion follows by composing one matrix map on each side.

Take any nonzero tensor \(U\) over \(K\) on \(S\), and an integer \(m\ge1\).
Let \(X=X_m\) satisfy (3).
Suppose the following two tests hold.

1. \(X\) restricts to
   \[
                   U^{\otimes m}\otimes\bigotimes_I D_I(t_I)
   \]
   by separate linear maps at the sites, or the same restriction exists after reduction at arbitrarily large finite primes with \(U,X,m,t_I\) fixed before the choice of prime.
2. At every place \(v\), \(Y_v\) is the sum of at most \(J\ge1\) restrictions over \(K\) of
   \[
                   U^{\otimes m}\otimes\bigotimes_I D_I(s_I)
   \]
   for one **common** list of sizes \(s_I\).
   The maps can depend on the place and the summand.
   One may also use just the resulting upper bounds on all \(R_C(Y_v)\).

The notation permits trivial indices of size one.
For any fixed cut the rank of the reduction of \(U\) equals its original rank away from finitely many places, since a nonzero maximal minor remains nonzero and the larger minors still vanish after reduction.
The rank of a reduction of \(X\) away from denominators is at most its original rank.
This proves in either version of test 1 that
\[
 R_C(X)\ge R_C(U)^m\!\!\prod_{I\text{ crossing }C} t_I,\qquad
 R_C(Y_v)\le J R_C(U)^m\!\!\prod_{I\text{ crossing }C} s_I .
\]
Write \(A_\sigma=3/2+20/\sigma\).
Division in (4) gives
\[
                   \sum_{I\text{ crossing }C}\log(t_I/s_I)
                                \le\log(J A_\sigma)
                    \quad\text{for every }C .
\]
In fact,
\[
 \boxed{
       \sum_I\Delta(I)\log t_I
                \le\sum_I\Delta(I)\log s_I+\Delta(S)\log(J A_\sigma).
 }                                                                    \tag{6}
\]
To see this, project the plane onto the unit vector \((\cos\theta,\sin\theta)\) and cut at a real threshold \(x\) between the extreme projections of \(S\).
Except at finitely many thresholds per angle, a given \(I\) crosses exactly when \(x\) belongs to its projection interval.
Integrate in \(x\) and then in \(0\le\theta\le\pi\), dividing by two.
The resulting weight is \(\Delta(I)\).
Indeed twice the projected width of a convex polygon is the sum of the absolute projected edge lengths, by following its two monotone chains from an extreme point to the other.
Each edge of length \(l\) contributes \(2l\) upon integrating the absolute projection in \(\theta\).
For a segment the integrated width is twice its length and for a point it is zero.
This proves (6).

In particular, for a single index of size \(m\) shared on all of \(S\) in test 1, with no additional indices in test 2, one obtains \(m\le J A_\sigma\).
Even allowing a common list of extra wires in test 2, the difference between the two geometric costs is bounded when \(S,J,1/\sigma\) stay bounded.
There is no loss depending on the dimensions of \(U\).
A proof constructing both tests from a putative shrinking polynomial with this difference unbounded would yield a contradiction by (6) alone.

<a id="varying"></a>
## Different lists at different places

The common list in (6) is substantive.
There is a weaker bound when test 1 has one full shared index of size \(t\) and test 2 uses sizes \(s_{v,I}\) depending on the place, from a finite menu.
Let
\[
 Q=\sum_v n_v(x_v-e_v)_+,\qquad
 \rho_v=\frac{n_v(x_v-e_v)_+}{Q},\qquad
                      \xi=1-h_X/Q .
\]
The \(\rho_v\) are probability weights, independent of the cut.
We have \(Q\ge h_X+d_E>0\), hence \(\xi\ge d_E/(h_X+d_E)>0\).
For each cut (1) gives
\[
                \sum_v\rho_v\min(1,r_v/k)\ge\xi
\]
using the ranks for that cut.
For \(t>J\) and any \(0<\epsilon<1\), put \(b_C(v)=\sum_{I\text{ crossing }C}\log s_{v,I}\).
On \(b_C(v)<(1-\epsilon)\log(t/J)\) we have
\(r_v/k\le (J/t)^\epsilon\).
Thus the complementary set has weight at least \(\xi-(J/t)^\epsilon\), giving
\[
 \boxed{\quad
     \sum_v\rho_v\sum_I\Delta(I)\log s_{v,I}
          \ge\Delta(S)(1-\epsilon)
                   \big(\xi-(J/t)^\epsilon\big)\log(t/J).
 \quad}                                                               \tag{7}
\]
Indeed multiply the lower bound for that weight by the threshold and use the same projection integral as for (6).
In particular, if \(h_X=o(d_E)\) and \(t/J\to\infty\), the maximum upper resource cost is at least \((1-o(1))\Delta(S)\log(t/J)\) by first fixing \(\epsilon\), then taking it small.
For comparable \(h_X,d_E\) the bound keeps only the stated fraction.

For an illustration of the distinction between the cut tests, take three equilateral vertices and \(t>1\).
For each of the three singleton cuts, a single wire of size \(t\) joining that vertex to another one has cost \(\log t\) and matches the rank \(t\) across the chosen cut.
Their maximum cost is less than \((3/2)\log t\), while one common list matching all these ranks must pay at least \((3/2)\log t\) by the projection integral.
This is an illustration of the rank inequalities only.
It does not realize (3) or either tensor restriction on an arithmetic input.

<a id="scope"></a>
## Use in the Lehmer question

When testing [a residue-field decoding](../strategies/Yin_S_G0015.md#target-and-mechanism), one must distinguish test 1 from an estimate for a geometric functional alone.
One must also account for indices used in selecting a slot, transporting a label, suppressing mismatched slots or paying for multiple restrictions.
An inequality for a functional by itself need not imply the literal restriction or the rank bounds of test 2.
In particular no claim here is made about the existence proofs underlying [Ope26k](../audits/literature/Ope26k/readme.md) or the more general constructions in [Ope26l](../audits/literature/Ope26l/readme.md).
The calculation supplies neither a tensor satisfying the two tests with a strict excess on every shrinking family nor a resolution of the [unrestricted gap](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision not-adopting-an-absolute-bound

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:17 |
| status | open |
| reason | R1669 verifies the displayed inequalities but excludes an unqualified bound for the difference after (6). The reverse example in v10 rules out a two-sided bound. The scope of the main result and the corrected one-sided conclusion are selected together in v10. This version receives no unqualified proved assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original candidate](#statement) | Includes the original interpretation after (6), without adoption of an unrestricted boundedness assertion. |
| support | [One-sided correction](Yin_C_G0928_v10.md#statement) | Replacement for the interpretation, including conditions on the factor multiplying the rank. |
| support | [Reverse example](Yin_C_G0928_v10.md#reverse) | Failure of boundedness in the other direction. |
| review | [R1669](../audits/reviews/Yin_R_G1669_v1.md#finding) | Independent finding covering the displayed inequalities and identifying the excluded interpretations. |

## Current assessment

[Selected decision](#decision-not-adopting-an-absolute-bound)
