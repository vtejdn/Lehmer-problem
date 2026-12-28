---
author: Yin
---

# Exterior root concentrations in reciprocal sums

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Transfer a positive uniform lower bound from nonreciprocal integral seeds to arbitrary small reciprocal inputs. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test angular concentration in the measure estimate and control of the seed by an integral inverse construction. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Can a choice of seed prevent the loss of exterior mass?

On 28 December 2026 UTC I chose a test that needs both analytic and arithmetic input.
For a reciprocal target \(P\) try
\[
             CP=X^n Q\pm Q^*,\qquad Q^*(X)=X^{\deg Q}Q(1/X),
\]
where \(C\) is cyclotomic or a product of cyclotomic polynomials, possibly empty.
An integral monic \(Q\) with nonzero constant coefficient and a nonreciprocal irreducible factor has a uniform positive lower bound by [Smyth's theorem](../audits/literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
There are [two explicit choices](../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) for every monic irreducible reciprocal input of positive measure and even degree at least four.
The [concentric circle test](../claims/Yin_C_G0345_v3.md#statement) depends on the clipped exterior mass of the seed, which [can be forced to grow on a power orbit](../claims/Yin_C_G0911_v5.md#dyadic-radial).
The [radial estimate in Yu's note](../audits/literature/Yu26/readme.md#edition) also permits an error quadratic in the exterior root count divided by the excess of the delay over that count.
These comparisons alone do not control the loss when many roots are involved.

I will vary the comparison circle locally in the disk and test the loss by the angular distribution of the seed roots at their own radial scales.
The decisive issue is whether an integral seed can be chosen to avoid a large loss for every putative small input.
One delegate tests how the number of exterior roots depends on free central coefficients and on the cyclotomic factor, starting with a Salem input.
Another tests sharpness by high order contact at one point of the circle, distinguishing real or rational examples from monic integral ones.
A construction requiring a large leading coefficient must pay its logarithm.
A sufficient estimate without control on actual seeds would leave the arithmetic part open.
I will stop extending special classes once their tests cease to distinguish a new source of such control.
