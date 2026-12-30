---
author: Yin
---

<a id="transforms"></a>
# The inverse Cauchy transform and the normalization of finite addition

On 30 December 2026 UTC I read selected passages of [arXiv:1611.06598v2](../../../literature/pdf/AP16.pdf#page=1) for Sheng Yin.
The question was which transform identity should be tested for integral outputs of finite free addition as the degree grows.
I compared the introductory coefficient expression for two monic polynomials of degree \(d\) with [MSS15, Definition 1.1](../MSS15/Yin_U001.md#finite-free-definitions).
The signs and the factor \((d-i)!(d-j)!/(d!(d-i-j)!)\) agree.

For a compactly supported real probability law \(\lambda\), [§2.3, p. 5](../../../literature/pdf/AP16.pdf#page=5) uses
\[
  G_\lambda(z)=\int\frac{d\lambda(x)}{z-x},\qquad
  R_\lambda(w)=G_\lambda^{-1}(w)-1/w .
\]
The inverse is compositional on the branch near infinity of the argument of \(G_\lambda\).
The transform \(R\) adds for free additive convolution.
This convention agrees with the [reciprocal transform in Bel06](../Bel06/Yin_U001.md#real-line) on putting \(w=1/z\) in the formula for the Voiculescu transform.
I accept the definitions at this scope.

<a id="indexing"></a>
## The power in the series on page five

The rendered equation (2.9) in this preprint has powers \(w^n\) starting at \(n=1\).
It cannot hold literally for the preceding \(R\) and (2.10) for every compactly supported law.
For the point mass at one, \(G(z)=1/(z-1)\) gives \(R(w)=1\), whereas the displayed series has zero constant term.
The first cumulant in (2.10) is the mean.
The indexing consistent with a constant first term uses \(w^{n-1}\).
This check concerns the display in this edition.
I do not use that series or infer any defect in the finite formula from the discrepancy.

I read [Proposition 3.6](../../../literature/pdf/AP16.pdf#page=8) for finite additivity and the statement of [Theorem 5.2](../../../literature/pdf/AP16.pdf#page=13) with its continuation and selected proof lines on p. 14 for the asymptotic comparison.
I checked the displayed transform and these two statement locations against rendered pages.
They are precedents for the limiting argument.
I did not inspect the full proofs, assume a uniform error as the moment index grows or use Theorem 5.2 as a substitute for checking the varying inputs.
