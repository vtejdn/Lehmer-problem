---
author: Yin
---

# A fixed-prime criterion for adelic tensor comparison

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I inspected Jeremy Rodgers's [Zenodo v1, 15 December 2026](https://doi.org/10.5281/zenodo.25228539) from the [author's PDF](https://www.everythingequation.com/publications/research-editions/fixed-prime.pdf).
The [retained 58-page PDF](../../../literature/pdf/Rod26.pdf) has SHA-256 `5793cf610748c1f9421eafe4175374b0d6bc29db93579967bb2299e213862a3a`.
Its title, DOI, author and file checksum agree with the Zenodo release.
The paper studies a criterion for approximation by cheaper tensors over the rationals, a simultaneous extension over number fields and a realization by measured subspaces.
I inspected the abstract, the definitions on pp. 4–5 and 9, the statements and selected arguments indicated below, and the remaining question on p. 57.
This is a comparison of methods and attributions with [Paper I of the arithmetic tensor curve](../Ope26af/readme.md#price).
It does not check the full proof sequence, the sharp entropy estimates or the later lattice constructions.

<a id="criterion"></a>
## What one prime can test

In [(2.1)–(2.3), p. 4](../../../literature/pdf/Rod26.pdf#page=4), the real function on nonzero rational tensors is nonnegative, invariant under the stated changes of format and scalar, additive on products and zero at zero width.
At positive planar width \(G\), \(R_H=\exp(H/G)\) is subadditive under ordinary sums.
The local residual exponent \(c_v\) uses the log of the error norm itself, divided by the power, with a fixed positive saving per copy in \(H\).
The definition takes a lower limit over powers before the discount decreases to zero.
Thus a relative rate corresponds to subtracting that exponent from the log of the input norm.
The required rational product inequality is \(\sum_v c_v\ge0\), interpreted through the finite lists in (2.3).

[Theorem 2.2, p. 5](../../../literature/pdf/Rod26.pdf#page=5) formulates its equivalent test at one fixed prime and every depth.
For integral \(X,B\) congruent modulo \(p^J\) and \(1\le\|X\|_2<p^J\), the discussion after (2.6) uses \(z^\delta\le1+(1+z)R_H(B)/R_H(X)\) for \(z>1\), where \(\delta=1-\log\|X\|_2/(J\log p)\).
Taking \(p=2,\ z=3,\ \|X\|_2<2^{J-1}\) gives the factor \(4J\) of Paper I since \(3^{1/J}-1>1/J\).
[Theorem 3.3, p. 10](../../../literature/pdf/Rod26.pdf#page=10) uses the extra geometric requirements of Definition 3.1, including point maps and dilation, for its simultaneous extension statement.
[Section 14, p. 57](../../../literature/pdf/Rod26.pdf#page=57) asks for an intrinsic reason for a positive retained fraction in the congruence test, uniformly in dimensions and depths at fixed relative margin.

<a id="trace"></a>
## Selecting a conjugate price

[Lemma 4.4, pp. 15–16](../../../literature/pdf/Rod26.pdf#page=15) recovers a tagged direct sum from traces by an invertible matrix of conjugate basis elements.
To separate the distinct conjugate functions on a finite Galois field it takes one witness for each pair and chooses positive integer powers avoiding a finite list of linear equalities.
I checked the latter argument through the choice of a maximizing conjugate on p. 16.
[Proposition 4.5 and Theorem 4.6, pp. 16–17](../../../literature/pdf/Rod26.pdf#page=16) address the ambiguity of extensions and the sum of residual exponents with independent shared labels as in [(3.5), p. 12](../../../literature/pdf/Rod26.pdf#page=12).
The latter contribution is one half the logarithm of the product of their alphabet sizes.
The listed labels are separate tensor factors.
A permutation coupling two input registers need not be presented as a product of those labels in the original bases.
The proof on p. 17 uses units at a finite set of places for balancing.
Paper I instead uses an ideal multiplier before taking traces.
