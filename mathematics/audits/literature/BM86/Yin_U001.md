---
author: Yin
---

<a id="bm86-u001"></a>
# The genus-zero bound for a minimal linear relation of units

<a id="minimal-relation"></a>
## Corollary I on the rational function field

Take \(t\ge3\) nonzero rational functions \(u_i\in\mathbb C(z)\) whose sum is zero, with each proper subset linearly independent over \(\mathbb C\).
This is the meaning of nondegenerate in Section 1 of [the original article](readme.md#edition).
Let \(S\) contain all zeros and poles of these functions on the projective line.
With \(v\) denoting order at a point, the projective height and its genus-zero bound are
\[
        H=-\sum_v\min_i v(u_i),\qquad
        H\le \binom{t-1}{2}(|S|-2).
\]
Theorem A on printed page 427 refines the bound by the number of the terms that are local units at each place.
Corollary I there gives the consequence for a single set \(S\).
The nondegeneracy assumption holds for a minimally dependent tuple of functions after multiplying its members by their nonzero constant relation coefficients.

The coefficient in the case needed here can also be checked in Brownawell's [polynomial formulation, part A](https://oda.mfo.de/bitstream/handle/mfo/883/full-text.pdf?sequence=1#page=5).
Take \(S\) to contain infinity and clear common denominators and the polynomial gcd of all coordinates.
The resulting polynomials have greatest common divisor one, have all finite zeros in \(S\setminus\{\infty\}\), and retain their minimal dependence and zero sum.
Common rescaling preserves \(H\) by the sum formula.
It now equals the greatest of their degrees, since the minimum order at every finite point is zero.
Part A bounds each degree by \(\binom{t-1}{2}(|Z|-1)\) for a finite set \(Z\) containing all the polynomial zeros.
Choosing \(Z=S\setminus\{\infty\}\) gives precisely the displayed bound.
If the original finite set of places omits infinity, a fractional linear coordinate change can first send any one of its places to infinity.

In Sections 2–3 the authors divide the Wronskian of independent functions by their product.
They estimate the orders of derivatives at individual places and take maximal minors by successively omitting a function from a minimal relation.
Section 4 derives the common-set corollary.
The inspection covers the hypotheses, location and method in the online transcription, and the explicit genus-zero coefficient in the author's polynomial account.
It does not certify the typesetting of the omitted corollary display or the proof for arbitrary genus.

For \(u_i=c_i z^{a_i}R(z)^{b_i}\), one can take \(S\) to consist of zero, infinity and the distinct zeros and poles of \(R\) in \(\mathbb C^\times\).
If there are \(N\) such points, the right side is \(\binom{t-1}{2}N\).
The extraction of an algebraic relation at the poles of a powered-polynomial quotient and its Mahler-measure consequences require their own argument.
