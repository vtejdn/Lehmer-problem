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
| priority | Test whether four-corner rectangle placements of weighted cyclic or negacyclic Fourier intertwiners V_Q = diag(Q(zeta)) F_G at dyadic grid lengths 2n >= 2d combine Ope26k Proposition A.12 Hilbert--Schmidt norm recovery with Ope26o Theorem 2.2 character-table price maximality and multi-prime Frobenius divisibility, pausing S18 if circle-zero near-resonances or wire-separation losses m consume the (1/2) ln(2n) bridge term. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

<a id="target-and-mechanism"></a>
## Motivation and distinct Witt-free mechanism

2026-12-15 UTC.
Created under [parent S12](Yin_S_G0012.md#tensor-witt-rigidity) following primary-source audits of [Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001), [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) and [KMZ23-U001](../audits/literature/KMZ23/Yin_U001.md#kmz23-u001).
Sibling [S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery) requires bounded-variable Witt-jet Taylor equalizers (\(f=O(1/\mu)\)) and faces the symmetric-power carry bottleneck when full-degree polynomial identities involve \(d\) roots, while paused [S13](Yin_S_G0013.md#two-error-planar-tensors) tested standalone three-point diagonals of a single separable commutative algebra \(A=\mathbb Q[z]/(P(z))\), which splits over \(\overline{\mathbb Q}\) into \(I_d\) with equal subrank, geometric rank and tensor rank \(d\) ([KMZ23-U001](../audits/literature/KMZ23/Yin_U001.md#kmz23-u001)).
S18 introduces a distinct, **Witt-free (\(f=0\)), full-rank (\(N=2n\ge 2d\))** four-corner placed-tensor mechanism that operates directly at the half-degree-passing scale of [C910v16](../claims/Yin_C_G0910_v16.md#statement) and links [S12](Yin_S_G0012.md#tensor-witt-rigidity) directly to the critical dyadic grid height \(h(Q(\zeta_{2n}))\) of [S8](Yin_S_G0008.md#signed-frobenius) ([C147v202](../claims/Yin_C_G0147_v202.md#equivalence)) and the cyclic-grid transfer of [S6](Yin_S_G0006.md#periodic-lift-budget) ([C917v152](../claims/Yin_C_G0917_v152.md#transfer), [C917v182](../claims/Yin_C_G0917_v182.md#degree)).

The mechanism combines three primary-source ingredients over the fixed Gaussian rational field \(K=\mathbb Q(i)\) (or small cyclotomic extensions only after base-field coordinate packing as in Section 8 of [Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#convolution-and-applicability)):
1. **Four-corner rectangle character-table price and low-rank-plus-sparse rigidity ([Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001), Theorem 2.2, Lemma 3.1 and Theorem 1.2):**
   Associating to an \(N\times N\) matrix \(M\) the four-legged diagonal-operator tensor \(C_M(e_x\otimes e_y)=M_{xy}\,e_x\otimes e_y\) on the corners of an \(L\times 1\) rectangle couples flattening rank (\(P_M(0,1)=\log_2\operatorname{rank} M\)) and entry sparsity (\(P_M(L,0)=L\log_2|\operatorname{supp} M|\)) simultaneously.
   For any abelian character table \(F_G\) of order \(N=2n\) invertible in an algebraically closed field \(k\) (including \(k=\overline{\mathbb F}_{p_{\mathrm{cert}}}\) for every certificate prime \(p_{\mathrm{cert}}\nmid 2n\)), Theorem 2.2 gives the exact maximal rectangle price
   \[
   P_{F_G}(L,1)=\bigl(L+\sqrt{1+L^2}\bigr)\log_2 N,
   \]
   exceeding every diagonal or permutation matrix \((L+1)\log_2 N\) by \(\frac{L^2}{1+\sqrt{1+L^2}}\log_2 N\) (already \(\Theta(1)\) at \(L=3/\sqrt{\log_2 N}\)) and remaining stable after removing a fixed fraction of rank and \(O(N\,2^{\sqrt{\log_2 N}/8})\) sparse entries (Lemma 3.1 and Theorem 1.2).
2. **Toeplitz diagonalization warning and Fourier-intertwiner design ([Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#convolution-and-applicability), Corollary 7.5):**
   A standalone circulant or negacyclic multiplication matrix \(M_Q\) on \(\mathbb Z[z]/(z^{2n}+1)\) has small linear circuits of size \(O_\alpha(n(1+\log n)^\alpha)\) (\(\alpha>1/2\)) because \(F_G^{-1}M_Q F_G=\operatorname{diag}(Q(\zeta))\) is diagonal in the Fourier basis.
   To retain \(F_G\)'s maximal rectangle price, the placed tensor must keep the **intertwiner** \(V_Q=\operatorname{diag}(Q(\zeta))F_G=F_G M_Q\) (or the block list tensor \(U_Q=[F_G\;\;V_Q]\) unpacked into rational coordinates over \(\mathbb Q(i)\)): in the coefficient basis on the right, \(M_{Q(z^p)}-M_Q^p=p M_{R_p}\) is integral and divisible by \(p\) across all odd primes \(p\in\mathcal P\) (failing immediately at \(q\) on one-prime-denominator rational pseudo-Salem models, Filter 1), whereas in the root-of-unity evaluation basis on the left, \(Q(\zeta)\) has archimedean profile governed by \(m(Q)\) and \(h(Q(\zeta_{2n}))\).
3. **Hilbert--Schmidt-to-operator-norm dimension recovery ([Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality), Proposition A.12):**
   On an \(N\times N\) operator of unit-circle operator norm \(O(1)\), the naive Euclidean entry norm \(F_\infty\) in Theorem A.1 is of order \(\sqrt N\), costing \(\frac{\lambda}{2}\ln N\).
   Proposition A.12 (the Bridge inequality) explicitly recovers \(\frac{\lambda}{2}\ln N-2m-O(\lambda\sqrt{\ln N})\) when left and right legs of total dimension \(N\) are separated horizontally by \(g=\lambda\sqrt{\ln N}\) with geometric separation loss \(m\).

<a id="next-step"></a>
## Next discriminating calculation and continuation gates

Before building multi-prime menus or auditing Section A9 of `Ope26k` and `Ope26i`, carry out one explicit scaling and double-filter calculation at dyadic length \(N=2n\in[2d,4d)\) on first-entry powers \(Q=P_{[b]}\) with \(m(Q)\in[u,2u)\):
1. **Base-field coordinate unpacking and bridge loss \(m\):**
   Unpack the Fourier-intertwined Frobenius probe \(V_{Q(z^p)}-D_p(Q)F_G=p\,F_G M_{R_p}\) (where \(F_G\) is packed into \(\mathbb Q(i)\)-coordinates via the prime-power / base-field packing of [Ope26o-U001](../audits/literature/Ope26o/Yin_U001.md#convolution-and-applicability) Section 8 without introducing a \(\mathbb Q(\zeta_{4n})\) discriminant tax) and compute the exact leg-separation loss \(m=H(T)+2g\ln N-H(T')\) in Proposition A.12 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) at \(L\asymp(\log_2 N)^{-1/2}\).
2. **Circle near-zero and reducible-control check (Filters 1--3):**
   - Check Filter 1 on one-prime-denominator pseudo-Salem inputs in \(\mathbb Z[1/q][z]\) ([C910v6](../claims/Yin_C_G0910_v6.md#range)), confirming full-degree rank \(2n\ge 2d>d/2\) forces \(\ln F_q\ge\ln q\).
   - Check Filter 2 on reducible cyclotomic products \(P_0\prod\Phi_{m_j}\in\mathbb Z[z]\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)), where roots of unity annihilate rows of \(\operatorname{diag}(Q(\zeta))\) and collapse the rank of \(V_Q\) below Lemma 3.1's \((1-\varepsilon)N\) projection threshold.
   - Check Filter 3 on genuine growing-degree irreducible Salem controls: determine whether downward unit-circle fluctuations of \(|Q(\zeta)|\) (calibrated by [DH24b-U001](../audits/literature/DH24b/Yin_U001.md#dh24b-u001) Conjecture 1.5 and [S19](Yin_S_G0019.md#window-falsification-and-multiscale)) or the leg-separation deficit \(2m\) absorb the \(\frac{\lambda}{2}\ln N\) bridge recovery.
3. **Pause gate:** if base-field unpacking of \(F_G\) over \(\mathbb Q(i)\) or near-circle zeros of \(\operatorname{diag}(Q(\zeta))\) force either \(2m\ge\frac{\lambda}{2}\ln N-O(1)\) or rank loss exceeding Lemma 3.1's projection budget on irreducible Salem minima, record the exact obstruction in fixed ledger/claim evidence and set S18 to `paused`.
