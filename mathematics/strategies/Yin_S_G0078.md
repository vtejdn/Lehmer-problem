---
author: Yin
---

# Independent power substitutions on products of conjugate sets

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Compare simultaneous prime divisibility with the actual cost of integer coefficients after only some coordinates leave the original set of conjugates. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a forcing argument on an individual short multiple, a new upper estimate for the actual recurrence or a simultaneous saving reaching the required scale. |

<a id="mechanism"></a>
## Changing selected coordinates

On 31 December 2026 UTC I selected this test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common task](../tasks/Yin_T_G0002_v1.md#contract).
The comparison of the available strategies left the [trace test](Yin_S_G0074.md#universal) without a prescribed positive threshold.
I requested an independent way to force an arithmetic contradiction on an actual shrinking record.
A strategy delegate proposed the following mechanism.

Let \(P\) be a [strict record](../claims/Yin_C_G0933_v35.md#records) of degree \(d\), and \(Z_n\) the set of all \(n\)-th powers of its roots.
For a nonzero integer polynomial in \(k\) variables of separate degrees below \(2d\), divide by \(P\) separately in each coordinate.
Test the polynomial on products of sets in which independently chosen \(Z_{p_i}\) replace some copies of \(Z_1\).
Seek simultaneous prime divisibility on a first nonzero restriction that is strong enough to contradict the coefficient cost after paying for the unchanged variables.

The [common line tests](../claims/Yin_C_G0345_v782.md#statement) and [their kernel comparison](../claims/Yin_C_G0345_v787.md#kernel) impose the full collection of coordinate conditions.
Here the first nonzero restriction can occur at an arbitrary intermediate number of replacements.
All factors and all prime choices are tested on one polynomial.
This does not require prescribing a different representative at each place.

<a id="first"></a>
## The comparison with a product of scalar relations

I assigned the propagation proof, an exact minimum support test and a comparison of the integral coefficient length at small excess over \(d\).
The comparison must account for the field of the unchanged coordinates and allow repeated primes.
A restriction that simply recovers the scalar cost at all relevant widths would leave the original gap beyond reach by this argument.
The first possible saving must be tested on a nonzero integer polynomial satisfying the actual vanishing requirements.

<a id="support"></a>
## The first nonzero restriction

The [prime factors and support minimum](../claims/Yin_C_G1014_v1.md#statement) apply at each possible number \(t\) of changed coordinates, including repetitions of a prime.
The minimum support is exactly the \(t\)-th power of the one-variable minimum.
For integral length, the same product benchmark after allowing for the unchanged variables is [sharp for cofactors of degree at most one](../claims/Yin_C_G1014_v1.md#linear) and in [two quadratic cases](../claims/Yin_C_G1014_v1.md#quadratic).
Even outside these cases the estimate from a single prime in each slot is at most \(1/(\mathrm e u)\) per slot, where \(u=Lm(P)/d\) at separate degree \(L\).
I chose to test a common average over many primes on the same polynomial.
This must allow vanishing at some tuples and use the exact geometric mean over embeddings after the unchanged coordinates are fixed.

<a id="cost"></a>
## Many primes and the volume test

The [common prime average](../claims/Yin_C_G1014_v2.md#statement) gives a lower bound of order
\(u^{-5/4}(\log(1/u))^{-1/4}\) per changed coordinate after paying for the unchanged variables.
One can [exclude zero evaluations successively](../claims/Yin_C_G1014_v2.md#choices) while [transporting the probability through every embedding](../claims/Yin_C_G1014_v2.md#lower).
The estimate allows arbitrary coefficient fields with algebraic integer coefficients.
The gain over the best single prime tends to infinity.

I requested an opposing estimate using coefficient dimensions and simultaneous restrictions.
The [volume obstruction](../claims/Yin_C_G1014_v3.md#statement) has an additional factor \(r^{1/4}\) in dimension \(r\) over the coefficient field.
The estimate is on the maximum over a convex body of the indicated volume.
It leaves open the existence of an exceptional individual multiple whose length is much smaller than the typical scale of that body.
The [biased recurrence test](../claims/Yin_C_G1014_v3.md#recurrence) would force a sufficiently short multiple, so its asserted concentration fails eventually on any shrinking sequence.
I have no independent reason forcing that concentration on actual records.

I pause the route at the lack of an upper estimate for the exceptional vector.
Resume if an arithmetic argument controls this finite recurrence on records, if a method produces short integral relations outside the volume comparison, or if a construction couples the nonzero restrictions to a gain beyond their actual coefficient cost.
Improving just the single prime constant or the exponent in the lower estimate would leave the missing implication unchanged.
