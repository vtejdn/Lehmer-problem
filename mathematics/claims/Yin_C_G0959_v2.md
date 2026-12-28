---
author: Yin
---

# A uniform gap for bordered pencils with an arbitrary weighted matching

<a id="statement"></a>
## The matching obstruction

On 28 December 2026 UTC I investigated the [interleaving pairs in C959 v1](Yin_C_G0959_v1.md#next) in working draft D69 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common problem](../tasks/Yin_T_G0002_v1.md#contract).
The issue is whether long skew couplings can make the positive total logarithmic measure in [the bordered construction](Yin_C_G0959_v1.md#construction) tend to zero.
The argument below uses the necessary bound from the actual exterior root.
It works for every ordering of disjoint pairs, with arbitrary nonzero integral weights.
I also checked the boundary cases below.

Let \(S\) be the \(n\)-by-\(n\) upper shift with ones immediately above the diagonal, \(n\ge1\).
Take any matching \(\mathcal M\) on \(\{1,\ldots,n\}\), allowing unused vertices and edges of length one.
For an edge \(e=(i,j)\) with \(i<j\), choose \(t_e\in\mathbb Z\setminus\{0\}\).
Write
\[
 B_0=I-S,\qquad
 B=B_0+\sum_{e=(i,j)}t_e(e_j e_i^\top-e_i e_j^\top),
 \qquad d=\det B ,
\]
where \(e_i\) is the \(i\)-th coordinate column.
The symmetric part \(H=(B+B^\top)/2\) is the positive definite path form.
Use the data
\[
 q=u^\top\operatorname{adj}(B)u=kd+1,\quad
 K=\begin{pmatrix}B&u\\-u^\top&-k\end{pmatrix},\quad
 P(z)=\det(zK+K^\top)
\]
for \(u\in\mathbb Z^n\) and an integer \(k\ge1\).

There is an absolute \(c>0\) such that \(m(P)\ge c\) for all these data.
Here \(m\) denotes the total logarithmic Mahler measure, with multiplicities.
In particular the bound covers the matching of the \(i\)-th selected vertex to the \((r+i)\)-th on \(2r\) selected vertices for every \(1\le i\le r\).

List just the endpoints of the matching in increasing order.
Call an edge removable if its endpoints are consecutive in this list and its weight is \(-1\).
This classification is made once on the original list.
Let \(f\) count all other edges and \(T=\max(\{1\}\cup\{|t_e|:e\in\mathcal M\})\).
The main estimates are
\[
            d\ge \tfrac14 T^2 (35/32)^{(f-1)/30},                    \tag{1}
\]
and an absolute bound on \(f\) whenever \(m(P)\le\log 2\).
A change of integral basis will absorb all removable edges at once.

<a id="pfaffian"></a>
## A sum of squares indexed by subsets of the endpoints

Put \(r=|\mathcal M|\) and number the selected endpoints from \(1\) to \(2r\).
Only matched vertices enter these labels.
For an edge \(e=(a,b)\) in the new labels, \(a<b\), set \(W_{ba}=t_e\), \(W_{ab}=-t_e\), with all other entries zero.
Let \(J\) have ones on and above the diagonal and zeros below it.
The [compressed determinant identity](Yin_C_G0959_v1.md#next) applies also to adjacent path vertices, since the restriction of \(B_0^{-1}\) to any ordered subset is the corresponding \(J\).
Thus
\[
                   d=\det(I+WJ)=\Big(\prod_e t_e^2\Big)\det(J+W^{-1}).
\]
For \(r=0\) the determinant is one and (1) holds, so the inverse need only be used for positive \(r\).
Set \(D=J-J^\top+2W^{-1}\), and add one final index \(*\) to form the skew matrix
\[
               C=\begin{pmatrix}D&{\bf1}\\-{\bf1}^\top&0\end{pmatrix}.
\]
As \(2J=I+{\bf1}{\bf1}^\top+J-J^\top\), taking the last Schur complement gives
\[
                \det(I+C)=2^{2r}\det(J+W^{-1}).
\]

Choose a subset \(U\) of the \(2r\) endpoints by independent fair bits.
Append \(*\) if and only if \(|U|\) is odd, obtaining the even set \(\widetilde U\).
Write \(\Phi(U)=\operatorname{Pf}(C_{\widetilde U,\widetilde U})\), with empty Pfaffian one.
Expanding \(\det(I+C)\) by principal minors gives
\[
                         d=\Big(\prod_e t_e^2\Big)\mathbb E\Phi(U)^2. \tag{2}
\]
Indeed the odd principal minors vanish and each even principal minor is the square of its Pfaffian, as in the [alternating matrix identity used in C455 v1](Yin_C_G0455_v1.md#nonzero-endpoint-stabilization-cost).
For clarity, the Pfaffian on \(2s\) ordered indices is the signed perfect matching sum with each pair in increasing order and the list of pairs giving the permutation sign.
It is the coefficient of the ordered volume form in the \(s\)-th power of the alternating two-form divided by \(s!\), by expanding the power.
It therefore changes by the determinant under a change of basis.
Splitting off a pair with nonzero pairing and its orthogonal complement until the remaining form vanishes reduces the square identity to two-by-two blocks, including the singular case.
This gives the identity over the rationals used here.

Call an edge active if both endpoints belong to \(U\), and write \(\mathcal A(U)\) for these edges.
For a subset \(F\) of active edges, let \(\operatorname{cr}(F)\) count its pairs of edges with interleaved endpoints.
Then
\[
 \Phi(U)=
 \sum_{F\subseteq\mathcal A(U)}
       (-1)^{\operatorname{cr}(F)}
       \prod_{e=(a,b)\in F}
           \frac{2}{t_e}(-1)^{|U\cap(a,b)|}.                         \tag{3}
\]
In fact the entries above the diagonal are all one with additions \(2/t_e\) at the active edges.
The all-ones upper part of an even skew matrix has Pfaffian one by expansion along the first row and induction.
Choose the additions on \(F\) and move each such pair to the front of the remaining list.
Each move costs the parity of the number of remaining selected indices strictly between its endpoints.
A previously removed pair changes this parity just when it crosses the current pair.
The final dummy index never lies between the endpoints.
This proves (3).

<a id="weights"></a>
## Removing edges of absolute weight at least two

Consider an edge \((a,b)\) of absolute weight at least two, with weight \(t\).
Condition on the two bits at its endpoints in (2).
For the choice of neither endpoint the conditional expectation is the one for the shorter list with that edge deleted.
For the choice of \(a\) alone it is the one for the shorter list after changing the signs of the weights on exactly the remaining edges whose open interval contains \(a\).
Indeed the chosen singleton changes the corresponding parities in (3) and leaves all crossings unchanged.
The choice of \(b\) alone works with \(b\) in place of \(a\).
After dropping the nonnegative contribution where both are selected, (2) yields
\[
                  d\ge \frac{t^2}{4}(d_0+d_a+d_b),
\]
where the three determinants have the indicated weights on the shorter list.

At each step retain the smallest of the three determinants and iterate through all \(h\) edges of absolute weight at least two.
Write \(d_1\) for the resulting determinant with all weights of absolute value one.
Then
\[
        d\ge\left(\prod_{|t_e|\ge2}\frac{3t_e^2}{4}\right)d_1
             \ge \tfrac14 T^2 3^h d_1 .                              \tag{4}
\]
When \(h=0\) the product is one.
In the remaining list let \(a\) count consecutive pairs of weight \(+1\), and \(b\) the nonconsecutive pairs of either sign.
Originally consecutive unit pairs never have their sign changed by a removed singleton.
An originally nonconsecutive pair becoming consecutive contains at least one of the \(2h\) deleted endpoints in its interior, and the interiors of such surviving pairs are disjoint.
Consequently \(f\le3h+a+b\).

<a id="signs"></a>
## Independent changes of signs for the remaining determinant

All terms of (3) except the empty choice are now even integers, so \(\Phi(U)\) is odd.
Each active consecutive pair of weight \(+1\) contributes a factor three to (3) since it crosses no edge and has no index in its interior.
After extracting all such factors the remaining sum is still odd.
These \(a\) pairs are active independently with probability \(1/4\) each.
Thus (2) gives \(d_1\ge(3/4+9/4)^a=3^a\).

For each nonconsecutive pair choose one endpoint \(i\) that has a neighbor on each side in the selected list.
Only the pair joining the first to the last index could lack this choice, so omit that one if necessary.
Associate to the chosen pair the set of matching edges incident to \(i-1,i,i+1\).
It contains at most three edges, with the chosen pair distinct from both neighbors' pairs.
A matching edge belongs to at most five such sets, once for its own choice and at most four times through neighbors of its two endpoints.
A greedy selection therefore gives \(s\ge(b-1)/15\) choices with pairwise disjoint sets of edges.
All indices in this argument refer to the remaining list.

At one of these choices impose the following event on \(U\).
Include both endpoints of the chosen pair, include just one of \(i-1,i+1\), and if these neighbors belong to different pairs, omit their other endpoints.
The event has probability at least \(1/32\), and the \(s\) events are independent.
Condition on which events occur and on all membership bits except the choices between the two neighbors at the successful events.
These choices are independent and fair, also when the neighbors form a pair with each other.

At a successful event, interchanging the chosen neighbor leaves all active pairs unchanged.
The neighbors themselves are in inactive pairs.
The only active pair whose open interval contains exactly one neighbor is the chosen pair, since the only intervening index is \(i\).
Thus the interchange reverses just the corresponding sign in (3).
If \(g\) events occur, regard \(\Phi(U)\) as a multilinear polynomial in the \(g\) independent fair signs.
The coefficient of their full product has absolute value at least \(2^g\).
Indeed the terms giving this coefficient choose all \(g\) corresponding edges in \(F\), and after division by \(2^g\) the term choosing exactly these edges is \(1\) or \(-1\), with all other terms even.
By orthogonality the conditional second moment is at least \(4^g\).
Averaging and using independence gives
\[
               d_1\ge (35/32)^s\ge(35/32)^{(b-1)/15}.
\]
Combining this with \(d_1\ge3^a\) by the geometric mean gives \(d_1\ge(35/32)^{(a+b-1)/30}\).
Now (4) and \(f\le3h+a+b\) prove (1).

<a id="permutation"></a>
## Absorbing the removable pairs

Return to the original \(n\) coordinates.
For columns \(x,y\) set \(x_0=x_{n+1}=y_0=y_{n+1}=0\) and let \(\alpha_i=x_i-x_{i-1}\), \(\beta_i=y_i-y_{i-1}\) for \(1\le i\le n+1\).
Then
\[
  x^\top B_0y=-\sum_{p<q}\alpha_p\beta_q,\qquad
  x^\top Hx=\tfrac12\sum_p\alpha_p^2 .
\]
For a removable edge \((i,j)\) the additional bilinear form is
\[
 x_i y_j-x_j y_i
   =\sum_{p\le i<q\le j}(\alpha_p\beta_q-\alpha_q\beta_p).
\]
This is exactly the change in the first displayed sum with its minus sign when the block of indices \(i+1,\ldots,j\) is moved to the beginning in its original internal order.

The blocks of the removable edges are disjoint.
Move them to the beginning successively in increasing order of their original positions.
At each move the indices preceding the block still form the original prefix as a set, so its contribution is exactly the displayed form.
Permuting the differences induces an integral isometry \(R\) of \(H\), since integer columns correspond bijectively to integer differences of sum zero and the inverse permutation also preserves their sum.
Thus the matrix with only the removable edges is \(R^\top B_0R\).

For every endpoint \(p\) of a remaining edge no moved block contains \(p\), by consecutiveness on the original list.
The differences originally in the prefix through \(p\) occupy one interval in the new order.
Indeed all moved blocks originally to the right of \(p\) come first, followed by the moved blocks to its left and then the untouched indices in their original order.
Hence \(x_p=(Rx)_{a_p+p}-(Rx)_{a_p}\), where \(a_p\) counts the indices in the moved blocks originally to its right.
In particular \(a_p+p\le n\), since index \(n+1\) never moves.
It follows that
\[
     B=R^\top(B_0+Z)R,\qquad
     Z^\top=-Z,\qquad
     |\mathcal I|\le4f,\qquad
     \sum_{i,j}|Z_{ij}|\le8fT,                                      \tag{5}
\]
where \(Z\) is integral and \(\mathcal I\) is the set of its nonzero rows.
Each remaining edge is a difference of two outer products of coordinate differences, which also gives \(\operatorname{rank}Z\le2f\).

<a id="differences"></a>
## The determinant bound forces a bounded number of remaining edges

Replace \(B\) by \(R^{-\top}BR^{-1}=B_0+Z\) and \(u\) by \(R^{-\top}u\).
This preserves \(d,q,k\) and \(P\), by integral congruence and \((\det R)^2=1\).
In these new coordinates write
\[
 v=\operatorname{adj}(B)u,\qquad w=\operatorname{adj}(B)^\top u,\qquad
 x=v+w,\qquad \ell=x^\top Hx .
\]
By [C959 v1, (1)](Yin_C_G0959_v1.md#construction), \(P\) has just one exterior root \(\lambda=e^{m(P)}>1\) and \(\ell/d\le\lambda+\lambda^{-1}+2\).
Suppose \(m(P)\le\log 2\) along a sequence with \(f\to\infty\).
Then \(\ell\le(9/2)d\) and \(d\to\infty\) by (1).

Write \(\Delta_i v=v_i-v_{i-1}\) with the same boundary convention as above and likewise for the other columns.
The identities \(Bv=B^\top w=du\) give \(\Delta_{i+1} v\equiv\Delta_i w\equiv0\bmod d\) for \(1\le i\le n\) outside \(\mathcal I\).
Thus both differences at the same index vanish modulo \(d\) except on a set of size at most \(2|\mathcal I|+2\).
Since \(|\Delta_i x|\le\sqrt{2\ell}<d\) eventually, the differences of \(x\) vanish off this set.
Consequently
\[
 \|x\|_\infty\le\sum_i|\Delta_i x|
                  \le\sqrt{2(8f+2)\ell}.
\]
As \(2Hv=B^\top x\), summing the first \(i\) coordinates gives
\[
             \Delta_1v-\Delta_{i+1}v=x_i+\sum_{j=1}^i(Z^\top x)_j .
\]
By (5) the right side is bounded in absolute value by \((1+8fT)\|x\|_\infty\).
The differences of \(v\) sum to zero, so every difference is bounded by twice that amount.
With \(\eta=(35/32)^{1/30}>1\), inequality (1) now gives
\[
       \frac{\max_i|\Delta_i v|}{d}
          \ll \frac{(f+1)^{3/2}T}{\sqrt d}
          \ll (f+1)^{3/2}\eta^{-(f-1)/2}.
\]
Eventually all differences of \(v\) outside the exceptional set vanish.
Their energy then satisfies
\[
 d^2<dq=v^\top Bv=v^\top Hv
     =\tfrac12\sum_i(\Delta_i v)^2
     \ll d^2(f+1)^4\eta^{-(f-1)},
\]
a contradiction.
This proves the asserted absolute bound on \(f\).

<a id="comparison"></a>
## Returning to the whole polynomial

In the new coordinates take \(K_0=\operatorname{diag}(B_0,1)\).
As in [the finite order comparison in C959 v1](Yin_C_G0959_v1.md#comparison), \(M=-K^{-1}K^\top\) and \(M_0=-K_0^{-1}K_0^\top\) are integral isometries of the symmetric parts of \(K\) and \(K_0\).
The symmetric parts have negative indices one and zero and differ in rank one.
Thus \(M_0\) has finite order, and (5) gives
\[
               \operatorname{rank}(M-M_0)
                    \le2\operatorname{rank}(K-K_0)\le4f+4 .
\]
The characteristic polynomial of \(M\) is \(P\).
With one exterior root and \(f\) bounded in the range \(m(P)\le\log 2\), the [rank estimate of C904 v185](Yin_C_G0904_v185.md#statement) gives an absolute positive lower bound there.
The complement already has \(m(P)>\log 2\).
This finishes the proof for all matchings.

<a id="checks"></a>
## Boundary checks and scope

With one edge of weight \(t\), (2) gives \(t^2(3+(1+2/t)^2)/4=1+t+t^2\).
In particular \(t=-2\) makes the term for two selected endpoints vanish and gives equality in the three-term lower estimate.
This is why the oddness argument only follows the elimination of larger weights.
At \(t=-1\) the determinant is one even for an arbitrarily long edge, as also follows by moving the indicated block.
An arbitrary number of removable edges with \(f=0\) gives the same determinant one.

For the matching \((1,3),(2,4)\) in endpoint order with both weights \(-1\), the matrix \(J+W^{-1}\) has rows
\[
 (1,1,0,1),\quad (0,1,1,0),\quad (1,0,1,1),\quad (0,1,0,1).
\]
Subtracting the first row from the third and adding the second to the third gives \((0,0,2,0)\), with complementary principal minor one.
Thus \(d=2\), consistent with the loss of the separate one-edge factors for interleaving pairs.

The proof covers every weighted matching added to the specified \(B_0\).
It does not settle the case of skew couplings sharing endpoints or arbitrary positive definite symmetric parts.
In particular the proof of (2)–(3) uses an invertible matching matrix with the same pairs in its inverse, and the changes of signs use the inactivity of every other edge at the two neighboring positions.
A general obstruction for this bordered family would still leave the other signatures in [the common problem](../tasks/Yin_T_G0002_v1.md#contract) open.

## Assessment history

### Decision matching

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:44 |
| status | proved |
| reason | I accept the uniform obstruction for all matchings. The independent recheck of the Pfaffian argument covers the rational case locally, with the attribution corrected against the actual edition. The conclusion does not cover edges with shared endpoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matching gap](#statement) | All nonzero integral weights on a matching with arbitrary unused vertices. |
| argument | [Pfaffian sum](#pfaffian) | Expected square with the dummy index and the crossing signs. |
| argument | [Large weights](#weights) | Removing edges and bounding the change of classification. |
| argument | [Unit weights](#signs) | Conditional sign changes, the full coefficient and the determinant bound. |
| argument | [Permutation](#permutation) | Simultaneous change of integral basis and support of the new perturbation. |
| argument | [Differences](#differences) | Bounded number of remaining edges under the exterior root constraint. |
| argument | [Comparison](#comparison) | Rank and signature of the finite order comparison. |
| argument | [Boundary cases](#checks) | Cancellation at weight minus two, removable edges and a crossing example. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#next) | Compressed determinant on selected endpoints. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#construction) | Bordered pencil and necessary upper bound for the energy. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#comparison) | The two different invariant forms. |
| dependency | [C904 v185](Yin_C_G0904_v185.md#statement) | Application to an integral matrix with one exterior root. |
| dependency | [C455 v1](Yin_C_G0455_v1.md#nonzero-endpoint-stabilization-cost) | Comparison only with the integral Pfaffian identity. |
| support | [CSS12](../audits/literature/CSS12/readme.md#edition) | Attribution only of the square and congruence identities proved here. |
| review | [R2466](../audits/reviews/Yin_R_G2466_v1.md#finding) | Isolated independent review of the proof and direct inputs, with the earlier comparison record disclosed at its actual scope. |

## Current assessment

[Selected decision](#decision-matching)
