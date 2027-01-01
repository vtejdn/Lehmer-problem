---
author: Yin
---

# Coupled equations involving every ratio of two coordinates

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | The simultaneous construction is excluded for the stated rational factors. A bound for one coordinate with unrestricted partners remains open. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reopen for a family escaping the common annulus or the harmonic bounds, or a mechanism controlling a single projected coordinate. |

<a id="mechanism"></a>
## A construction with a growing number of coordinates

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed this test after a comparison of counterexample constructions under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The comparison through S100 found no untested proposed root.
I selected this construction alongside [the cubic phase](Yin_S_G0101.md#mechanism) and [the integral interpolation question](Yin_S_G0100.md#integral).
The [cyclotomic product test](Yin_S_G0098.md#mechanism) is paused on a different specification of two coordinates.
Here the factors are noncyclotomic and each coordinate occurs in the equation for every other coordinate.

For positive integers \(s_1,\ldots,s_g\) with \(\sum_\ell 1/s_\ell\le1\), put
\[
  B_s(T)=T^3-100s^2T^2+22sT-1,\qquad
  B_s^*(T)=T^3 B_s(1/T),\qquad
  R(T)=T^{1-g}\prod_{\ell=1}^g B_{s_\ell}(T)/B_{s_\ell}^*(T).
\]
For distinct nonzero algebraic coordinates with all ratios in the domain of the rational function, consider
\[
                      z_i^L=\epsilon\prod_{j=1}^n R(z_i/z_j),
             \qquad L\ge1,\qquad \epsilon\in\{1,-1\}.
\]
Test whether all coordinates can have arbitrarily small total measures with some coordinate nontorsion.
This includes the possibility of using any subset of an original conjugate orbit.
One small coordinate with arbitrary auxiliary coordinates is a separate question.

I asked the delegate to check the comparison on a common annulus and the effect of the equations on the middle coefficients of the polynomial formed from the coordinates.
If a positive lower bound holds, keep the exact condition on the annulus and determine whether any family approaching its boundary warrants a new test.

<a id="maximum"></a>
## A uniform obstruction for the specified equations

The [maximum over all coordinates](../claims/Yin_C_G1037_v1.md#statement) has a uniform positive lower bound as soon as one coordinate is nontorsion.
For growing tuples the common annulus first [fixes the winding and product](../claims/Yin_C_G1037_v1.md#winding).
The signed harmonic bounds then control both [ends](../claims/Yin_C_G1037_v1.md#moments) and the [middle](../claims/Yin_C_G1037_v1.md#middle) of the coefficient list.
The [character calculation](../claims/Yin_C_G1037_v1.md#frequency) also excludes a shrinking solution at bounded tuple size.
This excludes the proposed simultaneous construction, including a list of distinct conjugates of a single number.

I pause this route.
Increasing the number of factors while retaining the specified bounds cannot evade the argument.
A projected coordinate with unrestricted partners remains a separate problem.
I found no mechanism here relating those other coordinates to the measure of the selected one.
