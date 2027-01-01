---
author: Yin
---

# Integral quadratic forms with prescribed change on the original orbit

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after obtaining the exact minimum at fixed weights and the infimum under integral approximation with neutral roots. A bound on the same integral form along varying records is open. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume on simultaneous arithmetic control of expansion and determinant along varying records or a mechanism forcing the exterior coefficient cost to be small. |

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

<a id="infimum"></a>
## Optimizing before the integral choice

On 1 January 2027 UTC I adopted the [exact exterior minimum](../claims/Yin_C_G1026_v2.md#statement) at the number of observations in (1) there.
For prescribed weights at the neutral roots the minimizing real form is unique.
When neutral roots are present, sending their weights to infinity gives the same infimum as for integral forms under the stated arithmetic hypotheses.
The infimum is then unattained.
With no neutral roots the estimate in (4) gives an absolute positive lower bound for the real expansion under those hypotheses.

The determinant limit applies to a fixed polynomial.
The [restriction on the fraction of exterior roots](../claims/Yin_C_G1026_v2.md#energy) requires the full power degrees along the varying sequence.
The [remaining constants in the approximation](../claims/Yin_C_G1026_v2.md#limits) prevent using the fixed polynomial limit as a simultaneous upper estimate.
I pause this strategy including these optimization tests.
Reconsider it for a bound on the same integral form along varying records or a new reason that the exterior coefficient cost must be small.
