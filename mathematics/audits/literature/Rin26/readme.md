# Small Mahler measures and the sharp Schinzel–Zassenhaus bound

<a id="overview"></a>
## Unaudited discovery overview

Stefan Ringer studies height bounds, joint cyclotomic completion, counting, Salem numbers and Galois restrictions.
Chapter IV connects simultaneous short multiples with the height of a coprime tuple.
Chapter V uses power sums to estimate the number of integer polynomials of bounded measure.
Theorem V.1.1 on page 122 distinguishes all polynomials from primitive irreducibles and includes a shrinking logarithmic measure bound for the latter.
Theorem V.7.1 on page 125 allows the multiplicative measure bound to grow.

<a id="edition"></a>
## Yin's edition and use

On 28 December 2026 UTC I checked the [Hexagon record](https://hexagonmath.org/2612.06106v1) and the [version 1 PDF](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=1).
Both identify preprint 2612.06106v1 of 22 December 2026.
The [original download](https://hexagonmath.org/pdf/2612.06106v1) has 192 pages and SHA-256 `3d87d76caf3a3865302974bac58206b023d8be5c346e8e612a6453fab04cefe6`.
The record attributes the development of the proofs and most of the text to AI systems under the contributor's direction.
It reports no human understanding of the proofs.

<a id="count"></a>
## Prediction and counting

I read [pages 122–125](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=122) to compare the range of the count and the prediction method.
For fixed multiplicative measure bound \(B\ge1\) the stated logarithmic order is \(\sqrt d\) through degree \(d\), including arbitrary leading coefficients and repeated factors.
The irreducible estimate uses the resultant to control inner products and a projection bound to restrict initial energies outside an exceptional family.
Section V.4 reflects the exterior roots, multiplies the true trace series by an analytic function of constant boundary modulus and uses regularized least squares for prediction.
The lattice code works on dyadic blocks.
The general statement also uses factorization and a lower bound for positive measures.
These observations concern the argument in that edition.
I have not certified the chapter as a theorem dependency.

<a id="completion"></a>
## Simultaneous completion and a distance to cyclotomic factors

I read the statement of Theorem IV.1.1 on [page 96](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=96), the convolution and rounding argument on pages 96–97 and the criterion of Corollary IV.5.1 on [pages 98–99](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=98).
For fixed tuple size and bounded joint height the theorem asserts a common multiplier of measure one giving bounded coefficient sum, assuming coprimality over the rational Laurent ring.
For a pair the logarithm of the joint height there differs from the integral of the logarithm of the larger modulus by at most \((\log 2)/2\).
The [trace criterion on pages 101–102](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=101) formulates completion for bounded-measure inputs without cyclotomic factors in terms of the squared norm after rounding the Euler coordinates.
These comparisons concern the stated qualitative criteria.
I did not verify all the steps removing common factors or use these theorems as premises of the quantitative argument.
These are leads for testing the cost of a short multiple.
This selection does not assess the results on the house, the computer-assisted arguments or the preprint as a whole.

<a id="fields"></a>
## Power substitutions and radical extensions

I checked [pages 186–187](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=186) for the scope of Corollary X.1.4.
For algebraic numbers of infinite order expressible by radicals over the rationals it states finiteness of the possible primitive minimal polynomials at bounded measure after removing power substitutions.
This is a comparison at the rational base.
I have not audited the proof or imported the result as a premise.

<a id="obstacle"></a>
## Directional energy

Theorem I.1.1 on [page 7](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=7) assumes Newton dimension at least two and irreducibility over the rationals.
I read the density and mixed resultant argument on pages 7–8, the statement and use of the rectangular determinant bound on [pages 10–11](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=10) and the energy comparison and variable smoothing arguments on [pages 12–14](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=12).
The rotation in Section I.2.2 uses a second covector that annihilates an extremal support difference and still has positive width.
No such covector is available in one dimension.
Lemmas I.2.6 and I.2.7 concern a single circle and suggest a comparison with finite Gram determinants.
These are method and statement locators.
I have not certified the matrix determinant estimates or either main theorem of Chapter I.

<a id="positive"></a>
## Positive kernels and expansive polynomials

I checked [Section VIII.1.6, pp. 167–168](../../../literature/pdf/Rin26--hexagon-v1.pdf#page=167) in the same edition on 28 December 2026 UTC.
Theorem VIII.1.8 on page 167 defines two indices for Salem numbers, one by expansive polynomials and the other by positive semidefinite integer data with a real exponential subtracted.
It compares the indices on bounded intervals and states a logarithmic lower bound for the expansive index as the Salem number approaches one.
The moment representation and the second difference in (VIII.1.3) on page 168 suggest a comparison with the integral displacement representation in [C904 v78](../../claims/Yin_C_G0904_v78.md#moments).
I checked the definitions and the comparison of the formulas.
I do not use the theorem or its proof as a premise.
