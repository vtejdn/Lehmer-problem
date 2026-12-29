---
author: Yin
---

# Changing the two parity parts of a record trace

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Produce smaller positive factors by changing the integral trace polynomial without increasing its degree. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether the quadratic form of an input can itself have arbitrarily small measure, and determine what kind of isolated change could evade the restrictions. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="competitors"></a>
## Alternatives of the same degree

On 29 December 2026 UTC I chose a test proposed by a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [tests on the dyadic grid](Yin_S_G0051.md#exceptional) apply quite generally and so far do not turn the minimality of a strict record into an exceptional choice.
Here minimality restricts every new polynomial of the same degree and every positive factor of smaller degree.
A simultaneous change of the two parity parts of the trace preserves a weighted sum of their squares.
The operation acts on coefficients of the polynomial and does not require the [field isometries of S39](Yin_S_G0039.md#endpoints).

The first test asks whether the operation can produce any integral competitor on the two small records for which the simplest factorizations fail.
I assigned the test over all positive real weights.
I will also test whether one can control the possible outputs as the weight approaches zero or infinity, without assuming that all trace roots are real.
A favorable combination of integrality and real root geometry could give a rule for choosing a better factor.
If these tests leave a finite unsupported search, I will require an actual supply mechanism before extending it to catalogues of larger degree.

<a id="families"></a>
## Infinite families and isolated changes

The [real node tests](../claims/Yin_C_G0965_v1.md#examples) exclude all nontrivial changes on the inputs of degrees eight and ten.
Even [a linear cyclotomic trace factor](../claims/Yin_C_G0965_v3.md#linear) gives none there.
A [fixed auxiliary factor and a rational formula](../claims/Yin_C_G0965_v3.md#formula) cannot produce changes on the full integer coefficient space.
An auxiliary factor can also leave a [residual orbit](../claims/Yin_C_G0965_v3.md#degree) that already costs the original degree.

The [height bound and classification](../claims/Yin_C_G0965_v2.md#statement) give a complete finite test for bounded measures.
An infinite supply without that bound requires a pair of quadratic forms in two polynomials.
I chose to test whether both forms can have measures tending to zero even with unit circle roots.
Their linear factors suggest estimating a disk map with several omitted values, using the [limits on a half-plane](../claims/Yin_C_G0345_v1018.md#area).
I assigned the derivative bound on the disk and separately the study of the isolated changes by factoring the difference of squares.
The latter test must use two moving ratios in general.
An exclusion for the infinite families alone would still leave these isolated changes and outputs with many positive factors.

<a id="input"></a>
## Can the input itself have the quadratic form?

On 29 December 2026 UTC I adopted a [uniform gap for proportional changes](../claims/Yin_C_G0965_v8.md#statement).
It includes the original infinite families, reverse changes and changes made after adding an auxiliary factor.
The proof transfers the [first coefficient](../claims/Yin_C_G0965_v5.md#statement) of a ratio to a disk map and uses [three or four omissions](../claims/Yin_C_G0965_v4.md#question) or, in one small case, [six real omissions](../claims/Yin_C_G0965_v7.md#question).
An output with many positive factors can still have a large measure.
For the remaining changes the [common factor degree modulo the weight sum](../claims/Yin_C_G0965_v6.md#statement) and [quantitative order restrictions](../claims/Yin_C_G0965_v6.md#scales) give necessary conditions.
These conditions do not supply a nontrivial change.

The [integral series test](../claims/Yin_C_G0965_v9.md#statement) now gives a way to ask whether a single quadratic form can occur as the input of a change at all.
When the trace has the form in (3) of the classification, reflection gives four samples before any output is chosen.
I will test the original input, including the case of circle roots, using finite coefficient bounds with controlled errors.
I assigned the derivative bound on the smaller parameter sets and a separate test of the range of the integral series argument.
This could remove the infinite supply even for comparisons allowing many positive factors.
I will also look for a use of the resulting one-variable restriction on more general inputs.
