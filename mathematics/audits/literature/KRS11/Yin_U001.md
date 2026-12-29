---
author: Yin
---

# Three omitted values in the disk

<a id="cover"></a>
## The ideal triangle

I use the [first arXiv edition](readme.md#edition) of Kraus, Roth and Sugawa.
In [(1.3), p. 3](../../../literature/pdf/KRS11--arxiv-v1.pdf#page=3), the three order conditions are on zeros, preimages of one and poles, respectively.
In the case of three infinite orders the class consists of holomorphic maps from the unit disk to \(\Omega=\mathbb C\setminus\{0,1\}\).

In [Section 2.3 before Theorem 2.6, p. 5](../../../literature/pdf/KRS11--arxiv-v1.pdf#page=5), take all the angles to be zero.
A conformal map of an ideal hyperbolic triangle onto the upper half-plane takes its three vertices to \(0,1,\infty\) in the boundary correspondence.
Reflection across the sides continues the map to a universal covering of \(\Omega\) by the disk.
The order of the vertices must respect the boundary orientation.
A Möbius map may transfer the disk to a half-plane, taking the sides to geodesics there.
An inverse on the upper half-plane with image in the triangle continues across each open real interval between the marked points by local inversion on its side.

<a id="hempel"></a>
## Derivative at the origin

Let \(V\) be holomorphic on the unit disk with values in \(\Omega\), and put \(a=V(0)\).
The [display following Corollary 2.7, p. 6](../../../literature/pdf/KRS11--arxiv-v1.pdf#page=6) gives Hempel's estimate
\[
 |V'(0)|\le 2|a|\left(L+\big|\log |a|\big|\right),
 \qquad L=\frac{\Gamma(1/4)^4}{4\pi^2}.
\]
The inner logarithm uses the modulus, and the outer absolute value applies to the real logarithm.
In particular \(a=-\rho\) with \(0<\rho\le1\) gives \(L+\log(1/\rho)\) inside the parentheses.
The constant is the reciprocal of the density at \(-1\) in the normalization of the [top of p. 5](../../../literature/pdf/KRS11--arxiv-v1.pdf#page=5).
The sentence after this estimate gives equality exactly for universal coverings with \(a=-1\).
In particular when using the covering with value \(-1\) at zero, the derivative there has modulus \(2L\).
The estimate does not directly apply to a map with poles.

<a id="inspection"></a>
## Extent of the check

On 29 December 2026 UTC I read the title and abstract, the discussion of the method in the introduction, the class definition and the indicated statements and normalizations.
I checked the two displays, the equality statement after the Hempel estimate and the triangle passage on rendered pages 5 and 6.
I accept these external statements in the case of three omissions.
The authors use reflection for the covering and present the derivative estimate as the specialization of a bound using the metric.
I did not audit the continuation argument, the underlying metric estimates, the general multiplicity results or Hempel's original proof.
A bounded title and DOI search for corrections revealed no applicable correction in the results inspected.
The check does not compare the journal typesetting or establish that no erratum exists.
