---
author: Yin
---

# Faber polynomials and the Grunsky inequality

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I inspected Beckermann and Stylianopoulos, [arXiv 1606.00553v2](https://arxiv.org/abs/1606.00553v2), revised 6 July 2016, in the [retained 22-page version](../../../literature/pdf/BS16.pdf).
The abstract and §1 connect the Bergman orthogonal polynomials of a bounded simply connected domain with the matrix of Grunsky coefficients of an exterior map.
They use polynomial parts of powers of the exterior coordinate and estimates for the columns of the normalized matrix.
For example [Theorem 1.1 on p. 4](../../../literature/pdf/BS16.pdf#page=4) assumes a quasiconformal boundary and a power bound on the squared column norms for a uniform asymptotic estimate on compact subsets of the exterior.
I used [pp. 1–2](../../../literature/pdf/BS16.pdf#page=2) for the normalization and p. 21 for the attribution below.
I did not audit the asymptotic results.

<a id="grunsky"></a>
## Matrix normalization

Given the exterior map \(\psi\) on the exterior of the unit disk, the Faber polynomial of order \(h\) is the polynomial part of the \(h\)-th power of its inverse at infinity.
In [p. 2, (1.1)–(1.3)](../../../literature/pdf/BS16.pdf#page=2) the coefficient at index \(-k\) after composition with \(\psi\) is \(h b_{h,k}\).
The normalized matrix entry with indices \(h-1,k-1\) is \(\sqrt{hk}\,b_{h,k}\).
The bound on the squared norm for every finitely supported input is the strong Grunsky inequality, attributed there to [reference 20](../../../literature/pdf/BS16.pdf#page=21), Pommerenke, *Univalent Functions*, Theorem 3.1.
This last book locator is reported by the article and was not checked in the book.

For a map initially defined outside radius \(R\), use \(\psi(rz)/r\) with \(r>R\) so the boundary is regular.
The Faber polynomials are then \(r^{-h}T_h(rX)\), where \(T_h\) are the original polynomial parts.
If \(c_{hk}\) denotes the original coefficient at \(-k\), the normalized entry is \(\sqrt{k/h}\,r^{-h-k}c_{hk}\).
Taking the limit at \(R\) for any finite section gives the normalization used in [the critical value test](../../../claims/Yin_C_G1022_v2.md#operator).
The project proof supplies this inequality directly from the weighted area integral.
