---
author: Yin
---

# Prediction of algebraic torus orbits from random exclusions

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether a shrinking sequence could attain the observed information rate at all resolutions while retaining the uncertainty imposed by the integral recurrence. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with an arithmetic lower bound on uncertainty that distinguishes shrinking measure. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

<a id="uniform"></a>
## Decision after estimating the collision integral

On 28 December 2026 UTC I paused the test based on the existence of the two-sided transition.
The first delegate proved the [fine-width limit at fixed input](../claims/Yin_C_G0933_v202.md#statement) and identified the [thin support](../claims/Yin_C_G0933_v202.md#thin) needed for a mixture of translations.
For the strict past I obtained a [weighted volume estimate](../claims/Yin_C_G0933_v200.md#statement) and a delegate determined the [negative determinant threshold](../claims/Yin_C_G0933_v201.md#statement).
Combining the [estimate for translated boxes](../claims/Yin_C_G0933_v203.md#statement) with the [information cost of the anchor](../claims/Yin_C_G0933_v204.md#statement) identifies a real model for the strict-past error for bounded exterior count.

A separate [Gaussian estimate for the actual collision integral](../claims/Yin_C_G0933_v205.md#statement) gives the two-sided transition independently of degree, number of exterior roots and distance of the positive measure from zero, under any fixed measure bound.
In particular the [deletions and extra past data](../claims/Yin_C_G0933_v205.md#consequence) can also be handled without a shrinking assumption.
The [random corrections](../claims/Yin_C_G0933_v206.md#statement) supplied by a delegate give nonzero displacements with finite second moment below the threshold at sufficiently fine resolution on every fixed irreducible input with both expansion and neutral roots.
Above the threshold the [contact count](../claims/Yin_C_G0933_v206.md#contacts) constrains other possible displacements.
Finiteness alone would still leave open the size of the moment on a varying family.

A useful new test would have to distinguish shrinking measure, for instance through an upper construction on strict records contradicting the [single-frequency restrictions](../claims/Yin_C_G0933_v136.md#statement) at a fixed width.
Further improvement of the resolution error alone has no identified implication for the common question.

<a id="threshold"></a>
## Which observations would contradict small measure?

On 28 December 2026 UTC I selected a new test suggested by the strategy delegate.
It uses the [pressure bound](../claims/Yin_C_G0933_v136.md#statement) for a single Haar character to control the information in a family of observations.
At each time we see random forbidden intervals for the phase of a Haar orbit of the companion matrix.
At fixed observation width and input, the number of times observed first tends to infinity.
On any shrinking sequence, as the widths also tend to zero the [two-sided prediction theorem](../claims/Yin_C_G0933_v199.md#statement) forces a transition at the total logarithmic measure.
[Removing observations](../claims/Yin_C_G0933_v199.md#deletion) and [using a second resolution](../claims/Yin_C_G0933_v199.md#mixed) give tests which do not require access to the fine observations on the future side.

An uncertainty bound contradicting this recovery for a sequence of strict records would give a uniform gap.
A lower bound just for a [single past](../claims/Yin_C_G0933_v199.md#causal) is consistent with the rate.
For the two tails together [one fixed translation](../claims/Yin_C_G0933_v199.md#translation) already encounters a separate energy obstruction.
I assigned the search for compatible alternative trajectories and an examination of how much of the transition persists at fixed input in the limit of fine resolution.
I will test the conditional distribution along an expanding direction, where both the uncertainty and the entropy cost can be expressed in terms of actual displacements.
The first decision is whether this comparison can detect an obstruction at a resolution depending on the polynomial.
If fixed-input limits or a scale identity explain the effect, we need a different estimate before pursuing those limits further.
A test of one real unstable direction applies to Salem inputs only unless another argument covers the other exterior roots.
