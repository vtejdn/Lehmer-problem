---
author: Yin
---

# Using all the critical values as the roots of a trace polynomial

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test a construction without a supplied small polynomial, retaining the leading coefficient and the cost of all critical values. Defer to the arithmetic tensor update comparison until a test covers the remaining degrees or a new construction. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Reconsider after the requested literature comparison with an integral construction for separated indices or mixed even degree, or a method treating the remaining cases together. |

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
