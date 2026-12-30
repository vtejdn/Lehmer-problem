---
author: Yin
---

# Integral forcing on the line and a finite quadratic form

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Superseded subroute whose finite inverse-Gram forcing criterion and signed-tail middle-span lower bounds (C933v167 to v179) are absorbed into [S34](Yin_S_G0034.md#volumes). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S34](Yin_S_G0034.md#volumes); retain this record for historical anchors and evidence links. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="arithmetic"></a>
## The longer middle and the two integral tests

2026-12-30 UTC: Absorbed into [S34](Yin_S_G0034.md#volumes), which carries the joint shift-Gram determinant and prime-power prediction comparison together with the open upper-construction obligation.

2026-12-27T11:35 UTC.
The [finite projection estimate](../claims/Yin_C_G0933_v177.md#statement) removes the logarithmic loss in the observation length for short forcing, even at circle roots.
It uses a [density with controlled entropy](../claims/Yin_C_G0933_v176.md#statement) and the [boundary fiber comparison](../claims/Yin_C_G0933_v172.md#fibers).
For strict records the [arithmetic determinant estimate](../claims/Yin_C_G0933_v178.md#intervals) forces both a longer middle at small signed tail cost and a [larger span](../claims/Yin_C_G0933_v178.md#forcing) at small forcing cost.
At \(L\ge d\log^{10}(3d)\), with \(B=1/\mu\to\infty\), either corresponding length has to be at least
\[
             (1-o(1))\frac{2^{1/3}}3\,d B^{4/3}\log B
\]
for a cost \(O(B)\).
The proof uses the actual jump matrix at both intervals.
The [causal prediction criterion](../claims/Yin_C_G0933_v174.md#statement) measures the price of an integral terminal recurrence through all intermediate steps.
A cheap start and one successful cut do not yet bound this total.

The [filtered block argument](../claims/Yin_C_G0933_v173.md#statement) requires a stronger domination than the inverse Gram trace.
The [fixed residue construction](../claims/Yin_C_G0933_v175.md#statement) supplies the rational norm identity under a field condition.
At prescribed positive scalar the [finite tests](../claims/Yin_C_G0933_v179.md#statement) now decide integral feasibility, and one [cyclic solution](../claims/Yin_C_G0933_v179.md#cycle) at a sufficient period would retain both nonmultiples and bound their total finite cost.
These pair constructions exclude the circle-root case and have no uniform upper construction at the required scalar.
The [quadratic example](../claims/Yin_C_G0933_v179.md#quadratic) keeps the residue fixed within each comparison while allowing arbitrary width, at a fixed positive measure.

Defer further tests at prescribed scalar and refinements of the necessary length.
Resume with a construction of one feasible integral word on the actual inputs, a comparison controlling the joint cost of the middle and the tails, or another arithmetic estimate producing the unrestricted span input in the [line criterion](#forcing).
The [determinant route](Yin_S_G0034.md#volumes) uses the new lower bound on its own and keeps the original Task.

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
