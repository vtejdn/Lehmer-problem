---
author: Yin
---

# Products of modular units as the level grows

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek integral equations of vanishing positive measure by choosing the functions on a varying modular curve before computing its equation. |

## Route

| Field | Value |
| --- | --- |
| disposition | refuted |
| priority | The uniform lower bound excludes the full equations. Preserve the local estimate and the independent question about the degree of the map. |

<a id="mechanism"></a>
## Two functions before the equation

On 31 December 2026 UTC I selected this construction under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common objective](../tasks/Yin_T_G0002_v1.md#contract).
The comparison of the available routes left the [inverse multiplication](../claims/Yin_C_G1011_v7.md#inverse) dependent on a prescribed output.
The [rational parametrization](Yin_S_G0076.md#mechanism) has strong simultaneous restrictions at the nodes.
I asked for an independent construction with both a proof of integrality and a test at a growing number of coupled parameters.
A strategy delegate proposed the following products on a curve whose genus can grow.

For a prime \(p\equiv1\bmod4\) take \(k^2\equiv-1\bmod p\) and a point \(P\) of order \(p\) on a complex elliptic curve.
Use
\[
           H_s=\frac{\wp'(ksP)}{\wp'(sP)},\qquad
           f=H_1,\qquad g=\prod_{s\in T}H_s^{c_s}
\]
where \(T\) represents multiplication by \(k\) modulo sign on the nonzero residues, \(1\in T,\ c_1=0\) and the other exponents are integers.
The first question is whether the expansions at every point above zero give a monic polynomial in the second coordinate with integral Laurent coefficients in the first.
If so, compute the total logarithmic Mahler measure of the primitive equation using all branches, including the actual degree of the map onto its image.
The intended transfer to one variable uses [Lawton's specialization theorem](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) at its recorded scope.

<a id="first"></a>
## What has to be tested together

For \(p\equiv5\bmod8\) first test the quadratic character on the chosen representatives against a nontrivial interval of phases above a cusp.
A second proposal chooses many coefficients together to annul the relevant cusp orders and the first terms of the expansions.
An estimate high in the cusps alone cannot establish that the integral tends to zero.
I will test the cost on a compact part of a fundamental region with the same coefficients, and check positivity, the actual covering degree and the [obstruction from relative width](../claims/Yin_C_G0954_v1.md#width).
The inputs here are the level and the exponents.
No polynomial of small positive measure is supplied in advance.

<a id="selection"></a>
## Which part of the integral can be made small?

The [integral equation and full fiber calculation](../claims/Yin_C_G1013_v1.md#statement) give an actual cost, including the degree \(e\) onto the image.
The [quadratic character choice](../claims/Yin_C_G1013_v1.md#character) has many directions but pays at least a constant times \(p\) on [a single fixed arc](../claims/Yin_C_G1013_v1.md#arc).
For \(N=(p-1)/4\), the delegate found [at least \(p^{N-O(p^{13/15}\log^2 p)}\) nonzero lists](../claims/Yin_C_G1013_v1.md#selection) of size at most \(p\) in each entry with \(\ell^2\) norm comparable to \(p^{3/2}\).
They [cancel the initial terms together](../claims/Yin_C_G1013_v1.md#cancel) at every relevant cusp above height \(p^{2/5}\), and every edge has vanishing relative width uniformly in the direction.
This counts inputs.
The [part below the height cutoff](../claims/Yin_C_G1013_v1.md#limits) still enters the measure of the same equation.

<a id="radial"></a>
## The variation on a fixed range of heights

I used the [different monomial projections](../claims/Yin_C_G1012_v4.md#angle) suggested by the rational case.
For a [common integral equation on disjoint annuli](../claims/Yin_C_G1013_v2.md#statement) every rational slope gives a bound for the regular crossings of the corresponding level.
That bound persists for real slopes by lower semicontinuity.
Integrating over an interval of slopes [controls the variation of a clipped ratio](../claims/Yin_C_G1013_v2.md#clip) on the same annuli.
If the cost of the equation were too small, the [Fourier tail bounds](../claims/Yin_C_G1013_v2.md#series) would make this ratio nearly constant along radii and [force the two coefficient arrays to be nearly proportional](../claims/Yin_C_G1013_v2.md#invert).
For real exponents the [local product estimate](../claims/Yin_C_G1013_v2.md#products) retains a quotient of coefficient sums.
For nonzero integral lists this quotient is at least one.
I chose to test the resulting obstruction with the actual covering degree and to vary both functions by changing the basis of exponent lists.

<a id="disk"></a>
## A uniform lower bound at a single cusp

The [change of the two arrays](../claims/Yin_C_G1013_v3.md#plane) first excluded a plane containing a nonzero vector of bounded support.
In the original construction with one fixed derivative ratio the [complementary contribution](../claims/Yin_C_G1013_v3.md#change) is at least linear in the level for the lists whose high cusp contribution tends to zero.
Thus the cancellation first observed on those lists cannot lower the full measure.
I retained the case of two changing arrays and the issue of complex rescalings.
The [translation argument](../claims/Yin_C_G1013_v7.md#statement) bounds the translated measure in terms of the original equation under an edge or vertex hypothesis.
It also [counts distinct equations among the lifts](../claims/Yin_C_G1013_v7.md#images) of a nonsingular monomial substitution.

The relevant size at one cusp is the first index at which the logarithmic coefficient vector leaves the line of the two orders.
A [count for products of residues](../claims/Yin_C_G1013_v4.md#statement) bounds the cost of the logarithm on the corresponding radius even for dense arrays.
At the [selected cusp](../claims/Yin_C_G1013_v4.md#selection) the first nonzero transverse coefficient is a nonzero integer multiple of the common divisor of the two orders.
The [disk estimate](../claims/Yin_C_G1013_v5.md#statement) uses only the local repetitions, whose number divides this same integer.
These facts give a lower bound independent of the global covering degree.

The [uniform gap](../claims/Yin_C_G1013_v6.md#statement) holds for every nonzero integral Laurent equation of two independent products including arbitrary complex rescalings.
The [direct calculation](../claims/Yin_C_G1013_v6.md#applications) covers the original derivative ratios.
The proof also covers pairs of rational modular units on the specified prime level model using [Streng's generation theorem](../audits/literature/Str23/Yin_U001.md#units) at [the recorded scope](../audits/literature/Str23/Yin_U001.md#scope).
The choice between [two first rows](../claims/Yin_C_G1013_v6.md#selection) controls both the support and the constant part of the array.
The assertion about the leading constants is used at the width \(p\) cusps in the displayed expansion.

This refutes the proposed construction with independent products and the whole equation.
It leaves open the behavior of individual factors after specialization and gives no conclusion for all complex modular units or all composite levels.
A different construction would need a way to control the measure of the actual integral output beyond this obstruction.
I reassigned the construction test to [cut polynomials](Yin_S_G0079.md#mechanism) and the separate arithmetic test to [independent power substitutions](Yin_S_G0078.md#mechanism).
The independent question about the size of the covering is no longer needed for the measure estimate.

<a id="degree"></a>
## Independent comparison of the degrees

I retained the degree test developed in parallel with the local argument.
The [uniform bound and linear examples](../claims/Yin_C_G1013_v8.md#statement) give \(e=o(p^2)\) for every independent pair and \(e=(p-1)/8\) on an infinite family with no nonzero combination of bounded support.
The [four fibers](../claims/Yin_C_G1013_v8.md#descent) and the [specialization of the auxiliary equation](../claims/Yin_C_G1013_v8.md#specialization) rule out quadratic growth.
The best general growth rate remains open.
The refutation of the proposed small full equations stands independently of this comparison.
