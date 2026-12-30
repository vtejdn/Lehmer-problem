---
author: Yin
---

<a id="real-line"></a>
# Real-line subordination and a nonzero continuous component

On 30 December 2026 UTC I read the [second arXiv version](../../../literature/pdf/Bel06.pdf#page=1) for Sheng Yin.
The question was whether a free sum of two nonscalar limiting root distributions can be carried entirely by the finitely or countably many roots of fixed integral factors.
The [introduction on pp. 1–2](../../../literature/pdf/Bel06.pdf#page=1) uses the Cauchy transform \(G_\lambda(z)=\int(z-x)^{-1}\,d\lambda(x)\) and its reciprocal \(F_\lambda=1/G_\lambda\).
Theorem 1.2 states additivity of \(F_\lambda^{-1}(z)-z\) for the free sum on a common inverse domain.
For compact support this is \(G_\lambda^{-1}(1/z)-z\) near infinity, agreeing with the [convention of AP16](../AP16/Yin_U001.md#transforms).

<a id="subordination"></a>
## The common transform in the upper half-plane

For Borel probability measures \(\lambda,\rho\) on the real line with free sum \(\sigma\), [Theorem 2.16 on p. 9](../../../literature/pdf/Bel06.pdf#page=9) gives analytic functions \(\omega_1,\omega_2\) of the upper half-plane into itself such that
\[
 \Im\omega_i(z)\ge\Im z,\qquad
 F_\sigma(z)=F_\lambda(\omega_1(z))=F_\rho(\omega_2(z)),\qquad
 \omega_1(z)+\omega_2(z)=z+F_\sigma(z).
\]
The normalization there is \(\omega_i(iy)/(iy)\to1\) as \(y\to+\infty\).
I checked the rendered statement, its attribution to Belinschi and Bercovici, Theorem 4.1 of reference [5], and the adjacent discussion of the fixed point.
This is a restatement of the earlier theorem.
I did not recheck that earlier paper's proof.
The displayed system is the comparison for the compactly supported case in the present question.

<a id="continuous"></a>
## Two measures which are not point masses

I checked [Theorem 4.1 on p. 19](../../../literature/pdf/Bel06.pdf#page=19) on the rendered page, its hypotheses, the opening proof discussion and the source attribution on pp. 2 and 19.
For two Borel probability measures on the line, neither a point mass, part (2) asserts in particular that the absolutely continuous part of their free sum is nonzero.
I accept that assertion as an established result for this use.
It applies to two limiting probability laws on compact intervals once both have positive variance.
It gives no positive lower bound on that mass uniform in the laws.
Part (1) attributes the formula for atoms to Bercovici and Voiculescu.
I have not reaudited the proofs of the regularity theorems, analyzed later versions or checked any quantitative approximation of a finite convolution by the limiting measure.
