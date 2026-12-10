---
author: Yin
---

# Review of exact unit prefixes and strict power orderings with one denominator prime

At 2026-12-10T21:59 UTC I independently reviewed the completed four-section candidate of G0147 version 54, SHA-256 6A720159FA542C9E249F8663B9D83DC06F2D1C5795776A80252094A9AA3BAAC0.
I had independently reviewed the earlier one-place ordering construction and had developed the earlier Farey threshold comparison.
I did not participate in developing this calibration, constrained trace perturbation or exact unit-prefix construction.
I received the completed candidate and its location without development dialogue, author explanations of its proof or prior review conclusions.

<a id="finding"></a>
## The exact prefix survives the perturbation and all designated powers

The trace nodes for the entire even \(m\)-grid are distinct in the stated range of indices, and their monic polynomial is the indicated product with \(U_{m/2-1}(X/2)\).
Substituting \(X=2\cos\theta\) gives the factor \(-4\sin\theta\sin(m\theta/2)\), whose midpoint magnitudes are bounded below by a constant times \(1/m\), including the first and last midpoints.
The discrete cosine interpolant of the prescribed real node values has degree at most \(m/2<s\), and the Nyquist contribution occurs once, giving the claimed supremum bound.
The two perturbations have size \(O_\eta(m^{-2})\), so each keeps all midpoint signs while having the opposite signs at the adjacent endpoints.
The intervals between midpoints and the two endpoint half intervals give exactly \(m/2+1=s\) distinct interior roots, hence all are simple.
The two polynomials share no root because their difference is a nonzero multiple of \(J\) and \(S\) is nonzero wherever \(J\) vanishes at a proposed common root.
At an \(m\)-th root the centered radial factor is \(x_j-b\), the centered prime factor is \(q\), and the interpolating pair has product \(1/(q(b-x_j))\).
The resulting centered value is exactly \(-1\), independent of all the signs of the prescribed square roots.
Both lifted neutral lists have zero log mean and bounded circle supremum, and the prime factor contributes a difference of two translated or dilated logarithmic sine kernels of bounded Haar \(L^1\) norm.
Together with the fixed radial factor this proves the claimed calibration cost independent of \(m\).

For every \(a\mid D\) the full power of \(\Phi_B(X^{mD})\) is \(\Phi_B(X^{mD/a})^a\) by the binomial product.
Thus the entire ordering vector is sampled under a single common dilation of Haar.
The norm of each powered calibration logarithm is at most \(aC_\eta\) by summing over the fiber.
The finite union of all absolute pair-difference tails costs \(O(Y^3C_\eta/K)\), and \(K\) can be chosen before \(N\) and \(R\) with the stated probability slack.
The ordering factor is centered at one on the grid by its even degree in \(X^m\) and the composite-order value \(\Phi_N(1)=1\) for \(N\) having at least two primes.
The two cyclotomic root lists are simple and disjoint and avoid \(\pm1\).
At each of their trace nodes, absence of a common zero of \(S,J\) leaves at most one forbidden value of \(c_0\) for each neutral list.
Hence all resulting trace roots can be chosen simple without losing the uniform probability bounds.
The degree is \(2+4s+m(q-1)+m\varphi(N)\), of order \(m^7\) for fixed \(N\), so the prime number theorem gives \(\log d\sim7R\) at each fixed stage.

In trace coordinates the central condition makes \(H_0+1\) divisible by the monic \(S\).
Varying only the polynomial \(T\) in \(H=ST-1\) keeps every grid value, and root continuity on the chosen disjoint intervals preserves the radial signature.
Almost-everywhere convergence off finitely many limiting power angles and lower semicontinuity of the strict event probabilities preserve the margins in a sufficiently small coefficient neighborhood.
I checked the irreducibility argument without a generic irreducibility assumption on this constrained affine space.
Only finitely many monic integer polynomials of degree at most \(s\) have all roots in the fixed compact interval.
Their possible roots outside \(S=0\) each exclude a proper affine condition through the free constant coefficient of \(T\), and at roots of \(S\) the value of \(H\) is already \(-1\).
This leaves an open set of admissible free coefficients.
When \(h\to\infty\) through integers coprime to \(k=\deg T\), every indicated coefficient mesh tends to zero, even at degree \(k-1\) and with a unit constant numerator.
The Gauss norm of \(T\) and then \(ST-1\) is exactly \(\ell^h\).
For a root with \(|y|_\ell>1\), monicity of \(S\) gives \(|T(y)|_\ell=|y|_\ell^{-s}<1\).
Below the critical positive valuation exponent \(h/k\) the constant term of \(T(y)\) strictly dominates, and above it the leading term does, both incompatible with this identity.
The multiplicative Gauss norm therefore counts exactly \(k\) nonintegral roots of size \(\ell^{h/k}\).
A monic rational factor has an integer valuation exponent for its Gauss norm, so by \((h,k)=1\) it contains either all \(k\) or none of these roots.
A second factor would have degree at most \(s\), be integral at \(\ell\) and at every other prime, and have all its roots in the chosen interval, which was excluded.
The trace polynomial is thus irreducible.
A conjugate trace strictly inside \((-2,2)\) forces the quadratic lift to remain irreducible over the totally real trace field, and uniqueness of the maximal-modulus root gives degree preservation at every power.

For \(n\le R\) and \(a\le Y\), the divisibility \(an\mid m\) puts all \(a\)-th preimages of the primitive \(n\)-orbit on the calibrated grid.
Their factorization preserves unit modulus and hence the absolute resultant is exactly one, including order one.
The injective trace substitution over the residue Laurent polynomial ring preserves the nonzero reduction after clearing \(\ell^h\).
The monic local Gauss norm on linear factors consequently raises to the \(a\)-th power, so clearing the least denominator gives the stated height increment and resultant \(\ell^{ah\varphi(n)}\).
The finite-place factor is essential to the distinction between bounded archimedean measure and the measure after integral normalization.
For the moving stage, the archimedean tolerance gives \(j\mu\to t_0\) and includes all specified multiples in the \(Y\)-list.
Increasing \(R\) after all stage parameters are fixed yields the cutoff relation, and the \(O(Y^2d)\) joint arc count gives the claimed common and individual primitive-point probabilities.
I found no gap within these scope and normalization conditions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact prefix](../../claims/Yin_C_G0147_v54.md#prefix) | Genuine powered minima, joint and marginal probabilities, all unit values through the cutoff and moving exponents. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0147_v54.md#calibration) | Complete node polynomial, midpoint and endpoint signs, cosine interpolation, centered product and bounded absolute log norm. |
| [Finding](#finding) | [Ordering and size](../../claims/Yin_C_G0147_v54.md#order) | Common dilation, full power multiplicities, Markov loss, disjointness and degree asymptotic. |
| [Finding](#finding) | [One-place perturbation](../../claims/Yin_C_G0147_v54.md#place) | Grid constraint, avoidance of small integral factors, Newton slopes, Gauss exponents, irreducibility, powered norms and sampling. |
| [Finding](#finding) | [Cyclotomic ordering](../../claims/Yin_C_G0147_v49.md#order) | Strict joint and marginal probability bounds of the fixed prototype at a freely chosen level. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one Chebyshev sum for the logarithm of the least common multiple. |
| [Finding](#finding) | [Power denominator](../../claims/Yin_C_G0147_v49.md#place) | Multiplicative local Gauss norm at every power and local Frobenius away from the one denominator prime. |
| [Finding](#finding) | [Farey sign-event transfer](../../claims/Yin_C_G0147_v42.md#quantiles) | Arc complexity and per-stage approximation in the primitive-point rather than per-orbit law. |
