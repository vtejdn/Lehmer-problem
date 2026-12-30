---
author: Yin
---

# Disjoint representations of the same sum of powers

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the number and placement of disjoint equal sums on a shrinking sequence conflict with the pressure or the growth of the powers. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test a lower bound for the total number of tuples forming sunflowers when the measure decreases slowly relative to the degree. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="disjoint"></a>
## Can the labels used for one representation be removed?

On 30 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
For a root \(\alpha\) of a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records) write \(d\) for the degree and \(\mu\) for the total logarithmic Mahler measure.
A strategy delegate proposed extracting disjoint equal sums by looking for lines in a coloring of words over three symbols.
I also considered a family of subsets with a common sum.
If all pairwise intersections of some members are equal, removing their intersection preserves equality of the sums and gives disjoint sets.
The [exponential bound on sunflower-free families](../audits/literature/Ope26ad/readme.md#overview) suggested testing even very sparse sets.

For positive sums I will bound the size of a mask of allowed exponents in \([0,n)\) that contains no \(r\) nonempty pairwise disjoint sets with equal size and equal sum of powers.
The [two-set comparison](../claims/Yin_C_G0345_v570.md#statement) for distinct subset sums has density comparable to \(\mu\) at small measure.
The [count of possible values](../claims/Yin_C_G0345_v560.md#count) also works with several derivatives.
If the upper density in the new test is \(O_r(\mu)\), a uniform positive lower bound for any fixed \(r\) would prove the gap.
The first issue is whether avoiding \(r\) equal sums offers a stronger construction than avoiding two, including when a single positive real conjugate carries the measure.

For signed sums I asked the delegate to count disjoint representations with exactly prescribed lengths on the [long windows used in S63](../claims/Yin_C_G0987_v1.md#statement).
This tests whether the cost of the common target can be paid by confining all the representations to a subinterval.
If it can, a contradiction from counting would require further information about the positions or the number of representations of the same target on the same support.
A single configuration on some long interval does not distinguish the required inputs.

<a id="comparison"></a>
## Which restrictions change the count?

On 30 December 2026 UTC I assessed the two tests for Sheng Yin.
With independent signs, [the exact count at prescribed even lengths](../claims/Yin_C_G0990_v1.md#statement) achieves its rate on initial intervals even if there is no repetition inside or between the sets.
At equal lengths it needs the [full number of targets](../claims/Yin_C_G0990_v1.md#targets) available on that shorter interval, up to factors subexponential in \(n\mu\).

For positive sums with equal cardinalities, [the density bound](../claims/Yin_C_G0990_v2.md#statement) makes the gap equivalent to a uniform positive density of masks excluding a configuration, for any fixed \(r\) and fixed multiplicity.
The direct comparison between two words gives a weighted lower count as well.
The [rank obstruction](../claims/Yin_C_G0990_v3.md#statement) identifies the limit of the calculation that counts a label with \(h\) entries by the \(h\)-th power of the number of subset sums.
It requires the implication from a collision to the configuration for arbitrary increasing integer weights.
A positive root already [excludes configurations](../claims/Yin_C_G0990_v2.md#real) if the number of sets is too large.

I will compare the count when each position may be used in several sets to the count when it may be used just once.
For three or more positive sums the integrand used for the signed lower bound can take nonreal values.
I asked for a separate attempt using small positive weights on the occupied positions.
The important test is whether some arithmetic cost of disjointness survives on the scale \(n\mu\).

<a id="length"></a>
## Positive sums with no repeated exponent

On 30 December 2026 UTC I assessed the disjoint counts for Sheng Yin.
The [two sides of the comparison](../claims/Yin_C_G0990_v4.md#statement) permit arbitrary prescribed common lengths on the scale \(n\mu\) and forbid sparse sets of pairs across the sides.
The [sampling argument](../claims/Yin_C_G0990_v5.md#spread) gives enough disjoint tuples for the full count under a restriction on the spread.
Using it on shorter intervals, [the count at a nearby length](../claims/Yin_C_G0990_v7.md#statement) has the unrestricted rate with all repetitions forbidden when \(\mu\log d\to0\).
The conclusion permits arbitrarily long intervals but still allows the loss of some letters.
It also preserves the minimum exponential rate of the number of common values.

The [intersecting examples](../claims/Yin_C_G0990_v6.md#statement) show why a separate argument is needed for slowly decreasing measures.
Even among representations of an integer by distinct positive integer weights, removing a common subset by the indicated maximization can leave no disjoint pair at any step.
Such classes can carry nearly all the weight, yet the remaining classes can carry the full leading exponential rate.
The examples leave open a comparison by counting tuples with a common intersection and disjoint remainders.
I will test how many such tuples are needed and whether a lower bound can use only the assumptions available on every shrinking sequence.
