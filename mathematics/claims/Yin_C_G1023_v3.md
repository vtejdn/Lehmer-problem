---
author: Yin
---

# Gaussian smoothing of the unit ball and height sums in an order

<a id="origin"></a>
## The cost of smoothing at each embedding

On 1 January 2027 UTC I developed the local estimates through \(t=2\pi\) and the comparison with the height sum as a delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S88](../strategies/Yin_S_G0088.md#mechanism) concerns the [weight in C1023 v1](Yin_C_G1023_v1.md#statement) that charges the positive excess of the squared modulus separately at each embedding.
Here I first smooth the indicator of the closed unit ball.
The curvature of the disk gives a uniform saving at a complex place, and the field norm lets us retain a saving even at places inside the ball.
The responsible main agent proposed the extension past \(2\pi\) and the comparison with the smoothed exponential weight on compact intervals of positive \(t\).
The summation uses the [height count in C1023 v2, (5)](Yin_C_G1023_v2.md#count).

<a id="statement"></a>
## Local inequalities and the sum over nonzero elements

Use natural logarithms and write \(z_+=\max(z,0)\).
For \(b\in\{1,2\}\), let \(Z\) have independent standard real normal coordinates in \(\mathbb R^b\) and let \(e_1\) be the first coordinate vector.
For \(r\ge0\), \(t>0\) and \(s>0\), put \(u=2\pi/t\) and define
\[
 \begin{aligned}
 Y&=r e_1+\sqrt{t/(2\pi b)}\,Z,\\
 f_b(r,t)&=\Pr(\|Y\|\le1),\\
 g_{b,s}(r,t)&=\mathbb E\exp\big(-s b(\|Y\|^2-1)_+\big).
 \end{aligned}                                                    \tag{1}
\]
The norm is Euclidean.
For the ball probability we have
\[
 \sup_{r\ge1,\ 0<t\le2\pi} r^{2b} f_b(r,t)
 \le
 \begin{cases}
  99/100 & (b=1),\\
  114688/115425 & (b=2).
 \end{cases}                                                       \tag{2}
\]
Fix
\[
 \delta=\frac1{8192},\qquad
 M_b(r,t)=r^{\delta b\sqrt u}\max(1,r)^{(2+\delta)b}
 \quad(r>0).                                                      \tag{3}
\]
There are absolute constants \(2\pi<T\le4\pi\) and \(0<\rho<\rho'<1\) such that for both dimensions
\[
 M_b(r,t) f_b(r,t)\le\rho
 \qquad(r>0,\ 0<t\le T).                                         \tag{4}
\]
For each \(0<t_0<T\) there is a finite \(s_0(t_0)\ge1\) such that
\[
 M_b(r,t) g_{b,s}(r,t)\le\rho'
 \qquad(r>0,\ t_0\le t\le T,\ s\ge s_0(t_0)).                    \tag{5}
\]

Let \(R\) be any [order](Yin_C_G1023_v1.md#statement) in a number field \(K\) of degree \(d\ge1\).
Take one embedding \(\sigma_v\) for each infinite place \(v\), with \(b_v=1\) at a real place and \(b_v=2\) at a complex place.
Write \(p\) for the number of these places, so that \(\sum_v b_v=d\) and \(p\ge d/2\).
For \(0\ne x\in R\) put \(r_v=|\sigma_v x|\) and
\[
 N(x)=|\mathrm N_{K/\mathbb Q}(x)|=\prod_v r_v^{b_v},\qquad
 \ell_K(x)=\sum_v b_v\log\max(1,r_v).
\]
Use either \(F_b=f_b\) and \(q=\rho\) in the range of (4), or \(F_b=g_{b,s}\) and \(q=\rho'\) in the range of (5).
Take the same \(t\) at every place and the same \(s\) in the weighted case.
Then
\[
 \begin{aligned}
 \prod_v F_{b_v}(r_v,t)
 &\le q^p N(x)^{-\delta\sqrt u}e^{-(2+\delta)\ell_K(x)},\\
 \sum_{0\ne x\in R}\prod_v F_{b_v}(|\sigma_v x|,t)
 &\le \frac{192e^4}{1-e^{-\delta}}\,d\log(2d)\,q^p .
 \end{aligned}                                                    \tag{6}
\]
In particular the sum tends to zero exponentially in the degree, uniformly over the indicated orders and parameters.

<a id="tail"></a>
## An exponential bound for the normal tail

Write \(\phi(z)=e^{-z^2/2}/\sqrt{2\pi}\), \(Q(z)=\int_z^\infty\phi(y)\,dy\) and
\[
 k=\frac{\phi(1)}{Q(1)},\qquad A=Q(1)e^k=\frac{e^{k-1/2}}{k\sqrt{2\pi}}.
\]
We will use
\[
 Q(z)\le A e^{-kz}\quad(z\in\mathbb R),\qquad
 \frac32<k<\frac53.                                               \tag{7}
\]
Indeed, changing variables gives
\[
 \frac{Q(z)}{\phi(z)}=\int_0^\infty e^{-zy-y^2/2}\,dy .
\]
This decreases with \(z\), so \((\log Q)'=-\phi/Q\) decreases.
The tangent line to \(\log Q\) at \(1\) gives the first inequality.

Put \(I_j=\int_0^\infty y^j e^{-y-y^2/2}\,dy\) and \(m=I_0=1/k\).
Integration of the derivative of \(e^{-y-y^2/2}\) gives \(I_1=1-m\).
Using the derivative of \(y^j e^{-y-y^2/2}\) gives \(I_{j+1}=j I_{j-1}-I_j\) for \(j\ge1\).
Thus
\[
 I_2=2m-1,\qquad I_3=3-4m,\qquad I_4=10m-6.
\]
We have \(I_4>0\) and
\[
 6-9m=I_3-2I_2+I_1
     =\int_0^\infty y(y-1)^2e^{-y-y^2/2}\,dy>0.
\]
These give \(3/5<m<2/3\), proving (7).

<a id="bounds"></a>
## The interval and the disk through the endpoint \(2\pi\)

Write \(n=\sqrt{bu}\), so \(Y=re_1+Z/n\).
For a point \((y_1,y')\) in the unit ball,
\[
 y_1\le\sqrt{1-\|y'\|^2}\le1-\|y'\|^2/2.
\]
For \(b=1\) the transverse vector has squared norm zero.
Conditioning on the last \(b-1\) coordinates \(Z'\) and using symmetry of the first gives
\[
 \begin{aligned}
 f_b(r,t)
 &\le\mathbb E Q\left(n(r-1)+\frac{\|Z'\|^2}{2n}\right)\\
 &\le A e^{-kn(r-1)}(1+k/n)^{-(b-1)/2}.
 \end{aligned}                                                    \tag{8}
\]
In the last line (7) leaves the expectation of \(e^{-k\|Z'\|^2/(2n)}\).
Rescaling each normal integral by \(\sqrt{1+k/n}\) gives the displayed factor.

We use \(\pi>31/10\), \(e<11/4\), \(e^{7/8}>19/8\) and \(\sqrt2<17/12\).
Indeed the addition formula for the tangent gives
\[
 \frac{\pi}{4}=\arctan(1/2)+\arctan(1/3)
 >\frac12-\frac1{24}+\frac13-\frac1{81}>\frac{31}{40},
\]
where the lower bound follows by integrating \(1/(1+y^2)>1-y^2\) for \(y>0\).
The series for the exponential gives
\[
 e\le 1+1+\frac12+\frac16+\frac1{24}\frac1{1-1/5}<\frac{11}4,
 \qquad
 e^{7/8}>\sum_{j=0}^4\frac{(7/8)^j}{j!}>\frac{19}8 .
\]
The bound for \(\sqrt2\) follows by squaring.

Suppose \(r\ge1\) and \(u\ge1\).
For \(b=1\) we have \(n\ge1\), so (8) gives
\[
 r^2 f_1(r,t)\le A r^2 e^{-k(r-1)}
 \le A(2/k)^2e^{k-2}
 =\frac{4e^{2k-5/2}}{k^3\sqrt{2\pi}} .
\]
The maximum in \(r\) occurs at \(2/k>1\).
The final expression has logarithmic derivative \(2-3/k\ge0\) in \(k\).
Its value at \(5/3\) is
\[
 \frac{108}{125}\frac{e^{5/6}}{\sqrt{2\pi}}
 <\frac{108}{125}\frac{11}{4}\frac5{12}=\frac{99}{100}.
\]
The majorant \(A r^2 e^{-k(r-1)}\) equals \(A\) at \(r=1\), so also \(A<99/100\).

For \(b=2\) we have \(n\ge\sqrt2\).
The logarithmic derivative of \(r^4e^{-kn(r-1)}\) in \(r\) is \(4/r-kn\).
If \(kn\ge4\), its maximum on \(r\ge1\) occurs at \(1\), giving \(r^4f_2(r,t)\le A\).
Otherwise the maximizing radius is \(4/(kn)\) and (8) gives
\[
 r^4 f_2(r,t)\le B(n)
 =A\left(\frac4{kn}\right)^4\frac{e^{kn-4}}{\sqrt{1+k/n}}.
\]
Since
\[
 (\log B)''(n)=\frac7{2n^2}+\frac1{2(n+k)^2}>0,
\]
the maximum on \([\sqrt2,4/k]\) occurs at an endpoint.
We have \(B(4/k)\le A\), while
\[
 B(\sqrt2)=\frac{64e^{(1+\sqrt2)k-9/2}}
                    {k^5\sqrt{2\pi(1+k/\sqrt2)}} .
\]
The logarithmic derivative here with respect to \(k\) is
\[
 1+\sqrt2-\frac5k-\frac1{2(\sqrt2+k)}<0
\]
by (7).
Substitution of \(3/2\) for \(k\) therefore gives
\[
 B(\sqrt2)\le\frac{2048}{243}
   \frac{e^{3\sqrt2/2-3}}{\sqrt{2\pi(1+3/(2\sqrt2))}}.
\]
We have \(3\sqrt2/2-3<-7/8\) and
\[
 2\pi(1+3/(2\sqrt2))>\frac{31}{5}\frac{35}{17}>\frac{625}{49}.
\]
Consequently
\[
 B(\sqrt2)<\frac{2048}{243}\frac8{19}\frac7{25}
          =\frac{114688}{115425}<\frac{199}{200}.
\]
Since \(99/100<114688/115425\), this proves (2).

<a id="scaled"></a>
## A power of the radius depending on \(t\)

We first prove (4) for \(0<t\le2\pi\) with the smaller constant
\[
 \rho_0=\max\{e^{-\delta},Q(-1)\}<1.
\]
At \(r\ge1\), (2) bounds \(r^{2b} f_b\) by \(199/200\).
We also have
\[
 r^{b(2+(1+\sqrt u)/4)} f_b(r,t)
 \le r^4 e^{-\sqrt u(r-1)}
 \le r^4 e^{-(r-1)}\le256.                                       \tag{9}
\]
Indeed \(1+\sqrt u\le2\sqrt u\), \(\log r\le r-1\) and \((3/2)\sqrt b-b/2\ge1\) for both dimensions.
Applying these inequalities to (8) with \(A<1\) gives the first step, and the last majorant attains its maximum at \(r=4\).

Raise the first bound to \(1-4\delta\) and (9) to \(4\delta\), then multiply.
The resulting power of \(r\) is \(b(2+\delta+\delta\sqrt u)\), as required in (3).
The logarithm of the resulting constant satisfies
\[
 (1-4\delta)\log(199/200)+4\delta\log256
 \le-\frac{1-4\delta}{200}+32\delta
 =-\frac{447}{409600}<-\delta ,
\]
using \(\log 2<1\).

At \(0<r<1\), if \(n(r-1)\ge-1\), the first line of (8) gives \(f_b(r,t)\le Q(-1)\) and \(M_b(r,t)\le1\).
Otherwise
\[
 \delta b\sqrt u\log r\le\delta\sqrt b\,n(r-1)<-\delta\sqrt b
\]
and \(f_b(r,t)\le1\).
This proves the assertion down to arbitrarily small positive \(t\).

<a id="extensions"></a>
## Uniform control at both ends of the radius range and beyond \(2\pi\)

For \(s\ge1\) the definition (1) gives
\[
 \begin{aligned}
 f_b(r,t)&\le g_{b,s}(r,t)\le g_{b,1}(r,t)
 \le e^b\mathbb E e^{-b\|Y\|^2}\\
 &=e^b(1+t/\pi)^{-b/2}
             \exp\left(-\frac{b r^2}{1+t/\pi}\right)
 \le e^2 e^{-r^2/5}\qquad(0<t\le4\pi).
 \end{aligned}                                                    \tag{10}
\]
For the integral, combine the normal density with the exponential by writing
\[
 \frac{n^2}{2}\|y-re_1\|^2+b\|y\|^2
 =\frac{n^2+2b}{2}\left\|y-\frac{n^2 r}{n^2+2b}e_1\right\|^2
   +\frac{b n^2 r^2}{n^2+2b}.
\]
Translation and rescaling give the factor \((1+2b/n^2)^{-b/2}\), with \(2b/n^2=t/\pi\).

Fix \(0<a\le4\pi\) and suppose \(a\le t\le4\pi\).
Set
\[
 r_-=2^{-\sqrt2/\delta},\qquad
 P_a=4+2\delta(1+\sqrt{2\pi/a}),\qquad R_a=10(P_a+1).
\]
For \(0<r\le r_-\), both products \(M_b f_b\) and \(M_b g_{b,s}\) are at most \(r^{\delta/\sqrt2}\le1/2\), since \(\sqrt u\ge1/\sqrt2\).
For \(r\ge R_a\), we have \(M_b\le r^{P_a}\).
By (10) both products are at most \(1/2\), since
\[
 2+P_a\log r-r^2/5\le 2+P_a r-r^2/5\le 2-r^2/10\le-8 .
\]
On the intervening interval \(r_-\le r\le R_a\) we have \(M_b\le R_a^{P_a}\).

Take \(a=2\pi\).
We quantify continuity in \(t\) on this compact interval of radii.
The density of \(Y\) at \(y\in\mathbb R^b\) is
\[
 p_{b,r,t}(y)=(b/t)^{b/2}\exp(-\pi b\|y-re_1\|^2/t).
\]
Its derivative in \(t\) is continuous on the closed unit ball times the compact parameter ranges, so we may differentiate the integral for \(f_b\) there.
Using \(\mathbb E\|Y-re_1\|^2=t/(2\pi)\), we obtain
\[
 |\partial_t f_b(r,t)|
 \le\int_{\mathbb R^b}|\partial_t p_{b,r,t}(y)|\,dy
 \le\frac b{2t}+\frac{\pi b}{t^2}\mathbb E\|Y-re_1\|^2
 =\frac bt\le\frac1\pi .
\]
Also \(\partial_t\log M_b=-\delta b\sqrt u\log r/(2t)\).
Thus for \(2\pi\le t\le4\pi\) and \(r_-\le r\le R_{2\pi}\),
\[
 |\partial_t(M_b f_b)|\le C,\qquad
 C=R_{2\pi}^{P_{2\pi}}
   \left(\frac1\pi+\frac{\delta}{2\pi}\log\frac{R_{2\pi}}{r_-}\right).
\]
Choose
\[
 \rho=\frac{1+\rho_0}{2},\qquad
 T=2\pi+\min\left\{2\pi,\frac{\rho-\rho_0}{C}\right\}.
\]
The bound at \(2\pi\) and the mean value theorem give \(M_b f_b\le\rho_0+C(T-2\pi)\le\rho\) on this interval of radii for \(2\pi\le t\le T\).
The two outer ranges already give \(1/2<\rho\).
Together with the [estimate through \(2\pi\)](#scaled) this proves (4).

<a id="weighted"></a>
## Approximating the ball probability by the smoothed exponential weight

Fix \(0<t_0<T\) and \(t_0\le t\le T\).
The integrands in (1) agree on the closed unit ball.
Bounding the density by \((b/t_0)^{b/2}\) outside it gives
\[
 0\le g_{b,s}(r,t)-f_b(r,t)
 \le (b/t_0)^{b/2}
   \int_{\|y\|>1}e^{-s b(\|y\|^2-1)}\,dy .
\]
For \(b=1\) the integral is at most \(2\int_1^\infty e^{-2s(y-1)}\,dy=1/s\).
For \(b=2\) it equals \(2\pi\int_1^\infty y e^{-2s(y^2-1)}\,dy=\pi/(2s)\).
Thus the difference is at most \(D(t_0)/s\) for every \(r\), where
\[
 D(t_0)=\max\{t_0^{-1/2},\pi/t_0\}.
\]
Take
\[
 \rho'=\frac{1+\rho}{2},\qquad
 s_0(t_0)=\max\left\{1,\frac{2D(t_0)R_{t_0}^{P_{t_0}}}{1-\rho}\right\}.
\]
On \(r_-\le r\le R_{t_0}\), multiplying the difference by \(M_b\) now costs at most \((1-\rho)/2\) for \(s\ge s_0(t_0)\).
Adding (4) proves (5) there.
The [outer bounds](#extensions) with \(a=t_0\) give \(M_b g_{b,s}\le1/2\) elsewhere for every \(s\ge1\).

<a id="sum"></a>
## The norm and the sum over height intervals

We use the [height convention in C1023 v2](Yin_C_G1023_v2.md#statement) from [BGH21 v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).
On \(K^\times\) we use \(\ell_K(x)=d h(x)\), where \(h\) is the absolute logarithmic Weil height.
For a primitive integer minimal polynomial \(P_x(X)=a\prod_i(X-\beta_i)\) with \(a>0\), this means
\[
 \ell_K(x)=[K:\mathbb Q(x)]\left(\log a+\sum_i\log\max(1,|\beta_i|)\right).
\]
The term in parentheses is the total logarithmic Mahler measure, with all roots counted with multiplicity.
For comparison with the integral, [Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) gives the Haar probability normalization.
The [source audit derives the one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including the case of roots on the unit circle.
For \(x\in R\setminus\{0\}\) every finite contribution vanishes by integrality, as in [C1023 v2](Yin_C_G1023_v2.md#tails).
Indeed a root of a monic integer polynomial at a finite place has modulus at most one, since otherwise the leading term strictly dominates every other term.
This leaves the archimedean expression for \(\ell_K(x)\) used in (6), counting both members of a complex pair.
The norm of a nonzero algebraic integer is a nonzero integer, as is also seen by taking the determinant of multiplication by \(x\) on a \(\mathbb Z\)-basis of \(R\).
Hence \(N(x)\ge1\).
Multiplying (4) or (5) over the places gives the first part of (6), since the common exponent \(\delta\sqrt u\) applies to the whole absolute norm.

We spell out the constant from the [partition in C1023 v2, (5)](Yin_C_G1023_v2.md#count), using its [adopted argument](Yin_C_G1023_v2.md#decision-height-sum-and-one-group-of-powers).
That argument uses the [determinant method of LM04, published pp. 284–285](../audits/literature/LM04/Yin_U001.md#vandermonde).
For \(H\ge0\), consider elements of \(K^\times\) of length at most \(H\) and choose an infinite place of local degree \(f\in\{1,2\}\).
In the two sets obtained by separating the points at modulus one and inverting the exterior points, each cell of diameter at most \(\eta=\exp(-(2H+2)/f)\) contains at most \(\lceil4d\log(2d)\rceil\) points by that partition.
Subdivide the enclosing cube \([-1,1]^f\) with coordinate steps at most \(\eta/\sqrt f\).
The total number of cells for the two sets can be taken to be
\[
 2\left\lceil\frac{2\sqrt f}{\eta}\right\rceil^f
 \le 32\eta^{-f}=32e^{2H+2}.
\]
Here \(2\sqrt f+1\le4\) and \(\eta\le1\).
Since \(d\log(2d)\ge\log2>1/2\), we have \(\lceil4d\log(2d)\rceil\le6d\log(2d)\).
This gives
\[
 \#\{x\in K^\times:\ell_K(x)\le H\}
 \le192e^2 d\log(2d)e^{2H}.
\]
For each integer \(j\ge0\), use \(H=j+1\) on the interval \(j\le\ell_K(x)<j+1\).
Dropping the norm factor, which is at most one, we get
\[
 \sum_{0\ne x\in R}\prod_v F_{b_v}(|\sigma_v x|,t)
 \le192e^4 d\log(2d)q^p\sum_{j\ge0}e^{-\delta j}.
\]
This proves (6).
The inequality \(q^p\le q^{d/2}\) gives the asserted decay.

<a id="limits"></a>
## What the smoothing loses at the unit circle

At \(r=1\) the ball event requires \(Z_1\le0\), so \(f_b(1,t)\le1/2\) for every \(t>0\).
Thus the element \(x=1\) contributes at most \(2^{-p}\) to the ball sum before any division by the number of roots of unity.
Its original [one-sided weight](Yin_C_G1023_v1.md#statement) is one.
Consequently a pointwise upper bound for the original weight by a constant times the product of the ball probabilities would require a constant at least \(2^p\).

Even division by the local boundary value changes the order of the loss on a reciprocal pair.
For fixed \(t>0\), integration of the smooth density over the closed unit ball gives a positive function \(f_b(r,t)\) with two continuous derivatives near \(r=1\), since the density and its first two derivatives in \(r\) are bounded on the relevant compact set.
For real \(z\), the following quotient is even and equals one at zero, so Taylor's formula gives
\[
 \frac{f_b(e^z,t)f_b(e^{-z},t)}{f_b(1,t)^2}=1+O_t(z^2)
 \qquad(z\to0).
\]
For two reciprocal radii of the same local degree \(b\), the original exponential weight is \(e^{-s b(e^{2|z|}-1)}=1-2s b|z|+O_s(z^2)\).
The normalized product therefore cannot be bounded above by \(e^{-c|z|}\) near zero for any fixed \(c>0\).
The weighted comparison (5) requires the positive lower cutoff \(t_0\).
The uniform upper bound for the original order sum in [S88](../strategies/Yin_S_G0088.md#mechanism) remains open in this argument.

## Assessment history

### Decision gaussian-ball-and-excess

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:36 |
| status | proved |
| reason | I accept (1) through (10) and the limitations after R3210 and R3211. The transverse coordinate gives a strict margin in dimension two. The parameter extension and replacement by a continuous exponential weight keep their separate ranges. The norm is taken over all embeddings before summing over the height intervals. The estimate does not bound the original weight at zero time by the smoothed ball probability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1023 v3](#statement) | Strict Gaussian estimates for dimensions one and two, a uniform extension above the endpoint, the weighted version away from zero time and its sum over an order. |
| argument | [Gaussian tail](#tail) | Supporting exponential and the rational slope bounds. |
| argument | [Local dimensions](#bounds) | Rational constants for an interval and a disk. |
| argument | [Scale-dependent exponent](#scaled) | Using a power of the radius in both ranges. |
| argument | [Time interval](#extensions) | Extension by a strict margin and compactness with explicit bounds. |
| argument | [Continuous weight](#weighted) | Uniform comparison on compact time intervals away from zero. |
| argument | [Height summation](#sum) | Contribution of the norm and a uniform bound after summation. |
| argument | [Boundary loss](#limits) | Behavior of the ball probability at radius one. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#statement) | The original weight and orders. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#statement) | Field height scale. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#count) | Partition giving the uniform height count. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#tails) | The archimedean contribution for algebraic integers. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Height normalization with the local degrees. |
| support | [LM04](../audits/literature/LM04/Yin_U001.md#vandermonde) | Method behind the projective count. |
| review | [R3210](../audits/reviews/Yin_R_G3210_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3211](../audits/reviews/Yin_R_G3211_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-gaussian-ball-and-excess)
