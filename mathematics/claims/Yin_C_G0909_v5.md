---
author: Yin
---

# A power-law tail for reciprocal polynomials with all off-circle roots real

<a id="real-tail"></a>
## A fixed absolute first moment above the inverse square root of the logarithmic house

Let \(P\) be a monic reciprocal integer polynomial of positive logarithmic Mahler measure, with unit constant coefficient and every root outside the unit circle real.
The interior roots are then real as well.
This includes reciprocal unit minima for which all the trace conjugates \(\alpha+\alpha^{-1}\) are real, with any number of exterior conjugates.
Put \(b=\log\max_{P(z)=0}|z|>0\).
Take any integer \(h\ge1\) and any ratio \(D\) of monic cyclotomic products, write \(\mu=h\,m(P)\), and center the circle logarithm by setting \(f=\log|P^hD|-\mu\).
All circle integrals use probability Haar measure.
There are absolute constants \(c,\delta,\mu_0>0\) such that for \(0<\mu<\mu_0\),
\[
 \int_{\{|f|>c\,\max(b^{-1/2},\,1/(b\|f\|_1))\}}|f|\,d\nu\ge\delta.
 \tag{1}
\]
In particular a fixed upper bound \(D_0>0\) on \(\|f\|_1\) gives the tail at level \(c/(bD_0)\).
The proof gives \(\|f\|_2\gg b^{-1/2}\).
The constants are uniform in the number, sizes and signs of the exterior roots, all multiplicities and the cyclotomic correction.
For a full power of a seed of logarithmic house \(b_0\), the \(a\)-th power list has \(b=ab_0\) and \(\mu=ha\,m(P_0)\), with the original multiplicities retained.
For a Salem seed, \(b_0=\log\tau\).

The [general signed-correction tail](Yin_C_G0909_v4.md#tail) permits nonreal exterior roots.
The [single-pair Euler estimate](Yin_C_G0904_v223.md#crossing) forces a finite-band quadratic lower bound.
Here simultaneous contributions of all real pairs and bounded individual tests give a lower bound on the actual tail in value.

<a id="real-crossing"></a>
## One crossing for all reciprocal pairs

In the full multiset of \(P^h\), write each off-circle pair as \(\epsilon_i e^{\beta_i},\epsilon_i e^{-\beta_i}\), with \(\epsilon_i=\pm1\) and \(0<\beta_i\le b\).
Then \(\sum_i\beta_i=\mu\).
For \(F=P^hD\), let \(s_j\) be the signed sum of the \(j\)-th powers of the projected directions of its zeros and poles, and let \(t_j\) use their original values.
With \(\phi(x)=2(\cosh x-1)\),
\[
 t_j-s_j=\sum_i\epsilon_i^j\phi(j\beta_i).
\]
The [integral Euler coordinate](Yin_C_G0904_v176.md#integrality) gives
\[
 U_n(t):=\frac1n\sum_{d\mid n}\mu_{\rm M}(d)t_{n/d}\in\mathbb Z .
\]
Indeed the reversed signed product is an integral rational series with constant coefficient one, and the integer exponents of its formal factors \(1-z^n\) are precisely \(U_n(t)\).

For \(u>0\) put \(A(u)=u^{-1}\sum_i\phi(u\beta_i)\).
This continuous function increases strictly from zero to infinity by the positive even-power series for \(\phi\).
Choose \(T\) with \(A(T)=1/2\) and write \(x=Tb\).
Uniformly as \(\mu\to0\), \(x\to\infty\), since \(A(T)\le\mu\sup_{0<y\le x}\phi(y)/y\).
Also \(x=O(\log(1/b))\) for small \(b\), since the term with \(\beta_i=b\) gives \(\phi(x)\le x/(2b)\), and \(b\le\mu\).
For \(u>0\) the logarithmic derivative of \(\phi(u\beta_i)/u\) is
\(\beta_i\coth(u\beta_i/2)-1/u\le b+1/u\).
The derivative of \(\log A\) satisfies the same bound, as a weighted average.
It follows that \(2/5\le A(n)\le3/5\) throughout \(I=\{n\in\mathbb N:|n-T|\le1/(20b)\}\) for all sufficiently small \(\mu\).
This interval has \(N\asymp1/b\) integers and \(n\asymp T\) throughout.

For even \(n\in I\) the identity term in \(U_n(t-s)\) equals \(A(n)\), since every exterior sign then has \(n\)-th power one.
To bound the remaining terms, set \(E(y)=\sum_{d=2}^{\infty}\phi(y/d)\).
The estimate \(\phi(v)\le v^2 e^v\) gives \(E(y)\le C y^2e^{y/2}\).
Consequently \(E(y)/\phi(y)\to0\) as \(y\to\infty\).
Choose a fixed \(Y\) so large that \(E(y)\le\phi(y)/20\) for \(y>Y\), and use \(E(y)\le C_Y y\) for \(0\le y\le Y\).
Then the total absolute error from the proper divisors is at most
\[
                  \frac1n\sum_i E(n\beta_i)
                        \le C_Y\mu+A(n)/20.
\]
This is less than \(1/10\) for sufficiently small \(\mu\).
Thus \(U_n(t-s)\in[1/4,3/4]\), and \(|U_n(s)|\ge1/4\) on all even indices in \(I\).
In this argument a small \(\beta_i\) is charged to its radial mass, independently of how many such pairs occur.

<a id="real-rows"></a>
## Fourier tests before and after truncation

Let \(g\) be the signed boundary log after radial projection of all the zeros and poles of \(F\), taking the monic factors on their projected roots.
It has mean zero and \(\widehat g(j)=-s_j/(2j)\) for \(j>0\), since all signed lists are invariant under conjugation.
The [radial projection identity](Yin_C_G0916_v1.md#projection) gives \(\|f-g\|_1\le2\mu\).
Indeed the unsigned contribution of \(P^h\) to the projection difference is pointwise nonnegative with mean \(\mu\), while every factor of \(D\) already lies on the circle.
For an integrable \(u\) put
\[
 B_n u=\sum_{j\mid n}\mu_{\rm M}(n/j)\frac jn\,\widehat u(j).
\]
Thus \(B_ng=-U_n(s)/2\), and \(|B_nu|\le(\sigma_1(n)/n)\|u\|_1\).

There is a set \(S\) of \(\gg N\) even indices of \(I\) with \(\sigma_1(n)/n\le C_0\) for an absolute \(C_0\).
In fact
\[
 \sum_{n\in I}\frac{\sigma_1(n)}n
 \le\sum_{d\le2T}d^{-1}(N/d+1)\ll N+\log(2T)\ll N.
\]
The final comparison follows from \(T\ll b^{-1}\log(1/b)\).
Taking \(C_0\) sufficiently large leaves a fixed positive proportion after restriction to even indices.
For every \(n\in S\), therefore, \(|B_nf|\ge1/8-2C_0\mu\ge1/16\) for small enough \(\mu\).

The joint bound on these same rows is
\[
                       \sum_{n\in S}|B_n u|^2\le C_1^2\|u\|_2^2 .
 \tag{2}
\]
For the matrix of the \(B_n\) on positive Fourier coefficients, an absolute row sum of its Gram matrix is at most
\[
  C T^{-2}\sum_{j\mid n}j^2(N/j+1)
       \le C T^{-2}\big(N\sigma_1(n)+n^2\zeta(2)\big)\ll1 .
\]
Here \(j\) has at most \(N/j+1\) multiples in \(I\), and \(\sum_{j\mid n}j^2\le n^2\zeta(2)\).
The symmetric absolute Gram bound and Parseval give (2).

Choose \(\delta=1/(32C_0)\).
If the absolute first moment above a threshold \(K\) were less than \(\delta\), every selected test on \(u=f\,{\bf1}_{\{|f|\le K\}}\) would still have modulus at least \(1/32\).
Thus (2) would force \(\|u\|_2^2\ge c_1/b\) with an absolute \(c_1>0\).
But \(\|u\|_2^2\le\min(K^2,K\|f\|_1)\).
Taking \(K=c\max(b^{-1/2},1/(b\|f\|_1))\) contradicts the preceding bound for sufficiently small absolute \(c>0\), using the corresponding one of the two upper estimates.
The selected tests ensure \(\|f\|_1>0\).
Applying (2) directly to \(f\), whose logarithmic singularities are square integrable, yields the claimed \(L^2\) estimate.

## Assessment history

### Decision real-pair-crossing

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:07 |
| status | proved |
| reason | A common crossing interval for the real reciprocal pairs gives a power-law tail of the corrected boundary logarithm, uniformly in multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Power-law bound](#real-tail) | Power-law bound. |
| argument | [Common crossing for all real reciprocal pairs](#real-crossing) | Common crossing for all real reciprocal pairs. |
| argument | [Fourier rows and value truncation](#real-rows) | Fourier rows and value truncation. |
| dependency | [Integral Euler coordinates](Yin_C_G0904_v176.md#integrality) | Integral Euler coordinates. |
| dependency | [Radial projection estimate](Yin_C_G0916_v1.md#projection) | Radial projection estimate. |
| review | [Independent review](../audits/reviews/Yin_R_G1175_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-real-pair-crossing)
