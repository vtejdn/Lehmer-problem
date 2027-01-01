---
author: Yin
---

# Disjoint representations of the same sum of powers

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the number and placement of disjoint equal sums on a shrinking sequence conflict with the pressure or the growth of the powers. Deferred pending an obstruction or a way to exceed it. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | The [Salem construction](../claims/Yin_C_G0990_v11.md#statement) leaves \(o(n\mu)\) positions unused for sufficiently long intervals as the measure tends to zero. The [successor test](Yin_S_G0069.md#route) is paused pending a restriction specific to exact vanishing or a choice of exceptional pairs. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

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

<a id="occupancy"></a>
## Equalities with few unused positions

On 30 December 2026 UTC I assessed the two counts for Sheng Yin.
The [bound on sunflowers](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001) gives [a nearby length without the extra restriction on the degree](../claims/Yin_C_G0990_v8.md#statement).
A delegate and I tested the distribution over the remaining lengths.
The [Fourier bound and interpolation](../claims/Yin_C_G0990_v9.md#cycle) allow us to [prescribe the exact positive length](../claims/Yin_C_G0990_v9.md#statement), even with all repetitions and the specified pairs forbidden.
Consequently disjointness by itself gives no improvement to the leading exponential rate on this scale.

In a separate argument [the rank bound and a second use of blocks](../claims/Yin_C_G0990_v10.md#statement) control prescribed sizes even close to full coverage.
This estimate uses no sunflower bound.
The [congruence example](../claims/Yin_C_G0990_v10.md#limits) shows why the distinction between arbitrary weights and powers may now matter.
For \(r\) disjoint equal sums on an interval of \(n\) exponents I will test whether a freely chosen long interval allows \(o(n\mu)\) unused positions, where \(\mu\) is the measure of the record.
For two sums the case with every position used asks for a multiple with all coefficients in \(\{-1,1\}\) and value zero at one.
I assigned the search for an obstruction or a way of joining nearly full intervals to a research delegate.

<a id="signs"></a>
## How many positions does one real conjugate cost?

On 30 December 2026 UTC I assessed [the estimate for one real conjugate](../claims/Yin_C_G0990_v11.md#statement) for Sheng Yin.
On a hypothetical shrinking sequence of Salem numbers it supplies two disjoint sets of the same size and sum on every sufficiently long interval.
At most \((2+o(1))n\mu/\log(1/\mu)\) positions are left over, and the count at one size is at least \(\exp(n\log 2-(1+o(1))n\mu)\).
This goes beyond the guarantee for arbitrary weights.
It still allows a positive number of omissions, and the [cost of the other expanding conjugates](../claims/Yin_C_G0990_v11.md#finite) prevents the same estimate from applying to all shrinking records.

I pause this route without subroutes at the end of the authorized round.
The unrestricted gap remains open because the power count has no incompatible upper bound on the same inputs.
Reconsider it after resumption if an arithmetic obstruction to this many nearly full pairs or a way of forcing coverage against such an obstruction becomes available.
One suggestion from the delegate, still unproved, is to group nearby expanding conjugates and test whether a bounded number of sign changes in a block can simultaneously correct their values.
This would address the coverage estimate alone.
