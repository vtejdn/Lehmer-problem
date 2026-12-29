---
author: Yin
---

# Walsh support and the cost of changing signs on a trace grid

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Seek an integer array with extra divisibility at two and small weighted square sums on dyadic levels of a shrinking record. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test nonlinear projection restrictions and the distribution of local orders, then assess exceptional arrays and the cost of averaging conjugate sums. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="distance"></a>
## Can the same array carry both gains?

On 29 December 2026 UTC I chose a test of the [selection criterion](../claims/Yin_C_G0933_v37.md#criterion) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For a proposed shrinking sequence of strict records one needs an upper bound for the weighted square sums of an integer array, a degree bound and a lower bound for the mean distance to the support of its Walsh transform.
The [abundance argument](../claims/Yin_C_G0933_v37.md#abundance) supplies many arrays satisfying the first two conditions.
Achieving the third at the same time would contradict the [arithmetic norm inequality](../claims/Yin_C_G0933_v37.md#transfer).

A strategy delegate used [selection by signed orders](../claims/Yin_C_G0147_v290.md#partners) to obtain [separation for sums of several labels](../claims/Yin_C_G0933_v215.md#separation).
This constrains the [affine hull of the vertices](../claims/Yin_C_G0933_v215.md#test) and even [some covers by different systems](../claims/Yin_C_G0933_v215.md#limits).
The [prime ideal question in S20](Yin_S_G0020.md#pause-and-separation) remains paused.
I am testing the dual operation on arrays directly.
An equation on the Walsh support forces the absolute values on the original cube to be invariant under a simultaneous change of signs.
It can increase the distance in the criterion while raising the weighted cost.

I chose to measure the cost by combining a conditional norm on the other coordinates with the signed separation on a whole orbit.
The first test is whether equations involving few labels can contribute a positive proportion of the required distance.
A large cost would direct the search toward a genuinely different shape of Walsh support or toward cancellation in the local sums.
A small cost would make an explicit construction by equations worth testing.

<a id="exceptional"></a>
## What escapes the short equations?

The [cost of symmetries](../claims/Yin_C_G0933_v216.md#statement) limits the maximum distance to the affine set cut out by all equations of width up to a small constant times \(\sqrt{\log(1/\mu)}\).
Together these equations give [only a vanishing fraction](../claims/Yin_C_G0933_v216.md#distance) of the required mean distance.
The true support can be much smaller than the affine set.

I assigned separate tests of missing patterns in projections and of the distribution of actual local orders across the abundant family.
The first allows equations of arbitrary form on small blocks.
The second must account even for a few very high orders, which could affect the average with no positive density of improved places.
The [volume estimate](../claims/Yin_C_G0933_v38.md#common) also makes a common lattice of high orders a poor starting point for finding an exceptional array by volume.
I will compare the room left for such an array with the possible loss in passing from individual conjugate sums to a weighted square sum.
