---
author: Yin
---

# The degree of a cyclotomic completion of an initial coefficient segment

<a id="completion"></a>
## A finite integer minimization

For a monic integral polynomial \(P\) with constant term \(\pm1\), write \(P^*(z)=z^{\deg P}P(1/z)=\prod_j(1-\alpha_jz)\).
Let \(D_P(k)\) be the least degree of a monic cyclotomic product \(C\), with \(1\) allowed, for which the first \(k\) nonconstant coefficients of \((PC)^*\) vanish.
Equivalently the first \(k\) power sums of the roots of \(PC\) vanish, by Newton's identities.
Put \(s_n(P)=\sum_j\alpha_j^n\).
Then
\[
 \max_{1\le n\le k}|s_n(P)|\ \le\ D_P(k)\
 \le k\sum_{n\le k}\left|\frac1n\sum_{j\mid n}\mu_{\rm M}(n/j)s_j(P)\right| ,
 \tag{1}
\]
where \(\mu_{\rm M}\) is the arithmetic Möbius function.

Every root of \(C\) has modulus one, which proves the lower bound.
There are unique integers \(b_n\), \(1\le n\le k\), with
\[
                 1/P^*(z)\equiv\prod_{n\le k}(1-z^n)^{b_n}
                                      \pmod {z^{k+1}}.
\]
In the formal power series ring over the integers, choose each exponent to match the coefficient at its index after the earlier exponents are fixed.
Logarithmic differentiation gives \(b_n=-n^{-1}\sum_{j\mid n}\mu_{\rm M}(n/j)s_j(P)\).
For positive \(b_n\), use \(b_n\) reversed copies of \(X^n-1\).
For negative \(b_n\), replace each desired inverse by \((1-z^{n\ell})/(1-z^n)\), with \(\ell=\lfloor k/n\rfloor+1\).
This geometric sum is a reversed monic cyclotomic product of degree at most \(k\) and agrees with \((1-z^n)^{-1}\) through degree \(k\).
Multiplying these choices proves (1) and existence of the minimum.
The minimum can be found by finite enumeration: among cyclotomic products of bounded degree there are finitely many choices, and the vanishing condition is an integer coefficient check.
For example \(\varphi(n)^2\ge n/2\) by the prime-power formula, with only the prime power two contributing a factor less than one to \(\varphi(n)^2/n\).

<a id="house"></a>
## Growth for one polynomial and the one-exterior-root case

For fixed \(P\) of house \(R=\max_j|\alpha_j|>1\) there are positive constants depending on \(P\) such that
\[
                           D_P(k)\asymp_P R^k \qquad(k\to\infty).       \tag{2}
\]
For the upper bound, \(|b_n|\le C_P R^n/n\) since the proper-divisor contribution is at most \((\deg P)n R^{n/2}\) before division by \(n\).
Splitting the sum in (1) at \(k/2\), the lower half is \(O_P(k^2R^{k/2})\) after multiplication by \(k\), and the upper half is \(O_P(R^k)\) by the geometric sum.
For the lower bound let \(R\omega_1,\ldots,R\omega_t\) be the distinct roots of maximal modulus with multiplicities \(h_i\).
The \(t\) sums \(\sum_i h_i\omega_i^{k-j}\), \(0\le j<t\), are obtained by a fixed invertible Vandermonde matrix on the \(\omega_i^{-1}\) applied to \((h_i\omega_i^k)_i\).
Their maximum modulus has a positive lower bound independent of \(k\).
The remaining roots have strictly smaller modulus, so some \(|s_{k-j}(P)|\gg_P R^k\) for all sufficiently large \(k\).
This proves (2).

In particular there is a positive gap above one for Salem numbers if and only if there is an absolute \(M\) such that every monic integer polynomial \(S\) with one positive exterior root \(\tau\), its inverse, and all other roots on the circle satisfies the following bound on any initial zero segment:
\[
             S^*(z)\equiv1\bmod z^{k+1}\quad\Longrightarrow\quad
             k\le M\log(2+\deg S).                                     \tag{3}
\]
Here the exterior pair is simple, and circle factors and their multiplicities are unrestricted.
The factor containing \(\tau\) has constant term of absolute value one since the whole polynomial does.
It must contain \(1/\tau\) because it must contain some root strictly inside the circle, and this is the only such root.
Thus \(\tau\) is Salem or a reciprocal quadratic unit, the latter having \(\tau+\tau^{-1}\) an integer at least three.
Vanishing of the \(k\)-th power sum gives \(2\cosh(k\log\tau)\le\deg S-2\).
A positive Salem gap implies (3).
Conversely start from any Salem minimum \(P\), complete it at arbitrary depths \(k\) using (1), and apply (3) to \(S=PC\).
Its degree is \(\deg P+D_P(k)\) and \(\log(\deg P+D_P(k))/k\to\log\tau\) by (2).
This gives \(\log\tau\ge1/M\).

<a id="exterior"></a>
## A finite-depth criterion for the unrestricted measure

Let \(d=\deg P\ge2\) and for \(1\le j<d\) let \(Q_j(X)\) be the monic polynomial on all products of \(j\) distinct labels from the root list of \(P\).
Repeated values are retained with their multiplicities.
These exterior-power polynomials have integer coefficients by symmetry and constant coefficients of absolute value one.
Define
\[
     B_P(k)=\left(2+\sum_{j=1}^{d-1}D_{Q_j}(k)^2\right)^{1/2},
                 \qquad \varepsilon=m(P).
\]
For every \(k\ge1\),
\[
 e^{k\varepsilon}\le B_P(k)\le
          2^{d+1} k(1+\log k)^2 e^{k\varepsilon}.                       \tag{4}
\]
For the lower bound the \(j\)-th signed elementary symmetric coefficient of \(P_{[k]}(X)=\prod_i(X-\alpha_i^k)\) has absolute value \(|s_k(Q_j)|\).
The two end coefficients have modulus one.
The geometric mean of \(|P_{[k]}|\) on the circle is \(e^{k\varepsilon}\) by Jensen's formula.
It is at most the quadratic mean, which by Parseval is the Euclidean norm of these coefficients, bounded by \(B_P(k)\) using (1).
For the upper bound \(|s_n(Q_j)|\le\binom dj e^{n\varepsilon}\), as the product of the moduli of any subset of the roots is at most \(e^\varepsilon\).
Applying (1) and summing \(\tau(n)/n\) up to \(k\) gives \(D_{Q_j}(k)\le \binom dj k(1+\log k)^2 e^{k\varepsilon}\), since the divisor sum is bounded by two harmonic sums.
Bounding the Euclidean norm by the sum of the coordinates proves (4).
In particular for \(k/d\to\infty\) the difference between \(\log B_P(k)/k\) and \(m(P)\) tends to zero uniformly in the coefficients.

Consequently a positive absolute Lehmer gap is equivalent to the existence of \(c>0\) such that \(B_P(k)\ge e^{ck}\) at every depth for every noncyclotomic irreducible monic unit polynomial \(P\).
If the gap fails, one can choose such polynomials \(P_i\) and depths \(k_i/\deg P_i\to\infty\) with \(\log B_{P_i}(k_i)/k_i\to0\).
Conversely any such sequence gives \(m(P_i)\to0\) by (4).
The reduction to irreducible monic units follows by multiplicativity of Mahler measure, the cost of at least \(\log 2\) for a nonunit endpoint coefficient after removing zero roots, and Kronecker's theorem for the zero-measure cases.
This criterion uses integer initial coefficients and genuine cyclotomic polynomials of unrestricted orders.
Inequality (4) does not supply the required uniform exponential lower bound independently of \(\varepsilon\).

## Assessment history

### Decision cyclotomic-completion-degree

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:22 |
| status | proved |
| reason | Finite integer completion has exponential growth given by the house. Combining the completions of all exterior powers yields the stated finite-depth bounds with error uniform in the coefficients and the exact Lehmer criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite integer minimization](#completion) | Finite integer minimization. |
| argument | [Fixed-seed growth and the Salem criterion](#house) | Fixed-seed growth and the Salem criterion. |
| argument | [Simultaneous exterior-power criterion](#exterior) | Simultaneous exterior-power criterion. |
| review | [Integer construction, growth and unrestricted equivalence](../audits/reviews/Yin_R_G1197_v1.md#finding) | Integer construction, growth and unrestricted equivalence. |

## Current assessment

[Selected decision](#decision-cyclotomic-completion-degree)
