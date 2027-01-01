---
author: Yin
---
# Four-corner Fourier character-table tensors and bridge-inequality norm recovery

<a id="rectangle-fourier-bridge"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Couple full-rank (`2n >= 2d`) Fourier character-table four-corner rectangle tensor lower bounds (`Ope26o`) with adelic placewise comparison and Hilbert--Schmidt bridge-inequality norm recovery (`Ope26k` Proposition A.12) over `Q(i)` to test Frobenius congruences against critical-grid cyclotomic evaluations without Witt-vector carry variables or field-discriminant loss. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test for a common integral constraint forcing growth of the normalized grid determinant. Curtail this test if coupling only recovers the individual determinants. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

<a id="target-and-mechanism"></a>
## Motivation and distinct Witt-free mechanism

2026-12-15 UTC.
Created under [parent S12](Yin_S_G0012.md#tensor-witt-rigidity) following primary-source audits of [Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001), [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) and [KMZ23-U001](../audits/literature/KMZ23/Yin_U001.md#kmz23-u001).
Sibling [S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery) requires bounded-variable Witt-jet Taylor equalizers (\(f=O(1/\mu)\)) and faces the symmetric-power carry bottleneck when full-degree polynomial identities involve \(d\) roots, while paused [S13](Yin_S_G0013.md#two-error-planar-tensors) tested standalone three-point diagonals of a single separable commutative algebra \(A=\mathbb Q[z]/(P(z))\), which splits over \(\overline{\mathbb Q}\) into \(I_d\) with equal subrank, geometric rank and tensor rank \(d\) ([KMZ23-U001](../audits/literature/KMZ23/Yin_U001.md#kmz23-u001)).
S18 tested a four-corner placement with \(f=0\) and grid size \(N=2n\ge 2d\), retaining the [whole coefficient space](../claims/Yin_C_G0910_v16.md#statement).
On the cyclic grid the primitive \(2n\)-th roots used for [S8](Yin_S_G0008.md#signed-frobenius) occupy \(n\) of the \(N\) rows.
The negacyclic grid with \(N\) rows has order \(2N\).
This distinction matters both for [the primitive-orbit height](../claims/Yin_C_G0147_v202.md#equivalence) and for the [cyclic grid in S6](Yin_S_G0006.md#periodic-lift-budget).

The proposal sought a comparison over the fixed field \(K=\mathbb Q(i)\).
The [field calculation](../claims/Yin_C_G0931_v1.md#coordinates) tests which inputs to the following formulas survive passage from the splitting field to \(K\).
1. **Four-corner rectangle character-table price and low-rank-plus-sparse rigidity ([Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001), Theorem 2.2, Lemma 3.1 and Theorem 1.2):**
   Associating to an \(N\times N\) matrix \(M\) the four-legged diagonal-operator tensor \(C_M(e_x\otimes e_y)=M_{xy}\,e_x\otimes e_y\) on the corners of an \(L\times 1\) rectangle couples flattening rank (\(P_M(0,1)=\log_2\operatorname{rank} M\)) and entry sparsity (\(P_M(L,0)=L\log_2|\operatorname{supp} M|\)) simultaneously.
   For any abelian character table \(F_G\) of order \(N=2n\) invertible in an algebraically closed field \(k\) (including \(k=\overline{\mathbb F}_{p_{\mathrm{cert}}}\) for every certificate prime \(p_{\mathrm{cert}}\nmid 2n\)), Theorem 2.2 gives the exact maximal rectangle price
   \[
   P_{F_G}(L,1)=\bigl(L+\sqrt{1+L^2}\bigr)\log_2 N,
   \]
   exceeding every diagonal or permutation matrix \((L+1)\log_2 N\) by \(\frac{L^2}{1+\sqrt{1+L^2}}\log_2 N\) (already \(\Theta(1)\) at \(L=3/\sqrt{\log_2 N}\)) and remaining stable after removing a fixed fraction of rank and \(O(N\,2^{\sqrt{\log_2 N}/8})\) sparse entries (Lemma 3.1 and Theorem 1.2).
2. **The two coordinate systems.**
   [Corollary 7.5](../audits/literature/Ope26o/Yin_U001.md#convolution-and-applicability) concerns a fixed operand in polynomial convolution.
   Over the splitting field the evaluation matrix \(E\) satisfies \(E M_Q=\operatorname{diag}(Q(t))E\) for the corresponding signed shift.
   Multiplying a character table by row weights preserves its price by local invertible operations when **all** the weights are nonzero.
   In particular the weights of \(Q(z^p)-Q(z)^p\) vanish in characteristic \(p\).
   The [matrix calculation](../claims/Yin_C_G0931_v1.md#coordinates) also distinguishes the prescribed list in Lemma 3.1 from the two blocks \(E,E M_Q\).
3. **The bridge comparison.**
   For an \(N\)-dimensional operator the Hilbert–Schmidt norm can be as much as \(\sqrt N\) times the operator norm.
   The [bridge inequality](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) involves the total dimension of the designated legs on each side and a loss depending on their actual displacement.
   A comparison using this expression needs a justified placement, its geometric margin and all its local terms.

<a id="next-step"></a>
## Results of the three tests and conditions for reopening

2026-12-15T05:37 UTC.
Pause the proposed Fourier proof after the [equal-degree comparison and placement calculation](../claims/Yin_C_G0931_v1.md#statement).
The two arithmetic controls test the entire polynomial.

1. The [denominator test](../claims/Yin_C_G0931_v1.md#denominator) does detect the exceptional prime on the specified one-prime family, at every depth.
2. The proposed loss of rows on reducible inputs fails.
   The [added cyclotomic products](../claims/Yin_C_G0931_v1.md#padding) are units on every signed dyadic grid.
   The [growing Salem minima and padded controls](../claims/Yin_C_G0931_v1.md#controls) even have identical degree and full rank for every odd Frobenius difference in characteristic zero.
   Their coefficient norms distinguish them.
3. In the [specified spectral comparison](../claims/Yin_C_G0931_v1.md#bridge), moving both copies on each side consumes the gain for all positive parameters.
   The one-copy estimate still allows a small geometric loss.
   No step here assumes a failure of individual root separation.
   For the distinct positive-part height problem, see [the complete-grid bound](../claims/Yin_C_G0147_v214.md#clipping).

The [Gaussian coordinate representation](../claims/Yin_C_G0931_v1.md#coordinates) can lose the character-table excess even when its archimedean norm is preserved.
Reopening therefore requires a specified arithmetic statistic in the actual field and an estimate for the one-copy placement including the dyadic places.
If such a statistic separates cyclotomic-padded dyadic controls ([C931v1](../claims/Yin_C_G0931_v1.md#controls)), higher-dimensional Euclidean placements on \(\mathbb R^m\) with simplex Gaussian width \(w(S)\asymp\sqrt{\log m}\) at unit wire length (Theorem 3.27 of [Ope26y-U001](../audits/literature/Ope26y/Yin_U001.md#euclidean-product-formula)) and arbitrary-workspace residue-field Fourier exchange lower bounds (Section 2, Theorem 2.7 and Corollary 2.14 of [Ope26ab](../audits/literature/Ope26ab/readme.md#overview)) are available to mitigate leg-displacement loss ([L467v1](../ledger/Yin_L_G0467_v1.md#tensor-gluing-reassessment)).

<a id="rational-grid"></a>
## A rational placement and the remaining determinant estimate

On 1 January 2027 UTC I reopened the bounded test of the finite-place contribution after the [new price comparison](../audits/literature/Ope26af/Yin_U001.md#ope26af-u001) and a check of the actual [version changes](../audits/literature/Ope26ae/readme.md#version).
This uses the original [total logarithmic measure problem](../tasks/Yin_T_G0002_v1.md#contract).
The geometric and arithmetic properties must hold for one price.
Their existence has not been proved in this investigation.

[The split calculation](../claims/Yin_C_G0931_v2.md#statement) bounds the precision even when each place has its own approximation.
[The finite-place transfer](../claims/Yin_C_G0931_v3.md#statement) permits unmatched labels.
[The conjugation argument](../claims/Yin_C_G0931_v4.md#statement) covers arbitrary errors also at infinity.
In these coordinates the supremum of total precision over positive heights and discounts is the projective height less \((\log N)/2\).
A separate [Latin square construction](../claims/Yin_C_G0931_v5.md#square) uses complementary determining indices at the common vertices.

For the rational placement take \(Q\) of degree \(d<N\), nonvanishing on \(z^N=\epsilon\), where \(\epsilon=1\) or \(-1\).
Use the tensor \(e_i\otimes e_j\mapsto e_i\otimes Q(z)z^{i+j}\) on the power basis modulo \(z^N-\epsilon\).
This is a change on the two separate legs of the second register of a weighted phase.
It avoids the price loss of changing an evaluation matrix before duplicating its indices.
[The exact rational result](../claims/Yin_C_G0931_v6.md#statement) gives the full price at every positive height \(L\) and local precision bounds including the primes dividing \(N\).
Its [weighted boundary](../claims/Yin_C_G0931_v6.md#balance) has a single choice of shifts controlling all places.
Arbitrary entry errors are estimated before the change of boundary basis.
The price savings use the actual four sites, without moving two pairs of legs in a bridge inequality.

I applied the [three tests of S12](Yin_S_G0012.md#calibration-gates) as follows.

1. For the [one-prime-denominator control](../claims/Yin_C_G0931_v1.md#denominator) the image of \(e_0\otimes e_0\) displays every coefficient of \(Q=P_{[b]}\), so the maximum norm at \(q\) is \(q^{bJ}\) at every depth when \(N>d\).
   The relative precision at \(q\) alone erases the common scale since each grid value has the same modulus there.
   Any proposed detection must retain the actual monic coefficient vector or an equivalent normalization.
2. The [sum of the local suprema](../claims/Yin_C_G0931_v6.md#controls) for the two equal-degree controls differs by a quantity tending to \(\tfrac12\log(9/7)\).
   Even the infinite-place suprema differ on both signs for large inputs.
   The total difference is already determined by the coefficients.
   The height less total precision equals \(\log N\) for both.
3. For primitive integral input the finite sum equals \(N^{-1}\log|\prod_{t^N=\epsilon}Q(t)|\).
   The product formula for resultants in [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) and the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) bound this quantity above by \(m(Q)+(d/N)\log 2\).
   Indeed each root \(\alpha\) contributes \(|\alpha^N-\epsilon|\le 2\max(1,|\alpha|)^N\), with the leading coefficient raised to \(N\) outside the product.
   This bound leaves no additional \(\log N\) charge on the normalized finite sum.
   The unnormalized tensor still has growing dimensions.

For a proposed proof, take a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records) first, then a grid with \(N/d\) tending to infinity.
A uniform positive lower bound on the finite sum on one such grid per record would contradict this upper bound.
The first missing step is the lower bound for the actual integer determinant.
The separate height inequality leaves exactly the same margin for all the inputs and supplies no such step.
I assigned separate bounded tests of shared coordinates on one lift and of the tower of signed grids.
I also requested comparison with alternative global mechanisms and possible counterexamples.
The test ends if the joint statistic reduces to separate determinants or if the construction needs the asserted determinant growth as a premise.
