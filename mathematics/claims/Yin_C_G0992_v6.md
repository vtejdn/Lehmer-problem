---
author: Yin
---

# Negative Fourier weights of power traces lifted modulo \(5^d\)

<a id="origin"></a>
## How many negative weights must a lift have?

On 30 December 2026 UTC I proposed this calculation as a strategy delegate for Sheng Yin and developed the proof under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
In the [three-choice problem of C992 v1](Yin_C_G0992_v1.md#limits) the number of exterior eigenvalues equals the number of negative Fourier weights.
The [integral moment estimate](Yin_C_G0992_v1.md#mass) bounds this count below in terms of the measure of the original polynomial.
The phase \(\exp(2\pi i t_n/5^d)\) of the \(n\)-th power trace is independent of the chosen representative.
We use its autocorrelation on selected progressions to obtain an exponential bound in the degree \(d\).

The argument extends the [calculation for irreducible reduction in C147 v190](Yin_C_G0147_v190.md#variation), checked at that scope in [R1464](../audits/reviews/Yin_R_G1464_v1.md#finding).
The [discriminant estimate in C992 v4](Yin_C_G0992_v4.md#depth) controls the loss from repeated reduction.
A cubic identity for the three choices then gives large individual samples with negative sign.

<a id="statement"></a>
## The phases on progressions and the signed samples

Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(Q(X)=c\prod_i(X-\alpha_i)\), with \(c\ne0\) and roots counted with multiplicity, we use probability arclength \(\nu\) on the unit circle and write
\[
 m(Q)=\int\log|Q|\,d\nu=\log|c|+\sum_i\log\max(1,|\alpha_i|).
\]
Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of degree \(d=2g\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Assume \([\mathbb Q(\alpha^j):\mathbb Q]=d\) for each root \(\alpha\) of \(P\) and every integer \(j\ge1\).
These hypotheses hold eventually on every shrinking sequence of [strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records), by the reduction checked in [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
A strict record attains the least positive measure among all nonzero integer polynomials through degree \(d\) and improves strictly on the minimum through degree \(d-1\).
Along a shrinking sequence \(\mu\to0^+\) and \(d\to\infty\).

Let \(t_n=\sum_{P(\alpha)=0}\alpha^n\) for \(n\in\mathbb Z\), let \(D=5^d\) and let \(T=N5^a\), with \(5\nmid N\), be the least positive period of \(t_n\bmod D\).
For an odd positive integer \(q\), write \(\langle c\rangle_q\) for the representative of an integer \(c\) in \([-(q-1)/2,(q-1)/2]\).
Choose integers
\[
 r_{n+T}=r_n=r_{-n},\qquad r_0=d,\qquad
 r_n\in\langle t_n\rangle_D+D\{-1,0,1\}\quad(T\nmid n).
\]
Thus \(y_n=r_n/D\) satisfies \(|y_n|\le3/2\) and \(e(y_n)=e(t_n/D)\), where \(e(x)=\exp(2\pi i x)\).

Write \(\boldsymbol\mu_m\) for the group of \(m\)-th roots of unity.
For an \(m\)-periodic sequence \(f\) use the [finite Fourier convention of San20, arXiv v5, §1, pp. 1–2](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) with character \(j\mapsto\xi^{-j}\) so that
\[
 \widehat f(\xi)=\frac1m\sum_{j=0}^{m-1}f_j\xi^j
 \quad(\xi\in\boldsymbol\mu_m),\qquad
 \|\widehat f\|_1=\sum_{\xi\in\boldsymbol\mu_m}|\widehat f(\xi)|.
\]
Set
\[
 \begin{aligned}
 H&=1-X^T,\qquad Y=-g(1+X^T)-\sum_{n=1}^{T-1}r_nX^n,\\
 b_\xi&=\widehat y(\xi)=a_\xi/D=-Y(\xi)/(DT)
                                  \quad(\xi\in\boldsymbol\mu_T),\\
 \mathcal A&=\{\xi\in\boldsymbol\mu_T:b_\xi\ne0\},\qquad
 S=|\mathcal A|,\qquad k=\#\{\xi\in\boldsymbol\mu_T:b_\xi<0\}.
 \end{aligned}
\]
Here \(a_\xi\) is the weight of [C992 v1](Yin_C_G0992_v1.md#statement).
Evenness makes the weights real, and the two terms of \(Y\) with coefficient \(-g\) give \(-r_0\) on this grid.

For all sufficiently large \(d\) the following estimates hold with absolute constants uniformly in \(P\) and in the choice on every orbit.
We have
\[
 \boxed{\displaystyle
 \sum_{b_\xi<0}|b_\xi|\gg\frac{5^{d/6}}d,\qquad
 k\gg\frac{5^{d/3}}{d^2}.} \tag{1}
\]
For \(\gg 5^{d/3}/d^2\) distinct \(\eta\in\boldsymbol\mu_{5^a}\) there is a \(\xi\in\boldsymbol\mu_T\) with \(\xi^N=\eta\) satisfying
\[
 b_\xi<0,\qquad \frac{|Y(\xi)|}{D}=T|b_\xi|
                \gg\frac TS\,\frac{5^{d/6}}d . \tag{2}
\]
The samples in (2) are taken on the full grid.
Writing \(\xi=\tau\theta\) with \(\tau^N=\theta^{5^a}=1\), we have \(\xi^N=\theta^N\), which determines \(\theta\) since \(5\nmid N\).
The [sparse example](#sparse) explains the distinction between counting these components and sampling only on \(\boldsymbol\mu_{5^a}\).

More precisely, let \(E\) be forward shift, put \(s=\lceil\log_5 d\rceil\), \(u=N5^s\), \(B=E^u\) and \(\Delta=B-I\), and normalize \(v=v_5\) by \(v(5)=1\), \(v(0)=+\infty\).
Define
\[
 \ell=\min_{0\le n<d}v((\Delta^2t)_n),\qquad
 R=5^{d-\ell},\qquad K=T/u.
\]
Then \(a\ge s\), \(R\mid K\), and
\[
 \begin{gathered}
 2\le\ell\le 2s+2+\frac{4\log(2d)+24(2-1/d)\mu}{\log5},\\
 5^d/d^6\ll R\le K=5^{a-s}\le5^{d-1}.
 \end{gathered} \tag{3}
\]
Every \(d\) consecutive integers contain an \(n_0\) with \(v((\Delta^2t)_{n_0})=\ell\).
For every such \(n_0\), set \(z_j=y_{n_0+uj}\) on \(\mathbb Z/K\mathbb Z\).
For each nonzero integer \(m\) put \(R_m=R/\gcd(R,m)\).
The normalized coefficients satisfy
\[
 \begin{gathered}
 \#\{\chi\in\boldsymbol\mu_K:\widehat{e(mz)}(\chi)\ne0\}=R_m,\qquad
 |\widehat{e(mz)}(\chi)|\in\{0,R_m^{-1/2}\}\quad(\chi\in\boldsymbol\mu_K),\\
 \|\widehat z\|_1\gg R^{1/6}.
 \end{gathered} \tag{4}
\]
More strongly, for \(\gg R^{1/3}\) distinct values of \(\xi^u\) there is a representative with \(b_\xi<0\) and \(T|b_\xi|\gg(T/S)R^{1/6}\).

The [second example](#model) gives symmetric integer representatives of prescribed residues with the estimates (1) and (2), the [sparsity on all grids of C992 v5, (3)](Yin_C_G0992_v5.md#statement) and vanishing total logarithmic expansion.
It satisfies (4) with \(R_*=5^{d-1-2s}\) in place of \(R\) on at least a fraction \(1/d\) of the progressions for large \(d\).
Long constant intervals exclude any monic recurrence of degree \(d\).

<a id="depth"></a>
## The first nonzero residue of the second difference

By [C992 v4, (3)](Yin_C_G0992_v4.md#statement), \(d-O(\log d)\le a\le d-1+s\), so \(u\mid T\) for large \(d\).
The [component calculation there](Yin_C_G0992_v4.md#components) identifies \(N\) with the least common multiple of the orders of the distinct residue roots at five.
[R2833](../audits/reviews/Yin_R_G2833_v1.md#finding) covers these inputs and the distance and discriminant estimates in C992 v4.

Work on the module of bilateral \(\mathbb Z_5\)-valued sequences annihilated by \(P(E)\).
Any block of \(d\) successive coordinates identifies this module with \(\mathbb Z_5^d\), since the two end coefficients of \(P\) are units.
The integral traces belong to it by [the power sum recurrence](Yin_C_G0992_v4.md#pencil).
As \(5\nmid N\), the polynomial \(X^N-1\) is separable modulo five.
Each residue root of \(P\) occurs in it, and its multiplicity in \(\bar P\) is at most \(d\le5^s\).
Hence
\[
 \bar P\mid (X^N-1)^{5^s}=X^u-1\quad\text{over }\mathbb F_5.
\]
It follows that \(\Delta\) maps the module into five times itself and \(\ell\ge2\).

Fix an embedding into \(\overline{\mathbb Q}_5\) of the splitting field of \(P(X)(X^T-1)\) and a root \(x\) of \(P\).
All roots of \(P\) are units at this place.
The coefficients \(q_j\) of \(P(X)/(X-x)\) are integral at this place.
Evaluating the quotient at every root gives
\[
 \sum_{j=0}^{d-1}q_j(\Delta^2t)_j
   =\sum_{P(\alpha)=0}(\alpha^u-1)^2\sum_{j=0}^{d-1}q_j\alpha^j
   =P'(x)(x^u-1)^2 .
\]
This is nonzero since \(P\) is separable and an irreducible polynomial of positive measure with unit leading coefficient has no torsion root.
In particular \(\ell\) is finite and
\[
 \ell\le v(P'(x))+2v(x^u-1). \tag{5}
\]

Choose \(\omega\in\boldsymbol\mu_u\) maximizing \(c=v(x-\omega)\).
For \(\eta\ne\omega\) in that group, \(v(x-\eta)\le v(\omega-\eta)\) by maximality and the ultrametric inequality.
The product of the latter differences is \(u\omega^{u-1}\), so
\[
 v(x^u-1)\le c+s,\qquad v(P(\omega))\ge c .
\]
The second inequality uses the factor \(X-x\) of \(P\).
The [transfer in C992 v4, (11)–(13)](Yin_C_G0992_v4.md#contact) applies to this \(\omega\) without a period congruence at \(u\).
If \(5\nmid\operatorname{ord}(\omega)\), the equality \(v(P(\omega^5))=v(P(\omega))\) and \(v(x^5-\omega^5)\ge c\) yield \(v(P(x^5))\ge c\).
Otherwise write \(\omega=\tau\theta\) with \(\tau\) of order prime to five and \(\theta\) of order \(5^j\), \(j\ge1\).
The valuation of \(P(\tau\theta)\) is unchanged on replacing \(\theta\) by any primitive root of the same order, as shown there by division by \(\Phi_{5^j}(1+Z)\).
For \(\varepsilon=\theta^{5^{j-1}}\), the root \(\varepsilon\theta\) still has order \(5^j\), so \(v(P(\varepsilon x))\ge c\).

Put \(P_5(X)=\prod_\alpha(X-\alpha^5)\) and \(F=PP_5\).
As in [C992 v4, (14)](Yin_C_G0992_v4.md#depth), the degree hypothesis and \(m(P_5)=5\mu>\mu\) make \(F\) squarefree and integral.
In the first case \(v(P_5'(x^5))\ge v(P'(x))\) by the integral difference quotients of \(X^5\).
In the second case differentiation of \(\prod_{\eta^5=1}P(\eta X)=P_5(X^5)\) gives
\[
 v(P'(x))+\sum_{\eta^5=1,\ \eta\ne1}v(P(\eta x))
    =1+v(P_5'(x^5)),
\]
using \(v(x)=0\).
The summand for \(\varepsilon\) is at least \(c\).
Since \(F'(x^5)=P(x^5)P_5'(x^5)\), both cases give
\[
 v(P'(x))+c\le1+v(F'(x^5)).
\]
By (5) and \(v(P'(x))\ge0\), we have \(\ell\le2s+2+2v(F'(x^5))\).
The \(d\) points \(x^5\) are distinct, and the remaining derivative valuations in the discriminant are nonnegative.
Averaging and applying the upper bound in (14) of C992 v4 gives
\[
 \ell\le 2s+2+\frac{2v(\operatorname{disc}F)}d
 \le 2s+2+\frac{4\log(2d)+24(2-1/d)\mu}{\log5}.
\]
Thus \(5^\ell\ll d^6\) since \(5^s<5d\) and \(\mu\le1\).

The sequence \(\gamma=5^{-\ell}\Delta^2t\) belongs to the same module by its first \(d\) coordinates.
It is nonzero modulo five and \(B\gamma\equiv\gamma\bmod5\).
Its reduction has period \(u\) and cannot vanish on a block of \(d\) consecutive indices, since that block determines the whole sequence modulo five.
Counting the \(u\) such blocks with starting points modulo \(u\), each nonzero entry occurs \(d\) times.
Hence at least \(u/d\) residue classes modulo \(u\) have a nonzero entry.
Fix any \(n_0\) with \(\gamma_{n_0}\not\equiv0\bmod5\).

<a id="differences"></a>
## Mixed differences and affine progressions

For every positive integer \(l\) write
\[
 B^l-I=l\Delta V_l,\qquad
 V_l=I+\sum_{j=2}^l\binom{l-1}{j-1}\frac{\Delta^{j-1}}j .
\]
The operators \(V_l\) commute with \(B\) and with each other.
They are integral and equal to \(I\) modulo five since \(j-1-v_5(j)\ge1\) for \(j\ge2\).
Put \(f_j=t_{n_0+uj}\).
For \(p,q\ge1\) applying \(B^j(B^p-I)(B^q-I)\) to \(t\) gives
\[
 \frac{f_{j+p+q}-f_{j+p}-f_{j+q}+f_j}{5^\ell pq}
    =(B^jV_pV_q\gamma)_{n_0}
    \equiv\gamma_{n_0}\not\equiv0\pmod5. \tag{6}
\]
This also holds for \(j<0\) because \(B\) is invertible on the module.
Taking \(p=K\) and \(q=1\) shows \(\ell+v(K)\ge d\), since \(uK=T\) makes the numerator divisible by \(D\).
Thus \(R\mid K\), completing (3).

Put \(b_0=\lceil(d-\ell)/2\rceil\), \(p=5^{b_0}\) and \(h=up=N5^{s+b_0}\).
Here \(p\mid R\mid K\) and \(s+b_0=d/2+O(\log d)\).
Taking both shifts equal to \(p\) in (6) makes the second difference zero modulo \(D\).
For each \(0\le j<p\) the trace on the progression with step \(h\) satisfies
\[
 t_{n_0+uj+hl}\equiv f_j+l(f_{j+p}-f_j)\pmod D
                      \qquad(l\in\mathbb Z).
\]
Each progression has \(K/p\) indices modulo \(T\).
By (6) the slopes at \(j\) and \(j+q\) agree modulo \(D\) exactly when \(5^{d-\ell-b_0}\mid q\).
Thus these \(p\) progressions have precisely \(5^{\lfloor(d-\ell)/2\rfloor}\) distinct slopes.

<a id="phase"></a>
## The character ratios and the Fourier coefficients

Fix a nonzero integer \(m\), let \(Z_j=e(mz_j)=e(mf_j/D)\), and put
\[
 C(p)=\frac1K\sum_{j\bmod K}Z_{j+p}\overline{Z_j}.
\]
If \(1\le p<K\) and \(R_m\nmid p\), take
\(q=5^{d-\ell-v(m)-v(p)-1}\).
The exponent is nonnegative, and translation of \(j\) by \(q\) multiplies the summand by
\[
 e\left(\frac{m(f_{j+p+q}-f_{j+p}-f_{j+q}+f_j)}D\right)
  =e\left(\frac{(m/5^{v(m)})(p/5^{v(p)})\gamma_{n_0}}5\right).
\]
The exponent on the right uses the residue of \(\gamma_{n_0}\) modulo five.
By (6) this factor is constant in \(j\) and different from one, so \(C(p)=0\).

When \(R_m\mid p\) and \(p>0\), equation (6) with \(q=1\) makes the mixed difference multiplied by \(m\) divisible by \(D\).
Thus \(Z_{j+p}/Z_j\) is constant in \(j\), also for \(p=0\).
Composing translations shows that these constants form a character on \(R_m\mathbb Z/K\mathbb Z\).
Taking the normalized Fourier transform gives
\[
 |\widehat Z(\chi)|^2=\widehat C(\chi)
   =\frac1K\sum_{p\in R_m\mathbb Z/K\mathbb Z}C(p)\chi^p .
\]
Indeed expanding the squared modulus and grouping the pairs of indices by their difference gives the first equality.
The last sum is \(1/R_m\) when the product character is trivial and zero otherwise by the geometric sum.
Parseval gives \(\sum_\chi|\widehat Z(\chi)|^2=1\), proving the count in (4), including \(R_m=1\).
In particular
\[
 \|\widehat{e(mz)}\|_\infty\le\sqrt{|m|/R}. \tag{7}
\]

<a id="cubic"></a>
## The cubic identity for the three lifts

Let \(x_j=\langle f_j\rangle_D/D\).
For \(n_0+uj\equiv0\bmod T\), we have \(x_j=z_j=d/D\) since \(D>2d\).
At every index \(z_j-x_j\) lies in \(\{-1,0,1\}\), so
\[
 (z_j-x_j)^3=z_j-x_j .
\]
Use the functions on \([-1/2,1/2]\) given by
\[
 w(x)=\sin(2\pi x)+2\sin(4\pi x),\qquad
 w_l(x)=x^l w(x),\qquad I_l=\int_{-1/2}^{1/2}w_l(x)\,dx
                           \quad(0\le l\le3).
\]
We have \(I_0=I_1=I_2=0\) and \(I_3=-9/(16\pi^3)\).
Indeed the even powers give odd integrands.
For each positive integer \(m\), integration by parts gives
\[
 \begin{aligned}
 \int_{-1/2}^{1/2}x\sin(2\pi mx)\,dx
    &=\frac{(-1)^{m+1}}{2\pi m},\\
 \int_{-1/2}^{1/2}x^3\sin(2\pi mx)\,dx
    &=(-1)^{m+1}\left(\frac1{4(2\pi m)}-\frac6{(2\pi m)^3}\right).
 \end{aligned}
\]
Taking \(m=1,2\) with coefficients \(1,2\) gives the two remaining integrals.

Expand on the finite grid \(x=\langle n\rangle_D/D\) as
\[
 w_l(x)=\sum_{|m|\le(D-1)/2}c_{l,m}e(mx),\qquad
 c_{l,m}=\frac1D\sum_{n\bmod D}w_l(\langle n\rangle_D/D)e(-mn/D).
\]
The constant coefficient is \(I_l+O(D^{-1})\) by the bounded first derivative on the interval.
For \(0<|m|\le(D-1)/2\) one has \(|c_{l,m}|\ll|m|^{-2}\) uniformly in \(D\).
In fact the cyclic second differences of the sampled function are \(O(D^{-2})\) away from the two differences crossing the endpoints, by the bounded second derivative.
The two exceptional differences are \(O(D^{-1})\) since both endpoint values vanish.
The mean absolute second difference is therefore \(O(D^{-2})\), giving \(|1-e(m/D)|^2|c_{l,m}|\ll D^{-2}\) by the shift formula.
Now \(|1-e(m/D)|\ge4|m|/D\) in the stated range.

Write \(w_l(x)\) also for the sequence \(j\mapsto w_l(x_j)\).
Since \(e(mx_j)=e(mz_j)\), the expansion and (7) give
\[
 \|\widehat{w_l(x)-I_l}\|_\infty
    \ll D^{-1}+R^{-1/2}\sum_{m\ge1}m^{-3/2}\ll R^{-1/2}. \tag{8}
\]
Multiplying the cubic identity by \(w(x_j)\) gives the sequence identity
\[
 w_0(x)z^3-3w_1(x)z^2+(3w_2(x)-w_0(x))z+w_1(x)-w_3(x)=0 .
\]
For \(K\)-periodic sequences \(U,V\), the mean of \(UV\) is
\(\sum_\chi\widehat U(\chi)\widehat V(\chi^{-1})\) by finite orthogonality.
The same calculation at each frequency gives convolution and hence
\(\|\widehat{z^l}\|_1\le\|\widehat z\|_1^l\) for \(l\ge1\).
In the mean of the identity, replacing each \(w_l(x)\) by \(I_l\) leaves just \(-I_3\).
Bounding the errors by (8) and putting \(A_z=\|\widehat z\|_1\) gives
\[
 \frac9{16\pi^3}\ll R^{-1/2}(1+A_z+A_z^2+A_z^3).
\]
This proves \(A_z\gg R^{1/6}\) as \(R\to\infty\).

<a id="signs"></a>
## Negative weights in distinct frequency classes

For \(\chi\in\boldsymbol\mu_K\) put
\[
 c_\chi=\sum_{\xi^u=\chi} b_\xi\xi^{-n_0},\qquad
 d_\chi=\sum_{\xi^u=\chi} b_\xi
\]
with sums over \(\boldsymbol\mu_T\).
Fourier inversion \(y_n=\sum_\xi b_\xi\xi^{-n}\) identifies \(c_\chi\) and \(d_\chi\) with the transforms of \(z_j\) and \(y_{uj}\), respectively.
Thus \(\sum_\chi|c_\chi|=A_z\), and each of the two vectors has Euclidean norm at most \(3/2\) by Parseval.

For any set \(J\subseteq\boldsymbol\mu_K\) the absolute mass of the \(b_\xi\) with \(\xi^u\notin J\) is at least \(A_z-(3/2)\sqrt{|J|}\) by the triangle inequality and Cauchy–Schwarz on the \(c_\chi\).
Their signed sum is at most \(d/D+(3/2)\sqrt{|J|}\) since \(\sum b_\xi=y_0=d/D\) and the removed sum is \(\sum_{\chi\in J}d_\chi\).
Consequently
\[
 \sum_{\xi^u\notin J,\ b_\xi<0}|b_\xi|
       \ge\frac{A_z-3\sqrt{|J|}-d/D}{2}. \tag{9}
\]
Fix an absolute \(c>0\) with \(A_z\ge c R^{1/6}\) for all sufficiently large \(d\).
For \(|J|\le c^2R^{1/3}/144\), the right side is at least \(cR^{1/6}/4\) eventually.
Now take \(J\) to consist of all classes containing some \(-b_\xi\ge cR^{1/6}/(8S)\).
The remaining negative mass is at most \(cR^{1/6}/8\) since only \(S\) weights are nonzero, and \(S\ge1\) by \(\sum b_\xi=d/D\).
Hence \(|J|>c^2R^{1/3}/144\).
The values of \(\xi^N\) from distinct such classes are distinct since \(\xi^u=(\xi^N)^{5^s}\).
Using (9) also with \(J\) empty, and then (3), proves (1) and (2).

<a id="sparse"></a>
## Traces supported on multiples of a power of five

Let \(M=5^j\) with \(j\ge1\), \(d=2M\), \(D=5^d\), and take
\[
 P_M=X^{2M}-3X^M+1,\qquad \alpha=(3+\sqrt5)/2 .
\]
This monic reciprocal polynomial is irreducible.
Indeed take the positive real \(\beta=\alpha^{1/M}\), let \(K_0=\mathbb Q(\sqrt5)\) and put \(l=[K_0(\beta):K_0]\le M\).
The relative norm \(\gamma\) of \(\beta\) is an algebraic integer in \(K_0\) and \(\gamma^M=\alpha^l\) by multiplication over the \(l\) embeddings fixing \(K_0\).
Since \(M\) is odd, the two real embeddings of \(K_0\) send \(\gamma\) to \(\alpha^{l/M}\) and \(\alpha^{-l/M}\).
If \(l<M\) their sum would be an integer strictly between \(2\) and \(\alpha+\alpha^{-1}=3\).
Thus \(l=M\), and \(\beta^M=\alpha\) gives \(\mathbb Q(\beta)=K_0(\beta)\) of degree \(2M\).
The roots consist of the two sets \(\beta^{\pm1}\boldsymbol\mu_M\).
For every \(n\ge1\) their \(n\)-th powers give \(M/\gcd(M,n)\) distinct images at each of two different moduli.
These are precisely the conjugates of \(\beta^n\), whose degree is therefore \(2M/\gcd(M,n)\).
Fifth powers lose degree and \(m(P_M)=M\log\beta=\log\alpha\) stays fixed.
The quadratic \(X^2-3X+1\) already attains this measure, excluding strict improvement.

Put \(\tau_l=\alpha^l+\alpha^{-l}\).
Summing over the two sets gives \(t_{Ml}=M\tau_l\) and \(t_n=0\) for \(M\nmid n\).
At five we have \(\bar P_M=(X+1)^{2M}\), \(\bar\alpha=-1\) and \(v(\alpha+1)=1/2\) by \((\alpha+1)^2=5\alpha\).
For every nonzero integer \(r\),
\[
 v(\alpha^{2r}-1)=1/2+v(r).
\]
Indeed \(v(\alpha^2-1)=1/2\) since \(\alpha-1\) is a unit.
For \(1/2\le v(x)<\infty\), the geometric sum gives \(v((1+x)^b-1)=v(x)\) for every \(b\ge1\) prime to five.
In \((1+x)^5-1\) the term \(5x\) has strictly least valuation, so a fifth power increases the valuation by one.
Inversion preserves it.

Every period modulo \(D\) is divisible by \(M\) since \(t_0=2M\not\equiv0\bmod D\).
After division by \(M\) the required precision for \(\tau_l\) is \(5^{d-j}\).
Its reduction \(2(-1)^l\) forces an even period.
For \(h\ge1\),
\[
 \tau_{l+2h}-\tau_l=(\alpha^{2h}-1)(\alpha^l-\alpha^{-l-2h})
\]
has valuation \(1+v(h)+v(l+h)\), with infinity at \(l=-h\).
The minimum over \(l\) is \(1+v(h)\).
Thus \(T=2M5^{d-j-1}=2\cdot5^{d-1}\).
For odd \(h=5^{d-j-1}\) the sum
\[
 \tau_{l+h}+\tau_l=(\alpha^h+1)(\alpha^l+\alpha^{-l-h})
\]
has valuation at least \(1+v(h)=d-j\).
Indeed \(v(\alpha^r+1)=1/2+v(r)\) for odd \(r\) by factoring \(\alpha^{2r}-1\), since \(\alpha^r-1\) is a unit.
The second factor is \(\alpha^{-l-h}(\alpha^{2l+h}+1)\).
Therefore \(t_{n+T/2}\equiv-t_n\bmod D\) at every index.
The centered representatives satisfy \(r_{n+T/2}=-r_n\), so \(b_\xi=0\) throughout \(\boldsymbol\mu_{5^{d-1}}\) by pairing the two halves of the sum.

The mean of \(e(t_n/D)\) differs from one by at most \(2/M\), since the phase equals one off the multiples of \(M\).
The same bound holds on \(n=2l\) over \(5^{d-1}\) successive values of \(l\), since \(M\mid2l\) exactly when \(M\mid l\).
The second differences detect exactly the multiples of \(M\).
Indeed \(s=j+1\), \(u=10M\) and
\[
 (\Delta^2t)_{Ml}=M(\alpha^{10}-1)^2\alpha^{-10}\tau_{l+10}.
\]
This has valuation \(j+3\), since \(v(\alpha^{10}-1)=3/2\) and \(\tau_{l+10}\) is a unit at five.
All other entries vanish.
Thus \(\ell=j+3\) and \(R=5^{d-j-3}=K/5\) here.
Equations (6) and (4) apply on the indicated progressions by the same module calculation, using this explicit depth.

<a id="expansion"></a>
## The spectral quantity to be estimated

For an even real \(T\)-periodic sequence \(r\) with \(r_0=d=2g\), put
\[
 S_\delta=(1+i\delta)H-iY/D,\qquad
 c_\delta=1+i(\delta+g/D),\qquad \delta>0 .
\]
On the standard basis of \(\mathbb C^T\) indexed from zero let \(Ue_j=e_{(j+1)\bmod T}\), \(w^\top e_j=r_{j+1}\) and \(V=U-i e_0w^\top/(Dc_\delta)\).
The [determinant identity](Yin_C_G0992_v1.md#matrix) and [count by signs](Yin_C_G0992_v1.md#crossings) of C992 v1, checked in [R2829](../audits/reviews/Yin_R_G2829_v1.md#finding), use just these properties of \(r\).
Indeed the determinant calculation uses \(r_T=2g\).
For the crossing calculation, the Fourier expansion of \(-Y/H\) in (11) of C992 v1 uses only evenness and \(r_0=d\).
Each nonzero weight gives a moving zero with initial radial velocity of the same sign as the weight.
The imaginary part \(\delta\) of \((1+i\delta)-itY/(DH)\) on the regular circle prevents further crossings as \(t\) increases from zero to one, with the zeros at zero weights fixed.
Thus
\[
 \begin{gathered}
 S_\delta(X)=c_\delta\det(I-XV),\qquad
 m(S_\delta)=\log|c_\delta|+\mathcal E_\delta,\\
 \mathcal E_\delta=\sum_{\lambda\in\operatorname{spec}V}\log^+|\lambda|
       \le k\log^+\rho(V),
 \end{gathered} \tag{10}
\]
where \(\rho(V)\) is the spectral radius, \(\log^+x=\log\max(1,x)\) and exactly \(k\) eigenvalues lie outside the closed unit disk, with algebraic multiplicity.
From now on take \(\delta=\sqrt{g/D}\), so \(g/(D\delta)=\delta\to0\) and \(\log|c_\delta|\to0\).

<a id="model"></a>
## Prescribed residues without a trace recurrence

We test whether (1), (2), the estimates (4) on a fraction at least \(1/d\) of the progressions and sparsity on all grids force a positive lower bound on \(\mathcal E_\delta\).
In this example \(d\) determines the modulus, the initial value and the dimension in the recurrence test.
The matrix \(V\) has dimension \(T\).
We prescribe the residues by constructing \(r\) directly.

Take \(W\) to be the product of the first \(2l\) odd primes other than five, with integers \(l\ge2\) tending to infinity.
Then \(\varphi(W)/W\to0\), since expanding \(\prod_{p\mid W}(1-1/p)^{-1}\) gives all terms \(1/n\) for \(n\equiv1\bmod10\) up to the largest prime used, and these partial sums diverge.
Set
\[
 d=2W,\quad g=W,\quad D=5^d,\quad q=5^{d-1},\quad
 J=d^5,\quad \Lambda=20J+1,\quad N=W\Lambda,\quad T=Nq .
\]
Here \(\gcd(W,\Lambda)=1\), \(5\nmid N\), \(a=d-1\) and \(N\asymp d^6\).
Define
\[
 C(X)=\sum_{b=-3J}^{3J}C_bX^b
   =\left(\sum_{b=-2J}^{2J}X^b\right)
      \left(\frac{2+X+X^{-1}}4\right)^J,\qquad
 f_j=\frac{\langle j^2\rangle_q}{q}\quad(j\bmod q).
\]
The second factor has nonnegative symmetric coefficients supported on \([-J,J]\) with sum one.
Thus \(C_{-b}=C_b\in[0,1]\) and \(C_b=1\) for \(|b|\le J\).

On \(\mathbb Z/T\mathbb Z\) set \(G_{Nj+b}\) equal to the nearest integer to \(Df_j C_b\) for \(|b|\le3J\), \(j\bmod q\), breaking ties toward the smaller integer.
These indices are distinct since \(6J<N\).
Set all remaining entries to zero and change \(G_0\) from zero to an integer \(t\in\{0,\ldots,d\}\) to be chosen.
The symmetry \(f_{-j}C_{-b}=f_j C_b\) and the fixed tie rule give \(G_{-n}=G_n\).
Since \(Df_j=5\langle j^2\rangle_q\), the unrounded entries have absolute value at most the integer \((D-5)/2\).
The same bound holds after rounding and the change at zero for large \(d\).

For \(\varepsilon=(\varepsilon_p)_{p\mid W}\in\{-1,1\}^{2l}\) write
\[
 s_\varepsilon=\sum_{p\mid W}\varepsilon_p T/p,\qquad
 \sigma_\varepsilon=\prod_{p\mid W}\varepsilon_p,\qquad
 r_n=d+\sum_\varepsilon\sigma_\varepsilon G_{n-s_\varepsilon}.
 \tag{11}
\]
The residues of \(s_\varepsilon\) modulo \(N\) are distinct nonzero multiples of \(\Lambda\).
Indeed \(s_\varepsilon/\Lambda\) reduces modulo each \(p\mid W\) to \(\varepsilon_p qW/p\), whose two possible values are distinct and nonzero.
Thus the translated intervals of radius \(3J\) modulo \(N\) are disjoint and avoid zero.
Since \(\sigma_{-\varepsilon}=\sigma_\varepsilon\), we have \(r_{-n}=r_n\) and \(r_0=d\).
All entries lie in \([d-(D-5)/2,d+(D-5)/2]\), so reduction modulo \(D\) is injective on their range.
The bound \(|r_n|\le3D/2\) places every entry among the three allowed lifts of its own residue since \(|r_n-\langle r_n\rangle_D|<2D\).

<a id="orders"></a>
## Choosing the surviving orders and testing every grid

For \(\xi\in\boldsymbol\mu_T\), taking the sum of (11) against \(\xi^n\) gives
\[
 DT b_\xi=dT\,\mathbf 1_{\xi=1}+
    \prod_{p\mid W}(\xi^{T/p}-\xi^{-T/p})
                   \sum_{n=0}^{T-1}G_n\xi^n . \tag{12}
\]
Each \(\xi^{T/p}\) has order one or \(p\).
Since \(p\) is odd and divides \(T\) exactly once, the product is nonzero precisely when \(W\mid\operatorname{ord}(\xi)\).
In particular it is nonzero at \(\xi_j=e(1/(N5^j))\) for each \(0\le j\le a\).
The last sum at \(\xi_j\) is its value at \(t=0\) plus \(t\).
Each \(j\) forbids at most one value of \(t\), and there are \(a+1=d\) tests for \(d+1\) choices.
Choose one \(t\) avoiding all those values simultaneously.

Rationality of the coefficients and [Mil22, Kea Books edition, Theorem 5.10, pp. 83–84](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) give nonvanishing at every primitive root of each order \(N5^j\).
Here we use irreducibility over \(\mathbb Q\) at the scope of the inspected first proof.
If \(h\) is a period then \(\xi_a^h b_{\xi_a}=b_{\xi_a}\), so \(T\mid h\) by the nonzero coefficient at the primitive \(T\)-th root \(\xi_a\).
Injectivity on the range gives the same least period modulo \(D\).

In particular \(S\ge\varphi(N)\sum_{j=0}^a\varphi(5^j)=\varphi(N)q\).
For any integer \(m\ge1\) set \(m'=\gcd(m,T)\).
All points of \(\mathcal A\cap\boldsymbol\mu_m\) belong to \(\boldsymbol\mu_{m'}\).
By (12) the points other than one have orders divisible by \(W\).
There are no such points if \(W\nmid m'\).
Otherwise \(\gcd(W,m'/W)=1\), and the fraction of \(\boldsymbol\mu_{m'}\) with primitive \(W\)-component is \(\varphi(W)/W\).
Thus \(|\mathcal A\cap\boldsymbol\mu_m|\le 1+m'\varphi(W)/W\).
After division by \(\max(S,m)\), this is bounded by \(S^{-1}+\varphi(W)/W=o(1)\) uniformly, including \(m\) that do not divide \(T\).
In particular these residues satisfy the numerical condition of C992 v5,
\[
 \sup_{m\ge1}\frac{|\mathcal A\cap\boldsymbol\mu_m|}{\max(S,m)}
       \longrightarrow0. \tag{13}
\]

<a id="slices"></a>
## The phase on the translated intervals

Keep \(s=\lceil\log_5d\rceil\), \(u=N5^s\), \(K=q/5^s\).
For \(1\le |b|\le J\) and \(0\le j_0<5^s\), take \(n_0=s_\varepsilon+b+Nj_0\).
On \(n_0+uj\) the rounding is exact because \(C_b=1\) and \(Df_{j_0+5^s j}\) is integral.
The adjustment at \(G_0\) is absent since \(0<|b|<N\).
Thus
\[
 z_j=y_{n_0+uj}=d/D+\sigma_\varepsilon f_{j_0+5^s j},\qquad
 e(mz_j)=e(md/D)e\left(\frac{m\sigma_\varepsilon(j_0+5^s j)^2}{q}\right).
\]
These choices give \(2^{2l}\cdot 2J\cdot 5^s\) distinct classes modulo \(u\) by disjointness and the \(5^s\) choices above each class modulo \(N\).
Their fraction is \(2^{2l}\cdot 2J/N\), which exceeds \(1/d\) since
\[
 d\frac{2^{2l}\cdot 2J}{N}=\frac{2^{2l+2}J}{20J+1}>1
                  \qquad(l\ge2).
\]

The mixed difference of \(Dz_j\) at shifts \(p_1,p_2\) is \(2\sigma_\varepsilon 5^{2s+1}p_1p_2\) modulo \(D\) by expanding the square and using \(D/q=5\).
Since \(2\sigma_\varepsilon\) is a unit at five, the [character calculation](#phase) gives (4) for the phase with \(R_*=q/5^{2s}\mid K\) in place of \(R\).
For the [cubic estimate](#cubic) use \(x_j=\langle Dz_j\rangle_D/D\).
Then \(z_j-x_j\) belongs to \(\{-1,0,1\}\) even when the addition of \(d/D\) changes the centered representative.
Since \(R_*=D/5^{2s+1}\gg D/d^2\), the [signed estimate](#signs) yields \(\gg R_*^{1/3}\) distinct values of \(\xi^u\) represented by weights with \(-Tb_\xi\gg(T/S)R_*^{1/6}\).
This gives (1) and (2) together with the negative mass bound in (9).

For \(0\le n\le d\), the class \(n\bmod N\) misses every translated interval since \(\Lambda-3J>d\).
Each progression \(n+u\mathbb Z\) therefore has the constant value \(d\) for \(r\).
In particular the second difference at stride \(u\) vanishes there, and these progressions fail the nonzero residue condition of (6).
If the residues satisfied any monic recurrence of degree \(d\) modulo \(D\), their first differences at step one would satisfy it too.
Those differences vanish on \(d\) consecutive indices and hence everywhere by forward recursion and periodicity.
This contradicts least period \(T>1\).

<a id="circle"></a>
## Vanishing total expansion for the prescribed residues

Write \(\mathcal F(X)=\sum_{n=0}^{T-1}y_nX^n\).
Let \(\mathcal F_0\) be the polynomial from just the translated terms in (11), with \(G_{Nj+b}/D\) replaced by \(f_j C_b\) including at zero.
Choose representatives \(s_\varepsilon\equiv Nl_\varepsilon+b_\varepsilon\bmod T\), \(0\le b_\varepsilon<N\).
Since \(\Lambda\le b_\varepsilon\le N-\Lambda\), all \(b_\varepsilon+b\) for \(|b|\le3J\) lie in \([0,N-1]\).
Reduction of exponents modulo \(T\) therefore acts only on the block index modulo \(q\), giving the polynomial identity
\[
 \mathcal F_0(X)=C(X)\sum_\varepsilon\sigma_\varepsilon X^{b_\varepsilon}
        \sum_{j=0}^{q-1} f_{j-l_\varepsilon}X^{Nj}.
\]
It holds on the entire circle.
Orthogonality and disjointness give
\[
 \|\mathcal F-\mathcal F_0\|_{L^2(\nu)}
   \le (2d+1)\sqrt T/D=o(1).
\]
Indeed each coefficient error before division by \(D\) is bounded by the constant contribution \(d\), one rounding error of at most \(1/2\) and an adjustment of at most \(d\).
Here \(T\ll d^6D\).

For \(-\pi\le\theta\le\pi\) we have
\[
 |\mathcal F_0(e^{i\theta})|\le 2^{2l}q|C(e^{i\theta})|,\qquad
 |C(e^{i\theta})|\le(4J+1)\cos^{2J}(\theta/2)
          \le(4J+1)\exp(-J\theta^2/\pi^2).
\]
The last step uses \(|\sin(\theta/2)|\ge|\theta|/\pi\).
For \(|\theta|\ge d^{-3/2}\) the bound tends uniformly to zero since \(J=d^5\), \(2^{2l}\le W\) and \(q=5^{d-1}\).
On the complementary arc \(\log(1+|\mathcal F_0|/\eta)=O_\eta(d)\) for every fixed \(0<\eta<1\).
Its integral is \(O_\eta(d^{-1/2})\).
The error in replacing \(\mathcal F_0\) by \(\mathcal F\) in the integral is at most \(\|\mathcal F-\mathcal F_0\|_2/\eta\).
Hence \(\int\log(1+|\mathcal F|/\eta)\,d\nu\to0\).

Since \(Y=gH-D\mathcal F\), away from the zeros of \(H\) we have
\[
 \frac{S_\delta}{H}=1+i(\delta-g/D)+i\mathcal F/H .
\]
Using \(m(H)=0\) and (10) gives
\[
 0\le\mathcal E_\delta\le m(S_\delta)
 \le|\delta-g/D|+\int\log(1+|\mathcal F|/\eta)\,d\nu
                           +\int\log^+(\eta/|H|)\,d\nu .
\]
Indeed the product of \(1+|\delta-g/D|\), \(1+|\mathcal F|/\eta\) and \(\max(1,\eta/|H|)\) majorizes the modulus of the quotient.
We use [Jensen's formula, Hay59, TIFR electronic edition, Part I, §1.2, (1.2), pp. 1–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for the two polynomials with nonzero constants, including the integrable logarithms at circle zeros.
By invariance of \(\nu\) under \(X\mapsto X^T\), the last integral equals that for \(H=1-X\).
Since \(|1-e^{i\theta}|\ge2|\theta|/\pi\) for \(|\theta|\le\pi\), it is at most \(\pi^{-1}\int_0^{\pi\eta/2}\log(\pi\eta/(2\theta))\,d\theta=\eta/2\).
Letting \(d\to\infty\) and then \(\eta\downarrow0\) proves \(\mathcal E_\delta\to0\).
The example gives no estimate tending to zero for \(k\log^+\rho(V)\).

<a id="limits"></a>
## Consequences for the integral pencil

Return to the actual traces of \(P\).
With \(A=PH\), \(L=(H(XP'-gP)-PY)/D\) and \(B_\pm=A\pm iL\), the congruence gives \(L\in\mathbb Z[X]\) by [C992 v1, (3)](Yin_C_G0992_v1.md#period).
For \(\xi\in\mathcal A\), we have \(L(\xi)=T b_\xi P(\xi)\ne0\).
Consequently (2) bounds \(|B_\pm(\xi)|/|P(\xi)|\) from below at the stated samples.
The [common divisor](Yin_C_G0992_v1.md#division) cancels from \(B_+/A\).
The quotient has a simple pole there, since \(A\) has a simple zero and \(B_+(\xi)\ne0\).
For \(\xi^m=1\) we obtain
\[
 \lim_{X\to\xi}(1-X^m)X\frac{(B_+/A)'(X)}{(B_+/A)(X)}
    =(-m\xi^{m-1})\xi(-1)=m ,
\]
regardless of the magnitude of the residue.
This is the [sampling identity of C992 v5](Yin_C_G0992_v5.md#reduction), checked in [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding).
Along shrinking records, [C992 v5, (3)](Yin_C_G0992_v5.md#statement) requires (13) if \(m(B_+)=o(\log(1/\mu))\), since \(\log D=d\log5\).
The sample conclusions (1) and (2) alone are compatible with (13).

On the same inputs, (1) makes \(\log^+\rho(V)=o(d^2 5^{-d/3})\) necessary for \(k\log^+\rho(V)\to0\).
The count provides no corresponding upper bound for the individual displacements.
Let \(\epsilon_1>0\) be the absolute three-line constant in [C992 v1, (4)–(5)](Yin_C_G0992_v1.md#statement).
Those two inequalities give
\[
 \epsilon_1\le\mu+2m(B_+)
 \le 3\mu+2\log|c_\delta|+2\mathcal E_\delta+2\log(1+g/(D\delta)).
\]
The upper estimate shows that \(\mathcal E_\delta=o(\log(1/\mu))\) would force (13).
The pencil inequality gives \(\mathcal E_\delta\ge\epsilon_1/2-o(1)\) on the hypothetical sequence.
An upper bound \(\mathcal E_\delta\to0\) on a subsequence of every hypothetical shrinking record sequence would give the contradiction in [C992 v1](Yin_C_G0992_v1.md#limits).
For the prescribed residues in (11) even integrality of \(L\) would force the missing recurrence.
Indeed the formal series identity \(L/A=\sum_{n\ge1}(r_n-t_n)X^n/D\) in C992 v1 follows from the logarithmic derivative and \(r_0=d\) before any congruence is used.
For a polynomial \(P\) as in the statement, \(A(0)=1\), so integral \(L\) would give \(r_n\equiv t_n\bmod D\) for all \(n\ge1\).
Then \(P(E)r\equiv0\bmod D\) on these indices and hence everywhere by periodicity, contrary to the constant blocks in the example.
The small expansion of (11) shows the limitation of using the signed sample bounds, the indicated fraction of progressions and (13) alone.

## Assessment history

### Decision negative-samples

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:37 |
| status | proved |
| reason | I adopt the phase and sign bounds, both examples and the stated spectral consequences after R2843. I checked the least period hypothesis, how the three choices are used in the cubic identity, the primary component count and the missing recurrence in the second example. The signed samples do not imply a lower bound of comparable size for the sum of exterior logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v6](#statement) | Bounds for negative Fourier samples of the three allowed lifts modulo five to the power of the degree and the limitation of the aggregate spectral information. |
| argument | [Valuations](#depth) | Second difference on the least period. |
| argument | [Progressions](#differences) | Affine variation of the mixed differences. |
| argument | [Phases](#phase) | Character orthogonality and Fourier estimates. |
| argument | [Three choices](#cubic) | Exact identity for the permitted residues. |
| argument | [Signs](#signs) | Negative samples with distinct primary components. |
| argument | [Trace example](#sparse) | Support on multiples of a power of five. |
| argument | [Spectrum](#expansion) | Total positive logarithmic expansion and the spectral radius. |
| argument | [Prescribed residues](#model) | Finite example without the required recurrence. |
| argument | [Support orders](#orders) | The fraction captured by each full grid. |
| argument | [Intervals](#slices) | Phase estimates for the prescribed centered sample. |
| argument | [Expansion in the model](#circle) | Upper bound for the sum of the positive logarithms. |
| argument | [Scope](#limits) | Consequences for the actual integral construction. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree and power hypotheses on shrinking records. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#statement) | Pencil and spectral inequality. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#matrix) | Cyclic determinant. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#crossings) | Count and location of eigenvalues. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#period) | Trace recurrence and formal power series. |
| dependency | [C992 v1](Yin_C_G0992_v1.md#division) | Surviving poles and common divisor. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#statement) | Least period and growth of the primary power. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#components) | Splitting over residual components. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#depth) | Depth estimate and discriminant. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#pencil) | Power trace recurrence and the common divisor. |
| dependency | [C992 v4](Yin_C_G0992_v4.md#contact) | Transfer from congruences on roots to traces. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#statement) | Restriction on all grids for small measure. |
| dependency | [C992 v5](Yin_C_G0992_v5.md#reduction) | Sampling at an active pole. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle measure. |
| dependency | [San20](../audits/literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Finite transform normalization. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Cyclotomic degree. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with boundary zeros. |
| support | [C147 v190](Yin_C_G0147_v190.md#variation) | Earlier variation test for an irreducible reduction. |
| support | [C992 v1](Yin_C_G0992_v1.md#mass) | Earlier moment estimate. |
| support | [R2833](../audits/reviews/Yin_R_G2833_v1.md#finding) | Review of the primary estimate. |
| support | [R2834](../audits/reviews/Yin_R_G2834_v1.md#finding) | Review of the grid restriction. |
| review | [R2843](../audits/reviews/Yin_R_G2843_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-negative-samples)
