---
author: Yin
---

# One signed cycle and a shear given by a partial permutation

<a id="origin"></a>
## Pricing the nonzero entries

I developed this construction for Sheng Yin on 31 December 2026 UTC under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [bounded layer realization](Yin_C_G1017_v4.md#statement) uses a succession of upper and lower shears to handle large coefficients.
The [cost of one local change](Yin_C_G1017_v5.md#statement) makes it useful to control the exact number of entries beyond a permutation.
I asked whether one could restrict to a single upper shear with no repeated row or column, retaining irreducibility on the inputs needed for the [bounded propagation question](../strategies/Yin_S_G0081.md#six).
The construction uses more time copies and has an exact rank cost.

<a id="statement"></a>
## The class and the gap

For \(G\ge1\) use the standard symplectic form \(x^\top y'-y^\top x'\) on \(G\) real coordinate pairs.
The interleaved order lists \(x_i,y_i\) together.
In a cyclic ordering of the pairs take the signed permutation \(J\) moving each pair to the next, with \((x_G,y_G)\) sent to \((-y_G,x_G)\) at the closing step.
It has one cycle on the \(2G\) individual coordinates and the product of its signs is negative.
Use
\[
                        M=J U(S),\qquad U(S)(x,y)=(x+Sy,y),           \tag{1}
\]
where \(S\) is symmetric with entries in \(\{0,1,-1\}\) and at most one nonzero entry per row and per column.
Both factors preserve the symplectic form by substitution.
The spatial order for measuring bandwidth may permute the coordinate pairs simultaneously.
Thus (1) is specified in cyclic order even when the spatial order is different.
We may also conjugate by diagonal sign changes common to both entries of each pair, or by changing the signs of all the \(y\) coordinates.
The last operation negates the form and takes a symplectic matrix to a symplectic matrix.

Write \(\|L\|_1\) for the sum of absolute coefficients of a polynomial \(L\) and \(\Lambda(L)=\|L\|_1-2\).
Use the total logarithmic Mahler measure with [Haar probability](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(g\ge4\), \(c_i\in\mathbb Z\), put
\[
 Q(X)=X^{2g}+1-\sum_{i=1}^{g-1} c_i (X^i+X^{2g-i})-c_g X^g,\qquad
 A=\max(1,|c_1|,\ldots,|c_g|).
\]

For each power \(q\) of nine with \(q\ge 4A+1\), put \(b=9q,\ G=gb\).
There is a matrix of the form (1) such that
\[
             \det(XI-M)=Q(X^b),\qquad
             \operatorname{rank}(M-J)=\Lambda(Q)
                      =2\sum_{j<g}|c_j|+|c_g|.                      \tag{2}
\]
Both \(M\) and \(M^{-1}\) have bandwidth at most \(239\) in the same spatial order.
Each has all entries in \(\{0,1,-1\}\), at most two nonzero entries in any row or column and exactly \(2G+\Lambda(Q)\) nonzero entries.
After the allowed sign changes one may require \(S\) to be nonnegative, while allowing the corresponding signs on \(J\).
The shear of rank \(k=\Lambda(Q)\) gives precisely \(k\) singular values of \(M\) greater than one, all equal to \((1+\sqrt5)/2\).
The eigenvalue cost is \(m(Q)\).

Among all representations (1) of \(Q(X^b)\), for every positive integer \(b\) for which one exists, the rank is at least \(\Lambda(Q)\).
Also
\[
                            |c_j|\le jb\qquad(1\le j\le g).           \tag{3}
\]
Consequently the least dilation needed in the worst case at height at most \(A\) is of order \(A\), uniformly for all \(g\ge4\).
The upper bound can require the bandwidth condition and a power of nine, and the lower bound allows arbitrary positive integers and no bandwidth condition.

Fix any function \(L\) of positive integers tending to infinity with arbitrarily slow growth allowed.
The unrestricted Lehmer gap is equivalent to a uniform positive gap for the total measures of the irreducible characteristic polynomials in (1), even requiring both bandwidth bounds, \(S\) nonnegative after the sign changes, the two nonzero entry limits in each direction and \(k=\operatorname{rank}(M-J)\le L(G)\).
One may in addition require the rank to attain the lower bound \(\Lambda(\det(XI-M))\).
The assertions about the matrices in (1) do not require a separate assumption about a bound on the coefficients of their characteristic polynomials.

<a id="lower"></a>
## The price of each coefficient

By the [cyclic determinant calculation](Yin_C_G1017_v4.md#cycle), in the order and signs of (1) before any conjugation,
\[
            \det(XI-M)=X^{2G}+1-\sum_{j,l=1}^G S_{jl}X^{G+j-l}.       \tag{4}
\]
The only terms of degrees zero and \(2G\) are the indicated endpoints.
The number of entries contributing to degree \(jb\), \(1\le j\le g\), is at most \(jb\) because \(l-j'\) must equal \(G-jb\) for an entry in row \(j'\), column \(l\).
This gives (3).
Every nonzero entry costs one in rank because its row and column are unique among the occupied entries.
Also \(\operatorname{rank}(M-J)=\operatorname{rank}S\) since \(J\) is invertible.
The triangle inequality in each degree proves the asserted lower bound.
Taking \(c_1=A\) and the other coefficients zero shows the lower bound on the worst case dilation.

On the individual coordinates \(U(S)\) acts by disjoint two-coordinate shears.
Each occupied entry \(S_{jl}\) acts on \(x_j,y_l\), and these coordinate sets are disjoint even for the two opposite entries of a symmetric pair.
The inverse negates \(S\).
Multiplication by the signed permutation on either side preserves row and column count bounds, the total number of nonzero entries and singular values.
Each of the elementary blocks has squared singular values given by the two roots of \(T^2-3T+1\), by the trace and determinant of its transpose times itself.
This proves all the counts and the singular value statement at the indicated rank.

<a id="placement"></a>
## Assigning the entries without cancellation

Put \(r=9g\), and as in [C1017 v4](Yin_C_G1017_v4.md#cycle) take
\[
  i_j=\lfloor9j/2\rfloor,\quad k_j=r-\lceil9j/2\rceil\quad(1\le j<g),
                  \qquad a_*=i_{g-1}+1 .
\]
All these positions are distinct.
Write \(q=4l+1\), so \(l\ge A\).
Index the \(G=rq\) pairs by \((s,a)\) with \(1\le a\le r\), \(0\le s<q\), in the cyclic order with index \((a-1)q+s+1\).
Thus the successor increases \(s\) by one until the transition from \((q-1,a)\) to \((0,a+1)\), taking \(r+1\) to mean one.
Only the transition out of \((q-1,r)\) includes the quarter turn.

For each \(1\le j<g\), at the \(|c_j|\) times \(s=l,\ldots,l+|c_j|-1\), put \(\operatorname{sgn}c_j\) in \(S\) between the two positions \((s,i_j)\) and \((s,k_j)\), in both directions.
For \(s=l,\ldots,l+|c_g|-1\), use the diagonal position \((s,a_*)\) with entry \(\operatorname{sgn}c_g\).
All zero coefficients give empty lists.
Every other entry vanishes.
This is a symmetric signed partial permutation with the required number of entries.
The difference of the two indices for \(j<g\) is
\((k_j-i_j)q=(r-9j)q=G-jb\).
Equation (4) gives exactly (2).
The least power of nine satisfying the stated size condition is less than \(9(4A+1)\), giving the worst case upper bound.

All occupied diagonal entries have the same sign.
If that sign is negative, changing the sign of all \(y\) coordinates conjugates \(U(S)\) to \(U(-S)\).
Now for each negative off-diagonal pair change both signs at one of its two positions.
The pairs have disjoint endpoints and this leaves the diagonal unchanged, giving a nonnegative shear.
All changes are conjugations of the entire matrix, including \(J\).
The sign product on the cycle is unchanged because each individual coordinate sign occurs twice.
All counts and norms above are invariant under these conjugations.

<a id="order"></a>
## A common spatial order

Use the [linear arrangement of C1017 v4](Yin_C_G1017_v4.md#line) with \(q\) copies and the same groups of labels.
For completeness, put \(i_0=0\) and \(k_0=r\).
Group \(j<g\) consists of the labels in \((i_{j-1},i_j]\) and \([k_j,k_{j-1})\), adding \(r\) to group one.
The central group consists of the labels strictly between \(i_{g-1}\) and \(k_{g-1}\).
Each group has at most ten labels and successive labels cyclically stay in the same or neighboring groups.
Every pair of coupled labels belongs to a single group.

List these groups in increasing order and in each use bins numbered from zero through \(2l\).
Place \((0,a)\) at the boundary facing the group of the cyclic predecessor of \(a\), and \((4l,a)\) at the boundary facing the successor's group.
Use bin zero for transitions internal to the group.
Thus every transition closing the time interval is inside one bin or between consecutive bins.
For each fixed label \(a\), move through the bins by unit steps between the prescribed endpoints with bins \(l,2l,l\) at times \(l,2l,3l\).
There are at most four visits to any bin by one label, hence at most forty pairs per bin.
During all specified times with nonzero entries of \(S\) the coupled labels at that time are in the same bin.
In the resulting order the displacement of the cycle is at most eighty pair slots and the displacement of the shear is at most thirty-nine.
The turn at the last cyclic label acts only within one pair before moving it.
The inverse uses the same two displacement bounds in reverse order.
Thus the scalar bandwidth of each matrix in interleaved order is at most \(2(80+39)+1=239\).
These estimates hold for arbitrarily large eligible \(q\).

<a id="equivalence"></a>
## A restriction on the number of extra entries

Substitution of \(X^b\) preserves the circle average of the logarithm by periodicity.
Suppose the unrestricted positive gap fails and take [shrinking strict records](Yin_C_G0933_v35.md#records).
Eventually these have the form \(Q\) in the statement.
The [successive cubic norm calculation](Yin_C_G1017_v4.md#power) proves \(Q(X^b)\) irreducible since \(b\) is a power of three and \(Q\) is minimal through its own degree.
For each such input separately increase \(q\) through powers of nine until \(L(9gq)\ge\Lambda(Q)\) as well.
This is possible for any \(L\) tending to infinity.
The absolute coefficient sum is unchanged by the substitution, so the exact rank also equals \(\Lambda(Q(X^b))\).
The resulting irreducible characteristic polynomials in the restricted class have positive measures tending to zero.
Conversely all characteristic polynomials there are nonzero integer polynomials and any unrestricted gap applies.

The construction permits the dimension to grow according to the given coefficients and the function \(L\).
It gives no independent prescription for coefficients of small positive measure.
The number of permitted nonzero entries beyond the cycle can grow slowly with dimension and is not required to be bounded.

## Assessment history

### Decision cycle-and-shear

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:06 |
| status | proved |
| reason | I adopt (1) through (4) and the equivalence after R3120. I checked the count on each diagonal, the disjoint occupied coordinates, the single cycle sign, the common spatial order and both displacements. The sign changes act on the cycle as well as the shear. The dilation may be increased after fixing each polynomial to meet any given diverging allowance. The rank is optimal within this single shear class even with no bandwidth bound. The representation still needs the original coefficients and does not settle their measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v6](#statement) | One signed cycle and an upper shear by a signed symmetric partial permutation realize every monic reciprocal polynomial of the stated degrees after a dilation. Rank is exactly the coefficient length minus two. Entries in both directions have absolute value at most one with at most two per row or column and bandwidth at most 239. Any diverging rank allowance retains the unrestricted gap equivalence for irreducible characteristic polynomials. |
| argument | [Minimum cost](#lower) | Exact count of entries and singular values and lower bounds on dilation and rank. |
| argument | [Construction](#placement) | Disjoint copies of a pair at every prescribed index difference and the sign changes. |
| argument | [Spatial order](#order) | One bandwidth bound for both directions. |
| argument | [Gap comparison](#equivalence) | Dilation and the order of the quantifiers for the rank allowance. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability integral. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#cycle) | Cyclic determinant identity. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#line) | Folding the time copies on a line. |
| dependency | [C1017 v4](Yin_C_G1017_v4.md#power) | Irreducibility by successive cubic norms. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record inputs. |
| support | [C1017 v4](Yin_C_G1017_v4.md#statement) | Earlier layer and bandwidth bounds. |
| support | [C1017 v5](Yin_C_G1017_v5.md#statement) | Cost of a local change. |
| review | [R3120](../audits/reviews/Yin_R_G3120_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-cycle-and-shear)
