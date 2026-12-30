---
author: Yin
---

# Small readings and nonzero residues of ordered sums on two lengths of resampled blocks

<a id="origin"></a>
## What changes when all positions are read?

On 30 December 2026 UTC the coordinating researcher for Sheng Yin proposed estimating the ordinary second moment of the readings after resampling a block of a returned word.
I investigated this proposal as a strategy delegate and developed the argument below in a subsequent proof assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S1](../strategies/Yin_S_G0001.md#ordered) concerns information carried by the later coefficients in the division of the difference word by the minimal polynomial.
The [consecutive readings of C1001 v4](Yin_C_G1001_v4.md#statement) detect divisibility exactly.
Its [proposed lower bound](Yin_C_G1001_v4.md#limits) concerns the size of residues at the common letters.

We keep every row of the matrix of readings and use the return of both words to replace certain growing powers by a sum over the suffix.
This gives a single choice of characters for two block lengths and a common subspace on which their Hankel matrices have small squared norms.
At the common letters a positive proportion of the readings have nonzero residues with high probability.
For the shorter block we divide all the readings by the modulus and obtain a sum of squares tending to zero in probability.

The inputs include the [ordered sum and return law of C1001 v1](Yin_C_G1001_v1.md#statement), the [Gaussian comparison of C1001 v2](Yin_C_G1001_v2.md#localization) and the [choice of several lengths in C1001 v4](Yin_C_G1001_v4.md#choice).
The earlier checks are recorded in [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding), [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding) and [R2887](../audits/reviews/Yin_R_G2887_v1.md#finding), including the [addendum on the nonzero lift](../audits/reviews/Yin_R_G2887_v1.md#addendum-on-the-lift-condition).
The [prediction bound in C1001 v3](Yin_C_G1001_v3.md#test) remains a separate question.

<a id="statement"></a>
## Two block lengths and a common set of characters

Take any sequence of monic irreducible reciprocal polynomials \(P(X)=\sum_{j=0}^d p_j X^j\) in \(\mathbb Z[X]\) with \(p_0=1\), \(d=2g\to\infty\) and \(0<\mu=m(P)\to0\).
Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
     =\log|a|+\sum_j\log\max(1,|\gamma_j|),\qquad a\ne0,
\]
with multiplicities.
Fix a root \(\alpha\) of \(P\) and put
\[
 \begin{gathered}
 F=\mathbb Q(\alpha),\quad O=\mathbb Z[\alpha],\quad
 t=\alpha+\alpha^{-1},\quad F_0=\mathbb Q(t),\quad
 \delta=\alpha-\alpha^{-1},\quad P(X)=X^g S(X+X^{-1}),\\
 N=d^2,\quad \Delta=|\operatorname{disc}P|^{1/d},\quad
 \eta=\log(d/\Delta),\quad
 D=\bigl(|\operatorname{disc}P|\,|P(1)P(-1)|\bigr)^{1/(2d)},\quad
 \lambda=\sqrt{2/\pi}.
 \end{gathered}
\]
Choose one \(\beta_i\) from each reciprocal pair with \(|\beta_i|\le1\), and write \(t_i,\delta_i\) for the corresponding values of \(t,\delta\).
Set \(\ell_i=-\log|\beta_i|\), so \(\sum_i\ell_i=\mu\).

Use the [real space and lattices of C1001 v2](Yin_C_G1001_v2.md#coordinates).
The space \(\mathcal V\) consists of vectors \((\delta_i c_i)_{i=1}^g\) with \(c_i\) real at real traces and conjugate at conjugate traces.
Its inner product is \(\langle w,z\rangle=\Re\sum_i\overline{w_i}z_i\).
Write
\[
 \Lambda=\delta\mathbb Z[t],\qquad
 e_h=\sum_{v=1}^h p_{d-h+v}(\alpha^v-\alpha^{-v})\quad(1\le h\le g),
 \qquad \Lambda'=\Lambda+\mathbb Z e_g/2.
\]
We evaluate field elements in the chosen embeddings.
For \(w\) in the real dual lattice \(\Lambda^*\) put
\[
 a_h=\langle w,e_h\rangle,\qquad
 u_l=\langle w,\alpha^l-\alpha^{-l}\rangle\quad(l\in\mathbb Z).
\]
At a positive integer modulus \(m\), the character \(z\mapsto\exp(2\pi\mathrm i\langle w,z\rangle/m)\) on \(\Lambda'/m\Lambda\) has index given by the class of \(a\) in
\[
 \mathcal A_m=(\mathbb Z/m\mathbb Z)^{g-1}\times(\mathbb Z/2m\mathbb Z).
\]
At even \(m\) the index is new when at least one coordinate is odd.

For length \(r\ge d\), take two independent uniform sign words \(x,y\) with positions \(0,\ldots,r-1\) and identify each with its polynomial in ascending powers.
Put
\[
 \mathcal E_r=\{x(\alpha)=y(\alpha)\},\qquad p(r)=\Pr(\mathcal E_r),
 \qquad R(x)=\sum_{j<i}x_jx_i\alpha^{i-j},\qquad
 Z_r=(R(x)-R(y))/4 .
\]
Write \(\Pr_r,\mathbb E_r\) for the law conditional on \(\mathcal E_r\), and set \(W=(x-y)/2\), \(J=\{j:W_j=0\}\).
The quotient \(W/P\) is integral under this law.
For \(j\in J\) the [quotient reading in C1001 v4, (5)–(6)](Yin_C_G1001_v4.md#lags) is \(\xi_j(w)=\sum_{i<j}W_i u_{j-i}\).
Write \(\|z\|_{\mathbb R/\mathbb Z}=\min_{n\in\mathbb Z}|z-n|\) and put
\[
 \begin{aligned}
 \phi_{m,r}(a)&=\mathbb E_r\exp(2\pi\mathrm i\langle w,Z_r\rangle/m),&
 B_{m,r}(a)&=\frac{m^2}{r}\sum_{j\in J}\|\xi_j(w)/m\|_{\mathbb R/\mathbb Z}^2,\\
 T_{r,\beta_i}&=\sum_{v\ne j}\Pr_r(v,j\in J)|\beta_i|^{2|v-j|},&
 K_r&=\operatorname{diag}(T_{r,\beta_i}),\qquad L_r=(\det K_r)^{1/(2g)} .
 \end{aligned}
\]
The sum in \(T_{r,\beta_i}\) uses ordered pairs of positions and the determinant is on \(\mathcal V\).

Take the two block lengths
\[
 H=d,\quad H=H_0=\lfloor d\eta/(4\mu)\rfloor .
\]
For either length define
\[
 \begin{gathered}
 E_H=\{i:H\ell_i>1/4\},\qquad r_H=|E_H|,\qquad
 \tau_H=\frac dN\sum_{i=1}^g\min\{1,H/N+H\ell_i\},\\
 U_H(w)=(u_{j+p+1})_{0\le j<d,\ 0\le p<H},\qquad
 b(X)=\sum_{p=0}^{H-1}b_p X^p\quad(b\in\mathbb Z^H).
 \end{gathered}
\]
The entries of \(U_H(w)\) are integers since each \(\alpha^l-\alpha^{-l}\) belongs to \(\Lambda\) by [the lag description in C1001 v4](Yin_C_G1001_v4.md#lags).
Eventually \(d<H_0=o(N)\).

At length \(N\) choose \(k\) uniformly among the \(q_H=d-\lceil H/d\rceil\) integers with \(H\le kd\) and \(k<d\), independently of \(W\) under \(\Pr_N\).
Set \(I=[kd,(k+1)d)\), using integer positions.
Given \(k\) and \(W\) on \([0,kd-H)\cup I\), draw \(W'\) independently of \(W\) from the conditional law of \(W\) given these data.
The suffix after \(I\) remains subject to the return condition in each draw.
Use \(\mathbb P_H,\mathbb E_H^\circ\) for this experiment, including the choice of \(k\).
Put
\[
 B_p=W_{kd-1-p}-W'_{kd-1-p}\quad(0\le p<H),\qquad
 J_I=\{0\le j<d:kd+j\in J\},\qquad
 Y_H(w)=U_H(w)B/m .
\]
Thus \(B\) lists the block difference in reverse order and \(Y_H(w)\) gives the real readings before any reduction modulo one.
Each \(H\) uses its own resampling law.

**Common characters.**
Eventually there exist a power of two \(m\ge2\), a set \(\mathcal I\) of at least \(g/100\) integers in \([N-\lfloor g/20\rfloor,N]\) containing \(N\), and a family \(\mathcal W\) of more than \(2^g\) lifts of distinct new indices at \(m\).
Each \(w\in\mathcal W\) satisfies
\[
 0\ne w\in\Lambda^*,\qquad \|K_N^{1/2}w\|\le\lambda m\sqrt g.       \tag{1}
\]
For every \(w\in\mathcal W\) and \(r\in\mathcal I\) we have
\[
 \frac{L_r}{2\Delta}\le m<\frac{16L_r}{D},\qquad
 \phi_{m,r}(a)\ge e^{-g},\qquad
 \mathbb E_r B_{m,r}(a)\le\frac{2gm^2}{\pi r}.                       \tag{2}
\]
For each of the two \(H\) there is a real orthogonal projection \(\Pi_H\) on \(\mathbb R^H\), depending only on \(P,H\), of rank \(H-r_H\), with \(r_H\le4H\mu\).
For every \(w\in\mathcal W\) and every eligible \(k\),
\[
 \boxed{
 \begin{aligned}
 \mathbb E_H^\circ(\|Y_H(w)\|_2^2\mid k)&\le(128/\pi)\tau_H,\\
 \sum_{l>r_H}s_l(U_H(w))^2
       &\le\|U_H(w)\Pi_H\|_F^2\le(64/\pi)m^2\tau_H .
 \end{aligned}}                                                     \tag{3}
\]
The \(s_l\) are the singular values in decreasing order, with zeros appended, and the subscript \(F\) on a matrix norm denotes the Frobenius norm.
The right side of the first bound tends to zero for \(H=d\) and also for \(H=H_0\) when the number of roots off the unit circle is \(o(d)\).

**Integral matrices and consecutive readings.**
For every positive integer \(m\) and every lift satisfying (1), let \(f\in\mathbb Z[X]\) of degree below \(g\) be given by \(w_i=\overline{f(t_i)/(\delta_iS'(t_i))}\).
Then
\[
 |\det U_d(w)|=|N_{F_0/\mathbb Q}f(t)|^2\ge1.                        \tag{4}
\]
The Smith invariants of \(U_d(w)\) are those of multiplication by \(f(t)\) on \(\mathbb Z[t]\), each repeated twice.
For either \(H\), eventually for all such \(m,w\) and all \(b\in\{-2,-1,0,1,2\}^H\),
\[
 U_H(w)b\equiv0\pmod m\quad\Longleftrightarrow\quad P\mid b(X).
                                                                         \tag{5}
\]
At \(H=d\) the map \(b\mapsto U_d(w)b\bmod m\) is injective on the whole indicated set.

**Resampled differences.**
Write \(\mathcal R=\log(1/p(N))\).
For both lengths,
\[
 \mathbb P_H\{B(X)\in P\mathbb Z[X]\}\le
       \frac{2\mathcal R/q_H+\log2}{d\log2}=o(1),                       \tag{6}
\]
where the event means divisibility in \(\mathbb Z[X]\).
For each fixed \(\varepsilon>0\), uniformly over \(w\in\mathcal W\),
\[
 \mathbb P_H\left(
  \#\{j\in J_I:Y_H(w)_j\notin\mathbb Z\}<(1/4-\varepsilon)d
                 \right)=o(1).                                      \tag{7}
\]
Here (6) and (7) average over the eligible blocks.

**Many integral inputs for the same family.**
Take any subfamily \(\mathcal F\subseteq\mathcal W\) of size \(2^g\).
Define
\[
 \mathcal B(\mathcal F,m)=
 \left\{b\in\{-2,-1,0,1,2\}^d:
 \frac1{|\mathcal F|}\sum_{w\in\mathcal F}\|U_d(w)b\|_2^2
               \le(256/\pi)m^2\tau_d\right\}.
\]
Let \(\rho=(1,4,6,4,1)/16\) on \(-2,-1,0,1,2\) in this order, and write \(h(\rho)=-\sum_z\rho(z)\log\rho(z)\).
For the support \(\mathcal S_d\) of \(B\) in the length-\(d\) resampling experiment,
\[
 \boxed{\quad
 \log|\mathcal B(\mathcal F,m)\cap\mathcal S_d|
       \ge d\bigl(h(\rho)-o(1)\bigr)>d\log4 .
 \quad}                                                               \tag{8}
\]
The error is uniform over these subfamilies.
The set in (8) uses the average of the squared norms across the same chosen characters for each input.

<a id="scales"></a>
## Size of the blocks and the weights

The [discriminant estimate of C933 v233, (1)](Yin_C_G0933_v233.md#statement) for irreducible units gives
\[
 \log d\ge\eta\gg\mu^{-1/3}\log(1/\mu).
\]
Here \(\Delta\) is the \(d\)-th root of the absolute discriminant and the upper bound uses integrality.
As in [C1001 v4, (13)](Yin_C_G1001_v4.md#norm), \(1/\mu=O((\log d)^3)\) eventually.
Hence \(H_0/d\to\infty\), \(H_0=O(d(\log d)^4)=o(N)\) and \(q_H=d-o(d)\) at both lengths.
If \(n_*\) counts all roots off the circle, then
\[
 0<\tau_H\le\frac12,\qquad
 \tau_H\le\frac{H}{2N}+\min\{H\mu/d,n_* /(2d)\}.                     \tag{9}
\]
Indeed the term \(H/N\) can be counted at every representative and the remaining contribution at the \(n_*/2\) interior representatives is at most \(\min\{H\mu,n_*/2\}\) before multiplication by \(d/N\).
This gives the two assertions of convergence following (3).

For \(b=e^{-\ell}=|\beta_i|\) write \(S_N(b)=2\sum_{v=1}^{N-1}(N-v)b^{2v}\).
The [deletion argument of C1001 v1](Yin_C_G1001_v1.md#moment) gives \(\Pr_N(v,j\in J)\ge1/4\) for distinct positions.
Thus \(T_{N,\beta_i}\ge S_N(b)/4\).
The [decreasing sequences in C1001 v4](Yin_C_G1001_v4.md#weights) give \(S_N(b)\ge N\sum_{v=1}^{N-1}b^{2v}\).
We will also use
\[
 T_{N,\beta_i}\ge\frac{N^2}{5(1+N\ell)}                              \tag{10}
\]
eventually, uniformly in \(i\).
For \(z=N\ell\), the decreasing function \(2(1-x)e^{-2zx}\) on \([0,1]\) has integral at most \(S_N(b)/N^2+2/N\).
Its integral is one at \(z=0\) and equals \((2z-1+e^{-2z})/(2z^2)\) for \(z>0\).
The latter is at least \(1/(1+z)\) since \(z-1+(1+z)e^{-2z}\) vanishes at zero and has derivative \(1-(1+2z)e^{-2z}\ge0\).
Now \(2(1+z)/N\le2/N+2\mu=o(1)\), proving (10).

<a id="suffix"></a>
## Replacing growing powers by the suffix

For a fixed \(k\) put \(D_v=W_v-W'_v\) and \(C_s=D_{kd+d+s}\) for \(0\le s<N-d\), extending the digits by zero past \(N-1\).
Define the real \(d\times H\) and \(d\times(N-d)\) matrices
\[
 \begin{aligned}
 F_H(w)_{jp}
   &=\Re\sum_{i=1}^g\overline{w_i}
       \left(\beta_i^{j+p+1}
           -\mathbf1_{\{i\notin E_H\}}\beta_i^{-j-p-1}\right),\\
 G_H(w)_{js}
   &=\Re\sum_{i\in E_H}\overline{w_i}\beta_i^{d+s-j}.
 \end{aligned}
\]
The row index is \(0\le j<d\).
Since \(W,W'\) are multiples of \(P\), for each \(i\)
\[
 0=\sum_v D_v\beta_i^{v-kd-j}
   =\sum_{p=0}^{H-1} B_p\beta_i^{-j-p-1}
       +\sum_{s=0}^{N-d-1} C_s\beta_i^{d+s-j}.
\]
The prefix before \(kd-H\) and the digits of \(I\) cancel.
For \(i\in E_H\) substitute this relation in the negative term of \(u_{j+p+1}\) after summing against \(B_p\).
For \(i\notin E_H\) retain both terms.
We obtain
\[
                       U_H(w)B=F_H(w)B+G_H(w)C.                     \tag{11}
\]
This holds even if \(W_{kd+j}\ne0\).
For \(j\in J_I\) the left side in that row is precisely the difference of the two quotient readings, by cancellation of the other preceding digits.
The suffix can be empty, in which case \(C=0\).

For every real coefficient list \(c_v\) we have
\[
               \mathbb E_N\left|\sum_v c_vW_v\right|^2
                         \le\sum_v|c_v|^2.                          \tag{12}
\]
In fact the [second moment before omission of a position in C1001 v1](Yin_C_G1001_v1.md#moment) bounds the left side by \(\sum_v|c_v|^2 p_v/(2p(N))\), where \(p_v\) is the unconditioned probability of return with position \(v\) omitted.
Forcing that digit to be zero costs probability \(1/2\), so \(p(N)\ge p_v/2\).
In a row of (11) use the linear form on a single word with the indicated coefficients on the reversed preceding block and the suffix.
These two lists of positions are disjoint.
Given the shared digits, the squared difference between the two draws has conditional mean twice the conditional variance of the form.
Bounding that variance by its conditional second moment, averaging the shared digits for this \(k\), and applying (12) proves
\[
 m^2\mathbb E_H^\circ(\|Y_H(w)\|_2^2\mid k)
       \le 2\langle w,Q_H w\rangle,\qquad
 \langle w,Q_H w\rangle=\|F_H(w)\|_F^2+\|G_H(w)\|_F^2.                \tag{13}
\]
The second equality defines a positive semidefinite operator on \(\mathcal V\) since all entries are real linear forms in \(w\).

<a id="projection"></a>
## The real subspace for the Hankel matrices

For \(i\in E_H\), the omitted contribution to \(U_H(w)\) has entries \(-\Re(\overline{w_i}\beta_i^{-j-1}\beta_i^{-p})\).
Let \(V_H\subseteq\mathbb R^H\) be spanned by the real and imaginary parts of the vectors \((\beta_i^{-p})_{0\le p<H}\) for \(i\in E_H\).
For these indices \(|\beta_i|<1\), so real traces give real roots and nonreal traces occur in conjugate pairs with conjugate interior roots.
The indicated vectors are independent over \(\mathbb C\) before taking parts, by the Vandermonde determinant on the first \(r_H\) columns, since \(r_H\le g\le H\).
Replacing each conjugate pair by its real and imaginary parts is an invertible complex change of the pair.
Keeping the real vectors from real traces therefore gives \(\dim_{\mathbb R}V_H=r_H\), also when \(E_H\) is empty.
Moreover \(r_H\le4H\mu\) by summing the defining inequalities.
The corresponding column space for the omitted terms lies in the span of the real and imaginary parts of \((\beta_i^{-j-1})_{0\le j<d}\), also of real dimension \(r_H\) by the same argument with a nonzero factor in each vector.

For \(\Pi_H\) the orthogonal projection onto \(V_H^\perp\),
\[
         U_H(w)\Pi_H=F_H(w)\Pi_H,\qquad
         \|U_H(w)\Pi_H\|_F^2\le\langle w,Q_H w\rangle.                \tag{14}
\]
In an orthonormal eigenbasis of \(U_H(w)^tU_H(w)\), its trace against \(\Pi_H\) is a weighted sum of the decreasing squared singular values.
The weights are diagonal entries of the projection in \([0,1]\) summing to \(H-r_H\).
The minimum over all such weights is the sum of the smallest \(H-r_H\) eigenvalues, by moving weight from larger to smaller values.
This proves the first inequality on the second line of (3).

<a id="cost"></a>
## The trace of the two squared norms

The scalar weights of \(K_N\) are the same at conjugate traces.
On the real space \(\mathcal V\) there is one dimension for a real trace, including a purely imaginary line at a root on the unit circle, and two dimensions for a conjugate pair of nonreal traces.
Thus its real dimension is \(g\).
For a matrix entry of the form \(\Re\sum_i\overline{w_i}z_i\), the squared norm of the form after composition with \(K_N^{-1/2}\) is at most \(\sum_i|z_i|^2/T_{N,\beta_i}\).
Indeed it is the squared norm of the real orthogonal projection of \((z_i/\sqrt{T_{N,\beta_i}})_i\) onto \(\mathcal V\) in the ambient real Euclidean space \(\mathbb C^g\).
Summing these bounds over entries gives an upper bound for \(\operatorname{tr}(K_N^{-1}Q_H)\).

If \(i\notin E_H\), the two powers in \(F_H\) have difference of modulus at most \(2\cosh(1/2)\) since \(j+p+1\le d+H\le2H\).
There is no contribution from \(G_H\).
By (10) the bound from this \(i\) is at most
\[
 5(2\cosh(1/2))^2\frac dN(H/N+H\ell_i).
\]
Here \(H/N+H\ell_i<1\) eventually and \(5(2\cosh(1/2))^2<32\).
For \(i\in E_H\) each row of each matrix uses distinct positive exponents at most \(N-1\), since \(H+d\le N\) eventually.
Their two squared sums contribute at most \(2d\sum_{v=1}^{N-1}|\beta_i|^{2v}/T_{N,\beta_i}\le8d/N\).
In this case \(\min\{1,H/N+H\ell_i\}\ge1/4\).
Thus
\[
                  \operatorname{tr}(K_N^{-1}Q_H)\le32\tau_H.       \tag{15}
\]

<a id="selection"></a>
## The change in Gaussian mass

Let \(h=\lfloor g/20\rfloor\), \(C_r=\mathbb E_r(Z_r\otimes Z_r)\) on \(\mathcal V\), and \(\overline C=h^{-1}\sum_{r=N-h}^{N-1} C_r\) for \(h\ge1\).
Take
\[
 A=K_N+4C_N+5\overline C+
             \sum_{H\in\{d,H_0\}}\frac{g}{32\tau_H}Q_H,\qquad
 L_A=(\det A)^{1/(2g)} .
\]
By [C1001 v1, (11)](Yin_C_G1001_v1.md#moment), \(\operatorname{tr}(K_r^{-1}C_r)\le g/4\).
The [uniform weight comparison in C1001 v4, (14)](Yin_C_G1001_v4.md#weights) gives \(K_r=(1+o(1))K_N\) coordinatewise and \(L_r=(1+o(1))L_N\) for \(N-h\le r\le N\).
Applying the arithmetic and geometric mean inequality to the eigenvalues of \(K_N^{-1/2}AK_N^{-1/2}\) and using (15) gives
\[
 (L_A/L_N)^2\le g^{-1}\operatorname{tr}(K_N^{-1}A)
             \le 1+1+5/4+2+o(1)=21/4+o(1).
\]
To offset this increase in volume use \(A\ge K_N+4C_N\).
For the eigenvalues \(x_i\ge0\) of \(K_N^{-1/2}C_NK_N^{-1/2}\), inversion reverses the order on positive definite operators and hence
\[
 \operatorname{tr}(A^{-1}C_N)\le
 \operatorname{tr}((K_N+4C_N)^{-1}C_N)
      =\sum_i\frac{x_i}{1+4x_i}\le g/8.                              \tag{16}
\]
The last step uses concavity and monotonicity on \([0,\infty)\) and \(\sum_i x_i\le g/4\).

Let \(M\) be the first power of two at least \(7.9L_N/D\).
The [dual separation and discriminant bounds of C1001 v2, (8)–(9)](Yin_C_G1001_v2.md#discriminant) give \(L_N/\Delta\to\infty\), \(1\le D\le\sqrt{2\Delta}\,e^{\mu/d}\) and \(M\to\infty\).
For \(w\in\Lambda^*\) write
\[
 H_M(w)=\exp(-\pi\|A^{1/2}w\|^2/(\lambda M)^2),\quad
 \Theta=\sum_w H_M(w),\quad \Phi(w)=\phi_{M,N}(a).
\]
Apply [C1001 v2, (11)](Yin_C_G1001_v2.md#localization) with this \(A\ge K_N\), using the [real lattice sum of C345 v917, (3)](Yin_C_G0345_v917.md#gaussian).
The lattice \(MA^{-1/2}\Lambda\) has covolume \((MD/L_A)^g\) and the translation is \(A^{-1/2}Z_N\).
Thus
\[
 \sum_w H_M(w)\Phi(w)=
 (\lambda MD/L_A)^g\,\mathbb E_N
 \sum_{v\in\Lambda}\exp(-\pi\lambda^2\|A^{-1/2}(Mv+Z_N)\|^2).
\]
With zero translation this gives \(\Theta\ge(\lambda MD/L_A)^g\).
Pairing \(v,-v\) retains at least the untranslated sum times \(\exp(-\pi\lambda^2\|A^{-1/2}Z_N\|^2)\), since the paired cross terms give a hyperbolic cosine at least one.
Convexity, \(\pi\lambda^2=2\) and (16) now give
\[
                    \sum_w H_M(w)\Phi(w)\ge e^{-g/4}\Theta.
\]

By [C1001 v4, (15)](Yin_C_G1001_v4.md#tails), \(0\le\Phi(w)\le1\).
Outside \(\|A^{1/2}w\|\le\lambda M\sqrt g\), bound \(H_M(w)\) by \(e^{-\pi g/2}H_M(w)^{1/2}\).
Replacing \(\lambda\) by \(\sqrt2\lambda\) in the untranslated sum increases the prefactor by \(2^{g/2}\) and decreases each nonconstant primal term.
Thus the discarded mass is at most \(e^{-(\pi-\log2)g/2}\Theta\).
Discarding \(\Phi(w)<e^{-3g/4}\) costs at most another \(e^{-3g/4}\Theta\).
Each remaining summand is at most one, so the number retained is at least
\[
              (1-o(1))\left(\lambda e^{-1/4}MD/L_A\right)^g.        \tag{17}
\]
The lower limit of this base is at least \(7.9\sqrt{2/\pi}\,e^{-1/4}/\sqrt{21/4}>2.13\), using \(\pi<22/7\) and \(e<2.72\).
The factor needed for grouping the shorter lengths satisfies \(2^{1+1/20}<2.08\), as \((1.04)^{20}>2\).

<a id="descent"></a>
## One modulus for both lengths of the preceding block

The retained lifts have distinct indices at \(M\).
A nonzero difference at the same index would lie in \(M(\Lambda')^*\subseteq M\Lambda^*\) and have \(K_N^{1/2}\)-norm at least \(M\sqrt g L_N/\Delta>2\lambda M\sqrt g\) eventually by [C1001 v2, (8)](Yin_C_G1001_v2.md#discriminant).
Discard zero and halve the lift and modulus together while the modulus is even and the lift lies in \(2\Lambda^*\).
The ratio \(w/m\) is unchanged, and \(\|A^{1/2}w\|\le\lambda m\sqrt g\) at each step implies (1).
The same separation applied to a single nonzero lift gives \(m\ge L_N/(\lambda\Delta)\to\infty\).
The final modulus is even with a new index.
Multiplication by \(M/m\) recovers the original index, including its last coordinate with period \(2M\), so distinctness is preserved within each stopping modulus.

By \(m\le M<15.8L_N/D\) and the weight comparison, the modulus bounds in (2) hold throughout \([N-h,N]\) eventually.
The [contraction estimate of C1001 v4, (16)](Yin_C_G1001_v4.md#tails) gives \(\phi_{m,r}(a)\ge2^{-h}e^{-3g/4}\ge e^{-g}\) on this interval.
For the mean bound use [C1001 v4, (18)](Yin_C_G1001_v4.md#choice),
\[
                 r\mathbb E_r B_{m,r}(a)\le4\langle w,C_rw\rangle.
\]
At \(N\) the right side is at most \(\lambda^2m^2g\).
Its average over the shorter lengths is at most \(4\lambda^2m^2g/5\) by the term \(5\overline C\).
At least \(h/5\) shorter lengths therefore meet the same bound as at \(N\).
Group by the set of all qualifying shorter lengths and the stopping modulus as in [C1001 v4](Yin_C_G1001_v4.md#descent).
There are at most \(2^h\) such subsets and \(O(\log d)\) possible moduli since \(L_N\le N\) and \(D\ge1\).
By (17) a group has more than \(2^g\) members eventually.
Adding \(N\) gives \(|\mathcal I|\ge1+h/5\ge g/100\).
Finally, for each of the two \(H\) the term involving \(Q_H\) gives
\[
 \langle w,Q_H w\rangle\le32\lambda^2m^2\tau_H=(64/\pi)m^2\tau_H .
\]
Together with (13)–(14) this proves (3).

<a id="integral"></a>
## The trace pairing and the order of the digits

By [C1001 v2, (6)](Yin_C_G1001_v2.md#discriminant) the polynomial \(f\) in (4) exists and \(f(t)\ne0\) by (1).
The [trace formula of C1001 v4, (8)](Yin_C_G1001_v4.md#trace) gives
\[
 (U_d(w))_{jp}=\operatorname{Tr}_{F/\mathbb Q}
       \left(\frac{\alpha^j\alpha^p\alpha^g f(t)}{P'(\alpha)}\right).
\]
The pairing with numerator \(\alpha^j\alpha^p\) alone is unimodular by the coefficient calculation there.
This is the same multiplication argument as in the [Hankel determinant calculation of C917 v146](Yin_C_G0917_v146.md#trace), here with the numerator \(\alpha^g f(t)\) in the single order \(O\).
Thus \(U_d(w)\) is its matrix times the multiplication matrix of \(\alpha^g f(t)\) on \(O\) in the power basis.
Multiplication by \(\alpha^g\) is unimodular since \(\alpha\) is a unit.
Also \(O=\mathbb Z[t]\oplus\alpha\mathbb Z[t]\), since \(t\in O\), \(\alpha^2=t\alpha-1\) and \([F:F_0]=2\).
In this integral basis multiplication by \(f(t)\) has two identical diagonal blocks and zero off the blocks.
Reducing both blocks by the same integral basis changes and interleaving their diagonal entries proves the Smith assertion.
Taking determinants proves (4).

For \(b\in\mathbb Z^H\), put \(b^*(X)=X^{H-1}b(X^{-1})\), retaining the prescribed length even for zero end coefficients.
Row \(j\) of \(U_H(w)b\) is
\[
              \sum_{i=0}^{H-1} [X^i]b^*(X)\,u_{H+j-i}.
\]
Thus the consecutive probe indices start at \(H\) for the polynomial in chronological order.
By [C1001 v4, (2)](Yin_C_G1001_v4.md#statement) with \(c=1/4\) and \(H-1\le d\eta/(4\mu)\), vanishing of every row modulo \(m\) is equivalent to \(P\mid b^*\) for the stated coefficients and (1).
Since \(b^*(\alpha)=\alpha^{H-1}b(\alpha^{-1})\), reciprocity and irreducibility give (5).

For injectivity take the difference of two vectors of length \(d\), so its entries have modulus at most four.
Call its reversed polynomial \(G\).
If all readings vanish modulo \(m\) and \(P\nmid G\), [C1001 v4, (9)](Yin_C_G1001_v4.md#trace) and [the norm bounds (10)–(11)](Yin_C_G1001_v4.md#norm) give
\[
 \frac{L_N}{\lambda\Delta}
 \le |N_{F/\mathbb Q}G(\alpha)|^{1/d}
 \le \sqrt{\frac{2d}{\Delta}}\,e^{2\mu}\,4\sqrt d .
\]
The norm comparison there uses only the coefficient norm in the upper bound.
The ratio of the right side to the left is \(O(e^{2\mu-\eta/2}\sqrt{\mu+1/d})=o(1)\) by [C1001 v1, (13)](Yin_C_G1001_v1.md#radii), which gives \(L_N\gg d^2/\sqrt{1+2d\mu}\).
This is impossible, and \(P\mid G\) forces \(G=0\) since its degree is below \(d\).

<a id="entropy"></a>
## Conditioning on two adjacent blocks

For finite laws use the [entropy conventions of C987 v3](Yin_C_G0987_v3.md#statement), writing \(\mathsf D(L\Vert Q)=\mathbb E_L\log(L/Q)\) for relative entropy when \(L\) is supported on the support of \(Q\).
We use only the finite law identities.
Factoring joint masses into marginal and conditional masses splits the relative entropy into the marginal cost and the mean conditional cost.
Each cost is nonnegative by concavity of the logarithm.
In particular passing to a function of the data decreases relative entropy weakly.
For an event with probabilities \(p_1,p_0\) under \(L,Q\), the binary comparison gives
\[
             p_1\log(1/p_0)\le\mathsf D(L\Vert Q)+\log2             \tag{18}
\]
when \(p_0>0\), since binary entropy is at most \(\log2\).
A null event under \(Q\) is null under \(L\).

Before conditioning, \(W\) has product law \(\nu^{\otimes N}\) with \(\nu=(1,2,1)/4\) on \(-1,0,1\).
The return is determined by \(W\), so conditioning multiplies its mass there by \(1/p(N)\).
By [C1001 v1, (1)](Yin_C_G1001_v1.md#endpoints),
\[
 \mathsf D(\mathcal L_N(W)\Vert\nu^{\otimes N})
        =\mathcal R\le d\log(4N)+(N-1)\mu=o(N).
\]
Here \(\mathcal L_N\) denotes distribution under \(\Pr_N\).
Write \(X_l=(W_{ld},\ldots,W_{ld+d-1})\) for \(0\le l<d\), \(X_{<l}=(X_i)_{i<l}\), and
\[
 c_l=\mathbb E_N\mathsf D(\mathcal L_N(X_l\mid X_{<l})\Vert\nu^{\otimes d}),
 \qquad \sum_l c_l=\mathcal R .
\]
For fixed eligible \(k\) the mean cost of the pair \(X_{k-1},X_k\) given \(X_{<k-1}\) is \(c_{k-1}+c_k\).
Expanding it in the opposite order and dropping the first nonnegative term gives
\[
 \mathbb E_N\mathsf D\bigl(
       \mathcal L_N(X_{k-1}\mid X_{<k-1},X_k)\Vert\nu^{\otimes d}
                         \bigr)\le c_{k-1}+c_k .                    \tag{19}
\]

The data \(X_{<k-1},X_k\) include the shared prefix and \(I\) since \(H\ge d\).
Given those shared digits and \(k\), the draw \(W'\) is independent of the whole original word.
Its conditional distribution remains unchanged upon also specifying \(X_{<k-1}\) and \(X_{k-1}\).
Hence adjoining \(W'\) to the conditioning in (19) preserves the conditional distribution of \(X_{k-1}\).
Let \(Q\) keep the actual joint law of \((k,X_{<k-1},X_k,W')\) and draw \(X_{k-1}\) independently with law \(\nu^{\otimes d}\).
Only these variables are used in this comparison.
Averaging (19) shows that the actual joint law relative to \(Q\) costs at most \(2\mathcal R/q_H=o(d)\).

Given the kept variables, at most one \(X_{k-1}\) can give \(P\mid B(X)\).
Indeed changes in these digits affect only the first \(d\) coefficients of \(B(X)\), in reverse order.
The difference of two possible choices would give a multiple of \(P\) of degree below \(d\).
Thus the event has \(Q\)-probability at most \(2^{-d}\) by the largest atom of the product law.
Equation (18) proves (6).
By (5) this event agrees with simultaneous vanishing of the \(d\) residues for every lift satisfying (1), with a single event independent of the lift.

<a id="letters"></a>
## How many common letters have a nonzero residue?

Fix a selected \(w\).
Under \(Q\) condition first on the kept variables, so \(J_I\) is fixed.
The vector \(mY_H(w)\) is a fixed translate of \(U_d(w)\) applied to the reversal of \(X_{k-1}\).
For any subset of \(a\) rows in \(J_I\), (4) gives row rank \(a\) over the reals.
Choose \(a\) columns forming an invertible minor.
After fixing the other digits, exact vanishing of the chosen rows specifies at most one tuple in these columns.
Under the conditional product law this costs probability at most \(2^{-a}\).

Let \(Z\) count the rows in \(J_I\) with \(Y_H(w)_j=0\).
For \(s>0\), expand \(e^{sZ}\) as a product of one plus \(e^s-1\) times each zero indicator.
The subset bounds give
\[
 \mathbb E_Q\left(e^{s(Z-|J_I|/2)}\mid k,X_{<k-1},X_k,W'\right)
       \le \cosh(s/2)^{|J_I|}\le e^{s^2d/8}.
\]
Thus \(Q(Z>|J_I|/2+\varepsilon d)\le e^{-2\varepsilon^2d}\) by taking \(s=4\varepsilon\).
By (18)–(19) the corresponding actual probability tends to zero uniformly in \(w\).
The marginal law of \((k,X_k)\) costs at most \(\mathcal R/q_H\) relative to uniform eligible \(k\) and an independent block with law \(\nu^{\otimes d}\), by dropping the prefix in each \(c_k\).
Under that reference law the zero indicators in \(X_k\) are independent fair bits.
The same exponential bound in both directions and (18) give \(|J_I|/d\to1/2\) in probability.

Finally the number of rows with \(Y_H(w)_j\in\mathbb Z\setminus\{0\}\) is at most \(\|Y_H(w)\|_2^2\).
Its expectation is bounded by (3) and (9), so divided by \(d\) it tends to zero in probability uniformly in \(w\).
Subtracting both types of integer readings from \(|J_I|\) proves (7).
Uniformity here bounds the largest individual failure probability.
It gives no assertion of simultaneous success for every character on a single draw.

<a id="inputs"></a>
## Counting actual integral differences

At \(H=d\) the shared data are exactly \(k,X_{<k-1},X_k\).
Given them the two preceding blocks are independent with the same conditional law as in (19).
The relative entropy of the pair against two independent blocks with law \(\nu^{\otimes d}\) is twice the one-block cost by the product formula.
Keep the actual shared data in both laws, average this conditional bound and pass to the reversed difference.
Since two independent digits of law \(\nu\) have difference law \(\rho\), this gives
\[
          \mathsf D(\mathcal L(B)\Vert\rho^{\otimes d})
                   \le4\mathcal R/q_d=o(d).                         \tag{20}
\]
Here \(\mathcal L(B)\) uses \(\mathbb P_d\).

For any fixed \(\mathcal F\) as in (8), average (3) first over \(k\) and then over its \(2^g\) characters.
The same random \(B\) is used in every term.
The mean of the defining average for \(\mathcal B(\mathcal F,m)\) is at most \((128/\pi)m^2\tau_d\).
Hence \(A_0=\mathcal B(\mathcal F,m)\cap\mathcal S_d\) has actual probability at least \(1/2\).
Equations (18) and (20) give
\[
         \rho^{\otimes d}(A_0)\ge\exp(-8\mathcal R/q_d-2\log2).
\]
For any fixed \(\varepsilon>0\), under \(\rho^{\otimes d}\) the set where \(-\log\rho^{\otimes d}(b)<d(h(\rho)-\varepsilon)\) has mass at most \(e^{-c_\varepsilon d}\) for some \(c_\varepsilon>0\).
Indeed the bounded variable \(h(\rho)+\log\rho(z)\) for \(z\) of law \(\rho\) has mean zero and log moment generating function \(O(s^2)\) near zero by Taylor expansion.
Apply the exponential Markov inequality to the sum with a sufficiently small fixed \(s>0\).
After removing this set at least half the displayed mass lower bound remains eventually.
Each remaining atom has mass at most \(\exp(-d(h(\rho)-\varepsilon))\).
Taking logarithms of the resulting cardinality bound and then letting \(\varepsilon\) decrease to zero proves the first inequality in (8).
The second follows from
\[
 h(\rho)=\tfrac32\log2+\tfrac38\log(8/3)>2\log2
\]
since \((8/3)^3>2^4\).
The estimates are uniform in the chosen subfamily.
For every one of its members, the distinct inputs counted in (8) give distinct images modulo \(m\) by the length-\(d\) injectivity.

<a id="limits"></a>
## A sufficient counting bound on strict records

The [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records) attain the least positive total logarithmic measure through degree \(d\), strictly below the minimum through degree \(d-1\).
Failure of the [unrestricted gap](../tasks/Yin_T_G0002_v1.md#contract) supplies such a sequence with \(\mu\to0^+\) eventually satisfying the hypotheses above.

Consider the following proposed bound on an infinite subsequence of every shrinking sequence of strict records.
For each sufficiently late record on that subsequence and every power of two \(L_N/(2\Delta)\le m<16L_N/D\), take any \(2^g\) lifts of distinct new indices satisfying (1) and (2) at \(r=N\).
Require their family \(\mathcal F\) to satisfy
\[
                         |\mathcal B(\mathcal F,m)|\le4^d.           \tag{21}
\]
This would suffice for the gap, since the common modulus and any \(2^g\) of the lifts above contradict (21) by (8).
The first unsupported implication is from strict minimality to (21).
The derivation of (1)–(8) makes no comparison with competing polynomials of degree at most \(d\).
The [squared conjugates of shrinking records in C1001 v3](Yin_C_G1001_v3.md#limits) would satisfy the same hypotheses with a better competitor of the same degree.

In particular, (7) permits the vanishing second moment in (3) at \(H=d\).
At \(H_0\) with \(o(d)\) roots off the circle, the [sum over the common letters in C1001 v4, (4)](Yin_C_G1001_v4.md#variance) is bounded in expectation by the same vanishing quantity since distance to the nearest integer is bounded by absolute value.
For general signatures (3) gives a bounded second moment at \(H_0\).
Deriving a lower bound of the required size for the residue sum or an upper bound such as (21) for the number of inputs with small average squared norm remains open.

## Assessment history

### Decision two-lengths

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:08 |
| status | proved |
| reason | I adopt (1)–(20) and the conditional implication of (21) after R2896. I checked the substitution for growing powers, the common subspace for the projected matrices, the loss from the extra forms in Gaussian selection, the distinction between an individual probability and a common event, and the relative entropy of the conditional pair. The stated upper bound (21) is a sufficient condition and remains unproved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v5](#statement) | Small actual second moments on two block lengths with common characters, a determinant formula, many nonintegral readings and an exponential count of short integer inputs. |
| argument | [Size estimates](#scales) | Length parameters and root weights. |
| argument | [Suffix substitution](#suffix) | Control of the growing powers from the return condition. |
| argument | [Projection](#projection) | Common subspaces before averaging over the characters. |
| argument | [Trace cost](#cost) | Weight of the two additional forms. |
| argument | [Gaussian choice](#selection) | Simultaneous bounds on character lifts. |
| argument | [Moduli and lengths](#descent) | Simultaneous choice after division by powers of two. |
| argument | [Integer matrix](#integral) | Determinant, invariant factors and the vanishing test. |
| argument | [Shared data](#entropy) | Entropy of the earlier digits and the divisibility event. |
| argument | [Common positions](#letters) | Many noninteger readings with high probability. |
| argument | [Input count](#inputs) | One subfamily and the entropy of its admissible differences. |
| argument | [Sufficient estimate](#limits) | Conditional implication of the proposed upper bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#statement) | Return law and ordered sums. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#coordinates) | The real space and trace bases. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#lags) | Expression for the quotient readings. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Lower bound for the discriminant deficit. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#norm) | Bounds on the measure and on field norms. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#moment) | Conditional second moment and joint zero positions. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#weights) | Weights uniformly over lengths. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#discriminant) | Separation and coordinates for the dual. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#localization) | Gaussian localization. |
| dependency | [C345 v917](Yin_C_G0345_v917.md#gaussian) | Gaussian summation formula. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#tails) | Positivity and contraction. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#choice) | Mean bound at the chosen lengths. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#descent) | Grouping the indices after division. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#trace) | Trace pairing. |
| dependency | [C917 v146](Yin_C_G0917_v146.md#trace) | Multiplication on a single order. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#statement) | Consecutive probes. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#radii) | Lower bound for the geometric mean. |
| dependency | [C987 v3](Yin_C_G0987_v3.md#statement) | Entropy conventions. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#endpoints) | Endpoint count. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Selection of strict records. |
| dependency | [C1001 v3](Yin_C_G1001_v3.md#limits) | Comparison using squared roots. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#variance) | Residue expectation for the longer interval. |
| support | [C1001 v3](Yin_C_G1001_v3.md#test) | Earlier prediction test. |
| support | [C1001 v4](Yin_C_G1001_v4.md#limits) | Earlier lower bound test. |
| support | [R2876](../audits/reviews/Yin_R_G2876_v1.md#finding) | Ordered sums. |
| support | [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding) | Dual lattice and Gaussian estimates. |
| support | [R2887](../audits/reviews/Yin_R_G2887_v1.md#finding) | Consecutive readings. |
| support | [R2887](../audits/reviews/Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | Nonzero lift condition. |
| review | [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-lengths)
