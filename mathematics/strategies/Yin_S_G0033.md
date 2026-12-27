---
author: Yin
---

# Integral forcing on the line and a finite quadratic form

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an integral Laurent polynomial outside the ideal of a shrinking record with bounded scaled cost in the inverse Gram form of its shifts. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Choose an integral remainder and an integral correction working on both sides of a long middle interval. Bound the total cost, including the middle. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="tails"></a>
## Paying for the interval between the two real tails

2026-12-27T10:24 UTC.
The [trailing block](../claims/Yin_C_G0933_v171.md#prediction) of the positive predictor has small rational cost.
The least integral multiple still carries the full denominator.
By the [two window bounds](../claims/Yin_C_G0933_v171.md#windows), a fixed choice of two real tails and the nearest integers on the middle interval gives an upper bound with an automatically nonzero integral remainder.
For a shorter middle one also has a converse at reduced window length.
The [diagonal estimate](../claims/Yin_C_G0933_v171.md#pairs) tests only the individual contributions of the poles.

The [signed estimate](../claims/Yin_C_G0933_v169.md#statement) retains all the cross terms by observing the same integral jump on both intervals.
For tails of length at least \(d\log^{10}(3d)\), the middle length must be at least
\((1-o(1))(d/\mu)\log(1/\mu)\) to keep the total cost of order \(1/\mu\).
The trivial rounding estimate already exceeds the budget there.
Investigate a single arithmetic choice retaining the small error through this middle interval.
A separate construction may target only the finite autocorrelations of the forcing, without prescribing either real tail.

<a id="forcing"></a>
## The finite test without a period

2026-12-27T10:13 UTC.
A strategy delegate proposed fitting the windows of a [periodic lift](Yin_S_G0032.md#mechanism) separately to remove the unknown real continuation from an energy estimate.
The resulting [finite criterion at cubic periods](../claims/Yin_C_G0933_v166.md#finite) has no coefficient bound.
I separated the problem on the line after obtaining the [criterion at arbitrary degree](../claims/Yin_C_G0933_v167.md#statement).
It no longer requires a prime, a prescribed group or a lift of a target point.

Suppose [strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\) have positive total logarithmic measures \(\mu\) tending to zero.
Write \(P\) for the corresponding monic irreducible reciprocal input and take \(L\ge d\log^{9+\epsilon}(3d)\) for any fixed \(\epsilon>0\), or use the more precise range of the criterion.
Produce on a subsequence one integral Laurent polynomial \(F\) with \(P\nmid F\) and \(\mu\mathcal Q_L(F)=O(1)\).
Here \(\mathcal Q_L\) is the inverse Gram form in (1) of the criterion, computable using the autocorrelations of \(F\) at lags below \(L-d\).
A construction on a subsequence of every hypothetical shrinking record sequence would contradict (2).
The cheap input \(F=P\) explains the importance of retaining the ideal condition.

The [predictor lower estimate](../claims/Yin_C_G0933_v168.md#predictors) requires \(m(F)\le\tfrac12\log(1/\mu)+O(1)\) at the indicated logarithmic lengths.
Indeed the [Gram upper estimate](../claims/Yin_C_G0345_v989.md#width) gives \(\log\Delta_{L-d}/(L-d)=o(1)\) there with the subscript counting shifts.
A small rational trial still has to pay its integral scaling.
A delegate proposed starting with a fixed nonzero integral remainder of degree below \(d\), splitting the partial fractions between the two real tails and subtracting a multiple of \(P\) with integral coefficients in the middle.
I selected this construction for a comparison allowing all cross terms of the roots.
Test whether both tails can be inexpensive for a common choice of middle length and whether a single integral correction there retains the saving.
The [full trace test](../claims/Yin_C_G0933_v168.md#limits) shows why the correction itself can be large.
