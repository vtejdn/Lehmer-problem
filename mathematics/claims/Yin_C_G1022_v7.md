---
author: Yin
---

# Polynomial weights at conjugate roots and a quadratic substitution in the critical value problem

<a id="origin"></a>
## Several powers on the exterior branch

At 2027-01-01T06:55 UTC I began writing this proof draft for Sheng Yin from my strategy search on [the exceptional composition in S86](../strategies/Yin_S_G0086.md#rational-critical-values) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
For \(B+B^{-1}\), [C1022 v5](Yin_C_G1022_v5.md#exception) identifies the remaining cost with twice the measure of a polynomial of critical values.
The tests in [C1022 v6](Yin_C_G1022_v6.md#statement) have integral normalized derivative and a single positive power at infinity.
Under the small measure hypothesis there, [their finite combinations](Yin_C_G1022_v6.md#equality) allow equality in the limiting area inequality.
Here I use \(H'=B'P\) with arbitrary complex coefficients in \(P\) and retain all positive powers simultaneously.
For real coefficients of the denominator, the first terms at the finite poles can exceed the exterior sum at level zero only through differences of values at conjugate roots.
A quadratic substitution produces such an excess for a polynomial whose real roots originally preclude it.

<a id="statement"></a>
## The two quadratic forms and the obstruction

Use the natural logarithm and Haar probability measure of [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(f(z)=c\prod_i(z-\alpha_i)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the total logarithmic Mahler measure
\[
 m(f)=\int_0^{2\pi}\log|f(e^{i\theta})|\,\frac{d\theta}{2\pi}
     =\log|c|+\sum_i\log\max(1,|\alpha_i|).
\]
The sum counts roots with multiplicity, includes roots at zero and on the unit circle, and is empty for a constant.

For a monic \(F\in\mathbb C[X]\) of degree \(d\ge1\) put
\[
 G_F=\gcd(F,F')\ \text{monic},\qquad U_F=\frac{F'}{dG_F},\qquad
 Q_F(T)=\operatorname{Res}_X(U_F,T-F)
       =\prod_{U_F(\xi)=0}(T-F(\xi)).
\]
We use the [resultant convention of JT26, arXiv v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), counting every zero of the monic \(U_F\) with its multiplicity.
Write \(m_r\) for the multiplicity of each distinct root \(r\) of \(F\).
Then \(G_F=\prod_r(X-r)^{m_r-1}\), so \(U_F\) accounts for exactly the critical points with nonzero critical value.
The empty product for \(U_F=1\) gives \(Q_F=1\).

Write \(\psi_F(w)=w+O(1)\) for the inverse branch near infinity satisfying \(F(\psi_F(w))=w^d\).
For \(P\in\mathbb C[X]\) of degree below \(d\), including the zero polynomial, write
\[
 P(\psi_F(w))=\sum_{j<d}p_jw^j,\qquad
 M_F(P)=\frac1d\sum_r m_r|P(r)|^2,\qquad
 R_F(P)=\sum_{-d<j<d}\frac{|p_j|^2}{1+j/d}.
\]
Thus \(M_F\) measures the mean squared value of the weight over the roots of \(F\), counted with multiplicity.
For nonzero \(P\), \(R_F(P)>0\) since the highest power in the series has the leading coefficient of \(P\).

Let \(B\in\mathbb Z[X]\) be monic of degree \(b\ge1\), with
\[
 U_B\in\mathbb Z[X],\qquad |\operatorname{Res}(B,U_B)|=1,\qquad
 Q=Q_B,\qquad \tau=m(Q).
\]
For \(F=B\) and for \(F=B_a\) with \(B_a(X)=B(X^2+a)\), \(a\in\mathbb C\), \(|B(a)|=1\), we have respectively
\[
 \boxed{M_B(P)\le e^{12\tau}R_B(P),\qquad
        M_{B_a}(P)\le e^{24\tau}R_{B_a}(P).}                       \tag{1}
\]
The degree limits on \(P\) are \(b\) and \(2b\), both strict.
The second inequality is analytic and allows \(B_a\) to have complex coefficients.

For any real monic \(F\) as above put \(x_j=j/d\) and
\[
 E_F(P)=\sum_{j=1}^{d-1}
 \left(\frac{|p_j-(1+x_j)p_{-j}|^2}{1+x_j}
       +\frac{x_j^2}{1-x_j}|p_{-j}|^2\right).
\]
Then
\[
 \boxed{M_F(P)-R_F(P)
 =\frac1d\sum_{\operatorname{Im}r>0}m_r|P(r)-P(\bar r)|^2-E_F(P).}   \tag{2}
\]
If all roots of \(F\) are real, \(M_F(P)\le R_F(P)\) with equality exactly for constant \(P\).
If all roots of \(B\) are real, then \(\tau=0\) or \(\tau\ge\log\varphi\), where \(\varphi=(1+\sqrt5)/2\).

Let
\[
 D(X)=(X+1)^2(X^2-2X-1),\qquad F_n(X)=D(X^{2n}),\qquad
 P_n(X)=X^{7n}-4X^{3n}-6X^n .
\]
For all integers \(q,n\ge1\) the polynomials \(D^q,F_n\) satisfy the arithmetic hypotheses on \(B\), and
\[
 \begin{aligned}
 m(Q_{D^q})&=5q\log\varphi,&
 M_{D^q}(P)&\le R_{D^q}(P) \quad(\deg P<4q),\\
 m(Q_{F_n})&=10n\log\varphi,&
 M_{F_n}(P_n)&=\frac92+\frac5{\sqrt2}
    >\frac{216361}{27720}=R_{F_n}(P_n).
 \end{aligned}                                                       \tag{3}
\]
Thus positive \(\tau\) alone does not force any weight on the original \(B\) to give \(M_B(P)>R_B(P)\).

<a id="branches"></a>
## Inverse branches for complex coefficients

For a monic \(F\) of degree \(d\) as in the statement write
\[
 \sigma_F=\sum_{U_F(\xi)=0}\bigl|\log |F(\xi)|\bigr|.
\]
Every nonzero critical value has modulus between \(e^{-\sigma_F}\) and \(e^{\sigma_F}\).
The poles of \(F+F^{-1}\) are infinity of order \(e_\infty=d\) and each \(r\) of order \(e_r=m_r\).
We adapt the [construction in C1022 v3](Yin_C_G1022_v3.md#branches) directly to the two equations
\[
 F(x_\infty(w))=w^d,\qquad F(x_r(w))=w^{-m_r}.                     \tag{4}
\]
For \(p=\infty\) or \(r\) we construct \(x_p\) on \(|w|>\exp(\sigma_F/e_p)\).

Set \(t=1/w\).
At infinity solve \(t^d F(V/t)=1\) near \(V=1\) at \(t=0\) and put \(x_\infty=V/t\).
At a finite pole write \(F(X)=(X-r)^{m_r}L_r(X)\) and solve
\[
 V^{m_r}L_r(r+tV)=1,\qquad x_r=r+tV.
\]
At zero choose any \(V=\kappa_r\) with \(\kappa_r^{m_r}L_r(r)=1\).
Each chosen root is simple at \(t=0\).
For \(0<|t|<\exp(-\sigma_F/e_p)\) the equation in \(V\) has degree \(d\) and only simple roots, since the nonzero value in (4) lies outside the closed range of moduli just given.

For clarity, let \(K(t,V)\) be the polynomial obtained by subtracting one on the left of the relevant equation.
Around a simple root at \(t_0\) choose a small positively oriented circle \(\Gamma\) enclosing just that root and avoiding all roots on the circle.
For nearby \(t\) the maximum of \(|K(t,V)-K(t_0,V)|\) on \(\Gamma\) is less than the positive minimum of \(|K(t_0,V)|\) there.
The [disk comparison in Sha23, notes of 14 May 2023, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) applies to these polynomials and gives exactly one enclosed root.
It varies holomorphically as
\[
 \frac1{2\pi i}\int_\Gamma V\frac{\partial_V K(t,V)}{K(t,V)}\,dV ,
\]
since factorization in \(V\) gives the sum of the enclosed roots and the denominator stays away from zero on the fixed circle.
Continue the chosen root along the straight segment from zero to each \(t\).
After the initial neighborhood, the compact remaining segment is covered by neighborhoods on which all \(d\) roots are separated holomorphic functions.
A finite subdivision gives a unique continuation by matching at the joins.
For nearby endpoints the same subdivision and local choices still work, since the matching roots agree on neighborhoods of the joins.
Thus the endpoint defines a holomorphic function throughout the disk.
This gives \(x_\infty(w)=\psi_F(w)=w+O(1)\) and \(x_r(w)=r+\kappa_r w^{-1}+O(w^{-2})\).

For \(|y|>e^{\sigma_F}\), the \(d\) choices \(w^d=y\) give all the roots of \(F(X)=y\) on the exterior branch.
Indeed the rotated values \(x_\infty(\zeta w)\), \(\zeta^d=1\), are distinct for large \(|w|\), and a coincidence would persist locally by simplicity and hence throughout the connected exterior domain.
For \(0<|y|<e^{-\sigma_F}\) take a common multiple \(N\) of the \(m_r\) and write \(y=u^{-N}\).
The \(d\) entries
\[
 x_r(\zeta u^{N/m_r}),\qquad \zeta^{m_r}=1,
\]
are distinct for large \(|u|\) by their constant and first nonconstant terms.
The same simplicity argument gives distinctness for all \(|u|>e^{\sigma_F/N}\).
They exhaust this fiber, including every choice of \(w^{-m_r}=y\) for each \(r\).
These two descriptions give injectivity on each branch and disjointness between branches.
The derivatives never vanish by (4).

<a id="area"></a>
## Area and the first coefficient at each finite pole

Take \(s>\sigma_F\) and \(\Omega_s=\{X\mid e^{-s}<|F(X)|<e^s\}\).
The set is bounded, and the fiber descriptions give the two boundary levels as the disjoint regular simple curves \(x_p(e^{s/e_p+i\theta})\).
Each point of either level is a boundary point by (4) and the nonzero derivative.
On every curve the side of smaller \(|w|\) near the circle maps into \(\Omega_s\).
Thus increasing \(\theta\) orients the full boundary positively, including the clockwise inner curves, as in [C1022 v3](Yin_C_G1022_v3.md#area).

Choose any polynomial primitive \(H\) of \(F'P\) and write \(H(x_p(w))=\sum_l c_{p,l}w^l\).
The [polynomial area calculation in C1022 v5, (6)](Yin_C_G1022_v5.md#area) uses only this boundary description and holomorphy.
With \(dA\) planar area it gives
\[
 0\le\frac1\pi\int_{\Omega_s}|H'(X)|^2\,dA
 =\frac1{2\pi i}\int_{\partial\Omega_s}\overline H\,dH
 =\sum_p\sum_{l\in\mathbb Z}l|c_{p,l}|^2e^{2sl/e_p}.              \tag{5}
\]
Indeed for \(H=u+iv\) integration on the closed curves reduces \((2i)^{-1}\int\overline H\,dH\) to \(\int u\,dv\).
The slice integration in that calculation gives the integral of \(u_xv_y-u_yv_x=|H'|^2\) for \(X=x+iy\).
The Laurent series and their derivatives converge absolutely and uniformly on these circles, so angular integration pairs equal indices.

At infinity the derivative with respect to \(w\) is \(d w^{d-1}P(\psi_F(w))\).
The derivative of a Laurent series has zero coefficient at \(w^{-1}\), so \(p_{-d}=0\).
For \(j<d\) with \(j\ne-d\), comparison at \(w^{d+j-1}\) gives \(c_{\infty,d+j}=d p_j/(d+j)\).
At \(r\) the derivative is \(-m_r w^{-m_r-1}P(x_r(w))\), giving
\[
 H(x_r(w))=H(r)+P(r)w^{-m_r}+O(w^{-m_r-1}).
\]
This coefficient is zero when \(P(r)=0\), and no earlier nonconstant term occurs.
Keeping these coefficients and all positive powers in (5) gives
\[
 e^{-2s}\sum_r m_r|P(r)|^2
 \le d^2\sum_{-d<j<d}\frac{|p_j|^2}{d+j}e^{2s(d+j)/d}.              \tag{6}
\]
Every discarded term on the right of (5) is nonpositive.
Since \((d+j)/d<2\), division by \(d\) and multiplication by \(e^{2s}\) give \(M_F(P)\le e^{6s}R_F(P)\).
Taking \(s\) down to \(\sigma_F\) in the finite bound gives
\[
 M_F(P)\le e^{6\sigma_F}R_F(P).                                     \tag{7}
\]
This passage needs no boundary regularity at the limiting level.

<a id="centers"></a>
## The critical values after quadratic substitution

For \(F=B\), [C1022 v5, (3)](Yin_C_G1022_v5.md#exception) gives monic integral \(Q\) with \(|Q(0)|=1\).
Thus the signed logarithms of the root moduli sum to zero, and \(\sigma_B=2\tau\).
This gives the first inequality of (1).

Let \(|B(a)|=1\).
Each distinct root \(r\) of \(B\) has two distinct nonzero preimages under \(X\mapsto X^2+a\).
At each preimage the derivative \(2X\) is nonzero, so the two corresponding poles of \(B_a+B_a^{-1}\) both have order \(m_r\).
The pole at infinity has order \(2b\).
It follows from the root multiplicities and differentiation that
\[
 G_{B_a}(X)=G_B(X^2+a),\qquad U_{B_a}(X)=XU_B(X^2+a),\qquad
 Q_{B_a}(T)=(T-B(a))Q(T)^2.                                        \tag{8}
\]
Indeed a zero \(\xi\ne a\) of \(U_B\) contributes two preimages with its original multiplicity and common value \(B(\xi)\).
If \(a\) is a zero of \(U_B\) of multiplicity \(h\), the order at zero in \(U_{B_a}\) is \(2h+1\), also valid with \(h=0\) when \(U_B(a)\ne0\).
Thus the additional value has modulus one even when it coincides with another critical value.
The product in (8) gives \(m(Q_{B_a})=2\tau\) and \(\sigma_{B_a}=2\sigma_B=4\tau\), proving the second inequality of (1) by (7).
No integrality of \(a\), \(B_a\) or \(Q_{B_a}\) is needed.

In particular for \(P(X)=XV(X^2)\), \(\deg V<b\), the two preimages have equal squared absolute values of \(P\), giving
\[
 M_{B_a}(P)=\frac1b\sum_r m_r |r-a|\,|V(r-a)|^2.
\]
The exterior branch of the even polynomial \(B_a\) is odd by uniqueness near infinity, since \(-\psi_{B_a}(-w)\) has the prescribed leading term and satisfies the same equation.
Thus only odd indices occur in \(R_{B_a}(P)\) for this test.

<a id="pairs"></a>
## The contribution of a conjugate pair

Assume now \(F\in\mathbb R[X]\).
Write \(P^*(X)=\overline{P(\bar X)}\).
Uniqueness near infinity gives \(\overline{\psi_F(\bar w)}=\psi_F(w)\), so \(P^*(\psi_F(w))\) has coefficients \(\bar p_j\).
Let \(W(X)=F(X)^{1/d}=X+O(1)\) near infinity with the indicated leading term.
Then \(W(\psi_F(w))=w\) by the choice of leading term, and \(W'/W=F'/(dF)\).

For a Laurent series with finitely many positive powers write \([w^k]\) for coefficient extraction.
In a differential \(f(w)\,dw\) the coefficient \([w^{-1}]f\) is preserved by \(w=W(X)\), as in [C1022 v1](Yin_C_G1022_v1.md#change).
Indeed for \(l\ne-1\) the transformed \(w^l\,dw\) is the differential of \(W^{l+1}/(l+1)\), with zero coefficient at \(X^{-1}\), and \(W'/W=X^{-1}+O(X^{-2})\).
Only finitely many terms can contribute.
Applying this to \((PP^*)(\psi_F(w))\,dw/w\) gives
\[
 \begin{aligned}
 |p_0|^2+2\operatorname{Re}\sum_{j=1}^{d-1}p_j\bar p_{-j}
 &= [w^0]\bigl((PP^*)(\psi_F(w))\bigr)\\
 &= [X^{-1}]\left((PP^*)(X)\frac{F'(X)}{dF(X)}\right)\\
 &=\frac1d\sum_r m_r P(r)\overline{P(\bar r)}.
 \end{aligned}                                                       \tag{9}
\]
The first equality uses the upper index bound \(d-1\) in both series.
The last follows from \(F'/F=\sum_r m_r/(X-r)\), since \([X^{-1}]\bigl(A(X)/(X-r)\bigr)=A(r)\) for every polynomial \(A\).

Subtracting the last member of (9) from \(M_F(P)\) cancels the real roots.
For a nonreal pair the multiplicities agree, and the difference from the two terms is \(m_r|P(r)-P(\bar r)|^2/d\).
Subtracting the first member of (9) from \(R_F(P)\) leaves at each \(1\le j<d\), with \(x=j/d\), the expression
\[
 \frac{|p_j|^2}{1+x}+\frac{|p_{-j}|^2}{1-x}-2\operatorname{Re}(p_j\bar p_{-j})
 =\frac{|p_j-(1+x)p_{-j}|^2}{1+x}+\frac{x^2}{1-x}|p_{-j}|^2 .
\]
This proves (2) for complex \(P\).
The right side of the last identity vanishes only if \(p_j=p_{-j}=0\).
A nonconstant \(P\) has a nonzero highest positive coefficient, proving the strict inequality when all roots of \(F\) are real.
For constant \(P\) the two forms coincide for every \(F\).

<a id="real"></a>
## The measure when all roots are real

If every root of \(B\) is real, then at \(z=x+iy\) with \(y\ne0\) the imaginary part of \(B'(z)/B(z)\) is \(-y\sum_r m_r/|z-r|^2\ne0\).
Thus all zeros of \(U_B\) and all roots of \(Q\) are real.
We give the elementary bound needed here using the same product as in [C345 v310](Yin_C_G0345_v310.md#abelian).
For comparison, a stronger height estimate for totally real units other than \(\pm1\) follows from [Sch73, Theorem 2, p. 386, with the 1975 correction, p. 331](../audits/literature/Sch73/Yin_U001.md#linear-height).

Suppose \(\tau>0\).
Remove all factors \(T-1,T+1\) of \(Q\) by monic division, leaving a nonconstant monic integral polynomial \(J\) with \(|J(0)|=1\) and \(m(J)=\tau\).
Writing \(\beta\) for its roots with multiplicity gives
\[
 1\le |J(1)J(-1)|
   =\prod_\beta|\beta^2-1|
   =\prod_\beta\bigl||\beta|-|\beta|^{-1}\bigr|.
\]
The first inequality uses a nonzero integer, and the last equality uses reality and \(\prod_\beta|\beta|=1\).
Some factor is at least one.
For that root put \(v=\max(|\beta|,|\beta|^{-1})\).
Then \(v-v^{-1}\ge1\) gives \(v\ge\varphi\).
The positive and negative parts of the logarithms each sum in absolute value to \(\tau\), so \(\tau\ge\log v\ge\log\varphi\).
This also proves the same alternative whenever all roots of \(Q\) are real.

<a id="powers"></a>
## Powers and the zero measure boundary

For each integer \(q\ge1\) the multiplicities of the roots of \(B^q\) are \(qm_r\).
Consequently
\[
 G_{B^q}=B^{q-1}G_B,\qquad U_{B^q}=U_B,\qquad
 Q_{B^q}(T)=\prod_{U_B(\xi)=0}(T-B(\xi)^q).
\]
The identity \(|\operatorname{Res}(B^q,U_B)|=|\operatorname{Res}(B,U_B)|^q=1\) follows from the root product, and \(m(Q_{B^q})=q\tau\).
The normalized inverse near infinity is unchanged because \(\psi_B\) satisfies the equation for \(B^q\) with leading term \(w\).
The degree bound and the weights in \(R_{B^q}\) use \(qb\).

For \(B=X^b-1\) we have \(U_B=X^{b-1}\), \(Q=(T+1)^{b-1}\) and \(\tau=0\), including \(b=1\).
Write \(P=\sum_{h=0}^{b-1}a_hX^h\).
Averaging over the \(b\)-th roots of unity gives \(M_B(P)=\sum_h|a_h|^2\) since the average of \(r^{h-k}\) vanishes for distinct indices in this range.
At infinity
\[
 \psi_B(w)^h=w^h(1+w^{-b})^{h/b}
            =w^h+(h/b)w^{h-b}+O(w^{h-2b}).
\]
For \(1\le h<b\) the two displayed powers are in the range of \(R_B\), with disjoint indices for different \(h\).
Putting \(x=h/b\), they give the coefficient \(1/(1+x)+x^2/x\) of \(|a_h|^2\).
The constant terms cancel, so
\[
 R_B(P)-M_B(P)=\sum_{h=1}^{b-1}\frac{(h/b)^2}{1+h/b}|a_h|^2.         \tag{10}
\]
For \(P=X\) and \(b\ge2\) this difference is \(1/(b(b+1))\).
Every power \((X^b-1)^q\) still has measure zero for its critical value polynomial and hence allows no excess by (1).

<a id="quartic"></a>
## A positive measure with no excess

Expanding \(D\) gives \(X^4-4X^2-4X-1\).
Its roots are \(-1\) twice and \(1\pm\sqrt2\) once each, and
\[
 D'=4(X+1)(X^2-X-1),\qquad G_D=X+1,\qquad U_D=X^2-X-1.
\]
At either root \(\xi\) of \(U_D\), \(\xi+1=\xi^2\) and \(\xi^2-2\xi-1=-\xi\), so \(D(\xi)=-\xi^5\).
The two roots are \(\varphi,-1/\varphi\), with sum one and product \(-1\).
Since \(\xi^5=5\xi+3\), their fifth powers sum to eleven and have product \(-1\).
Thus
\[
 Q_D(T)=T^2+11T-1,\qquad |\operatorname{Res}(D,U_D)|=1,\qquad
 m(Q_D)=5\log\varphi.
\]
The product of the two values \(D(\xi)\) is \(\operatorname{Res}(U_D,D)\).
Interchanging the monic polynomials reverses every root difference in the product and preserves its absolute value.
The power calculation and (2) now give the first row of (3).

<a id="quadratic"></a>
## An odd weight after the substitution \(X^2\)

Since \(D(0)=-1\), this is (8) with \(B=D\) and \(a=0\).
For \(F_1=D(X^2)\) put \(P_1(X)=XV(X^2)\) with \(V(Y)=Y^3-4Y-6\).
The formula for the finite terms in [the quadratic substitution](#centers) gives a contribution \(2|V(-1)|^2/4=9/2\) at the double root of \(D\).
For \(y_\pm=1\pm\sqrt2\) we have \(y_\pm^2=2y_\pm+1\), so
\[
 V(y_\pm)=y_\pm-4,\qquad
 y_\pm V(y_\pm)^2=y_\pm(17-6y_\pm)=5y_\pm-6 .
\]
Since \(y_-<0<y_+\), their combined contribution is \(5(y_+-y_-)/4=5/\sqrt2\).

To calculate \(R_{F_1}\) write \(\psi_{F_1}(w)=wv(t)\) with \(t=w^{-2}\) and \(v(0)=1\), using oddness of the branch.
Then
\[
 v^8=1+4t^2v^4+4t^3v^2+t^4,\qquad
 w^{-7}P_1(\psi_{F_1}(w))=v^7-4t^2v^3-6t^3v.                      \tag{11}
\]
Only powers through \(t^7\) are needed since \(7-2\cdot8<-8\).
The equation determines each successive coefficient of \(v\) uniquely, with multiplier eight on the left and only earlier coefficients on the right.
Modulo \(t^8\) its solution is \(v=1+u\), where
\[
 u=\tfrac12t^2+\tfrac12t^3+\tfrac14t^4-\tfrac14t^5
   -\tfrac78t^6-\tfrac54t^7 .
\]
Indeed \(u^2=\tfrac14t^4+\tfrac12t^5+\tfrac12t^6\), \(u^3=\tfrac18t^6+\tfrac38t^7\) and \(u^4=0\) modulo \(t^8\).
Substitution gives on both sides of the first equation in (11)
\[
 1+4t^2+4t^3+9t^4+12t^5+14t^6+11t^7\pmod{t^8}.
\]
In the second equation use \(v^7=1+7u+21u^2+35u^3\) and \(v^3=1+3u+3u^2+u^3\) to obtain
\[
 w^{-7}P_1(\psi_{F_1}(w))
 =1-\tfrac12t^2-\tfrac52t^3+t^4-\tfrac14t^5-\tfrac14t^6-\tfrac18t^7
   +O(t^8).
\]
Thus the nonzero indices in the sum are \(7,3,1,-1,-3,-5,-7\), in that order, and
\[
 R_{F_1}(P_1)=\frac8{15}+\frac2{11}+\frac{50}9+\frac87
                  +\frac1{10}+\frac16+\frac18
             =\frac{216361}{27720}<\frac{79}{10}.
\]
Since \(5/\sqrt2>7/2\), the finite sum exceeds eight and the ratio exceeds \(80/79>101/100\).

<a id="degrees"></a>
## Keeping the same ratio in unbounded degree

For \(F_n=D(X^{2n})\) no root is zero.
Every root of \(D\) gives \(2n\) distinct roots with the same multiplicity, so
\[
 G_{F_n}(X)=G_D(X^{2n}),\quad U_{F_n}(X)=X^{2n-1}U_D(X^{2n}),\quad
 Q_{F_n}(T)=(T+1)^{2n-1}Q_D(T)^{2n}.
\]
The derivative gives the displayed \(U_{F_n}\), and each zero of \(U_D\) is nonzero and has \(2n\) preimages.
The critical point at zero has value \(-1\).
Thus \(U_{F_n}\) is integral, \(|\operatorname{Res}(F_n,U_{F_n})|=|Q_{F_n}(0)|=1\), and the root formula gives \(m(Q_{F_n})=10n\log\varphi\).

Now \(F_n(X)=F_1(X^n)\) and \(P_n(X)=P_1(X^n)\).
Each root of \(F_1\) gives \(n\) roots of \(F_n\) with the same multiplicity and weight value, so the factor \(n\) cancels in \(M_{F_n}(P_n)\).
Near infinity
\[
 \psi_{F_n}(w)^n=\psi_{F_1}(w^n),
\]
since both sides solve \(F_1(Y)=w^{8n}\) with \(Y/w^n\to1\), which selects the unique root near one after scaling by \(w^n\).
The Laurent coefficients for \(P_n\) therefore occur at indices \(nj\) with exactly the coefficients for \(P_1\) at \(j\).
The range \(-8n<nj<8n\) and weights \(1/(1+nj/(8n))\) give \(R_{F_n}(P_n)=R_{F_1}(P_1)\).
This proves (3).

<a id="scope"></a>
## What a uniform excess would imply

For nonzero \(P\), a ratio \(M_B(P)/R_B(P)\ge1+\delta\) with \(\delta>0\) would give \(\tau\ge\log(1+\delta)/12\) by (1).
The corresponding bound for \(B_a\) is \(\tau\ge\log(1+\delta)/24\).
Equation (2) applies to \(B_a\) when its coefficients are real.
For complex \(a\) with \(|B(a)|=1\) the area estimate and (8) still apply.

The first row of (3) supplies positive measures in unbounded degree for which every allowed complex weight on the original branches fails to give a strict excess.
This obstruction concerns the coefficients retained in (6).
The examples in that row already have a separate positive lower bound.
The second row exhibits an excess after substitution, and the measures in that row grow with \(n\).
It remains open here whether a fixed \(\delta>0\) works for all sufficiently small positive \(\tau\) with some choice of center and weight.
These calculations give neither a gap for the entire exceptional family nor a representation of arbitrary small positive Mahler measures by that family.

## Assessment history

### Decision several-exterior-powers

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:11 |
| status | proved |
| reason | I accept (1) through (11), the examples and their stated limitations after R3200 and R3201. The finite boundary contributions come from the same polynomial primitive used at infinity. The conjugate-pair identity excludes an excess on the real-rooted family at every permitted degree. The quadratic substitution preserves the exact critical value cost up to the factor two, including a coincident value at the new center. The real-rooted example and the example with strict excess do not have shrinking positive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v7](#statement) | Area bounds at complex centers, the real-rooted obstruction and an explicit positive excess after a quadratic substitution. |
| argument | [Complex inverse branches](#branches) | Continuation, normalization and exhaustion of the fibers. |
| argument | [Polynomial weights](#area) | All positive powers and the first finite coefficients on disjoint branches. |
| argument | [Complex centers](#centers) | Additional critical value, coincidences and multiplicity. |
| argument | [Pairing conjugates](#pairs) | Polynomial residues and the exact sum of squares. |
| argument | [Real critical values](#real) | An elementary lower bound for real units. |
| argument | [Powers and roots of unity](#powers) | Preservation and slack on the zero boundary. |
| argument | [Quartic example](#quartic) | Unit resultant and the two critical values. |
| argument | [Odd polynomial weight](#quadratic) | Explicit coefficients and a strict excess. |
| argument | [Unbounded degrees](#degrees) | Preservation of the ratio under the indicated compositions. |
| argument | [Consequences](#scope) | Scope of the examples and the conditional criterion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#exception) | The exceptional map and its remaining unit polynomial. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#branches) | Inverse branches at the poles as a model for the complex versions. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Comparing polynomials on a disk. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#area) | Orientation of the boundary components. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#area) | Weighted area with several poles. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#change) | Changing the variable in a coefficient at infinity. |
| support | [C1022 v6](Yin_C_G1022_v6.md#statement) | Original obstruction with one positive power. |
| support | [C1022 v6](Yin_C_G1022_v6.md#equality) | The limiting comparison for linear combinations. |
| support | [C345 v310](Yin_C_G0345_v310.md#abelian) | Related real unit estimate. |
| support | [Sch73](../audits/literature/Sch73/Yin_U001.md#linear-height) | Comparison with the stronger bound for a totally real unit. |
| review | [R3200](../audits/reviews/Yin_R_G3200_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3201](../audits/reviews/Yin_R_G3201_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-several-exterior-powers)
