# Introduction to representation theory

<a id="overview"></a>
## Unaudited discovery overview

This overview uses the title page, [contents](../../../literature/contents/EGHLSVY11--author.md), introduction on pp. 1–3 and §4.7 on p. 70 of the [author copy](https://math.mit.edu/~etingof/representationtheorybook.pdf) for EGHLSVY11.
The introduction starts from symmetry in linear spaces and the factorization of the determinant attached to a finite group.
Chapters 2 and 3 give the algebraic background and general results on representations.
Chapters 4 and 5 develop finite group representations, characters and matrix elements, including the use of averaging to project onto the invariant vectors.
Chapters 6 through 9 cover quivers, categories, homological algebra and the structure of finite dimensional algebras.

<a id="matrices"></a>
## Yin’s attribution for orthogonality of matrix elements

On 27 December 2026 UTC I checked the rendered [p. 70, Proposition 4.7.1 (i)–(ii)](../../../literature/pdf/EGHLSVY11--author.pdf#page=78), PDF p. 78, for Sheng Yin.
The retained author copy has 236 pages and SHA-256 `6ecd809a32ec277a72785868ad1adc9e4cd2ee7d361a9a84fa40af34f56464cf`.
For irreducible complex representations of a finite group with invariant Hermitian products, take matrix entries in orthonormal bases.
The inner product of functions on the group uses its uniform probability.
Entries of inequivalent representations are orthogonal.
Within one representation different positions are orthogonal and each squared norm is the reciprocal of the dimension.

The [exterior powers in C933 v190, (7)](../../../claims/Yin_C_G0933_v190.md#orthogonality) have real entries, so complex conjugation leaves the sampled functions unchanged.
The commutant calculation there also works over \(\mathbb C\), since a commuting complex matrix has real and imaginary parts commuting with every real representation matrix.
An invariant subspace for the complexified unitary representation gives a commuting orthogonal projection.
Thus the scalar commutant implies irreducibility.
The sum of transpositions separates the different exterior degrees.
Each dimension is \(\binom{d-1}{r}\), with the index order transposed if entries are written with the input index first.
The local proof derives the averaging formula directly.
This source check is for attribution and does not audit the textbook proof.
