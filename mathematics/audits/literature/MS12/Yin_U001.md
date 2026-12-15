---
author: Yin
---

<a id="ms12-u001"></a>
# MS12-U001: exact symmetric integer matrix gap, finite spectrum and excluded measure

## Source and inspection

[Source and edition notes](readme.md).

Source edition: Retained arXiv:0907.0371v1,2 July2009,30 pages; original2026-10-06 inspection retained below, no new PDF acquisition or version comparison.

Passages: Definitions p.1, Corollary2 p.3, Theorem4 p.4, Table2 and explicit Q/P example p.5, block decomposition p.6.

Inspection: Original coordinating-agent text reading for Yin2026-10-06 and page5 render/visual inspection; statement/applicability acceptance only, not a graph-classification or underlying computational proof audit.


## Complete retained source account

Coordinating AI for Yin, 2026-10-06.
Inspected retained arXiv v1: definitions p.1; Corollary2 p.3; Theorem4 p.4; Table2 and the explicit polynomial example p.5; block decomposition p.6.
Page5 was rendered and visually checked.
This is statement/applicability acceptance, not a classification-proof audit.

For integer symmetric A, its measure means M(z^dim(A) det((z+z^-1)I-A)).
Corollary2 gives the gap at Lehmer's number lambda_0.
Theorem4 lists exactly sixteen nontrivial values below 1.3 for indecomposable A.
Page5 explicitly excludes the measure of P=z^14-z^12+z^7-z^2+1 from that list, using Q=x^7-8x^5+19x^3-12x+1.
The graph classification and exact computations underlying the list remain external accepted results; they were not independently rerun.
Rounded table entries are not adopted as new exact constants.

The local consumer treats arbitrary block decompositions and extra characteristic factors separately.
No assertion that every totally real integer has an entropy-preserving symmetric realization is accepted, and no Estes realization theorem is needed for the counterargument.

The exact finite catalogue, its explicit exclusion and the gap are accepted external inputs; a local proof of the classification or numerical reproduction is not supplied.
The complete local determinant, rational-realization, stable-lattice and metric estimates are separate project deductions, rather than results attributed to this source.

<a id="spectral-radius"></a>
## Separation of the spectral radius from two

On 2026-12-15 the coordinating researcher for Yin checked the paragraph immediately after Corollary 2 on [p. 3 of arXiv:0907.0371v1](../../../literature/pdf/MS12.pdf#page=3) and the [principal deletion and interlacing conventions on p. 6](../../../literature/pdf/MS12.pdf#page=6).
For any symmetric integer matrix of spectral radius greater than two, the stated lower bound is \(\sqrt{\lambda_0}+1/\sqrt{\lambda_0}\), with \(\lambda_0\) Lehmer's number.
For disconnected data the maximum over the blocks gives the same conclusion.
Indeed restrict to a minimal noncyclotomic principal submatrix.
After deleting one index its spectrum lies in \([-2,2]\), so by interlacing the submatrix has at most one eigenvalue above two and at most one below minus two.
Its logarithmic measure is at least \(\log\lambda_0\) by Corollary 2, forcing one absolute eigenvalue at least \(\sqrt{\lambda_0}+1/\sqrt{\lambda_0}\).
This argument uses no rounding of Table 1 and no new check of the underlying classification.
