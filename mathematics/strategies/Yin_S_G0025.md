---
author: Yin
---

# Rational approximation of the initial coefficients and the total logarithmic measure

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek a contradiction on arbitrary shrinking records by matching a fixed fraction of the Taylor coefficients of an integral polynomial or quotient with a rational function of bounded joint height. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Seek an integral comparison with inexpensive initial coefficients after cancellation. Test the order of agreement and the measure cost on the same pair. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="mechanism"></a>
## Passing from initial coefficients to the whole boundary

2026-12-26 UTC.
The [polynomial comparison](../claims/Yin_C_G0345_v956.md#statement) bounds the full positive logarithmic moment from a rational approximation at the origin.
It works at every fixed positive fraction of the degree and allows complex representatives of unrestricted degrees.
The [integer comparison](../claims/Yin_C_G0147_v198.md#gap) then excludes small positive total logarithmic measure.
This gives a separate construction question from the [choice of a rounded integral representative](Yin_S_G0024.md#next).
Here the input must have integer coefficients, while the match to its initial coefficients may be complex and need not control a convolution at later indices.

Assume that the gap fails and take any sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) with total logarithmic measures tending to zero.
One test is to find a subsequence and an integral multiple of each selected record, of constant term one and total measure tending to zero, for which the approximation is available.
Use the degree of the entire multiple in measuring the fraction.
The [quotient comparison](../claims/Yin_C_G0345_v961.md#statement) now permits a complicated common initial segment.
The [energy estimate](../claims/Yin_C_G0917_v87.md#energy) pays for simultaneous changes of the two logarithms even if the two individual positive means are large.
In particular, given such a record \(P\), seek any integer \(Q\) of constant term one, degree at most a fixed multiple of \(\deg P\), with \(P\nmid Q\) and with \(m(Q)\) uniformly bounded.
It would suffice to match \(P\) exactly through a fixed positive fraction of its initial coefficients.
More generally, it suffices to approximate \(P/Q\) to this order by a rational function of bounded joint height.
Indeed the new bound would give bounded \(h(P,Q)\) and then the [irreducible input criterion](../claims/Yin_C_G0147_v199.md#criterion) would contradict shrinking on a subsequence.
The comparison polynomial in this test need not have measure tending to zero.

<a id="choice"></a>
## Arithmetic choice and failure tests

A completion by [cyclotomic factors](../claims/Yin_C_G0923_v1.md#completion) at any finite order is available, with no bound on its degree relative to that order.
A [change of radius](../ledger/Yin_L_G0478_v1.md#question) supplies a bounded joint height before imposing integer coefficients.
The [first occupied coefficient](../claims/Yin_C_G0345_v958.md#statement) rules out exact scalar normalization for positive mixtures at the indicated scales.
The [localized estimate](../claims/Yin_C_G0345_v960.md#salem) charges any attempt to produce a long initial zero interval by multiplication on a shrinking Salem input, even with complex coefficients.
The [single nonintegral coefficient](../claims/Yin_C_G0345_v959.md#statement) shows that integral Taylor data alone can have unbounded approximation cost at every growing length when the center is allowed a large denominator.
The exploratory [projected norm](../ledger/Yin_L_G0479_v1.md#loss) retains an exponential denominator after all common content is removed.

The [rotation estimate](../claims/Yin_C_G0345_v962.md#statement) now applies even when the order grows arbitrarily.
It excludes a common divisor of the occupied initial positions greater than one after arbitrary multiplication and division by cyclotomic products, with the fraction measured at the total degree.
The exploratory [derivative](../ledger/Yin_L_G0480_v1.md#cost) and [cycle product](../ledger/Yin_L_G0481_v1.md#question) tests show different losses on Salem inputs.
A delayed derivative retains its logarithmic normalization cost.
The algebraic group of the original conjugates restricts the near real zero in the cycle test.
Defer both constructions.

Test the low block itself as a competitor when two blocks are separated by a fixed fraction of the degree.
The [relative band comparison](../claims/Yin_C_G0345_v332.md#statement) covers sufficiently narrow blocks.
The outstanding issue is whether the logarithmic measure of a block can grow without bound at the remaining ratios while the full integral polynomial has small positive measure.
On finding a necessary condition, test the opposite construction on the actual records before investing in refinements.
Set aside this mechanism if the only available agreement uses a denominator cost or a degree larger than every constant times the order of agreement and there is no way to remove that loss.
