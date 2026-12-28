---
author: Yin
---

# A bordered integral pencil with one exterior root and a gap for paths

<a id="origin"></a>
## Constructing the polynomial before estimating its measure

On 28 December 2026 UTC I investigated this construction in working draft D67 as a strategy delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [two positive forms in S40](../strategies/Yin_S_G0040.md#mechanism) give an upper estimate but still require a test for positive measure.
Here one congruence and a strict inequality give a monic integral polynomial with exactly one exterior root.
The question is whether the same data permit a small enough positive definite quadratic form on a sum of two integral vectors.
The [bounded positive mass test](Yin_C_G0904_v159.md#statement) and [finite order comparison](Yin_C_G0904_v185.md#statement) apply at different stages below.

<a id="construction"></a>
## A congruence and a real root

Let \(n\ge1\) and \(B=H+A\) be an integral \(n\)-by-\(n\) matrix with positive definite symmetric part \(H=(B+B^\top)/2\) and skew part \(A\).
Write \(d=\det B>0\).
Take \(u\in\mathbb Z^n\) such that
\[
  q=u^\top\operatorname{adj}(B)u=kd+1,\qquad k\in\mathbb Z,\quad k\ge1 .
\]
Define
\[
 \begin{aligned}
 K&=\begin{pmatrix} B&u\\ -u^\top&-k\end{pmatrix},
 &P(z)&=\det(zK+K^\top),& Q(z)&=\det(zB+B^\top),\\
 v&=\operatorname{adj}(B)u,
 &w&=\operatorname{adj}(B)^\top u,&
 \ell&=(v+w)^\top H(v+w).
 \end{aligned}
\]
Then \(\det K=q-kd=1\), so \(P\) is monic reciprocal in \(\mathbb Z[z]\) with constant term one.
It has exactly one exterior root \(\lambda>1\), counted with multiplicity.
With \(L=\lambda+\lambda^{-1}\) and \(m\) the total logarithmic Mahler measure,
\[
 L-2\le\frac{\ell}{d}\le L+2,\qquad
 0<m(P)=\log\lambda\le2\operatorname{arsinh}\sqrt{\frac{\ell}{4d}}.     \tag{1}
\]
In particular a sequence with \(\ell=o(d)\) suffices to refute the positive gap in the common problem.

<a id="poles"></a>
## Where the upper bound can lose information

Put \(N=H^{-1/2}AH^{-1/2}\) and \(y=H^{-1/2}u\).
The positive eigenvalues \(\theta\) of \(-N^2\) have even multiplicity, since the nonzero skew blocks have size two.
Thus \(d=\det H\det(I+N)>0\) and \(1+\theta\le d/\det H\) for each eigenvalue, including zero.
Write \(c_\theta\) for the squared norm of the orthogonal projection of \(y\) on the \(\theta\)-eigenspace.
For \(t=(z-1)/(z+1)\), the last Schur complement gives
\[
 \frac{P(z)}{(z+1)Q(z)}
 =-k+t^2 u^\top(H+tA)^{-1}u
 =-k+\sum_\theta\frac{c_\theta t^2}{1+\theta t^2}.
\]
Indeed the symmetric part of \((I+tN)^{-1}\) is \((I-t^2 N^2)^{-1}\).
At \(t=1\) the right side equals \(1/d\).
With \(X=z+z^{-1}\) and \(t^2=(X-2)/(X+2)\), subtraction from this value yields
\[
 R(X)=\frac{dP(z)}{(z+1)Q(z)}
     =1-\sum_\theta\frac{b_\theta}{X-\rho_\theta},\qquad
 \rho_\theta=2-\frac4{1+\theta},\quad
 b_\theta=\frac{4d c_\theta}{(1+\theta)^2}.                            \tag{2}
\]
Terms of weight zero are omitted.
The sum of the weights equals \(\ell/d\), since \(H^{1/2}(v+w)=2d(I-N^2)^{-1}y\).

All zeros of \(Q\) are on the unit circle by the skew block factorization of \(\det(I+tN)\), allowing \(z=-1\).
The poles of \(R\) lie in \([-2,2)\).
The function is strictly increasing between poles and has a simple zero between every consecutive pair, with a final zero \(L>2\) because \(R(2)=-kd\) and \(R(+\infty)=1\).
These exhaust the zeros by the numerator degree after clearing the distinct poles.
It follows that \(P\) has just the asserted exterior root, and \(1=\sum_\theta b_\theta/(L-\rho_\theta)\) gives (1).
The exact criterion for a sequence in this family to have \(m(P)\to0\) is that for every fixed \(a>0\), eventually
\[
                    \sum_\theta\frac{b_\theta}{2+a-\rho_\theta}<1 .   \tag{3}
\]
This test retains the pole locations even when \(\ell/d\) stays bounded away from zero.

<a id="costs"></a>
## Two restrictions on the sufficient test

First \(q=d\sum_\theta c_\theta/(1+\theta)\), so (2) gives \(\ell\ge4q\det H\).
Thus \(\ell/d\to0\) requires \(\det H\to0\), ruling out integral \(H\).
Half-integral \(H\) remains available.

Second, every sequence in this construction with \(m(P)\to0\) has \(\ell\to\infty\).
To see this, write \(n+1=2g+\epsilon\), where \(\epsilon=0\) or \(1\), and set
\[
 P(z)=z^g(z+1)^\epsilon U(X),\qquad
 (z+1)Q(z)=z^g(z+1)^\epsilon V(X).
\]
The two reciprocal polynomials have integral trace polynomials \(U,V\) of degree \(g\) with leading coefficients \(1,d\).
Indeed an odd degree reciprocal polynomial vanishes at \(-1\), and the symmetric Laurent terms after centering are integral polynomials in \(X\) by the second order recurrence for \(z^j+z^{-j}\).
Now
\[
                    \frac{V-dU}{U}=d(1/R-1)=\sum_j\frac{\gamma_j}{X-y_j}.
\]
The \(y_j\) are the zeros of \(R\) and \(\gamma_j=d/R'(y_j)>0\).
The weight sum is \(\ell\) by the expansion of (2) at infinity.
Every moment \(\sum_j\gamma_j y_j^a\), \(a\ge0\), is integral by expansion with monic denominator \(U\).
Replacing \(y_j^a\) by the integral polynomial taking \(z+z^{-1}\) to \(z^a+z^{-a}\) gives the integer moments in [C904 v159](Yin_C_G0904_v159.md#statement).
Each compact trace contributes weight \(\gamma_j\) at each of its two circle lifts, and \(L\) gives the two real terms of positive weight.
Bounded \(\ell\) along a subsequence would bound both the circle mass and exterior weight, contradicting [the measure obstruction](Yin_C_G0904_v159.md#statement).
Thus the sufficient test requires both \(\ell\) and \(d/\ell\) to tend to infinity.

<a id="path"></a>
## A gap for arbitrary integral tridiagonal splittings of the path

Take \(B\) with diagonal one, upper entries \(B_{i,i+1}=-1-t_i\), lower entries \(B_{i+1,i}=t_i\) for \(1\le i<n\), and all other entries zero.
The \(t_i\) are arbitrary integers.
With \(a_0=a_{n+1}=0\) for a column \(a\) and \(\Delta_i a=a_i-a_{i-1}\), this gives
\[
 a^\top Ha=\tfrac12\sum_{i=1}^{n+1}(\Delta_i a)^2,\qquad
 \det H=(n+1)/2^n .
\]
The determinant follows from the path recurrence for \(2H\).
There is an absolute positive lower bound for \(m(P)\) for these \(B\) and every \(u,k\) satisfying the construction.
This statement concerns the whole measure, including when (1) is insufficient to bound it from above by a small number.

Call an edge ordinary if \(t_i=0\) or \(-1\).
Let \(r\) be the number of other edges and \(T=\max(1,\max_i |t_i|)\), taking \(T=1\) on the empty path of edges.
The determinant of \(B\) is the sum over matchings of the products of \(t_i(t_i+1)\) on selected edges.
This follows by expanding the last row in each leading principal interval, starting with determinants \(1,1\) on zero and one vertices.
For \(r\ge1\) choose an edge attaining \(T\) among the nonordinary edges and include it.
After discarding it and its two neighbors there are at least \(r-3\) other nonordinary edges, of which at least half can be selected disjointly by parity.
Including any subset of these gives
\[
                        d\ge (T^2/2)\,3^{(r-3)/2}.                   \tag{4}
\]
Each nonordinary edge has weight at least two.

<a id="differences"></a>
## Few changes modulo the determinant

The identities \(Bv=B^\top w=du\) imply that, except for at most \(12r+6\) indices \(i\), both \(\Delta_i v\) and \(\Delta_i w\) vanish modulo \(d\).
Indeed remove all vertices incident to a nonordinary edge, at most \(2r\) vertices.
On every remaining interval orient an ordinary edge \(i,j\) from \(i\) to \(j\) when \(B_{ij}=-1\), including the ordinary edges to removed vertices.
At each remaining vertex the value of \(v\) modulo \(d\) is the sum of its out-neighbors' values.
Following this acyclic directed path graph expresses that value as a sum of the two neighboring outside values, each multiplied by the indicator that there is a directed path to that outside vertex.
At a missing end use zero.
There is at most one directed path to each end from each vertex.
The indicator of reaching the left end is a prefix and the other is a suffix.
Thus \(v\) changes at most twice inside each interval modulo \(d\), and \(w\) satisfies the same bound after reversing all arrows.
There are at most \(2r+1\) intervals, at most \(4r\) edges incident to removed vertices and two boundary differences.
This proves the assertion.

Suppose along a sequence that \(m(P)\le\log 2\) and \(r\to\infty\).
By (1), \(\ell\le(9/2)d\), and by (4), \(d\to\infty\).
Put \(x=v+w\).
Every \(|\Delta_i x|\le\sqrt{2\ell}<d\) eventually, so these differences vanish outside the exceptional set just found.
Consequently
\[
             \|x\|_\infty\le\sum_i|\Delta_i x|
                          \le\sqrt{2(12r+6)\ell}.
\]
We have \(2Hv=B^\top x\) since \(Bv=B^\top w\).
With \(t_0=t_n=0\), summing the first \(i\) coordinates for \(1\le i\le n\) gives
\[
 \Delta_1v-\Delta_{i+1}v
      =x_i+\sum_{j=1}^{i-1}t_j(x_{j+1}-x_j)+t_i x_{i+1}.
\]
The right side is \(O(T\sqrt{(r+1)\ell})\).
As the \(n+1\) differences of \(v\) sum to zero, each is bounded in absolute value by twice the bound for the right side.
Thus (4) gives
\[
 \frac{\max_i|\Delta_i v|}{d}
     \ll \sqrt{r+1}\,3^{-(r-3)/4}.
\]
The differences of \(v\) now also vanish off the exceptional set.
But
\[
     d^2<dq=v^\top Bv=v^\top Hv
     \ll d^2(r+1)^2\,3^{-(r-3)/2},
\]
a contradiction.
Hence \(r\) is absolutely bounded whenever \(m(P)\le\log 2\).

<a id="comparison"></a>
## Returning to a finite order matrix

Replace every nonordinary \(t_i\) by zero to obtain \(B_0\).
Set \(K_0=\operatorname{diag}(B_0,1)\), \(M=-K^{-1}K^\top\) and \(M_0=-K_0^{-1}K_0^\top\).
Both matrices are integral because the determinant expansion gives \(\det B_0=1\).
They preserve the respective symmetric parts \(\operatorname{diag}(H,-k)\) and \(\operatorname{diag}(H,1)\), since \(M^\top K M=K\) and likewise for \(M_0\).
Thus \(M_0\) is of finite order by definiteness and integrality.
The forms differ in rank one, and
\[
 \operatorname{rank}(M-M_0)\le2\operatorname{rank}(K-K_0)\le4r+4
\]
by subtracting the products and using the difference of the inverses.
The characteristic polynomial of \(M\) is \(P\), with one exterior root, and the negative indices are one and zero.
The [finite order estimate](Yin_C_G0904_v185.md#statement) for two different forms now gives the claimed absolute positive gap.

<a id="next"></a>
## Which test could remain effective?

Retain the path form \(H\), start with \(B_0=I-S\) for the upper shift \(S\), and add integral skew entries on a growing matching of pairs of nonadjacent vertices.
Write the result as \(B=B_0+EWE^\top\), where \(E\) lists the selected coordinate vectors in increasing order and \(W\) is skew with one nonzero entry per row.
A bounded matching already fails by [the rank comparison](#comparison).
The arithmetic start is to solve \(q\equiv1\bmod d\), \(q>d\) with \(\ell\le(9/2)d\) and to check the rank distance to an integral matrix of determinant one with the same positive definite symmetric part.

There is a reason to test interleaving pairs first.
On \(2r\) selected vertices, \(E^\top B_0^{-1}E\) is the upper triangular matrix \(J\) of ones on and above the diagonal, regardless of the interval lengths.
Factoring out \(B_0\) and eliminating the two blocks of a block matrix with identity diagonal blocks and off-diagonal blocks \(B_0^{-1}E,-WE^\top\) in the two possible orders gives
\[
                        d=\det(I+WJ).
\]
Separated consecutive pairs on the selected list give a block triangular determinant with factors \(1+t+t^2\) for entries \(W_{2i,2i-1}=t\).
The matching joining \(i\) to \(r+i\) for \(1\le i\le r\) couples these blocks while still allowing arbitrary gaps between selected vertices.
Off the selected vertices the ordinary path equations still bound the number of changes modulo \(d\) by \(O(r+1)\).
One can therefore test the determinant growth against the congruent solutions while retaining that part of the [difference argument](#differences).
If the rank restriction fails there, an upper construction must still meet (3) or its sufficient condition \(\ell=o(d)\).
Even an obstruction to every such bordered matrix would leave other signatures of the original problem open.

## Assessment history

### Decision one-real-pair

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:35 |
| status | proved |
| reason | I accept the exterior root test and the gap for all path splittings after checking the independent review. The determinant and unbounded mass tests have different hypotheses. No sequence of small positive measures has been established. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bordered pencil](#construction) | A positive symmetric part and one congruence with a positive quotient. |
| statement | [Path gap](#path) | Unrestricted integral tridiagonal splittings of the path form. |
| argument | [Real zero](#poles) | Schur complement, interlacing, both estimates and exact criterion. |
| argument | [Costs](#costs) | Necessary determinant and mass restrictions with their different scopes. |
| argument | [Path determinant](#path) | Matching lower bound with arbitrary ordinary edges. |
| argument | [Differences](#differences) | Congruences and bounded number of nonordinary edges. |
| argument | [Comparison](#comparison) | Two forms and a finite order matrix on the full dimension. |
| argument | [Further test](#next) | Compressed matching determinant and the limit of the path conclusion. |
| dependency | [C904 v159](Yin_C_G0904_v159.md#statement) | The measure obstruction for integral two-sided moments. |
| dependency | [C904 v185](Yin_C_G0904_v185.md#statement) | Rank estimate for a finite order comparison with a different invariant form. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#statement) | Comparison only with the earlier cost estimate. |
| review | [R2464](../audits/reviews/Yin_R_G2464_v1.md#finding) | Isolated independent review of the construction, criteria, path argument and compressed determinant, including the two input estimates. |

## Current assessment

[Selected decision](#decision-one-real-pair)
