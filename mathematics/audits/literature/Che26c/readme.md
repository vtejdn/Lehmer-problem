# Shiwei Chen on sparsity and Mahler measure

<a id="overview"></a>
## Unaudited discovery overview

On 27 December 2026 UTC I read the abstract and main statements in the [18 December preprint](https://hexagonmath.org/2612.04014v1), selected the proof outlines and parts of §§2–4 and 8, and read §§5–7 for the discussion of divisors, modular tests, traces and a signed norm.
The following overview describes the paper's claims.

* [Theorem 1, p. 1](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=1) gives a lower bound of \(2^{-18}k^{-3}\) for the positive total logarithmic Mahler measure of an integer Laurent polynomial with \(k\ge2\) terms, in any number of variables.
  An additional estimate uses the dimension of an irreducible factor of the polynomial or its lift.
  The proof outline uses short balanced relations on the exponents and the dimension of the supports of the factors, with a second method by controlled specialization in §4.
* [Theorem 2, pp. 2–3](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=2) compares the distributions of the moduli with the same coefficients when the two supports preserve short balanced relations.
  Finite convolution operators and a bound for small values give a quantitative Boyd–Lawton estimate, including torus zeros.
* [Theorem 3, p. 3](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=3) treats a monic degree \(d\) polynomial with no zero or torsion root.
  For divisibility in a \(k\)-term integral polynomial of span \(N\) the bound is \(d/(1024Nk^2)\).
  The congruence version uses a bounded number of terms modulo one prime, degree \(O(d)\) and a common factor with the original reduction of degree at least a fixed proportion of \(d\).
  The prime and test may vary.
  The first argument uses the Gram matrix of columns of powers and the second uses a triangular substitution on a sumset.
* [Theorem 4, p. 4](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=4) characterizes finite prefixes of integer traces obtainable from squarefree cyclotomic products in all sufficiently large even degrees.
  The other part uses a rational reciprocal polynomial to test a condition on logarithmic capacity together with integrality of a short prefix.
  The rational example does not give a sequence of integer polynomials for the unrestricted question.

<a id="edition"></a>
## Yin's edition and use

I used [Hexagon 2612.04014v1](https://hexagonmath.org/pdf/2612.04014v1), with the matching version in the margin of the [retained original](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf).
Its 21 PDF pages agree with the printed pagination on the passages used.
The record's author comment says 22 pages.
The title page names Shiwei Chen and gives 18 December 2026.
The public record identifies primarily AI-generated text with partial human checking.
I made no review of its companion code or formalization.
My [proof inspection](Yin_U001.md#che26c-u001) concerns the growth estimate on p. 4, the [power column rank bound](Yin_U001.md#rank) on pp. 12–13, the multiplicity estimate and the full rank determinant argument on pp. 14–15.
The other theorem statements above serve for discovery only.
