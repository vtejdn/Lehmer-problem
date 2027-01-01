---
author: Yin
---

# Integral radical expansions and removal of the extra poles by differentiation

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after the ideal and coefficient estimates. The remaining question is the signed cost of an integral differential combination retaining every original double pole. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a construction of small signed cost or a new estimate on that cost for the primitive squarefree case with unrestricted degrees. |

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

<a id="comparison"></a>
## Which cost survives removal of the extra poles?

On 1 January 2027 UTC I retained the [corrected radical construction](../claims/Yin_C_G1029_v5.md#statement).
It gives simultaneous integral expansions and small circle cost of the radical on shrinking records.
The [first version](../claims/Yin_C_G1029_v1.md#statement) remains open because the regular term in one expansion has no uniform bound, as [R3304](../audits/reviews/Yin_R_G3304_v1.md#finding) observed.
The [exact term and its use](../claims/Yin_C_G1029_v5.md#calculation) suffice for the pole and height calculations.
The [contact order comparison](../claims/Yin_C_G1029_v4.md#statement) also restricts how far one can increase the prescribed power at a given differential cost.

With unrestricted degrees of the integral coefficients, the [ideal of possible numerators](../claims/Yin_C_G1029_v2.md#statement) is determined up to a single binomial factor by the content and the remaining repeated factors of the first derivative numerator.
I selected a test prescribing [two different critical multiplicities](../claims/Yin_C_G1029_v3.md#statement) within the same approximation bounds.
A forced cube divisor of large measure rules out the desired output for the second family.
For the first family that numerator is primitive and squarefree, and the ideal calculation returns the problem of finding any small integral output retaining the double poles, up to a bounded change of cost.

The [endpoint and coefficient estimates](../claims/Yin_C_G1029_v6.md#statement) apply at distinct scopes.
For the specified square reduction at the first possible endpoint they force the height itself to grow, even over varying number fields.
At unrestricted degrees the estimates for the two prescribed lifts and the rescaling exclude bounded normalized coefficient norms for the indicated choices.
Large norms alone give no lower estimate for a signed sum of the two terms.
I pause this strategy pending an estimate or a construction for that sum which goes beyond the ideal and coefficient bounds.
The [simple pole route](Yin_S_G0094.md#degree) has a different test involving the same finite and infinite places.
