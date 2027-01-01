---
author: Yin
---

# Sharp expansion at the least number of observations for a reciprocal polynomial

<a id="origin"></a>
## Can the contracting roots force more expansion?

On 1 January 2027 UTC I developed this candidate proof as a project deduction for Sheng Yin in [S92](../strategies/Yin_S_G0092.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
In the preceding strategy search I proposed using the inverse of the invariant form to attain the [exterior inequality of C1026 v1, (2)](Yin_C_G1026_v1.md#statement).
That inequality comes from restricting multiplication to the exterior and unit circle roots.
Here we extend the metric to the contracting directions with exactly the same operator norm.
The extension also determines the leading cost in the determinant for a fixed polynomial.
A separate argument uses the distribution of the powers of the original roots to bound the number of exterior roots when this norm is close to one.

<a id="statement"></a>
## Minimum expansion and the cost of approaching it

Use natural logarithms and probability arclength \(dm_{\mathbb T}\) in the [integral definition of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(Q(X)=a_Q\prod_i(X-x_i)\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(Q)=\int_{\mathbb T}\log|Q|\,dm_{\mathbb T}
     =\log|a_Q|+\sum_i\log\max(1,|x_i|).
\]
The sum counts multiplicity and includes zeros at the origin and on the unit circle.

Let \(P\) be a monic real reciprocal polynomial of degree \(d=2g\) with simple roots, no roots at \(1,-1\) and \(\mu=m(P)>0\).
Thus \(X^dP(1/X)=P(X)\).
Write \(\Omega\) for its roots, \(Z\) for the roots on the unit circle and \(\Omega_+,\Omega_-\) for those outside and inside the circle.
Put
\[
 F(X)=\prod_{x\in\Omega_+}(X-x)=\sum_{j=0}^k p_j X^j,\qquad
 p_k=1,\quad q=p_0,\quad a=|q|=e^\mu,\quad s=|Z|=2(g-k).
\]
Here \(1\le k\le g\) and \(F\) is real.
The arithmetic assertions assume in addition that \(P\in\mathbb Z[X]\) is irreducible over \(\mathbb Q\), as in [C1026 v1](Yin_C_G1026_v1.md#statement).

On \(V=\mathbb R[X]/(P)\) use the power basis in increasing order and let \(A\) be multiplication by \(X\).
Let \(\ell_0\) extract the last coefficient, put \(\ell_j=\ell_0A^j\), and let \(D\) have rows \(\ell_0,\ldots,\ell_{k-1}\).
We consider real symmetric positive definite forms satisfying
\[
 A^{\mathsf T}HA-H=\ell_k^{\mathsf T}\ell_k-\ell_0^{\mathsf T}\ell_0,
 \qquad B=H-D^{\mathsf T}D.                                         \tag{1}
\]
An integral form has integer entries in the power basis.
Write \(v_x\) for the coefficient column of \(P(X)/(X-x)\), and let \(b_x=B(v_x,v_{x^{-1}})\) using complex bilinear extension.
Use the [total singular expansion](Yin_C_G0926_v48.md#statement) \(E(H)=\sum_j\log\max(1,s_j(H))\), where \(s_j(H)\) are the singular values of \(A\) in \(H\).
Here \(E(H)=\log\|A\|_H\).

**Prescribed weights.**
Every solution has \(b_z=b_{\bar z}>0\) on \(Z\).
Given any such weights, define
\[
 L_0=\sum_{j=0}^k p_j^2,\qquad
 L=L_0+\sum_{z\in Z}\frac{|F(z)|^2}{b_z},\qquad
 R(L)=\frac{L+\sqrt{L^2-4a^2}}2 .
\]
Then
\[
 \boxed{\min_H E(H)=\tfrac12\log R(L)}                               \tag{2}
\]
over real solutions with these weights.
The minimum is attained by a unique form.
In particular the exterior inequality of C1026 v1 is sharp at every choice of weights.

**Free weights.**
Put \(R_*=R(L_0)\), \(E_*=\tfrac12\log R_*\).
The real infimum is \(E_*\), attained exactly when \(s=0\).
We have \(E_*\ge\mu\), with equality exactly when \(F=X^k+q\).
Under the arithmetic hypotheses, if \(s>0\) the integral infimum is also \(E_*\) and is unattained.
If \(s=0\) the integral feasible set is finite and can be empty.
Every integral solution in that case satisfies \(E(H)>E_*\).

**Determinant for fixed \(P\).**
On the real subspace whose complexification is spanned by the \(v_x\) for \(x\notin Z\), use the restrictions of \(A,D,\ell_j\) in (1).
Write \(H_*\) for the unique real minimizer there, with expansion \(E_*\).
Let
\[
 D_*=\left|\det\big(H_*(v_x,v_y)\big)_{x,y\notin Z}\right|,
 \qquad \Delta=|\operatorname{disc}P|,
 \qquad \varepsilon(H)=e^{2E(H)}+a^2 e^{-2E(H)}-L_0 .
\]
Use the [polynomial discriminant convention of Smy08, §9](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation).
Suppose \(s>0\) for the limit assertion.
For \(\varepsilon>0\) let \(M_{\mathbb R}(\varepsilon)\) be the infimum of \(\det H\) for solutions with \(\varepsilon(H)\le\varepsilon\), and let \(M_{\mathbb Z}(\varepsilon)\) be the corresponding minimum for integral solutions under the arithmetic hypotheses.
For each fixed \(P\),
\[
 \boxed{\lim_{\varepsilon\downarrow0}\varepsilon^s M_{\mathbb R}(\varepsilon)
     =\frac{D_*s^s}{\Delta}\prod_{z\in Z}|F(z)|^2 .}                 \tag{3}
\]
The same limit holds for \(M_{\mathbb Z}\) when \(k<2(g-k)\).
For all \(k<g\) the integral minimum exists and its scaled lower limit is at least the right side of (3).
All sums and products over \(Z\) count both roots of every inverse pair.

**Bounds as \(P\) varies.**
Under the arithmetic hypotheses,
\[
 \begin{aligned}
 s=0 &\quad\Longrightarrow\quad
 E_*\ge \frac{\mu}{2}+\log\frac{1+\sqrt5}{2},\\
 \#\{x^k:x\in\Omega\}=d &\quad\Longrightarrow\quad
 \frac{k}{d}\le C E_*
 \end{aligned}                                                       \tag{4}
\]
for an absolute constant \(C\).
The second hypothesis holds on the tail of every shrinking sequence of [strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records).

<a id="restriction"></a>
## The expansion on the exterior and neutral subspaces

We give the coordinate calculation of [C1026 v1](Yin_C_G1026_v1.md#orbit) in the real setting, including the restriction obtained by dropping \(Z\).
In the complexification,
\[
 Av_x=xv_x,\qquad \ell_j(v_x)=x^j,\qquad
 v_x(y)=\mathbf 1_{\{x=y\}}P'(x).
\]
The first two identities follow from \((X-x)v_x=P\) and the leading coefficient of \(v_x\).
The last identity shows that the columns form a basis.
For their matrix \(V_\Omega\) it also gives
\[
 |\det V_\Omega|^2=\Delta,                                          \tag{5}
\]
since the evaluation matrix has absolute determinant \(\sqrt\Delta\) and the product of the absolute derivatives is \(\Delta\).
A vector with coefficients \(u_x\) in the column basis is real exactly when \(u_{\bar x}=\overline{u_x}\).
Let \(V_+,V_-,V_0\) be the real subspaces given by the three root sets \(\Omega_+,\Omega_-,Z\).

Telescoping in (1) gives \(A^{\mathsf T}BA=B\), and the converse follows by adding \(D^{\mathsf T}D\).
Invariance forces \(B(v_x,v_y)=0\) unless \(xy=1\).
Thus the entries \(b_x=b_{x^{-1}}\) with \(b_{\bar x}=\overline{b_x}\) specify every real symmetric invariant form.
The quadratic form of \(B\) on \(V_0\) is \(\sum_{z\in Z}b_z|u_z|^2\).
The restrictions of \(H\) to \(V_+\) and \(V_-\) separately are fixed by \(D\).
Each is positive definite because the corresponding \(k\) columns of \(D\) in the root basis form an invertible Vandermonde matrix.

On the full space and on \(V_+\oplus V_-\), the rows \(\ell_k,\ell_0\) are independent since \(x^k\ne x^{-k}\) at an exterior root.
Their difference of squares has one positive and one negative direction.
In an orthonormal basis for the given form, the left side of (1) represents the product of the adjoint of the restricted operator and the operator itself, minus the identity.
The squared singular values different from one therefore consist of one above and one below one.
Their product is one by the determinant of \(A\) on the space in question.
In particular the total singular expansion is the logarithm of the operator norm on either space in its respective metric.

For \(u\in U=V_+\oplus V_0\), use \(Du\) and the coefficients \(u_z\) as independent real coordinates, with the conjugation condition above.
The exterior Vandermonde matrix recovers the other coefficients after subtracting the neutral contribution to \(Du\).
Writing \(p=(p_0,\ldots,p_{k-1})^{\mathsf T}\), we have
\[
 H(u,u)=\|Du\|^2+\sum_{z\in Z}b_z|u_z|^2,\qquad
 \ell_k(u)=-p^{\mathsf T}Du+\sum_{z\in Z}F(z)u_z .                    \tag{6}
\]
Setting \(Du=0\) proves positivity of each neutral weight.
The squared dual norms of \(\ell_k,\ell_0\) in (6) are \(L-1,1\).
Indeed each conjugate pair contributes \(2\Re(F(z)u_z)\) to the row and \(2b_z|u_z|^2\) to the form.

As in [the exterior restriction of C1026 v1](Yin_C_G1026_v1.md#exterior), (1) on \(U\) gives at most one squared singular value above one and at most one below one.
The product of all squared singular values is \(a^2>1\).
Denote the largest by \(R_U\) and the one below one by \(S_U\), taking \(S_U=1\) if absent.
The determinant and the trace of the change of form give
\[
 R_US_U=a^2,\qquad R_U+S_U-2=(L-1)-1 .
\]
This convention works also for \(\dim U=1\).
Hence \(R_U=R(L)\ge a^2\), and the full squared norm \(R_H=e^{2E(H)}\) is at least \(R(L)\).
Since \(t+a^2/t\) increases strictly on \(t\ge a^2\), this proves
\[
 \varepsilon(H)\ge \sum_{z\in Z}|F(z)|^2/b_z .                     \tag{7}
\]
Subtracting \(1+a^2\) from \(R_H+a^2/R_H\ge L\) gives exactly (2) of C1026 v1.
Dropping all neutral coordinates gives the lower bound \(E_*\) on \(V_+\oplus V_-\) with the original restricted rows.

<a id="moments"></a>
## Constructing the inverse of the invariant form

Set \(R=R(L)\), \(c=R-a^2/R>0\), and \(f=(p_0,\ldots,p_k)^{\mathsf T}\).
For indices \(0\le i,j\le k\) define the real symmetric Toeplitz matrices
\[
 T_{ij}=\int_{\mathbb T}\frac{z^{j-i}}{|F(z)|^2}\,dm_{\mathbb T}(z),
 \qquad
 M=cT-\frac Rq(e_0e_k^{\mathsf T}+e_ke_0^{\mathsf T}),              \tag{8}
\]
where the \(e_j\) are coordinate columns starting at index zero.
The integral is real by conjugation.
Its quadratic form integrates the squared modulus of a polynomial against a strictly positive density, so \(T>0\).
The leading \(k\)-by-\(k\) block \(N\) of \(M\) is consequently positive definite.

All zeros of \(F\) have modulus greater than one, so \(1/F\) has an absolutely convergent Taylor series on the closed disk.
The \(i\)-th entry of \(Tf\) is the mean of \(z^{-i}/F(1/z)\).
Taking constant terms gives
\[
 Tf=e_0/q,\qquad Mf=-\frac qR e_0-Re_k,\qquad
 f^{\mathsf T}Mf=-L .                                               \tag{9}
\]
For \(F^*(X)=X^kF(1/X)\), let \(f^*\) denote its coefficient column.
The entries of \(Tf^*\) are the means of \(z^{k-i}/F(z)\), giving \(Tf^*=e_k/q\).
The last entry of \(qf-f^*\) vanishes and its first is \(q^2-1\).
Applying the first \(k\) rows of \(cT\) to that column gives \(c e_0\) in dimension \(k\).
In particular
\[
 (N^{-1})_{00}=(q^2-1)/c .                                         \tag{10}
\]

We now solve for \(t_x=t_{x^{-1}}\) with \(t_z=1/b_z\) on \(Z\) and
\[
 M_{ij}=-\delta_{ij}-\sum_{x\in\Omega}t_x x^{i-j}.                    \tag{11}
\]
For each exterior \(x\) the matrix with entries \(x^{i-j}+x^{j-i}\) has zero quadratic value at \(f\), since that value is \(2F(x)F(1/x)\).
These \(k\) matrices are independent over \(\mathbb C\).
In their first columns the entries of orders \(0,\ldots,k-1\) are \(2\) followed by the monic polynomials of degrees \(1,\ldots,k-1\) in \(x+1/x\) given by \(x^j+x^{-j}\).
Indeed \(C_j=x^j+x^{-j}\) satisfies \(C_0=2\), \(C_1=x+1/x\) and \(C_{j+1}=C_1 C_j-C_{j-1}\) for \(j\ge1\).
The traces are distinct because equality of two traces identifies the same inverse pair.
The resulting evaluation matrix is invertible.
Symmetric Toeplitz matrices of size \(k+1\) have dimension \(k+1\), and the functional \(S\mapsto f^{\mathsf T}Sf\) is nonzero on the identity.
Thus the \(k\) matrices span its kernel.
By (9) the matrix \(-M-I\) has quadratic value \(L-L_0\) at \(f\), exactly the contribution of the prescribed neutral terms.
This proves existence and uniqueness in (11).
Conjugating the system gives \(t_{\bar x}=\overline{t_x}\).

If some exterior \(t_x\) vanished, the remaining exterior roots with nonzero weight would be a conjugation invariant set of size less than \(k\).
Let \(Q\) be the monic polynomial with precisely those roots, allowing \(Q=1\).
On its real coefficient column of length \(k\), padded by zeros, (11) gives the quadratic value of \(N+I\) as
\[
 -\sum_{x\in\Omega}t_x Q(x)Q(1/x)=-\sum_{z\in Z}|Q(z)|^2/b_z\le0 .
\]
This contradicts \(N>0\).
Hence all entries \(b_x=1/t_x\) are defined.

<a id="attainment"></a>
## Positivity and the full operator norm

Take \(B\) to be the invariant form with these entries.
It is nonsingular and has \(k\) negative directions.
In fact the neutral part is positive, a real inverse pair contributes \(2b_x u_x u_{1/x}\), and a nonreal exterior pair with its inverses contributes \(4\Re(b_x u_x u_{1/x})\).
In the last expression we can take \(b_x u_x\) and \(u_{1/x}\) as independent complex coordinates.
The real and imaginary parts give two real product forms of opposite signs, each with one positive and one negative direction.

Inverting each inverse-pair block yields
\[
 \ell_i B^{-1}\ell_j^{\mathsf T}
 =\sum_{x\in\Omega}t_x x^{i-j}=-M_{ij}-\delta_{ij}
 \quad(0\le i,j\le k).
\]
Write \(M=\left(\begin{smallmatrix}N&m\\m^{\mathsf T}&M_{kk}\end{smallmatrix}\right)\).
The symmetric block matrix
\[
 \begin{pmatrix} B&D^{\mathsf T}\\D&-I\end{pmatrix}
\]
is congruent to \(B\oplus N\) by completing the square in the first variable, since \(-I-DB^{-1}D^{\mathsf T}=N\).
Completing the square in the second variable gives \(H\oplus(-I)\), with \(H=B+D^{\mathsf T}D\).
The first decomposition has exactly \(k\) negative directions and zero kernel.
The second therefore proves \(H>0\).

Direct multiplication using \(DB^{-1}D^{\mathsf T}=-I-N\) gives
\[
 \begin{aligned}
 H^{-1}&=B^{-1}+B^{-1}D^{\mathsf T}N^{-1}DB^{-1},\\
 DH^{-1}D^{\mathsf T}&=-I-N+(I+N)N^{-1}(I+N)=I+N^{-1},\\
 \ell_k H^{-1}\ell_k^{\mathsf T}&=-1-M_{kk}+m^{\mathsf T}N^{-1}m .
 \end{aligned}                                                       \tag{12}
\]
By (9), \(m=-Np-(q/R)e_0\) and \(M_{kk}-p^{\mathsf T}Np-2q^2/R=-L\).
Thus \(m^{\mathsf T}N^{-1}m-M_{kk}=L+(q^2/R^2)(N^{-1})_{00}\).
Taking the trace of (1) after multiplication by \(H^{-1}\) and using (10) gives
\[
 \begin{aligned}
 R_H+R_H^{-1}-2
 &=\ell_kH^{-1}\ell_k^{\mathsf T}-\ell_0H^{-1}\ell_0^{\mathsf T}\\
 &=L-2-(1-q^2/R^2)(N^{-1})_{00}\\
 &=L-2-\frac{q^2-1}{R}=R+R^{-1}-2 .
 \end{aligned}                                                       \tag{13}
\]
Since \(R_H,R>1\), this gives \(R_H=R\).
The calculation also applies on \(V_+\oplus V_-\) alone, using the original columns there and omitting the neutral terms throughout.

<a id="unique"></a>
## The maximizing direction determines every exterior pairing

For fixed neutral weights the form on \(U\) is fixed by (6).
Its largest squared singular value \(R\) is simple because (1) on \(U\) has at most one positive direction.
Fix a nonzero real maximizing vector \(w=\sum u_xv_x\) there.
Then \(\ell_k(w)\ne0\) since
\[
 \ell_k(w)^2-\ell_0(w)^2=(R-1)H(w,w)>0 .
\]
If the full norm attains (2), \(w\) also maximizes the full quotient.
The eigenvector equation obtained from (1) gives
\[
 (R-1)H(w,v_y)=\ell_k(w)y^k-\ell_0(w)\qquad(y\in\Omega).
\]
Subtract the contribution of \(D^{\mathsf T}D\) on the left by forming
\[
 J(X)=\ell_k(w)X^k-\ell_0(w)
       -(R-1)\sum_{j=0}^{k-1}\ell_j(w)X^j .
\]
Thus \(J(y)=(R-1)B(w,v_y)\).
For \(y\in\Omega_+\) this vanishes, since \(w\) has no interior coordinate.
It follows that \(J=\ell_k(w)F\).
At \(y=1/x\) for each exterior \(x\) we obtain
\[
 (R-1)b_x u_x=\ell_k(w)F(1/x)\ne0 .                                 \tag{14}
\]
Every exterior coordinate of \(w\) is nonzero and the equation determines all remaining entries of \(B\).
This gives uniqueness also for the restricted problem on \(V_+\oplus V_-\).

Since \(L_0\ge1+a^2\), we have \(R_*\ge a^2\), with equality precisely when all \(p_1,\ldots,p_{k-1}\) vanish.
For \(s>0\) each finite weight adds a strictly positive term to \(L\).
Taking all neutral weights to infinity in (2) proves the real infimum and its nonattainment.
When \(s=0\) the construction already attains \(E_*\).

<a id="compact"></a>
## Limits of the forms and their determinants

For any solution write \(H_o\) for its restriction to \(V_+\oplus V_-\).
The restrictions to the two summands separately are fixed, so the inequality
\[
 |H_o(u,v)|^2\le H_o(u,u)H_o(v,v)\qquad(u\in V_+,\ v\in V_-)
\]
bounds all entries in a fixed real basis.
Suppose \(H_o\) converges along a subsequence and \(E(H)\) stays bounded.
The limit \(H'\) is positive semidefinite and satisfies \(H'(Au,Au)\le C H'(u,u)\) for some finite \(C\).
Its kernel is \(A\)-invariant.
If nonzero, its complexification contains an eigenvector \(v_x\) with \(x\notin Z\).
Yet
\[
 H'(v_x,v_{\bar x})=\sum_{j=0}^{k-1}|x|^{2j}>0
\]
because \(B\) vanishes on each of \(V_+\) and \(V_-\) separately.
Hence the limit is positive definite.

Along any sequence with \(\varepsilon(H)\to0\), strict increase of \(t+a^2/t\) for \(t\ge a^2\) gives \(E(H)\to E_*\).
On the restriction we have \(E_*\le\log\|A|_{V_+\oplus V_-}\|_{H_o}\le E(H)\).
Continuity of the norm at a positive definite limit and uniqueness from (14) force every such limit to be \(H_*\).
Boundedness then gives \(H_o\to H_*\) along the whole sequence.

Suppose \(s>0\).
By (7) each \(b_z\to+\infty\).
In the column basis of (5), divide each neutral column \(v_z\) by \(\sqrt{b_z}\) and make the corresponding change in the rows of the form.
The cross terms between the two spaces come only from \(D^{\mathsf T}D\) and tend to zero.
Within the neutral block its contribution also tends to zero, leaving the permutation matrix of inversion.
That matrix represents a positive form on the real subspace, where its value is the sum of the squared moduli of the coordinates.
Its absolute determinant is one.
Thus (5) gives
\[
 \det H=(1+o_P(1))\frac{D_*}{\Delta}\prod_{z\in Z}b_z
                    \qquad(\varepsilon(H)\to0).                    \tag{15}
\]
For \(\varepsilon(H)\le\varepsilon\), (7) and the arithmetic and geometric means give
\[
 \prod_{z\in Z}b_z\ge
       (s/\varepsilon)^s\prod_{z\in Z}|F(z)|^2 .                     \tag{16}
\]
These estimates apply to every feasible sequence as \(\varepsilon\downarrow0\), hence give the lower limit for both infima.
For the real upper limit take \(b_z=s|F(z)|^2/\varepsilon\) and use the exact minimizer (2).
It has \(\varepsilon(H)=\varepsilon\) and equality in (16).
This proves (3).

<a id="integral"></a>
## Approximating the optimum on the original order

Assume now that \(P\) is integral and irreducible and \(s>0\).
Evaluation at a root \(\alpha\) identifies \(\mathbb Z[X]/(P)\) with \(\mathbb Z[\alpha]\) in their power bases.
For arbitrary target entries \(b_x^{\,0}\) of an invariant form, [C1026 v1, (8)](Yin_C_G1026_v1.md#rounding) gives a single integral invariant form for \(0<\rho<1\) satisfying
\[
 |b_x-b_x^{\,0}|\le C_P\rho\quad(x\notin Z),\qquad
 |b_z-b_z^{\,0}|\le C_P\rho^{-k/(g-k)}\quad(z\in Z).                 \tag{17}
\]
The condition \(k<g\) supplies the neutral places used there.
The [unit theorem input of Con26 U002, Theorem 1.1 and §3, pp. 1, 3–7](../audits/literature/Con26/Yin_U002.md#con26-u002) concerns the actual order \(\mathbb Z[\alpha+\alpha^{-1}]\) and counts each complex place with weight two.
We use (17) with its dependence on \(P\) and its uniformity in the target entries.
Since \(D\) is integral, adding \(D^{\mathsf T}D\) preserves integrality.

First take the entries of \(H_*-(D^{\mathsf T}D)|_{V_+\oplus V_-}\) on the exterior and interior pairs and prescribe \(b_z^{\,0}=\rho^{-1-k/(g-k)}\).
As \(\rho\downarrow0\), the forms after the scaling in (15) tend to the direct sum of \(H_*\) and the positive neutral form there.
The scaling commutes with \(A\), whose restriction to the limiting neutral summand is an isometry.
Thus the approximations are positive definite for small \(\rho\) and have expansion tending to \(E_*\).
This proves the integral infimum for every \(k<g\).
For each \(\varepsilon>0\) the feasible integral determinants form a nonempty set of positive integers, so the minimum exists.

We next justify the accuracy in expansion needed to attain (3).
Use as variables \(b\) the independent real coordinates of \(b_x\) off the circle, taking real and imaginary parts at nonreal places, and \(u\) the entries \(u_z=1/b_z\) on neutral pairs.
Denote by \(b_*\) the entries of the invariant part of \(H_*\).
In a neighborhood of \((b_*,0)\) the function \(\varepsilon(H)\) for positive \(u\) extends to a smooth real function \(\Phi(b,u)\).
Indeed define \(M\) by (11) with \(t_x=1/b_x\) off the circle and \(t_z=u_z\).
All the entries inverted off the circle are nonzero at \(b_*\) by (14).
The leading block \(N\) is positive definite at \((b_*,0)\) by the construction with the neutral terms omitted.
It stays positive definite nearby, so for positive \(u\) the block argument before (12) again gives \(H>0\).
Equations (12) and the first line of (13) give
\[
 R_H+R_H^{-1}
   =-M_{kk}+m^{\mathsf T}N^{-1}m-(N^{-1})_{00}.
\]
This expression is smooth even at \(u=0\), where its value at \(b_*\) is \(R_*+R_*^{-1}>2\).
Solving for the larger root and substituting in \(\varepsilon(H)\) proves the asserted extension, with bounded first and second derivatives in a smaller neighborhood.

Fix \(0<\kappa<1\) and choose
\[
 b_z^{\,0}=\frac{s|F(z)|^2}{(1-\kappa)\varepsilon}\quad(z\in Z).
\]
For the remaining targets \(b^{\,0}\) take the entries of the exact minimizer at these neutral weights.
Write \(u_z^{\,0}=1/b_z^{\,0}\).
This minimizer has \(\Phi(b^{\,0},u^{\,0})=(1-\kappa)\varepsilon\) and \(b^{\,0}\to b_*\) by the convergence of restrictions.
For fixed \(u^{\,0}\) it minimizes \(\Phi\) in the open set of positive definite forms parametrized by \(b\).
All first derivatives in \(b\) therefore vanish there.

If \(k<2(g-k)\), choose \(1/2<t<(g-k)/k\) and take \(\rho=\varepsilon^t\) in (17).
The neutral errors are \(O_P(\varepsilon^{-tk/(g-k)})=o_P(\varepsilon^{-1})\).
For fixed \(\kappa\) this ensures positivity of the weights, \(b_z/b_z^{\,0}\to1\) and \(\|u-u^{\,0}\|=o_{P,\kappa}(\varepsilon)\).
First vary \(b\) at fixed \(u^{\,0}\), then vary \(u\) at the rounded \(b\).
The derivative bounds give
\[
 \Phi(b,u)=(1-\kappa)\varepsilon+
             O_P(\rho^2)+o_{P,\kappa}(\varepsilon)\le\varepsilon
\]
for sufficiently small \(\varepsilon\), because \(2t>1\).
By (15) the scaled upper limit for the integral minimum is at most the right side of (3) times \((1-\kappa)^{-s}\).
Sending \(\kappa\downarrow0\) proves the integral limit in the stated range.

<a id="galois"></a>
## The integral obstruction without neutral roots

Assume the arithmetic hypotheses and \(s=0\).
The boundedness argument for \(H_o\) now bounds every entry of \(H\) in the power basis, independently of its expansion.
This proves finiteness of the integral feasible set.

Suppose an integral form attains \(E_*\).
Then \(H^{-1}A^{\mathsf T}HA\) has rational entries and eigenvalues \(R_*,R_*^{-1}\) and \(d-2\) copies of one.
In particular \(R_*+R_*^{-1}\) is rational.
Work in the splitting field over \(\mathbb Q\) of \(P\) and the quadratic with these two eigenvalues as roots.
We use the fixed field and orbit statements of [Mil22, Kea Books edition, Theorem 3.10 and Remark 3.14, pp. 44–46](../audits/literature/Mil22/readme.md#finite-splitting-field) at their inspected statement scope.
The polynomials are in characteristic zero and \(P\) is irreducible, so the Galois group acts transitively on \(\Omega\) and its fixed field is \(\mathbb Q\).
The source proofs were not audited in that inspection.
For the two facts used here, any embedding of an intermediate field into \(\mathbb C\) fixing \(\mathbb Q\) extends to the splitting field by successively sending each new generator to a root of its transformed minimal polynomial.
The resulting embedding permutes the roots of the defining polynomials, hence maps the splitting field onto itself.
This extends the map taking one root of \(P\) to any other and shows that a fixed element has only one conjugate, hence is rational by separability.

The simple eigenline for \(R_*\) has a generator over the splitting field by solving the linear equations there.
By (14) with \(U=V_+\) its support in the basis \(v_x\) is exactly \(\Omega_+\).
An automorphism \(\sigma\) sends \(v_x\) to \(v_{\sigma x}\) and sends the eigenline to one of the two simple eigenlines for \(R_*,R_*^{-1}\).
Thus \(\Omega_+\) has at most two images.
Their union is all of \(\Omega\) by transitivity.
Since \(d=2k\), there must be two disjoint images, namely \(\Omega_+\) and \(\Omega_-\).

Let \(G(X)=\prod_{y\in\Omega_-}(X-y)=F^*(X)/q\).
The automorphisms preserve or exchange \(F,G\) and some exchange them.
Their coefficients are algebraic integers as sums of products of roots of the monic integral \(P\).
The difference \(q-1/q\) of constant coefficients is real, nonzero and changes sign under the exchange.
Its square is a positive rational integer and cannot be a rational square, since \(q-1/q\) is moved by the exchange.
Write \(q-1/q=h\sqrt{D_0}\) with \(h\) a nonzero integer and \(D_0>1\) squarefree.
Every coefficient of \(F-G\) divided by \(\sqrt{D_0}\) is rational, as both numerator and denominator transform by the same sign.
If \(r\sqrt{D_0}\) is a coefficient of \(F-G\) with \(r\in\mathbb Q\), its square \(r^2D_0\) is a rational algebraic integer.
Squarefreeness gives \(r\in\mathbb Z\).
Hence \(F-G=\sqrt{D_0}\,J_0\) with \(J_0\in\mathbb Z[X]\).

Put \(W=\prod_{x\in\Omega_+,\,y\in\Omega_-}(x-y)\).
Under the exchange \(W\) is multiplied by \((-1)^{k^2}\), so \(W^2\in\mathbb Q\).
Since \(G(x)=-\sqrt{D_0}\,J_0(x)\) for \(x\in\Omega_+\), we obtain
\[
  W^2/D_0^k=\left(\prod_{x\in\Omega_+}J_0(x)\right)^2
            \in\mathbb Z\setminus\{0\}.
\]
Indeed the right side is an algebraic integer and the two root sets are disjoint.
It follows that \(|W|^2\ge D_0^k\).

In the positive Hermitian Gram matrix \(\overline{V_\Omega}^{\mathsf T} H V_\Omega\) the diagonal blocks for \(\Omega_+\) and \(\Omega_-\) are the Gram matrices of the two Vandermonde matrices from \(D\).
Their determinants are the squared absolute values of the respective Vandermonde determinants.
The determinant of the full Gram matrix is at most the product of those two determinants.
To see this, eliminate the first positive block, which subtracts a positive semidefinite matrix from the second.
Conjugation by the inverse square root of the second block then gives a positive matrix with eigenvalues at most one.
The product of the original two block determinants is \(\Delta/|W|^2\) by the full Vandermonde product.
Equation (5) now yields
\[
  1\le\det H\le |W|^{-2}\le D_0^{-k}<1,
\]
a contradiction.

<a id="middle"></a>
## The middle coefficient when all roots lie off the circle

Still assuming \(s=0\) and the arithmetic hypotheses, on \(\mathbb T\) we have
\[
 z^{-k}P(z)=z^{-k}F(z)F^*(z)/q=|F(z)|^2/q .
\]
This function has a constant strict sign.
Averaging its values at \(\zeta z\) over all \(\zeta^k=1\) retains just \(z^k+z^{-k}+P_k\), where \(P_k\) is the middle coefficient.
The average has the same strict sign for every \(z\), so \(|P_k|>2\).
Integrality gives \(|P_k|\ge3\).
Integrating the original identity gives \(L_0=a|P_k|\).
Thus \(R_*/a+a/R_*\ge3\) and \(R_*/a>1\), which proves the first inequality of (4).

<a id="scale"></a>
## From the coefficients of the exterior factor to a cluster of powers

Assume the arithmetic hypotheses and distinct \(k\)-th powers of all roots.
Let \(\sigma=q/a\in\{1,-1\}\) and \(Q(X)=F(X)-(X^k+\sigma)\).
Its Euclidean coefficient norm \(\delta\) satisfies
\[
 \delta^2=(a-1)^2+\sum_{j=1}^{k-1}p_j^2
          =L_0-2a=4a\sinh^2(E_*-\mu/2).                             \tag{18}
\]
In particular \(\delta\ge a-1\ge\mu\) and \(\delta\ll E_*\) for \(E_*\le1\), since \(\mu\le E_*\).
For \(E_*>1\) or \(\delta\ge1/512\) the desired bound follows from \(k/d\le1/2\) and these estimates.
We can therefore suppose \(E_*\le1\) and \(0<r=8\delta<1/64\).

For each root \(\zeta\) of \(X^k+\sigma\) take the disk \(|z-\zeta|<r/k\).
When \(k\ge2\) the separation of the centers is at least \(2\sin(\pi/k)\ge4/k\), so the disks are disjoint.
For \(k=1\) there is one disk.
On each boundary write \(z=\zeta(1+w)\), with \(|w|=r/k\).
The binomial expansion gives
\[
 |z^k+\sigma|\ge r-\sum_{\ell=2}^k\binom{k}{\ell}(r/k)^\ell
                    \ge r-(e^r-1-r)\ge r/2 .
\]
Let \(Q(X)=\sum_{j=0}^{k-1}Q_jX^j\) and \(U_\zeta=\sup_{|z-\zeta|\le r/k}|Q(z)|\).
For \(0\le\ell<k\), the \(\ell\)-th Taylor coefficient at \(\zeta\) is \(\sum_{j=\ell}^{k-1}\binom{j}{\ell}Q_j\zeta^{j-\ell}\).
The mean of \(\zeta^{j-j'}\) over the centers is zero for distinct \(0\le j,j'<k\).
Hence the triangle inequality for the Euclidean norm over the centers yields
\[
 \left(\frac1k\sum_\zeta U_\zeta^2\right)^{1/2}
 \le\sum_{\ell=0}^{k-1}(r/k)^\ell
       \left(\sum_{j=\ell}^{k-1}\binom{j}{\ell}^{\!2} |Q_j|^2\right)^{1/2}
 \le e^r\delta .                                                     \tag{19}
\]
The last step uses \(\binom{j}{\ell}\le k^\ell/\ell!\).
The fraction of centers with \(U_\zeta\ge r/2\) is at most \(4e^{2r}\delta^2/r^2=e^{2r}/16<1/2\).
On every other disk the two polynomials \(X^k+\sigma\) and \(Q\) are holomorphic past the boundary and the latter is strictly smaller in modulus on it.
By [Sha23, Princeton notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk), \(F\) has exactly one root there, counting multiplicity.
The inspected proof uses the argument principle at its stated scope.
We obtain at least \(k/2\) distinct exterior roots \(x\) with
\[
 |x^k+\sigma|\le e^r-1\le2r .
\]

<a id="energy"></a>
## Counting the cluster with the discriminant of the powered polynomial

Put \(w(x)=x/\max(1,|x|)^2\) and \(y_x=-\sigma w(x)^k\).
We have \(|y_x|\le1\) for all \(x\in\Omega\).
For each of the selected exterior roots, \(w(x)=1/\bar x\), so \(|1-y_x|=|x^k+\sigma|/|x|^k\le2r\).
Take \(M=\lfloor1/(8r)\rfloor\) and use
\[
 K_M(y)=1+2\Re\sum_{j=1}^{M-1}(1-j/M)y^j .
\]
On the unit circle this is the [Fejér kernel of DTU17, arXiv v3, §2.1, p. 15](../audits/literature/DTU17/readme.md#edition) with index \(M-1\), as seen by expanding \(M^{-1}|\sum_{j=0}^{M-1}y^j|^2\).
For \(|y|<1\) the same nonnegativity follows by averaging the boundary expression against \((1-|y|^2)/|z-y|^2\) in \(dm_{\mathbb T}(z)\).
Indeed expansion of the two geometric series in the denominator gives the mean of \(z^j\) against this weight as \(y^j\) for \(j\ge0\).
On the selected roots \(|1-y_x^j|\le 2jr\le1/4\) for \(1\le j<M\).
Thus \(K_M(y_x)\ge 1+3(M-1)/4\ge M/2\).

Since \(P\) is irreducible of positive measure, any root is nonzero, has degree \(d\ge2\) and is nontorsion.
Use [Vou96, arXiv v1, §1, Corollary 2, p. 4](../audits/literature/Vou96/Yin_U001.md#height) at the inspected statement scope, with total logarithmic measure \(d h(\alpha)=\mu\).
The source proof and its numerical verification were not audited there.
We obtain
\[
 \delta\ge\mu>2/\log^3(3d).
\]
In particular \(M\le d\) for all sufficiently large \(d\).
For the remaining bounded degrees the same lower bound and \(E_*\ge\mu\) give the second assertion of (4) after increasing the absolute constant.

Take \(\rho=1-1/d\) and \(S_j=\sum_{x\in\Omega} w(x)^{kj}\).
By [C1006 v10, (6)](Yin_C_G1006_v10.md#statement) and [its discriminant calculation](Yin_C_G1006_v10.md#energy) applied to the monic integral \(P\) at exponent \(k\) with the assumed distinct powers,
\[
 \sum_{j\ge1}\frac{\rho^j}{j}|S_j|^2
 \le 2(d-1)k\mu+d\log d+\frac{d(d-1)}2\log(1/\rho)
 \ll dk\mu+d\log d .                                                \tag{20}
\]
Here \(\log(1/\rho)\le1/(d-1)\).
The inequality uses the measure of the original polynomial and the discriminant of the full list of powers.
Since \(M\le d\), we have \(\sum_{j=1}^{M-1}j\rho^{-j}\ll M^2\).
Using \(\sum_x y_x^j=(-\sigma)^j S_j\), the lower estimate on the cluster and Cauchy–Schwarz give
\[
 kM/4\le\sum_x K_M(y_x)\le d+2\sum_{j=1}^{M-1}|S_j|
                    \le d+C_1 M\sqrt{dk\mu+d\log d}.
\]
As \(1/M\le16r\), this implies
\[
 k\le C_2 d\delta+C_3\sqrt{dk\mu}+C_3\sqrt{d\log d}
\]
for absolute constants.
The middle term is at most \(k/2+C_3^2 d\mu/2\).
The last term is \(O(d\delta)\) by the lower bound \(2/\log^3(3d)\).
This proves \(k/d\ll\delta\ll E_*\), completing (4).

<a id="single"></a>
## Checks with one exterior root

For \(k=1\) the exterior root \(\lambda\) is real, \(F=X-\lambda\), \(a=|\lambda|\) and \(R_*=a^2\).
In the restricted problem \(c=a^2-1\) and (10) gives \(N=1\).
Equation (11) then gives \(t_\lambda=-1\), hence \(b_\lambda=-1\).
The observed row \(\ell_0\) takes the value one on both columns.
The matrix of \(H_*\) in those two columns is therefore the identity, so \(D_*=1\).
For \(s>0\), (7) gives \(E(H)>\mu\) for each actual form.
Under the arithmetic hypotheses the condition \(1<2(g-1)\) for the integral assertion of (3) then holds automatically.

Write \(c_0=\cosh\mu\) and use the parameter \(\eta=\sinh^2 E-\sinh^2\mu\) of [C1026 v1, (5)](Yin_C_G1026_v1.md#statement).
For \(t=e^{2E}\), the two increasing parameters on \(t\ge a^2\) are
\[
 \varepsilon=t+a^2/t-1-a^2,\qquad
 4\eta=t+1/t-a^2-a^{-2}.
\]
Their derivatives at \(t=a^2\) give \(\varepsilon/\eta\to 4a^2/(a^2+1)=2a/c_0\).
Moreover \(|F(z)|^2=2a(c_0-\operatorname{sgn}(\lambda)\Re z)\).
Thus (3) with the cutoff expressed in \(\eta\) gives the constant
\[
 \frac{(s c_0)^s}{\Delta}
     \prod_{z\in Z}\big(c_0-\operatorname{sgn}(\lambda)\Re z\big).
\]
For \(\lambda>1\) and \(s>0\) in the arithmetic setting this is the [Salem case](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) of [C1026 v1](Yin_C_G1026_v1.md#upper).
For \(\lambda<-1\) the formula agrees with the substitution \(P(-X)\) there.

For \(P=X^2-3X+1\) we have \(s=0\) and \(\Delta=5\).
The real optimum has determinant \(1/5\) by (5) and the two-column calculation above.
In the power basis invariance gives \(B=\left(\begin{smallmatrix}2h&3h\\3h&2h\end{smallmatrix}\right)\), as in the [quadratic example of C1026 v1](Yin_C_G1026_v1.md#rounding).
Here \(b_\lambda=-5h\), so the real optimum occurs at \(h=1/5\).
Integrality requires \(h\in\mathbb Z\), whereas \(\det H=2h-5h^2>0\) requires \(0<h<2/5\).
This also tests the possibility of an empty integral feasible set.

<a id="limits"></a>
## Consequences for a sequence of strict records

The [reduction in C933 v35](Yin_C_G0933_v35.md#records) gives monic irreducible reciprocal strict records with measure tending to zero if the unrestricted gap fails.
On a tail all positive powers preserve degree, so (4) applies even though \(k\) varies.
A family of solutions with \(E(H)=O(\mu)\) would require \(k=O(d\mu)\) and thus \(k<2(g-k)\) eventually.
Such a family has yet to be constructed on these inputs.
Even when this last inequality holds, the determinant limit takes \(\varepsilon\) to zero for each fixed polynomial.
The approximation constant in (17), the limiting form, the neighborhood for the derivative estimates and the threshold for a given relative error can all depend on \(P\).
The argument supplies no simultaneous uniform upper bound for determinant and expansion on the same integral forms along a shrinking sequence.

## Assessment history

### Decision sharp-expansion-on-the-original-order

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:05 |
| status | proved |
| reason | I accept (1) through (4) and the limiting qualifications after R3280 and R3281. The constructed invariant part makes the lower bound on the expanding and neutral subspaces exact and the maximizing direction fixes every remaining inverse pair. With neutral roots the integral infimum is the same under the arithmetic hypotheses. Equality in the determinant limit for integer forms uses k strictly smaller than twice the number of neutral pairs. The lower limit remains valid in the other indicated cases. The absence of neutral roots gives a uniform obstruction already over the reals for the arithmetic inputs. The estimate for the exterior fraction keeps the distinct power assumption. All determinant limits concern a fixed polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1026 v2](#statement) | Unique real optimizer at fixed weights, free weight infima, determinant cost and uniform restrictions on small expansion. |
| argument | [Exterior restriction](#restriction) | Lower bound using the expanding and neutral spaces. |
| argument | [Invariant inverse](#moments) | Toeplitz entries in the inverse of the invariant form. |
| argument | [Exact attainment](#attainment) | Positivity and evaluation of the two singular values. |
| argument | [Uniqueness](#unique) | Support of a maximizing vector determines all exterior pairings. |
| argument | [Fixed polynomial](#compact) | Compactness of the off-circle part and the determinant limit. |
| argument | [Simultaneous approximation](#integral) | Integral approximants and the restriction on the number of exterior roots. |
| argument | [No neutral roots](#galois) | Arithmetic obstruction from the maximizing line and its field conjugates. |
| argument | [Centered coefficient](#middle) | Uniform lower bound when there are no roots on the circle. |
| argument | [Angles and coefficients](#scale) | From the exterior coefficient norm to a cluster of powers. |
| argument | [Counting](#energy) | Angular estimate using the actual powered polynomial. |
| argument | [Salem control](#single) | Consistency of the slack variable and determinant in the case of one exterior root. |
| argument | [Scope](#limits) | Dependence on the trace order and the unresolved simultaneous estimate. |
| dependency | [C1026 v1](Yin_C_G1026_v1.md#statement) | Original form change and existence. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure in terms of roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [C926 v48](Yin_C_G0926_v48.md#statement) | Expansion compared with the measure. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Absolute polynomial discriminant. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Preservation of power degrees. |
| dependency | [C1026 v1](Yin_C_G1026_v1.md#orbit) | Invariance and rank of the change in the metric. |
| dependency | [C1026 v1](Yin_C_G1026_v1.md#exterior) | Exterior root inequality. |
| dependency | [C1026 v1](Yin_C_G1026_v1.md#rounding) | Approximation with units in the trace order. |
| dependency | [../audits/literature/Con26/Yin_U002.md](../audits/literature/Con26/Yin_U002.md#con26-u002) | Unit theorem for orders. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Transitivity in the splitting field. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Rouché on the indicated disks. |
| dependency | [../audits/literature/DTU17/readme.md](../audits/literature/DTU17/readme.md#edition) | Fejér kernel. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Voutier at the recorded statement scope. |
| dependency | [C1006 v10](Yin_C_G1006_v10.md#statement) | Degree and measure inputs for the angular estimate. |
| dependency | [C1006 v10](Yin_C_G1006_v10.md#energy) | Fourier energy for the powers. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem convention. |
| dependency | [C1026 v1](Yin_C_G1026_v1.md#upper) | Fixed Salem polynomial determinant comparison. |
| review | [R3280](../audits/reviews/Yin_R_G3280_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3281](../audits/reviews/Yin_R_G3281_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sharp-expansion-on-the-original-order)
