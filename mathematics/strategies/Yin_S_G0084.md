---
author: Yin
---

# Nonintegral rows of rational orthogonal matrices and odd skew matrices

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether an odd integral skew matrix with a distinguished coordinate can give a primitive monic reciprocal polynomial with a single exterior root tending to one. Defer to the critical value construction pending new control of integral gluing or of the two entry maxima. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reconsider an effective bound on the spatial entries under integral gluing or a construction with both entry maxima unbounded. |

<a id="mechanism"></a>
## An index bound on the number of exceptional coordinates

On 31 December 2026 UTC I chose a strategy delegate's proposal under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Let \(A\) be a skew integral matrix of size \(n+1\) whose off-diagonal entries are odd, and \(D=\operatorname{diag}(-1,I_n)\).
In \(2^{-n}\det((z+1)D+(z-1)A)\), row subtraction gives integrality before the spectrum is known and evaluation at one limits the content.
The proposed test compares the integral coordinate chains of a rational orthogonal matrix with its nonintegral rows.
It needs a bound on the number of such rows using the intersection index, including when a low rank change affects many rows.

I use the [comparison with a signed permutation](../claims/Yin_C_G0960_v1.md#statement) as an input.
The [earlier construction](../claims/Yin_C_G0959_v1.md#construction) assumes an integral positive block and an integral border congruence with determinant one.
The [path estimate](../claims/Yin_C_G0960_v1.md#pencil) there retains a logarithmic dependence on the determinant.
Here division by a power of two only occurs after taking the determinant and the proposed row estimate is uniform over the index for a bounded border.
I retain the [earlier route](Yin_S_G0041.md#tests) at its recorded pause.
The question for this new test is whether the leading coefficient can stay at the required value when the border grows and the interior signs are arbitrary.

<a id="bounds"></a>
## Restrictions from the two parts of the matrix

The [row count](../claims/Yin_C_G1020_v1.md#rows) has leading constant two in terms of the lattice index.
This gives a [bound in terms of the border](../claims/Yin_C_G1020_v1.md#statement), including the contributions of the [signed coordinate chains](../claims/Yin_C_G1020_v1.md#chains).
The [regular tournament calculation](../claims/Yin_C_G1020_v1.md#regular) gives a unique exterior root tending to one while the leading coefficient grows and the content stays bounded.

I tested the other extreme by allowing the border to grow arbitrarily with all the interior entries bounded.
The [reflection argument](../claims/Yin_C_G1020_v2.md#index) reduces the index at a cost controlled by a single diagonal discrepancy.
A [potential taking finitely many values](../claims/Yin_C_G1020_v2.md#levels) then bounds the [signed sum over long paths](../claims/Yin_C_G1020_v2.md#path).
The [resulting lower bound](../claims/Yin_C_G1020_v2.md#statement) excludes the proposed test with a tournament interior and arbitrary odd border.
Any shrinking family of primitive outputs with positive leading coefficient must have both entry maxima tending to infinity.

I requested a separate test of the freedom to choose coordinates or stabilize an integral Lorentz isometry while retaining the spectrum and controlling the interior.
The [unramified realization theorem](../audits/literature/GM02/Yin_U001.md#unimodular-realization) concerns an even lattice of the stated signature.
It does not itself control the coordinates of a skew matrix for this construction.

<a id="stabilization"></a>
## What can be changed without moving the exterior root

I checked the freedom to append a negative signed cycle as an orthogonal direct summand.
With the interior entries bounded, the [shortening argument](../claims/Yin_C_G1020_v3.md#statement) bounds its length in terms of the rank of the original summand for bounded exterior root.
The same calculation gives necessary angular and real value estimates.
It includes examples for which prescribing the extra cyclotomic factors forces the interior bound to grow.
There is no analogous shortening conclusion here for an arbitrary integral extension of the form.

A [multiple with bounded term count](../claims/Yin_C_G1020_v4.md#statement) already forces the two spectral estimates on the Salem factor after removal of all cyclotomic factors.
The proposed test of deleting cyclotomic orbits from a Chebyshev grid fails by the [order and maximum estimates](../claims/Yin_C_G1020_v5.md#applications).
The same estimates give bounded term multiples for the stated trace constructions with bounded parameter and the required compact root count.
Passing these spectral tests alone gives no bounded spatial entries.

I pause this strategy on 1 January 2027 UTC.
The unrestricted representation and the simultaneous control of the two entry maxima remain open.
Reconsider it on an integral change of basis or gluing with an effective bound on the interior independent of dimension, or on an explicit sequence with both entry maxima unbounded and a mechanism controlling the leading coefficient and all expanding roots.
I transferred the construction effort to [the critical value test](Yin_S_G0086.md#mechanism).
