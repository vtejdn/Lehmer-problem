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
| disposition | active |
| priority | Seek an estimate for the maximum over many independent draws, using the small measure of the entire polynomial. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="sampling"></a>
## One distribution for the circle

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
