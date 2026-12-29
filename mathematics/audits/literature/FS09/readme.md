# Analytic combinatorics

<a id="overview"></a>
## Unaudited discovery overview

Flajolet and Sedgewick use generating functions to study counting problems and the distributions of parameters in combinatorial structures.
Chapter VI explains how behavior near the singularities of a generating function controls its coefficients.

<a id="edition"></a>
## Yin's edition and use

On 29 December 2026 UTC I checked the title, edition notice, [Theorem VI.14 and the example on printed pp. 436–437](../../../literature/pdf/FS09--author.pdf#page=452) in the [authors' electronic edition of 26 June 2009](https://algo.inria.fr/flajolet/Publications/book.pdf).
This file has 826 pages.
The research delegate first located those printed pages in the [Princeton copy](https://ac.cs.princeton.edu/home/AC.pdf#page=450) with different PDF pagination.
I used this passage for attribution of Darboux's method in [the coefficient estimate](../../../claims/Yin_C_G0966_v2.md#expansion), which gives its own proof.
The theorem bounds coefficients after a smooth remainder has been obtained on the convergence circle.
As noted in the [independent reading](../../reviews/Yin_R_G2593_v1.md#finding), the last sentence of the proof on p. 436 gives \(o(n^k)\) while (77) gives \(o(n^{-k})\).
The factor \(n^{-k}\) comes from integration by parts in the preceding display.
The example illustrates the subtraction of singular terms before applying this bound.
I did not check the other transfer results or applications.
