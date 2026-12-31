---
author: Yin
---

# Recovering an integral polynomial from approximate power sums

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Recover a smaller integral list or a contradiction from sufficiently accurate integral power sums, and test which angular or radial information about an actual input supplies that accuracy. Defer this use until an actual conflicting estimate is available. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a competing approximation, a sufficiently inexpensive arithmetic correction or forced concentration on actual records. |

<a id="mechanism"></a>
## Recovering the multiplicities before passing to the whole polynomial

On 30 December 2026 UTC I selected this independent test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [differential equation test](Yin_S_G0071.md#mechanism) recovers a [rational function](../claims/Yin_C_G1004_v2.md#statement) when the degree of the recurrence is bounded.
Here I allow a growing number of points and start with inaccurate moments.
The proposed test first approximates many points by roots of a common integer polynomial of lower degree.
Interpolation on that polynomial can test the multiplicity at each point over its own number field.
Taking a norm in the joint splitting field could cost too much.
A second test uses later integer moments and a shifted determinant to detect denominators.

One possible input comes from the [reciprocal sum formula](../claims/Yin_C_G0980_v1.md#construction).
The [real-rooted exclusion](../claims/Yin_C_G0980_v15.md#statement) uses a nonnegative test and exact integrality of moments.
For a family of complex parameters a common power that maps the parameters to the real interval would restore positivity, but the exterior points would then be raised to that same power.
I will test this obstacle with integer polynomials simultaneously small on an interval and at one prescribed exterior point, keeping the information from the original powers.
The case of unrestricted arguments requires a separate source of approximation.

<a id="boundary"></a>
## Global comparison

For the forward direction the aim is to apply the recovery test to part of a shrinking list, without assuming that a smaller integer polynomial is already available.
For a proposed counterexample the recovered list must be compatible with the exterior points and their total logarithmic measure.
A condition on the arguments alone can leave cancellation or a large common power uncontrolled.
The earlier [stable-factor proposals](Yin_S_G0058.md#stable) retain their disposition.
The [full joint contract](../tasks/Yin_T_G0002_v1.md#contract) requires an argument on arbitrary degrees, coefficients and root configurations.

<a id="tests"></a>
## Tests on actual lists

The [recovery result with supplied algebraic points](../claims/Yin_C_G1006_v1.md#statement) permits growing degrees and includes conjugate points assigned zero multiplicity.
The decisive comparison uses a resultant in one field at a time followed by a shifted determinant for the leading coefficient.
For complex stable parameters the [grid order bound](../claims/Yin_C_G0980_v16.md#statement) controls the missing terms in the endpoint product of divided derivatives.
With \(D\) reciprocal parameters on rays of a common angular denominator \(L\le D^{1/16}\), the [integral recovery test](../claims/Yin_C_G0980_v17.md#statement) forces a uniform separation of the coupling from one.
The bound concerns the coupling parameter and leaves the measure of the integral output open at larger couplings.

A separate delegate obtained [recovery from a late interval](../claims/Yin_C_G1006_v2.md#statement) without supplying a polynomial containing the candidate points.
The number of retained points and the sum of their positive logarithmic radii determine the required length, and isolated omissions are allowed.
For the integral reciprocal sum with real coefficients in its stable factor, if only \(o(D/\log(D+2))\) parameters exceed a fixed radius below one and the coupling tends to one, the output eventually factors through a [powered Salem polynomial](../claims/Yin_C_G1006_v2.md#salem).
The [converse](../claims/Yin_C_G1006_v2.md#calibration) starts with Salem numbers tending to one.
Thus a complete exclusion in this range would already preclude such Salem numbers.
For a shrinking irreducible record the [count of parameters outside every fixed smaller disk](../claims/Yin_C_G1006_v2.md#shifts) obstructs direct use of this radial truncation.

I now test whether the necessary simultaneous control can instead come from cancellation in the omitted power sums of an actual list.
The short recovery argument would require a single interval of sufficient length with all the errors controlled there.
A lower bound on the number of parameters alone does not measure this cancellation.

<a id="late"></a>
## Late power sums on a strict record

On 31 December 2026 UTC I adopted the [sparse approximation test](../claims/Yin_C_G1006_v3.md#statement).
For an actual sublist of a shrinking record, the small budget and exponential simultaneous accuracy on the prescribed late interval force the list to be empty.
For a real summand of small measure the surviving parameters must lie in the stated disk.
For a general model of the prescribed integer power sums, [the first discrepancy](../claims/Yin_C_G1006_v3.md#comparison) with the recovered polynomial supplies a different obstruction.
At most one of the observed prime multiples of that index can give the required [prime power congruence](../claims/Yin_C_G1006_v3.md#primes).
On a complete interval there are many such multiples.
A permitted sparse omission pattern can remove them all.

A [shorter interval of higher accuracy](../claims/Yin_C_G1006_v3.md#rank) also suffices when the errors on the remaining interval are small enough to give a recurrence.
The recurrence alone need not yet have the required multiplicities.
I assigned a direct test of the rank of the observations of a record over a late interval.
The question is whether the congruences can be used without knowing a list of approximate roots or identifying the multiplicities of a recovered polynomial.

<a id="weights"></a>
## Recovering weights without prescribing the nodes

A strategy delegate obtained a [reduction from a late recurrence](../claims/Yin_C_G1006_v4.md#statement).
Prime divisibility of integer determinants on earlier intervals makes it possible to measure the cost of the exterior roots once in each determinant.
The resulting rational function has simple poles and agrees through order at least a constant times \(d/\log d\).
A gain to a fixed positive proportion requires divisibility of the first discrepancy by its index.

I assigned the two types of poles to separate developers.
At a possible [noncyclotomic irreducible factor](../claims/Yin_C_G1006_v5.md#statement), strict minimality and a product over all conjugates force a common weight zero or one.
At [roots of unity](../claims/Yin_C_G1006_v6.md#statement), two different circle estimates, prime congruences and an integral initial segment give common integer weights on each primitive order.
The final [degree estimate](../claims/Yin_C_G1006_v7.md#statement) uses a proportional initial agreement and those integer weights.
Counting the absolute multiplicities is necessary before comparing the two polynomials obtained by removing the denominator.
I submitted the full implication from late dependence to this last comparison for separate examination of the interfaces and the underlying arguments.

<a id="rank"></a>
## What an opposing estimate would have to achieve

On 31 December 2026 UTC I adopted the [late rank theorem](../claims/Yin_C_G1006_v8.md#statement) after two checks of the assembled argument.
For every fixed \(a<4/7\) and fixed \(0<\delta\le1\), no constant coefficient recurrence of width at most \(d^a\) holds throughout \([M,3M]\) on a shrinking strict record eventually, uniformly in \(\delta d\le M\le d/\delta\).
The conclusion includes \(2M<d\), where a Vandermonde argument on the full orbit is unavailable.
For \(1/2<a<4/7\) and \(B=\lceil d^a\rceil\), a sum of at most \(B/2\) complex exponentials with arbitrary weights has maximum error at least
\[
                        \exp(-C_{\delta,a}(\log d+d\mu/B))
\]
on the same interval.
The [two circle estimates](../claims/Yin_C_G1006_v8.md#circles) use the same sum left after removing the nontorsion contribution.
Its integral weights give divisibility by the first index, and [the prime powers](../claims/Yin_C_G1006_v8.md#arithmetic) then give proportional agreement before clearing the signed product.

The theorem requires an independent source of a competing approximation before it can exclude a shrinking sequence.
I asked for a test on the logarithmic coefficients divided by their indices.
This keeps simultaneous arithmetic conditions on every column of a rational matrix.
The test must distinguish exact arithmetic restrictions from smallness of real singular values.

<a id="index-test"></a>
## Why real approximation alone is insufficient

The [simultaneous prime test](../claims/Yin_C_G1006_v9.md#statement) gives full column rank after any rational correction whose common denominator has logarithm \(o(d/r)\), where \(r\) is the order of the first discrepancy with a permitted comparator.
The same primes divide every coefficient of a multiplier producing an integral output.
The [Cauchy matrix example](../claims/Yin_C_G1006_v9.md#cauchy) gives exponential decay under a particular real approximation while preserving the arithmetic obstruction.
That input has measure zero.
I defer further work on this matrix pending a mechanism that makes the identified corrections arithmetically inexpensive on actual shrinking records.

<a id="allocation"></a>
## What simultaneous tests still permit

On 31 December 2026 UTC I reviewed the [prime order example](../claims/Yin_C_G1006_v10.md#statement).
It combines small normalized sums with late rank in every characteristic, a sharp lower bound for the common denominator of a rank reducing correction, and an energy test over all powers up to a specified depth.
The energy budget used in that example is artificial and the input has measure zero.
The [distinct power bound](../claims/Yin_C_G1006_v10.md#disk) applies to a shrinking strict record, but there is no mechanism forcing a large enough cluster in a disk of the required radius.

I pause this route.
Resume with an actual approximation beating the [late rank threshold](../claims/Yin_C_G1006_v8.md#statement), arithmetic control of a correction violating the [divided coefficient test](../claims/Yin_C_G1006_v9.md#statement), or forced concentration of distinct powers beyond the displayed bound.
I reassigned the search to a different global mechanism and a separate counterexample test, while retaining the [denominator comparison](Yin_S_G0071.md#selected).
