---
author: Yin
---

# Review of signed logarithmic transport on primitive roots

On 2026-12-10 at 21:11 UTC I checked all three sections of the G0147 version 41 candidate, including the final qualification on the individual mixed form.
Before receiving the text I had been asked to explore the circle-to-Farey comparison for signed logarithms with poles, and possible reverse implications.
I independently derived and reported a related bound using a smoothed denominator, the full-grid Vandermonde weights with cutoff comparable to \(M\), and nonnegative unsmoothed resultant means.
I did not develop the author's candidate or supply its optimized cutoff, multivariable convex estimate or compressed relative-array application.
I previously worked on the positive logarithmic transfer in version 33 and the simultaneous power estimate in version 38.

<a id="finding"></a>
## The common absolute error controls convex coordinate tests on the original critical window

Reflecting the linear factors gives \(f=\mu+\sum\log|1-b_he(t)|\) with every \(|b_h|\le1\), and the zero root contributes the constant zero through \(b_h=0\).
Poisson convolution maps \(b_h\) to \(\rho b_h\), also for unit-modulus factors by the integrable boundary logarithm.
The pointwise inequality \(\rho|1-bz|\le|1-\rho bz|\) yields \(f_\rho-f\ge-d\log(1/\rho)\).
This gives \(|f_\rho-f|\le f_\rho-f+2d\log(1/\rho)\).
Every sampled logarithm is finite because the input has no root of unity.

On the complete \(j\)-grid the smooth log contributes \(j\mu+\sum_h\log|1-(\rho b_h)^j|\) by multiplying its linear factors.
Multiplying by \(K-j\) and regrouping gives exactly the weights \(w_m^K\), whose total point weight is \(\sum_{j<K}j(K-j)=(K^3-K)/6\).
The Vandermonde polynomial in each reflected and smoothed root is bounded by \(K^{K/2}\) on the closed unit disk, by the determinant estimate and the maximum principle.
The unsmoothed sum on each primitive orbit is the logarithm of a nonzero absolute integer resultant.
Its sign is available before truncation, and the absolute error on the left of (2) is nonnegative at every sampled point.
This proves (2) without any algebraicity requirement for the radii after convolution.
For \(m\le K/2\), each of the first \(\lfloor K/(2m)\rfloor\) positive multiples of \(m\) has weight at least \(K/2\), giving \(w_m^K\ge K^2/(8m)\).

Write \(X=U+A/M^2\) and \(Y=A\log(2M)/M^2\).
After summing the polynomial bounds with weights \(c_i\ge0\), the expression to minimize is bounded by a constant times \(XK/M+A\log K/(KM)\).
When \(A>0\), the proposed integer \(K\) is comparable to \(M\max(1,\sqrt{Y/X})\).
It satisfies \(K\ge2M\) and \(K=O(M\sqrt{\log(2M)})\), so \(\log K=O(\log(2M))\).
The two regimes \(Y\le X\) and \(Y>X\) give respectively \(O(X)\) and \(O(\sqrt{XY})\).
If \(A=0\), all positive-weight polynomials have degree zero and are the monic constant one.
The ordinary totient estimate follows from \(\varphi(m)\le M\varphi(m)/m\) and the quadratic total totient mass.
At \(M=L\sqrt{d\log(2d)}\) one has \(d/M^2=O_L(1/\log(2d))\) and \(d\log(2M)/M^2=O_L(1)\), giving both claimed one-polynomial regimes.

The stated Lipschitz inequality bounds the replacement error by the same weighted absolute sum pointwise for all the permitted tests.
It also gives integrability under Haar since all logarithmic coordinates are integrable.
Jensen applies to the vector of smoothed logarithms at the same parameter and the same radius.
The separated Farey points give an absolute bound on the convolution of their probability measure with that Poisson kernel, proving (3).
Nonnegativity permits restricting the left side with the original unconditioned weights.
The pointwise supremum of any family of these tests remains convex and has the same Lipschitz bound whenever it is finite everywhere.
Distance to a linear subspace in the specified weighted norm is convex and satisfies its usual Lipschitz inequality.
The individual primitive errors therefore have the stated simultaneous Markov bounds for harmonic and ordinary totient measures, with the square-root conversion for counting probability.
This argument permits both signs of a log ratio even if its denominator has unit-circle roots away from the sampled grid.

For \(h=c_{\mathbf j}/s\), the \(h\)-th preimages of each primitive \(s\)-th root comprise its part of the primitive \(c_{\mathbf j}\)-orbit by prime factorization.
Factoring the monic rotation products gives \(B_{\mathbf j}(X)=G_{\mathbf j}(X^{D/s})\) with the same substitution for every coordinate.
It preserves their joint law under Haar and permutes each primitive orbit coprime to \(D\).
The degree of the compressed coordinate is \(d\varphi(s)\), and its measure is \(h\varphi(s)\mu=\varphi(c_{\mathbf j})\mu\), including all multiplicities.
The arithmetic and geometric sums over the independent depth indices give the two products in the statement, each bounded by the corresponding multiple of \(D\).
Consequently \(A\le BdD,\ U\le BD\mu\), and substitution into (1) gives \(O_L(BD(1+\mu))\), uniformly in the array dimensions.
Fourier mode multiplication by \(D/s\) explains the radius \(\rho^{s/D}\) in the uncompressed variable.
Only nonnegative sampled terms were dropped, so the weights in (4) still have their original normalization.

On the mixed separation sequence \(BD=o(u)\) and \(\mu\) tends to the prescribed positive target.
Thus the common absolute smoothing error is \(o(u)\) in mean and on a set of conductor density one at a slowly vanishing relative threshold.
A test bounded below by \(c_0u\) on a positive ordinary totient mass \(\gamma\) contributes at least \(c_0\gamma u\) before applying (4).
For the separate direct Haar conclusion the final text restricts to a nonzero array with zero sums along every line and to the positive-measure powered seed setting.
The distinct root radii used in the mixed-array source guarantee a nonzero difference of the cleared monic products, and the primewise congruences give the stated integer coefficient divisor \(q\).
Its Mahler measure is consequently at least \(\log q\).
The sum of the coordinate measures bounds each product measure by \(BD\mu\); integration of the pointwise triangle inequality and subtraction of the two different means give the two directional estimates.
The alternating-box argument continues to work with Haar probability, since its cancellation is pointwise and its triangle step only needs the mean absolute lower bound.
The construction supplies \(\log q\ge u-\log u\), so the resulting lower bound has leading coefficient one.
I found no gap in these statements at their specified domains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Smoothing error](../../claims/Yin_C_G0147_v41.md#smoothing) | Reflection, Vandermonde weights, absolute error, cutoff optimization and critical regimes. |
| [Finding](#finding) | [Signed joint tests](../../claims/Yin_C_G0147_v41.md#signed) | Convex multivariable Jensen, common Lipschitz control, poles and all three weights. |
| [Finding](#finding) | [Relative-array transfer](../../claims/Yin_C_G0147_v41.md#relative) | Common reindexing, array scale, compressed smoothing radius and the nonzero mixed-form bounds. |
| [Finding](#finding) | [Full-grid determinant](../../claims/Yin_C_G0147_v6.md#harmonic) | Closed-disk maximum and triangular lower bound on primitive-order weights. |
| [Finding](#finding) | [Positive Poisson estimate](../../claims/Yin_C_G0147_v33.md#transfer) | Pointwise one-sided smoothing and uniform bound for the kernel against the separated primitive grid. |
| [Finding](#finding) | [Conductor comparisons](../../claims/Yin_C_G0147_v33.md#conductors) | Normalizations and counting, totient and harmonic exceptional probabilities. |
| [Finding](#finding) | [Relative norm array](../../claims/Yin_C_G0147_v39.md#grid) | Monic rotation factors and the radical compression of every depth to a common variable. |
| [Finding](#finding) | [Mixed products](../../claims/Yin_C_G0147_v39.md#mixed) | Nonzero difference and primewise divisibility on the positive-measure seed domain. |
| [Finding](#finding) | [Mixed critical windows](../../claims/Yin_C_G0147_v39.md#interval) | Genuine powered sequence, parameter budget, conductor weights and logarithmic digit bound. |
| [Finding](#finding) | [Alternating boxes](../../claims/Yin_C_G0147_v39.md#approximation) | Cancellation and the combinatorial bound for lower-order additive approximations. |
| [Finding](#finding) | [Maximal power estimate](../../claims/Yin_C_G0147_v38.md#maximal) | Comparison with the positive exponential moment hypothesis and power normalization. |
