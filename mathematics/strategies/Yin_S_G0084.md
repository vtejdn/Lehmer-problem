---
author: Yin
---

# Nonintegral rows of rational orthogonal matrices and odd skew matrices

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether an odd integral skew matrix with a distinguished coordinate can give a primitive monic reciprocal polynomial with a single exterior root tending to one. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test control of the spatial block after integral changes of basis or stabilization with zero-measure factors. |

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
