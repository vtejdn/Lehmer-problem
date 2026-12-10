---
author: Yin
---

# Review of the primitive-root approximation to the Mahler measure of a reciprocal pencil

On 2026-12-10T10:57 UTC an agent outside the development of the four-section argument in \(G0911\), physical version 11, independently reviewed its fixed statement, proof and cited interfaces.
The reviewer developed the separate common-ideal result in \(G0919\), physical version 1.
For that dependency this review checks the formula and its application in \(G0911\).
Another reviewer is responsible for the independent review of \(G0919\) itself.
The reviewer had no proof-development discussion or author explanation of the pencil, reflected-root estimate or sampling argument before reviewing the fixed text.

<a id="finding"></a>
## From the reciprocal pencil to heights at primitive orders

I obtain the two-sided full-grid estimate (3), the prime-order estimate (2) and the all-order estimate (1) with the printed constants.
The degree-uniform exclusion of large prime orders follows for every fixed \(B\) and \(\delta>0\).

### The determinant and the reflected factors

Here reciprocity means \(X^dF(1/X)=F(X)\), and likewise for \(G\).
Their maximum modulus on the circle is continuous and bounded away from zero by coprimality.
Jensen's formula in \(Y\) therefore identifies its mean logarithm \(H\) with \(m(YF-G)\), including the points where one coordinate vanishes.
Pointwise domination gives \(H\ge m(F)\), and monicity gives \(m(F)\ge0\).

Write \(K=F+tG\) and \(K^\dagger=F+\bar tG\) for \(|t|=1\), \(t\ne\pm1\).
With \(a=1+t\), \(K\) has leading and constant coefficients \(a\), and \(K^\dagger\) has leading and constant coefficients \(\bar a\).
Subtracting the first binary degree-\(d\) form from the second reduces the resultant of \((K,K^\dagger)\) to that of \((F+tG,(\bar t-t)G)\).
Scaling its second form and subtracting \(tG\) from the first gives absolute resultant \(R_t=|\bar t-t|^d R\).
The determinant is nonzero, and on the unit circle \(K^\dagger(z)=z^d\overline{K(z)}\), so \(K\) has no roots there.
If \(K=a\prod_i(X-\alpha_i)\), the factorization \(K^\dagger=\bar a\prod_j(1-\bar\alpha_j X)\) gives the other expression \(R_t=|a|^{2d}\prod_{i,j}|1-\alpha_i\bar\alpha_j|\), including all multiplicities.

For a root write \(A_i=\max(1,|\alpha_i|)\) and \(w_i=\alpha_i/A_i^2\).
After division by \(A_iA_j\), a factor from roots on the same side of the circle has modulus \(|1-w_i\bar w_j|\), including \(1-|w_i|^2\) on the diagonal.
For a mixed pair the modulus is \(|w_i-w_j|\), bounded by \(|1-w_i\bar w_j|\) since the difference of the squared quantities in reverse order is \((1-|w_i|^2)(1-|w_j|^2)\).
For \(0<s<1\) the log of the double product of \(|1-sw_i\bar w_j|\) is \(-\sum_{k\ge1}s^k|\sum_i w_i^k|^2/k\le0\), by absolute convergence.
Replacing each of the \(d(d-1)\) ordered off-diagonal factors by its damped value costs at most \(s^{-1/2}\) for each, by the printed squared-modulus identity.
The diagonal retains the factors \(D_i=(1-|w_i|^2)/(1-s|w_i|^2)\).
The normalization \(|a|^{2d}\prod_{i,j} A_iA_j=e^{2d m(K)}\) and \(s=e^{-1/n}\) give (4).

### The full grid and averaging

For each root the \(n\)-grid product is \(|1-\alpha_i^n|\).
The exterior normalization \(A_i^n\) converts this to \(|1-w_i^n|\), using invariance of modulus under conjugation, and an interior root needs no normalization.
Consequently the full-grid error for \(K\) is \(\sum_i\log|1-w_i^n|\).
Its upper bound is \(d\log2\).
For \(r=|w_i|<1\) and \(b=n(1-r)\), \(D_i\le1\) and \(D_i\le 2(1-r)/(1-e^{-1/n})\le4b\).
Also \(r^n\le e^{-b}\le1/(1+b)\), so \(1-r^n\ge\min(b,1)/2\ge D_i/8\).
Thus the lower error is at least \(\log R_t-2d m(K)-d(d-1)/(2n)-d\log8\).

At fixed \(z\) divide the pencil by whichever of \(F(z),G(z)\) has larger modulus, also absorbing a unit-modulus factor if needed.
The resulting log modulus has mean zero in \(t\) by Jensen, and its positive part is bounded by \(\log2\).
Its mean absolute value is at most \(2\log2\), including the equal-modulus case where an isolated logarithmic singularity can occur.
Together with bounded \(u\), this justifies Fubini and gives \(\int m(K)\,d\nu(t)=H\) and the averaged error \(E_n\).
The mean of \(\log|t-\bar t|=\log|t^2-1|\) is zero, so the two excluded parameters do not affect the averaged inequality.
Finally the positive integer \(|\operatorname{Res}(X^n-1,F)|\) bounds the product of the sampled maxima from below, giving \(E_n\ge -nH\).
This uses exactly the exclusion of roots of unity for \(F\).

### Primitive sampling, the prime bounds and the quantifiers

Möbius inversion gives the primitive sum as \(H\varphi(q)+\sum_{k\mid q}\mu(k)E_{q/k}\) because \(\sum_{k\mid q}\mu(k)q/k=\varphi(q)\).
The common-ideal formula gives the further subtraction \(\log N_q\) in (5), with \(1\le N_q\le R\) by the finite quotient of the resultant ring.
For \(n\le d\), \(E_n\ge-dH\), while for \(n>d\) the quadratic correction in (3) is at most \(d/2\).
With \(D=d(2H+\log8+1/2)\) this gives \(|E_n|\le D\), and \(E_n\ge\log R-D\) for \(n>d\).
For \(q>d\) the positive-sign term \(E_q\) absorbs \(\log N_q\) in the lower bound, leaving at most \(2^{\omega(q)}-1\) further terms of size \(D\).
For \(q\le d\), nonnegativity of \(h_q\) suffices since \(2^{\omega(q)}D/\varphi(q)\ge H\).
The upper bound follows directly from (5) for all \(q\), including \(q=1\).
The product formula for \(\varphi(q)/2^{\omega(q)}\) has only the possible factor \(1/2\) at \(2\) below one.
A bound on that product therefore bounds each prime and its exponent, giving \(h_q\to H\) for each fixed pair.

For a prime \(l>d\) only \(z=1\) is removed from the full grid.
Here \(0\le u(1)\le H+d\log2\) by integrality, \(F(1)\ne0\) and the one-point upper error.
In \((l-1)h_l=lH+E_l-u(1)-\log N_l\) these estimates and (3) give the upper numerator \(lH+d\log2\) and lower numerator \((l-1-2d)H-d\log16-d(d-1)/(2l)\).
If \(l-1\ge(2+\delta)d\), the lower coefficient of \(H\) after division by \(l-1\) is at least \(\delta/(2+\delta)\), and the subtracted terms together are at most \(\log16+1/2\).
The upper bound is at most \(2H+\log2\).
Hence a uniform upper bound on \(H\) controls every such prime, and a uniformly bounded height at even one admissible prime per pair controls \(H\) uniformly.
Primes exist above every fixed degree cutoff, and the prime in the converse direction may depend on the pair.

For the final application the degree-preserving reciprocal nontorsion powers give irreducible minima of the same degree, each with no torsion roots.
They are distinct by \(m(P_{[n]})=nm(P)>0\) for \(n\ge1\), and hence coprime.
The cited power-difference inequality at successive indices gives \(H\ge(v_p(a)+1)\log p-\log2\).
If \(h_q\le B<H\), (1) rearranges to (6).
For fixed \(B\) the factor \((2H+c)/(H-B)\) tends to 2 as \(v_p(a)\to\infty\), uniformly in the seed and degree by the displayed lower bound on \(H\).
The positive coefficient \(\delta/(2+\delta)\) in the prime lower bound likewise excludes every prime above the specified degree scale for sufficiently deep powers.
These are necessary restrictions on the orders available to the fixed positive-interval criterion of version 10.
The argument leaves open its required total totient weight of low-height orders.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison with the two-variable measure](../../claims/Yin_C_G0911_v11.md#comparison) | Hypotheses, the common integral, all-order convergence, prime estimates and their family quantifiers. |
| [Finding](#finding) | [The pencil and full-grid error](../../claims/Yin_C_G0911_v11.md#pencil) | Resultant recombination, reflected roots, damped product with repetitions, constants, grid product and integration. |
| [Finding](#finding) | [Primitive sampling](../../claims/Yin_C_G0911_v11.md#primitive) | Möbius inversion, common-ideal subtraction, the two degree ranges and the signs and constants at prime orders. |
| [Finding](#finding) | [Divisible powers](../../claims/Yin_C_G0911_v11.md#interval) | Restrictions on all low-height orders and degree-uniform exclusion of large primes for fixed \(B,\delta\). |
| [Finding](#finding) | [Common ideal at a sample](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Checked applicability of the norm bound and the precise height subtraction. The reviewer developed this separate dependency. |
| [Finding](#finding) | [Power-difference lower bound](../../claims/Yin_C_G0911_v7.md#difference) | Applicability at two successive powers with the full root lists and depth \(v_p(a)+1\). |
| [Finding](#finding) | [Interval height criterion](../../claims/Yin_C_G0911_v10.md#interval-test) | Fixed positive interval, degree preservation and sufficiency of the required weight, used to interpret the order restrictions. |
