---
author: Yin
---

# Positive integral forms with a prescribed change of rank two under multiplication by a unit

<a id="origin"></a>
## Concentrating the expansion in one singular value

On 1 January 2027 UTC I proposed this construction as a strategy delegate for Sheng Yin and developed the following candidate proof as a project deduction for [S92](../strategies/Yin_S_G0092.md#mechanism).
The assignment falls under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [reduction to strict records in C933 v35](Yin_C_G0933_v35.md#records) gives a sequence of monic irreducible reciprocal polynomials of positive measure tending to zero if the unrestricted gap fails.
The [second moment estimate in C855 v2, (SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent) motivates testing the largest radial displacements even when very few conjugates account for most of the measure.

For a positive integral Gram matrix the [bound in C926 v48, (4)](Yin_C_G0926_v48.md#gram-bound) relates singular expansion to the determinant.
Here we prescribe the two linear forms that give the entire change of the Gram matrix.
This makes it possible to find the least number of observations over the reals and, in the presence of a root on the unit circle, over the integers.
For a fixed Salem number we determine how fast the least determinant grows as the singular expansion approaches the logarithmic Mahler measure.

<a id="statement"></a>
## The number of observations, the exterior roots and the least determinant

Use natural logarithms and the [integral normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength.
For a nonzero polynomial \(f(X)=a\prod_i(X-x_i)\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(f)=\log|a|+\sum_i\log\max(1,|x_i|).
\]
All roots count with multiplicity, including zeros and roots on the unit circle.

Let \(P\in\mathbb Z[X]\) be monic and irreducible with \(X^{\deg P}P(1/X)=P(X)\) and \(\mu=m(P)>0\).
Then \(P(0)=1\) and its roots are simple.
Neither \(1\) nor \(-1\) is a root by irreducibility and positive measure, so the roots form inverse pairs without fixed points.
Write \(d=2g=\deg P\), let \(\Omega\) be the root set and put
\[
 Z=\{z\in\Omega:|z|=1\},\qquad
 F(X)=\prod_{\substack{x\in\Omega\\ |x|>1}}(X-x)
     =X^k+\sum_{j=0}^{k-1}p_jX^j .
\]
Then \(1\le k\le g\), \(|Z|=d-2k\), \(F\) is real and \(|p_0|=e^\mu\).

For a root \(\alpha\) put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Z[\alpha]\) and \(V=K\otimes_{\mathbb Q}\mathbb R\).
Use the basis \(1,\alpha,\ldots,\alpha^{d-1}\) and write \(A\) for multiplication by \(\alpha\).
Let \(\ell_0\) extract the coefficient of \(\alpha^{d-1}\) and put \(\ell_j=\ell_0 A^j\) for \(j\ge0\).
For an integer \(n\ge1\) consider the positive definite real symmetric matrices \(H\) satisfying
\[
          A^{\mathsf T}HA-H=\ell_n^{\mathsf T}\ell_n-\ell_0^{\mathsf T}\ell_0 .
                                                                    \tag{1}
\]
An integral solution has all entries in \(\mathbb Z\) in the indicated basis.
For each solution set
\[
 W_n=\sum_{j=0}^{n-1}\ell_j^{\mathsf T}\ell_j,\qquad
 B=H-W_n,\qquad E(H)=\sum_{i=1}^d\log\max(1,s_i(H)),
\]
using the [singular values \(s_i(H)\) of \(A\) in the metric \(H\)](Yin_C_G0926_v48.md#statement).
For \(x\in\Omega\) let \(v_x\) be the column of coefficients of \(P(X)/(X-x)\) in increasing powers.
Extend forms by complex bilinearity and put \(b_x=B(v_x,v_{x^{-1}})\).

**Existence and rank.**
A real solution exists exactly when \(n\ge k\).
If \(Z\ne\varnothing\), an integral solution also exists exactly when \(n\ge k\).
For \(Z=\varnothing\) the integral assertion can fail at \(n=k\), and \(n\ge d\) always suffices.
Every solution has precisely two singular values of \(A\) different from one, namely \(e^{E(H)}\) and \(e^{-E(H)}\), with \(E(H)\ge\mu\).

**Exterior roots.**
At \(n=k\) every real solution has \(b_z>0\) for \(z\in Z\) and satisfies
\[
 \boxed{\quad
 \sum_{j=1}^{k-1}|p_j|^2+\sum_{z\in Z}\frac{|F(z)|^2}{b_z}
 \ \le\ (e^{2E(H)}-1)(1-e^{-2(E(H)-\mu)}).
 \quad}                                                               \tag{2}
\]
For \(t=\log|x|>0\) at any exterior root this gives, with \(u_+=\max(u,0)\),
\[
 (1-e^{\mu-kt})_+^2(e^{2t}-1)
 \ \le\ (e^{2E(H)}-1)(1-e^{-2(E(H)-\mu)}).                            \tag{3}
\]

**The Salem case.**
Take \(n=k=1\) and \(d\ge4\), with the exterior root \(\lambda=e^\mu>1\), so that \(\lambda\) is a [Salem number](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number).
Put \(c=\cosh\mu\), \(s=d-2\), and write \(\Delta=|\operatorname{disc}P|\) for the absolute [polynomial discriminant](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) and \(D_P=d\Delta^{-1/d}\).
Every real solution satisfies \(E(H)>\mu\) and
\[
 \boxed{\quad
 4\sinh^2 E(H)\,(\det H)^{1/d}
 \ \ge\ D_P |P(1)|^{2/d}\frac{d}{(d-1)^{1-1/d}} .
 \quad}                                                               \tag{4}
\]
For each \(\eta>0\) let \(M_P(\eta)\) be the minimum of \(\det H\) over integral solutions of (1) at \(n=1\) with \(\sinh^2 E(H)\le\sinh^2\mu+\eta\).
This minimum exists and for each fixed \(P\)
\[
 \boxed{\quad
 \lim_{\eta\downarrow0}\eta^s M_P(\eta)
       =\frac{(s c)^s}{\Delta}\prod_{z\in Z}(c-\Re z).
 \quad}                                                               \tag{5}
\]
In particular the infimum of \(E(H)\) over these integral solutions without a determinant bound is \(\mu\).
Both members of each neutral pair occur in the sum in (2) and the product in (5).
For a single negative exterior root and \(d\ge4\), apply (4) and (5) to \(P(-X)\), using \(P(-1)\) and replacing \(Z\) by \(-Z\).
Indeed the basis change from \(\alpha\) to \(-\alpha\) is diagonal with entries \((-1)^j\).
In the original basis multiplication by \(-\alpha\) acts by \(-A\) and the observed rows change only by signs.
This preserves (1), the determinant, integrality and the singular values.

<a id="orbit"></a>
## The invariant part of a solution

The sum defining \(W_n\) telescopes under \(A\), so (1) is equivalent to \(A^{\mathsf T}BA=B\) together with \(W_n+B>0\).
The matrix \(W_n\) is integral since \(P\) is monic integral.
We use the evaluation coordinates of [C926 v10, (6)–(7)](Yin_C_G0926_v10.md#trace) with the following scaling.
In \(\mathbb C[X]/(P)\) one has
\[
 Av_x=xv_x,\qquad
 \ell_j(v_x)=x^j,\qquad
 v_x(y)=\mathbf 1_{\{x=y\}}P'(x)\quad (x,y\in\Omega).
\]
Indeed \((X-x)v_x=P\), and \(v_x\) is monic of degree \(d-1\).
Thus the \(v_x\) form a basis, with a vector \(\sum_x a_xv_x\) real exactly when \(a_{\bar x}=\overline{a_x}\).
The matrix \(T\) of these columns satisfies
\[
 |\det T|^2=\Delta,\qquad \Delta=|\operatorname{disc}P|,
                                                                    \tag{6}
\]
since the evaluation matrix \((x^j)_{x\in\Omega,\,0\le j<d}\) has absolute determinant \(\sqrt\Delta\) and its product with \(T\) has absolute determinant \(\prod_x|P'(x)|=\Delta\).

Invariance gives \(B(v_x,v_y)=xyB(v_x,v_y)\).
Hence the entries \(b_x=b_{x^{-1}}\), with \(b_{\bar x}=\overline{b_x}\), specify all real symmetric invariant forms.
Let \(V_+,V_-,V_0\) be the real subspaces given by the exterior, interior and unit-circle coordinates, respectively.
The form \(B\) vanishes on \(V_+\times V_+\) and \(V_-\times V_-\), and \(V_0\) is \(B\)-orthogonal to their sum.
On \(V_0\) its quadratic form is \(\sum_{z\in Z}b_z|a_z|^2\), with real weights equal on conjugate pairs.
Positive definiteness on \(V_+\) requires \(W_n\) to have rank \(k\) there, so \(n\ge k\).
For \(n\ge d\) the first \(d\) observed rows are independent by the same evaluation determinant and \(H=W_n\) is a positive integral solution.

For every \(n\ge1\) the two rows in (1) are independent since their ratios on \(v_x,v_{x^{-1}}\) for \(|x|>1\) are \(x^n,x^{-n}\).
The difference of squares has one positive and one negative direction and rank two.
Write \(A^{*H}=H^{-1}A^{\mathsf T}H\) for the adjoint.
In an \(H\)-orthonormal basis the change of form has matrix \(A^{*H}A-I\).
Thus there is exactly one singular value above one and one below one.
Their product is one since \(|\det A|=1\).
On \(V_+\) the absolute determinant of \(A\) is \(e^\mu\), which is at most the product of the largest \(k\) singular values on \(V\).
This uses the [exterior power estimate of C926 v48, (5)](Yin_C_G0926_v48.md#proof) for this same reciprocal \(P\), since the top exterior power of \(V_+\) is an invariant line in \(\bigwedge^k V\).
The product is \(e^{E(H)}\).

<a id="real"></a>
## A positive form on the kernel of the first observations

It suffices to construct the form at \(n=k\).
For \(n>k\) we can then add the integral positive semidefinite matrix \(W_n-W_k\), leaving the invariant part unchanged.
List the exterior roots as \(x_1,\ldots,x_k\) and set \(y_i=x_i^{-1}\).
We first work on \(V_+\oplus V_-\).
There choose an invariant form \(B_0\) with entries
\[
 B_0(v_{x_i},v_{y_i})=x_i F'(x_i)F(y_i).
\]
These entries respect conjugation since \(F\) is real.
For a real vector \(\sum_i(a_i v_{x_i}+u_i v_{y_i})\) in the kernel of \(W_k\), the equations are
\[
 \sum_i a_i x_i^j+\sum_i u_i y_i^j=0\qquad (0\le j<k).
\]
Applying these identities to the coefficients of \(F(X)/((X-x_i)F'(x_i))\) gives
\[
 a_i=-\sum_j\frac{F(y_j)}{(y_j-x_i)F'(x_i)}u_j.
\]
Substitution into the quadratic form gives
\[
 \begin{aligned}
 2\sum_i x_i F'(x_i)F(y_i)a_i u_i
 &=2\sum_{i,j}\frac{F(y_i)F(y_j)u_i u_j}{1-y_i y_j}\\
 &=2\sum_{m\ge0}\left(\sum_i y_i^m F(y_i)u_i\right)^2 .
 \end{aligned}                                                       \tag{7}
\]
The series converges absolutely because \(|y_i|<1\), and each inner sum is real by conjugation.
Vanishing for \(0\le m<k\) forces every \(F(y_i)u_i=0\) by the distinctness of the \(y_i\).
No \(F(y_i)\) vanishes, and the formula for \(a_i\) then gives the zero vector.

Consequently \(W_k+\delta B_0\) is positive definite on \(V_+\oplus V_-\) for all sufficiently small \(\delta>0\).
Otherwise there would be unit vectors in this space for a sequence \(\delta\downarrow0\) on which \(W_k+\delta B_0\) is nonpositive.
In any fixed Euclidean norm a subsequential limit would be a unit vector in the kernel of \(W_k\) with \(B_0\) nonpositive, contradicting (7).
Fix such a \(\delta\).
All sufficiently close choices of the inverse-pair entries on \(V_+\oplus V_-\) give a block bounded below by \(a I\) in a fixed orthonormal basis for some \(a>0\).
This already gives the desired form if \(Z=\varnothing\).
Otherwise give \(V_0\) the squared norm \(\sum_{z\in Z}|a_z|^2\).
The mixed block with \(V_0\) comes entirely from \(W_k\) and has a fixed operator norm \(C\).
For vectors of norms \(u,w\) in the two spaces, the full form is bounded below by
\[
 a u^2-2Cuw+\left(\min_{z\in Z} b_z\right) w^2.
\]
Taking every \(b_z>C^2/a\) proves positivity by completing the square.

<a id="rounding"></a>
## Approximating the entries by integral trace forms

Suppose \(k<g\).
For any real symmetric invariant form with prescribed entries \(b_x^*\) and any \(0<\rho<1\) we can choose an integral symmetric invariant form with
\[
 \begin{aligned}
 |b_x-b_x^*|&\le C_P\rho && (|x|\ne1),\\
 |b_z-b_z^*|&\le C_P\rho^{-k/(g-k)} && (z\in Z).
 \end{aligned}                                                       \tag{8}
\]
The constant may depend on the fixed polynomial and is independent of the target entries.

Indeed inversion induces a field involution \(\iota\) on \(K\) since \(P\) is reciprocal and irreducible.
It preserves \(L\) since \(\alpha^{-1}\in L\).
For \(\tau=\alpha+\alpha^{-1}\) and \(K_0=\mathbb Q(\tau)\), the equation \(X^2-\tau X+1=0\) for \(\alpha\) and the nonidentity involution fixing \(K_0\) give \([K:K_0]=2\).
Thus \(R=\mathbb Z[\tau]\) is a full order of degree \(g\) with embeddings \(\sigma_x\) given by \(\tau\mapsto x+x^{-1}\), one per inverse pair.
The \(g-k\) embeddings from \(Z\) are real.
Among the other \(k\) embeddings, complex pairs each count twice.

For \(u\in R\) use the form
\[
              B_u(a,b)=\operatorname{Tr}_{K/\mathbb Q}(u\,a\,\iota(b)).
\]
It is symmetric by applying \(\iota\) inside the trace and invariant because \(\alpha\iota(\alpha)=1\).
It takes integer values on \(L\) since multiplication by any element of \(L\) has an integer matrix there.
In evaluation coordinates the trace sums all embeddings, and \(\iota\) interchanges inverse coordinates.
The formula for \(v_x(y)\) therefore gives
\[
 B_u(v_x,v_{x^{-1}})=m_x\sigma_x(u),\qquad
 m_x=P'(x)P'(x^{-1})\ne0.                                            \tag{9}
\]

Use [Con26 U002, Conrad, Theorem 1.1 on p. 1 and §3 on pp. 3–7](../audits/literature/Con26/Yin_U002.md#con26-u002) for the full logarithmic lattice of the units of this order.
The retained inspection covers the weighted embedding and the proof of cocompactness at the stated scope.
Choose one coordinate per infinite place with weight \(w=1\) for a real place and \(w=2\) for a complex place.
Use targets \(w\log\rho\) at the places from roots off the circle and \(-wk\log\rho/(g-k)\) at the remaining places.
Their sum is zero.
By rounding in a fixed fundamental parallelepiped in this hyperplane we obtain a unit \(\xi\in R^\times\) whose weighted logarithms differ from the targets by \(O_P(1)\).
In particular \(|\sigma_x(\xi)|\ll_P\rho\) off the circle and \(|\sigma_z(\xi)|\ll_P\rho^{-k/(g-k)}\) on it.

The additive image of \(R\) in the real and complex coordinates is a full lattice by the evaluation matrix of \(1,\tau,\ldots,\tau^{g-1}\) at its distinct conjugates.
Round the coordinates \(b_x^*/(m_x\sigma_x(\xi))\) to the image of one \(u_0\in R\) with bounded absolute errors depending only on \(P\).
The coordinates agree on inverse pairs and respect complex conjugation.
This division uses the actual complex value of the unit at each place, so the rounding allows arbitrary phases.
Take \(u=\xi u_0\) in (9) to obtain (8).

Choose the targets off the circle to be those of \(\delta B_0\) above and the neutral targets all equal to \(\rho^{-1-k/(g-k)}\).
As \(\rho\downarrow0\), (8) gives the required approximation on the first block and neutral weights tending to positive infinity.
The block estimate after (7) proves integral existence.

For a boundary check take the irreducible \(P=X^2-3X+1\), with discriminant five, and \(n=k=1\).
The multiplication matrix has rows \((0,-1),(1,3)\).
Solving \(A^{\mathsf T}BA=B\) gives equal diagonal entries \(2r\) and off-diagonal entries \(3r\), with \(r\in\mathbb Z\) for an integral form.
Here \(H=B+\ell_0^{\mathsf T}\ell_0\) has determinant \(2r-5r^2\).
Positivity requires \(0<r<2/5\), an interval containing no integer.

<a id="exterior"></a>
## Restriction to the expanding and neutral subspaces

Take \(n=k\) and restrict to the \(A\)-invariant space \(U=V_+\oplus V_0\).
For \(a\in U\) use the coordinates
\[
 u_j=\ell_j(a)\quad(0\le j<k),\qquad a_z\quad(z\in Z),
\]
where \(a_z\) is the coefficient of \(v_z\).
Given the neutral coordinates and arbitrary real \(u_j\), subtract \(\sum_{z\in Z}z^j a_z\) from \(u_j\).
The invertible matrix \((x_i^j)_{0\le j<k,\,1\le i\le k}\) recovers the exterior coordinates uniquely, so they respect conjugation.
In these coordinates
\[
 H(a,a)=\sum_{j=0}^{k-1}u_j^2+\sum_{z\in Z} b_z|a_z|^2,\qquad
 \ell_k(a)=-\sum_{j=0}^{k-1}p_j u_j+\sum_{z\in Z}F(z)a_z.              \tag{10}
\]
The second equality follows by evaluating \(F\) at all roots contributing to \(a\).
Taking all \(u_j=0\) and varying one neutral pair shows \(b_z>0\).
For this pair the functional in (10) contributes \(2\Re(F(z)a_z)\) and the metric contributes \(2b_z|a_z|^2\).
The squared dual norm of the pair contribution is \(2|F(z)|^2/b_z\).

Let \(S\) denote the left side of (2).
The difference of the squared dual norms of \(\ell_k,\ell_0\) on \(U\) is \(e^{2\mu}+S-1\).
By (1) this is the trace of \((A|_U)^*(A|_U)-I\) in the restricted metric.
The difference of the two squares has at most one positive and at most one negative eigenvalue, since it is nonpositive on \(\ker\ell_k\) and nonnegative on \(\ker\ell_0\) in \(U\).
The product of all squared singular values of \(A|_U\) is \(e^{2\mu}>1\) by the root moduli.
Thus the largest squared singular value \(R_1\) exceeds one.
Write \(R_2\) for the one below one if present and put \(R_2=1\) otherwise.
For \(\dim U=1\) this convention adds a factor one to the product and zero to the trace difference.
We obtain
\[
 R_1R_2=e^{2\mu},\qquad R_1+R_2-2=e^{2\mu}+S-1,\qquad
 S=(R_1-1)(1-e^{2\mu}/R_1).
\]
We have \(R_1\ge e^{2\mu}\) since \(R_2\le1\), and \(R_1\le e^{2E(H)}\) by restriction of the operator norm.
Both factors in the last expression are nonnegative and increasing on this interval, proving (2).
For \(|x|=e^t>1\) with \(F(x)=0\), the triangle and Cauchy–Schwarz inequalities give
\[
 (e^{kt}-e^\mu)_+^2\le S\sum_{j=1}^{k-1}e^{2jt}
                       \le S\,\frac{e^{2kt}}{e^{2t}-1}.
\]
This proves (3), including \(k=1\) when the sum is empty.

<a id="salem"></a>
## The change in the metric with a single exterior root

Take the assumptions of (4).
Here \(F(X)=X-\lambda\), so the neutral sum in (2) is positive and \(E(H)>\mu\).
Write \(b_\lambda=b_{\lambda^{-1}}=-h\).
Testing \(v_\lambda-v_{\lambda^{-1}}\) in \(\ker\ell_0\) gives \(2h>0\).
Consequently \(B\) has exactly one negative direction and is nonsingular, with a split real block on the two real roots and positive neutral blocks.
By (6) the matrix \(T^{\mathsf T}BT\) has absolute determinant \(\Delta|\det B|\).
Its inverse-pair blocks give
\[
                |\det B|=\frac{h^2}{\Delta}\prod_{z\in Z} b_z .        \tag{11}
\]

Define
\[
 \begin{aligned}
 q&=-\ell_0 B^{-1}\ell_0^{\mathsf T}=\frac2h-\sum_{z\in Z}\frac1{b_z},\\
 r&=-\ell_1 B^{-1}\ell_0^{\mathsf T}
    =\frac{2c}{h}-\sum_{z\in Z}\frac{\Re z}{b_z}=cq+v,\qquad
 v=\sum_{z\in Z}\frac{c-\Re z}{b_z}.
 \end{aligned}                                                       \tag{12}
\]
Indeed in the column basis \(v_x\) the inverse matrix of the form pairs inverse indices with entries \(1/b_x\), and the observed rows have entries \(1\) and \(x\).
Each neutral pair contributes \(2/b_z\) to the first sum and \(2\Re z/b_z\) to the second.
Invariance also gives \(-\ell_1B^{-1}\ell_1^{\mathsf T}=q\).

Put \(w=B^{-1}\ell_0^{\mathsf T}\).
The map \(I+w\ell_0\) fixes \(\ker\ell_0\) pointwise and acts by \(1-q\) on the quotient.
As \(H=B(I+w\ell_0)\), we have
\[
        \det H=(q-1)|\det B|,\qquad
        H^{-1}=B^{-1}+\frac{ww^{\mathsf T}}{q-1}.                     \tag{13}
\]
The inverse follows by multiplication.
In particular \(q>1\).
Conversely, for any invariant \(B\) with \(h>0\) and \(b_z>0\) on \(Z\), the condition \(q>1\) ensures \(H>0\).
Indeed the added square leaves at most one negative direction, and the positive determinant excludes that direction and singularity.

Taking the trace after multiplying (1) by \(H^{-1}\) gives the difference of the squared dual norms.
On the left the two singular values different from one contribute \(e^{2E(H)}+e^{-2E(H)}-2\).
On the right the terms from \(B^{-1}\) in (13) cancel by invariance.
Since \(\ell_1 w=-r\) and \(\ell_0 w=-q\), we have
\[
 4\sinh^2 E(H)
  =\ell_1 H^{-1}\ell_1^{\mathsf T}-\ell_0 H^{-1}\ell_0^{\mathsf T}
  =\frac{r^2-q^2}{q-1}.                                               \tag{14}
\]
Substitute \(r=cq+v\) and use \(q^2-4(q-1)=(q-2)^2\) to get
\[
 4\big(\sinh^2 E(H)-\sinh^2\mu\big)
  =\frac{(q-2)^2\sinh^2\mu+2qcv+v^2}{q-1}.                            \tag{15}
\]

<a id="lower"></a>
## Two lower bounds for the determinant

Every term in
\[
                   2(r-q)=\sum_{x\in\Omega}\frac{2-x-x^{-1}}{b_x}
\]
is positive, since the numerator and denominator are both negative at the two real roots and both positive elsewhere.
The product of the terms is \(|P(1)|^2/(\Delta|\det B|)\) by (11) and \(2-x-x^{-1}=(1-x)(1-x^{-1})\).
By the arithmetic–geometric mean inequality,
\[
 2(r-q)\ge \frac{D_P |P(1)|^{2/d}}{|\det B|^{1/d}} .
\]
Using \(r+q\ge2q\) in (14) and then (13) gives
\[
 4\sinh^2 E(H)(\det H)^{1/d}
 \ge D_P |P(1)|^{2/d}\frac{q}{(q-1)^{1-1/d}} .
\]
The logarithmic derivative of the last factor is \((q-d)/(dq(q-1))\).
Thus the factor is minimized at \(q=d\), giving (4).

Now fix \(P\) and let \(\eta\downarrow0\) along any family of real solutions with \(\sinh^2 E(H)-\sinh^2\mu\le\eta\).
By (15),
\[
 \frac{(q-2)^2}{q-1}\le\frac{4\eta}{\sinh^2\mu},\qquad
                v\le\frac{2(q-1)}{qc}\eta .
\]
The function \((q-2)^2/(q-1)\) tends to infinity at both ends of \(1<q<\infty\) and vanishes only at \(q=2\).
Thus \(q\to2\) and \(v\le(1+o_P(1))\eta/c\).
Since \(c-\Re z\ge c-1>0\), (12) gives \(\sum_z 1/b_z\to0\) and \(h\to1\).
Applying the arithmetic–geometric mean inequality to the \(s\) summands of \(v\) yields
\[
 \det H=\frac{(q-1)h^2}{\Delta}\prod_{z\in Z}b_z
 \ \ge\ \frac{(q-1)h^2}{\Delta}\left(\frac{s}{v}\right)^s
                                   \prod_{z\in Z}(c-\Re z).           \tag{16}
\]
Multiplying (16) by \(\eta^s\) and using the upper bound on \(v\) gives the required lower bound for the limit inferior in (5) whenever the minima exist.

<a id="upper"></a>
## Integral forms attaining the limiting constant

Fix \(0<\kappa<1\).
In (8) take \(\rho=\eta^{3/4}\) for \(0<\eta<1\) and prescribe
\[
 b_\lambda^*=b_{\lambda^{-1}}^*=-1,\qquad
 b_z^*=\frac{s c(c-\Re z)}{(1-\kappa)\eta}\quad(z\in Z).
\]
The second target is the same at both roots of each neutral pair.
Here \(k=1\), \(g\ge2\) and \(s=2(g-1)\), so (8) gives one integral invariant form with
\[
 h=1+O_P(\eta^{3/4}),\qquad
 b_z=b_z^*+O_P(\eta^{-3/(4(g-1))})
     =b_z^*(1+o_{P,\kappa}(1)).
\]
The relative error tends to zero even when \(g=2\), since \(3/(4(g-1))<1\).
All required signs hold for small enough \(\eta\).
Each of the \(s/2\) neutral pairs contributes \(2(1-\kappa)\eta/(s c)\) to \(v\) up to a relative error tending to zero.
Thus (12) gives
\[
 q=2+O_{P,\kappa}(\eta^{3/4}),\qquad
 v=\frac{(1-\kappa)\eta}{c}(1+o_{P,\kappa}(1)).
\]
In particular \(q>1\), so the converse after (13) gives a positive integral solution.
The term involving \((q-2)^2\) in (15) is \(O_{P,\kappa}(\eta^{3/2})\).
It follows that
\[
 \sinh^2 E(H)-\sinh^2\mu=(1-\kappa+o_{P,\kappa}(1))\eta\le\eta
\]
for all sufficiently small \(\eta\).
The feasible set is therefore nonempty for every \(\eta>0\) by inclusion, and its positive integer determinants have a minimum.
Substitution in the equality in (16) gives
\[
 \limsup_{\eta\downarrow0}\eta^s M_P(\eta)
 \le\frac{1}{\Delta}\left(\frac{s c}{1-\kappa}\right)^s
                       \prod_{z\in Z}(c-\Re z).
\]
Letting \(\kappa\downarrow0\) proves (5) with the lower bound above.

<a id="example"></a>
## An integral solution in degree four

Take \(P=X^4-X^3-X^2-X+1\).
Then \(X^{-2}P(X)=Y^2-Y-3\) for \(Y=X+X^{-1}\).
The two trace roots are \((1\pm\sqrt{13})/2\), one above two and the other in \((-2,2)\).
For the larger trace root \(\tau\), the conjugate of \(\tau^2-4\) is negative, so this discriminant is a nonsquare in the real quadratic field.
Since \(\tau=\lambda+\lambda^{-1}\) for the larger positive root \(\lambda\), adjoining \(\lambda\) gives degree four over \(\mathbb Q\).
The smaller trace root gives two roots on the unit circle, so \(\lambda\) is a Salem number.
In the power basis take
\[
 H=\begin{pmatrix}
 22&-14&-3&19\\
 -14&22&-14&-3\\
 -3&-14&22&-14\\
 19&-3&-14&23
 \end{pmatrix}.
\]
Its leading principal minors in order are \(22,288,650,143\), so elimination gives positive pivots.
The first three columns of \(A\) are the last three basis vectors in order and its last column is \((-1,1,1,1)^{\mathsf T}\).
Multiplication gives zero outside the last two rows and columns of \(A^{\mathsf T}HA-H\), with final block \(\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\), as required for \(\ell_1=(0,0,1,1)\) and \(\ell_0=(0,0,0,1)\).

<a id="limits"></a>
## What is missing for a uniform gap

Equation (3) would restrict the largest radial logarithms given an upper bound on the expansion at \(n=k\).
The integral existence proof allows the neutral weights to grow arbitrarily large.
Even at \(n=k=1\), (5) permits expansion arbitrarily close to \(\mu\) at the price of an unbounded determinant.
The constants in (8) depend on the trace order, its unit lattice and the factors in (9).
The lower limit argument also uses \(\sinh\mu>0\) and \(c-1>0\) for a fixed input.
There is no uniform passage in (5) to a varying sequence of strict records.
An arithmetic contradiction using (4) would require an opposing bound on the determinant and expansion of the same form.
The construction supplies no such bound and leaves both alternatives of the unrestricted problem open.

## Assessment history

### Decision rank-two-and-fixed-salem-cost

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:29 |
| status | proved |
| reason | I accept the stated existence results and (2) through (5) after R3272 and R3273. The expanding subspace gives the necessary observation count. The real construction on the expanding and contracting spaces admits simultaneous integral approximation in the presence of neutral trace places. I retain the integral qualification when no such place exists. At one exterior root the expansion can approach the logarithmic measure with diverging determinant. The asymptotic and its rounding constants concern a fixed polynomial and do not supply a uniform upper bound for the determinant along changing records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1026 v1](#statement) | Integral change of metric on the original order, existence thresholds, exterior root inequality and the determinant comparison in the Salem case. |
| argument | [Observation forms](#orbit) | Invariant correction, the two nonunit singular values and the lower bound. |
| argument | [Positive real form](#real) | Expanding and contracting spaces, interpolation and neutral extension. |
| argument | [Integral form](#rounding) | Trace entries and simultaneous approximation at different places. |
| argument | [Exterior coefficients](#exterior) | Compression of the singular expansion and an individual radial consequence. |
| argument | [One exterior root](#salem) | Exact formulas for the determinant and expansion. |
| argument | [Lower estimates](#lower) | Arithmetic and geometric means and lower asymptotic. |
| argument | [Matching construction](#upper) | Integral approximation at fixed polynomial and the upper asymptotic. |
| argument | [Checks](#example) | Small degree obstruction and exact positive example. |
| argument | [Scope](#limits) | Dependence on the trace order and the missing joint estimate. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle measure convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with multiplicity. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [C926 v48](Yin_C_G0926_v48.md#statement) | Singular expansion and the exterior root lower bound. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem convention. |
| dependency | [../audits/literature/Smy08/Yin_U003.md](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Absolute polynomial discriminant. |
| dependency | [C926 v10](Yin_C_G0926_v10.md#trace) | Trace form convention. |
| dependency | [C926 v48](Yin_C_G0926_v48.md#proof) | Earlier volume argument. |
| dependency | [../audits/literature/Con26/Yin_U002.md](../audits/literature/Con26/Yin_U002.md#con26-u002) | Unit theorem for the trace order. |
| support | [C933 v35](Yin_C_G0933_v35.md#records) | General record setting. |
| support | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Second moment motivation. |
| support | [C926 v48](Yin_C_G0926_v48.md#gram-bound) | Earlier metric comparison. |
| review | [R3272](../audits/reviews/Yin_R_G3272_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3273](../audits/reviews/Yin_R_G3273_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rank-two-and-fixed-salem-cost)
