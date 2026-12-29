---
author: Yin
---

# Counting the nonzero coefficients of a logarithm over a number field

<a id="statement"></a>
## Separate the indices with an earlier divisor

On 29 December 2026 UTC I investigated the [rotation test](../strategies/Yin_S_G0057.md#rotations) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [integral Euler exponents in C345 v1027](Yin_C_G0345_v1027.md#euler) need not be algebraic integers after a change of coefficient field.
Instead we use the formal logarithm itself and pass from a shorter interval to one twice its length.
The terms whose integrality is in doubt already have a nonzero term at an earlier divisor.

Let \(K_i\subset\mathbb C\) be number fields of degrees at most \(D\).
For \(X_i,Y_i\in\mathcal O_{K_i}[z]\) with constant terms one define
\[
  \ell_i=\log(X_i/Y_i)=\sum_{n\ge b_i}\ell_{n,i}z^n,\qquad
                  b_i=\operatorname{ord}_0(X_i-Y_i)\in[1,\infty).
\]
Use constant zero in the logarithm.
Write \(\mathbb E\) for the uniform mean over embeddings of \(K_i\), and set
\[
       a_{n,i}=\mathbb E_\sigma|\sigma\ell_{n,i}|.
\]
Use [logarithmic Mahler measure and the radial log maximum](Yin_C_G0917_v20.md#determinant) at each embedding, with probability arclength and radius \(e^{-s}\) for \(h_s\).
Assume that
\[
 \mu_i=\mathbb E_\sigma\big(m(X_i^\sigma)+m(Y_i^\sigma)\big)\to0,
 \qquad
 \mathbb E_\sigma h_{1/(Lb_i)}(X_i^\sigma,Y_i^\sigma)\le A\log(2L)
\]
for each integer \(L\ge2\) and all sufficiently late \(i\) depending on \(L\), with \(A\ge1\) fixed.
No growth assumption on \(b_i\) is needed.
Then for each such \(L\), eventually
\[
 \boxed{\quad
   \sum_{\substack{n\le Lb_i\\\ell_{n,i}\ne0}}(1+a_{n,i})
                        \le \exp\big(C A\log^3(2L)\big)
        \quad}                                                       \tag{1}
\]
with absolute \(C\).
For fixed \(D,A,L\) all these logarithm coefficients lie in a finite set of algebraic numbers.
The same is true of the Taylor coefficients through \(Lb_i\) of the quotient and its inverse, which are algebraic integers.

<a id="divisors"></a>
## Where can a denominator occur?

Suppress \(i\).
In \(\mathcal O_K[[z]]\) there is a unique formal product
\[
          X/Y=\prod_{m\ge b}(1-u_m z^m),\qquad u_m\in\mathcal O_K.
\]
At step \(m\), divide by the preceding factors and take the negative of the coefficient at \(m\).
Thus
\[
              \ell_n=-\sum_{d\mid n,\ n/d\ge b}u_{n/d}^d/d.          \tag{2}
\]
If every proper divisor of \(n\) has zero logarithm coefficient, induction on these divisors gives \(u_m=0\) for each proper divisor \(m\ge b\).
Consequently if \(\ell_n\ne0\) at such a position, it is the nonzero algebraic integer \(-u_n\) and \(a_n\ge1\) by the norm and the arithmetic-geometric mean inequality.
At any position through \(Lb\), the integer \(\operatorname{lcm}(1,\ldots,L)\) clears the denominators in (2).

<a id="ordered"></a>
## An ordered estimate before removing any term

Fix \(L\ge2\) and put \(N=Lb,\ R=e^{-1/N}\).
Let \(n_1<\cdots<n_H\) be the complete list of positions of nonzero logarithm coefficients through \(N\).
Every embedding has the same list.
We first show that for every \(1\le h\le H\)
\[
 \sum_{j\le h}\frac{a_{n_j}}{j+1}
       \le C_1 A\log^2(2L)+\epsilon_i\sum_{j\le h}a_{n_j},
              \qquad \epsilon_i\to0,                               \tag{3}
\]
with absolute \(C_1\) and error independent of \(h\).

Fix an embedding and abbreviate \(X^\sigma(Rz),Y^\sigma(Rz)\) by \(X_R,Y_R\).
Their individual logarithmic means are nonnegative by the unit constants and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), and the sum is at most \(D\mu_i\).
For \(G=\log|X_R/Y_R|\) one has \(\mathbb E\|G\|_1\le2A\log(2L)\), by expressing the absolute difference of two logarithms using their maximum.
Reflect the interior zeros of both polynomials as in [C345 v904, (11)–(13)](Yin_C_G0345_v904.md#prefix).
Let \(B\) be the product of the two quotients of original by reflected polynomial, preserving constant one.
Then
\[
           \|B-1\|_2^2\le e^{2D\mu_i}-1,
      \qquad c_n=\frac1n[z^n]\big(B\,z(d/dz)\ell^\sigma(Rz)\big).
\]
There is an analytic polynomial \(W_0\) with constant zero and coefficients \(R^{-n}c_n\) through \(N\) such that
\[
                 \|W_0\|_1\ll (1+\|G\|_1)\log(2L).
\]
Indeed the [dyadic cutoff argument](Yin_C_G0345_v1027.md#euler) uses the constant boundary moduli of the reflection quotients, bounded by two eventually, and the coefficients \(2\widehat G(n)\) of the reflected logarithm at positive frequencies.
It uses no restriction to real coefficients or integral Euler exponents.
Sum the smooth cutoffs of (13) on scales from \(b\) through \(2^{\lceil\log_2 L\rceil}b\), since \(c_n=0\) below \(b\), and use a smooth compact multiplier equal to \(e^x\) on \([0,1]\) at scale \(N\).

Replace the coefficients of \(W_0\) through \(n_h\) by \(\sigma\ell_n\).
The change has \(L^2\) norm at most
\[
          e\|B-1\|_2\sum_{j\le h}|\sigma\ell_{n_j}|.
\]
Indeed the error at \(n\le n_h\) is a sum of shifted coefficients of \(B-1\) multiplied by \((m/n)R^{m-n}\sigma\ell_m\) for \(m<n\), with \((m/n)R^{m-n}\le e\).
The new polynomial has first \(h\) nonzero coefficients precisely at \(n_1,\ldots,n_h\).
Use the [ordered Littlewood inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001), Theorem 1.1(i) for integer frequencies, dropping the later ranks.
Averaging over the embeddings and using \(\|\cdot\|_1\le\|\cdot\|_2\) for the correction gives (3) with \(\epsilon_i=26e\sqrt{e^{2D\mu_i}-1}\).

<a id="doubling"></a>
## Passing to twice the range

It suffices to treat \(L=2^k\) with \(k\ge1\).
Let \(H_k\) be the number of nonzero logarithm coefficients up to \(2^k b\), so \(H_0=1\).
Assume inductively \(H_{k-1}\le B_{k-1}\) eventually, starting with \(B_0=1\).
At most
\[
                        M_k=2^k B_{k-1}
\]
positions of the new list have a proper divisor with nonzero logarithm coefficient.
Such a divisor is at most \(2^{k-1}b\) and its multiplier is at most \(2^k\).
Every other occupied position has \(a_n\ge1\) by (2).

Choose the integer
\[
       B_k=\left\lceil(M_k+2)
                    \exp\big(2C_1 A\log^2(2L)+1\big)\right\rceil .
\]
For \(i\) sufficiently late, \((B_k+1)\epsilon_i\le1/2\), so for \(h\le\min(H_k,B_k)\) the last term of (3) absorbs into half the left side.
If \(H_k\ge B_k\), taking \(h=B_k\) would give
\[
   2C_1 A\log^2(2L)\ge \sum_{j=M_k+1}^{B_k}\frac1{j+1}
                \ge \log\frac{B_k+2}{M_k+2}.
\]
Here the worst loss is to drop the earliest \(M_k\) ranks.
The choice of \(B_k\) contradicts this inequality.
Now use (3) with \(h=H_k\) to bound the sum of all the \(a_n\) by \(2C_1 A(B_k+1)\log^2(2L)\).
Since \(\log B_k\le\log B_{k-1}+O(A(k+1)^2)\), this proves (1) at powers of two.
Rounding \(L\) up to the next power gives the general result.

<a id="labels"></a>
## Finitely many coefficient choices

For fixed \(D,A,L\), (1) bounds each conjugate of each \(\ell_{n,i}\) through \(Lb_i\), as any conjugate occurs in the mean with weight at least \(1/D\).
After multiplication by \(\operatorname{lcm}(1,\ldots,L)\), (2) gives algebraic integers of bounded degree with all conjugates bounded.
There are only finitely many, by the elementary symmetric expressions for the coefficients of their monic minimal polynomials.
In \(\exp(\pm\ell_i)\) through this range only products of at most \(L\) terms from the bounded list occur, with boundedly many ordered choices.
This proves the remaining assertion, including integrality by formal division of the original polynomials.

If on a subsequence one stabilizes such finite lists for all fixed \(L\) by diagonal selection, their combined entries generate a number field of degree at most \(D\).
Indeed any finite subset lies in each sufficiently late \(K_i\), so all finite subsets generate fields of degree at most \(D\).
Take one of largest degree.
It contains every other entry and is itself contained in every sufficiently late \(K_i\).
This does not require the entire sequence of coefficient fields to become constant.

## Assessment history

### Decision doubling

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:22 |
| status | proved |
| reason | I accept the estimate and the finite sets. Counting all logarithm coefficients in increasing order permits the positions with earlier divisors to be charged to the preceding half interval. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All field, order, measure and radial hypotheses, eventual bound (1) and finite coefficient sets. |
| argument | [Divisors](#divisors) | Integral recursion, formula (2), norm lower bound and common denominator. |
| argument | [Ordered estimate](#ordered) | Reflection, cutoff, full prefix correction, ordering and uniform error in (3). |
| argument | [Doubling](#doubling) | Exceptional ranks, absorption, growth, rounding and order of choices. |
| argument | [Coefficient sets](#labels) | Both exponentials, integrality, finiteness and eventual field containment on the selected subsequence. |
| dependency | [Radial means](Yin_C_G0917_v20.md#determinant) | Definitions of the means over embeddings and circles and the constant-one case of (4). |
| dependency | [Euler comparison and cutoff](Yin_C_G0345_v1027.md#euler) | Integer exponents for comparison and the whole-quotient cutoff through the construction of the analytic polynomial. |
| dependency | [Analytic cutoffs](Yin_C_G0345_v904.md#prefix) | Formulas (11)–(13), kernel bounds, telescoping and radial multiplier for complex polynomials. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered disk formula, nonnegative radial means, multiplicities and boundary zeros. |
| dependency | [Ordered Littlewood inequality](../audits/literature/JKS24/Yin_U001.md#jks24-u001) | Complex coefficients, rank weights, constant and normalized single period. |
| review | [R2633](../audits/reviews/Yin_R_G2633_v1.md#finding) | Isolated independent review of the formal product, analytic estimates, ordered inequality, induction and stabilization over varying fields. |

## Current assessment

[Selected decision](#decision-doubling)
