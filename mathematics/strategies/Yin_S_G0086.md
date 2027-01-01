---
author: Yin
---

# Using all the critical values as the roots of a trace polynomial

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after the concentration and denominator tests. Resume on control of larger components, a constraint for sparse values or a general representation. The new tests concern simultaneous end coefficients, integral quadratic forms and symmetric sums. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for an incompatible bound on the same components, a way to control the sparse values, or a representation of arbitrary small positive measures. |

<a id="mechanism"></a>
## The output of elimination

On 1 January 2027 UTC I selected a proposal from a strategy delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
For a monic integral polynomial \(F\) of degree \(n\), eliminate \(X\) between \(F(X)=Y\) and \(F'(X)=0\), remove the content and lift the resulting polynomial by \(Y=z+z^{-1}\).
This uses the [critical values](../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) as the entire output.
The [estimate on repeated roots of fibers](../claims/Yin_C_G1019_v3.md#fibers) charges their locations.
Here the proposed small quantity depends on their images.

For a refutation we need the derivative divided by \(n\) to be integral and the sum of the positive logarithms outside the unit circle over the lifted critical values to be positive and tend to zero.
Both conditions must hold on the same sequence of inputs, with every critical point counted with its multiplicity.
I assigned the full calculation of the arithmetic cost and the obstruction from the area estimate of an inverse branch.
The first test uses the first nonzero coefficient below the centered leading term and the first coefficient whose distance from the leading term is not a multiple of that first distance.
The obstruction from divisibility at a single later index could disappear when the degree has many distinct prime divisors.
I will test the simultaneous univalence constraints on that regime before committing to a construction.

The [tests of coupled equations](Yin_S_G0085.md#mechanism) and [tests of a skew matrix](Yin_S_G0084.md#bounds) have imposed constraints on selected families without producing arbitrarily small positive total measure.
The present elimination can accommodate unbounded degree and support with exact cancellation of the leading coefficient.
There is no established reason that arbitrary shrinking records arise in this way.

<a id="area"></a>
## The simultaneous area test

The [complete elimination formula](../claims/Yin_C_G1022_v1.md#statement) proves the necessity of the normalized derivative condition.
It gives a gap in positive measure for all prime power degrees and for odd degrees divisible by at most two distinct primes.
The argument at a later mixed index also gives growing lower bounds in the stated sequences of odd degrees when the common divisor there is small.

I tested what happens after this last restriction is removed.
For odd degree the [first two nonzero coefficients after centering](../claims/Yin_C_G1022_v2.md#statement) cannot occur at two indices of ratio tending to one on a sequence of small measure.
The assertion allows every possible later common divisor.
The simultaneous area inequality on consecutive powers determines the first mixed term, and the sum of squares for one row then forces all coefficients needed by [the ten powers](../computations/programs/Yin_J_G0224/readme.md#statement).
After two cancellations their combined estimate has the wrong sign.
This excludes precisely the proposed escape by inserting further divisors while keeping those two indices close.

I defer this strategy on 1 January 2027 UTC for the comparison of the newly published [arithmetic tensor curve](../audits/literature/Ope26ae/readme.md#version) requested by Yin.
Even degrees of mixed prime support and separated indices in odd degree are still available.
Resume the construction test with an integral example in those ranges that controls all critical values, or a mechanism forcing the coefficient restrictions on that full remaining input.
No new reason has appeared for arbitrary records to have this presentation.

<a id="rational-critical-values"></a>
## A test with several finite poles

On 1 January 2027 UTC I tested a different source of small positive outputs after the comparison of the arithmetic tensor curve papers.
Use \(f=A/B\) with monic integral numerator and denominator of degrees \(a>b>0\) and unit resultant.
This uses the entire elimination of finite critical values, lifted by \(z+z^{-1}\), with its primitive leading coefficient.
Write \(n=a-b\) and \(k=b/n\).
I asked for either a construction with unbounded \(k\) or an obstruction using the simultaneous inverse branches at all poles.

[The elimination and logarithmic area argument](../claims/Yin_C_G1022_v3.md#statement) forces integer \(k\) if the output is sufficiently small, and bounds the measure below in terms of \(k\) outside the exceptional composition.
[The explicit construction](../claims/Yin_C_G1022_v4.md#statement) passes the derivative and unit tests at every integer \(k\ge2\).
Consequently those tests alone cannot bound the ratio.
The disjoint inverse images already exclude small outputs on that family for every permitted numerator.

[The polynomial part on all the branches](../claims/Yin_C_G1022_v5.md#statement) gives a uniform lower bound \(\log(4/3)/5\) for the full output unless its leading coefficient is one and \(A=B^2+1\).
In the product of the first terms at the finite poles, each pair of distinct poles occurs twice with opposite exponents.
The remaining factor is the absolute norm of an algebraic integer.
This eliminates the unbounded degree ratio from the lower bound.
It says nothing about an individual factor of the lifted output.

In the remaining case let \(G=\gcd(B,B')\) be monic and put \(U=B'/(bG)\).
One needs \(U\) integral and \(|\operatorname{Res}(B,U)|=1\).
For \(Q(T)=\operatorname{Res}_X(U,T-B)\) the full cost is twice its logarithmic Mahler measure \(m(Q)\).
This is a monic unit polynomial, and the same area estimate permits equality at zero for the exceptional map.
There is still no representation of arbitrary records by this construction.

[The higher degree test](../claims/Yin_C_G1022_v6.md#statement) rules out increasing the degree alone in this exceptional case.
When \(m(Q)<(\log 2)/4\), any monic test of degree at least \(b\) with integral normalized derivative and just one positive exterior power must be a power of a common polynomial up to a constant.
Even [finite combinations](../claims/Yin_C_G1022_v6.md#equality) of these tests reproduce the same limiting equality.

I pause the construction after this comparison.
A different input would be a weight \(H'=B'P\) with \(\deg P<b\) allowing several positive exterior powers at once.
To reopen the area argument one needs an arithmetic constraint on their joint quadratic form that forces a uniform excess of the finite contributions whenever the remaining cost is positive.
It must allow the zero cases, including \(B=X^b-1\).
An integral construction outside the tested pole mechanism that treats the previously deferred degrees would also change this decision.

<a id="several-powers"></a>
## Changing the weight or the input

On 1 January 2027 UTC I tested the proposed several positive powers on the exceptional map after the [one-power obstruction](../claims/Yin_C_G1022_v6.md#statement).
The [conjugate-pair identity](../claims/Yin_C_G1022_v7.md#pairs) shows that the original weight comparison can fail to give any excess even at positive measures and in unbounded degree.
The real-rooted counterexamples have a separate gap.
For a [quadratic substitution](../claims/Yin_C_G1022_v7.md#centers) centered at any point above the unit circle the new nonzero critical value itself costs nothing, and all old critical values occur twice with multiplicity.
An [explicit odd weight](../claims/Yin_C_G1022_v7.md#quadratic) then gives strict excess on the example.
The argument gives no uniform excess as the positive cost tends to zero.

I now test an arithmetic restriction on the critical points.
At a root of the denominator its normalized derivative after removing the common factor is a unit.
At a critical point not over zero the denominator value is a unit.
It may be possible to contrast these facts with the divisibility of differences of critical values by powers of the differences of their preimages.
The test must keep the actual multiplicities, including coincidences of the values.
Stop it if the resulting discriminant comparison only bounds one of these two point sets without conflicting control on the same set.

<a id="values"></a>
## Critical values and finite denominators

On 1 January 2027 UTC a strategy delegate obtained [simultaneous discriminant divisibilities](../claims/Yin_C_G1022_v8.md#statement) for the exceptional composition.
The cubic estimate for the field of a value extends to every element of the ring generated by these values.
The calculation allows the relative degrees and all repeated fibers.
In a hypothetical sequence of shrinking positive costs the fields of the contributing values must have root discriminant of smaller order than the cube root of their degree.
The lower bound concerns the roots of the denominator, and there is no corresponding lower comparison for those fields of values.
I stop that proposed comparison here.

I used the vanishing derivative in a different way, applying [the first-order arithmetic of the spectral height inequality](../claims/Yin_C_G1022_v9.md#charge) at each place.
Assuming the first inequality of OpenAI's Theorem 1.1, [the resulting height bound](../claims/Yin_C_G1022_v9.md#statement) applies to every nontorsion lift of a finite critical value of a rational map with everywhere good reduction.
This gives a positive gap for individual noncyclotomic factors from the polynomial and rational constructions and restores the stronger full bound through the exceptional composition.
The [global comparison in the preprint](../audits/literature/Ope26w/Yin_U001.md#audit-scope) remains unverified here.

The original construction cannot by itself address all small records under that hypothesis.
The next test allows integral points in several variables, with arbitrary finite extensions, and measures the smallest common ideal of the two values by its normalized logarithmic norm.
The [differential of an integral coordinate](../audits/literature/JT26b/Yin_U001.md#jt26b-u001) gives a necessary local cost.
Can all these local requirements be met by one rational function, and what lower bounds on the cost survive if one restricts the degree?

<a id="minimum"></a>
## Can all the local conditions be attained?

On 1 January 2027 UTC I proved the [denominator criterion](../claims/Yin_C_G1022_v10.md#statement) over every prescribed number field containing the value.
For an integral value the possible denominators are exactly the nonzero elements of the annihilator of its differential.
In the general case one must also clear the fractional denominator of the value itself.
The minimum normalized logarithmic norm of the ideal of the two evaluations is exactly the global sum of the local charges.
A finite extension attains it with degrees at most three and a nondegenerate critical point.
The [unconditional trace comparison](../claims/Yin_C_G1022_v10.md#bounds) shows that the cost for \(z+z^{-1}\) differs from that for \(z\) by a quantity tending to zero with the height of a nontorsion \(z\).

Every input now has a critical presentation.
This provides no upper bound on the minimum for hypothetical shrinking records.
I test the stronger divisibility forced by quadratic forms, where orthogonality between embeddings is available, and separately the cost of a nonzero differential in the cubic discriminant estimate.
An improvement that changes only the construction while keeping the same minimum cannot remove this obstruction.

<a id="quadratics"></a>
## Can a quadratic quotient attain the same minimum?

The [integral quadratic forms](../claims/Yin_C_G1022_v11.md#statement) have a stronger restriction.
Twice the denominator belongs to the extended different of the field generated by the value.
For bilinear forms the denominator itself belongs to that ideal and all its nonzero elements occur.
By the [norm computation](../claims/Yin_C_G1022_v11.md#records) even the general quadratic lower bound stays uniformly positive on hypothetical shrinking measures, regardless of the choice of finite extension.
The example with value \(2i\) shows that the factor two cannot simply be dropped.

I now compare the exact obstruction at two with the derivative in the cubic representation.
The test is to recover both symmetric forms from the trace dual, keeping track of the parity of the diagonal entries.
The ideal bound alone does not ensure this parity over the original field.
I also test whether taking products of conjugates can decrease the charge enough to contradict the stated height inequality.
A common exponent must account for its height and for the remaining charge at every prime.

<a id="local-denominators"></a>
## The exact obstruction at two and the index of a generator

On 1 January 2027 UTC I completed [the quadratic denominator calculation](../claims/Yin_C_G1022_v13.md#statement).
For an integral value \(y\) in its own field \(K\), let \(\mathfrak D\) be the different and \(\mathfrak a\) the annihilator of \(dy\).
The additive group consisting of zero and the possible denominators generates \(\mathfrak a\cap\tfrac12\mathfrak D\).
For a prescribed extension the group itself retains a restriction involving squares modulo the extended different.
For example \(2i\) has a critical presentation over the Gaussian integers with denominator \(i\) but none there with denominator one.
Passing to finite extensions makes the ideal norm bound attainable.
I close the quadratic test since even the exact minimum retains the positive limiting obstruction of the earlier estimate.

The [index inequality for arbitrary integral generators](../claims/Yin_C_G1022_v12.md#statement) now keeps the norm of the annihilator at every prime and improves the dyadic loss for the ring of critical values.
In particular the odd part of the discriminant occurs in full in the norm of the annihilator whenever the generator gives an integral basis by its powers.
This prevents using the index bound alone as an upper bound on the differential cost.
For the original construction I am testing the differences between critical points over distinct values together with the behavior of the inverse branches near those same values.
A comparison needs to include repeated points, several points above one value and clusters with nearby values on a common component.

<a id="products"></a>
## Can a change of generator lower the cost?

The [simple primes of the trace discriminant](../claims/Yin_C_G0995_v3.md#simple) impose a simultaneous lower bound on the differential cost plus height even when the new point uses radicals of arbitrary products of conjugates and the indicated multipliers.
A fixed positive margin above the specified threshold already excludes a contradiction by this class of transformations.
There is no established reason that shrinking records have that margin.
For the remaining primes, especially when many derivatives are large at once, I compare the actual classes of the logarithmic derivatives of distinct conjugates.
The aim is to select one simple expression that accounts for both its finite and archimedean costs.

<a id="one-pair"></a>
## Which transformations still need testing?

With the [small total cost hypothesis](../claims/Yin_C_G0995_v4.md#statement), one unit works for the simultaneous estimates at every prime.
The resulting comparison loses at most a factor two on the full cost.
In the inversion case with all occupied blocks full, an ordinary power of sublinear exponent suffices for that comparison.
The local example tests this calculation without asserting the existence of a record with its local data.

For a [fixed strict margin in the full cost](../claims/Yin_C_G0995_v5.md#statement), resampling two disjoint swaps and combining the same estimates across all places reduces the search to two cases.
One may keep a radical of a single root with a permitted multiplier, or take a radical of a quotient of two representatives in one block without a multiplier.
The relative loss in the second case tends to zero.
The choice is made after summation.
This leaves the original threshold without a margin open, and gives no reason for either surviving expression to have the required small cost.
I stop enlarging the support in the product search.
Further work on these two cases needs an estimate giving actual agreement or disagreement of the logarithmic derivatives on the same representatives at all relevant primes.

<a id="many-points"></a>
## Concentration beyond pairs

On 1 January 2027 UTC the [comparison on the same fibers](../claims/Yin_C_G1022_v14.md#statement) forced a proportion at least \(1/6-o(1)\) of the weight into components containing another critical point when \(\tau\to0\) and \(\log D/\log b\to1\).
The weight of a point in its fiber is its squared multiplicity divided by the sum of those squares.
The [two scale comparison](../claims/Yin_C_G1022_v15.md#statement) rules out components containing at most two distinct critical points at all contributing centers.
The existence conclusion holds with arbitrary multiplicities.
The positive fraction in the stronger estimate counts total multiplicity, and the further improvements require the indicated simplicity hypotheses.
In the single simple point case the argument also gives a [cubic discriminant divisibility](../claims/Yin_C_G1022_v15.md#order) for reducible polynomials and odd degrees.

The arithmetic information does not exclude larger components.
For example, the [local control](../claims/Yin_C_G1022_v15.md#controls) allows the loss from several simple points together and supplies no integer construction with the simultaneous unit conditions.
No estimate here shows that \(\log D/\log b\to1\) must hold for every shrinking sequence in this family.
I pause the test pending an opposing restriction in the same regime or a way of forcing this construction.
I reallocated work to [specified end blocks](Yin_S_G0091.md#mechanism), [integral quadratic forms](Yin_S_G0092.md#mechanism) and a [new counterexample test](Yin_S_G0093.md#mechanism).
