---
author: Yin
---

# Exterior root concentrations in reciprocal sums

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded nonreciprocal-seed reciprocal-sum subroute whose angular crossing, sign-pairing and single-flag pole bounds (C961v1 to v10, C147v285 to v288) are absorbed into [S58](Yin_S_G0058.md#route). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S58](Yin_S_G0058.md#route); retain this record for historical anchors and evidence links. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="selection"></a>
## The remaining choice of coefficients

2026-12-30 UTC: Absorbed into [S58](Yin_S_G0058.md#intervals), which generalizes integer-seed reciprocal sums \(X^n Q\pm Q^*\) to rational stable summands and carries the shared target-free integrality versus exterior-error barrier.

On 28 December 2026 UTC I paused the reciprocal seed construction at the choice of padding and coefficients.
The [disjoint arc bound](../claims/Yin_C_G0961_v6.md#statement) tests the concentration of all poles which require correction.
[Pairing sign changes](../claims/Yin_C_G0961_v8.md#list) counts transitions into and out of a whole run of simple poles of one sign.
[Omissions](../claims/Yin_C_G0961_v9.md#result) allow small principal parts to be discarded at a cost controlled by an average logarithm.
For the regular grid from \(z^{2m}-1\), however, [the cost of following the signs](../claims/Yin_C_G0961_v7.md#signed) already grows when only sufficiently deep samples are retained.
Neither of the two padded choices then supplies a bounded test.

For a fixed output, [two different numerators of small cost](../claims/Yin_C_G0961_v10.md#distance) must differ in many positions and by a large coefficient sum.
With one free central integer [at most one choice](../claims/Yin_C_G0961_v10.md#central) avoids the stronger obstruction.
On a shrinking Salem sequence the other choices need [large residues of both signs in many intervals](../claims/Yin_C_G0961_v10.md#spread).
This includes at least one of the two standard choices.
It gives no upper estimate on the exceptional choice.
I would resume with an arithmetic construction controlling that choice, or a method for varying many coefficients together that bounds the actual signed cost after cancellations.
The separate [test by one rational power](Yin_S_G0044.md#powers) continues without requiring a reciprocal sum.

<a id="supply"></a>
## Which integer seeds have controlled angular cost?

On 28 December 2026 UTC I separated the loss estimate from the existence of the required integral seed.
For a fixed Salem input the [crossing calculation](../claims/Yin_C_G0961_v1.md#statement) bounds the cases of one and two exterior roots at suitable delays.
The [bounded regions in coefficient space](../claims/Yin_C_G0961_v2.md#threshold) end exactly at the delay plus the number of prescribed low coefficients for padding by \(z+1\) in the stated range.
At the boundary there can be infinitely many irreducible integral seeds.
An argument based on coefficient size alone must account for that threshold.

For an arbitrary real seed the [positive real part estimate](../claims/Yin_C_G0961_v4.md#statement) uses a nonnegative trigonometric polynomial vanishing at the exceptional crossings and the interior zeros of the output.
The cost of treating the \(k\) exceptional points separately is \(O(k^2/n)\) when \(k<n\).
The [integral examples](../claims/Yin_C_G0961_v3.md#integer) attain this order for both standard seeds but have growing output measure.
The [arithmetic conclusion](../claims/Yin_C_G0961_v4.md#arithmetic) forces \(k/\sqrt n\to\infty\) for each standard seed along any shrinking sequence.
Even a linear number of defects can be treated together if they are sufficiently separated.
With \(O(\sqrt n)\) interior zeros the [short arc criterion](../claims/Yin_C_G0961_v5.md#statement) therefore forces crowding after deleting any \(O(\sqrt n)\) exceptional circle points, including for Salem inputs.

For moment sequences a [multiplier of bounded logarithmic cost](../claims/Yin_C_G0147_v285.md#statement) gives a gap for one simple disk pole, however small its positive weight.
The [local orders](../claims/Yin_C_G0147_v286.md#statement) show which zeros of a real multiplier are necessary for positivity.
The [one negative atom example](../claims/Yin_C_G0147_v286.md#variation) prevents replacing the cost by a bound for unweighted variation.
The [general quantitative estimate](../claims/Yin_C_G0147_v285.md#gap) treats the sum over all actual disk poles.
For the step with varying equations we use [a separate argument for the pair](../claims/Yin_C_G0147_v287.md#statement).

The remaining test is arithmetic supply.
For a reciprocal input \(P\) of degree \(2g\) and \(m>g\), the choice \(n=m+g\), \(Q=z^{m-g}P+1\) gives \(z^nQ-Q^*=(z^{2m}-1)P\).
This separates the regularly spaced new roots from the original roots and gives control of the signs to test.
I assigned the investigation of such padding and the possibility of allowing both signs of the multiplier.
Separately I assigned the question of treating all dimension reductions in the pole estimate on a single flag.
The [single flag proof](../claims/Yin_C_G0147_v288.md#flag) uses a derivative of one original equation after the last common nontorsion zero.
It gives [one cyclotomic multiple for both reduced parts](../claims/Yin_C_G0147_v288.md#box) and lowers the [bound for the inverse pole sum](../claims/Yin_C_G0147_v288.md#poles) to a double exponential.
Thus a characteristic of order \(o(\log\log(1/\mu))\) would suffice to contradict a shrinking total pole mass \(\mu\).
The unrestricted question still requires a construction or an independent obstruction to concentration.

<a id="mechanism"></a>
## Can a choice of seed prevent the loss of exterior mass?

On 28 December 2026 UTC I chose a test that needs both analytic and arithmetic input.
For a reciprocal target \(P\) try
\[
             CP=X^n Q\pm Q^*,\qquad Q^*(X)=X^{\deg Q}Q(1/X),
\]
where \(C\) is cyclotomic or a product of cyclotomic polynomials, possibly empty.
An integral monic \(Q\) with nonzero constant coefficient and a nonreciprocal irreducible factor has a uniform positive lower bound by [Smyth's theorem](../audits/literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
There are [two explicit choices](../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) for every monic irreducible reciprocal input of positive measure and even degree at least four.
The [concentric circle test](../claims/Yin_C_G0345_v3.md#statement) depends on the clipped exterior mass of the seed, which [can be forced to grow on a power orbit](../claims/Yin_C_G0911_v5.md#dyadic-radial).
The [radial estimate in Yu's note](../audits/literature/Yu26/readme.md#edition) also permits an error quadratic in the exterior root count divided by the excess of the delay over that count.
These comparisons alone do not control the loss when many roots are involved.

I will vary the comparison circle locally in the disk and test the loss by the angular distribution of the seed roots at their own radial scales.
The decisive issue is whether an integral seed can be chosen to avoid a large loss for every putative small input.
One delegate tests how the number of exterior roots depends on free central coefficients and on the cyclotomic factor, starting with a Salem input.
Another tests sharpness by high order contact at one point of the circle, distinguishing real or rational examples from monic integral ones.
A construction requiring a large leading coefficient must pay its logarithm.
A sufficient estimate without control on actual seeds would leave the arithmetic part open.
I will stop extending special classes once their tests cease to distinguish a new source of such control.
