---
author: Yin
---

# Critical values of rational functions with unit resultant and several poles

<a id="origin"></a>
## The contribution of the finite poles

I proposed this project deduction as a strategy delegate for Sheng Yin on 1 January 2027 UTC and developed the proof draft under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [construction in S86](../strategies/Yin_S_G0086.md#mechanism) takes the complete list of finite critical values and lifts each value \(y\) by \(z+z^{-1}=y\).
The [polynomial calculation](Yin_C_G1022_v1.md#statement) uses one inverse branch at infinity, and the [simultaneous area estimate](Yin_C_G1022_v2.md#operator) compares several powers of that branch.
Here the denominator of a rational function gives a logarithmic area integral with a boundary component for every pole.
The unit resultant cancels the constant terms from all finite poles together.
This leaves an estimate for the first coefficient at infinity where the denominator differs from a power of the exterior parameter.

<a id="statement"></a>
## A lower bound in terms of the two degrees

Take monic \(A,B\in\mathbb Z[X]\) with
\[
 a=\deg A>b=\deg B\ge1,\qquad n=a-b,\qquad
 |\operatorname{Res}(A,B)|=1,\qquad f=A/B.
\]
Use the [resultant convention recorded for JT26, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), with roots counted with multiplicity.
Let \(G=\gcd(B,B')\) be monic, \(S=B/G\), and \(\ell=\deg S\).
Define
\[
 W=\frac{A'B-AB'}G,\qquad c=\operatorname{cont}W>0,\qquad H=W/c,
 \qquad h=a+\ell-1.
\]
Here the content is the positive greatest common divisor of the coefficients.
Let \(D(Y)\) be the primitive part with positive leading coefficient of \(\operatorname{Res}_X(A-YB,W)\), and put
\[
 P(z)=z^hD(z+z^{-1}),\qquad \mu=m(P),\qquad
 \rho(y)=\log\max_{z+z^{-1}=y}|z|.
\]
We use the [natural logarithm and Haar probability measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(F(z)=u\prod_i(z-z_i)\) we use the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope)
\[
                 m(F)=\log|u|+\sum_i\log\max(1,|z_i|)
\]
derived there from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the unit circle.

The polynomial \(D\) has degree \(h\) and its roots are all finite critical values of \(f\).
A point of local degree \(d\) above a finite value contributes \(d-1\) copies of that value.
The polynomial \(P\) is reciprocal of degree \(2h\), with
\[
 \begin{aligned}
 L&=\operatorname{lc}P=\operatorname{lc}D
       =(n/c)^n|\operatorname{Res}(H,B)|,\\
 \mu&=\log L+\sum_{H(\xi)=0}\rho(f(\xi)).
 \end{aligned}                                                       \tag{1}
\]
Every sum or product over polynomial roots below counts multiplicities unless we specify distinct roots.

If \(L>1\), then \(\mu\ge\log2\).
If \(L=1\), then \(c=n\), both \(A'/n\) and \(B'/n\) are integral polynomials, and \(k=b/n\) is a positive integer.
In this case
\[
 \boxed{\quad \mu\ge\frac{1}{4k(k+1)}
             \quad\text{unless}\quad k=1,\quad A=B^2+1 .\quad}        \tag{2}
\]
In the exceptional case with \(L=1\), set \(U=B'/(nG)\) and \(Q(T)=\operatorname{Res}_X(U,T-B)\).
Then \(Q\) is monic integral with constant term of absolute value one and
\[
                              \mu=2m(Q).                              \tag{3}
\]
If \(B\) has only one distinct root and \(L=1\), then \(k=1\) and either \(\mu\ge1/8\) or \(A=B^2+1\) and \(\mu=0\).

For prescribed monic \(B\) of positive degree and prescribed \(n\ge1\), a monic \(A\) of degree \(b+n\) with unit resultant and \(L=1\) exists exactly when
\[
       U=\frac{B'}{nG}\in\mathbb Z[X],\qquad
                      |\operatorname{Res}(U,B)|=1.                   \tag{4}
\]
Under (4) one can take \(A=X^nB+1\).

<a id="elimination"></a>
## Primitive elimination and the leading coefficient

Write \(B=\prod_r(X-r)^{m_r}\) over its distinct roots.
Then \(G=\prod_r(X-r)^{m_r-1}\) and \(S=\prod_r(X-r)\).
Indeed differentiation lowers the multiplicity at a root by one in characteristic zero.
The monic gcd over \(\mathbb Q\) has the same factorization by the polynomial division algorithm.
Both factors of \(B=GS\) are integral by [Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
In detail, scaling the monic rational factors to primitive integral polynomials with positive leading coefficients gives a primitive product equal to a positive integral multiple of \(B\).
Its content forces this multiple and both leading coefficients to be one.
Division by the monic \(G\) also gives \(B'/G\in\mathbb Z[X]\).

We have \(W=A'S-A(B'/G)\), of degree \(h\) and leading coefficient \(a-b=n\).
In particular \(c\mid n\).
Differentiating the product for \(B\) gives \(B'/G=\sum_r m_r S(X)/(X-r)\).
At a finite pole \(r\) this quotient has value \(m_r S'(r)\), so
\[
            W(r)=-m_r A(r)S'(r)\ne0
\]
since the unit resultant excludes common roots and \(S\) has simple roots.
Away from these poles, \(f'=GW/B^2\).
Thus the multiplicity of a zero \(\xi\) of \(H\) is the order of \(f(X)-f(\xi)\) at \(\xi\) minus one.
The point at infinity is a pole of order \(n\), so this accounts for every critical point with finite value.

We adapt the [primitive determinant calculation for a polynomial](Yin_C_G1022_v1.md#content).
For a monic polynomial \(M\) of degree \(d\), the determinant of multiplication by a polynomial \(J\) modulo \(M\) is \(\operatorname{Res}(M,J)\).
To see this over a splitting field, list the roots \(u_1,\ldots,u_d\) of \(M\) and take the basis \(\prod_{i=1}^{j}(X-u_i)\) for \(0\le j<d\).
Multiplication by \(X\) is triangular with diagonal \(u_1,\ldots,u_d\), so the determinant for \(J\) is \(\prod_i J(u_i)\).
The matrix in the ordinary power basis is defined over the coefficient ring by monic division, and its entries commute with reduction modulo any prime.
In particular the unit resultant makes multiplication by \(A\) modulo \(B\) and by \(B\) modulo \(A\) invertible over \(\mathbb Z\) by the adjugate formula.
The reductions of \(A,B\) remain coprime at every prime.

Apply the determinant calculation to \(M=A-YB\) and \(J=H\).
For a prime \(p\), the reduction of \(H\) is nonzero by primitivity, even if its degree drops.
Any root of that reduction is algebraic over \(\mathbb F_p\).
For such a root to satisfy \(A-YB=0\) over an algebraic closure of \(\mathbb F_p(Y)\), both reduced polynomials \(A,B\) would have to vanish there, since \(Y\) is transcendental.
Hence the reduction of \(H\) is invertible modulo \(A-YB\) over \(\mathbb F_p(Y)\), and the determinant is nonzero modulo \(p\).
This proves primitivity in \(\mathbb Z[Y]\).
Using \(W\) in place of \(H\) multiplies the determinant by \(c^a\).

Reversing the order of the two polynomials in the root product contributes the sign \((-1)^{ah}\), one minus sign for each pair of roots.
Consequently
\[
 \operatorname{Res}_X(A-YB,H)
   =(-1)^{ah}(n/c)^a\prod_{H(\xi)=0}\bigl(A(\xi)-YB(\xi)\bigr).
\]
Every \(B(\xi)\) is nonzero, so the degree in \(Y\) is \(h\).
The absolute leading coefficient is
\[
       (n/c)^a\prod_{H(\xi)=0}|B(\xi)|
        =(n/c)^{a-b}|\operatorname{Res}(H,B)|.
\]
After the sign choice in \(D\), the lift is \(P(z)=L\prod_{H(\xi)=0}(z^2-f(\xi)z+1)\).
The two roots of each quadratic have product one, hence their combined contribution to the root sum is \(\rho(f(\xi))\).
This proves (1).

<a id="denominator"></a>
## When the critical value polynomial is monic

The two factors of \(L\) in (1) are positive integers.
Thus \(L=1\) forces \(c=n\) and \(|\operatorname{Res}(H,B)|=1\).
In particular \(A'B-AB'=nGH\).
For \(n>1\), reduce this identity modulo \(n\) and then modulo \(A\).
Multiplication by \(B\) is invertible in this quotient by the determinant calculation, so \(A'\) vanishes there.
As \(\deg A'<a\), monic division shows that all coefficients of \(A'\) vanish modulo \(n\).
Reduction modulo \(n\) and then \(B\) gives the same conclusion for \(B'\) using invertibility of \(A\).
For \(n=1\) the divisibility holds directly.
The leading coefficient of \(B'\) gives \(n\mid b\), and division of \(B'/n\) by the monic \(G\) gives \(U\in\mathbb Z[X]\).

Now \(H=(A'/n)S-AU\) has value \(-A(r)U(r)\) at each distinct root \(r\) of \(B\).
Taking the absolute product with multiplicities gives
\[
       |\operatorname{Res}(H,B)|
       =|\operatorname{Res}(A,B)|\,|\operatorname{Res}(U,B)|
       =|\operatorname{Res}(U,B)|.
\]
This proves necessity in (4).
Conversely, assume (4) and take \(A=X^nB+1\).
It is monic of degree \(a\) and \(A(r)=1\) at every root of \(B\).
Direct differentiation gives
\[
                  W/n=X^{n-1}B^2/G-U .
\]
This is monic integral, so \(c=n\), and its values at the roots of \(B\) are \(-U(r)\).
Equation (1) gives \(L=1\).

<a id="branches"></a>
## Inverse functions at all the poles

Write \(e_p\) for the pole order at \(p\), so \(e_\infty=n\) and \(e_r=m_r\) at the distinct finite poles.
Write \(J(v)=v+v^{-1}\) for \(v\ne0\).
For \(y=J(v)\) with \(|v|\ge1\) one has
\[
 |y-2|+|y+2|=\frac{|v-1|^2+|v+1|^2}{|v|}
             =2(|v|+|v|^{-1}).
\]
Thus \(\rho\) is continuous and tends to infinity as \(|y|\) tends to infinity.
For \(\rho(y)>0\) there is exactly one \(v\) with \(J(v)=y\) and \(|v|>1\).
By (1), every critical value with finite modulus has \(\rho\le\mu\).

We construct a holomorphic function \(x_p\) for each pole on \(|w|>\exp(\mu/e_p)\) such that
\[
                  f(x_p(w))=J(w^{e_p}).                              \tag{5}
\]
The following continuation argument extends the [inverse construction at infinity](Yin_C_G1022_v1.md#branch) to poles of different orders.
Put \(t=1/w\).
At infinity set \(x_\infty(w)=V/t\) and use the polynomial equation in \(t,V\)
\[
            t^a A(V/t)-(1+t^{2n})t^b B(V/t)=0 .
\]
At \(t=0\) the left side is \(V^a-V^b\), with simple root \(1\).
At \(r\) set \(e=m_r\), write \(B(X)=(X-r)^e B_r(X)\) and use \(x_r(w)=r+tV\).
After division by \(t^e\) in \(t^e A(r+tV)-(1+t^{2e})B(r+tV)=0\), the equation is
\[
            A(r+tV)-(1+t^{2e})V^e B_r(r+tV)=0 .
\]
Choose any root \(\kappa_r\) of \(\kappa_r^e=A(r)/B_r(r)\).
It is nonzero and simple in the equation at \(t=0\).

For \(0<|t|<\exp(-\mu/e_p)\) the polynomial in \(V\) in either construction has degree \(a\).
Its roots are simple because the affine change of variable is invertible there and a multiple root of \(A-J(t^{-e_p})B\) would give a critical value with \(\rho=e_p\log(1/|t|)>\mu\).
Let \(F(t,V)\) denote the polynomial on the left in the relevant construction.
At any parameter \(t_0\) and simple root in use, take a small positively oriented circle \(\Gamma\) enclosing just that root, with no zeros on the circle.
For nearby \(t\), the supremum of \(|F(t,V)-F(t_0,V)|\) on \(\Gamma\) is less than the positive minimum of \(|F(t_0,V)|\) there.
The [disk comparison in Sha23, Corollary 7.44, pp. 83–84](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives one enclosed root counted with multiplicity.
As in the [local contour calculation](Yin_C_G1020_v4.md#motion), this root is
\[
            \frac{1}{2\pi i}\int_\Gamma
              V\,\frac{\partial_V F(t,V)}{F(t,V)}\,dV .
\]
Indeed factoring in \(V\) gives the sum of the enclosed roots, and the denominator stays away from zero on the fixed circle, giving holomorphic dependence on \(t\).

Start at the chosen simple root at zero and follow it along the straight segment to each parameter of the disk.
The first neighborhood comes from the chosen root at zero.
On the rest of the segment every parameter has a neighborhood with all \(a\) roots separated and holomorphic.
A finite subdivision subordinate to these neighborhoods continues the chosen root by matching at each join, uniquely by local separation.
The same subdivision and matches work on all segments with sufficiently close endpoints, since successive local roots agree near each join.
The endpoint value therefore defines a holomorphic function throughout the disk.
This proves (5) with
\[
        x_\infty(w)=w+O(1),\qquad
        x_r(w)=r+\kappa_r w^{-1}+O(w^{-2}).
\]

To compare the different poles let \(N\) be a common multiple of the \(e_p\).
For \(|u|>\exp(\mu/N)\), all the values
\[
          x_p(\zeta u^{N/e_p}),\qquad \zeta^{e_p}=1,                  \tag{6}
\]
solve \(f(X)=J(u^N)\).
There are \(\sum_p e_p=n+b=a\) entries, distinct for large \(|u|\) by their expansions at the poles.
Any coincidence would persist locally by simplicity and hence throughout the connected exterior domain, since the coincidence set is also closed there.
Thus (6) exhausts the fiber with distinct entries.
Every \(y\) with \(\rho(y)>\mu\) is \(J(u^N)\) for such a choice of \(u\).
If \(x_p(w)=x_{p'}(w')\), then \(w^{e_p}=(w')^{e_{p'}}\) by uniqueness of the exterior root of the reciprocal quadratic.
Using one \(N\)-th root of this common power in (6) forces the same pole and the same \(w\).
This gives injectivity and disjoint images.
Differentiating (5) shows \(x_p'(w)\ne0\) since \(e_p w^{e_p-1}(1-w^{-2e_p})\ne0\).

<a id="area"></a>
## Logarithmic area of the denominator

For \(s>\mu\), the open set
\[
            \Omega_s=\{X\in\mathbb C:B(X)\ne0,\ \rho(f(X))<s\}
\]
is bounded and its closure avoids the finite poles, by the divergence of \(\rho(f(X))\) at every pole including infinity.
Put \(R_p=\exp(s/e_p)\).
By (5) and (6), the whole level \(\rho(f(X))=s\) consists of the pairwise disjoint simple regular curves \(x_p(R_p e^{i\theta})\).
Near each circle the side \(|w|<R_p\) maps to \(\Omega_s\) and the side \(|w|>R_p\) maps outside its closure.
Thus these curves constitute the boundary and increasing \(\theta\) gives positive boundary orientation on every component, since a holomorphic map with nonzero derivative preserves the side on the left.

On the exterior domain of \(x_p\) write
\[
 \begin{aligned}
 B(x_p(w))&=\eta_p w^{q_p}
            \exp\left(\sum_{j\ge1}d_{p,j}w^{-j}\right),\\
 (\eta_\infty,q_\infty)&=(1,b),\qquad
               (\eta_r,q_r)=(A(r),-m_r).
 \end{aligned}                                                       \tag{7}
\]
The first leading term follows from monicity, and the finite ones follow from (5) by writing \(B(x_r(w))=A(x_r(w))/J(w^{m_r})\) near infinity.
After dividing by the indicated leading term, the quotient as a function of \(t=1/w\) extends to the disk with value one at zero and has no zero there, since (5) takes finite values.
Integrating the Taylor series of its logarithmic derivative with zero integration constant gives the logarithm in (7).
Exponentiating recovers the quotient by equality of logarithmic derivatives and the value at zero.

For comparison, [Hay59, Part III, §3.1, pp. 74–77](../audits/literature/Hay59/readme.md#area) computes area by angular orthogonality for a univalent Laurent series.
We derive the identity for the logarithmic derivative directly on \(\Omega_s\), allowing \(B\) to take the same value at several points.
Write \(X=x+iy\), \(v=\log|B(X)|\) and \(dA_X=dx\,dy\).
Near the closure of \(\Omega_s\), local holomorphic logarithms of \(B\) give
\[
 d\arg B=\operatorname{Im}\bigl((B'/B)\,dX\bigr)
          =-v_y\,dx+v_x\,dy,\qquad
 v_{xx}+v_{yy}=0,\qquad v_x^2+v_y^2=|B'/B|^2.
\]
The differential is single valued even when the argument changes by a multiple of \(2\pi\) around a curve.
We obtain
\[
 \int_{\partial\Omega_s} v\,d\arg B
    =\int_{\Omega_s}\bigl(\partial_x(vv_x)+\partial_y(vv_y)\bigr)\,dA_X
    =\int_{\Omega_s}|B'/B|^2\,dA_X.                                  \tag{8}
\]
For the first equality, on each horizontal slice the right endpoints contribute \(vv_x\) and the left endpoints contribute \(-vv_x\) to the integral with respect to \(dy\).
Their difference integrates \(\partial_x(vv_x)\) over the intervals of the slice.
On vertical slices the upper endpoints contribute \(vv_y\) and the lower endpoints contribute \(-vv_y\) from the term \(-vv_y\,dx\).
This gives the integral of \(\partial_y(vv_y)\).
As in the [polynomial area calculation](Yin_C_G1022_v1.md#area), both coordinates of each simple closed analytic curve are nonconstant.
Their derivatives have only finitely many zeros on the parameter circle, so splitting into monotone arcs justifies the slice integrals outside finitely many exceptional levels.
The last equality in (8) follows by expansion and harmonicity of \(v\).

On the circle for \(p\) put \(u_j(\theta)=\operatorname{Re}(d_{p,j}R_p^{-j}e^{-ij\theta})\).
The series in (7) and its derivative converge absolutely and uniformly on this circle since \(s>\mu\).
Along the curve we have
\[
 v=\log|\eta_p|+q_p s/e_p+\sum_{j\ge1}u_j,\qquad
 \frac{d\arg B}{d\theta}=q_p-\sum_{j\ge1}j u_j .
\]
Each \(u_j\) has zero integral, and distinct indices are orthogonal on \(0\le\theta\le2\pi\).
The integral of \(u_j^2\) is \(\pi|d_{p,j}|^2R_p^{-2j}\).
Thus the contribution to (8) is
\[
      2\pi q_p(\log|\eta_p|+q_p s/e_p)
      -\pi\sum_{j\ge1}j|d_{p,j}|^2e^{-2js/e_p}.
\]
The two sums of constant quantities are
\[
 \sum_p q_p\log|\eta_p|
   =-\sum_r m_r\log|A(r)|=-\log|\operatorname{Res}(B,A)|=0,
 \qquad
 \sum_p q_p^2/e_p=b^2/n+\sum_r m_r=b^2/n+b.
\]
Combining all components gives the identity
\[
 \boxed{\quad
   \frac1\pi\int_{\Omega_s}|B'/B|^2\,dA_X+
    \sum_p\sum_{j\ge1}j|d_{p,j}|^2 e^{-2js/e_p}
       =2s(b^2/n+b).\quad}                                           \tag{9}
\]

<a id="coefficient"></a>
## The first discrepancy at infinity

Assume \(L=1\), so \(k=b/n\) is a positive integer.
Put \(C_0=2\), \(C_1(Y)=Y\), \(C_{i+1}(Y)=YC_i(Y)-C_{i-1}(Y)\) for \(i\ge1\).
Induction gives \(C_i(J(v))=v^i+v^{-i}\) and \(C_i\) is monic integral of degree \(i\) for \(i\ge1\).
Consider the polynomial
\[
             E=B^k C_k(A/B)-B^{k+1}-B^{k-1}\in\mathbb Z[X].
\]
The summand \(A^k\) in \(B^k C_k(A/B)\) has degree \(ka=(k+1)b\).
Every lower power \((A/B)^i\) gives degree \(ka-(k-i)n\) after multiplication by \(B^k\).
The leading terms of \(A^k\) and \(B^{k+1}\) cancel.
For \(k\ge2\) reduction modulo \(B\) gives \(E\equiv A^k\), a unit modulo \(B\), so \(E\ne0\).
For \(k=1\) we have \(E=A-B^2-1\).

Suppose \(E\ne0\) and put \(\alpha=\operatorname{lc}E\) and \(j=(k+1)b-\deg E\).
Then \(1\le j\le nk(k+1)\).
Since \(E\) is an integral polynomial in \(A,B\), each coefficient of \(E'\) is divisible by \(n\).
In particular \(n\mid\alpha\deg E\), also when \(E\) is constant.
Since \(n\mid b\), we get \(n\mid j\alpha\), whence
\[
                         j|\alpha|^2\ge n .                          \tag{10}
\]

Write \(V=B(x_\infty(w))\), so \(V/w^b\to1\).
At this inverse branch we have the exact identity
\[
 \frac{E(x_\infty(w))}{V^k}
   = w^b+w^{-b}-V-V^{-1}
   =(w^b-V)\bigl(1-w^{-b}V^{-1}\bigr).
\]
Here (5) gives \(C_k(f(x_\infty(w)))=w^{nk}+w^{-nk}\).
The left side has leading term \(\alpha w^{b-j}\) since \(x_\infty(w)/w\to1\), and the last factor tends to one.
Thus \(V/w^b=1-\alpha w^{-j}+O(w^{-j-1})\).
Its logarithm in (7) has first nonzero coefficient \(d_{\infty,j}=-\alpha\).

Keep this one term in (9) and use (10) to obtain, for every \(s>\mu\),
\[
 n e^{-2sk(k+1)}
   \le j|\alpha|^2e^{-2js/n}
   \le 2s n k(k+1).
\]
Taking \(s\) down to \(\mu\) uses only the two outer expressions.
For \(t=2\mu k(k+1)\) this gives \(e^{-t}\le t\).
Since \(e^{-t}\ge1-t\), we have \(t\ge1/2\), proving (2).

<a id="exception"></a>
## The identity \(f=B+B^{-1}\)

For \(L=1\) and \(E=0\) we have \(k=1\), \(b=n\), \(A=B^2+1\) and
\[
                    H=(B^2-1)U,\qquad U=B'/(nG).
\]
By (4), \(U\) is integral and has unit resultant with \(B\).
Its degree is \(\ell-1\) and leading coefficient \(b/n=1\), so \(U=1\) if \(\ell=1\).
The polynomial \(Q(T)=\prod_{U(\xi)=0}(T-B(\xi))\) is monic integral by the determinant calculation, with \(|Q(0)|=1\) by (4).
For \(U=1\) this product is one.

The roots of \(B-1\) and \(B+1\) contribute the values \(2\) and \(-2\), respectively, each \(b\) times.
For every \(\xi\) with \(U(\xi)=0\), the two lifted roots are \(B(\xi)\) and \(B(\xi)^{-1}\).
This gives
\[
 P(z)=(z-1)^{2b}(z+1)^{2b}
       \prod_{U(\xi)=0}(z-B(\xi))(z-B(\xi)^{-1})
\]
with both contributions retained when \(U\) and \(B^2-1\) share a root.
The logarithms of \(|B(\xi)|\) sum to zero since \(|Q(0)|=1\).
Hence
\[
             \mu=\sum_{U(\xi)=0}\bigl|\log|B(\xi)|\bigr|
                =2\sum_{U(\xi)=0}\log\max(1,|B(\xi)|)=2m(Q),
\]
proving (3).

<a id="checks"></a>
## A single finite pole and a denominator with two roots

If \(B=(X-r)^b\), then \(S=X-r\) and \(W(r)=-bA(r)\).
The unit resultant gives \(|A(r)|^b=1\).
Equation (1) becomes
\[
                           L=(n/c)^n(b/c)^b .
\]
Here \(c\mid b\) because \(r\) is an integer and \(A(r)=\pm1\).
Indeed the coefficient of degree \(b-1\) makes \(r\) rational, and a rational root of a monic integral polynomial is integral by clearing its reduced denominator.
Thus \(L=1\) forces \(c=n=b\).
The exceptional case then gives zero measure by (3), as realized by \(B=X^n\) and \(A=X^{2n}+1\).

The condition \(c=n\) alone allows a large leading coefficient.
For every \(n\ge1\), taking \(A=X^{3n}+1\), \(B=X^{2n}\) gives \(W=n(X^{3n}-2)\), \(c=n\) and \(L=4^n\).
At the roots of \(H\), the numbers \(v=X^n\) satisfy \(v^3=2\), with \(n\) preimages per value, and \(f(X)=v+v^{-2}=3v/2\).
Consequently \(D(Y)=(4Y^3-27)^n\), recording the full leading coefficient even after the content of \(W\) has been removed.

For \(B=X^n(X-1)^n\) one has \(G=X^{n-1}(X-1)^{n-1}\), \(U=2X-1\), and the values of \(U\) at \(0,1\) are \(-1,1\).
Thus (4) holds with \(k=2\) for every \(n\).
The numerator \(X^nB+1\) gives \(L=1\) and (2) gives \(\mu\ge1/24\).

<a id="scope"></a>
## Scope for Lehmer's problem

The construction starts with the coefficients of \(A,B\).
A sequence with \(0<\mu\to0\) would give integer polynomials of arbitrarily small positive total logarithmic measure.
On the nonexceptional members of any such sequence, (1) and (2) force (4) eventually and \(k\to\infty\) if there are infinitely many such members.
Condition (4) alone controls the leading coefficient for a suitable numerator and gives no upper estimate for the sum in (1).
Along any infinite exceptional subsequence with \(L=1\), equation (3) requires \(0<m(Q)\to0\).
The argument gives no bound independent of \(k\) in (2), no positive gap for the remaining \(Q\) in (3), and no representation of arbitrary shrinking records by these rational functions.
The estimate concerns the full output with multiplicities and leaves the measures of individual factors open.

## Assessment history

### Decision critical-values-at-all-poles

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:30 |
| status | proved |
| reason | I accept (1) through (4) after R3178 and R3179. Removing the pole factors before primitive elimination preserves the finite ramification multiplicities. On the disjoint pole branches the unit resultant cancels the leading logarithmic terms in the area identity. The first unmatched coefficient forces an integral cost. The quantitative gap depends on the ratio of degrees and the exceptional case retains its separate polynomial of critical values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v3](#statement) | Full elimination for a rational function with unit resultant, the degree-ratio bound and its arithmetic exception. |
| argument | [Finite critical values](#elimination) | Content, pole factors and exact leading coefficient. |
| argument | [Denominator condition](#denominator) | Integrality and both directions of the existence test. |
| argument | [Inverse branches](#branches) | Coordinates and exhaustion over the exterior. |
| argument | [Logarithmic area](#area) | Boundary orientations, leading terms and coefficients. |
| argument | [First discrepancy](#coefficient) | The integral coefficient and quantitative gap. |
| argument | [Reciprocal sum](#exception) | Identification and measure of the exceptional output. |
| argument | [Examples](#checks) | Endpoint cases and arithmetic checks. |
| argument | [Limitations](#scope) | Implications for a candidate sequence and the open cases. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and monic division. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#content) | Earlier primitive elimination for the polynomial case. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#branch) | Exterior continuation argument. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#area) | Boundary integration with polynomial weights. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | The local disk comparison for an inverse branch. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#motion) | The local coefficient integral. |
| support | [Hay59](../audits/literature/Hay59/readme.md#area) | Area calculation by orthogonality for a univalent branch. |
| support | [C1022 v1](Yin_C_G1022_v1.md#statement) | Earlier polynomial test. |
| support | [C1022 v2](Yin_C_G1022_v2.md#operator) | The simultaneous area comparison. |
| review | [R3178](../audits/reviews/Yin_R_G3178_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3179](../audits/reviews/Yin_R_G3179_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-critical-values-at-all-poles)
