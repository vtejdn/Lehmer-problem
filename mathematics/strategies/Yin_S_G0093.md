---
author: Yin
---

# Elementary symmetric sums with the central exponent removed

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after a uniform gap for the complete symmetric sums. Resume on control of individual factors on the same branches. The simultaneous completion and metric tests retain the unrestricted objective. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with control of the same shrinking factor on many distinct branches, or an arithmetic way to isolate that factor. |

<a id="mechanism"></a>
## A perturbation spread across many coefficients

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed this test under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I asked for a construction in the opposite direction after comparing the eligible strategies again.
The [two point product](../claims/Yin_C_G1024_v6.md#statement) closes the tested trinomial family.
The earlier [Gaussian binomial comparison](../ledger/Yin_L_G0457_v3.md) has a bounded number of terms after a cyclotomic multiplication.
Here the length of the correction can grow.

Take the elementary symmetric polynomial of degree \(k\) in \(1,X,\ldots,X^{2n}\) after omitting \(X^n\), and remove its initial monomial.
The input is integral without an additional arithmetic choice.
The omitted exponent changes many coefficients simultaneously.
Look for a positive logarithmic mass on shrinking neighborhoods of roots of unity after summing over the distinct branches.
A proof for the complete polynomial must also cover the regimes where one of the parameters \(k,n-k\) stays bounded.
Curtail that test on a uniform gap.
To pursue individual factors require information about which branches occur on the same orbit, or a mechanism isolating a factor of small positive total measure.

<a id="complete"></a>
## The complete sums are separated from zero

On 1 January 2027 UTC the [complete polynomial estimate](../claims/Yin_C_G1027_v1.md#statement) ruled out the proposed sequence of full symmetric sums.
The argument uses a [fixed parameter series](../claims/Yin_C_G1027_v1.md#fixed) and counts [disjoint images near roots of unity](../claims/Yin_C_G1027_v1.md#branches) for the growing parameters.
When the two phases are coupled, a third root of unity alone need not work.
The [fifth root calculation](../claims/Yin_C_G1027_v1.md#fifth) with its [finite integer checks](../computations/programs/Yin_J_G0226/readme.md#results) covers the remaining rational slopes.

A shrinking factor would need degree \(d\) with \(d/(n-k+1)\to\infty\).
The mass detected for the whole polynomial could lie in complementary factors.
I pause the construction pending a way to control that allocation and prioritize the independent tests on [integer completion](Yin_S_G0091.md#completion) and [the original integral form](Yin_S_G0092.md#threshold).
