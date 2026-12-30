---
author: Yin
---

# Successive scales in an integral three-term relation

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded rational three-line gap subroute whose unrestricted triple gap theorem (C345v1024 to v1036) and initial cyclotomic/interlacing supply tests (C968v1 to v3) are absorbed into [S57](Yin_S_G0057.md#relative), with new single-record third-line supply staged in proposed [S68](Yin_S_G0068.md#route). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S57](Yin_S_G0057.md#relative) and forward staging of single-record third-line supply in [S68](Yin_S_G0068.md#route). |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

<a id="scales"></a>
## Can the first discrepancy always be postponed?

2026-12-30 UTC: Absorbed into [S57](Yin_S_G0057.md#relative), which extends the rational three-line Mahler gap [C345v1036](../claims/Yin_C_G0345_v1036.md#statement) to bounded-degree extensions of \(\mathbb Q(\mu_\infty)\) in [C978v8](../claims/Yin_C_G0978_v8.md#statement); the remaining arithmetic problem of generating a third small-measure line from one shrinking record is staged in [S68](Yin_S_G0068.md#route).

On 29 December 2026 UTC I separated this test from the [degree question of S48](Yin_S_G0048.md#third) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Consider three nonzero integer polynomials \(A+B=C\) with sum of logarithmic measures tending to zero.
Can a factor of positive measure persist after cancellation?
The arithmetic question is whether a putative counterexample to Lehmer's conjecture would supply such triples, or a more flexible family to which the same proof applies.
A gap for triples alone still leaves the original single polynomial problem open.

The [comparison with a theta series](../claims/Yin_C_G0345_v1024.md#statement) bounds how long a particular integral series can agree with the given function.
For a [fixed multivariate series](../claims/Yin_C_G0345_v1026.md#statement), agreement beyond every bounded multiple of the substitution scale forces a short rational presentation if the first discrepancy is finite.
This requires a fixed finite set of directions and a strict bound on the size of exponents relative to their limiting weights.
The [examples over a localization](../claims/Yin_C_G0345_v1025.md#statement) indicate why the integrality of all the relevant coefficients matters.

I assigned the extraction of a series at the first positive order, using the disk covering at a puncture to test which exponents can occur independently.
If that series gives a rational approximation and a later discrepancy, the earlier variables then have zero limiting weight.
I assigned the comparison with this earlier rational function and a separate test of the exponent bound from both ends of each old variable.
I will check whether each further disagreement must increase the number of independent directions of the reduced function, while a common length bound limits their total.
Exact agreement and a sequence of later discrepancies both have to be treated.
I will also look for a forced identity or an obstruction to producing one, allowing auxiliary products and simultaneous changes of variable.
A failure of the exponent bound or a gap confined to triples with no supply mechanism would require reassessment.

<a id="supply"></a>
## From the gap for triples to a test on one polynomial

The [gap for a sum and its two summands](../claims/Yin_C_G0345_v1031.md#statement) now applies in arbitrary degree after cancellation.
The argument starts with [a finite number of directions](../claims/Yin_C_G0345_v1027.md#lattice).
Each [later disagreement](../claims/Yin_C_G0345_v1028.md#statement) adds a direction, and a [bound in the earlier variables](../claims/Yin_C_G0345_v1029.md#cone) makes the resulting series valid on the original sequence.
The [short presentation before reduction](../claims/Yin_C_G0345_v1030.md#statement) limits the total number of independent directions.
Exact agreement forces the reduced triple to have zero logarithmic measure.

On 29 December 2026 UTC I moved the test to the supply of triples.
The common factor example in the [scope of the gap](../claims/Yin_C_G0345_v1031.md#scope) explains why an arbitrary identity involving the input is insufficient.
I will test the effect of discarding scalar content when taking the three measures.
If the proof extends, any rational line of polynomial combinations through a small input and a coprime partner could contain very few directions of small measure.
The intended use is to allow differences divided by a prime and other relations whose scalar coefficients need not be small.
I assigned a test on representations of Salem polynomials and a separate search for a way to force relations on general records.
A restriction that still requires unavailable partners will prompt comparison with other routes.

<a id="weights"></a>
## Three distinct rational directions

The [bound on coefficients of a primitive relation](../claims/Yin_C_G0345_v1032.md#statement) reduces the gap question to fixed weights with no degree bound.
Two issues change when the weights are introduced.
The first term need not be a unit in the scaled numerator, and the three unscaled polynomials can all have constant term one.
The [two extractions](../claims/Yin_C_G0345_v1035.md#statement) resolve the first issue and let us start the second case with the constant quotient on a lattice of rank zero.
The [cone bound](../claims/Yin_C_G0345_v1034.md#statement) includes a regular center, and the [length bound](../claims/Yin_C_G0345_v1033.md#statement) applies to the unscaled quotient.
Thus the [absolute gap](../claims/Yin_C_G0345_v1036.md#statement) survives division of individual terms by their contents and allows any three distinct rational lines in a pencil without a common polynomial factor.

On 29 December 2026 UTC I ended work on varying the scalar weights.
The remaining question is whether any one of the arithmetic constructions supplies the three lines.
I will check precisely which factors are controlled in examples from [cyclotomic relations](../audits/literature/BB99/readme.md#edition) and in interlacing equations for Salem polynomials.
If an uncontrolled factor persists, further generality in the scalar coefficients cannot remove it.
I moved the independent test of odd orders and large first differences to [S55](Yin_S_G0055.md#odd).

<a id="pause"></a>
## Which inputs would produce a third line?

The [cyclotomic tests](../claims/Yin_C_G0968_v1.md#powers) give positive and negative families even within the same Salem fields.
The negative test uses the [equal-field estimate](../claims/Yin_C_G0933_v2.md#statement) for large powers and does not apply to a general shrinking input.
In the [index 630 identity](../claims/Yin_C_G0968_v1.md#example) the complementary factor alone costs more than \(\log(10/9)\).
For [type IV interlacing](../claims/Yin_C_G0968_v1.md#interlacing) only the output line has bounded measure on a shrinking sequence.
Changing the two inputs by polynomial factors of vanishing measure leaves [one possible new identity](../claims/Yin_C_G0968_v2.md#statement), with a growing content and a shift by one.
Its [congruence obstruction](../claims/Yin_C_G0968_v3.md#congruence) and [three possible limits](../claims/Yin_C_G0968_v3.md#statement) constrain any such witness.
Even the existence of this identity would still require an argument producing the missing three small directions.

On 29 December 2026 UTC I paused these constructions.
Their coverage fails before one can use the gap for triples.
A further classification within the shifted case would require an explanation of how it helps produce or exclude small inputs in the first place.
