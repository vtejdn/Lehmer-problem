# Gorkin, McCarthy, Pott and Wick on the Gram matrix of normalized kernels

<a id="edition"></a>
## Inspected edition

The [retained preprint](../../../literature/pdf/GMPW14--arxiv-v2.pdf) is [arXiv:1404.3088v2](https://arxiv.org/abs/1404.3088v2) dated 5 July 2014.
Its six printed pages coincide with the PDF positions.
The [journal article](https://doi.org/10.1007/s00013-014-0667-8) appeared in Archiv der Mathematik in 2014.
The page references below refer to the open author version.
No redistribution permission for the local copy is inferred.

<a id="overview"></a>
## Unaudited discovery overview

The paper concerns the Gram matrix of the normalized Szegő kernels at points of an interpolating sequence in the disk.
The abstract and first page describe thin sequences and perturbations of orthonormal bases.
Section 2 compares interpolation constants, the separation product and Gram matrix norms.
Theorems 3.5 and 3.6 on pages 4–5 treat compact and Schatten perturbations of the identity.
This summary uses the opening section, Section 2 and selected statements in Section 3.

<a id="bounds"></a>
## Yin's attribution check on uniform kernel bounds

On 26 December 2026 I checked the conventions on page 1 and the rendered [page 2](../../../literature/pdf/GMPW14--arxiv-v2.pdf#page=2), Section 2.
For points \(\alpha_j\) in the disk the separation constant is the infimum of the products of their pseudohyperbolic distances from the other points.
Proposition 2.1(i), attributed there to Shields and Shapiro, bounds both the Gram norm and the inverse Gram norm by the square of the interpolation constant.
Theorem 2.2, attributed there to Earl, bounds that constant in terms of the separation constant alone.
The normalized kernels have coefficient sequences \((1-|\alpha_j|^2)^{1/2}\bar\alpha_j^l\) with \(l\ge0\).
Thus the two estimates identify the uniform version of the kernel comparison in [C933 v108, (8)](../../../claims/Yin_C_G0933_v108.md#norm) with \(\alpha_j=\bar z_j\), since \(1-|z_j|^2\) is then comparable to \(1/L\) and its proof bounds the separation product below.

For clarity, even reading the two statements only for infinite sequences suffices for the attribution.
Extend a finite list with separation product bounded below by \(c>0\) by choosing one more point at each step \(n\ge1\) whose product of distances from the finitely many earlier ones exceeds \(1-2^{-n-2}\), with its modulus also greater than \(1-2^{-n-2}\).
Each fixed pseudohyperbolic distance tends to one as the added point tends to the boundary.
Each earlier point loses at most the indicated factor, so all products are bounded below by \(c\prod_{n\ge1}(1-2^{-n-2})>0\), taking \(c\le1\).
The added list satisfies the Blaschke summability condition.
The section states Carleson's criterion for interpolation with that separation product.
Restrict the resulting upper and lower quadratic form bounds to the original coordinates.

This supplies the attribution requested in [R2123](../../reviews/Yin_R_G2123_v1.md#finding).
I checked the cited formulations and their fit to the normalization, without auditing their source proofs.
The project argument proves both inequalities in (8) directly.
