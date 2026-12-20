# Ope26y: The Riemann hypothesis for elliptic curves over Q and their symmetric powers

<a id="edition"></a>
Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 386, dated 19 December 2026 (988 printed/PDF pages, printed and PDF page numbers coinciding).
Fixed upstream source directory at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`: [The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026); [retained PDF](../../../literature/pdf/Ope26y.pdf).
According to [`lean/docs/386.md`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) at that revision, the upstream Lean formalization verifies the Riemann hypothesis for \(L(E,s)\) of elliptic curves \(E/\mathbb Q\) via the analytic-rank proof ([Ope26ac](../../../literature/references.bib)), whereas symmetric powers \(m\ge 2\) are unformalized; companion Lean files are outside default source-audit scope and have not been inspected here.

<a id="overview"></a>
## Unaudited discovery overview

This discovery overview summarizes the three-part structure of the 988-page manuscript without asserting a proof audit of the work.
- **Part I — Arithmetic lattices and their degrees (Chapters 2--5, pp. 17--545):**
  Develops a general rank-and-degree theory for continuous-rank arithmetic filtrations independent of elliptic curves.
  Chapter 2 (pp. 17--111) introduces modular rank lattices, \(\mathrm{CAT}(0)\) \(L^2\) flag cones, local shifted lattices, Busemann specialization charges \(J_v(F,z)\), submodular augmented heights, and an abstract product formula for excess local intersection lengths (Theorem 2.34, pp. 17--18, 35).
  Chapter 3 (pp. 112--308) extends placed-tensor adelic comparison from \(\mathbb R^2\) ([Ope26v](../Ope26v/readme.md)) to **every** finite-dimensional Euclidean space \(\mathbb R^m\) and tripod apartment trees with Bryant--Tupper Gaussian width \(w(S) = \sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle\) (Definition 3.4, Theorem 3.5, and Theorem 3.27, pp. 114--115, 125), deducing residue functionals and Gauss extensions (Definitions 3.28--3.29, pp. 125--126) and localized divisibility packets (Theorem 3.24, p. 122, which invokes [Ope26t](../Ope26t/readme.md)).
  Chapter 4 (pp. 309--486) constructs a simultaneous lifting metric system realizing integral \(\mathcal O_F\)-matrix graphs, separating flags, binary Gaussian permutations, and generic congruence predicates of codimension \(\rho\mu\) and height at most \(B(w) = \rho\omega[w + t(R_F/2 + C_0\log(2/\ell))]\) across all finite places simultaneously (Theorem 4.41, p. 339).
  Chapter 5 (pp. 487--545) realizes these arithmetic lattices by arithmetic vector bundles and proves tensor-splitting of filtrations (Theorems 5.29 and 5.65).
- **Parts II--III — Synthetic intersection theory on the arithmetic square and the critical line (Chapters 6--12, pp. 546--983):**
  Specializes Part I to a fixed elliptic curve \(E/\mathbb Q\), constructing two-variable frequency-band evaluations, quaternionic Hermitian forms from an auxiliary elliptic curve, local Frobenius-graph degree savings at prime powers (Proposition 9.46), global symmetry degree bounds (Theorem 10.19), and critical-line zero-free conclusions for \(L(\mathrm{Sym}^m E, s)\) (Theorems 1.1, 1.3, and 11.17).

[Ope26y-U001](Yin_U001.md#ope26y-u001) records the exact statements, normalizations, and audit boundaries for Part I's \(\mathbb R^m\) Euclidean product formula (Theorem 3.27), \(\mathrm{CAT}(0)\) flag-specialization intersection formalism (Chapter 2 and Section 4.1), and simultaneous lattice predicate bound (Theorem 4.41), together with why Parts II--III do not supply a degree-linear surface model over \(\operatorname{Spec}\mathbb Z[z]\).
