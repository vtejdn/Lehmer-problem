---
author: Yin
---

# Integral coefficient changes and signed matchings in a cyclic shift

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek an explicit sequence of nonzero integer polynomials with positive total logarithmic measures tending to zero, or rule out a proposed construction. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a different endpoint profile surviving the five coefficient test and an integral prescription whose reciprocal lift can have shrinking positive measure. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="mixed"></a>
## A test with mixed signs

2026-12-27T23:10 UTC.
The [finite test from five coefficients](../claims/Yin_C_G0947_v3.md#statement) forces a positive integer parameter in the indicated limiting series.
For the proposed derivative the half integer parameter already gives a contradiction at one endpoint under the arc hypotheses.
This covers zero displacement, real coefficients and arbitrary additive constants.
I accept the exclusion after [R2404](../audits/reviews/Yin_R_G2404_v1.md#finding).
The [integral example](../claims/Yin_C_G0947_v3.md#example) realizes parameter one at both ends and has fixed positive measure.
I pause this construction until a new prescription survives the finite test and addresses that positive measure cost.

2026-12-27T21:53 UTC.
The [first two inverse moments](../claims/Yin_C_G0947_v1.md#statement) exclude any completion at a fixed displacement \(C>1/2\) under the analytic bounds on the prescribed derivative.
I accept this comparison after [R2391](../audits/reviews/Yin_R_G2391_v1.md#finding).
The [full limiting sum](../claims/Yin_C_G0947_v2.md#statement), checked in [R2395](../audits/reviews/Yin_R_G2395_v1.md#finding), rules out every fixed \(C>0\) under the same bounds.
Integrality forces a large multiplicity at the left endpoint while the recovered concentration is strictly to its right.
This suffices for actual completions.
A longer proposed obstruction to arbitrary positive moment representations has not been verified and is unnecessary for excluding these polynomials.
I now test the remaining zero displacement case, where the concentration at the endpoint can be consistent with integrality.
The feasibility of a rounded prescription is still separate from the conditional exclusion.

2026-12-27T20:40 UTC.
I accept the [uniform gap for every offset set](../claims/Yin_C_G0946_v2.md#statement) after [R2378](../audits/reviews/Yin_R_G2378_v1.md#finding).
The highest carry gives a truncated binomial product with distinct end gaps.
Its nonreciprocal factor supplies the absolute lower bound after the one-sided specialization estimate.
This ends the test of those whole polynomials.
I defer the stronger integral question in (16) of v1, since it is no longer needed for the exclusion.

A strategy delegate suggests prescribing the coefficients of a monic integer trace polynomial \(S\) of degree \(n\) above order \(k=\lceil\sqrt n\log n\rceil\).
The proposed divided derivative \(S^{(k)}/k!\) would have one exterior root close to \(2\cosh(1/\log^2 n)\) and the other roots in the trace interval.
The desired conclusion concerns the roots of \(S\) itself.
The frozen coefficients already determine the power sums of its reciprocal lift through order \(n-k\).
After subtraction of the exterior pair for one common value of the exterior root, the remaining moments must give a positive semidefinite Toeplitz matrix.
This is the first test, before fixing any lower coefficients.
The feasibility of the prescription and of the integer completion is unproved.

2026-12-27T20:01 UTC.
I accept the [permuted product calculation](../claims/Yin_C_G0946_v1.md#statement) after [R2369](../audits/reviews/Yin_R_G2369_v1.md#finding).
Preserving all the values as a multiset on the full grid still allows the new order to force a positive whole measure.
A shrinking sequence would require correlated offsets escaping every short progression, with [many simultaneous additive relations](../claims/Yin_C_G0946_v1.md#offsets).
The integral in (16) gives only a necessary condition.
Check whether the common ordering of the signed coefficient groups gives a stronger restriction without having to classify the offset sets individually.
Positive measures tending to zero here would meet the original contract.

2026-12-27T18:57 UTC.
The [single exchange](../claims/Yin_C_G0941_v2.md#statement) lowers the measure strictly for sufficiently large odd parameters, but its limit is positive.
There is a uniform positive lower bound for changes in the indicated single direction.
For [both signs](../claims/Yin_C_G0941_v2.md#mixed) on shrinking records the two sums on the dyadic grid must each concentrate and the logarithm of their relative cancellation must have a growing absolute deviation.
The [strict exterior square bound](../claims/Yin_C_G0942_v1.md#statement) reduces the entire characteristic polynomial to a rank one model and gives a gap at bounded norm.
Equality still represents all reciprocal targets.
I assign the next test to an actual construction satisfying the mixed conditions and defer further threshold changes.

2026-12-27T18:17 UTC.
I accept the [lower bound for coprime changes](../claims/Yin_C_G0941_v1.md#statement) at the scope of [R2349](../audits/reviews/Yin_R_G2349_v1.md#finding).
On shrinking strict records and all their power substitutions, a change to another nonmultiple of bounded measure requires
\[
  s\log(2s)+\log\ell(C)\gg\mu^{-1/3},
\]
where \(s\) counts the changed positions and \(C\) is the primitive part of their difference.
In particular scaling a single change does not help.
The next construction must allow growing complexity and account for cancellation across both signs.

On 27 December 2026 UTC a strategy delegate proposed exchanging disjoint entries of a signed matching between two cyclic shifts.
The induced centered changes lead to the family
\[
 R(z)=(1-z^n)^2+\sum_{j=1}^{n-1} c_j z^{n-j}(1-z^j)^2,\qquad c_j\in\mathbb Z .
\]
This form represents every monic reciprocal polynomial of degree \(2n\) with constant term one and a zero at one.
The coefficient of \(z^{n-j}\) fixes \(c_j\), reciprocity fixes its counterpart, and the zero fixes the middle coefficient.
Multiplying a reciprocal unit minimum by \((1-z)^2\) preserves the total measure and puts it in this family.
On \(z^n=-1\) the expression becomes \(4+\sum_j c_j|1-z^j|^2\).
Use the [grid comparison](../claims/Yin_C_G0147_v202.md#grid) together with the [determinant separation](../claims/Yin_C_G0933_v183.md#separation) to identify the cancellation required of the actual integers.

A strict decrease at one exchange need not iterate to arbitrarily small positive measures.
Check changes at arbitrary exponents before seeking simultaneous mixed choices.
The matrix test must charge the full exterior spectrum of the resulting matrix and must keep the original measure through any power substitution.
Test the strict and equality cases for the product of the two largest singular values of the perturbation.
An encoding that works for every input at equality would prevent that statistic alone from producing the required bound.
