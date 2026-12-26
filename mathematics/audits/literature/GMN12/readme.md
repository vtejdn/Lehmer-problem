# Guàrdia, Montes and Nart on higher Newton polygons

<a id="overview"></a>
## Unaudited discovery overview

The [57-page text](../../../literature/pdf/GMN12--arxiv-v2.pdf) is [arXiv:0807.2620v2](https://arxiv.org/abs/0807.2620v2), dated 31 October 2008.
The [journal article](https://doi.org/10.1090/S0002-9947-2011-05442-5) appeared in volume 364 of Transactions of the American Mathematical Society.
All page numbers here and in the [contents](../../../literature/contents/GMN12--arxiv-v2.md) refer to the preprint.
Public access to the preprint by itself supplies no permission to redistribute the PDF.

The abstract and introduction on pp. 1–2 describe the factorization of polynomials over local fields and the extraction of ramification indices and residue degrees.
Section 1 treats the first Newton polygon relative to a lift of an irreducible factor of the reduction.
The contents on pp. 2–3 locate higher valuations and representatives in §2, further factorizations in §3 and the relation with the index in §4.
I used these passages for discovery.

<a id="criterion"></a>
## Yin's attribution check on a single side of degree one

On 26 December 2026 I checked §1.1 on p. 3, the definitions on pp. 7–8, Theorem 1.15 on pp. 11–12 and [Corollary 1.16 on p. 12](../../../literature/pdf/GMN12--arxiv-v2.pdf#page=12).
The last result bounds the number of irreducible factors attached to a side by its degree and gives irreducibility for degree one.

Take \(K=\mathbb Q_2\), \(\phi=A\) monic of positive degree with irreducible reduction, and \(F=A^b+2H\) with \(b\ge1\), \(\deg H<b\deg A\) and \(\overline A\nmid\overline H\).
The \(A\)-adic expansion of \(H\) has constant digit of valuation zero.
The polygon of \(F\) therefore joins \((0,1)\) to \((b,0)\), and every intermediate finite point has ordinate at least one.
Its only side has degree \(b/b=1\), since the reduced slope is \(-1/b\).
The reduction \(\overline F=\overline A^b\) leaves no other factor, so the criterion gives irreducibility over \(\mathbb Z_2\) and hence over \(\mathbb Q_2\) and \(\mathbb Q\).

This identifies a published form of the criterion behind the [direct proof for the cyclic sum](../../../claims/Yin_C_G0937_v1.md#irreducibility) queried in [R2134](../../reviews/Yin_R_G2134_v1.md#finding).
I make no priority claim and did not audit the original argument or collate editions.
