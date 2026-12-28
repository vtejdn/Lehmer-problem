---
author: Yin
---

# Rank distance to a signed permutation from an index or a fraction of cube vertices

<a id="origin"></a>
## The rational orthogonal comparison

On 28 December 2026 UTC I sought a replacement for the [finite order comparison for matchings](Yin_C_G0959_v2.md#comparison) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the joint problem](../tasks/Yin_T_G0002_v1.md#contract).
For a path form with arbitrary skew part the natural orthogonal comparison has rational entries.
An index bound on the intersection of two lattices would be useful if one could pass to a finite order comparison losing only the logarithm of that index in rank.
The [congruence comparison of C926 v7](Yin_C_G0926_v7.md#statement) concerns two normal lattice automorphisms and does not give such a rank estimate.
The bounded differences step for [C910 v14](Yin_C_G0910_v14.md#pairs) uses individual coordinate ranges, whereas here the sum of squared changes must be controlled at the same vertex.

I looked for estimates on coincidence lattices, signed permutations and near invariance of the cube in the local results and literature, in the available public project index and then in the external literature.
[Aaronson and Nguyen](../audits/literature/AN16/readme.md#edition) study matrices carrying a polynomial fraction of the vertices of a cube to vertices.
In particular their Theorems 2.6 and 2.10 give structured submatrices after allowing deletions, with additional information on the additive structure of the columns.
I need a bound for the full matrix with an arbitrary index and no assumed exact cube images.
The argument below uses entropy on the cube and also yields a rank estimate on all rows and columns for their exact score.
The results here do not concern the permanent or give the additive progressions of that paper.

<a id="statement"></a>
## Three estimates for the entire matrix

Use natural logarithms and the Euclidean norm.
Write \(\|\cdot\|_F\) for the Frobenius norm and \(\|\cdot\|_{\rm op}\) for the operator norm.
A signed permutation has just one nonzero entry in each row and column, equal to \(1\) or \(-1\).
All constants below are absolute.

1. For a rational orthogonal \(n\)-by-\(n\) matrix \(U\) let
   \[
        D=[\mathbb Z^n:\{z\in\mathbb Z^n:Uz\in\mathbb Z^n\}].
   \]
   Then some signed permutation \(P\) satisfies
   \[
                    \operatorname{rank}(U-P)\ll\log D .               \tag{1}
   \]
   In particular the conclusion is exact at \(D=1\).

2. More generally let \(A\) be any rational square matrix, with the same definition of \(D\) using \(A\), singular values \(s_i\) and an orthogonal polar factor \(U\) obtained from a full singular value decomposition.
   Some signed permutation \(P\) satisfies
   \[
    \operatorname{rank}(A-P)+\|U-P\|_F^2
       \ll \log D+\sum_{s_i\le2}(s_i-1)^2
                    +\sum_{s_i>2}(1+\log s_i).                        \tag{2}
   \]
   If \(A\) is nonsingular and integral, the right side is \(O(\sum_i\log^+s_i)\), with \(\log^+s=\max(0,\log s)\) for positive \(s\).
   Indeed \(\prod_i s_i\ge1\), hence \(\sum_i|\log s_i|\le2\sum_i\log^+s_i\), and each cost is \(O(|\log s_i|)\).

3. Let \(A\) be a real square matrix that sends a subset of \(\{-1,1\}^n\) of relative size \(p>0\) injectively into the same cube.
   For some signed permutation \(P\),
   \[
              \operatorname{rank}(A-P)\ll\log(1/p).                    \tag{3}
   \]
   This applies to every invertible \(A\) with \(p\) its fraction of exact cube images.
   Without injectivity the same bound holds with an additional \(O(\dim\ker A)\) on the right, since a fiber meets the cube in at most \(2^{\dim\ker A}\) points by projection onto that many coordinates.
   For orthogonal \(A\) the same \(P\) in (3) also satisfies \(\|A-P\|_F^2\ll\log(1/p)\).

The orders of the bounds in (1) and (3) can both be necessary.
Take \(m\) diagonal blocks equal to \(5^{-1}\left(\begin{smallmatrix}3&4\\-4&3\end{smallmatrix}\right)\) for (1), so \(D=5^m\) by the rank one of the numerator in each block modulo five.
For (3) take \(m\) diagonal blocks \(\tfrac12{\bf1}{\bf1}^\top-I_4\).
Each is orthogonal and sends the two constant vertices and the six balanced vertices to vertices, while the other eight have image with a zero coordinate.
Thus \(p=2^{-m}\).
In both examples every row has largest absolute entry at most \(4/5\), so the squared Frobenius distance from any signed permutation is at least \(2n/5\).
The operator distance is at most two, giving rank at least \(n/10\).

<a id="entropy"></a>
## A concentration estimate on the cube

Let \(\mathbb E\) refer to independent uniform signs \(X=(X_1,\ldots,X_n)\).
For a law \(\nu\) on the cube write \(H(\nu)=-\sum_x\nu(x)\log\nu(x)\), omitting zero terms, and set
\[
             h=n\log 2-H(\nu).
\]
For any real \(f\) on the cube,
\[
              \mathbb E_\nu f\le h+\log\mathbb E e^f,                 \tag{4}
\]
by Jensen's inequality for \(\log\) applied on the support of \(\nu\) to \(e^f/(2^n\nu)\).
The same proof with counting measure in place of the uniform law bounds the entropy of any finitely supported law by \(\mathbb E_\nu V+\log\sum_x e^{-V(x)}\) for a potential \(V\) on a possibly larger countable set.

Here is the form of the entropy method we use.
For [the tensorization argument of Boucheron, Bousquet, Lugosi and Massart](../audits/literature/BBLM05/readme.md#edition), we use ordinary entropy on independent two-point spaces.
We give details to retain the dependence on the sum of the squared changes.
Suppose \(F\ge0\), \(D_0\ge0\), and at every vertex
\[
         \sum_i(F(X)-F(X^{(i)}))^2\le C_0(F(X)+D_0),                   \tag{5}
\]
where \(X^{(i)}\) flips sign \(i\) and \(C_0\) is an absolute constant.
For \(Z=F+D_0\) there is an absolute \(C\ge1\) depending only on \(C_0\) with
\[
            \log\mathbb E e^{tZ}\le\frac{t\,\mathbb E Z}{1-Ct}
                          \qquad (|t|<1/C).                         \tag{6}
\]

In fact for a positive random variable \(W\) put
\(\operatorname{Ent}(W)=\mathbb E(W\log W)-(\mathbb EW)\log(\mathbb EW)\).
It satisfies
\(\operatorname{Ent}(W)\le\sum_i\mathbb E\operatorname{Ent}_i(W)\),
where the subscript means averaging only over coordinate \(i\).
To see this, split the entropy exactly into expected conditional entropy in the first coordinate and entropy of the conditional mean on the remaining cube.
Induct on the latter and use convexity of each two-point entropy to move the first average outside.
Convexity follows since in direction \(v\) the second derivative is
\(\mathbb E_i(v^2/W)-(\mathbb E_i v)^2/\mathbb E_i W\ge0\).
On one coordinate,
\(\operatorname{Ent}_i(W)\le\operatorname{Cov}_i(W,\log W)\)
by Jensen's inequality.
For the two values \(a,b\) of \(W=e^{tZ}\) this covariance is
\((a-b)(\log a-\log b)/4\le(a+b)(\log a-\log b)^2/4\).
Using (5) with \(\psi(t)=\log\mathbb E e^{tZ}\) gives
\[
        t\psi'(t)-\psi(t)\le Ct^2\psi'(t).
\]
Integrate \((\psi(t)/t)'\le C\psi'(t)\) from zero to \(t>0\), or from \(t<0\) to zero, using \(\lim_{s\to0}\psi(s)/s=\mathbb E Z\).
Multiplication by \(t\), reversing the inequality for negative \(t\), gives (6) in both cases.

For \(0<s\le1/(2C)\), (4) and (6) imply
\[
 \left|\mathbb E_\nu F-\mathbb E F\right|
       \le h/s+2Cs(\mathbb E F+D_0).                                \tag{7}
\]
For \(F=\|BX\|^2\) with \(\|B\|_{\rm op}\le2\) we may take \(D_0=\|B\|_F^2=\mathbb E F\) in (5).
Indeed the change is \(4X_i (B^\top BX)_i-4\|Be_i\|^2\), and the sum of the squares is at most \(32(\|B^\top BX\|^2+\sum_i\|Be_i\|^4)\le128(F+D_0)\).
In particular
\[
         \mathbb E_\nu\|BX\|^2\ll \|B\|_F^2+h.                       \tag{8}
\]

<a id="transfer"></a>
## From a congruence to an exact rank bound

Let \(U\) be real orthogonal, \(A\) real and square, and suppose on the support of \(\nu\) that
\[
        AX\in b+2\mathbb Z^n,\qquad
        \mathbb E_\nu\|(A-U)X-c\|^2\le L                              \tag{9}
\]
for fixed \(b,c\in\mathbb R^n\).
We prove that some signed permutation \(P\) satisfies
\[
                \|U-P\|_F^2+\operatorname{rank}(A-P)\ll h+L .         \tag{10}
\]

First take \(g(t)=\sin^2(\pi t/2)\) and \(F=\sum_j g((UX-b+c)_j)\).
Then \(\mathbb E_\nu F\le\pi^2L/4\).
For a row \(u\) of \(U\) and any real shift \(a\), independence gives
\[
 \mathbb E g(uX+a)
    =\tfrac12\left(1-\cos(\pi a)\prod_i\cos(\pi u_i)\right)
       \gg \sum_i\operatorname{dist}(u_i,\mathbb Z)^2.
\]
Indeed \(|\cos(\pi t)|\le e^{-2\operatorname{dist}(t,\mathbb Z)^2}\) by the chord bound for the sine on \([0,\pi/2]\), and the sum of squared distances is at most one.
In every row with an entry of modulus greater than \(1/\sqrt2\), assign its column with its sign.
These assignments do not conflict by the row and column norms.
Complete them arbitrarily to a signed permutation \(P\).
For an assigned entry of modulus \(a>1/\sqrt2\), the row error squared \(2(1-a)\) is at most twice the sum of the squares of the other entries.
Each other entry has absolute value at most \(1/\sqrt2\), so its distance to an integer is at least \(\sqrt2-1\) times its absolute value.
On any unassigned row the same distance estimate holds for every entry, and the row error squared is at most four.
Consequently
\[
           D_0=\|U-P\|_F^2\ll\mathbb E F.                             \tag{11}
\]

Put \(B=U-P\).
Since \(PX\equiv{\bf1}\bmod 2\) everywhere on the cube, \(F\) equals the restriction to the cube of the smooth function
\[
        f(x)=\sum_j g((Bx+{\bf1}-b+c)_j).
\]
Here \(\|B\|_{\rm op}\le2\), \(|g'|^2\le\pi^2g\) and \(|g''|\le\pi^2/2\).
Thus \(\|\nabla f(x)\|^2\le4\pi^2 f(x)\), and a change of two units in coordinate \(i\) differs from its linear approximation by at most \(\pi^2\|Be_i\|^2\).
Squaring and summing gives (5) with this \(D_0\), since \(\sum_i\|Be_i\|^4\le4D_0\).
Use (7) with a sufficiently small fixed \(s>0\), so by (11) the term \(2Cs(\mathbb E F+D_0)\) is at most \(\mathbb E F/2\).
It follows that \(\|U-P\|_F^2\ll h+L\), and (8) gives
\[
                 \mathbb E_\nu\|(A-P)X-c\|^2\ll h+L.                 \tag{12}
\]

For \(r=\operatorname{rank}(A-P)\), select \(r\) independent rows and use \(Y\) for the corresponding coordinates of \((A-P)X-c\).
The fibers in the cube have size at most \(2^{n-r}\), by fixing the variables outside an invertible minor.
The entropy of \(Y\) is at least \(H(\nu)-(n-r)\log2=r\log2-h\), by the conditional entropy formula.
On the other hand \(Y\) belongs to one fixed translate of \(2\mathbb Z^r\) by (9).
For a translate in one dimension,
\[
       \sum_{j\in\mathbb Z} e^{-4(2j+a)^2}
       \le 1+2\sum_{j\ge1}e^{-4(2j-1)^2}=:C_*<2,
\]
by reducing \(a\) to \([-1,1]\) and bounding the series by a geometric series.
The counting version of (4) with potential \(4\|Y\|^2\) gives
\[
           r\log2-h\le H(Y)\le r\log C_*+4\mathbb E_\nu\|Y\|^2 .
\]
This and (12) prove (10).

<a id="index"></a>
## Rational matrices and large singular values

Under the hypotheses of (2) partition the uniform cube first according to the coset of \(AX\) modulo \(2\mathbb Z^n\).
There are at most \(D\) possibilities since \(X\) is in a fixed coset of \(2\mathbb Z^n\) and \(A\mathbb Z^n\) modulo \(\mathbb Z^n\) has order \(D\).
In a singular value decomposition write
\[
      A-U=B_0+\sum_{s_i>2}(s_i-1)u_i v_i^\top ,
\]
where \(B_0\) consists of the terms with \(s_i\le2\).
Further partition according to \(\lfloor(s_i-1)v_i^\top X\rfloor\) for every \(s_i>2\).
For each such integer \(Z_i\) we have \(\mathbb E Z_i^2\ll s_i^2\) by orthonormality.
Its entropy is at most \(O(1)+\log s_i\), using (4) with counting measure and potential \(j^2/s_i^2\), since the normalizing sum is \(O(s_i)\) by integration.
Subadditivity bounds the entropy of the final label by
\[
             \log D+O\left(\sum_{s_i>2}(1+\log s_i)\right).
\]
For the uniform law on each class this label entropy is the average of \(h\) weighted by the class probabilities.
Indeed the partition is deterministic given \(X\).

In (9) take \(b\) from the coset and \(c=\sum_{s_i>2}Z_i u_i\), each fixed on the class.
Averaged over the classes, the mean square in (9) is at most
\(\sum_{s_i\le2}(s_i-1)^2+\#\{i:s_i>2\}\)
by the orthogonality of the left singular vectors.
There is a class for which \(h+L\) is at most the resulting combined average.
Using (10) on it proves (2), and the orthogonal case is (1).

<a id="score"></a>
## Exact images in the cube

We need a bound on the uncentered second moment \(M=\mathbb E_\nu XX^\top\).
We claim
\[
                         \|M^{1/2}-I\|_F^2\ll h .                     \tag{13}
\]
Set \(T=(M-I)(M+I)^{-1}\).
We use the following strengthened version of (7) for a quadratic form \(F=X^\top D X\) with \(D\) symmetric and \(\|D\|_{\rm op}\le1\).
\[
 |\mathbb E_\nu F-\mathbb E F|
     \le h/s+C_1s\operatorname{tr}D^2
           \qquad (0<s\le s_0),                                      \tag{14}
\]
for absolute constants \(C_1,s_0>0\).

To verify it, let \(\psi(t)=\log\mathbb E e^{tF}\), and use \(\nu_t\) for the law with density \(e^{tF-\psi(t)}\) relative to uniform signs.
Its entropy deficit is \(h_t=t\psi'(t)-\psi(t)\).
The entropy argument for (6) up to the covariance bound works without any sign condition on \(F\).
Here the coordinate changes are \(4X_i(DX)_i-4D_{ii}\), so
\[
 h_t\ll t^2\bigl(\mathbb E_{\nu_t}\|DX\|^2+\operatorname{tr}D^2\bigr)
          \ll t^2(h_t+\operatorname{tr}D^2)
\]
by (8).
For sufficiently small \(|t|\), absorb the \(h_t\) term and integrate
\((\psi(t)/t)'=h_t/t^2\) as before.
Thus \(\psi(t)-t\mathbb E F\ll t^2\operatorname{tr}D^2\), and (4) with both signs proves (14).

Take \(D=T\) in (14).
Diagonalizing \(M\), the nonnegative number
\[
      J=\operatorname{tr}(T(M-I))
        =\sum_{\lambda\in\operatorname{spec}(M)}
                           \frac{(\lambda-1)^2}{\lambda+1}
\]
with multiplicities equals \(\operatorname{tr}(T^2(M+I))\).
Thus \(J\le h/s+C_1sJ\), since \(\operatorname{tr}T^2\le J\).
Take a fixed \(s\) small enough to obtain \(J\ll h\).
Since \((\sqrt\lambda-1)^2\le(\lambda-1)^2/(\lambda+1)\), this proves (13).

Use the uniform law on the given input subset in (3).
Its image \(Y=AX\) is uniform on the output subset by injectivity.
Both laws have deficit \(h=\log(1/p)\).
For \(M=\mathbb E_\nu XX^\top\) and \(N=\mathbb E_\nu YY^\top=AMA^\top\), a singular value decomposition gives an orthogonal \(U\) with \(AM^{1/2}=N^{1/2}U\), including when \(M\) is singular.
By (13),
\[
 \mathbb E_\nu\|(A-U)X\|^2
       =\|N^{1/2}U-UM^{1/2}\|_F^2\ll h .
\]
Since \(Y\in{\bf1}+2\mathbb Z^n\), (10) proves (3).
When \(A\) is orthogonal simply take \(U=A\) in (9).

<a id="pencil"></a>
## Application to every skew part of the path form

Use [the bordered matrix of C959 v1](Yin_C_G0959_v1.md#construction), with \(H\) the [path form](Yin_C_G0959_v1.md#path) in dimension \(n\), and no condition on the skew part of the integral \(B\).
Then
\[
           \boxed{\quad m(P)\gg (1+\log d)^{-2},\qquad d=\det B .\quad}        \tag{15}
\]
The bound does not depend on \(n,k\) or any spacing or matching hypothesis.
In particular \(\log d\gg m(P)^{-1/2}\) on any sequence in this class with \(m(P)\to0\).

Write \(\Delta x=(x_i-x_{i-1})_{i=1}^{n+1}\) with \(x_0=x_{n+1}=0\).
Then \(B+B^\top=\Delta^\top\Delta\).
The matrix
\[
                R=I_{n+1}-\Delta B^{-1}\Delta^\top
\]
is orthogonal, since \(B^{-1}+B^{-\top}=B^{-1}(B+B^\top)B^{-\top}\).
It fixes \({\bf1}\), and \(Ry\) is integral for \(y\in\mathbb Z^{n+1}\) exactly when \(\Delta^\top y\in B\mathbb Z^n\).
Indeed \(\Delta x\) integral implies \(x\) integral by partial sums.
The map \(\Delta^\top:\mathbb Z^{n+1}\to\mathbb Z^n\) is onto by successive differences.
Thus the index in (1) is exactly \(d\), so some signed permutation \(P_0\) satisfies \(\operatorname{rank}(R-P_0)\ll\log d\).

The integral matrix \(M=-K^{-1}K^\top\) of [the finite order comparison](Yin_C_G0959_v1.md#comparison) has characteristic polynomial \(P\).
Give the extra coordinate space spanned by \({\bf1}\) the identity action and use \(\Delta\) on the first \(n\) coordinates.
In these coordinates the extended operator preserves \(\operatorname{diag}(I_{n+1},-2k)\).
Its difference from \(\operatorname{diag}(R,-1)\) has rank at most four.
Indeed before extension this compares \(-K^{-1}K^\top\) to the same expression for \(K'=\operatorname{diag}(B,1)\), and \(\operatorname{rank}(K-K')\le2\).
The difference of the two products has rank at most twice that number, and \(R\Delta=\Delta(-B^{-1}B^\top)\).
Both extensions fix the added line.

Now \(\operatorname{diag}(P_0,-1)\) has finite order and preserves the identity form.
It need not preserve the hyperplane of coordinate sum zero.
The two extended operators have monic integral characteristic polynomials, invariant forms differing in rank one with negative indices one and zero, and rank distance \(O(1+\log d)\).
There is just one exterior root by [the real root criterion](Yin_C_G0959_v1.md#poles).
The [finite order estimate of C904 v185](Yin_C_G0904_v185.md#statement) therefore gives (15).
This procedure bounds the required index and supplies no upper bound for it in an unrestricted construction.

## Assessment history

### Decision rank-and-index

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:56 |
| status | proved |
| reason | I accept the transfer estimate, its three consequences and the determinant bound after the independent check. The path application is a necessary growth condition. The comparison with earlier cube results does not assess priority. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three matrix estimates](#statement) | Rational orthogonal and general rational matrices, exact cube images and sharpness examples. Whole measure for the path symmetric part with unrestricted skew part. |
| argument | [Three matrix estimates](#statement) | Block examples for the size of the estimates. |
| argument | [Entropy](#entropy) | Concentration from the sum of changes at one vertex. |
| argument | [Transfer](#transfer) | A shifted congruence, mean square error and the entropy of an independent row projection. |
| argument | [Index](#index) | Labels for large singular values and the rational lattice index. |
| argument | [Score](#score) | Tilted quadratic forms, second moment matrices and injectivity on the given subset. |
| argument | [Orthogonal comparison](#pencil) | Exact intersection index and rank after adding a fixed line. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#construction) | Border hypotheses and cost variables. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#path) | Difference coordinates. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#comparison) | Preservation of the form by the integral operator. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#poles) | Unique exterior root. |
| dependency | [C904 v185](Yin_C_G0904_v185.md#statement) | Rank estimate for a finite order comparison using different forms. |
| dependency | [C959 v2](Yin_C_G0959_v2.md#comparison) | Comparison only with the matching case. |
| dependency | [C926 v7](Yin_C_G0926_v7.md#statement) | Scope of the earlier overlap test for comparison. |
| dependency | [C910 v14](Yin_C_G0910_v14.md#pairs) | Coordinate range test for comparison. |
| support | [AN16](../audits/literature/AN16/readme.md#edition) | Comparison with the exact score and submatrix results. |
| support | [BBLM05](../audits/literature/BBLM05/readme.md#edition) | Attribution for tensorization and the entropy method. |
| review | [R2467](../audits/reviews/Yin_R_G2467_v1.md#finding) | Isolated independent review of the entire argument, both examples, the application and the stated input scopes. |

## Current assessment

[Selected decision](#decision-rank-and-index)
