---
author: Yin
---

# Using all the critical values as the roots of a trace polynomial

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test a construction without a supplied small polynomial, retaining the leading coefficient and the cost of all critical values. Compare the critical points and their images for the exceptional rational family. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether divisibility between critical points and their images conflicts with the simultaneous unit conditions. |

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
