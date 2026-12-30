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
| disposition | paused |
| priority | Resume with control of the growth degree across fields or a construction forcing enough independent outputs outside the restricted towers. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

<a id="classes"></a>
## Which families can the count exclude?

On 28 December 2026 UTC I paused this route in full.
The [conditional expectation estimate](../claims/Yin_C_G0345_v1020.md#statement) removes the restriction on the number of exterior roots and retains the saving in the common modulus for a squarefree family.
For the unrestricted count a [recent preprint](../audits/literature/Rin26/readme.md#count) states a stronger order.
The [reverse prediction bound](../claims/Yin_C_G0345_v1021.md#statement) removes the logarithmic loss in the degree under a house restriction.
At modulus two the [cyclotomic examples](../claims/Yin_C_G0345_v1021.md#obstruction) attain that order.
With no restriction on the splitting field the [weighted count by factors](../claims/Yin_C_G0345_v1022.md#packing) also permits repeated factors in its measure range.

The [product construction](../claims/Yin_C_G0345_v1022.md#cost) from a single input produces many choices only at the cost of the available multiplicity budget.
Even a [tower with arbitrary radical adjunctions](../claims/Yin_C_G0345_v1023.md#field-count) starting from all roots of one polynomial cannot supply logarithmic count of order the square root of the degree cutoff for products with only nonzero nontorsion roots, at bounded measure and cutoffs at least the starting degree.
For each fixed base there is an [exact growth degree](../claims/Yin_C_G0345_v1023.md#fixed).
Its uniform boundedness over all bases remains open.
Resume with a way of limiting this exponent independently of the field or of producing sufficiently many independent outputs outside the restricted extensions at controlled cost.
The [one-circle test](Yin_S_G0047.md#circle) addresses an individual survivor.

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
