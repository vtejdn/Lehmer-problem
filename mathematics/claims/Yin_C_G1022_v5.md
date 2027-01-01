---
author: Yin
---

# A uniform gap for the lifted critical values of rational functions outside the case \(f=B+B^{-1}\)

<a id="origin"></a>
## The polynomial part at all poles

On 1 January 2027 UTC I proposed this argument as a strategy delegate for Sheng Yin and developed it as a proof draft for [S86](../strategies/Yin_S_G0086.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [estimate in C1022 v3, (2)](Yin_C_G1022_v3.md#statement) decreases as the ratio \(b/n\) of the total finite pole order to the pole order at infinity grows.
Here I use the polynomial part of the rational function in the [area calculation of C1022 v1, (8)](Yin_C_G1022_v1.md#area).
At each finite pole I keep the first nonconstant term, allowing its order to increase when the derivative of the polynomial part vanishes there.
In the product weighted by the pole orders, the two contributions from each pair of distinct poles cancel.
This proof uses the elimination, inverse branches and the estimate for \(b=n\) from C1022 v3, which was under review when I prepared this draft.

<a id="statement"></a>
## A bound independent of both degrees

Let \(A,B\in\mathbb Z[X]\) be monic with
\[
 a=\deg A>b=\deg B\ge1,\qquad n=a-b,\qquad
 |\operatorname{Res}(A,B)|=1,\qquad f=A/B.
\]
Use the [resultant convention of JT26, arXiv v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), so for monic \(B\) the product for \(\operatorname{Res}(B,A)\) counts every root of \(B\) with its multiplicity.
Use the [complete elimination of C1022 v3](Yin_C_G1022_v3.md#statement) with
\[
 G=\gcd(B,B')\ \text{monic},\qquad S=B/G,\qquad \ell=\deg S,\qquad
 W=(A'B-AB')/G,\qquad h=a+\ell-1.
\]
Let \(D(Y)\) be the primitive part with positive leading coefficient of \(\operatorname{Res}_X(A-YB,W)\), and put
\[
 P(z)=z^hD(z+z^{-1}),\qquad L=\operatorname{lc}P,\qquad
 \mu=m(P),\qquad k=b/n.
\]
Use natural logarithms and the [Haar probability normalization of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(P)=\log L+\sum_{P(z)=0}\log\max(1,|z|),
\]
with multiplicities, including roots on the unit circle.

For every such pair \(A,B\) we have
\[
 \boxed{\displaystyle \mu\ge\frac{\log(4/3)}5
       \quad\text{unless}\quad L=1\ \text{and}\ A=B^2+1.}             \tag{1}
\]
More precisely, \(L>1\) gives \(\mu\ge\log 2\).
When \(L=1\), the ratio \(k\) is a positive integer.
For \(k=1\) and \(A\ne B^2+1\) we then have \(\mu\ge1/8\), and for \(k\ge2\) we have
\[
 \boxed{\displaystyle
 \mu\ge\frac{\log\bigl(k^2/(k+1)\bigr)}{4+2/k}.}                     \tag{2}
\]

In the exceptional case \(L=1,\ A=B^2+1\) we have \(n=b\), and
\[
 U=\frac{B'}{bG}\in\mathbb Z[X],\qquad
 |\operatorname{Res}(U,B)|=1,\qquad
 Q(T)=\operatorname{Res}_X(U,T-B),\qquad
 \mu=2m(Q).                                                         \tag{3}
\]
Here \(Q\) is monic integral of degree \(\ell-1\) and \(|Q(0)|=1\).
Conversely every monic integral \(B\) of positive degree \(b\) satisfying the two conditions on \(U\) in (3) gives this exceptional case upon taking \(A=B^2+1\).

<a id="orders"></a>
## Orders of the first nonconstant terms

By [C1022 v3, (1) and its proof](Yin_C_G1022_v3.md#elimination), \(D\) has degree \(h\) and contains all finite critical values of \(f\), with a point of local degree \(d\) contributing \(d-1\) copies.
In particular \(L\) is a positive integer, so \(L>1\) gives the stated bound from the root formula.
Assume henceforth that \(L=1\).
The [divisibility and resultant calculation of C1022 v3](Yin_C_G1022_v3.md#denominator) gives
\[
 A'/n,\ B'/n\in\mathbb Z[X],\qquad U=B'/(nG)\in\mathbb Z[X],\qquad
 |\operatorname{Res}(B,U)|=1,\qquad k\in\mathbb Z_{\ge1}.
\]
Write \(A=FB+R\) with \(\deg R<b\), where \(F\) is monic integral of degree \(n\).
The quotient on dividing \((A'-FB')/n\) by \(B\) is \(F'/n\), since the remainder is \(R'/n\).
Monic division therefore gives \(F'/n\in\mathbb Z[X]\).

In sums and products indexed by \(r\) or \(t\), take the distinct roots of \(B\), with \(m_r\) the multiplicity at \(r\).
Put
\[
 h_r=1+\operatorname{ord}_r F',\qquad N=\sum_r h_r,\qquad
 K=\gcd(F'/n,B^n)\ \text{monic},\qquad V=(F'/n)/K.
\]
Since \(F'/n\) is monic of degree \(n-1\), we have
\[
 K=\prod_r(X-r)^{h_r-1},\qquad V(r)\ne0,\qquad
 N=\ell+\deg K\le\ell+n-1\le b+n-1.                                 \tag{4}
\]
The monic rational factors \(K,V\) of \(F'/n\) are integral by the [primitive product lemma of Hun74, III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products).
Indeed scaling the factors to primitive integral polynomials with positive leading coefficients gives a primitive product, so the product of those leading coefficients is one.
Also \(KS=\prod_r(X-r)^{h_r}\) divides \(B^n\) since \(h_r\le n\le nm_r\).
The quotient is integral by monic division.

<a id="area"></a>
## Area on the common domain of integration

Put \(\rho(y)=\log\max_{z+z^{-1}=y}|z|\) and take \(s>\mu\).
For \(p=\infty\) or \(p=r\) let \(e_\infty=n,\ e_r=m_r\) and \(R_p=\exp(s/e_p)\).
The [inverse branches of C1022 v3, (5)–(6)](Yin_C_G1022_v3.md#branches) are holomorphic and injective on \(|w|>\exp(\mu/e_p)\) with pairwise disjoint images and satisfy
\[
 \begin{aligned}
 f(x_p(w))&=w^{e_p}+w^{-e_p},\\
 x_\infty(w)&=w+O(1),\qquad
 x_r(w)=r+\kappa_r w^{-1}+O(w^{-2}),\\
 \kappa_r^{m_r}&=A(r)\prod_{t\ne r}(r-t)^{-m_t}.
 \end{aligned}                                                       \tag{5}
\]
By the [boundary description in C1022 v3](Yin_C_G1022_v3.md#area), the bounded open set
\[
 \Omega_s=\{X\in\mathbb C:B(X)\ne0,\ \rho(f(X))<s\}
\]
has as its full boundary the disjoint regular simple curves \(x_p(R_p e^{i\theta})\).
Increasing \(\theta\) orients each curve positively for \(\Omega_s\), since the side of smaller \(|w|\) maps to \(\Omega_s\).

Write \(F(x_p(w))=\sum_{j\in\mathbb Z}b_{p,j}w^j\).
With \(dA_X\) denoting planar area, the polynomial calculation of [C1022 v1, (8)](Yin_C_G1022_v1.md#area) gives here
\[
 \frac1\pi\int_{\Omega_s}|F'(X)|^2\,dA_X
 =\frac1{2\pi i}\int_{\partial\Omega_s}\overline{F(X)}\,dF(X)
 =\sum_p\sum_{j\in\mathbb Z}j|b_{p,j}|^2R_p^{2j}.                   \tag{6}
\]
For the first equality write \(X=x+iy\) and \(F=u+iv\).
On the closed curves, integration by parts changes \((2i)^{-1}\int\overline F\,dF\) to \(\int u\,dv\).
Integrating \(u v_y\,dy\) over right and left endpoints of horizontal slices gives the area integral of \(\partial_x(u v_y)\).
The lower and upper endpoints of vertical slices give the area integral of \(-\partial_y(u v_x)\) from \(u v_x\,dx\).
These differences apply to every interval in a slice, including those ending on inner boundary components.
Each boundary coordinate is real analytic and nonconstant, since a simple closed curve cannot lie in a line.
Its derivative has only finitely many zeros on the parameter circle, so the slice computation applies outside finitely many levels in each direction.
The resulting integrand is \(u_xv_y-u_yv_x=|F'|^2\).
For the second equality the Laurent series and their derivatives converge absolutely and uniformly on the circles since \(s>\mu\).
Angular integration leaves exactly the terms with matching indices.

At infinity we have
\[
 F(x_\infty(w))=w^n+w^{-n}-R(x_\infty(w))/B(x_\infty(w)).
\]
The quotient is \(O(w^{-1})\), so the only positive power is \(w^n\) with coefficient one.
At a finite pole the first nonconstant term has order \(h_r\) in \(w^{-1}\), since \(\kappa_r\ne0\) and \(F(X)-F(r)\) vanishes to order \(h_r\) at \(r\).
Write
\[
 F(x_r(w))=F(r)+a_rw^{-h_r}+O(w^{-h_r-1}).
\]
There are no positive powers at these poles.
Keeping the indicated negative power for each \(r\) and using nonnegativity in (6) yields
\[
 \sum_r h_r|a_r|^2 e^{-2s h_r/m_r}\le n e^{2s}.                     \tag{7}
\]

<a id="product"></a>
## Cancellation of the distances between poles

We claim that
\[
 \prod_r\left|\frac{h_ra_r}{m_r}\right|^{m_r}
       =|\operatorname{Res}(B,V)|\ge1.                              \tag{8}
\]
The coefficient of \((X-r)^{h_r}\) in \(F(X)-F(r)\) is \(a_r/\kappa_r^{h_r}\) by (5).
Comparing coefficients of \((X-r)^{h_r-1}\) in \(F'=nKV\) gives
\[
 h_ra_r=nV(r)\kappa_r^{h_r}\prod_{t\ne r}(r-t)^{h_t-1}.
\]
Differentiating \(B=\prod_r(X-r)^{m_r}\) and dividing by \(nG\) gives
\[
 U(r)=\frac{m_r}{n}S'(r)=\frac{m_r}{n}\prod_{t\ne r}(r-t).
\]
Thus (5) gives the identity at a single pole
\[
 \left|\frac{h_ra_r}{m_r}\right|^{m_r}
 =\left|\frac{V(r)}{U(r)}\right|^{m_r}|A(r)|^{h_r}
      \prod_{t\ne r}|r-t|^{m_rh_t-h_rm_t}.                          \tag{9}
\]
In the product over \(r\), the ordered pair \((r,t)\) contributes exponent \(m_rh_t-h_rm_t\) and \((t,r)\) contributes \(m_th_r-h_tm_r\) to the same positive distance.
Their sum is zero for every unordered pair.

The factors from \(U\) have absolute product \(|\operatorname{Res}(B,U)|=1\).
The factors from \(A\) have absolute product
\[
 \prod_r |A(r)|^{h_r}=|\operatorname{Res}(KS,A)|=1.
\]
Indeed \(KS\) and \(B^n/(KS)\) are monic integral, so their two absolute resultants with \(A\) are positive integers whose product is \(|\operatorname{Res}(B,A)|^n=1\).
The remaining product in (9) is \(|\operatorname{Res}(B,V)|\), a nonzero integer by (4) and the [determinant calculation of C1022 v3](Yin_C_G1022_v3.md#elimination).
This proves (8).

<a id="bound"></a>
## Summing the first terms with the pole multiplicities

Put \(p_r=m_r/b\), so \(\sum_r p_r=1\).
For positive \(y_r\) we use \(\sum_r p_r\log y_r\le\log\sum_r p_ry_r\), obtained by applying \(\log x\le x-1\) to \(x=y_r/\sum_t p_ty_t\) and summing.
Apply this first with \(y_r=(h_r/m_r)|a_r|^2 e^{-2s h_r/m_r}\).
By (7) and (8),
\[
 \begin{aligned}
 \log\frac{n e^{2s}}b
 &\ge\sum_r p_r\log y_r\\
 &=\sum_r p_r\log\frac{m_r}{h_r}
    +\frac2b\log|\operatorname{Res}(B,V)|-\frac{2sN}b\\
 &\ge\log\frac bN-\frac{2sN}b .
 \end{aligned}
\]
The last step uses the same inequality with \(y_r=h_r/m_r\), whose weighted mean is \(N/b\).
Consequently
\[
 e^{2s(1+N/b)}\ge\frac{b^2}{nN}.
\]
By (4), \(N/b\le1+1/k\) and \(b^2/(nN)\ge k^2/(k+1)\).
Letting \(s\) decrease to \(\mu\) gives (2) for \(k\ge2\), with no boundary regularity required at \(s=\mu\).
In this range \(k^2/(k+1)\ge4/3\) and \(4+2/k\le5\).

When \(k=1\), the [discrepancy polynomial in C1022 v3](Yin_C_G1022_v3.md#coefficient) is \(A-B^2-1\).
If it is nonzero, the estimate there gives \(\mu\ge1/(4k(k+1))=1/8\).
Since \(\log(4/3)/5\le1/15<1/8<\log 2\), these bounds cover every case in (1).

<a id="exception"></a>
## The remaining polynomial of critical values

Suppose \(A=B^2+1\), so \(n=b\) and \(W=(B^2-1)B'/G\).
For \(L=1\) the two conditions on \(U\) in (3) follow from the divisibility and resultant calculation above.
Conversely, if these conditions hold, then \(A(r)=1\) at all roots of \(B\) and \(W/b=(B^2-1)U\) is monic integral.
Thus \(W\) has content \(b=n\), and \(|\operatorname{Res}(B,W/b)|=|\operatorname{Res}(B,U)|=1\).
The [leading coefficient formula of C1022 v3, (1)](Yin_C_G1022_v3.md#statement) gives \(L=1\).

Under these hypotheses \(U\) is monic of degree \(\ell-1\).
The [exceptional factorization of C1022 v3](Yin_C_G1022_v3.md#exception) gives
\[
 \begin{aligned}
 Q(T)&=\prod_{U(\xi)=0}(T-B(\xi)),\\
 P(z)&=(z-1)^{2b}(z+1)^{2b}
       \prod_{U(\xi)=0}(z-B(\xi))(z-B(\xi)^{-1}).
 \end{aligned}
\]
Both products count roots of \(U\) with multiplicity, including those shared with \(B^2-1\).
The monic resultant gives \(Q\in\mathbb Z[T]\) with \(|Q(0)|=|\operatorname{Res}(U,B)|=1\).
Hence \(\sum_{U(\xi)=0}\log|B(\xi)|=0\) and the root formula gives
\[
 \mu=\sum_{U(\xi)=0}\bigl|\log |B(\xi)|\bigr|=2m(Q).
\]
For \(\ell=1\) we have \(U=Q=1\) and \(\mu=0\).

<a id="checks"></a>
## Two boundary calculations

For the [two finite poles in C1022 v3](Yin_C_G1022_v3.md#checks), take \(B=X^n(X-1)^n\) and \(A=X^nB+1\), with any \(n\ge1\).
Here \(U=2X-1\) takes the values \(-1,1\) at \(0,1\), so the [construction in C1022 v3, (4)](Yin_C_G1022_v3.md#denominator) gives \(L=1\) and \(k=2\).
We have \(F=X^n\) and \(|\kappa_0|=|\kappa_1|=1\) by (5).
Thus \(h_0=n,\ |a_0|=1\) and \(h_1=1,\ |a_1|=n\).
Inequality (7) becomes
\[
 n e^{-2s}+n^2 e^{-2s/n}\le n e^{2s}.
\]
For \(n>1\) a test using only \(F'(r)\) would lose the entire first summand.

For \(L=1,\ A=B^2+1\), the polynomial part is \(F=B\).
Equation (5) gives \(B(x_\infty(w))=w^n\) and \(B(x_r(w))=w^{-m_r}\).
Indeed the two choices at \(p\) are \(w^{e_p}\) and \(w^{-e_p}\), distinct on the exterior domain, and the behavior at infinity of each branch determines the choice throughout.
Here \(h_r=m_r,\ a_r=1,\ N=b=n\), and (7) reduces to \(n e^{-2s}\le n e^{2s}\).
This inequality allows equality at \(s=0\) in the limit when \(\mu=0\), as occurs for \(B=X^n\).

<a id="scope"></a>
## Scope of the obstruction

Any sequence in the stated rational family with \(0<\mu\to0\) must eventually satisfy (3) with \(A=B^2+1\) and \(0<m(Q)\to0\).
Conversely such a sequence of denominators satisfying the conditions in (3) would give shrinking positive measures by that choice of \(A\).
The existence of such denominators remains open in this argument.
The gap concerns the entire lifted polynomial with all multiplicities.
It gives no lower bound for each positive factor and supplies no representation of arbitrary integer polynomials of small positive measure by this construction.

## Assessment history

### Decision all-nonexceptional-pole-ratios

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:43 |
| status | proved |
| reason | I accept (1) through (3) after R3183 and R3188. The polynomial part on the same inverse branches leaves one positive power at infinity. In the product of the first nonconstant terms at the finite poles the two orientations of each pair cancel. The weighted mean estimate now handles every integer ratio at least two, with the smaller ratio covered by v3. The exceptional composition and the measure of its remaining unit polynomial are explicit. The conclusion concerns the entire output within the prescribed family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v5](#statement) | The absolute lower bound log(4/3) divided by five for the full lift outside the simultaneous exception. |
| argument | [First nonconstant terms](#orders) | Integral polynomial part and its derivative at each pole. |
| argument | [Area bound](#area) | All negative powers charged to one positive power. |
| argument | [Arithmetic cancellation](#product) | Ordered pairs, resultant units and multiplicities. |
| argument | [Uniform lower bound](#bound) | The weighted mean inequality and the integer ratio cases. |
| argument | [Remaining composition](#exception) | Identification with the remaining critical value polynomial. |
| argument | [Examples](#checks) | Multiple derivative roots and the equality case. |
| argument | [Consequences](#scope) | Exact reduction within the family and the open cases. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors and monic division. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#statement) | The complete lift and measure convention. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#elimination) | The leading coefficient with pole multiplicities. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#denominator) | Integral derivatives and the unit condition. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#branches) | All the disjoint inverse branches. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#area) | Area from a polynomial test. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#area) | Boundary signs in the multiply connected region. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#coefficient) | The ratio-one nonexceptional bound. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#exception) | The exceptional lift and its measure. |
| support | [C1022 v3](Yin_C_G1022_v3.md#checks) | Comparison with the explicit examples. |
| review | [R3183](../audits/reviews/Yin_R_G3183_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3188](../audits/reviews/Yin_R_G3188_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-nonexceptional-pole-ratios)
