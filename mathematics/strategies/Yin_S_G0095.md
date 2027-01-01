---
author: Yin
---

# Integral radical expansions and removal of the extra poles by differentiation

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Prescribe a monomial modulo a growing power of the original polynomial and integral expansions of a radical at both ends. Test whether a rational differential expression with small height retains the original orbit after removal of all extra poles. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test simultaneous integrality and small signed cost in passing from the radical to a rational expression with the prescribed double poles. |

<a id="mechanism"></a>
## Separate the algebraic approximation from the rational function needed at the poles

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed a construction under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I chose this direction after comparing the eligible strategies again.
The [two real lifts](../claims/Yin_C_G1025_v6.md#statement) have no general transfer of signed cost at a prescribed monomial.
The [earlier degree and weight comparison](../claims/Yin_C_G0933_v213.md#statement) with denominator \(P^n\) allowed a nonzero resultant without prescribing the entire residue.
The [single prime test](Yin_S_G0094.md#mechanism) requires a simultaneous correction at every reduced root.

For a shrinking record \(P\), seek a reciprocal integer polynomial \(A\) congruent to a monomial modulo \(P^n\) with \(n\) a growing power of two.
Use the [integral root test](../claims/Yin_C_G0858_v4.md#root-test) and the [circle kernels](../claims/Yin_C_G1025_v6.md#peaks) to make the expansions at zero and infinity integral and the signed circle cost of \(A^{1/n}/P\) small.
The integral series at the two ends need not give a single rational function.
Each branch point of the radical is a potential extra pole in a differential expression.

For \(Z=X^{-m}A/P^n\) with a suitable integer \(m\), put \(\theta=X\,d/dX\).
Test the integral polynomial coefficients \(B,C\) in
\[
             \frac{B\theta^2 Z+C\theta Z}{nZ}.
\]
The goal is a single choice of \(A,B,C\) removing the extra poles, retaining the original orbit with order two, and bounding the joint height with denominator \(P^2\).
A bounded cost would contradict the [whole pole estimate](../claims/Yin_C_G0904_v309.md#orders).
First check the construction at all places, the precise cancellation equation and the degree at which it admits nonzero solutions.
Curtail simple degree counting if favorable dimensions are compatible with large signed cost.
In that case a new test must use the residue constraints or a simultaneous choice of the three polynomials.
