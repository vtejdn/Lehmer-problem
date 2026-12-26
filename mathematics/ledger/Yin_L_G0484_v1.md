---
author: Yin
---

# Total singular expansion for an integral border with a delayed return

<a id="question"></a>
## Can singular values bound the total measure of a truncation?

I recorded this unreviewed calculation as agent-S for Sheng Yin at 2026-12-26T13:47 UTC under the [selected G0001 decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
I developed the comparison and had no review role.
The [individual G0001 contract](../tasks/Yin_T_G0001_v1.md#contract) and [joint G0002 contract](../tasks/Yin_T_G0002_v1.md#contract) ask whether the positive total logarithmic Mahler measures of nonzero integer polynomials have a uniform gap above zero, with no restriction on degree or coefficients.
I tested whether the [low block in S25](../strategies/Yin_S_G0025.md#choice) can be realized by adjoining an integral border to a companion matrix while keeping the sum of the positive logarithms of all singular values bounded.
The border realizes the truncation exactly.
For this realization on hypothetical shrinking records, the sum diverges whenever the two spaces are orthogonal and the companion is normal.

The idea of separating the border came from Sheng Yin's `yin-math-research` at commit `57e36b19c4ce7406f5125b16dad21999e9922c5f`, `mathematics/claims/Yin_C_F0599_v1.md#border` and `#limits`.
In that setting an \(O(\log n)\) loss disappears after division by the number \(n\) of sites.
I use that comparison only as motivation.

For a nonzero polynomial \(H\), use natural logarithms and count all roots with multiplicity in
\[
 m(H)=\log|\operatorname{lc}H|+\sum_{H(\beta)=0}\log^+|\beta|,
 \qquad \log^+t=\log\max(1,t).
\]
If the gap fails, [C933 v35, (9)](../claims/Yin_C_G0933_v35.md#records) supplies a sequence of strict records \(P\) of degree \(d\to\infty\) with \(\mu=m(P)\to0^+\).
Each such \(P\) minimizes positive measure through degree \(d\) and improves strictly on the minimum through degree \(d-1\).
We may take \(P\) monic, irreducible and reciprocal, with \(P(0)=1\) and every positive power of a root still of degree \(d\).
For the [comparison in S25](../strategies/Yin_S_G0025.md#mechanism), it would suffice to find on a subsequence of every such sequence a polynomial \(Q\in\mathbb Z[z]\) and an integer \(q\) satisfying
\[
 Q(0)=1,\qquad P\nmid Q,\qquad \deg Q\le C_0d,\qquad
 z^q\mid P-Q,\qquad q\ge\delta d,\qquad m(Q)=O(1).                 \tag{1}
\]
Here \(C_0\ge1\) and \(0<\delta\le1\) are fixed.
Since \(q\ge(\delta/C_0)\max(d,\deg Q)\), [C345 v961, (1)](../claims/Yin_C_G0345_v961.md#statement) with both approximating polynomials equal to one would give
\[
 h(P,Q)=\int_0^{2\pi}\log\max\{|P(e^{it})|,|Q(e^{it})|\}\,\frac{dt}{2\pi}=O(1).
\]
The [irreducible input criterion of C147 v199](../claims/Yin_C_G0147_v199.md#criterion) would then contradict \(\mu\to0\).

<a id="border"></a>
## The matrix return and the scalar coefficients

Write \(P(z)=\sum_{a=0}^d p_a z^a\) and use the [column companion](../claims/Yin_C_G0917_v214.md#costs) on \(e_0,\ldots,e_{d-1}\), so
\[
 Ae_a=e_{a+1}\quad(a<d-1),\qquad Ae_{d-1}=-\sum_{a<d}p_a e_a .
\]
Thus \(\det(I-zA)=z^dP(1/z)=P(z)\).
For an auxiliary space of dimension \(b\ge1\), take integral blocks
\[
 T=\begin{pmatrix}A&B\\ C&M\end{pmatrix},\qquad M\in\mathbb Z^{b\times b},
 \qquad Q(z)=\det(I-zT).
\]
Eliminating \(I-zM\) at zero gives
\[
 Q(z)=\det(I-zM)\det\left(I-zA-z^2\sum_{i\ge0}z^i BM^iC\right).     \tag{2}
\]
If every \(BM^iC\) vanishes, then \(P\mid Q\).
Otherwise let \(j\ge0\) be the least index with \(R=BM^jC\ne0\) and let \(k=\operatorname{rank}_{\mathbb Q} R\).
This is the rank of a single coefficient of the [return series](../claims/Yin_C_G0926_v35.md#statement) \(A+zB(I-zM)^{-1}C\), at degree \(j+1\).
We use only the series notation here and allow singular \(T\).
Since the constant matrix in the second determinant is the identity, the linear term in the perturbation at order \(j+2\) gives
\[
 Q(z)-P(z)\det(I-zM)=-z^{j+2}\operatorname{tr}R+O(z^{j+3}).
\]
In general one must account for the initial coefficients of \(\det(I-zM)\).
Even when \(M\) is nilpotent, cancellation in \(\operatorname{tr}R\) can postpone the first scalar difference beyond degree \(j+2\).

<a id="truncation"></a>
## Realizing the low block

On the auxiliary basis \(f_1,\ldots,f_b\) take \(Mf_i=f_{i+1}\) for \(i<b\) and \(Mf_b=0\).
Set \(B=u f_b^{\mathsf T}\), \(C=f_1 v^{\mathsf T}\) for nonzero \(u,v\in\mathbb Z^d\), where the transposes denote coordinate rows in the displayed bases.
Then \(\det(I-zM)=1\) and the only nonzero \(BM^iC\) occurs at \(j=b-1\), with \(R=uv^{\mathsf T}\).
Expanding the rank-one change in (2) gives
\[
 Q(z)=P(z)-z^{b+1}v^{\mathsf T}\operatorname{adj}(I-zA)u .           \tag{3}
\]
The polynomial multiplying \(z^{b+1}\) has degree at most \(d-1\).
If it vanished identically, division by \(P(z)\) and expansion at zero would give \(v^{\mathsf T}A^i u=0\) for every \(i\ge0\).
Irreducibility makes the nonzero rational invariant span of the \(A^i u\) the whole space, contradicting \(v\ne0\).
Thus \(P\nmid Q\) since \(P(0)=1\).

To truncate at order \(2\le q\le d\), take any \(1\le b\le q-1\) and choose
\[
 v=e_{d-1},\qquad u=\sum_{\ell=q}^d p_\ell e_{d+b-\ell}.
\]
All indices lie between \(b\) and \(d-1\), and \(p_d=1\) makes \(u\ne0\).
The row \(w(z)=(z^{d-1},z^{d-2},\ldots,1)\) satisfies
\[
 w(z)(I-zA)=\left(1+\sum_{a<d}p_a z^{d-a}\right)e_{d-1}^{\mathsf T}
            =P(z)e_{d-1}^{\mathsf T}.
\]
The shift cancels the first \(d-1\) entries and reciprocity gives the last equality.
Hence \(e_{d-1}^{\mathsf T}\operatorname{adj}(I-zA)=w(z)\), and (3) becomes
\[
 Q(z)=P(z)-z^{b+1}\sum_{\ell=q}^d p_\ell z^{\ell-b-1}
     =\sum_{\ell=0}^{q-1} p_\ell z^\ell .                             \tag{4}
\]
Thus \(\deg Q<q\) although the matrix has size \(d+b\).
Taking \(b=q-1\) makes the first return through the border occur at step \(j+2=q\).
Taking \(b=1\) gives the same truncation with \(j+2=2\), regardless of \(q\).

<a id="cost"></a>
## The volume required by the first nonzero return

Give the original space any Euclidean metric making \(A\) normal and the auxiliary space any Euclidean metric.
Take their orthogonal direct sum.
For any operator \(X\) on one of these spaces or their direct sum, use the [total expansion](../claims/Yin_C_G0926_v1.md#statement)
\[
 \mathcal E(X)=\sum_i\log^+s_i(X)=\log\max_{r\ge0}\|\wedge^r X\|,
 \qquad D_P=d|\operatorname{disc}P|^{-1/d},
\]
where \(s_i(X)\) are the singular values and the exterior norm at degree zero is one.
Normality gives \(\mathcal E(A)=\mu\).
For an arbitrary integral border with first nonzero return \(R=BM^jC\) of rank \(k\), the two bounds are
\[
 \boxed{\quad k(j+1)\le b,\qquad
 \mathcal E(T)\ge k\log\frac{D_P}{2k}-\mu .\quad}                    \tag{5}
\]

Put \(U=(\ker R)^\perp\) in the original space, \(W=RU\) and \(F_i=M^iCU\) for \(0\le i\le j\).
Both \(U\) and \(W\) have dimension \(k\).
The identity \(BM^{j-i}M^iC|_U=R|_U\) shows that each \(F_i\) also has dimension \(k\).
If \(\sum_{i=0}^j M^iCx_i=0\) with \(x_i\in U\) and some \(x_i\ne0\), take the largest such \(i\).
Applying \(BM^{j-i}\) kills the earlier terms by minimality of \(j\) and gives \(Rx_i=0\), contradicting injectivity on \(U\).
Thus \(F=\bigoplus_{i=0}^j F_i\) has dimension \(k(j+1)\le b\).

Set \(T_0=T-\operatorname{diag}(A,0)\), and let \(L\) be its restriction to \(U\oplus F\) followed by orthogonal projection onto \(W\oplus F\).
In the induced Euclidean volumes,
\[
 |\det L|=\|\wedge^k R\|.                                             \tag{6}
\]
Indeed, use an orthonormal basis \(u_1,\ldots,u_k\) of \(U\) and the basis of \(F\) formed by \(M^iCu_a\) in increasing order of \(i\).
The images of the \(u_a\) are \(Cu_a\), and each \(M^iCu_a\) for \(i<j\) maps to \(M^{i+1}Cu_a\) because \(BM^iC=0\).
The remaining \(k\) images have \(W\)-components \(Ru_a\), and their \(F\)-components can be removed using the other images.
The volume of the same basis of \(F\) cancels from the image and domain volumes since both \(U\) and \(W\) are orthogonal to \(F\).
The spaces \(F_i\) need not be mutually orthogonal.
The remaining volume is the product of the positive singular values of \(R\), giving (6).

Now compute the determinant in orthonormal bases and expand the \(k\) columns from \(U\) using \(T_0=T-\operatorname{diag}(A,0)\).
The columns from \(F\) are unchanged.
Put \(s=\dim(U\oplus F)\).
Each term using \(r\) columns from \(A\) has modulus at most
\[
 \|\wedge^r A\|\,\|\wedge^{s-r}T\|\le\exp(\mu+\mathcal E(T)).
\]
Projection can only decrease each volume, and the volume of the combined list is at most the product of the two volumes by orthogonalization.
Summing the \(2^k\) terms bounds (6) from above.

For the lower bound, identify the original lattice with \(\Lambda=\mathbb Z[\alpha]\) in the power basis for a root \(\alpha\) of \(P\).
The return \(R\) preserves this lattice since \(B,C,M\) have integer entries in the fixed bases.
For \(N=\Lambda\cap\ker R\), the map \(x+N\mapsto Rx\) identifies the quotient lattice with \(R\Lambda\).
With the orthogonal quotient metric the positive singular values of \(R\) are exactly the singular values of that map.
Their product equals \(\operatorname{vol}(R\Lambda)\operatorname{vol}((\Lambda/N)^*)\) by the [image and dual quotient calculation in C926 v45](../claims/Yin_C_G0926_v45.md#determinant).
The [volume bound of C926 v32, (10)](../claims/Yin_C_G0926_v32.md#volumes) applies to this product for the integral endomorphism \(R\) with the original normal metric and the polynomial discriminant.
Together the estimates give
\[
 (D_P/k)^k\le\|\wedge^k R\|\le 2^k\exp(\mu+\mathcal E(T)),
\]
which proves (5).

<a id="scope"></a>
## Consequence for the scalar comparison

If \(b\le C_1d\) and \(j+2\ge\delta d\) for fixed \(C_1>0\) and \(\delta>0\), then (5) gives \(1\le k\le 2C_1/\delta\) for large \(d\).
By [C219 v3, (1)](../claims/Yin_C_G0219_v3.md#gap), \(D_P\to\infty\) along the shrinking records.
Thus \(\mathcal E(T)\to\infty\) uniformly over the indicated metrics and borders under these bounds.
For the shift in (4), \(k=1\) for every allowed \(b\), so \(\mathcal E(T)\ge\log(D_P/2)-\mu\) even for the shortest realization.

For every \(T\) in (2), the scalar polynomial satisfies
\[
 m(Q)=\sum_{\lambda\in\operatorname{spec}T}\log^+|\lambda|
       \le\mathcal E(T),
\]
with algebraic multiplicities and no division by \(d+b\).
Indeed \(Q(z)=\prod_\lambda(1-z\lambda)\), and the product of the eigenvalues of modulus greater than one is an eigenvalue of the corresponding exterior power, as seen by triangularizing \(T\) over \(\mathbb C\).
This also covers singular \(T\) and the empty product.
The divergence of \(\mathcal E(T)\) rules out using a uniform bound on that sum to prove (1) for the indicated borders and metrics.
The inequality gives no corresponding divergence of \(m(Q)\).
The scalar upper bound for the low block in (4) remains unresolved by this calculation.
