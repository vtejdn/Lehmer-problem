# On Zeros of a Polynomial in a Finite Grid

<a id="overview"></a>
## Unaudited discovery overview

On 29 December 2026 UTC I read the abstract, parts of the introduction including Theorem 1.2 and the comparison with the Schwartz–Zippel lemma in §4 of the [journal edition](#edition).
[Theorem 1.2, p. 312](../../../literature/pdf/BCPS18--journal.pdf#page=3) gives a generalized Alon–Füredi bound for the number of nonzero values on a Cartesian product, incorporating bounds on the degree in each variable as well as total degree.
[Section 4.1](../../../literature/pdf/BCPS18--journal.pdf#page=9) derives the degree bound on the number of zeros using a greedy allocation in the Alon–Füredi estimate.
Section 4.2 also uses induction on the number of variables via the leading coefficient.

<a id="edition"></a>
## Yin's edition and attribution

I obtained the [24-page journal PDF](../../../literature/pdf/BCPS18--journal.pdf) from [Schmitt's publication files](https://community.middlebury.edu/~jschmitt/papers/on_zeros_of_a_polynomial_in_a_finite_grid.pdf).
The printed pages are 310–333.

<a id="grid"></a>
### Different set sizes

I checked [Condition (D), p. 311](../../../literature/pdf/BCPS18--journal.pdf#page=2) and [Theorem 4.2, p. 319](../../../literature/pdf/BCPS18--journal.pdf#page=10).
Distinct elements in each coordinate set must have difference that is not a zero divisor.
This holds over the reals.
Dividing the zero count by the grid size gives total degree divided by the smallest set size as a probability bound.
This identifies the generalized Schwartz–Zippel lemma used with a local proof in [the random columns](../../../claims/Yin_C_G0987_v2.md#construction).
I did not audit the proof of the general Alon–Füredi estimate.
