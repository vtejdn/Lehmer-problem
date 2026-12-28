---
author: Yin
---

# Joint height and sums of the exponents after cancellation

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Compare a positive logarithmic measure with the least cost of a polynomial partner of arbitrary degree. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Keep the additive structure of the support through factor selection and test whether a small input supplies a low-cost partner. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="sumsets"></a>
## Can the degree of the partner be left free?

On 28 December 2026 UTC I chose this question under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
For an irreducible reciprocal input \(P\) of positive logarithmic measure \(\mu\), take a nonzero integral polynomial \(Q\) avoiding \(P\).
The logarithmic height of this pair is
\[
           h=\int\log\max(|P|,|Q|)=\mu+\int\log^+|Q/P|
\]
with probability arclength.
The [least weight in S47](../claims/Yin_C_G0933_v212.md#records) controls the supremum problem at a degree tied to the input.
The [signed comparison](../claims/Yin_C_G0933_v210.md#growth) still charges the total degree when comparing logarithms in mean.
I want a lower bound against all \(Q\), even after large cyclotomic corrections.
The [joint completion argument in Ringer's preprint](../audits/literature/Rin26/readme.md#completion) suggested revisiting the quantitative loss in passing to a short presentation.

The [integer presentation](../claims/Yin_C_G0147_v285.md#box) constrains all exponents to a box mapped to the line by integer generators.
The [multiplicity argument](../claims/Yin_C_G0147_v289.md#count) bounds the number of terms after cancellation.
Its proof also places the exponents in a translated polytope before the last specialization.
I will apply the [iterated sumset estimate](../claims/Yin_C_G0345_v196.md#statement) there, aiming at \(h\gg\log(1/\mu)\) as \(\mu\to0^+\).
This would improve the [previous pole bound](../claims/Yin_C_G0147_v288.md#poles) by one exponential.
It would also make a partner of cost \(o(\log(1/\mu))\) on a subsequence of every hypothetical shrinking record sequence sufficient for the gap.

One delegate tests how the geometry of the presentation depends on height, including whether the numerator alone can force many generators.
Another searches for a partner or integer series carrying the small pole mass at sufficiently low cost.
I will check whether choosing the order classes before estimating the sumset can avoid losses from irrelevant factors.
The [square construction in S44](Yin_S_G0044.md#denominator) still needs a multiple in a prescribed square class.
Here an arbitrary coprime partner will do, and one may use a quotient with cancellation if a positive mass of known size remains detectable.
