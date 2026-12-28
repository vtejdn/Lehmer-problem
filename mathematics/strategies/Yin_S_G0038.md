---
author: Yin
---

# Conditional logarithms and widths of faces of the Newton polytope

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test small positive integral measures through conditional integrals, retaining the requirement of a return to one variable. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test how several short edges can share the same small total measure, and whether an actual one-variable input can force the conditional comparison without assuming a smaller target. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Relative width and the one-variable question

On 28 December 2026 UTC I separated this mechanism from the [comparison in S1](Yin_S_G0001.md#adaptive-allocation) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The initial construction would confine the cost of a polynomial to rare excursions of a trace.
The [sharp trace test](../claims/Yin_C_G0954_v1.md#trace) blocks that attempt with two independent directions.
The [conditional comparison](../claims/Yin_C_G0954_v1.md#comparison) tests all the coefficients at once on a family of roots, retaining the product over those roots before averaging over the parameters.
It permits a [choice of radii](../claims/Yin_C_G0954_v1.md#radii) that controls the combined density without assuming separation.

For irreducible integral polynomials of support dimension at least two the [relative width theorem](../claims/Yin_C_G0954_v1.md#face) forces every proper face to have vanishing relative width along a shrinking sequence.
The [zonotope requirement](../claims/Yin_C_G0901_v78.md#zonotope) still permits polygons with many short edges.
A one-dimensional support has no proper face of positive width.
Even a uniform gap for irreducibles of higher support dimension would need a further implication for this part of the contract.

<a id="tests"></a>
## Tests that determine the next allocation

For a construction, seek integral polynomials on many short directions with a positive upper estimate tending to zero.
Test simultaneous losses in several directions before selecting a family.
A pointwise lower bound for each of many conditional means cannot be added unless the same integral pays their sum.
A viable example needs a bound on the entire logarithmic integral and a [specialization](../claims/Yin_C_G0954_v1.md#transfer) retaining both positivity and smallness.
For a factor selected after specialization, a lower bound for the product alone is insufficient.

For a proof, try to construct the coprime pair in (7) of the conditional comparison from a shrinking record, with bounded ratio of widths, small reference measure and small integrated positive part.
Taking two ordinary one-variable polynomials of small measure encounters the stronger [logarithmic quotient test](../claims/Yin_C_G0147_v198.md#gap).

<a id="returns"></a>
## What survives specialization

On 28 December 2026 UTC I curtailed the construction based only on independent phases.
A [second moment below two](../claims/Yin_C_G0954_v2.md#vertices) in the balanced comparison preserves the projected vertices at every nonzero specialization.
Extracting a factor with a relatively wide face then requires a [vanishing fraction of the width](../claims/Yin_C_G0954_v2.md#face) even after discarding all generic factors that do not contribute.
The [partial degree test](../claims/Yin_C_G0954_v2.md#degree) gives a separate obstruction at a specified rate using logarithmic averages alone.
A return through this construction needs an arithmetic constraint on the actual arguments or an explanation of how to select the factor after that loss.

There is a direct [one-variable application](../claims/Yin_C_G0954_v3.md#statement).
On a hypothetical shrinking sequence with increasing term count, the dimension left by short relations is little-oh of the logarithm of that count when the transfer error also tends to zero.
[Local determination](../claims/Yin_C_G0954_v3.md#local) applies in every interval of the stated size when at least two dimensions remain.
The [rank-one case](../claims/Yin_C_G0954_v3.md#limits) includes dense supports, so further reductions of the dimension alone cannot decide the problem.
I retain the comparison of simultaneous losses, testing whether a bound using one directional width can avoid dependence on all the other partial degrees.
