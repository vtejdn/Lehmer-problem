---
author: Yin
---

# Integral interpolation before taking a field trace

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Determine whether one can combine small values at all conjugates of shrinking records to obtain an integral recurrence with the short periodic return required for a contradiction. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether a single integral interpolation of small units permits distinct choices on different Galois orbits of the supported permutations. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Assignments at the conjugates

2026-12-26T20:58 UTC.
The [periodic consequence of the pressure theorem](../claims/Yin_C_G0933_v136.md#scope) excludes a sufficiently short return at the stated scales on any sequence of monic inputs with positive measure tending to zero.
Consider [strict records](../claims/Yin_C_G0933_v35.md#records) on a hypothetical such sequence.
Write \(P\) for the minimal polynomial, \(d\) for its degree and \(\mu\) for its total logarithmic Mahler measure.
For each conjugate \(a\) choose a unit \(y_a\).
Try to arrange cancellations in
\[
           \sum_{P(a)=0}\frac{a^j y_a}{P'(a)(a^n-1)}
\]
by changing these choices jointly.
The proposal requires a nonzero periodic point after descent, with the [required energy](../claims/Yin_C_G0933_v116.md#statement) when the period is a sufficiently large prime.
An integral interpolant in a larger field need not yield either property.
Even [taking the ordinary field trace](../claims/Yin_C_G0904_v295.md#periodic) can remove all information about which shift was assigned to which root.

<a id="test"></a>
## Testing the integral condition

The [interpolation criterion](../claims/Yin_C_G0904_v295.md#moments) is equivalent to integrality of all the differences at period \(n\) over the field of the data, before a trace is taken.
This allows arbitrary degrees for the interpolation and algebraic integer coefficients.
It requires more than integrality of one traced recurrence.
The [norm estimate](../claims/Yin_C_G0904_v295.md#norm) limits independent shifts and permutations when only a few roots change under each supported action.
Arbitrarily large common exponents permit [every permutation](../claims/Yin_C_G0904_v295.md#boundary).
The [product test](../claims/Yin_C_G0904_v295.md#products) still imposes a bound on the number of outputs using each inverse pair.

Test dense products at small height by taking two successive multiplicative differences under permutations with disjoint supports.
Each difference retains a single interpolation, since the inverse of an interpolated unit can be taken in the integral quotient when the multiplication determinant is a unit.
The second difference should leave only the moved inputs.
To compare different orbits, test how the discriminant of the field of a block obstructs a partition into different assignments of small height.
One also needs to determine whether torsion multipliers can vary independently in one interpolation.
If these arguments force a single common shift up to scalars and torsion, any further use must address the choices which remain after an integral trace, or find a way to control values outside the tested multiplicative group.
If they leave genuinely different choices, test their energy after descent.
The original question retains all signatures, degrees and multiplicities.
