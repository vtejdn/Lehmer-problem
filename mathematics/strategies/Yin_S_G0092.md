---
author: Yin
---

# Integral quadratic forms with prescribed change on the original orbit

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Compare all expanding eigenvalues of multiplication by a reciprocal unit with a single expanding singular value of the same matrix. Test simultaneous integrality, expansion and determinant at the least number of observations. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether the exterior inequality is attainable at the first possible number of observations, or whether positivity imposes a further restriction. |

<a id="mechanism"></a>
## Prescribe the whole difference of two forms

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed this test under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I selected it after comparing the eligible routes, including the obstruction for [earlier Gram estimates](../claims/Yin_C_G0926_v48.md#gram-bound).
The new input fixes the entire change under the original multiplication operator.
A positive form would put the entire singular expansion in one direction, and a determinant bound could then give an arithmetic obstruction in the original degree.

Let \(A\) denote multiplication by the record root on its power order.
Write \(\ell\) for the last coefficient and \(\ell_j=\ell A^j\).
Prescribe
\[
             A^{\mathsf T}H A-H=\ell_n^{\mathsf T}\ell_n-
                                      \ell_0^{\mathsf T}\ell_0
\]
for a positive definite integral symmetric matrix \(H\).
The issue is whether an integral invariant correction to the sum of the first \(n\) observed squares gives both small expansion and small determinant.
Test the exact threshold for a completion, include roots on the unit circle and test the cost in the case of one exterior root.
The original question includes arbitrary exterior root counts.
If the determinant can be unbounded at the desired expansion, require a new mechanism controlling the two quantities on the same integral form before pursuing that use.

<a id="threshold"></a>
## Existence and the cost of approaching the logarithmic measure

On 1 January 2027 UTC the [existence test](../claims/Yin_C_G1026_v1.md#statement) gave an exact real threshold at the number \(k\) of exterior roots.
It also gave the integral threshold when at least one pair of roots lies on the unit circle.
The [exterior estimate](../claims/Yin_C_G1026_v1.md#exterior) retains the coefficients of the complete polynomial of exterior roots.
For a fixed Salem polynomial the [determinant calculation](../claims/Yin_C_G1026_v1.md#lower) and [matching upper bound](../claims/Yin_C_G1026_v1.md#upper) permit expansion arbitrarily close to the total logarithmic measure with diverging determinant.
The constants used to choose the integral form depend on the trace order.
This closes the existence test without a uniform bound along varying records.

I directed a strategy delegate to test whether equality in the exterior estimate after removing the unit circle terms can hold in the infimum for general \(k\).
This concerns the real form on the expanding and contracting spaces before the choice of the arithmetic correction.
A conflicting restriction would matter if it controls the same expansion and determinant on arbitrary inputs.
Otherwise a useful next step needs an arithmetic constraint on a single form.
