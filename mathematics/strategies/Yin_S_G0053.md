---
author: Yin
---

# Square remainders for traces of successive powers

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded square-remainder trace subroute whose capacity and integral-multiplier bounds for second and fourth power traces (C966v1 to v6) are absorbed into [S52](Yin_S_G0052.md#residual). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S52](Yin_S_G0052.md#residual); retain this record for historical anchors and evidence links. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="remainder"></a>
## Remainders of smaller degree

2026-12-30 UTC: Absorbed into [S52](Yin_S_G0052.md#residual), consolidating trace-parity changes and successive-power trace polynomial-sqrt remainders under [S37](Yin_S_G0037.md#route).

On 29 December 2026 UTC I chose a test proposed by a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The difficulty with [changing parity parts](Yin_S_G0052.md#competitors) is to produce a useful change for an arbitrary record.
Here we start with two prescribed powers of the input, the second and the fourth.
Take the polynomial part of the square root of the product of their monic trace polynomials.
Test whether the square of this polynomial part less the product, divided by four, supplies an integral polynomial of lower degree.
Its zeros outside the real trace interval could measure the loss in this construction.
The point of using the polynomial part in the trace coordinate is to obtain a forced cancellation at both ends after returning to the circle.

I assigned a necessary lower bound for this loss from the [height bound for a selection of polynomial factors](../claims/Yin_C_G0147_v290.md#selection).
I will compare it with upper bounds using integral multipliers before taking the polynomial part.
Costs for the multiplier, the first nonzero coefficient of the error and possible cancellations must be included.
An obstruction for the unmodified construction alone would still leave the choice of multiplier open.
We will curtail this route if the lower bound leaves only an unsupported upper bound for essentially the same height problem.

<a id="comparison"></a>
## What forces the cost?

The [height comparison](../claims/Yin_C_G0966_v1.md#statement) gives a logarithmic lower bound in the inverse measure for every integral multiplier.
The [ramification estimate](../claims/Yin_C_G0147_v316.md#statement) makes the search [finite at any given cost](../claims/Yin_C_G0966_v4.md#statement).
For a fixed input, [high powers of a fixed factor](../claims/Yin_C_G0966_v2.md#cost) have an explicit limiting zero distribution.
Even a [multiplier chosen for the input](../claims/Yin_C_G0966_v3.md#statement) must pay for odd numbers of roots inside the test circles.

The [capacity estimate](../claims/Yin_C_G0966_v5.md#statement) and [construction in the integral lattice](../claims/Yin_C_G0966_v6.md#statement) account for both sides of the comparison.
The upper bound uses a multiplier of degree at most the trace degree, with a logarithmic loss in that degree.
The lower bound holds in every degree.
On any shrinking sequence of Salem records the least cost would already grow faster than every power of the inverse measure.
In particular, a bounded cost on all shrinking records would itself require ruling out such a sequence.

I paused this route on 29 December 2026 UTC, including the multiplier searches.
The bounds do not exclude the inputs giving large capacity.
At small capacity the logarithmic loss in the construction still prevents the required comparison.
Resume with an arithmetic constraint on the excess over the capacity contribution or an independent way to exclude the large contribution on strict records and remove the loss for small contributions.
I returned the allocation to the [comparison of mechanisms](Yin_S_G0001.md#adaptive-allocation), including tests of the construction alternative in the original problem.
