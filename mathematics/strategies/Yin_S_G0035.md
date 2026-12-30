---
author: Yin
---

# Simultaneous sampling of the terms of a shortest cyclotomic multiple

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether small positive total logarithmic measure permits the same law of coefficient blocks at every angle. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with an arithmetic construction of a common law and envelope in the two-power test or an independent way to use the whole measure. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

<a id="sampling"></a>
## One distribution for the circle

2026-12-27T20:05 UTC.
I accept the [two-power estimate](../claims/Yin_C_G0943_v4.md#statement) after [R2372](../audits/reviews/Yin_R_G2372_v1.md#finding).
Testing each row at the powered roots gives width control after a separate shift, without a common bound for the full polynomial.
This gives a finite comparison in the stated growing range.
The [torsion example](../claims/Yin_C_G0943_v4.md#limits) separates the exact binomial and cyclotomic minima, which are \(4^t\) and \(4\) there.
The example fails the required length hypothesis on the base.
The two zero means at the roots give no simultaneous bound for the [first two costs in (11)](../claims/Yin_C_G0943_v4.md#application).
I pause this strategy at the need for a common law and a common envelope on the actual records.

2026-12-27T19:18 UTC.
The [comparison of minima](../claims/Yin_C_G0943_v3.md#statement) replaces a probability on independent samples by a common envelope and a finite optimization on coefficient weights.
The [growing-size lower bound](../claims/Yin_C_G0943_v3.md#tails) holds on all minimizing completions.
For the [comparison at the roots](../claims/Yin_C_G0943_v3.md#finite) one needs small coefficient mass far from a common exponent on the scale \(d/\mu\).
This holds for the minimum polynomial itself, which need not minimize length over cyclotomic products.
I assign a test of the simultaneous requirements.
Even with that comparison the zero means at the roots still need to yield a bounded upper construction.

2026-12-27T18:57 UTC.
The [sampling obstruction](../claims/Yin_C_G0943_v1.md#statement) holds uniformly for all laws in (5) there, even using just the binomial inequalities (4).
The same proof supplies a legal pointwise law at each fixed angle.
The [geometric sums](../claims/Yin_C_G0943_v2.md#statement) have minimum coefficient length at every root, bounded fixed power means and unbounded sampled maxima for the stated cyclic laws.
Their whole measures grow like the logarithm of the number of pairs of blocks.
This rules out an argument relying only on those power means.
Test an angular envelope using the original small measure, allowing dependence among the chosen exponents and requiring one law for each pair of sample parameters.

On 27 December 2026 UTC a strategy delegate proposed the following test under S1.
Let \(F=PC\) minimize the sum \(\Lambda\) of the absolute integer coefficients among cyclotomic multiples of an original shrinking strict record \(P\).
Here \(C\) may have repeated factors.
Then \(m(F)=m(P)\), and \(\Lambda\to\infty\) by [the gap for a whole polynomial at fixed support](../audits/literature/Dob06/Yin_U001.md#sparse-measure).
For a fixed integer \(1\le s\le\Lambda\), choose a random integral Laurent polynomial \(B\) of length at most \(s\) with coefficientwise mean \(sF/\Lambda\).
Sample \(r\) independent copies.
The quantity to control is
\[
  \int_{\mathbb T}\log\max(1,|B_1|,\ldots,|B_r|)\,d\nu
\]
for circle probability \(\nu\).

The proposed obstruction uses simultaneous clearing of denominators at bounded joint height.
Test whether a common multiple by boundedly many binomials shortens most rows when the probability of a bounded integral exceeds one half.
Then taking the mean would conflict with the minimality of \(F\) at sufficiently large fixed \(s,r\).
The positive construction would need an absolute bound, independent of \(s,r\), exceeded with probability less than one half on a subsequence of every shrinking sequence for each fixed \(s,r\).
The subsequence and the law may depend on these two parameters.
Separate choices of the sampling law at different angles do not give that assertion.

<a id="discrimination"></a>
## Comparing blocks

The [height compression for one pair](../claims/Yin_C_G0147_v199.md#height) alone permits a different denominator for each row.
Investigate one exceptional set of frequencies common to all the sampled rows.
For the opposite inequality retain the small measure of the complete polynomial alongside the actual signed summands.
Test whether an estimate of any fixed power mean survives taking the indicated maximum.
A family of independent geometric sums is a proposed test of the distinction.
It would address the sampling estimate only unless its whole measures are positive and tend to zero.
