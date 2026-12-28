---
author: Yin
---

# Bordered integral pencils with a prescribed negative index

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Construct integral pencils with a guaranteed exterior spectrum and arbitrarily small total expansion, or prove an obstruction for a class covering all possible small positive measures. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test how the determinant, rational comparison and negative directions constrain very small positive measure. Extend the realization test beyond a single exterior root. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Certifying positive measure

On 28 December 2026 UTC I chose a construction proposed by a strategy delegate for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common question](../tasks/Yin_T_G0002_v1.md#contract).
The [two positive forms](Yin_S_G0040.md#mechanism) give an upper estimate but still require an exterior eigenvalue.
Here an [integral border](../claims/Yin_C_G0959_v1.md#construction) with \(u^\top\operatorname{adj}(B)u=k\det B+1\), \(k\ge1\), produces exactly one real exterior root.
The symmetric part of \(B\) must be positive definite.
The [weighted pole test](../claims/Yin_C_G0959_v1.md#poles) determines the exterior root.
It suffices for a counterexample to achieve \(\ell=o(d)\) with \(d=\det B\) and \(\ell\) the energy of the sum of the two adjugate images.

The [realization theorem](../claims/Yin_C_G0959_v3.md#statement) shows that the infimum of \(\ell/d\) for any Salem number \(\lambda\) is exactly \(\lambda+\lambda^{-1}-2\).
One can fix the negative entry at \(-1\) and, for each input, even fix the positive form after adding the stated cyclotomic factors.
Thus the [existence of such a sequence](../claims/Yin_C_G0959_v3.md#limits) is equivalent to accumulation of Salem numbers at one.
The argument starts with the number and does not provide that sequence.

<a id="tests"></a>
## Which restrictions can address this question?

The [tridiagonal case](../claims/Yin_C_G0959_v1.md#path) and [all matching perturbations](../claims/Yin_C_G0959_v2.md#statement) of the standard path have a uniform gap.
For arbitrary skew part on the path, the [lattice index comparison](../claims/Yin_C_G0960_v1.md#pencil) requires \(\log d\gg m(P)^{-1/2}\) in any shrinking family.
I assign a test of whether congruences and the support of the skew part can overcome this growth even with unbounded coefficients and shared endpoints.
Retain a path restriction only if it tests a determinant mechanism that can extend beyond the matching case.
In parallel, compare the cost of clearing the rational orthogonal polynomial with the [denominator question for two forms](Yin_S_G0040.md#fixed-spectra).
The aim is an obstruction independent of the path lattice, or a way to make the large denominator compatible with the pole test.

<a id="several"></a>
## Beyond one exterior root

For the unrestricted problem I assign the realization question at the least possible negative index for a given reciprocal polynomial.
Independently I will test whether a small number of matrix powers applied to the negative basis vectors can yield an upper estimate whose infimum is the full logarithmic measure.
The real and complex expanding pairs must be treated together, and the number of such pairs can grow.
The test must also specify how to exclude outputs of zero measure and what is lost if extra copies of the input are required.
An obstruction specific to a single exterior root cannot close the unrestricted contract.
