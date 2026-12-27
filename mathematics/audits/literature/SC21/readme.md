# Scarlett and Cevher on Fano's inequality

<a id="overview"></a>
## Unaudited discovery overview

On 27 December 2026 UTC I checked the [Cambridge chapter record](https://doi.org/10.1017/9781108616799.017) and the [author preprint](https://arxiv.org/abs/1901.00555v3).
The 2021 chapter is part of *Information-Theoretic Methods in Data Science*, pp. 487–528.
The [retained preprint](../../../literature/pdf/SC21--arxiv-v3.pdf#page=1) has 46 pages and is dated 25 November 2019.
It has its own [section numbering and page labels](../../../literature/contents/SC21--arxiv-v3.md).
I checked the title, abstract, contents and the end of §2.1 on pp. 8–9, including the rendered statement on p. 9.
The survey relates estimation to tests of finitely many hypotheses, bounds mutual information, and treats both discrete and continuous applications.
I did not compare the publisher's mathematical text or audit the appendix proofs.

<a id="finite"></a>
## Error probability on a finite alphabet

With the [error event in (5), p. 8](../../../literature/pdf/SC21--arxiv-v3.pdf#page=8), [Theorem 1, (6), p. 9](../../../literature/pdf/SC21--arxiv-v3.pdf#page=9) bounds the conditional entropy of a finite label given its estimate.
If they use the same alphabet of size \(M\ge2\) and disagree with probability \(e\), the bound is \(h(e)+e\log(M-1)\) with binary entropy \(h\) in the same units.
Uniformity of the label is not required for (6).
When the estimate is a function of a larger observation, conditioning on that observation can only reduce the entropy.
Counting all \(M\) labels in the error case gives the slightly weaker bound used for recovering a truncated residue.
The case \(M=1\) has zero conditional entropy directly.
