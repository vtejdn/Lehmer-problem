# Ope26z: Finiteness of Tate–Shafarevich groups of abelian varieties over number fields

<a id="edition"></a>
Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 386, dated 19 December 2026 (606 printed/PDF pages, printed and PDF page numbers coinciding).
Fixed upstream source directory at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`: [Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026); [retained PDF](../../../literature/pdf/Ope26z.pdf).
Upstream [`lean/docs/386.md`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) reports a companion Lean formalization (`ShaAV.lean`) for Theorem 1.1; under the default source-audit rule, companion Lean code has not been inspected in this unit and may be audited separately if a future Claim relies directly on a formalized filtration lemma.

<a id="overview"></a>
## Unaudited discovery overview

This discovery overview summarizes the four-part architecture of the 606-page manuscript without asserting a proof audit of the whole work.
- **Part I — Comparing multiples of a Tate–Shafarevich class and sharp flag packing (Sections 2--4, pp. 16--71):**
  Section 2 constructs low-height Galois-orbit "switch" points on locally soluble torsors meeting two prescribed torsion-translated residue classes modulo \(p\).
  Section 3 (pp. 42--51) develops probability-normalized modular rank lattices, \(L^2\) flag pairings \(\langle U,V\rangle\), opposite/compatible flag splittings (Lemma 3.18, p. 48), and the isometric Gaussian flag family \(M(a)\) attaching a centered Gaussian score flag \(F[t]\) of squared norm \(H(t) = k\log 2\) to any uniform \(k\)-bit reading \(t\) of a finite binary word (Definitions 3.19--3.21 and Lemma 3.22, pp. 49--50).
  Section 4 (pp. 51--71) proves a sharp, dimension-free packing theorem for \(N\ge 2\) flags \(F_1,\ldots,F_N\) at unit \(L^2\) distance from a common root \(R\) without requiring a common joint probability law across all \(N\) endpoints: if weighted independent register sums satisfy \(\log\mathbb E e^{J - R^*} \le \frac{1}{2}B + H\), then some pair satisfies \(d(F_i, F_{i'}) \le 2H/\log N\) (Definition 4.1, Theorem 4.2, and finite-scale Theorem 4.4, pp. 51--53).
- **Parts II--III — Global Harder–Narasimhan filtrations and the arithmetic square (Sections 5--20, pp. 72--515):**
  Constructs vertical Harder–Narasimhan flags \(\lambda_C\) from local section conditions (Section 6) and builds the arithmetic square model via simultaneous congruences, entropy-to-kernel bounds, graph Gaussian scores, and ramified local-condition estimates (Theorem 7.2 and Section 20).
- **Part IV — Independence-preserving flag averaging and bounding torsor orders (Sections 21--30, pp. 516--603):**
  Section 21 (Theorem 21.3, pp. 516--517) constructs an extremal budget and a \(1\)-Lipschitz gate-equivariant placewise averaging map \(\Phi(C)\) on height-zero chamber tuples that preserves product additivity and score independence across disjoint bit-address blocks and bounds reading-flag distances by conditional Shannon entropies \(d(F[X],F[Y]) \le \sqrt{H(X|Y)} + \sqrt{H(Y|X)}\).
  Sections 22--30 combine \(\Phi\) with Theorem 4.4 and torsion-grid Taylor translations to bound the order of every class in \(\Sha(A/k)\).

[Ope26z-U001](Yin_U001.md#ope26z-u001) inspects the self-contained flag-geometry interfaces in Sections 3, 4, and 21 (Definitions 3.19--3.21, Lemma 3.22, Definition 4.1, Theorems 4.2 and 4.4, and Theorem 21.3) and records their probability-unit scaling and uninspected proof boundaries.
