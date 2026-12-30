---
author: Yin
---

# Integrality of finite free sums and the Mahler measure of an averaged edge

<a id="origin"></a>
## Averaging the position of one edge

I developed this argument on 30 December 2026 UTC as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The construction question in [S41](../strategies/Yin_S_G0041.md#route) asks for an integer polynomial of small positive total logarithmic Mahler measure without starting from a prescribed small positive measure.
[L460 v1](../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) gives sufficient coefficient divisibilities for integral finite free sums.
Here I derive a necessary divisibility from the variance of one input.
The example below starts with integral diagonal matrices and gives averages whose exterior roots contribute a positive sum tending to zero.
The coefficient calculation detects the denominator that prevents the resulting family from answering the construction question.

<a id="statement"></a>
## A variance condition and a gap for one edge

Let \(n\ge2\) and let \(p(x)=\prod_{i=1}^n(x-a_i)\in\mathbb Z[x]\) with every \(a_i\in[-2,2]\), counting multiplicities.
Write
\[
 \mu=\frac1n\sum_i a_i,\qquad s=\frac1n\sum_i a_i^2,\qquad
 V=s-\mu^2,\qquad g=\gcd(n,3).
\]
Call a monic polynomial centered if its roots sum to zero.
The input \(p\) is scalar if all the \(a_i\) coincide.

**Variance condition.**
Let \(q(x)=\sum_{j=0}^n c_jx^{n-j}\in\mathbb Z[x]\) with \(c_0=1,\ c_1=0,\ c_2=-k\) and \(k>0\).
The remaining coefficients are arbitrary.
Use the [symmetric additive convolution of MSS15, arXiv v2, Definition 1.1, p. 2, equation (1)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) in dimension \(n\).
If \(F=p\boxplus_n q\) has integer coefficients, then
\[
  2k\mu\in\mathbb Z,\qquad
  \frac{4gk^2 V}{n-1}\in\mathbb Z.                                      \tag{1}
\]
For nonscalar \(p\) this implies \(n-1\le48k^2\).
When \(p\) is centered the stronger conclusions are
\[
 \frac{gkV}{n-1}\in\mathbb Z,\qquad
 n(n-1)\mid 2ghk,\qquad h=-[x^{n-2}]p=\frac{ns}{2}.                   \tag{2}
\]
In particular \(n(n-1)\mid 6hk\), and for centered nonscalar \(p\) one has \(n-1\le12k\).

**One edge.**
For any real \(k>0\), take \(q=x^n-kx^{n-2}\) and put
\[
 F=p-\frac{k}{n(n-1)}p'',\qquad P(z)=z^nF(z+z^{-1}).                 \tag{3}
\]
Then \(F=p\boxplus_n q\) is real-rooted and is the average characteristic polynomial obtained by joining two distinct coordinates of \(\operatorname{diag}(a_1,\ldots,a_n)\) by a symmetric edge of weight \(\sqrt{k}\), uniformly over unordered pairs.
We use the [reciprocal lift of C345 v952](Yin_C_G0345_v952.md#statement) and the [total logarithmic Mahler measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(H(z)=b\prod_i(z-\alpha_i)\ne0\) this means
\[
 m(H)=\log|b|+\sum_i\log\max(1,|\alpha_i|)
\]
with natural logarithms and multiplicities.

If \(k>4\), some root \(t\) of \(F\) satisfies \(|t|\ge\sqrt{k}\).
If \(P\) is integral then \(F\) is integral and \(k\) is a positive integer.
There exists an absolute \(\delta>0\) such that every integral \(P\) in (3) satisfies \(m(P)=0\) or \(m(P)\ge\delta\).
The same alternative holds, after decreasing \(\delta\) if necessary, for every nonzero scalar multiple of \(P\) with integer coefficients.

**A rational family.**
For even \(n\ge10\) take
\[
 p_n(x)=x^6(x^2-4)(x^2-1)^{n/2-4},\qquad k=1,
\]
and denote the outputs of (3) by \(F_n,P_n\).
Every matrix in this average has integer entries.
The only roots of \(F_n\) outside \([-2,2]\) are a simple pair \(\pm t_n\) with \(t_n>2\) and \(t_n\to2\).
Consequently
\[
 0<m(P_n)=2\operatorname{arcosh}(t_n/2)\longrightarrow0.             \tag{4}
\]
The least positive integer \(D_n\) for which \(D_nP_n\in\mathbb Z[z]\) is divisible by \(n-1\).
Thus \(m(D_nP_n)\ge\log(n-1)+m(P_n)\).

<a id="coefficients"></a>
## Four coefficients at infinity

With \((n)_j=n!/(n-j)!\), the defining formula for the convolution gives
\[
 F(x)=\sum_{j=0}^n c_j\frac{p^{(j)}(x)}{(n)_j}.
\]
Indeed the contribution of \(x^{n-i}\) in \(p\) to the term indexed by \(j\le n-i\) has multiplier
\[
 \frac{(n-i)_j}{(n)_j}=\frac{(n-i)!(n-j)!}{n!(n-i-j)!}
\]
apart from \(c_j\), with the coefficient signs already included in the two polynomials.
For \(j>n-i\) the derivative of that monomial vanishes.
The only input from the convolution formula is the coefficient normalization in [MSS15-U001, formula (A)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions).

For \(1\le j\le n\), the product rule gives
\[
 R_j(x)=\frac{p^{(j)}(x)}{(n)_j p(x)}
 =\frac{1}{(n)_j}
   \sum_{\substack{i_1,\ldots,i_j\\\text{pairwise distinct}}}
        \prod_{\ell=1}^j\frac1{x-a_{i_\ell}}.                         \tag{5}
\]
The labels remain distinct even when some values coincide.
For an ordered pair of distinct labels the mean of \(a_i a_\ell\) equals
\[
 \frac{(\sum_i a_i)^2-\sum_i a_i^2}{n(n-1)}
     =\mu^2-\frac{V}{n-1}.
\]
In each summand of \(R_2\), the coefficient at \(x^{-4}\) is \(a_i^2+a_i a_\ell+a_\ell^2\).
Averaging therefore gives
\[
 R_2=x^{-2}+2\mu x^{-3}
     +\left(3\mu^2+\frac{2n-3}{n-1}V\right)x^{-4}+O(x^{-5}).
\]
For \(j=3,4\) with \(j\le n\), (5) starts with \(x^{-j}+j\mu x^{-j-1}+O(x^{-j-2})\).
Taking \(c_j=0\) for \(j>n\), we obtain for every \(n\ge2\)
\[
 \frac Fp
 =1-kx^{-2}+(c_3-2k\mu)x^{-3}
   +\left(c_4+3c_3\mu-3k\mu^2-k\frac{2n-3}{n-1}V\right)x^{-4}
   +O(x^{-5}).                                                       \tag{6}
\]

<a id="variance"></a>
## Divisibility from the variance

If \(F\) is integral then all Laurent coefficients in (6) are integers because \(x^{-n}p(x)\) has constant term one as a polynomial in \(x^{-1}\).
Also \(n\mu\) and \(ns=(n\mu)^2-2[x^{n-2}]p\) are integers.
The coefficient of \(x^{-3}\) gives \(u=2k\mu\in\mathbb Z\).
Put \(W=4k^2V\).
Then \(nW=4k^2ns-nu^2\in\mathbb Z\).
Multiplying the coefficient of \(x^{-4}\) by \(4k\) gives
\[
 4kc_4+6c_3u-3u^2-\frac{2n-3}{n-1}W\in\mathbb Z.
\]
Thus both \(n(n-1)\) and \(2n-3\) give integers when multiplied by \(W/(n-1)\).
Since \(2n-3\) is coprime to \(n-1\) and \(\gcd(n,2n-3)=g\), an integer linear combination gives \(gW/(n-1)\in\mathbb Z\).

When \(\mu=0\), the same two integrality conditions hold directly with \(W=kV\) since \(V=s\) and the coefficient of \(x^{-4}\) is \(c_4-(2n-3)kV/(n-1)\).
Substituting \(V=2h/n\) gives (2).
For nonscalar \(p\), \(0<V\le s\le4\), so the positive integers in (1) and (2) involving \(V\) are at least one.
Using \(g\le3\) gives the two asserted degree bounds.

<a id="edge"></a>
## The average determinant and its real roots

For the edge on coordinates \(i,\ell\), the characteristic polynomial is
\[
 ((x-a_i)(x-a_\ell)-k)\prod_{r\ne i,\ell}(x-a_r).
\]
Averaging this expression over \(i<\ell\) gives \(p(1-kR_2)\) by (5), which is exactly (3).
With \(D=d/dx\) and \(b=\sqrt{k/(n(n-1))}\), the operator in (3) factors as \((1-bD)(1+bD)\).

For a nonconstant real-rooted polynomial \(H\) and real \(c\ne0\), each root of multiplicity \(r\) in \(H\) occurs with multiplicity \(r-1\) in \(H+cH'\).
Away from the distinct roots \(\lambda\), the remaining zeros solve
\[
 \frac{H'(x)}{H(x)}=\sum_\lambda\frac{r_\lambda}{x-\lambda}=-\frac1c.
\]
The sum decreases strictly from \(+\infty\) to \(-\infty\) in every bounded gap.
Its range on the left exterior interval is \((-\infty,0)\), and on the right it is \((0,\infty)\).
This gives one root in each gap and one on exactly one exterior interval, accounting for the degree.
Applying this argument twice proves real-rootedness of \(F\).
This also verifies directly the instance of [real-root preservation in MSS15, arXiv v2, Theorem 1.3](../audits/literature/MSS15/Yin_U001.md#mss15-u001) with the real-rooted kernel \(x^{n-2}(x^2-k)\).

For \(t>2\), both \(R_2(t)\) and \(R_2(-t)\) decrease strictly to zero as \(t\) increases.
For each ordered pair the arithmetic and geometric means satisfy
\[
 \frac12\left(\frac1{(t-a_i)(t-a_\ell)}
              +\frac1{(t+a_i)(t+a_\ell)}\right)
 \ge \frac1{\sqrt{(t^2-a_i^2)(t^2-a_\ell^2)}}\ge\frac1{t^2}.
\]
If \(k>4\), at \(t=\sqrt{k}\) at least one of \(kR_2(t),kR_2(-t)\) is at least one.
Continuity and \(F/p=1-kR_2\) now give a root of modulus at least \(\sqrt{k}\).

<a id="gap"></a>
## The lift and the uniform gap

Write \(F=\sum_{j=0}^n f_jx^{n-j}\) with \(f_0=1\).
Then
\[
 P(z)=\sum_{j=0}^n f_j z^j(1+z^2)^{n-j}.
\]
The coefficient of \(z^j\) for \(0\le j\le n\) is \(f_j\) plus an integer linear combination of the \(f_i\) with \(i<j\).
Consequently for any scalar \(d\), \(dP\) is integral exactly when \(dF\) is integral.
In particular the least clearing denominators agree for rational coefficients.
If \(P\) is integral then \(p-F\) has integer coefficients, and its coefficient of \(x^{n-2}\) equals \(k\) by (3).

For each real root \(t\) of \(F\), the quadratic \(z^2-tz+1\) contributes zero to \(m(P)\) for \(|t|\le2\).
For \(|t|>2\) it has one root of modulus \((|t|+\sqrt{t^2-4})/2\) outside the unit circle.
Thus [the lift formula in L460 v1, (11)](../ledger/Yin_L_G0460_v1.md#lehmer-use-and-missing-transfer) applies also to our rational examples and gives
\[
 m(P)=\sum_{\substack{F(t)=0\\ |t|>2}}\operatorname{arcosh}(|t|/2)     \tag{7}
\]
with multiplicity.

For integral \(P\) and \(k\ge5\), the [exterior root bound](#edge) gives \(m(P)\ge\operatorname{arcosh}(\sqrt5/2)>0\).
For integral \(P\) with \(1\le k\le4\) and nonscalar \(p\), (1) gives \(n\le769\).
There are only finitely many monic integer inputs \(p\) in these degrees because \(|[x^{n-j}]p|\le\binom nj2^j\).
Together with the four choices of \(k\) they give only finitely many values of \(m(P)\).

For scalar \(p=(x-a)^n\), the number \(a\) is rational by the coefficient of \(x^{n-1}\), hence integral as a root of a monic integer polynomial.
Now
\[
 F=(x-a)^{n-2}\big((x-a)^2-k\big).
\]
The \(n-2\) copies of \(a\in\{-2,-1,0,1,2\}\) contribute zero, and the remaining two traces \(a\pm\sqrt{k}\) again give only finitely many costs for \(1\le k\le4\).
The minimum of the positive costs from these finite sets together with \(\operatorname{arcosh}(\sqrt5/2)\) gives the desired gap.
Since \(P\) is monic, any nonzero scalar \(d\) making \(dP\) integral is an integer.
For \(|d|\ge2\) the identity \(m(dP)=\log|d|+m(P)\) gives a lower bound of \(\log 2\).

<a id="example"></a>
## Two exterior traces tending to the endpoints

The diagonal for \(p_n\) consists of six zeros, one copy of each of \(2,-2\), and \(n/2-4\) copies of each of \(1,-1\).
Every edge has weight one.
Write \(R_{2,n}\) for (5) with this input and \(j=2\).
For \(t>2\) we have
\[
 A_n(t)=\frac{p_n'(t)}{p_n(t)}
       =\frac6t+\frac{2t}{t^2-4}+(n-8)\frac{t}{t^2-1},\qquad
 R_{2,n}(t)=\frac{A_n(t)^2+A_n'(t)}{n(n-1)}.
\]
At each fixed \(t>2\), \(A_n(t)/n\to t/(t^2-1)\) and \(A_n'(t)=O_t(n)\) by this expression.
Hence
\[
 R_{2,n}(t)\longrightarrow \left(\frac{t}{t^2-1}\right)^2<1.
\]
For each \(n\), the terms involving the label \(2\) in (5) force \(R_{2,n}(t)\to+\infty\) as \(t\downarrow2\).
Each summand has strictly negative derivative for \(t>2\), and the sum tends to zero at infinity.
There is exactly one \(t_n>2\) with \(R_{2,n}(t_n)=1\), and it is a simple root of \(F_n=p_n(1-R_{2,n})\).
For every \(\varepsilon>0\), the limit at \(t=2+\varepsilon\) gives \(2<t_n<2+\varepsilon\) for all sufficiently large even \(n\).
Evenness and real-rootedness account for all remaining roots, with only \(-t_n\) outside the interval.
Equation (7) now gives (4).

<a id="denominator"></a>
## The denominator of the average

Here \(\mu=0\) and \(ns=8+2(n/2-4)=n\), so \(V=s=1\).
By (6) the coefficient of \(x^{-4}\) in \(1-F_n/p_n\) is
\[
 2-\frac1{n-1}=\frac{2n-3}{n-1}.
\]
If \(dP_n\) is integral then \(d\in\mathbb Z\) and \(dF_n\) is integral by the [coefficient comparison](#gap).
Since \(p_n\) is monic integral, \(d(1-F_n/p_n)\) has integral Laurent coefficients at infinity.
The displayed fraction is reduced, so \(n-1\mid d\).
A clearing denominator exists by (3), and taking \(d=D_n\) proves the stated cost.

For example, \(p_{10}=x^{10}-5x^8+4x^6\) gives
\[
 p_{10}''=90x^8-280x^6+120x^4,\qquad
 9F_{10}=9p_{10}-p_{10}''/10=9x^{10}-54x^8+64x^6-12x^4.
\]
Thus \(D_{10}=9\).

<a id="limits"></a>
## Scope of the obstruction

The average over distinct labels forces the variance correction in (6).
The gap concerns the complete lift in (3) and its integral scalar multiples.
For a general centered kernel, (1) and (2) give necessary conditions for integrality.
The argument leaves open the existence of a gap for arbitrary kernels and for individual factors of the output.
The rational family achieves positive exterior cost tending to zero at the expense of a growing leading coefficient after clearing denominators.
The existing mechanisms in [S41](../strategies/Yin_S_G0041.md#route) remain paused under their stated conditions.

## Assessment history

### Decision edge-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:19 |
| status | proved |
| reason | I adopt (1)–(4) and the full single-edge comparison after R2962. I checked the coefficient normalization, the two integer multiples of the variance, the exterior-root test and the denominator of the average. The costs tending to zero concern rational monic averages. Their integral rescalings pay for the leading coefficient. This disposes of a single edge in the construction of S70 and leaves the general two-input test open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1003 v1](#statement) | Variance restrictions on integral finite free sums and a total measure gap for the complete lift of a single averaged edge, with a rational family at the boundary. |
| argument | [Four coefficients](#coefficients) | Expansion with the prescribed finite additive normalization. |
| argument | [Variance](#variance) | Simultaneous divisibility and the centered case. |
| argument | [Edge average](#edge) | Real roots and the average determinant. |
| argument | [Integral gap](#gap) | Exterior bound and complete reciprocal lift. |
| argument | [Boundary family](#example) | Two exterior traces approaching the endpoints. |
| argument | [Leading coefficient](#denominator) | Growing denominator in the monic example. |
| argument | [Scope](#limits) | Unrestricted inputs and individual factors. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Symmetric finite additive normalization. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | Reciprocal lift convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and multiplicities. |
| support | [L460](../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) | Earlier sufficient divisibility classes. |
| support | [S70](../strategies/Yin_S_G0070.md#tests) | Independent strategy for the varying-input construction. |
| review | [R2962](../audits/reviews/Yin_R_G2962_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-edge-cost)
