---
author: Yin
---

# Lowering the degree by rational transformations of the trace coefficients

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer the affine transformation test at the quadratic threshold. Resume with a mechanism forcing a positive integral competitor, while testing simultaneous arithmetic choices on the original input. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reopen for a new operation with simultaneous integrality and positive measure, or a forcing principle for such a factor. |

<a id="mechanism"></a>
## Integrality at one input

On 1 January 2027 UTC I selected a proposal from a strategy delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
After the comparison of the available routes, the question about critical values and the count in one order both retained an uncontrolled arithmetic cost.
I also test an operation that starts from the coefficients of the [strict record](../claims/Yin_C_G0933_v35.md#records) itself.

Let its degree be \(2g\).
Write it as \(X^g S(X+X^{-1})\) with \(S\) monic integral.
Seek a monic polynomial of degree less than \(2g\) with coefficients given by rational polynomials in the coefficients of \(S\).
Require the output to have roots in the closed unit disk whenever the input traces range independently over \([-2,2]\).
At the actual record one needs integral coefficients and positive measure.
For an affine rule the [maximum principle for the inverse roots](../claims/Yin_C_G0904_v28.md#contraction) suggests a bound on total output measure by total input measure.
These conditions together would contradict strict minimality.

The [degree obstruction for integral coefficient rules](../claims/Yin_C_G0904_v30.md#statement) motivates the use of common denominators.
[Integer-valued separation](../claims/Yin_C_G1010_v2.md#statement) with unrestricted complexity can encode a prescribed value.
Here the denominator, the degree of the output and preservation on the entire interval constrain the available transformation before specialization.
An input may be used to select a rule but cannot excuse failure of the preservation condition.
The normalized trace derivative is an [existing comparison](../claims/Yin_C_G0904_v28.md#statement), with its own divisibility conditions.

The first test uses the Newton sums at all orders and the grid of rational coefficients with the prescribed denominator.
For affine rules each term of an output coefficient is elementary symmetric in the traces.
I will compare the largest number of distinct input coordinates per output index with the value when every trace is the same.
A useful estimate must allow the normalized derivative at denominator \(g\) and must confront the possibility of constant or zero measure outputs even after successful integrality.

<a id="threshold"></a>
## The first possible denominator

On 1 January 2027 UTC a strategy delegate obtained [the Newton sum comparison](../claims/Yin_C_G0904_v347.md#statement) for rational polynomial rules, with no bound on the coefficient degrees, assuming one integral specialization and the stated common denominator bound.
It excludes a smaller output degree for a nonconstant rule in that range.
At equal degrees the rule takes fixed signed powers.

For affine rules and output degree at most \(2g-2\), my [diagonal and disjoint coordinate calculations](../claims/Yin_C_G0904_v348.md#statement) raise the necessary denominator to \(g\) for large \(g\), even without an integral specialization.
The [full classification through this denominator](../claims/Yin_C_G0904_v349.md#statement) leaves the normalized derivative up to a change of sign, or a polynomial in a power of the argument using only the mean of the traces and a fixed integral factor.
No such rule at a strict record of small positive measure supplies a positive monic integral factor, even as a factor of a nonintegral output.
This settles only the indicated range.

I now test the first larger denominators.
The degree ratio and shifted moments still constrain the leading terms when the denominator is bounded by a fixed multiple of \(g\).
The diagonal divisor argument uses a coefficient of modulus one and may fail below this modulus.
The next comparison should decide if higher trace coordinates can genuinely survive there and whether simultaneous integrality and positivity can hold for a small input.
Stop this test on a rigidity statement leaving only the known operations or a precise obstruction to the attempted extension, unless a new operation with a different arithmetic test emerges.

<a id="quadratic-threshold"></a>
## Up to the second binomial coefficient

For sufficiently large \(g\) the [new classification](../claims/Yin_C_G0904_v350.md#statement) covers every common denominator strictly below \(\binom g2\).
Within the stated degrees only the mean and the signed normalized first derivative survive for a general affine rule.
The reciprocal extension permits an additional fixed endpoint factor.
Neither operation can produce a monic integral factor of positive measure on the indicated shrinking records.
The [normalized second derivative](../claims/Yin_C_G0904_v350.md#sharp) attains the threshold, but the positive specialization there gives no shrinking input.

On 1 January 2027 UTC I paused the test at this rigidity statement.
Classifying further denominators alone would still leave the forcing question.
I selected the tests of simultaneous arithmetic choices in [S91](Yin_S_G0091.md#mechanism) and [S92](Yin_S_G0092.md#mechanism).
