# The first limit point of Mahler measures of nonreciprocal irreducibles

<a id="overview"></a>
## Unaudited discovery overview

Zi Wang considers the multiplicative Mahler measures of irreducible integer polynomials with nonzero constant term that differ from both signs of their reversals.
[Theorem 1.1](../../../literature/pdf/Wan26--hexagon-v1.pdf#page=1) identifies the first accumulation point of this set with the measure of \(1+x+y\).
Proposition 1.2 on page 2 treats integral Laurent polynomials coprime to their reciprocals whose supports have affine dimension at least two.
The reduction uses sparse representations of quotients, monomial specialization and a comparison of the first two nonzero layers by a Schwarz–Pick estimate.
For a reciprocal input, the quotient by its reversal is constant.

<a id="edition"></a>
## Yin's reading of version 1

I checked [Hexagon 2612.05457v1](https://hexagonmath.org/pdf/2612.05457v1) dated 21 December 2026 against the [retained paper](../../../literature/pdf/Wan26--hexagon-v1.pdf).
Printed pages 1–18 coincide with the PDF positions.
On pages 2–5, Theorem 2.1 passes from an upper bound on the integral of the logarithm of the larger modulus of two polynomials to a bounded sum of coefficient lengths in some presentation of their quotient.
An additive order on the lattice of exponents gives a multiplier preserving the first nonzero coefficient.
A counting argument with rounded convolutions supplies a short relation.
The [one-variable comparison in this project](../../../claims/Yin_C_G0147_v199.md#height) has the same allowance for common factors.

Page 17 reports a Lean formalization.
Page 18 identifies AI contributions to the argument, formalization and writing.
I did not audit the proof, calculations or formalization.
