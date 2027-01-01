# Ope26i: Euclidean geometry in the asymptotic spectrum of tensors

Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 379, dated 24 November 2026 (86 printed/PDF pages).
Fixed upstream source directory at commit `0a7d702ba75db81ba09de7600adeefcd637588c1`: [Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026); [retained PDF](../../../literature/pdf/Ope26i.pdf).

This work introduces placed tensors over arbitrary fields with legs assigned to sites in a real Hilbert space, characterizing compatible logarithmic spectral costs on shared-index GHZ diagonals by the normalized mean width of their convex hull (half-perimeter in the Euclidean plane, Theorems 1.1 and 5.3) and establishing joint convexity in site positions via exterior-algebra wire splittings (Lemma 3.2 and Proposition 3.3).
Associated Lean code is outside default source-audit scope and has not been inspected.

<a id="plane"></a>
## Yin's checks for a finite set of planar sites

The [geometric argument](Yin_U001.md#ope26i-u001) gives prices for shared labels on points, segments, triangles and rectangles over an algebraic closure of the two-element field.
The existence argument uses [routing and approximation](Yin_U002.md#ope26i-u002), [exact network compression](Yin_U003.md#ope26i-u003) and [the final contradiction](Yin_U004.md#ope26i-u004) under the assumption that the largest spectral flat has dimension one.

<a id="copying"></a>
## Copying a label that is already shared

On 1 January 2027 UTC I inspected [Proposition 5.2 on pp. 23–24](../../../literature/pdf/Ope26i.pdf#page=23) for the application to perturbed arrays.
For a tensor supported on equal marked indices on a finite set of sites, the proposition bounds the price increase for a new copy by the increment in the price of a shared bit times the binary logarithm of the alphabet size.
Equivalently one can use the cost per unit of natural logarithm with the natural logarithm of the alphabet size.
In the proof the additional shared label pays for coefficient extraction imposing an integer relation.
Two specializations with quadratic weights preserve the copied label and leave an independent shared label at the original sites.
Taking powers removes the constant factor in the size of the new alphabet.
The nonnegativity in the first specialization uses agreement of the original labels.
The argument supplies no bound on the Euclidean or maximum norm of the resulting operation on arbitrary unmatched coefficients.
This inspection isolates the support condition and the mechanism.
It adds no acceptance of statements on perturbed arrays to the earlier source units.
