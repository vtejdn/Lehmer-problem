# Steven Klee and Matthew T. Stamps, Linear algebraic techniques for spanning tree enumeration

<a id="overview"></a>
## Unaudited discovery overview

This overview uses the opening on p. 1, the section headings and the linear algebra in §2 on pp. 3–4 of [arXiv:1903.04973v2](https://arxiv.org/abs/1903.04973v2).
The paper uses a rank-one change of the Laplacian and the Schur complement to evaluate spanning tree counts.
In Lemma 1 the authors express the determinant after adding an outer product as the tree count times the product of the sums of the two vector entries.
They combine the adjugate formulation of the matrix-tree theorem with the matrix determinant lemma.
The examples include complete graphs, Ferrers graphs and threshold graphs.

<a id="rank-one"></a>
## Yin’s attribution for the change under a transposition

On 27 December 2026 UTC I checked the rendered [p. 4, The Matrix Determinant Lemma](../../../literature/pdf/KS20--arxiv-v2.pdf#page=4), immediately before Lemma 1, for Sheng Yin.
This [preprint](https://arxiv.org/abs/1903.04973v2) dated 16 April 2019 has 13 pages and SHA-256 `b9b7103ff5e98b4a084056700ce6232df556a95a827aa83671c70e2854552dd4`.
The [journal article](https://doi.org/10.1080/00029890.2020.1708171) has separate pagination and was not collated.

For [C933 v190, (19)](../../../claims/Yin_C_G0933_v190.md#swaps), take the invertible real matrix \(M=\Pi^\top A-I\) and put both column vectors equal to \(u=e_i-e_j\).
Factoring out \(\det M\) leaves \(1+u^\top M^{-1}u\).
The resulting determinant may vanish.
The local proof expands in columns and then takes absolute values.
This is formula attribution only.
The source also states the adjugate form without the invertibility assumption and points to §0.8.5 of its item 9.
That reference and the spanning tree arguments were not audited.
