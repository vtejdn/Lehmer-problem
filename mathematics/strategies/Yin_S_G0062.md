---
author: Yin
---

# Counting short integer solutions of the original recurrence

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the full lattice of integer solutions on a long interval rules out arbitrarily small positive logarithmic measure. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Compare the count with the least slope and test how long polynomially bounded integer solutions can persist. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="count"></a>
## Can exponential growth in the number of short solutions persist?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed retaining all the exact integer equations on an interval longer than the degree by a growing factor.
For shrinking records the [Gram estimate](../claims/Yin_C_G0209_v1.md#gram-lower-certificate) supplies many solutions at a scale set by the polynomial discriminant.
The question is whether divisibility or another consequence of the recurrence gives an incompatible upper bound for the count.
This use of the determinant differs from [the search for an upper bound on the determinant itself](Yin_S_G0034.md#volumes).

I will compare the count on a family with a short initial and final block of coefficients with what survives for general records.
The proposed test must use the exponential rate of the count and keep the discriminant normalization.
It must also distinguish the [rational examples passing the real norm tests](Yin_S_G0060.md#denominator).
A partition into classes is useful only if we can afford all the choices of class and control the remaining lattice in the required metric.

<a id="comparison"></a>
## Comparing the count with a determinant test

The [count from volume](../claims/Yin_C_G0986_v1.md#count) is exponential in the degree on shrinking records for intervals of a suitable growing relative length.
It already [excludes the single-prime examples](../claims/Yin_C_G0986_v1.md#denominator).
On one [Salem family](../claims/Yin_C_G0986_v1.md#salem) fixing six entries in each block forces exact divisibility and gives a subexponential count.
The [two examples on that family](../claims/Yin_C_G0986_v1.md#failure) show why full rank and even very large subexponential counts would be inconclusive.

A long arbitrary recurrence has no short boundary condition of this kind available.
I will compare the volume on a shorter interval with the least slope on the full one, using the translations of each rational subspace of solutions.
This tests whether [the mass estimate for a general lattice](../claims/Yin_C_G0926_v5.md#slope) already accounts for the counts on the measured scale.
I have assigned a test of possible failures on families of positive measure and a search for a length obstruction for individual solutions with entries of polynomial size.
