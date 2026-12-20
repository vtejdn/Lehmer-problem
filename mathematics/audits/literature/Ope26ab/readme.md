# Ope26ab: The Tate conjecture for divisors in positive characteristic

<a id="edition"></a>
Public corporate-authored preprint (`preprint`, `public`), OpenAI Math family 386, dated 19 December 2026 (79 printed/PDF pages, printed and PDF page numbers coinciding).
Fixed upstream source directory at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`: [The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026); [retained PDF](../../../literature/pdf/Ope26ab.pdf).
According to [`lean/docs/386.md`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) at that revision, the upstream Lean formalization covers smooth projective schemes of dimension at most \(2\) over finite fields and function-field BSD; companion Lean code is outside default source-audit scope.

<a id="overview"></a>
## Unaudited discovery overview

This discovery overview summarizes the manuscript's structure and isolates its linear-algebraic tensor-obstruction section without asserting a proof audit of the 79-page paper.
Part I (Sections 2--7, pp. 8--39) proves a tensor-spectral lower bound against detecting zero sums in \(\mathbb Z/\ell^t\mathbb Z\) by matrix rank (Section 2, pp. 8--16) and constructs contradicting rank-test matrices from a hypothetical nonalgebraic Tate divisor class via transition matrices on two intersecting curves and restrictions to Frobenius graphs.
Parts II--III (Sections 8--14, pp. 40--75) build a semistable pencil of surfaces compared against a Hermitian surface to approximate the gluing matrices by small template blocks, deducing Theorem 1.1 (surfaces over finite fields), Theorem 1.2 (function-field BSD and \(\Sha\) finiteness), and the Main Theorem in arbitrary dimension.

**Project-relevant interface in Section 2 (pp. 8--16):**
Definitions 2.1--2.6, Theorem 2.7 (p. 9), Lemma 2.12 (p. 10), and Corollary 2.14 (p. 13) generalize the finite-field Fourier character-table price argument of [Ope26o](../Ope26o/readme.md#edition): if matrix tuples \((u_1(a),\ldots,u_D(a))\in\operatorname{End}(M_t)^D\) over \(k=\overline{\mathbb F}_p\) (\(a\in\mathbb Z/n\mathbb Z\), \(\gcd(n,p)=1\)) lie in the Zariski closure of direct sums of a small list of small-dimensional templates up to joint kernel-codimension error fraction \(\eta\), then **no** single-read tensor test \(T(a) = \sum_\nu (\bigotimes_{e\in I} u_{\alpha(\nu,e)}(a_e))\otimes D_\nu\) on \(M_t^{\otimes I}\otimes W\) — even with an auxiliary workspace \(W\) of **arbitrary** finite dimension (Corollary 2.14, p. 13) — can simultaneously achieve small corank fraction \(f\) on zero-sum row arrays and rank fraction \(\le 1-\delta\) on charged arrays.
The proof reduces zero-sum rank tests via affine-plane line-sum codes (`Fazeli--Vardy--Yaakobi`) and three local finite Fourier transform shears \((x,y)\mapsto(x,y+x)\mapsto(-y,y+x)\mapsto(-y,x)\) (pp. 12--13) to approximate exchange of two \(k^N\) tensor registers, ruled out by Strassen's asymptotic tensor spectrum (Theorem 2.20, p. 15).
As recorded in [L467 v1](../../../ledger/Yin_L_G0467_v1.md#tensor-gluing-reassessment), this strengthens residue-field rank-test rigidity in [S18](../../../strategies/Yin_S_G0018.md#next-step) without resolving characteristic-zero cyclotomic-unit equivalence on dyadic grids; before relying on Theorem 2.7 or Corollary 2.14 in a Claim, Section 2.5--2.6 (pp. 14--16) must receive a dedicated proof audit.
