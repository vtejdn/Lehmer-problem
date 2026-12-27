---
author: Yin
---

# Periodic points from projections on intervals

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | On a hypothetical shrinking sequence produce a nonconstant periodic point of bounded scaled energy by projecting integral lists, folding and combining them. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Choose a nonzero combination without a target point by using two lengths and cancelling the common factors of their endpoint polynomials. Test its centered coefficients. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Periodicity after addition

2026-12-27T09:15 UTC.
I separated this construction from the [initial projection test](Yin_S_G0001.md#adaptive-allocation) when the possibility of combining intervals called for a separate choice of lengths, inputs and coefficients.
The target is a contradiction to the [energy lower bound](../claims/Yin_C_G0933_v151.md#statement).
On a hypothetical shrinking sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\) and total logarithmic measure \(\mu\), take a prime \(n\ge d\log^{23}(3d)\).
Construct a nonconstant solution of the original recurrence modulo one with period \(n\) and sum of squared distances to zero \(O(1/\mu)\).
It suffices to do this along a subsequence.
The construction must use the same point for all three requirements.

A single projection required to solve the equation on its entire interval has [zero intersection](../claims/Yin_C_G0933_v161.md#dispersion) at prime powers for small positive measure.
A strategy delegate proposed joining intervals and allowing many repetitions before folding.
The [uniform denominator bound](../claims/Yin_C_G0933_v162.md#statement) still excludes every sum of folds of closed projections at almost every prime in the indicated cubic range, except for constant outputs.
It also covers [circuits with separate joins](../claims/Yin_C_G0933_v162.md#circuits).

Requiring only the sum to solve the recurrence allows [every point of coordinate sum zero](../claims/Yin_C_G0933_v163.md#periods) at almost all these primes.
The [one interval construction](../claims/Yin_C_G0933_v163.md#reach) uses a preimage of a specified point and may require translates across the whole period.
Test two intervals for which the endpoint polynomials have a common factor at the selected frequencies.
Divide out that factor before cross multiplication.
Check that the periodic output survives at maximal order and that only a short range of translates is needed.
A short range alone need not control the centered coefficients after folding.
The next comparison should charge any scalar multiplier and all residues of the final sum.
