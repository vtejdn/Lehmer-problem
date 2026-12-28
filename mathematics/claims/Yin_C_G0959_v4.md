---
author: Yin
---

# Bordered path pencils with bounded cutwidth

<a id="statement"></a>
## Long skew couplings with shared endpoints

On 28 December 2026 UTC I investigated the [bordered construction](Yin_C_G0959_v1.md#construction) in working draft D71 as a research delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [matching argument](Yin_C_G0959_v2.md#statement) allows arbitrary interleaving but requires disjoint pairs.
Here one can share endpoints, use arbitrary integer weights and allow arbitrarily long edges.
The bound depends on the maximum number of edges across a cut in the given order.
The proof uses the [rank estimate in C960 v1](Yin_C_G0960_v1.md#statement) and its [index calculation](Yin_C_G0960_v1.md#pencil).

Let \(B=B_0+E\) in dimension \(n\ge1\), where \(B_0=I-S\) for the upper shift \(S\) and \(E\) is any integral skew-symmetric matrix.
Set
\[
 c=1+\max_{0\le j\le n}\#\{(p,q):1\le p\le j<q\le n,\ E_{pq}\ne0\},
 \qquad T=\max(1,\max_{p,q}|E_{pq}|).
\]
The graph consists of the nonzero pairs in \(E\), counted once each.
Its cutwidth in the specified order is \(c-1\).
In particular each vertex has degree at most \(2(c-1)\).
For \(T>1\), let \(g\) be one plus the least sum of the two endpoint degrees of an edge with \(|E_{ij}|=T\).
Put \(g=1\) if \(T=1\).

Take \(u\in\mathbb Z^n\), \(d=\det B\), \(q=u^\top\operatorname{adj}(B)u=kd+1\) for an integer \(k\ge1\), and
\[
 K=\begin{pmatrix} B&u\\-u^\top&-k\end{pmatrix},
 \qquad P(z)=\det(zK+K^\top).
\]
Then with an absolute implied constant the total logarithmic Mahler measure satisfies
\[
       m(P)\gg \big(\min\{\log(2cT),g\log(2c)\}\big)^{-2}
             \gg \big(c\log(2c)\big)^{-2}.                            \tag{1}
\]
This covers all fixed bandwidths, since bandwidth \(b\) gives \(c\le1+b(b+1)/2\).
For bounded degrees, or for polynomially bounded \(T\) in terms of \(c\), the estimate is of order at least \(\log^{-2}(2c)\).
In any sequence with positive measure tending to zero, the cutwidth must tend to infinity even if the integral basis for this path form is chosen separately at each step.

<a id="rank"></a>
## From rank to rows

Put \(N=n+1\) and write \(\Delta x=(x_i-x_{i-1})_{1\le i\le N}\), with \(x_0=x_N=0\).
Thus \(2H=B+B^\top=\Delta^\top\Delta\) is positive definite.
Use
\[
 R=I_N-\Delta B^{-1}\Delta^\top,\qquad
 r=\min_J\operatorname{rank}(R-J),
\]
where \(J\) runs through the signed permutation matrices of order \(N\).
By the [index calculation of C960 v1](Yin_C_G0960_v1.md#pencil), \(R\) is rational orthogonal, fixes \(\mathbf1\) and has lattice intersection index \(d\).
In particular \(r\le C_0\log d\) by [C960 v1, (1)](Yin_C_G0960_v1.md#statement) for an absolute \(C_0\).
This use needs only \(B+B^\top=\Delta^\top\Delta\) and integrality of \(B\).

Fix a minimizing \(J\), with row \(p\) equal to \(\epsilon_p e_{\sigma(p)}^\top\).
Let \(m\) count the rows of \(R\) which are not coordinate unit rows.
Orthogonality and \(R\mathbf1=\mathbf1\) make these precisely the nonintegral rows.
There are exactly \(m\) nonintegral columns, since each integral row accounts for a separate integral column and conversely.
We show
\[
                   m\ll (1+cr)c(c+r).                                \tag{2}
\]

First the rectangular block of \(R\) from rows \(1,\ldots,j\) to columns \(j+1,\ldots,N\) has rank at most \(c+1\) for \(1\le j\le n\).
Indeed the corresponding upper right block of \(B\) across \(j\) has rank at most \(c\), by its number of nonzero entries.
The inverse has the same upper right rank by the Schur complement, since principal submatrices have positive definite symmetric part.
In \(\Delta B^{-1}\Delta^\top\) only the first \(j\) rows and columns \(j,\ldots,n\) of \(B^{-1}\) are used for that block, adding at most one to the rank.
The reverse direction follows by transposition.
Consequently in either direction at most
\[
                           h=c+1+r
\]
rows of \(J\) cross any cut, since the rank of each such block of \(J\) counts its nonzero entries.

Choose \(X\) with \(N\) rows by setting \(X_{pi}=\sum_{\ell=p}^n B_{\ell i}\).
Its last row vanishes and \(\Delta^\top X=B\), so its columns span the hyperplane of last coordinate zero.
Then
\[
                      C=(R-J)X=(I-J)X-\Delta.                         \tag{3}
\]
Choose a maximal independent list of columns of \(C\), of length at most \(r\).
Split \(1,\ldots,N\) into consecutive intervals by cutting wherever any corresponding column of \(X\) or \(\Delta\) changes.
Each column of \(X\) has at most \(2c\) changes, by the degree bound and the diagonal and upper shift in \(B_0\).
A column of \(\Delta\) has at most three changes.
Thus there are \(O(1+cr)\) intervals.

Discard for counting purposes the \(O(crh)\) rows for which \(p,\sigma(p)\) are in different intervals.
Here and below \(X_p,\Delta_p\) denote rows.
We also discard the rows in singleton intervals, numbering \(O(1+cr)\).
On a nonsingleton interval the selected \(\Delta\)-columns vanish since each of their two nonzero entries differs from both its neighbors when present.
For every remaining positive row we also have \(X_p=X_{\sigma(p)}\) on the selected columns.
Thus this row of \(C\) vanishes on the selected columns and hence on all columns by linear dependence.
By the span of \(X\) and the equal row sums of \(R,J\) at such a row, \(R\) agrees there with \(J\).

<a id="negative"></a>
### A cut obstruction to negative signs

For one interval consider all remaining rows with \(\epsilon_p=-1\) and \(p,\sigma(p)\) in that interval.
All these rows of \(C\) are identical, since they agree on the selected columns.
We claim that this group has size \(O(ch)\).

Suppose two rows \(p,q\) in the group have \(s=\sigma(p)\), \(t=\sigma(q)\) and
\[
                        p,s\le j,\qquad q,t\ge j+2.
\]
Use the column \(U\) of length \(n\) with entries
\[
             U_i=1_{i\ge p}+1_{i\ge s}-1_{i\ge q}-1_{i\ge t}.
\]
Equality of the two rows in (3) gives \(U^\top B=\Delta_p-\Delta_q\).
Write \(U_L\) for the vector equal to \(U\) up to index \(j\) and zero thereafter, and \(U_R=U-U_L\).
The left part makes two upward unit jumps at \(p,s\), possibly together, and a downward jump of two at \(j+1\).
Therefore
\[
 U_R^\top B U_L
    =(\Delta U_L)_p-(\Delta U_L)_q-\tfrac12\|\Delta U_L\|^2
    =-2 .
\]
The last subtraction is \(1-3\) for \(p\ne s\) and \(2-4\) for \(p=s\).
The lower left block of \(B_0\) across this cut is zero.
If every edge in \(E\) crossing this cut had both endpoint values of \(U\) even, the displayed integer would be divisible by four.
Thus some crossing edge has an endpoint \(i\) with
\[
          \min(p,s)\le i<\max(p,s)
         \quad\text{or}\quad
          \min(q,t)\le i<\max(q,t).                                   \tag{4}
\]

For any fixed coordinate \(i\), at most \(2h\) rows of \(J\) have a pair of indices straddling \(i\) as in (4).
Choose \(j\) at the median row index of the group, with at least half the rows up to rounding on each side.
For a group of size at least eight we can use \(1\le j\le n-1\).
Delete the at most \(2h\) rows straddling \(j\), at most two rows with \(p\) or \(\sigma(p)\) equal to \(j+1\), and at most \(4(c-1)h\) rows straddling any endpoint of an edge across \(j\).
If the original group had more than \(2(2h+2+4(c-1)h+1)\) rows, one row would remain on each side, contradicting (4).
This bounds every negative group, and summing over the intervals proves (2).

<a id="determinant"></a>
## Paying for the largest skew entry

For \(1\le p\le q\le n\), summation in the formula for \(R\) gives
\[
  (B^{-1})_{pq}
    ={\bf1}_{[1,p]}^\top(I-R){\bf1}_{[1,q]}
    ={\bf1}_{[1,p]}^\top R{\bf1}_{[q+1,N]} .
\]
In this rectangular sum at most \(c+1\) integral rows can contribute, by the cut rank bound for \(R\) at \(p\).
The remaining contribution is from at most \(m\) rows and \(m\) columns, since each integral column vanishes on all nonintegral rows.
Its absolute value is at most \(m\) by the unit operator norm.
Applying this also to \(R^\top\) shows
\[
                     \max_{p,q}|(B^{-1})_{pq}|\le m+c+1 .             \tag{5}
\]

We claim
\[
            \log(d/T^2)\ge r/C_0-O(g\log(2+c+r)).                     \tag{6}
\]
When \(T=1\) this follows directly from \(r\le C_0\log d\).
Otherwise take \(i<j\) with \(|E_{ij}|=T\) realizing the minimum in \(g\).
Let \(I\) consist of these two indices and every index coupled to either one by a nonzero entry of \(B\) in either direction.
Write \(s=|I|\le g+5\), \(D=B_{I^c,I^c}\) and \(d'=\det D\), using determinant one on the empty set.

For a new integral matrix \(B'\) keep the \(D\) block, take \((B_0)_{I,I}\) on \(I\), set \(B'_{I^c,I}=0\) and \(B'_{I,I^c}=(B+B^\top)_{I,I^c}\).
This preserves the path symmetric part, gives determinant \(d'\) by block triangularity, and changes \(B\) by rank at most \(2s\).
The corresponding \(R'\) differs from \(R\) by rank at most \(2s\), by the difference of the inverses.
The same [index and rank estimates](#rank) apply to \(B'\) without any bordering congruence, so
\[
                         r\le 2s+C_0\log d'.
\]

The Schur complement \(F\) of \(D\) in \(B\) satisfies \(F^{-1}=(B^{-1})_{I,I}\).
Its principal two-by-two submatrix at \(i,j\) is unchanged because those indices have no couplings to \(I^c\).
Its determinant is \(1+E_{ij}^2-1_{j=i+1}E_{ij}\ge T^2/2\).
Consequently the two largest singular values of \(F\) have product at least \(T^2/2\), by taking the second exterior power as in [C926 v1](Yin_C_G0926_v1.md#statement).
Every other singular value is at least \(1/(s(m+c+1))\) by (5).
Thus
\[
             d=d'\det F\ge\frac{d'T^2}{2}\big(s(m+c+1)\big)^{2-s}.
\]
This proves (6) by the polynomial bound (2).

<a id="congruences"></a>
## The restriction from the bordering vector

Use the notation of [C959 v1](Yin_C_G0959_v1.md#construction),
\[
 v=\operatorname{adj}(B)u,\qquad w=\operatorname{adj}(B)^\top u,\qquad
 x=v+w,\quad a=\Delta v,\quad b=\Delta w,\quad z=a+b=\Delta x .
\]
In difference coordinates, extend \(-K^{-1}K^\top\) by the identity on the additional line of \(\mathbf1\).
The extended matrix is
\[
 M=\begin{pmatrix}R+ab^\top/d&-2ka\\-b^\top&1+2kd\end{pmatrix}
   =\operatorname{diag}(R,1)+\binom{a/d}{-1}
                           \begin{pmatrix}b^\top&-2kd\end{pmatrix}.    \tag{7}
\]
Indeed \(K^{-1}\) has block rows \((B^{-1}-vw^\top/d,-v)\) and \((w^\top,d)\) by the last Schur complement \(1/d\).
Substitute in \(I-K^{-1}(K+K^\top)\) and use \(2H=\Delta^\top\Delta\).
The extension (7) is integral on the entire enlarged lattice since \(B^{-1}-vw^\top/d\) is an integral block of \(K^{-1}\) and \(R+ab^\top/d=I-\Delta(B^{-1}-vw^\top/d)\Delta^\top\).
In particular
\[
                         dR\equiv-ab^\top\pmod d.                     \tag{8}
\]
The entries of \(b\) together with \(d\) have greatest common divisor one, since partial summation recovers \(w\) and \(w^\top u=kd+1\).
The same holds for \(a\).
It follows from (8) that \(a\) vanishes modulo \(d\) off the \(m\) nonintegral rows and \(b\) vanishes modulo \(d\) off the \(m\) nonintegral columns.

Assume \(m(P)\le\log 2\).
The exterior root bound in [C959 v1, (1)](Yin_C_G0959_v1.md#construction) gives \(\|z\|^2=2x^\top Hx\le9d\).
If \(d>9\), each coordinate has absolute value below \(d\), so \(z\) has support at most \(2m\).
Hence
\[
                  \|x\|_\infty\le\|z\|_1\le3\sqrt{2md}.
\]
From \(Bv=B^\top w=du\) we obtain \(\Delta^\top a=B^\top x\).
Summing up to \(j\le n\) gives
\[
 a_1-a_{j+1}
     =x_j+\sum_{p<q\le j} E_{qp}(x_q-x_p)
            +\sum_{p\le j<q} E_{qp}x_q .
\]
Writing each difference in the first sum as a telescoping sum, every coordinate of \(z\) occurs for at most \(c-1\) edges.
The last sum also uses at most \(c-1\) edges.
Since the coordinates of \(a\) sum to zero, this proves
\[
                       \|a\|_\infty\ll cT\sqrt{md}.
\]
If \(\|a\|_\infty\ge d\), then \(d/T^2\ll c^2m\).
Otherwise \(a\) itself has support at most \(m\) and
\[
                2d^2<2dq=2v^\top Bv=\|a\|^2\ll c^2T^2m^2d.
\]
Including \(d\le9\), we have \(d/T^2\ll c^2(1+m)^2\).
Combined with (2), (6) and \(r\le C_0\log d\), this gives
\[
         r\ll g\log(2+c+r),\qquad r\ll\log T+\log(2+c+r).
\]
In the first inequality divide by \(g\) and absorb the logarithm of \(1+r/g\) for large \(r/g\), using \(g\le4c\).
Similarly absorb the logarithm of \(1+r\) in the second.
Thus \(r\ll\min\{\log(2cT),g\log(2c)\}\).

<a id="comparison"></a>
## Comparison in the same Lorentz form

The extended \(M\) preserves \(\operatorname{diag}(I_N,-2k)\) by [the difference-coordinate realization](Yin_C_G0960_v1.md#pencil).
It has characteristic polynomial \((z-1)P(z)\), with just one exterior root by [C959 v1](Yin_C_G0959_v1.md#poles).
The finite order matrix \(\operatorname{diag}(J,1)\) has monic integral characteristic polynomial and preserves exactly the same form.
Both negative indices are one.
By (7) the rank distance is at most \(r+1\).
The [finite order estimate of C904 v185](Yin_C_G0904_v185.md#statement) therefore gives \(m(P)\gg(1+r)^{-2}\).
This proves (1) when \(m(P)\le\log2\), and the rest of the range already has an absolute gap.
The argument supplies no bound on \(c\) for an arbitrary integral skew part.

<a id="short"></a>
## Short approximate congruences without a cutwidth bound

There is a separate restriction on any attempt to use many crossing edges.
Keep the data of (7), write \(\mu=m(P)\le\log 2\), and let \(s\) be the degree of the minimal polynomial of \(\lambda=e^\mu\).
Define
\[
        L_\mu=\frac{\log(1/\mu)-10\log2-4\pi}{28\pi}.
\]
Then all pairs \((f,j)\in\mathbb Z^N\times\mathbb Z\) satisfying
\[
             \|f\|^2+\frac{(b^\top f-jd)^2}{d}<L_\mu                  \tag{9}
\]
lie in a single rational subspace of dimension at most \(N+1-s\).
If \(P\) is irreducible they must have \(j=0\) and \(f\) constant.

Use the bilinear form \([\, ,\,]\) with matrix \(\operatorname{diag}(I_N,-2k)\).
The eigenlines of \(M\) for \(\lambda\) and \(\lambda^{-1}\) form a plane \(V\) of signature \((1,1)\) with positive definite invariant orthogonal complement.
As in the [projection argument of C904 v198](Yin_C_G0904_v198.md#moments), for a rational vector the projection onto \(V\) either vanishes or has nonzero square.
Indeed the two simple eigenvalues \(\lambda,\lambda^{-1}\) are conjugate, since their irreducible factors have absolute constant term one and there are no other roots off the circle.
The two components thus vanish together, as do the components at all their conjugates.
Consequently rational vectors with vanishing projection lie in a rational subspace of codimension \(s\).

For \(y=(f,j/(2k))\) and \(t=b^\top f-jd\), (7) gives
\[
 My=(Rf+at/d,\ j/(2k)-t),\qquad (I-M)y\in\mathbb Z^{N+1}.
\]
The integrality follows from the integral upper left block and the last column of (7).
With \(A_f=\|f\|^2+t^2/d\), the same matrix identity gives
\[
 \begin{aligned}
 [(I-M)y,(I-M)y]
  &=2[y,y]-2[y,My]\\
  &=\|(I-R)f\|^2-2t z^\top f/d+2t^2/d
   \le 7A_f ,
 \end{aligned}
\]
using \(\|z\|\le3\sqrt d\).

Suppose the projection of \(y\) has nonzero square.
If the square is positive put \(Y=y\), and otherwise put \(Y=(I-M)y\).
In the latter case the projected square is multiplied by \(2-\lambda-\lambda^{-1}<0\).
Thus in both cases \(Y\) has positive projected square and \([Y,Y]\le7A_f\).
For all \(h\ge0\), the moments \([Y,M^hY]\) are integral up to a single additive constant in \([0,1)\).
For \(Y=y\) this follows because \(M^hy-y\) is integral and \(y\) pairs integrally with the whole lattice.
For \(Y=(I-M)y\) no correction is needed.

After adding this constant, the moments have a positive circle measure and one positive weight at rate \(\mu\), with total mass including both real terms at most \(1+7A_f\).
In fact each orthogonal rotation on \(V^\perp\) contributes its squared component length times a cosine, the correction is an atom at one, and the plane contributes its projected square times \(\cosh(h\mu)\).
The [quantitative moment estimate of C917 v221, (1)](Yin_C_G0917_v221.md#statement) yields
\[
                    \mu\ge2^{-10}\exp(-4\pi(1+7A_f)),
\]
since the positive weight is at most \((1+7A_f)/2\).
This contradicts (9).
Thus the indicated rational subspace for \((f,j)\) is the inverse image of the projection kernel under the stated scaling of the last coordinate.
For irreducible \(P\) it consists just of the fixed line of \((\mathbf1,0)\).

For instance let \(C_1>0\) be fixed and list \(0,d\) and the least nonnegative residues of all \(b_i\) modulo \(d\) in increasing order.
A gap of size at most \(C_1\sqrt d\) at every step rules out \(\mu\to0\).
Represent each listed residue as \(b^\top f-jd\) with \(f\) a coordinate vector, and use \((0,0),(0,-1)\) for the endpoints.
Every consecutive difference then satisfies (9) for sufficiently small \(\mu\).
Summing puts \((0,-1)\) in the subspace, which is impossible since its scaled vector has negative square.
This tests the candidate residues directly but does not force such a chain for arbitrary couplings.

## Assessment history

### Decision cutwidth

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:06 |
| status | proved |
| reason | I accept the bounds after the independent check of the cut argument, the replacement on the selected set and the projection and moment calculation. Neither test gives a uniform gap for arbitrary coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cutwidth](#statement) | All integer weights, with a bound in terms of the cut size and the degree or size of a largest entry. |
| argument | [Rows](#rank) | Compressing selected columns and counting the positive signs. |
| argument | [Negative signs](#negative) | A separated pair of rows and the obstruction modulo four. |
| argument | [Determinant](#determinant) | Replacing a possibly nonconsecutive principal set and estimating the Schur complement. |
| argument | [Congruences](#congruences) | The integral extension, support and upper bound for the determinant after scaling out the largest entry. |
| argument | [Comparison](#comparison) | The same Lorentz form and rank distance to a finite order matrix. |
| statement | [Approximate congruences](#short) | Rational subspace and residue gaps with no cutwidth hypothesis. |
| argument | [Moment correction](#short) | Projected signs, adjustment at one, quantitative bound and summation of a chain. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#construction) | Border equations and the energy estimate. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#poles) | Single exterior root and its simplicity. |
| dependency | [C959 v2](Yin_C_G0959_v2.md#statement) | Comparison with arbitrary matchings. |
| dependency | [C960 v1](Yin_C_G0960_v1.md#statement) | Logarithmic estimate for rank distance. |
| dependency | [C960 v1](Yin_C_G0960_v1.md#pencil) | Intersection index before the border is used and the difference coordinates. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Norm of the second exterior power. |
| dependency | [C904 v185](Yin_C_G0904_v185.md#statement) | Rank and the exterior root in the common Lorentz form. |
| dependency | [C904 v198](Yin_C_G0904_v198.md#moments) | Projection argument for comparison. |
| dependency | [C917 v221](Yin_C_G0917_v221.md#statement) | Uniform bound for positive moments at one exterior rate. |
| review | [R2469](../audits/reviews/Yin_R_G2469_v1.md#finding) | Isolated independent review of the revised text and the two estimates at their full stated scopes. |

## Current assessment

[Selected decision](#decision-cutwidth)
