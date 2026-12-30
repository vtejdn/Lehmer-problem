---
author: Yin
---

# Clearing denominators in the trace of a cyclic matrix product

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded cyclic-matrix-product trace subroute whose orbit-sum denominator bounds (C985v1 to v8) are absorbed into [S41](Yin_S_G0041.md#route). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S41](Yin_S_G0041.md#route); retain this record for historical anchors and evidence links. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="cycle"></a>
## Can the trace be integral before a target polynomial is specified?

2026-12-30 UTC: Absorbed into [S41](Yin_S_G0041.md#route), consolidating cyclic matrix-product trace denominator obstructions with bordered integral pencils.

On 29 December 2026 UTC I opened this construction for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed taking the trace of a cyclic product of matrices
\[
           L(a_i,z)=\begin{pmatrix}1&a_i z\\ a_i& z\end{pmatrix}.
\]
Take one parameter just below \(-1\) and all the others strictly between \(-1\) and \(1\).
Varying the exceptional parameter gives a candidate [interval with all roots on the circle](../claims/Yin_C_G0980_v9.md#interval) from [the study of reciprocal sums](Yin_S_G0058.md#intervals).
A negative value at one would give an exterior root.
The new step would be to select the entries so that cyclic symmetry and the cancellation of terms at each denominator give integral coefficients directly.

The delegate proposed opposite residues at positions reflected about a denominator.
The first test suggests that such congruences may force too many individual sums over the dihedral group to be integers.
I will compare them with the conditions on the trace coefficients, especially when another matrix becomes singular at the same prime.
In parallel I will test whether a constraint on separate sums still leaves room for small positive measures at composite lengths.
A construction must make the whole trace integral and retain the interval bound for every exterior root.

<a id="separate"></a>
## How much cancellation must survive grouping?

On 29 December 2026 UTC I tested the construction in both directions.
For a [single denominator at a place](../claims/Yin_C_G0985_v2.md#local) the trace test can lose precision at each reflected pair.
A delegate found [two lists of length five](../claims/Yin_C_G0985_v2.md#sharp) with integral traces and fractional sums for separate orbits.
Thus the [reflection congruences](../claims/Yin_C_G0985_v1.md#reflection) omit possible cancellations.
At a negative value at one [separately integral orbit sums](../claims/Yin_C_G0985_v3.md#statement) already prevent the exceptional parameter from approaching the endpoint, even at composite lengths.

For a real reciprocal target the [exact range](../claims/Yin_C_G0985_v4.md#statement) of the exceptional parameter is determined by the total measure.
Allowing one ordinary entry of absolute value one gives a [rational formulation of the full problem](../claims/Yin_C_G0985_v5.md#test).
Here we can keep all parameters nonzero, even for prescribed exceptional parameter and prime length.
I proved an [exponential denominator bound](../claims/Yin_C_G0985_v6.md#statement) at prime length, using only the two highest even levels separately and one symmetric sum per remaining high degree.
The sign at one can be either positive or negative.

For arbitrary lengths a delegate showed that [high degrees alone](../claims/Yin_C_G0985_v7.md#statement) impose an exponential cost in the squared mass of the list under the stated endpoint restrictions.
I used [a second moment over all orbit sums](../claims/Yin_C_G0985_v8.md#statement) to bound the sum of absolute coefficients of the output even when that mass stays bounded.
For an integral trace with nonzero value at one and at most one ordinary endpoint, the positive logarithmic measure is bounded below by an inverse power of twice the common denominator.
This applies in particular to [the denominator of the two-point sums](../claims/Yin_C_G0985_v2.md#budget) in the two fields with the indicated coprimality.

I am pausing this strategy.
The rational representation gives no uniform control of the separate sums before grouping.
The remaining construction would need to arrange the cancellations of those large denominators and retain the disk root count without starting with a target of small positive measure.
I would resume for a mechanism achieving that combination or bounding the cancellations for general targets.
