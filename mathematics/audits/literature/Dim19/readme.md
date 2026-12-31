# Dimitrov on the Schinzel–Zassenhaus conjecture

<a id="overview"></a>
## Unaudited discovery overview

The [retained preprint](https://arxiv.org/abs/1912.12545v1) of 28 December 2019 treats the house of an algebraic integer by an algebraization argument and a congruence at one prime.
It includes a relative formulation over the compositum of the abelian and totally \(p\)-adic extensions of the rationals.
I checked the introduction, [Theorems 1 and 2](../../../literature/pdf/Dim19.pdf#page=1), the argument on pages 16 and 17 and the normalization in Theorem 9 on 31 December 2026 UTC.
The retained version has SHA-256 `c8a3798fe62e565838e7c4abf03e61f6c97b6801c75eff33bf7957da8def73ee`.
The [Annals record](https://annals.math.princeton.edu/articles/22975) lists a revision of 11 June 2026 accepted on 27 August 2026.
The observations on the preprint below carry no conclusion about changes in that revision.
I did not perform a full proof audit.

<a id="relative"></a>
## Relative degree and height

The [absolute house comparison](../Smy08/Yin_U001.md#smy08-house) uses Theorem 1.
Theorem 2 on [page 2](../../../literature/pdf/Dim19.pdf#page=2) specifies irreducibility over the indicated infinite compositum and degree \(n>1\).
Its archimedean sum takes one maximum per embedding of the coefficient field.
Theorem 9 on [pages 22 and 23](../../../literature/pdf/Dim19.pdf#page=22) concerns absolute Weil height.

There is a normalization issue in the last display of the proof on [page 23](../../../literature/pdf/Dim19.pdf#page=23) of v1.
Let \(P\) be irreducible of degree \(n\) over the number field \(K\), let \(\alpha\) be a root, and let \(F\) be the primitive integral polynomial proportional to \(N_{K/\mathbb Q}P\).
If \(f\) is the primitive minimal polynomial of \(\alpha\) over the rationals, every rational conjugate occurs in \(F\) with multiplicity \([K(\alpha):\mathbb Q(\alpha)]\).
Indeed the factors over the embeddings of \(K\) enumerate all embeddings of \(K(\alpha)\) once.
Consequently \(F=\pm f^{[K(\alpha):\mathbb Q(\alpha)]}\).
With the [total logarithmic measure](../Den09/Yin_U001.md#root-formula-scope), this gives
\[
  \frac{m(F)}{[K:\mathbb Q]}
   =\frac{\log c_{P/K}+\sum_\sigma\sum_{\sigma(P)(\beta)=0}
                  \log^+|\beta|}{[K:\mathbb Q]}
   =n\,h(\alpha).
\]
In particular the right normalization for the absolute height divides that expression by \(n\).
Replacing each maximum by a sum and making this division explains the second power of \(n\) in a height bound obtained from a maximum bound of order \(1/n\).
The passage also requires the hypotheses of the relevant case of Theorem 2, and the degree one case needs a separate argument.
I make no inference here that the inequalities of Theorem 9 are false.
The [relative lower bound used in the characteristic polynomial calculation](../AD07/Yin_U001.md#rational-base) has a separate source.
