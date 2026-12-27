# Christian Krattenthaler, Advanced determinant calculus

<a id="overview"></a>
## Unaudited discovery overview

Kra99 surveys tools for evaluating determinants and collects explicit formulas with contexts and references.
This overview uses the abstract and the start of the introduction on [pp. 1–2](../../../literature/pdf/Kra99--arxiv-v3.pdf#page=1) and the discussion on [p. 6](../../../literature/pdf/Kra99--arxiv-v3.pdf#page=6) of [arXiv:math/9902004v3](https://arxiv.org/abs/math/9902004v3).
The examples on p. 6 include variants of Vandermonde determinants with positive and negative powers and the evaluation of Cauchy’s double alternant.
The latter gives a product expression for Gram determinants built from geometric series.

<a id="cauchy"></a>
## Yin’s attribution for the determinant of geometric series

At 2026-12-27T11:39 UTC I checked the rendered [p. 6, (2.7)](../../../literature/pdf/Kra99--arxiv-v3.pdf#page=6) for Sheng Yin.
The retained version has 67 pages and SHA-256 `d185dc9aa4c264170246938a291bac726198c217289c2e2e63b386554c4b62d0`.
The determinant with entries \(1/(X_i+Y_j)\) has numerator \(\prod_{i<j}(X_i-X_j)(Y_i-Y_j)\) and denominator \(\prod_{i,j}(X_i+Y_j)\), assuming nonzero denominators.

For the [geometric series matrix](../../../claims/Yin_C_G0933_v180.md#series) take \(X_i=-b_i,\ Y_j=1/\bar b_j\) with \(0<|b_j|<1\).
Divide column \(j\) by \(\bar b_j\).
This gives entries \(1/(1-b_i\bar b_j)\).
Each difference pair in the numerator becomes \(|b_i-b_j|^2/(\bar b_i\bar b_j)\).
The factors of \(\bar b_j\) cancel between the column scaling, the \(d-1\) difference pairs at \(j\) and the \(d\) factors in the denominator.
This is the identity proved directly in the linked argument, where repeated points in the later inequality are handled by continuity.
The [two graph volumes](../../../claims/Yin_C_G0926_v1.md#transverse) use another substitution into the same formula.
This statement check records attribution only and makes no claim about priority or the proofs in the source.
