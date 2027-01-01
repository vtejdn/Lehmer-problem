---
author: Yin
---

# Fournier on Paley's theorem for lacunary coefficients

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I inspected the [second arXiv version](https://arxiv.org/abs/1407.1458v2) of John J. F. Fournier's paper.
The [local original](../../../literature/pdf/Fou14--arxiv-v2.pdf) has 16 pages with matching printed and PDF page numbers and SHA-256 `852519f6f56bcbd37942e3f6adc2aafc449e0e6618d6e8e985880c0b0283b0f9`.
The arXiv stamp is 27 June 2024 and the text on page 1 is dated 26 June.
The bibliography key Fou14 follows the first submission year.

I read the abstract, introduction, statement and projection argument on pp. 1–3, with rendered inspection of pp. 1 and 3, and located the later variants on pp. 4–8.
For an integrable function with vanishing negative frequencies, the paper controls its Fourier coefficients at strongly lacunary indices in square sum.
It uses two factors of equal modulus and two nested families of orthogonal projections.
The frequency gaps put the needed vectors in the specified subspaces.
Differences of successive projections then give orthogonal terms in each of two sums.
Sections 3 and 4 treat a different vanishing condition, partially ordered duals of compact abelian groups and finite Riesz products.
The introduction also points to refinements in Sections 5 and 6 motivated by the Littlewood conjecture.
I did not audit the proof or inspect all those extensions.

<a id="paley"></a>
## The finite analytic polynomial case

[Theorem 1.1 and (1.1)–(1.2) on p. 1](../../../literature/pdf/Fou14--arxiv-v2.pdf#page=1) use probability arclength, the Fourier coefficient against \(e^{-int}\), a nonnegative index sequence with \(k_{j+1}>2k_j\), and vanishing at all negative frequencies.
The square root of the sum of squared coefficient moduli at those indices is bounded by an absolute constant times the integral of the absolute value.
The reduction to a finite sequence in [(2.3) on p. 2](../../../literature/pdf/Fou14--arxiv-v2.pdf#page=2) and the [conclusion after (2.7) on p. 3](../../../literature/pdf/Fou14--arxiv-v2.pdf#page=3) give the constant two.
The two factors have equal modulus, so the product of their \(L^2\) norms in (2.3) is exactly the original \(L^1\) norm.
This identifies the known estimate behind the [separated coefficients in C1039 v13](../../../claims/Yin_C_G1039_v13.md#sparse).
That argument gives its own proof by factoring a polynomial.
The present check is for attribution only.
