---
author: Yin
---

# Five Taylor coefficients of a high derivative at a trace endpoint

<a id="origin"></a>
## The question at zero displacement

On 27 December 2026 UTC I investigated the zero displacement case of [S36](../strategies/Yin_S_G0036.md#mixed) for Sheng Yin as a strategy delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
I developed the argument below in the subsequent proof assignment.
The [prescription in C947 v1](Yin_C_G0947_v1.md#statement) seeks a monic integer polynomial with one root just above two and all remaining roots in \([-2,2]\).
At [zero displacement in C947 v2](Yin_C_G0947_v2.md#limits) the limiting concentration is compatible with a large multiplicity at the endpoint.
The [three coefficients in C947 v1](Yin_C_G0947_v1.md#upper) and the [reversal in C345 v118](Yin_C_G0345_v118.md#ratios) suggest testing more coefficients of the same polynomial.
Here five coefficients constrain an integer count of real roots even when the polynomial has arbitrary real coefficients.
The earlier exclusions serve only as motivation.

<a id="statement"></a>
## A necessary inequality and the endpoint exclusion

Count roots with multiplicity and use natural logarithms.
Let \(A\in\mathbb R[t]\) have degree \(K+d\), where \(K\ge1\) and \(d\ge4\) are integers, and suppose \(A^{(K)}(0)\ne0\).
Define
\[
 f_j=[t^j]\frac{A^{(K)}(t)}{A^{(K)}(0)}
 \qquad(0\le j\le4).
\]
When \(f_4\ne0\) put
\[
 w_j=\frac{\binom{d-4+j}{j}}{(4Kd)^j}
     \frac{\binom{K+4}{4}}{\binom{K+4-j}{4-j}}
     \frac{f_{4-j}}{f_4}\qquad(0\le j\le4),                         \tag{1}
\]
and define \(p_r=(-1)^{r-1}r[t^r]\log(\sum_{j=0}^4 w_jt^j)\) for \(1\le r\le4\) by formal expansion at \(w_0=1\).
If \(f_4\ne0\) and \(A\) has only real roots, then
\[
 \operatorname{dist}(3p_2-2p_3,\mathbb Z_{\ge0})
       \le 8(p_4-2p_3+p_2).                                         \tag{2}
\]

For \(\alpha>0\) write
\[
 B_\alpha(t)=\sum_{j=0}^\infty\frac{t^j}{4^j j!(\alpha)_j},
 \qquad (\alpha)_j=\prod_{i=0}^{j-1}(\alpha+i),\qquad(\alpha)_0=1.
\]
If \(K,d\to\infty\) and \(f_j\to[t^j]B_\alpha(t)\) for \(0\le j\le4\) along a sequence of real-rooted \(A\), then \(\alpha\) is a positive integer.
The [example below](#example) realizes \(\alpha=1\) at both \(2\) and \(-2\) for the same sequence of monic integer polynomials.

Now let \(k,M\to\infty\) be positive integers and put \(n=k+M+1\).
Allow all the data \(c,T,\epsilon\in\mathbb R\), \(\rho>0\) and \(D\in\mathbb R[z]\) to vary along the sequence, with \(\deg D\le M\) and \(D(0)\ne0\).
For \(X=c+\rho(z+z^{-1})\) prescribe
\[
 q(X)=\rho^M(X-T)\big(z^{-M}D(z)+z^M D(z^{-1})\big)+\epsilon
 \qquad(z\ne0).                                                       \tag{3}
\]
For a choice of \(\sigma\in\{-1,1\}\) at each index put \(x=c+2\sigma\rho\), \(s=\rho/M^2\) and \(\Gamma=\{\sigma e^{i\theta}\mid 0\le\theta\le2/M\}\).
Suppose the choices satisfy
\[
 x\ne T,\qquad \frac{s}{|x-T|}\to0,\qquad
 D(z)\ne0\ \text{on }\Gamma,\qquad
 \max_{z\in\Gamma}|D'(z)/D(z)|=o(M).                                \tag{4}
\]
For all sufficiently large indices there is no real-rooted \(S\in\mathbb R[X]\) of degree \(n\) with \(S^{(k)}=\lambda q\) for any nonzero real \(\lambda\).
In particular, this excludes the [C947 v1 prescription (1) with bounds (3)](Yin_C_G0947_v1.md#statement) at \(\rho=1\) or \(1-\rho=o((k/n)^2)\), including \(k=\lceil\sqrt n\log n\rceil\).

<a id="count"></a>
## Extracting an integer count

Write \(A(t)=\sum_i a_it^i\).
Differentiation gives \(a_{K+j}/a_K=f_j/\binom{K+j}{j}\).
If \(A\) is real-rooted, then \(R(t)=t^{K+d}A(1/t)\) is real-rooted since its roots are the reciprocals of the nonzero roots of \(A\).
Zeros of \(A\) at zero lower the degree of \(R\).
The condition \(f_4\ne0\) gives \(R^{(d-4)}(0)=(d-4)!\,a_{K+4}\ne0\), so we may form
\[
 W(t)=\frac{R^{(d-4)}(t/(4Kd))}{R^{(d-4)}(0)} .
\]
Each differentiation preserves real-rootedness since a root of multiplicity \(b\) retains \(b-1\) copies and Rolle's theorem accounts for the remaining roots between consecutive distinct ones.
The coefficient of \(t^j\) in \(W\) for \(0\le j\le4\) is \(\binom{d-4+j}{j}(4Kd)^{-j}a_{K+4-j}/a_{K+4}=w_j\).

Factor \(W(t)=\prod_i(1+u_it)\) with real \(u_i\), allowing the empty product.
Expanding the logarithm through degree four gives \(p_r=\sum_i u_i^r\).
For real \(u\),
\[
 |3u^2-2u^3-\mathbf 1_{\{u\ge1/2\}}|\le8u^2(1-u)^2 .
\]
Indeed the left side equals \(u^2(3-2u)\) below \(1/2\) and \((1-u)^2(1+2u)\) at or above \(1/2\).
Use \(1+2v\le8v^2\) for \(v\ge1/2\) with \(v=1-u\) and \(v=u\), respectively.
Summing gives (2) with the specific integer \(\#\{i\mid u_i\ge1/2\}\) in place of the nearest integer.

<a id="profile"></a>
## The possible parameters of the limiting series

Under the coefficient limits for \(B_\alpha\), the fourth coefficient is eventually nonzero.
For fixed \(0\le j\le4\) the first two factors in (1) together tend to \((4-j)!/(4^j j!\,4!)\), by the finite products in the binomial coefficients.
The last factor tends to \(4^j\,4!(\alpha+4-j)_j/(4-j)!\).
Thus
\[
 w_j\longrightarrow\frac{(\alpha+4-j)_j}{j!}
                 =\binom{\alpha+3}{j}.
\]
These are the first five coefficients of \((1+t)^{\alpha+3}\).
More generally, whenever \(w_j\to\binom{\nu}{j}\) through degree four for real \(\nu\), each \(p_r\to\nu\).
Indeed the logarithm coefficients through degree four are polynomials in \(w_1,\ldots,w_4\) and the limiting logarithm through that degree is \(\nu\log(1+t)\).
The right side of (2) then tends to zero, forcing \(\nu\in\mathbb Z_{\ge0}\).
Taking \(\nu=\alpha+3\) proves the assertion for \(\alpha>0\).

<a id="transfer"></a>
## Recovering coefficients at zero from positive arguments

We give the elementary estimate needed to pass from values inside the trace interval to coefficients at its endpoint.
Suppose real-rooted polynomials \(P\) converge uniformly on every \([a,1]\), \(0<a<1\), to a function \(F\) analytic at zero and nonvanishing on \([1/4,3/4]\).
Then \([t^j]P\to[t^j]F\) for each fixed \(j\).

Indeed \(|P|\) is bounded above and bounded away from zero on \([1/4,3/4]\) eventually.
Set \(b=1/2,\ r=1/4\) and factor
\[
 \frac{P(b+u)}{P(b)}=\prod_i(1+v_i u).
\]
The \(v_i\) are real and \(r|v_i|<1\) since there are no roots on this interval.
For some fixed \(0<\eta<1\) each ratio at \(u=\pm r\) is at least \(\eta\).
Using \(1+y\le e^y\) on each factor gives
\[
 \eta\le \exp\big(\pm r\textstyle\sum_i v_i\big),\qquad
 \eta^2\le\prod_i(1-r^2v_i^2)\le\exp\big(-r^2\textstyle\sum_i v_i^2\big).
\]
Thus \(|\sum_i v_i|+\sum_i v_i^2=O(1)\).
For complex \(u\) we have
\[
 |1+v_i u|^2\le \exp(2v_i\Re u+v_i^2|u|^2).
\]
Multiplying and using \(|P(b)|=O(1)\) bounds \(|P(t)|\) uniformly for \(|t|\le1\).
Integrating \(P(e^{i\theta})e^{-ij\theta}\) against \(d\theta/(2\pi)\) on \([0,2\pi]\) therefore bounds every coefficient by the same constant.

For fixed \(j\) and small \(h>0\), the tail after degree \(j\) in \(P(h)\) is \(O(h^{j+1})\) uniformly by the geometric series, and the same bound holds for \(F(h)\) by analyticity.
Assume inductively that coefficients of lower degree converge, starting with the empty assumption at \(j=0\).
Subtract the two expansions, divide by \(h^j\) and take the limit superior in absolute value at fixed \(h\).
Since \(P(h)\to F(h)\), we get \(\limsup |[t^j]P-[t^j]F|=O(h)\).
Letting \(h\downarrow0\) proves the assertion.

<a id="arc"></a>
## Differentiation on one short arc

The symmetric Laurent expression in parentheses in (3) is a polynomial of degree \(M\) in \(z+z^{-1}\).
Indeed \(z^j+z^{-j}\) starts at \(2,z+z^{-1}\) and satisfies the recurrence with next term equal to \(z+z^{-1}\) times the current term minus the preceding term.
The term with \(j=M\) has coefficient \(D(0)\ne0\), so \(q\) has degree \(M+1\).

Write
\[
 \theta(t)=2\arcsin\frac{\sqrt t}{2M},\qquad z(t)=\sigma e^{i\theta(t)}
 \qquad(0\le t\le1).
\]
Then \(\theta(t)\le2/M\) for large \(M\) and \(c+\rho(z(t)+z(t)^{-1})=x-\sigma st\).
Set
\[
 N=2\rho^M\sigma^M(x-T)D(\sigma),\qquad
 H(t)=\frac{q(x-\sigma st)-\epsilon}{N}.
\]
Since \(D\) is real and \(N\ne0\), (3) gives
\[
 H(t)=\left(1-\frac{\sigma st}{x-T}\right)
      \Re\left(e^{-iM\theta(t)}\frac{D(z(t))}{D(\sigma)}\right).          \tag{5}
\]
The quotient of \(D\) values equals
\[
 \exp\left(\int_0^{\theta(t)}
      i\sigma e^{iu}\frac{D'(\sigma e^{iu})}{D(\sigma e^{iu})}\,du\right)
\]
by differentiation in the upper limit and the initial value at zero.
By (4) the exponent is uniformly \(o(1)\).
Also \(M\theta(t)=\sqrt t+O(M^{-2})\) uniformly by the Taylor expansion of the arcsine, so \(H(t)\to\cos\sqrt t\) uniformly on \([0,1]\).

On each \([a,1]\) with \(0<a<1\) we have
\[
 M\theta'(t)=\frac{1}{2\sqrt t\sqrt{1-t/(4M^2)}}\longrightarrow\frac1{2\sqrt t}
\]
uniformly.
The derivative of the integral in the exponent is \(o(M)O_a(1/M)=o(1)\) there.
The first factor of (5) tends to one with derivative tending to zero by (4).
Differentiating (5) therefore gives
\[
 P(t)=-2H'(t)=\frac{2\sigma s}{N}q'(x-\sigma st)
       \longrightarrow\frac{\sin\sqrt t}{\sqrt t}                     \tag{6}
\]
uniformly on each such interval, independently of \(\epsilon\).

Suppose completions exist along a subsequence.
Then \(P\) has only real roots by Rolle's theorem applied to \(S\) through order \(k+1\).
The limit in (6) is nonzero on \([1/4,3/4]\) and its series at zero is \(\sum_{j\ge0}(-t)^j/(2j+1)!\).
The [coefficient estimate](#transfer) gives \(P(0)\to1\) and coefficientwise convergence in (6).
Take \(A(t)=S(x+\sigma st)\), \(K=k+1\) and \(d=M\).
By the chain rule and \(S^{(k)}=\lambda q\),
\[
 \frac{A^{(K)}(t)}{A^{(K)}(0)}
   =\frac{P(-t)}{P(0)}
   \longrightarrow\sum_{j\ge0}\frac{t^j}{(2j+1)!}=B_{3/2}(t)
 \quad\text{coefficientwise}.
\]
The factorial identity follows by separating the even and odd factors.
The [restriction on the parameter](#profile) excludes \(3/2\), since the limiting count would be \(9/2\).
This proves the assertion for arbitrary \(\epsilon\).

<a id="zero"></a>
## The original prescription at zero displacement

Take \(k\to\infty\), \(k=o(n)\), \(M=n-k-1\), \(\delta=k/n\), \(L=\binom nk\), \(c=0\), \(T=2\cosh(1/\log^2 n)\) and \(1-\rho=o(\delta^2)\), allowing \(\rho=1\).
In [C947 v1, (1) and (3)](Yin_C_G0947_v1.md#statement) one has \(|\epsilon|\le1/(2L)\), \(D(0)=1\), \(\deg D\le M\), no zero of \(D\) on the closed unit disk, and
\[
 \max_{|z|=1}\big|\log |D(z)|\big|=o(k\log(n/k)),\qquad
 \max_{|z|=1}|D'(z)/D(z)|=o(n).
\]
Here \(D\in\mathbb R[z]\) and \(\epsilon\in\mathbb R\), so (3) defines a real monic \(q\) since \(D(0)=1\) and the scale factor is \(\rho^M\).
At \(\sigma=-1\) we have \(|x-T|=2\rho+T\ge2\rho\) and \(M\sim n\), so (4) holds.
The monic normalization \(S^{(k)}/k!=Lq\) corresponds to \(\lambda=k!L\).
Thus the exclusion applies even if the remaining coefficients of \(S\) are allowed to be real and its roots may lie anywhere on the real line.

These bounds also let us see the obstruction directly at order \(k\).
Indeed \(M|\log\rho|=o(k^2/n)=o(k)\), and \(L\ge(n/k)^k\) by multiplying \((n-i)/(k-i)\ge n/k\) for \(0\le i<k\).
Hence \(\epsilon/N\to0\) by the bound on \(\log|D(-1)|\).
Under a real-rooted completion the polynomials \(q(x-\sigma st)/N=H(t)+\epsilon/N\) would be real-rooted and tend uniformly on \([0,1]\) to \(\cos\sqrt t\).
This limit is nonzero on \([1/4,3/4]\).
Applying the [same coefficient estimate](#transfer) and reflecting \(t\), we would have
\[
 \frac{A^{(k)}(t)}{A^{(k)}(0)}=\frac{q(x+\sigma st)}{q(x)}
      \longrightarrow\sum_{j\ge0}\frac{t^j}{(2j)!}=B_{1/2}(t)
 \quad\text{coefficientwise}.
\]
This violates (2) with \(K=k\) and \(d=M+1\), since the limiting count would be \(7/2\).

<a id="example"></a>
## An integral example with parameter one

Let \(k=\lceil\sqrt n\log n\rceil\) and \(H_0=n/k\).
Choose \(k\) positive integers \(d_i\) with sum \(n-k-1\), of which \(\lfloor k/2\rfloor\) are within \(O(1)\) of \((1-1/\sqrt2)H_0\) and the rest within \(O(1)\) of \((1+1/\sqrt2)H_0\).
Indeed the floors of these targets have sum \(n+O(H_0+k)=n+O(k)\) since \(n/k^2\to0\).
Distributing the required integer correction as evenly as possible changes each by \(O(1)\), preserving positivity for large \(n\).
Averaging the squares of the two target ratios gives \(3/2\), so \(\sum_i d_i^2\sim3n^2/(2k)\).

Use the [monic Chebyshev polynomials of the second kind](Yin_C_G0345_v117.md#chebyshev) given by \(V_0=1,\ V_1=X,\ V_{j+1}=XV_j-V_{j-1}\).
Put
\[
 S(X)=(X-3)(X^2-4)^k\prod_{i=1}^k V_{d_i-1}(X).
\]
The recurrence gives integer coefficients and leading coefficient one, and the degree is \(1+2k+\sum_i(d_i-1)=n\).
The sine addition formula and the recurrence give \(V_{d-1}(2\cos v)=\sin(dv)/\sin v\) for \(0<v<\pi\).
The \(d-1\) roots of \(V_{d-1}\) are \(2\cos(j\pi/d)\), \(1\le j<d\), symmetric about zero.
As \(v\to0\) for fixed \(d\), the quotient is \(d(1-(d^2-1)v^2/6+O_d(v^4))\) and \(2\cos v=2-v^2+O(v^4)\).
Thus for either sign \(\sigma\),
\[
 \sum_{V_{d-1}(y)=0}\frac1{2-\sigma y}
   =\frac{V_{d-1}'(2)}{V_{d-1}(2)}=\frac{d^2-1}{6}.
\]

At \(2\sigma\) omit the \(k\) copies of that root and put \(u_y=1/(2-\sigma y)\) for every remaining root \(y\) of \(S\).
The opposite endpoint contributes \(k/4\) to their sum and the root at three contributes \(1/(2-3\sigma)\).
Consequently
\[
 U=\sum_y u_y\sim\frac{n^2}{4k},\qquad
 \sum_y|u_y|=U+O(1),\qquad \max_y|u_y|=O(H_0^2)=o(U).
\]
The maximum bound follows by positivity within each Chebyshev factor and its sum above.
For each fixed \(j\) the elementary symmetric sum \(e_j\) of these numbers satisfies \(e_j\sim U^j/j!\).
Indeed \(e_0=1\) and \(e_1=U\).
For \(j\ge2\) the terms with distinct indices in \(U^j\) sum to \(j!e_j\).
Choosing a repeated pair of positions bounds the total absolute contribution of all other terms by \(\binom{j}{2}\max_y|u_y|(\sum_y |u_y|)^{j-1}=o(U^j)\).

Now \(S(2\sigma+\sigma v)\) is a nonzero constant times \(v^k\prod_y(1+u_yv)\).
Differentiation gives
\[
 [t^j]\frac{S^{(k)}(2\sigma+\sigma t/n^2)}{S^{(k)}(2\sigma)}
       =\binom{k+j}{j}n^{-2j}e_j
       \longrightarrow\frac1{4^j(j!)^2}=[t^j]B_1(t).
\]
Both signs use the same \(S\).
In the monic lift \(z^nS(z+z^{-1})\) each trace \(y\) gives the factor \(z^2-yz+1\).
All roots from traces in \([-2,2]\) have modulus one, and the trace three gives the pair \((3\pm\sqrt5)/2\).
By the [one-variable Mahler formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) the total natural logarithmic measure is the fixed positive number \(\log((3+\sqrt5)/2)\).

<a id="limits"></a>
## Scope of the test

The exclusion uses real-rootedness of the entire polynomial and the local conditions (4) at one endpoint.
For any \(c,T,\rho\) at least one endpoint has \(|x-T|\ge2\rho\), and the bound on \(D'/D\) is needed on the arc at the chosen endpoint.
An application to rounded coefficients requires verification of the representation and the local hypotheses for those coefficients.
The integer condition on \(\alpha\) is necessary for the stated five limits and supplies no sufficiency criterion for a prescribed derivative.
The example realizes one such parameter with a fixed exterior root and gives no sequence of positive measures tending to zero.
The exclusion gives no general lower bound for the unrestricted Lehmer problem.

## Assessment history

### Decision five-coefficient-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:25 |
| status | proved |
| reason | I accept the finite count test, the restriction on the series parameter, the real-root exclusion and the integral example after R2404. The normalization on an arc uses one endpoint only. After differentiation the additive constant disappears. Reversal and the second differentiation remove the unspecified integration constants. The count limits are incompatible with the required half integer. The one exterior trace is the aim in the introduction of v1, while the statement of v1 allows all roots above the indicated endpoint. The example has fixed positive measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C947 v3](#statement) | Necessary conditions on five Taylor coefficients of a high derivative and exclusion of real-rooted completions including at zero displacement. |
| argument | [Root count](#count) | An integer approximation from three power sums and the reversed derivative. |
| argument | [Limiting series](#profile) | Restriction to positive integer parameters. |
| argument | [Local convergence](#transfer) | Recovering the coefficients from an interval of real values. |
| argument | [One arc](#arc) | Differentiating to remove the additive constant. |
| argument | [Zero displacement](#zero) | Use at the original normalization. |
| argument | [Integral example](#example) | Parameter one at both endpoints and the actual positive measure. |
| argument | [Scope](#limits) | The local hypotheses and their limits. |
| dependency | [C947 v1](Yin_C_G0947_v1.md#statement) | Original divided derivative data for the specialization. |
| dependency | [C345 v117](Yin_C_G0345_v117.md#chebyshev) | The Chebyshev recurrence used in the example. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The measure of the reciprocal lift. |
| support | [C947 v1](Yin_C_G0947_v1.md#origin) | Location of the original aim with one exterior trace. |
| support | [C947 v2](Yin_C_G0947_v2.md#limits) | The zero displacement question in the limiting transform. |
| support | [C947 v1](Yin_C_G0947_v1.md#upper) | The earlier use of three coefficients. |
| support | [C345 v118](Yin_C_G0345_v118.md#ratios) | Earlier reversal argument. |
| review | [R2404](../audits/reviews/Yin_R_G2404_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-five-coefficient-obstruction)
