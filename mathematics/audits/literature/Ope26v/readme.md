# Ope26v: Simultaneous adelic comparison and arithmetic tensor geometry

<a id="edition"></a>
Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 385, dated 14 December 2026 (162 printed/PDF pages, printed and PDF page numbers coinciding).
Fixed upstream source directory at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`: [Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026); [retained PDF](../../../literature/pdf/Ope26v.pdf).
According to the upstream family overview [`lean/docs/385.md`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/385.md) at that revision, this paper is not formalized in Lean; companion Lean directories in the upstream repository are also outside default source-audit scope.

<a id="overview"></a>
## Unaudited discovery overview

This discovery overview summarizes the paper's architecture and candidate interfaces from its table of contents and section headers without asserting a proof audit of the whole 162-page manuscript.
The work upgrades the totally-imaginary-field placed-tensor comparison of [Ope26k](../Ope26k/readme.md) to a single geometric planar tensor functional \(H\) over \(\overline{\mathbb Q}\) and one scale-one Borel probability law per rational prime \(p\) evaluating all algebraic-integer placed tensors simultaneously across all scales \(\lambda > 0\) (Theorem 1.3, p. 3).
Part I (Sections 2--6, pp. 10--70) develops the concave scale-loss derivative \(D_T = \lim_{\lambda \downarrow 0} (H(T)-P_\lambda(T))/\lambda\) (Corollary 2.2, p. 14), Gauss valuation extensions to rational function fields \(\overline{\mathbb Q}(U)\) (Proposition 2.5, p. 15), place-dependent polynomial deformations via nested variable specializations and Newton cuts (Definitions 2.8--2.9 and Theorem 2.11, pp. 18--19), and angular sector taps and reading increments.
Part II (Sections 7--11, pp. 71--114) constructs the Bose law for power queries in valued fields, momentum-profile lattices, rectangular frequency windows over finite fields (Theorems 10.3 and 10.12, pp. 97--102), and polynomial sensor realizations of tent windows (Theorem 11.5 and Corollary 11.13, pp. 104--113).
Part III (Sections 12--15, pp. 115--160) proves harmonic-mean reading-increment bounds on products (Theorem 12.1, p. 115), finite-field multiplication deficits (Theorem 14.3, p. 136), and higher-order Witt-vector jet windows \(J_j(D,t)\) on \(Z = \mathcal O_q/p^L\mathcal O_q\) with product propagation and Frobenius-collision height transfer (Theorem 15.5 and Proposition 15.11, pp. 141--147).

[Ope26v-U001](Yin_U001.md#ope26v-u001) records the exact statements, proof interfaces, and audit boundaries for Theorem 1.3, Corollary 2.2, Proposition 2.5, Theorem 2.11, and Section 15 Witt-jet windows as used in the project's placed-tensor and Witt-gluing assessments.
