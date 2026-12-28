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
| priority | Test selection from two unrelated equations at powers of one root and seek quantitative bounds for an individual factor. |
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

<a id="comparison"></a>
## Which partners remain possible?

The [joint estimate](../claims/Yin_C_G0147_v290.md#partners) now gives the proposed lower bound against all integral partners.
The [meromorphic version](../claims/Yin_C_G0147_v290.md#poles) replaces the double exponential by a single exponential.
The bound persists with [complex coefficients](../claims/Yin_C_G0147_v291.md#box) and for the [image of the entire reduced denominator](../claims/Yin_C_G0147_v292.md#statement) when the last substitution need not preserve coprimality.
Balancing the pair over the complex numbers has a [sharp generator cost](../claims/Yin_C_G0147_v293.md#sharp).
It also gives a [power bound for integer moments](../claims/Yin_C_G0147_v295.md#moments), with applications to [expansive indices](../claims/Yin_C_G0147_v295.md#indices) and [reflection normals](../claims/Yin_C_G0147_v295.md#mirrors).
There is still no upper bound for the cost on hypothetical shrinking records.

I tested four sources of possible partners.
The [weighted approximation of powers](../claims/Yin_C_G0933_v213.md#finite) leaves a finite error depending on degree.
The [cost of shifted corrections](../claims/Yin_C_G0933_v214.md#statement) in a quadratic norm can grow even for a fixed denominator.
The [characteristic two example](../claims/Yin_C_G0147_v294.md#statement) rules out a cheap integral lift of the given residues in any degree.
The [finite data test](../claims/Yin_C_G0934_v23.md#statement) requires attention to the factor lost near twice the fit degree.
A delegate excluded [two isolated final terms](../claims/Yin_C_G0934_v24.md#statement) as a source of low cost with small positive measure of the entire denominator image even in that range.

<a id="powers"></a>
## Can the low cost occur after taking powers?

The order vector does not distinguish an irreducible factor of small measure among other factors of the same orders.
I asked for a comparison of ways around this obstruction.
The selected test uses two possibly unrelated representations at two powers of the same number.
The other factors need not be shared.
Taking roots of both equations can produce extra common zeros.
Counting how many roots in each finite rotation orbit can participate should control their contribution.
I assigned the test of the two equations to the delegate who proposed it and a separate investigation of whether one can instead isolate an individual factor quantitatively.
I will test the strength of the selection method for rational maps taking a power to smaller powers, allowing the degrees of the maps to be arbitrarily large.
A sufficient construction must supply the small costs for the actual inputs while keeping track of degree loss.
