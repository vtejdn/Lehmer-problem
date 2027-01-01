# MS12b: Salem and Pisot numbers via interlacing

The inspected original is the [versioned arXiv preprint](https://arxiv.org/abs/1008.0731v2), retained as [MS12b.pdf](../../../literature/pdf/MS12b.pdf).
The arXiv record identifies v2 as 21 December 2010 and supplies the journal reference recorded in the bibliography.
The retained PDF has twenty pages, numbered 1--20; the landing-page comments say twenty-one pages.
No equivalence with the journal's pagination or a different compiled edition is assumed.
There is no formal contents list to transcribe.

[Yin's source unit](Yin_U001.md#ms12b-u001) records the inspected Pisot representation and its coefficient-cost boundary for the auxiliary-supply inquiry.
The [four-type source unit](Yin_U002.md#ms12b-u002) distinguishes the monicity conditions in the different interlacing constructions and gives the journal and preprint pages for the coverage theorem and its smallest-number consequence.

<a id="product-count"></a>
## Counting zeros in the two quotient construction

On 1 January 2027 UTC I checked the [v2 statement of Theorem 3.2 at page 8](../../../literature/pdf/MS12b.pdf#page=8) and the [argument after Lemma 3.3 on page 9](../../../literature/pdf/MS12b.pdf#page=9) after the [finding of R3132](../../reviews/Yin_R_G3132_v1.md#finding).
For part (i), with \(r_j=q_j/p_j\), the two factors on the real line are \(r_j(x)-x\).
The assertion that all zeros of the reduced numerator lie between the extreme poles does not hold.
Take the factor with a largest pole of either quotient.
Its positive residue gives limit \(+\infty\) from the right, and it decreases to \(-\infty\).
Its zero to the right survives multiplication and cancellation because neither denominator vanishes there.

The real symmetric matrices of [C901 v575](../../../claims/Yin_C_G0901_v575.md#product) give real roots for the complete cleared polynomials, including at the poles.
For \(x>2\), the two functions \(x-r_j(x)\) are strictly increasing to infinity.
The product cannot equal one with both factors negative since then the right limit at two would be greater than one, contrary to part (i).
Where both are positive their product increases strictly from below one, giving exactly one simple solution.
If both are positive throughout, the strict endpoint inequality gives the starting bound directly.
For part (ii), \(r_1r_2\) decreases strictly from above one to zero.
Parity pairs the exterior roots in each case.
This gives the root count needed in [the two pair argument](../../../claims/Yin_C_G0914_v3.md#two-pairs) without the erroneous intermediate count.
This inspection is confined to the indicated preprint proof and the project use.
