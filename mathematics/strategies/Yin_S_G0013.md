---
author: Yin
---
# Multi-point planar tensor functionals and two-error dyadic Frobenius rigidity

<a id="two-error-planar-tensors"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether three-point and four-point planar tensor spectral functionals under simultaneous Euclidean-norm and `2^q`-congruence errors overcome bipartite Hankel/Padé cut-rank limits on dyadic Frobenius and trace tensors of near-one reciprocal integer units. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Formulate an explicit three-point equilateral-triangle tensor Y_P = Z + G + L from dyadic Frobenius or compressed trace data of P in Z[z], and run the log D_Y degree-scaling and pseudo-Salem calibration check before auditing Ope26j Theorem 1.1. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

<a id="target-and-mechanism"></a>
## Current question and concrete mechanism

In [S9](Yin_S_G0009.md#route) and [S8](Yin_S_G0008.md#signed-frobenius), every two-index Hankel, Toeplitz or joint Taylor evaluation matrix built from an irreducible reciprocal unit \(P\in\mathbb Z[z]\) (degree \(d\), \(P(0)=\pm 1\), logarithmic Mahler measure \(\mu=m(P)>0\)) or its dyadic radical \(r=(P_{[4]}-P_{[2]})/(4P_{[2]})\in\mathbb Z[[z]]\) measures only **two-point bipartite cut rank**.
At small \(\mu\), the archimedean exterior-root profile contributes a small norm perturbation, while dyadic Frobenius lifting \(P_{[2^e]}(z)\equiv P_{[2^{e-1}]}(z)\pmod{2}\) and trace congruences \(T_{2^e n}\equiv T_{2^{e-1}n}\pmod{2^e}\) ([C147v195](../claims/Yin_C_G0147_v195.md#minimum), [C917v7](../claims/Yin_C_G0917_v7.md#one-power)) supply high \(2\)-adic divisibility.
For two-point matrices, the exact rational-approximation rank minimum ([C860v8](../claims/Yin_C_G0860_v8.md#statement)) falls below the slit-capacity envelope \(\ln\operatorname{cap}(K)\ge\mu^2/\ln d\) ([C855v6](../claims/Yin_C_G0855_v6.md#statement)).

This substrategy replaces two-point matrices by **three-point placed tensors** on the vertices \(S=\{x,w,y\}\subset\mathbb R^2\) of a unit equilateral triangle (convex-hull half-perimeter \(\Delta(S)=3/2\), diameter \(\operatorname{diam}(S)=1\)), invoking the conditional two-error stability bound of [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) (Theorem 1.1):
for any product \(Y\) of shared-index diagonals on \(S\) with \(D_Y\) total entries and any entrywise decomposition
\[
Y=Z+G+L,\qquad Z\in 2^{-b}\mathbb Z,\quad G\in 2^q\mathbb Z\quad(b\ge 0,\ q\ge 1),
\]
setting \(\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)\) and \(\beta=b/(b+q)\) yields, whenever \(\alpha+\beta<1\),
\[
(1-\alpha-\beta)\bigl(\mathcal P_2(Y)-\mathcal P_2(Z)\bigr)
\le (\alpha+\beta)\log_2 D_Y+\frac{3}{2}\log_2 3.
\]
Here a \(k\)-state index shared across all three vertices \(\{x,w,y\}\) has planar cost \(\mathcal P_2(D_S(k))=\frac{3}{2}\log_2 k\), exceeding every bipartite matrix cut rank (\(\log_2 k\)) by \(\frac{1}{2}\log_2 k\).

**Candidate three-point Lehmer realizations to test:**
1. **Triadic trace-convolution and Frobenius-difference tensor:** on a window or compressed frequency basis of size \(K\), form the three-way additive-index tensor \((i,j,k)\mapsto g_{e,\,i+j+k}\) from normalized dyadic trace increments \(g_{e,n}=(T_{2^e n}-T_{2^{e-1}n})/2^e\in\mathbb Z\) ([C147v192](../claims/Yin_C_G0147_v192.md#cost)) or from cyclotomic-corrected dyadic powers \(K(z)Q(z)\) on a symmetric dyadic circle grid ([C147v72](../claims/Yin_C_G0147_v72.md#minimum)), splitting off the high-\(2^q\) congruence part \(G\in 2^q\mathbb Z\) and the small-\(\mu\) archimedean circle residual \(L\) while keeping the low-complexity exterior-pole or wire-network approximation \(Z\in 2^{-b}\mathbb Z\).
2. **Three-vertex companion multiplication tensor:** contract the commutative algebra multiplication tensor of \(\mathbb Z[z]/(P(z))\) across three sites \((x,w,y)\) against dyadic Frobenius intertwiners relating \(P\), \(P_{[2]}\) and \(P_{[4]}\), testing whether \(\mathbb Q\)-irreducibility locks an effective rank-\(k\) diagonal across all three sites while small \(\mu\) attempts to compress \(Z\) through bounded-capacity two-point wires.

<a id="inputs-and-obstructions"></a>
## Verified inputs, conditional premises and exact obstructions

- **Verified local inputs:** exact dyadic power and trace congruences ([C147v56](../claims/Yin_C_G0147_v56.md#digits), [C147v195](../claims/Yin_C_G0147_v195.md#minimum), [C917v7](../claims/Yin_C_G0917_v7.md#one-power)), dyadic circle-grid linear-programming interpolation costs ([C147v72](../claims/Yin_C_G0147_v72.md#minimum)), two-point 2-adic rational-approximation rank limits ([C860v8](../claims/Yin_C_G0860_v8.md#statement), [L455v2](../ledger/Yin_L_G0455_v2.md#finite-normalized-evaluation)), and one-prime-denominator rational pseudo-Salem countermodels ([C910v6](../claims/Yin_C_G0910_v6.md#range)).
- **Conditional external premise:** Theorem 1.1 and Corollary 1.2 of [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) (statement and Corollary 1.2 deduction inspected; internal modular-hypergraph proof in `Ope26j` and spectral existence in `Ope26i` not yet audited).
- **Obstruction A (Single-modulus odd-denominator horizon vs. Filter 1):**
  Because \(Z+G\in 2^{-b}\mathbb Z\), an entry with an odd prime denominator \(q_0\ge 3\) (as in \(\mathbb Z[1/q_0][z]\) pseudo-Salem models of [C910v6](../claims/Yin_C_G0910_v6.md#range)) cannot be absorbed into \(2^q\mathbb Z\) (unlike in \(2^q\mathbb Z_2\)) and has Euclidean distance at least \((q_0 2^b)^{-1}\) from \(2^{-b}\mathbb Z\).
  Thus S13 excludes odd denominators satisfying \(q_0 2^b\ll \|Y\|_F/\|L\|_F\), but **cannot** by itself rule out pseudo-Salem countermodels at arbitrarily large prime denominators \(q_0\to\infty\) once \(b\) and \(\|L\|_F\) are fixed; closing unbounded \(q_0\) requires coupling with all-place adelic comparison in [S14](Yin_S_G0014.md#route).
- **Obstruction B (Ambient dimension overhead \(\log_2 D_Y\) vs. Filter 3):**
  On an uncompressed \(d\times d\times d\) tensor (\(D_Y=d^3\)), the right-hand penalty \(3(\alpha+\beta)\log_2 d\) requires both \(\|L\|_F/\|Y\|_F\ll (\log_2 d)^{-1}\) and \(b/q\ll (\log_2 d)^{-1}\), while the target left-hand gap \(\mathcal P_2(Y)-\mathcal P_2(Z)\) must exceed a positive multiple of \(\log_2(1/\mu)\) or \(\log_2 d\).
  If raw unit-circle oscillations inflate \(\|L\|_F/\|Y\|_F\) to a constant independent of \(d\) while \(\mathcal P_2(Y)-\mathcal P_2(Z)=O(\log_2(1/\mu))\), the \(3\alpha\log_2 d\) term will swamp the half-perimeter gain unless \(Y\) is built on frequency-compressed packets of dimension \(K=O(\mu^{-c})\) independent of \(d\).

<a id="next-step"></a>
## Next discriminating step and decision conditions

1. **Explicit scaling and small-control calculation:**
   Write out the exact three-point decomposition \(Y=Z+G+L\) on a compressed \(K\times K\times K\) packet tensor (\(K\asymp 1/\mu\) or dyadic grid packets from [C147v72](../claims/Yin_C_G0147_v72.md#linear)) and compute \(\mathcal P_2(Y)\), an upper bound for \(\mathcal P_2(Z)\) from the exterior-root count or Mahler measure \(\mu\), the relative Euclidean error \(\|L\|_F/\|Y\|_F\), and the congruence ratio \(b/(b+q)\) on:
   - genuine degree-preserving Salem minima (starting with Lehmer's degree-ten seed and high-degree Salem completions from [C147v156](../claims/Yin_C_G0147_v156.md#least)), and
   - reducible cyclotomic products \(P_0\prod\Phi_{m_i}\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests), Filter 2).
2. **Decision gates:**
   - **Continue and audit `Ope26j`:** if a packet choice makes \((\alpha+\beta)\log_2 D_Y\) strictly smaller than the three-point excess \((1-\alpha-\beta)(\mathcal P_2(Y)-\mathcal P_2(Z))-\frac{3}{2}\log_2 3\) as \(\mu\to 0\) uniformly in \(d\), while collapsing on reducible cyclotomic products, immediately assign a dedicated proof audit of Theorem 1.1 in [Ope26j](../audits/literature/Ope26j/readme.md) and pass the unbounded-odd-denominator bridge to [S14](Yin_S_G0014.md#route).
   - **Pause:** if every tested three-point contraction either leaves \(\mathcal P_2(Z)\) as large as \(\mathcal P_2(Y)\) (no wire compression from small \(\mu\)) or forces \(\alpha\log_2 D_Y\) to dominate the \(\frac{1}{2}\log_2 k\) triangle surplus across all packet compressions, record the exact scaling barrier in fixed ledger evidence and set S13 to `paused`.
