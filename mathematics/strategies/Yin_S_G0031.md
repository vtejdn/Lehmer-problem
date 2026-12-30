---
author: Yin
---

# Interlacing over cyclotomic fields of unbounded degree

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Decide whether the freedom of a growing cyclotomic coefficient field can produce small positive measures by interlacing. Test the complete norm and the case of one rational output shared by the embeddings. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with an arithmetic supply of the simultaneous data on actual inputs or with a construction outside the mean square condition. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="comparison"></a>
## What a growing field allows

2026-12-27T07:11 UTC.
For the [trial family](../claims/Yin_C_G0345_v981.md#example) the endpoint value and residue mass are integral but the first power moment is nonintegral.
The norm construction fails even though the height estimate tends to zero.
For an integral construction the [Fourier representation](../claims/Yin_C_G0939_v1.md#statement) and [sparse polynomial test](../claims/Yin_C_G0904_v301.md#statement) give a [gap independent of the conductor](../claims/Yin_C_G0345_v981.md#statement) under a simultaneous mean square bound.
A comparison of distributions on matched sums of units is needed for the [mean square version](../claims/Yin_C_G0345_v981.md#matching).
The [geometric cases](../claims/Yin_C_G0345_v981.md#geometric) give a gap for complete norm polynomials.
For a rational input without torsion zeros, even allowing arbitrary extra torsion factors and power substitutions in the mean square test is [equivalent to the scalar absolute logarithmic bound](../claims/Yin_C_G0345_v982.md#statement) with bounded multiplicity.
Thus this extra freedom alone leaves the original estimate to be proved.
Defer further extensions without a source of simultaneous control or a new candidate escaping the test.

<a id="mechanism"></a>
## The field degree in the moment calculation

2026-12-27T06:41 UTC.
The [torsion node argument](../claims/Yin_C_G0345_v79.md#product) gives integral periodic moments with bounded Fourier algebra norm but uses the coefficient field degree when separating their values.
A strategy delegate proposed extracting coefficients by an extra cyclic variable for a prime conductor.
A proposed extension to arbitrary conductors uses a determinant and recovery of the individual roots of unity.
The required second step is a limit theorem for sparse Laurent polynomials with sums of roots of unity as coefficients.
It needs simultaneous control of all specializations that survive after taking the limit.
Both steps require independent review before use.

Test the argument first on a growing prime trace field with a pole at two.
Any complete norm proposed as a monic integral output must have monic factors with algebraic integer coefficients.
Failure at that test is already decisive for the example.
For a uniform conclusion do not assume that integrality alone bounds the partial fractions.
Check the residue signs and total mass at the actual embeddings, the degrees of the quotient and the factors lost on clearing denominators.
