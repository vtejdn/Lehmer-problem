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
| disposition | paused |
| priority | Defer this standalone test after the trace controls and wire-cost obstruction. Reconsider a new target or an upper bound outside the representation class below. |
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
  An actual entry of reduced odd denominator \(q_0^u>1\) has distance at least \(1/(q_0^u2^b)\) from \(2^{-b}\mathbb Z\), since a nonzero integer remains after clearing both denominators.
  Compare this lower bound with the absolute entry error, allowing for the size of the full diagonal in any relative estimate.
  A denominator of the input need not appear in the array.
  The [same-degree construction](../claims/Yin_C_G0910_v16.md#filters) preserves all indices of any sufficiently short trace test even for a fixed denominator prime and arbitrarily high powers of it.
- **Obstruction B (Ambient dimension overhead \(\log_2 D_Y\) vs. Filter 3):**
  On an uncompressed \(d\times d\times d\) tensor let \(s=\alpha+\beta\) and \(D_Y=d^3\).
  To contradict the displayed upper bound, the proposed saving \(B=\mathcal P_2(Y)-\mathcal P_2(Z)\) must satisfy \(s<(B-\tfrac32\log_2 3)/(B+3\log_2 d)\).
  A bounded target saving therefore needs \(s=O(1/\log d)\), while a saving proportional to \(\log d\) can tolerate a sufficiently small fixed \(s\).
  If raw unit-circle oscillations inflate \(\|L\|_F/\|Y\|_F\) to a constant independent of \(d\) while \(\mathcal P_2(Y)-\mathcal P_2(Z)=O(\log_2(1/\mu))\), the \(3\alpha\log_2 d\) term will swamp the half-perimeter gain unless \(Y\) is built on frequency-compressed packets of dimension \(K=O(\mu^{-c})\) independent of \(d\).

<a id="next-step"></a>
## Current result and conditions for reopening

On 2026-12-13 UTC the [triangle comparison after compression](../ledger/Yin_L_G0465_v1.md#comparison) led to a pause of this standalone route including its packet variations.
The [integral and rational comparisons](../ledger/Yin_L_G0465_v1.md#controls) test the genuine samples, odd denominators and cyclotomic padding.
Even with arbitrary errors meeting the dyadic conventions, the [bound for mixed sums of wire products](../claims/Yin_C_G0928_v8.md#decision-triangle-wire-cost) rules out the required strict saving on the literal diagonal as its size increases.
The bound allows the power and the decomposition to change together.
It concerns the cost of these representations, leaving the value of the general planar functional open.

For a new target, give the shared factors and compute the total entry count, the two errors and every transport cost.
For a different upper bound or a finite construction, exhibit the inequality that avoids the [asymptotic obstruction](../ledger/Yin_L_G0465_v1.md#powers).
Reopen on such evidence and test the [calibration conditions](Yin_S_G0012.md#calibration-gates) before an external proof audit; note also that while Theorem 3.27 of [Ope26y-U001](../audits/literature/Ope26y/Yin_U001.md#euclidean-product-formula) extends placed-tensor comparison from \(\mathbb R^2\) to \(\mathbb R^m\) with simplex Gaussian width \(w(S)\asymp\sqrt{\log m}\) at unit wire length ([L467v1](../ledger/Yin_L_G0467_v1.md#tensor-gluing-reassessment)), over \(\overline{\mathbb Q}\) a standalone separable commutative algebra multiplication \(3\)-tensor still splits into \(I_d\) with equal subrank, geometric rank and tensor rank ([KMZ23-U001](../audits/literature/KMZ23/Yin_U001.md#kmz23-u001)).
Sibling branches [S17](Yin_S_G0017.md#pause-decision) and [S18](Yin_S_G0018.md#next-step) are likewise `paused` under [parent S12](Yin_S_G0012.md#tensor-witt-rigidity) (with standalone [S14](Yin_S_G0014.md#route) and [S15](Yin_S_G0015.md#route) `superseded`).

<a id="precision"></a>
## Local precision and the multiplication tensor

On 1 January 2027 UTC the [exact matrix rates](../claims/Yin_C_G0928_v29.md#statement) determined the limiting discount comparison from the nonzero singular values and elementary divisors.
This part uses ordinary rank and needs no geometric existence input.
For an injective image of a shared diagonal the conditional higher-order estimate retains the top exterior height of each map.
For [multiplication in a power basis](../claims/Yin_C_G0928_v29.md#algebra) this bounds the prime contribution by the normalized log of the discriminant part at that prime.
The [degree ten calculation](../claims/Yin_C_G0928_v29.md#ten) gives squared coefficient norm \(330\) for the tensor and zero dyadic rate.
The resulting upper bounds give no required lower bound on a finite-place income.
I keep this route paused under the current [parent allocation](Yin_S_G0012.md#curve-comparison).
