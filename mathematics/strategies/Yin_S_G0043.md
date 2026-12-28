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
| disposition | active |
| priority | Separate the fine-resolution effect at fixed input from predictions uniform on shrinking sequences and seek an incompatible lower bound for posterior error. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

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
