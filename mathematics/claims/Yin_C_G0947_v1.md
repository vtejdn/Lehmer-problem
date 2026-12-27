---
author: Yin
---

# Endpoint multiplicity and integral completion of a divided derivative

<a id="origin"></a>
## The trace polynomial construction

I investigated [S36](../strategies/Yin_S_G0036.md#mixed) for Sheng Yin in two strategy assignments on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
In the first assignment, after the [carry obstruction for permuted products](Yin_C_G0946_v2.md#statement), I proposed prescribing a divided derivative of a monic integer trace polynomial \(S\).
In the second I found that integrality and the distribution of derivative roots impose incompatible bounds on the multiplicity of \(-2\).
The aim was to obtain one root \(b>2\) tending to two with every other root of \(S\) in \([-2,2]\).
Each root \(x\) contributes \(z^2-xz+1\) to \(z^{\deg S}S(z+z^{-1})\), so the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) would be \(\log((b+\sqrt{b^2-4})/2)\).

<a id="statement"></a>
## Two restrictions at the left endpoint

Consider a sequence of positive integers \(n,k\) with \(k\to\infty\) and \(k=o(n)\).
All logarithms are natural.
Put
\[
 m=n-k,\qquad M=m-1,\qquad \delta=k/n,\qquad h=\log(n/k),\qquad L=\binom nk .
\]
Let \(q\) be real monic of degree \(m\) and put \(Q=Lq\).
A completion here is a monic \(S\in\mathbb Z[X]\) of degree \(n\) with \(S^{(k)}/k!=Q\) and all roots in \([-2,\infty)\).
Count roots with multiplicity throughout.

The proposed family has the form
\[
 q\big(\rho(z+z^{-1})\big)
 =\rho^M\big(\rho(z+z^{-1})-T\big)
       \big(z^{-M}D(z)+z^M D(z^{-1})\big)+\epsilon ,
 \qquad z\ne0.                                                       \tag{1}
\]

**General criterion.**
For arbitrary \(q\), suppose its roots \(y_1,\ldots,y_m\) are real and greater than \(-2\).
Set
\[
 U=\sum_i(2+y_i)^{-1},\qquad V=\sum_i(2+y_i)^{-2},\qquad
 \lambda=kV/U^2 .
\]
For some fixed \(A>0\) suppose that \(I=[-2,-2+A\delta^2]\) satisfies
\[
 \#\{i\mid y_i\in I\}\ge k,\qquad
 \log\max(1,\sup_I|q|)=o(kh).                                       \tag{2}
\]
If \(\limsup\lambda<1\), then for all sufficiently large \(n\) no completion exists.

**Corollary for (1).**
Fix \(C>1/2\), take \(\rho=1-C\delta^2\), \(T=2\cosh(1/\log^2 n)\) and \(|\epsilon|\le 1/(2L)\) with \(\epsilon\) real.
Suppose \(D\in\mathbb R[z]\) has degree at most \(M\), constant coefficient one and no zero in the closed unit disk, with
\[
 \max_{|z|=1}\big|\log |D(z)|\big|=o(kh),\qquad
 \max_{|z|=1}|D'(z)/D(z)|=o(n).                                     \tag{3}
\]
Then (2) holds and \(\lambda\to1/\sqrt{2C}\), so for all sufficiently large \(n\) no completion exists.
In fact, writing \(l\) for the multiplicity of \(-2\) in \(S\), the general bounds along any sequence of completions under (2) would give
\[
 \frac12-o(1)\le\frac lk\le\frac{\lambda}{1+\lambda}+o(1)
      =\frac{1}{1+\sqrt{2C}}+o(1),                                  \tag{4}
\]
where the last equality uses the hypotheses of the corollary.

<a id="lower"></a>
## Vanishing of integer Taylor coefficients

Suppose there is a completion.
The ordered roots of a real-rooted polynomial bracket the corresponding derivative roots, since each root of multiplicity \(r\) contributes \(r-1\) copies and Rolle's theorem accounts for the remaining roots between distinct neighbors.
Iterating from \(S\), the first \(k-j\) roots of \(S^{(j)}\) lie in \(I\) for \(0\le j<k\), since each is at least \(-2\) and at most the corresponding root of \(Q\).
Thus
\[
 \left|\frac{S^{(j)}(-2)}{j!}\right|
 \le \binom{k}{j}(A\delta^2)^{k-j}\sup_I|Q| .                        \tag{5}
\]
Indeed, if the left side is nonzero, let \(W\) be the monic product of the linear factors for these \(k-j\) roots.
The polynomial \(S^{(j)}-S^{(j)}(-2)W/W(-2)\) has at least \(k-j+1\) zeros in \(I\).
Repeated application of Rolle's theorem gives a zero of its derivative of order \(k-j\) in \(I\).
Now \(W^{(k-j)}=(k-j)!\) and \(|W(-2)|\le(A\delta^2)^{k-j}\), giving (5).

The inequalities \((n-i)/(k-i)\ge n/k\) for \(0\le i<k\) and \(\log(k!)\ge\int_1^k\log t\,dt\) give \((n/k)^k\le L\le(en/k)^k\).
By (2) and \(\binom{k}{j}\le2^k\), the logarithm of the right side of (5) is at most \(-(k-2j)h+o(kh)\) uniformly in \(j\).
For each fixed \(0<\eta<1/2\) it is negative throughout \(j\le(1/2-\eta)k\) eventually.
These Taylor coefficients are integers by expansion of \(S(-2+t)\), so they vanish, giving the lower bound in (4).

<a id="upper"></a>
## Three coefficients at the endpoint

Since \(Q(-2)\ne0\), we have \(l\le k\).
Write
\[
 (-1)^n S(-2-t)=t^l B(t),\qquad B(t)=\sum_{j=0}^{n-l} a_jt^j,\qquad s=k-l .
\]
All roots of \(B\) are strictly negative, so every \(a_j>0\).
The first three coefficients of \((-1)^mQ(-2-t)\) are \(a_s,(k+1)a_{s+1},(k+1)(k+2)a_{s+2}/2\) by taking \(k\) derivatives in \(t\) and dividing by \(k!\).
Dividing by \(a_s\) gives the polynomial \(\prod_i(1+t/(2+y_i))\), whose linear and quadratic coefficients are \(U\) and \((U^2-V)/2\).

Use [Newton's inequality in C345 v118](Yin_C_G0345_v118.md#ratios) at index \(s+1\) of \(B\).
Indeed \(B^{(s)}\) has degree \(m\) and negative roots \(-r_i\) by Rolle's theorem.
For its constant, linear and quadratic coefficients \(b_0,b_1,b_2\), Cauchy–Schwarz gives
\[
 2b_2/b_0=(b_1/b_0)^2-\sum_i r_i^{-2}
 \le (1-1/m)(b_1/b_0)^2,\qquad b_1/b_0=\sum_i r_i^{-1}.
\]
Substituting \(b_j=(s+j)!\,a_{s+j}/j!\) and dropping the factor \(1-1/m\) gives \(a_s a_{s+2}/a_{s+1}^2\le (s+1)/(s+2)\).
Hence
\[
 \frac V{U^2}
 =1-\frac{k+2}{k+1}\frac{a_s a_{s+2}}{a_{s+1}^2}
 \ge \frac{l}{(k+1)(k-l+2)}.                                       \tag{6}
\]
Solving for \(l/k\) gives the upper bound \(\lambda(1+1/k)(1+2/k)/(1+\lambda(1+1/k))\), which is \(\lambda/(1+\lambda)+O(1/k)\) uniformly for \(\lambda\ge0\).
If \(\limsup\lambda<1\), this contradicts the lower bound in (4).

<a id="phase"></a>
## Roots of the scaled Chebyshev expression

Define \(F_0=2\), \(F_1=X\) and \(F_{j+1}=XF_j-F_{j-1}\) for \(j\ge1\).
Induction gives \(F_j(z+z^{-1})=z^j+z^{-j}\).
Writing \(D(z)=\sum_{i=0}^M d_i z^i\), we have
\[
 z^{-M}D(z)+z^M D(z^{-1})=F(z+z^{-1}),\qquad F=\sum_{i=0}^M d_iF_{M-i}.
\]
Thus \(F\) is monic of degree \(M\) since \(d_0=1\).
Write \(D(e^{i\theta})=|D(e^{i\theta})|e^{i\alpha(\theta)}\) using a continuous argument with \(\alpha(0)=\alpha(\pi)=0\).
Indeed each factor \(1-z/\xi\) for a zero \(\xi\) of \(D\) has positive real part on the unit circle, and at \(z=\pm1\) the arguments cancel in conjugate pairs while real factors are positive.
Thus \(\psi(\theta)=M\theta-\alpha(\theta)\) runs from zero to \(M\pi\) with \(\psi'=M+o(n)\) uniformly, since \(\alpha'=\Im(izD'(z)/D(z))\) at \(z=e^{i\theta}\).
The points \(\psi(\theta_j)=j\pi\) partition \([0,\pi]\) into intervals of lengths \((1+o(1))\pi/M\) uniformly.
At these points \(F(2\cos\theta_j)=2(-1)^j|D(e^{i\theta_j})|\), so \(F\) has all \(M\) roots in \((-2,2)\).

We have \(T-2\ge(\log n)^{-4}\), \(-M\log\rho=O_C(k^2/n)=o(k)\) and \(\log n=h+\log k=o(kh)\).
It follows from (3) and \(L\ge e^{kh}\) that
\[
 |\epsilon|<2\rho^M(T-2)\min_{|z|=1}|D(z)|
\]
eventually.
Thus \(q(2\rho\cos\theta_j)\) has sign \((-1)^{j+1}\).
Also \(F(2/\rho)\ge F(2)=2D(1)>0\) by its monic factorization, giving \(q(2)<0\).
As \(q\) is monic of degree \(M+1\), the changes of sign give exactly one root above two and exactly one root in each angular interval.
For the root \(b_m>2\), (1) gives \(|b_m-T|\le|\epsilon|/(2\rho^M D(1))\) since \(F\) increases on \([2,\infty)\).
The \(k\) roots closest to \(-2\) have angles \(\pi-t\) with \(0\le t\le2\pi\delta\) eventually.
Since \(2-2\rho\cos t\le 2C\delta^2+t^2\), we may take \(A=2C+4\pi^2\) in (2).

<a id="size"></a>
## The local supremum and the inverse moments

For \(X\in I\cap[-2\rho,2\rho]\) use \(|z|=1\) in (1).
For \(-2\le X<-2\rho\) use \(z=-e^v\) with \(1\le\cosh v=-X/(2\rho)\le1/\rho\) and \(v\ge0\).
Then \(v=O_C(\delta)\) by \(\cosh v\ge1+v^2/2\).
Each coefficient of \(D\) has modulus at most \(\max_{|z|=1}|D(z)|\) by Fourier integration.
The Laurent expression for \(F\) is therefore bounded on both parts by \(2(M+1)e^{O_C(k)}\max_{|z|=1}|D(z)|\).
Since \(X-T\) stays bounded there, (3) proves the supremum bound in (2).

For \(p=1,2\) put \(f_p(t)=(2-2\rho\cos t)^{-p}\) on \([0,\pi]\).
The means for \(p=1,2\) are respectively \(1/(2\sqrt{1-\rho^2})\) and \(1/(4(1-\rho^2)^{3/2})\).
Indeed for \(a>b>0\) the substitution \(u=\tan(t/2)\) gives
\[
 \frac1\pi\int_0^\pi\frac{dt}{a-b\cos t}
 =\frac2\pi\int_0^\infty\frac{du}{a-b+(a+b)u^2}
 =\frac1{\sqrt{a^2-b^2}} .
\]
The negative derivative in \(a\) gives the second mean at \(a=2,b=2\rho\), since the denominator stays bounded away from zero locally for each \(\rho<1\).

Use the reflected partition in \(t=\pi-\theta\), sampling \(f_p\) at the root in each interval.
By monotonicity the error on each interval is bounded by its length times the drop of \(f_p\) there.
Summing gives an error at most the largest length times \(f_p(0)-f_p(\pi)\).
The relative error is \(O_C(1/(M\delta))=o(1)\) by the two means.
Replacing every length by \(\pi/M\) changes the sum by a relative \(o(1)\) since all terms are positive.
The root above two contributes \(O(1)\) to each sum.
Consequently
\[
 U\sim\frac{M}{2\sqrt{1-\rho^2}},\qquad
 V\sim\frac{M}{4(1-\rho^2)^{3/2}},\qquad
 \lambda\sim\frac{k}{M\sqrt{1-\rho^2}}\longrightarrow\frac1{\sqrt{2C}} .
\]

<a id="limits"></a>
## Scope of the exclusion

For \(k=\lceil\sqrt n\log n\rceil\) and \(C=1\), (4) would give the incompatible bounds \(1/2-o(1)\) and \(\sqrt2-1+o(1)\).
Any use for a rounding procedure requires verification of (1) and (3) with the stated error bound.
At \(C=1/2\) the two limiting bounds coincide.
The argument does not exclude integer polynomials having nonreal roots or roots below \(-2\), and the unrestricted gap question remains open.

## Assessment history

### Decision left-endpoint-multiplicity

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:31 |
| status | proved |
| reason | I accept (4), the general criterion and the sufficient conditions (1) through (3) after R2391. Interpolation uses precisely the first roots forced by repeated interlacing. I checked the coefficient ratios in the Newton estimate and the monotone sums near the endpoint. The inequalities separate for each fixed C greater than one half. At equality this comparison alone does not exclude a completion. The verification of any particular rounding scheme against (3) is separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C947 v1](#statement) | Conditions on a divided derivative that preclude any monic integral completion with all roots at least minus two. |
| argument | [Integrality](#lower) | The cost of a nonzero divided derivative at the left endpoint. |
| argument | [Newton inequality](#upper) | Upper bound on the same multiplicity by two inverse moments. |
| argument | [Phase cells](#phase) | Distribution of the compact roots and the inverse moments. |
| argument | [Interval size](#size) | Bounds on the polynomial on the short interval. |
| argument | [Scope](#limits) | Restrictions on the analytic data and on the use of the conclusion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure of a reciprocal lift. |
| dependency | [C345 v118](Yin_C_G0345_v118.md#ratios) | Coefficient ratios in the normalized Newton inequality. |
| support | [C946 v2](Yin_C_G0946_v2.md#statement) | The earlier obstruction that motivated the new construction. |
| review | [R2391](../audits/reviews/Yin_R_G2391_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-left-endpoint-multiplicity)
