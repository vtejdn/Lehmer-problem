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
| priority | Test whether bounded solutions with coprime determinants can generate the recurrence lattice at controlled cost. |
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

<a id="generators"></a>
## Can several solutions replace one solution with determinant one?

On 29 December 2026 UTC I retained the [volume criterion](../claims/Yin_C_G0986_v2.md#statement) for Sheng Yin.
Along an arbitrary sequence the count condition requires both a positive lower bound for the logarithmic measure and an additional volume bound at one fixed multiple of the degree.
When the measure stays bounded, the [geometric characterization](../claims/Yin_C_G0986_v3.md#criterion) identifies what would cause the volume bound to fail along a subsequence.
The [single integer solution test](../claims/Yin_C_G0986_v5.md#statement) removes this second requirement.
For any fixed \(B>1/2\), the gap is equivalent to an upper bound \(O_B(d\log d)\) on the length of a nonzero solution with all entries bounded by \(d^B\).
One can even prescribe [a long initial block of zeros](../claims/Yin_C_G0986_v5.md#numerator) at a cost in the entry bound.

I will stop optimizing the [prime power comparison](../claims/Yin_C_G0986_v4.md#threshold) with independent samples.
Its threshold at \(B=2\) is of order \(d(\log d)^4/(\log\log d)^3\), and [using all the polynomial factors](../claims/Yin_C_G0986_v4.md#factors) with the same upper comparison still needs a lower bound for the absolute Hankel determinant \(H\).
Even [shared integer samples and congruences](../claims/Yin_C_G0986_v6.md#consequence) can leave too much freedom.
The analogous [comparisons on pairs of truncated series](../claims/Yin_C_G0986_v8.md#obstruction) miss the common denominator.
The [signed minors](../claims/Yin_C_G0986_v8.md#minors) recover its reciprocal when the numerators are coprime, but controlling the cost of this recovery remains open.

At the lengths supplied by shrinking records, the [small values of the determinant](../claims/Yin_C_G0986_v7.md#lower-tail) preclude the needed uniform lower bound for the independent comparison.
At the other extreme the [polynomial sampling inequality](../claims/Yin_C_G0986_v9.md#statement) lets us retain nearly the full maximum of \(H^{1/d}\) on integer solutions after excluding all primes dividing any one earlier nonzero bounded determinant.
This suggests using several sets of translates to generate the full lattice.
I will investigate generation with bounds on the coefficients and the effect of prescribing a sum of the generators.
I assigned separate tests of the availability of small coprime determinants and of a single determinant of absolute value one.
For further work the relevant distinction is between equations in the actual recurrence lattice and bounds that hold on all real solutions.
