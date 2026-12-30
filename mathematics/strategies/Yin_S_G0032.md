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
| disposition | paused |
| priority | Resume with an estimate of all centered coordinates for varying inputs or an arithmetic choice of scalars that also pays for the other primary components. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="scalars"></a>
## Scalar choices on the selected pairs

2026-12-27T10:24 UTC.
After division by the reciprocal quadratic, the [unit from the higher digits](../claims/Yin_C_G0933_v170.md#digits) can be absorbed in one scalar.
The [two norm derivatives](../claims/Yin_C_G0933_v170.md#norm) have the same order on the selected pairs.
For the [fixed quartic](../claims/Yin_C_G0933_v170.md#quartic) the first derivative has divergent centered energy even after multiplication by any nonzero integer of subexponential size.
The other [trace expression](../claims/Yin_C_G0933_v170.md#trace) retains the ratio of the absolute norm to the selected modulus and a constant depending on the polynomial.
The order alone does not control either quantity.
The [uncorrected full trace](../claims/Yin_C_G0933_v168.md#trace) also has a large residual on shrinking records.
Defer this scalar approach.
The independent finite comparison was transferred to [S33](Yin_S_G0033.md#forcing) (now absorbed into paused [S34](Yin_S_G0034.md#volumes)).

<a id="mechanism"></a>
## Periodicity after addition

2026-12-27T10:13 UTC.
The [two lists](../claims/Yin_C_G0933_v165.md#statement) give an output of maximal primary order by [division before cross multiplication](../claims/Yin_C_G0933_v165.md#construction).
This removes the need to choose a target point first.
The [initial computation](../claims/Yin_C_G0933_v164.md#decision-missing-constant) omitted the signed power sum at index zero.
The [corrected derivative](../claims/Yin_C_G0933_v165.md#derivative) has the opposite sign in its last binomial.
Use the corrected version.

A delegate proposed comparing the contributions of the selected roots with the sum over all trace roots.
The [full trace](../claims/Yin_C_G0933_v168.md#trace) gives an explicit point with an expensive real lift, even allowing a separate fit in each window.
The [moving quotients](../claims/Yin_C_G0933_v168.md#moving) also require substantial corrections in the indicated ranges.
Test a scalar computed from the norm at the selected pairs and keep the cost of the missing primary components visible.
The [local test on a cycle](../claims/Yin_C_G0933_v167.md#statement) allows the same short window even when the period is arbitrarily large.
The independent search for a suitable integral polynomial on the line was transferred to [S33](Yin_S_G0033.md#forcing) (now absorbed into paused [S34](Yin_S_G0034.md#volumes)).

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
I proposed using the common factor of two endpoint polynomials and dividing it out before cross multiplication.
A short range of translates alone need not control the centered coefficients after folding.
