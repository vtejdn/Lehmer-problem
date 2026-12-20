# Ope26x: The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions

<a id="edition"></a>
Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 385, dated 14 December 2026 (187 printed/PDF pages, printed and PDF page numbers coinciding).
Fixed upstream source directory at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`: [The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026); [retained PDF](../../../literature/pdf/Ope26x.pdf).
According to [`lean/docs/385.md`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/385.md) at that revision, this paper is not formalized in Lean; companion Lean directories in the upstream repository are outside default source-audit scope.

<a id="overview"></a>
## Unaudited discovery overview

This discovery overview records the scope and reusable foundational sections of `Ope26x` without asserting a proof audit of the manuscript.
The paper aims to prove the Erdős--Mollin--Walsh conjecture that no three consecutive positive integers are powerful, together with power-saving gap lower bounds \(d > n^{1-3/\sqrt{\log n}}\) for three-term powerful progressions \(n-d, n, n+d\) (Theorems 1.1--1.2, p. 1, completed in Part V, Sections 15--16, pp. 159--184).
Its relevance to the Lehmer repository lies in two foundational components directly imported by [Ope26w](../Ope26w/readme.md):
1. **Ramified Witt rings, Fontaine's first-order quotient, and the relative different (Section 2, pp. 7--12):**
   Constructs the tilt \(S = \varprojlim_{x\mapsto x^p} \mathcal O_{\mathbb C_p}/p\), the ramified Witt ring \(A_K = W_K(S)\) and square-zero localization \(D_K = A_K[1/p]/(\xi_K^2)\) with \(\xi_K = \pi - [\pi^\flat]\), the Gauss valuation \(G\), the base-change comparison \(\phi(\xi_K) = w\xi_J\) with \(\nu(\theta_J w) = \nu(\mathcal D_{J/K})\) (Lemma 2.7, (2.2), p. 10), and the intrinsic first-order lift coefficient \(\theta((s-[s^\flat])/\xi_K)\) measuring the discrepancy between algebraic and Teichmüller lifts (Definition 2.8, p. 12).
2. **First-order spectral inequality and rectangular frequency-window product formula (Section 3, Theorem 3.5, p. 16; Part II, Section 6, Theorem 6.6, p. 45):**
   Establishes a two-layer projective spectral height inequality paying only the flag-field discriminant \(2D_F\) (canceling \(2R(D_E - D_F)\) between the relative different of first-order lifts and the conjugate-basis determinant) and a product formula for rectangular frequency windows built on [Ope26v](../Ope26v/readme.md).

Section 2 (Definitions 2.1--2.8 and Lemmas 2.3 and 2.7, pp. 7--12) and the statement of Theorem 3.5 (p. 16) were inspected to support [Ope26w-U001](../Ope26w/Yin_U001.md#ope26w-u001) and [L467 v1](../../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests); Parts II--V (pp. 23--184) have not been audited.
