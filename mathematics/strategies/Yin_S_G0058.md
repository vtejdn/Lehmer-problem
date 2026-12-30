---
author: Yin
---

# Producing an integral reciprocal sum from stable polynomials

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Produce integral polynomials with shrinking positive logarithmic measure or show that integrality prevents a coupling parameter from tending to one. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with control of the sum of radial errors for integral outputs or an obstruction to near-optimal ratios at arbitrary scale. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Exterior root concentrations in reciprocal sums](Yin_S_G0042.md#selection) | Absorbed on 2026-12-30 UTC together with the integer-seed angular crossing, short-arc crowding, central-coefficient uniqueness and single-flag moment-pole bounds in C961v1 to v10 and C147v285 to v288. |

<a id="stable"></a>
## Can the analytic and arithmetic conditions hold at the same time?

2026-12-30 UTC: This route now absorbs the integer-seed reciprocal-sum route [S42](Yin_S_G0042.md#mechanism) ([C961v1](../claims/Yin_C_G0961_v1.md#statement) through [C961v10](../claims/Yin_C_G0961_v10.md#distance) and [C147v285](../claims/Yin_C_G0147_v285.md#statement) through [C147v288](../claims/Yin_C_G0147_v288.md#poles)) under the counterexample and construction trunk [S41](Yin_S_G0041.md#route).

On 29 December 2026 UTC I chose a construction from the strategy comparison for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate proposed taking a polynomial \(A\) with real coefficients, constant term one and no zeros in the closed disk.
Add \((1-\lambda z^k)A\) to its reversal using a degree larger than its actual degree.
The output is negative at one when \(\lambda>1\).
The proposed upper bound for its whole logarithmic measure is \(\operatorname{arcosh}\lambda\), independent of both degrees.
Integrality of the sum would suffice even if the two parts have large denominators.

The [integer seed in S42](Yin_S_G0042.md#supply) incurs costs at poles of the quotient by the output.
Here the proposed direct construction can have arbitrarily many exterior roots and imposes no integrality on the seed.
The [weighted path construction](Yin_S_G0021.md#construction) first imposes a condition on an initial segment of the moments.
Here one can start with stable factors to secure the measure bound before solving one simultaneous congruence.
The [two interlacing quotients of McKee and Smyth](../audits/literature/MS12b/Yin_U002.md#ms12b-u002) give a comparison at the circle with monic integral denominators.
Those hypotheses are absent if the parameters are arbitrary rational numbers.

I assigned the direct coefficient construction and the inverse problem separately.
For the latter, replace \(1-\lambda z^k\) by a factor with all its zeros in the disk and determine the least possible measure of the part before reversal.
The key question is whether rational stable factors still allow every hypothetical shrinking input at a comparable cost.
For a direct test, vary the rational weights in a product of binomials and examine integrality at every denominator prime.
I will compare the arithmetic costs of the resulting directions even when the stable factors have no special form.

<a id="intervals"></a>
## What does integrality cost?

On 29 December 2026 UTC I tested both directions of the construction.
One delegate established the [whole-polynomial upper bound](../claims/Yin_C_G0980_v1.md#construction), and another obtained the [minimum over summands](../claims/Yin_C_G0980_v2.md#minimum).
For a monic real reciprocal target \(P\) the least multiplicative measure of a summand is \(\cosh m(P)\).
The [rational realization](../claims/Yin_C_G0980_v2.md#gap) gives an equivalent form of the full problem, allowing unbounded denominators.
Requiring integrality of a particular product of binomials can be very restrictive.
For [consecutive weights](../claims/Yin_C_G0980_v3.md#statement) I obtained the sharp lower bound \(4/3\) for the coupling parameter even with arbitrary delays.

The [derivative recurrence](../claims/Yin_C_G0980_v5.md#recurrence) lets one choose integers first and check root positions afterwards.
The [corrected signs](../claims/Yin_C_G0980_v5.md#circle) put a trace root above the largest auxiliary trace and below two.
The [first version of this argument](../claims/Yin_C_G0980_v4.md#decision-signs) put that root below the smallest auxiliary trace.
I tested long nonpositive integer prefixes without imposing digit spacing.
The [disk count](../claims/Yin_C_G0980_v6.md#statement) diverges at least logarithmically under the polynomial growth hypothesis.
The delegates then constructed [exponentially many finite lists](../claims/Yin_C_G0980_v7.md#result) and [a power series with the required signs](../claims/Yin_C_G0980_v8.md#rounding).
They isolate one reciprocal pair or one disk zero, but the remaining radial errors for the finite polynomials need not sum to a quantity we can bound by \(o(1)\).
The [threshold for the power sums](../claims/Yin_C_G0980_v8.md#threshold) and [infimum under cyclotomic multiplication](../claims/Yin_C_G0980_v8.md#closure) distinguish the restrictions that survive such multiplication.
They do not control the long interval left open in [S45](Yin_S_G0045.md#threshold).

I also asked how long all roots of \(P+tV\) can stay on the circle as the positive parameter varies.
The [maximum endpoint ratio](../claims/Yin_C_G0980_v9.md#interval) is \(\coth^2(m(P)/2)\), and [successive insertion](../claims/Yin_C_G0980_v12.md#statement) gives this supremum even with integral directions, rational endpoints and simple circle roots throughout.
[Exact attainment](../claims/Yin_C_G0980_v11.md#statement) over a real number field comes from degree two or four by a substitution preserving the measure.
Near the supremum the [absolute scale can shrink](../claims/Yin_C_G0980_v9.md#scale).
The delegate testing this freedom obtained [simultaneous irreducibility after power substitution](../claims/Yin_C_G0980_v10.md#statement), even with coefficient prescriptions.
The [trace criterion on the original input](../claims/Yin_C_G0980_v13.md#statement) shows that the substitution matters already at degree ten.

A strategy comparison suggested retaining all embeddings of the direction.
On shrinking records a bound for [the joint height of the disk factor and its reversal](../claims/Yin_C_G0980_v14.md#count) is equivalent to a bound on the number of disk roots.
[The quartic example](../claims/Yin_C_G0980_v14.md#embedding) shows that zero finite cost and circle roots in one embedding can coexist with a large conjugate cost.
I am pausing this strategy.
The analytic optimum and its arithmetic approximations still start with a supplied polynomial.
For construction the missing step is an integral output with a small sum over every exterior root, and for exclusion it is a uniform obstruction surviving arbitrary rescaling of the interval.
