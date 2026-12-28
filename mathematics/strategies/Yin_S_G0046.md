---
author: Yin
---

# How many integer polynomials can have bounded Mahler measure?

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Compare a uniform count across all exterior configurations with families that could be forced by a single polynomial of small positive logarithmic measure. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Bound the information in the whole coefficient sequence without restricting the number of exterior roots, then test whether a small measure forces too many distinct outputs. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="prediction"></a>
## Can the cost of predicting the exterior roots be shared across the coefficients?

On 28 December 2026 UTC I selected this approach under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The earlier [congruence count](../claims/Yin_C_G0345_v706.md#statement) for monic squarefree polynomials of degree \(d\) at fixed multiplicative measure bound \(T\) gives subexponential growth for \(o(\sqrt{d/\log(2d)})\) exterior roots.
Its [prediction window](../claims/Yin_C_G0345_v706.md#filter) grows quadratically with that number.
The [discriminant estimate](../claims/Yin_C_G0345_v704.md#energy) for the reflected powers still costs only \(O_T(d\log(2d))\) for any exterior count.
The question is whether conditioning successively on the known coefficients can retain that cost when one removes the reflection.
I will test the conditional expectations of the exterior Blaschke product and of the power sum series multiplied by that product.
The aim is an upper bound of order \(\sqrt{d\log(2d)}\) for the logarithm of the number of polynomials, with a saving in any common coefficient modulus.

The decisive issue for the gap is whether one small input entails a family large enough to conflict with a count at comparable cost.
I assigned separate tests of that implication, of the logarithmic loss in the count and of the range of existing estimates.
Both degree and measure have to be charged on the constructed family, with coincidences removed.
A small count by itself is consistent with occasional new records.
If the mechanism only limits the abundance of small measures, retain that conclusion and reconsider the allocation.
