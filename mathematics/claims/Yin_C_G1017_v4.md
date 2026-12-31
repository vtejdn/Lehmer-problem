---
author: Yin
---

# Boundedly many layers of positive twists and banded integral symplectic matrices

<a id="origin"></a>
## Can a bound on local operations give a gap?

I developed this construction for Sheng Yin on 31 December 2026 UTC under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [fixed color test](../strategies/Yin_S_G0081.md#relative) asks about all embeddings of the output.
In [C1017 v2](Yin_C_G1017_v2.md#statement) one coordinate can meet many others successively.
Here I first distribute each coefficient to an entry selected by a difference of positions.
I then put consecutive operations on different copies of each pair and interleave those copies on a line.
The substitutions have to preserve both the measure and, for the stronger equivalence, irreducibility.

<a id="statement"></a>
## A fixed number of layers suffices

For \(g\ge4\) and integers \(c_1,\ldots,c_g\), set
\[
  Q(X)=X^{2g}+1-\sum_{j=1}^{g-1} c_j(X^{2g-j}+X^j)-c_g X^g,\qquad
  H=1+\max_{1\le j\le g}\log(1+|c_j|).
\]
Use the alternating colors \(t=\exp(2\pi\mathrm i/6),u=t^{-1}\), the two allowed types of twists and the quotient of [C1017 v2](Yin_C_G1017_v2.md#statement).
A layer consists of twists on disjoint intervals of color positions, performed in any order.
Each layer also takes at most twelve successive rounds of disjoint positive adjacent moves.

There are absolute positive integers \(C,D\) such that for every \(Q\) above one can take a power \(b\) of nine, \(9\le b\le C H\), and use \(G+1\) pairs of colors with \(G=gb\).
Some word of at most \(D\) layers has quotient matrix \(M\) with
\[
         F(X)=\det(XI_{2G}-M)=Q(X^b),\qquad P(X)=F(X)^2,\qquad
               m(F)=m(Q),\quad m(P)=2m(Q).                           \tag{1}
\]
As in v2, \(P\) includes both coefficient embeddings even if they agree.
In the interleaved order \(x_1,y_1,\ldots,x_G,y_G\) of the integral symplectic coordinates, \(M\) and \(M^{-1}\) both have integral entries of absolute value at most \(C\).
They have bandwidth at most \(C\), meaning that the entry in row \(i\), column \(j\) vanishes if \(|i-j|>C\).
We allow an increase of the same absolute \(C\) in these conclusions.

If \(Q\) is a [strict record](Yin_C_G0933_v35.md#records), \(F\) is irreducible over the rationals.
Consequently the unrestricted Lehmer gap is equivalent to a uniform gap for \(m(P)>0\) even with the layer bound and irreducibility of \(F\).
It is also equivalent to a uniform gap for the positive total measures of irreducible characteristic polynomials of integral symplectic matrices of all even dimensions satisfying just the indicated bounds on entries and bandwidth of the matrix and its inverse.
These assertions concern fixed suitable absolute constants, with no bound on dimension.

<a id="cycle"></a>
## A cyclic shift with one rotation

In the rest of the proof one pair of coordinates means a pair \(x_i,y_i\) in the symplectic space.
Use \(r=9g\) such pairs initially, and write \(x,y\) as columns of length \(r\).
Write \(U(S)(x,y)=(x+Sy,y)\) for any symmetric integral \(S\).
Apply \(U(S)\), then rotate the last pair by \((a,b')\mapsto(-b',a)\), then move every pair to the next position cyclically, with pair \(r\) moving to position one.
Denote the product by \(T\).
Then
\[
                 \det(XI-T)
             =X^{2r}+1-\sum_{j,k=1}^r S_{jk}X^{r+j-k}.                \tag{2}
\]
Indeed in \(XI-T\) the equations other than the row for \(y_1\) are
\[
 Xy_{i+1}=y_i,\quad Xx_{i+1}=x_i+(Sy)_i\quad(1\le i<r),
 \qquad Xx_1=-y_r.
\]
Eliminating \(y_2,\ldots,y_r\) and then all the \(x_i\) over the Laurent polynomial ring gives
\[
 y_i=X^{1-i}y_1,\qquad
 x_r=-X^{1-2r}y_1+\sum_{j<r} X^{j-r}(Sy)_j .
\]
Thus \(Xy_1-x_r-(Sy)_r\) is \(X^{1-2r}\) times the right side of (2) times \(y_1\).
Each of the \(2r-1\) pivots is \(X\), so monicity proves the identity, with multiplicities.

For \(1\le j<g\), put \(i_j=\lfloor9j/2\rfloor\) and \(k_j=r-\lceil9j/2\rceil\).
Take \(S_{i_j k_j}=S_{k_j i_j}=c_j\).
Take one diagonal entry \(S_{aa}=c_g\) at \(a=i_{g-1}+1\), and set every other entry to zero.
Since \(k_j-i_j=r-9j\), (2) gives
\[
                              \det(XI-T)=Q(X^9).                      \tag{3}
\]

Put \(i_0=0,k_0=r\).
For \(1\le j<g\) take as group \(j\) the indices
\[
                i_{j-1}<a\le i_j \quad\text{or}\quad k_j\le a<k_{j-1}.
\]
Add \(r\) to group one.
Group \(g\) consists of the indices strictly between \(i_{g-1}\) and \(k_{g-1}\).
The groups partition the \(r\) pairs and have sizes between eight and ten.
In fact the two intervals in each group before adding \(r\) have combined size nine, and the final central interval has size eight.
The cyclic successor of each index belongs to the same group or a neighboring group.
The shear \(U(S)\) has just one specified symmetric term within each group.

<a id="time"></a>
## Distributing the calculation over several copies

The [calculation on four pair indices](Yin_C_G1017_v2.md#integers) gives each group's term using \(O(H)\) elementary operations confined to that group.
For precision about locality we use, on labels within the group, the following list.
Write \(e_i\) for the corresponding coordinate columns.
The list consists of
\[
    U(e_i e_i^\top),\quad U((e_i+e_j)(e_i+e_j)^\top),\quad
    L(-(e_i-e_j)(e_i-e_j)^\top),                                     \tag{4}
\]
their inverses and exchanges of two coordinate pairs.
Here \(i\ne j\) and \(L(C)(x,y)=(x,y+Cx)\).
The off-diagonal upper shear with parameter \(e_i e_j^\top+e_j e_i^\top\) uses the second shear and two inverse diagonal shears.
The proof of [v2, (4)](Yin_C_G1017_v2.md#integers) only needs these operations on four labels, so neither the last slot of the whole space nor a lower shear on one label is needed for this part.
Choose an absolute \(C_0\ge1\) so each list has length at most \(C_0 H\).

Choose \(m=4l+1\) to be the least power of nine with \((m-1)/4\ge C_0 H\).
Such \(m\) exists since powers of nine are one modulo four, and \(m=O(H)\).
Use \(m\) copies of the \(r\) pairs, with labels \((s,a)\) for \(0\le s\le4l,\ 1\le a\le r\).
Set \(G=mr\), \(b=9m\).
In copy \(s=l,\ldots,2l-1\), apply the next operation of (4) in each group in parallel, padding a finished list by identities.
In copy \(4l\) rotate pair \(r\) as in (2).
Use identity operations in the remaining copies.
After these simultaneous actions permute the coordinate pairs by
\[
 (s,a)\longmapsto
 \begin{cases}
 (s+1,a),&0\le s<4l,\\
 (0,a+1),&s=4l,\ a<r,\\
 (0,1),&s=4l,\ a=r.
 \end{cases}                                                       \tag{5}
\]
Let \(M\) be the matrix of this one step, including the permutation.
Along one cycle of the copies, the ordered product of the linear maps between successive copies is \(T\) starting at copy zero.
The characteristic polynomial is \(\det(X^m I_{2r}-T)\).
Indeed, writing \(A_s\) for each map to the next copy including the last permutation of the \(r\) labels, the first \(m-1\) equations \(X v_{s+1}=A_s v_s\) eliminate the later copies with pivot blocks \(XI_{2r}\).
The last row of blocks becomes \(X^{1-m}(X^m I_{2r}-A_{m-1}\cdots A_0)v_0\).
The powers of \(X\) cancel in the determinant and monicity fixes the sign.
Together with (3) this gives \(F=Q(X^b)\).

<a id="line"></a>
## Ordering the copies on a line

We now choose a single linear order on the \(G\) pairs.
Every operation in (4) at one time and group will involve pairs at bounded distance.
The permutation (5) will simultaneously move each pair through a bounded distance.

Temporarily list the groups in increasing order and within each group use bins \(0,\ldots,2l\) in order.
We will reverse the entire list at the end.
Place the label \((0,a)\) at the boundary of its group facing the group of the cyclic predecessor of \(a\).
If the predecessor belongs to the same group, choose bin zero.
Similarly place \((4l,a)\) at the boundary facing the group of the successor, using bin zero if it is the same group.
For a successor step within one group the two endpoint bins therefore coincide.
For a step between groups they are consecutive in the list of bins.

For each fixed \(a\), specify all its bin positions by the following rule.
Between times zero and \(l\) proceed in unit steps from its chosen initial boundary to bin \(l\).
Between \(l\) and \(2l\) go from \(l\) to \(2l\), then return to \(l\) by time \(3l\).
Between \(3l\) and \(4l\) proceed to the chosen final boundary.
Each of these four runs visits each bin at most once.
A bin thus contains at most forty pairs, and between \(l\) and \(2l\) all labels at the same time within a group are in one bin.
Use any order within a bin subject to putting \((4l,r)\) first in bin zero of group one.
This is possible since the successor of \(r\) is one in that group.
Reverse the list, so this distinguished pair is now the last of the \(G\) pairs.
Consecutive times at one label differ by at most one bin.
Every displacement in (5), including the closing transition, is therefore bounded by eighty positions.

<a id="parallel"></a>
## A uniform bound on the number of layers

Here the coordinates of [v2](Yin_C_G1017_v2.md#coordinates) refer to the full ordered space on \(G\) pairs.
Each bin needs at most forty individual operations, because the lists at different times act on disjoint labels and a nonidentity operation uses at least one pair.
To implement a two-label operation in one bin, exchange neighboring pairs within that bin until the labels are consecutive, implement the operation and undo the exchanges.
For adjacent slots \(i,i+1\), the off-diagonal lower operation in (4) is the two-position twist beginning at \(2i\).
The upper operations in (4) are an odd two-position or four-position twist.
Each exchange and each required inverse uses a bounded number of positive twists by [the identities in v2](Yin_C_G1017_v2.md#positive).
In the inverse replacement for a four-position twist the partner may reach the next slot, still within one neighboring pair of the two active slots, including the case of the last available lower operation.
The rotation at \((4l,r)\) is available at the last slot of the whole space with bounded cost.

For clarity about simultaneous operations, discard empty bins and number the remaining ones consecutively.
Each individual implementation just described uses color positions within its bin enlarged by at most two pair slots at either end.
Indeed each odd twist uses one slot or two successive slots, an even twist crosses between successive slots, and the inverse replacement uses just its indicated partner.
The end operation at \(G\) can also use the extra pair of colors.
Numbering the nonempty bins modulo seven therefore gives disjoint enlarged intervals within each residue class.
Run one class at a time, carrying out the bounded lists in all its bins in parallel.
The net maps act exactly as specified on the designated slots and fix all others.
Thus any temporary use of neighbors does not change the calculation.
The last rotation may instead be implemented separately.

A permutation of a line with displacement at most \(w\) for a fixed positive integer \(w\) is a product of boundedly many layers of disjoint neighboring exchanges.
To see this, partition the line into intervals of \(w\) slots, with the last possibly shorter.
Each item can cross at most one interval boundary.
At any boundary the numbers to be sent in the two directions agree since the initial and final numbers on the left agree.
Choose a matching across this boundary of the items that need to cross.
The matchings for distinct boundaries have disjoint endpoints.
For every other boundary implement all matched exchanges inside the two adjacent intervals by neighboring exchanges, with final effect fixing every unmatched slot.
This takes \(O(w^2)\) steps in each disjoint pair of intervals by successively moving each item to its prescribed slot.
Repeat for the remaining boundaries.
Every item is now in its destination interval and a final ordering within each interval takes \(O(w^2)\) steps in parallel.
This proves the assertion.
To implement a layer of disjoint neighboring exchanges by twists, split it further into classes according to the first slot modulo seven.
The same bound on enlarged intervals applies.
Using \(w=80\) implements (5) in boundedly many layers, completing the proof of the asserted absolute \(D\).

Each allowed twist on the quotient or its inverse acts within at most two consecutive coordinate pairs, with uniformly bounded entries in those coordinates.
Even two-position twists on disjoint intervals can still affect one common pair of coordinates when their starting indices differ by two.
Split any layer by the starting color position modulo eight.
In each such class the affected coordinate pairs are disjoint, and the twists from disjoint color intervals commute since each restores the colors.
Thus a layer and its inverse are products of a bounded number of matrices with bounded bandwidth and absolute row sums.
Bandwidth is subadditive under products and the maximum absolute row sum is submultiplicative.
The asserted bounds follow, as does integrality from the formulas in v2.

<a id="power"></a>
## Preserving the measure and irreducibility

The identity \(P=F^2\) follows from [v2](Yin_C_G1017_v2.md#statement).
Substitution of \(X^b\) preserves the [probability integral on the circle](../audits/literature/Den09/Yin_U001.md#mahler-measure) by periodicity, proving the measure statements in (1).

For a strict record \(Q\) let \(\alpha\) be a root and put \(K=\mathbb Q(\alpha)\).
If \(\alpha=\beta^3\) for some \(\beta\in K\), then \(\beta\) is an algebraic integer since it is a root of \(Q(X^3)\).
Also \(\mathbb Q(\beta)=K\).
Its minimal polynomial has degree \(2g\) and positive measure \(m(Q)/3\) by the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope), since the embeddings of \(K\) enumerate both sets of conjugates.
This contradicts [minimality through that degree](Yin_C_G0933_v35.md#records).
Hence \(X^3-\alpha\) has no root in \(K\), so it is irreducible there.
For a root \(\gamma\) of this cubic the norm from \(K(\gamma)\) to \(K\) is \(\alpha\), by the constant term.
If \(\gamma\) were a cube in \(K(\gamma)\), taking the norm would express \(\alpha\) as a cube in \(K\).
Thus the same argument applies at every step of adjoining a cube root.
At each step the old generator is the cube of the new one and the absolute degree triples.
This proves irreducibility of \(Q(X^{3^j})\) for every \(j\ge0\), including the exponent \(b\) in (1).

If the unrestricted gap fails, [the record reduction](Yin_C_G0933_v35.md#records) supplies these inputs \(Q\) with \(g\to\infty\) and \(m(Q)\to0^+\).
They give shrinking positive measures in both restricted classes.
Conversely all full products and all characteristic polynomials in the two classes are integer polynomials, giving the other implications.

The new dimension is \(2gb\).
The roots of the dilated polynomial merge under powering by \(b\), so the output itself need not satisfy the power-degree condition for a strict record.
The proof starts with a prescribed input and makes no selection of inputs of small positive measure.

## Assessment history

### Decision uniform-depth

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:26 |
| status | proved |
| reason | I adopt (1) through (5) and both equivalences after R3109 and R3110. I checked the exponents and all pivots of the two determinants, the simultaneous closing permutation, the disjoint color intervals after local exchanges and inverse replacements, and the bound on the matrix and its inverse in interleaved order. The constants are independent of every polynomial coefficient and the dimension. The cubic norm calculation preserves irreducibility on the chosen strict records. The dilation may cause power degrees to drop afterward and does not give a new strict record. This proves an equivalence with a restricted class and leaves the gap itself open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1017 v4](#statement) | A fixed number of layers realizes a power substitution with unchanged logarithmic measure on the quotient and both embeddings in the full product. For suitable fixed constants the unrestricted gap is equivalent both to the gap for these products with irreducible quotient polynomial and to the one for irreducible characteristic polynomials of integral symplectic matrices with uniformly bounded entries and bandwidth in both directions. |
| argument | [Cyclic shift](#cycle) | One rotation and the coefficient at each difference of indices. |
| argument | [Time copies](#time) | Successive maps around a cycle and the exact substitution. |
| argument | [Linear arrangement](#line) | Closure at adjacent bins and the last rotation. |
| argument | [Parallel layers](#parallel) | Order of the local operations and both bandwidth bounds. |
| argument | [Powers](#power) | Total measure, cubic norm descent and the two equivalences. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#statement) | Allowed words, quotient and product. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#coordinates) | Integral symplectic pair coordinates. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#positive) | Exchanges, rotation and positive replacements. |
| dependency | [C1017 v2](Yin_C_G1017_v2.md#integers) | Cost on four labels. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree minimality and shape of the strict records. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle average under a power substitution. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure of the minimal polynomial of a cube root. |
| review | [R3109](../audits/reviews/Yin_R_G3109_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3110](../audits/reviews/Yin_R_G3110_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-uniform-depth)
