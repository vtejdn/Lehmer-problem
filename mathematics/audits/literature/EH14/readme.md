# Rényi divergence and Kullback–Leibler divergence

<a id="overview"></a>
## Unaudited discovery overview

On 27 December 2026 UTC I read the title, abstract opening and selected definitions in §I of [van Erven and Harremoës, arXiv:1206.2459v2](https://arxiv.org/abs/1206.2459v2).
The [retained preprint](../../../literature/pdf/EH14--arxiv-v2.pdf#page=1) has 24 pages and the arXiv stamp is dated 24 April 2014.
The running head is a template and does not identify the publication date.
The article treats the dependence of divergence on its order and comparisons with other distances.
This check concerns an attribution in the preprint, with no comparison to the published edition or proof audit.

<a id="hellinger"></a>
## Hellinger normalization

I checked [§I.B, p. 2, (5)–(8)](../../../literature/pdf/EH14--arxiv-v2.pdf#page=2) in the extracted text and on the rendered page.
In the finite alphabet comparison the squared Hellinger distance is the sum of squared differences of square roots.
For two probability vectors with affinity \(\rho\) this equals \(2(1-\rho)\).
Formula (5) identifies the divergence of order one half as \(-2\log\rho\).
The first two inequalities in (7) bound the squared distance above by the divergence of order one, using natural logarithms.
The countable comparison in the local argument is proved there directly.
