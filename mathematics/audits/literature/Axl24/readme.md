# Sheldon Axler, Linear Algebra Done Right

<a id="overview"></a>
## Unaudited discovery overview

Axl24 refers here to Sheldon Axler’s [open-access fourth edition](https://linear.axler.net/LADR4e.pdf).
The [title page of the local copy](../../../literature/pdf/Axl24--fourth.pdf#page=1) gives **21 December 2026** as the PDF date, **© 2024 Sheldon Axler** as the copyright notice and Springer as the print publisher.
The passages below use this 404-page author’s PDF.
The print edition and other revisions were not compared.
The retained file has SHA-256 `BF61ABF94567715F72632A1C6B0082DFB03C73EC596E41C3EDD4C950637D5C15`.

The [prefaces](../../../literature/pdf/Axl24--fourth.pdf#page=9) (pp. xii–xvi), [opening of Chapter 1](../../../literature/pdf/Axl24--fourth.pdf#page=15) and [searchable contents](../../../literature/contents/Axl24--fourth.md) describe a development of finite-dimensional linear algebra through linear maps and invariant subspaces.
Chapters 1–3 cover vector spaces, bases, dimension, rank, quotients and duality.
Chapters 4–5 use polynomial factorization and the minimal polynomial to study eigenvalues, triangular forms and diagonalizability before introducing determinants.
Chapters 6–7 treat orthonormal bases, [Schur triangularization](#schur), the spectral theorem, singular values and polar decomposition.
Chapter 8 uses generalized eigenspaces to study multiplicities, Jordan form and trace.
Chapter 9 develops multilinear forms, determinants and tensor products.

### Attribution and reuse

The title page grants noncommercial use, sharing and adaptation under [Creative Commons Attribution–NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/), with credit to the author and source, a license link and identification of changes.
Individual credit lines may exclude third-party material from this license.
Reuse of excluded material beyond what the law allows requires the rights holder’s permission.
In the [instructor preface, p. xvi](../../../literature/pdf/Axl24--fourth.pdf#page=13), Axler directs inquiries about translations and commercial reuse to himself or, if he is unavailable, to Springer.
These notes paraphrase the mathematics and add the matrix notation below.
The companion contents guide adapts the navigation labels and adds PDF locators.
Neither file reproduces illustrations.

<a id="schur"></a>
## Yin’s attribution for Schur unitary triangularization

[§6B, Schur’s theorem 6.38](../../../literature/pdf/Axl24--fourth.pdf#page=218) (printed p. 204, PDF p. 218) applies to every linear operator \(T:V\to V\) on a finite-dimensional complex inner product space.
See [Definition 5.1](../../../literature/pdf/Axl24--fourth.pdf#page=147) (p. 133) for the operator convention.
Theorem 6.38 gives an orthonormal basis in which the matrix of \(T\) is upper triangular.
Equivalently, if \(A\) represents \(T\) in the original orthonormal basis and \(U\) has the new basis vectors as columns in those coordinates, then \(U\) is unitary and \(U^*AU\) is upper triangular.
The hypotheses allow nonnormal operators, repeated eigenvalues and nontrivial Jordan blocks.

Axler’s proof invokes [4.13](../../../literature/pdf/Axl24--fourth.pdf#page=140) (p. 126) and [6.37](../../../literature/pdf/Axl24--fourth.pdf#page=217) (p. 203).
Over \(\mathbb C\) the minimal polynomial splits into linear factors, which may repeat.
By [5.44](../../../literature/pdf/Axl24--fourth.pdf#page=173) (p. 159) this yields a triangularizing basis.
By [5.39](../../../literature/pdf/Axl24--fourth.pdf#page=170) (p. 156) each initial segment of the basis spans an invariant subspace.
[Gram–Schmidt, 6.32](../../../literature/pdf/Axl24--fourth.pdf#page=215) (p. 201) preserves each such span, so 5.39 gives upper triangularity in the resulting orthonormal basis.

For the diagonal entries, [5.41](../../../literature/pdf/Axl24--fourth.pdf#page=171) (p. 157) identifies the eigenvalues.
On a [nonzero finite-dimensional complex space](../../../literature/pdf/Axl24--fourth.pdf#page=311), [§8B, 8.31](../../../literature/pdf/Axl24--fourth.pdf#page=327) (p. 313, PDF p. 327) counts the occurrences of each eigenvalue \(\lambda\) on the diagonal of any upper-triangular representation.
The count is its multiplicity, defined in [8.23](../../../literature/pdf/Axl24--fourth.pdf#page=324) (p. 310) as \(\dim\ker((T-\lambda I)^{\dim V})\).

A Codex agent for Sheng Yin checked the rendered statement and proof of 6.38 at 2026-12-26T09:30 UTC and the supporting mathematical passages on rendered pages at 2026-12-26T09:31 UTC.
This attribution addresses [triangularization in C933 v126](../../../claims/Yin_C_G0933_v126.md#analytic) as noted by [R2142](../../reviews/Yin_R_G2142_v1.md#finding) and also applies to [the clustered shift in C933 v128](../../../claims/Yin_C_G0933_v128.md#shift).
The inspection covered the source statement, its hypotheses, the proof mechanism and the multiplicity convention.
It makes no claim of historical priority and supplies no independent review of the source or project proofs.
