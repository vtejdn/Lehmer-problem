---
author: Yin
---
# Coupled placewise Frobenius gluing and bounded-variable Witt-jet recovery

<a id="coupled-gluing-and-witt-recovery"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Construct single-lift rational probe matrices of observation rank at least `d/2` over `Q(i)` from an intrinsic characteristic-zero Frobenius or resultant identity that simultaneously achieves a uniform negative placewise height sum under `X = E_v + Y_v` and admits bounded-variable (`f = O(1/mu)`) mod-`p_cert` Witt-jet slice recovery without number-field discriminant loss. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test single-lift rank-at-least-d/2 probe menus carrying an explicit characteristic-zero Frobenius, resultant or dual-prime Bombieri--Stepanov masking relation simultaneously for S14-type negative placewise height sums and S15-type bounded-variable Witt-jet slice separation, pausing S17 if every algebraic recovery relation either forfeits the negative height margin or pulls in Omega(d) independent Witt coordinates. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

<a id="merge-lineage"></a>
## Merge lineage and carried obligations

2026-12-15 UTC.
This substrategy merges the two local writable predecessors [S14](Yin_S_G0014.md#placewise-adelic-gluing) (*Placewise adelic tensor choice and multi-prime Frobenius quotient gluing*) and [S15](Yin_S_G0015.md#witt-jet-decoding) (*Dual-weight Witt-vector Frobenius jets and auxiliary residue-field decoding*), both now marked `superseded` under [parent S12](Yin_S_G0012.md#tensor-witt-rigidity), while the Witt-free four-corner Fourier character-table and bridge-inequality mechanism is organized separately in sibling [S18](Yin_S_G0018.md#rectangle-fourier-bridge).
Separating placewise height-sum design from residue-field Witt-jet decoding proved counterproductive in [C928v2](../claims/Yin_C_G0928_v2.md#probes)--[C928v24](../claims/Yin_C_G0928_v24.md#statement): uncoupled max-modulus powered-coefficient rows easily attain a uniform negative placewise height sum \(\sum_v n_v\ln F_v(E_v)\le -h/2\) ([C928v2](../claims/Yin_C_G0928_v2.md#statement)), yet because those slices satisfy no shared characteristic-zero functional equation, generic linear transports and multi-target Witt decoders hit rank, higher-slot degree and target-count ceilings ([C928v3](../claims/Yin_C_G0928_v3.md#rank), [C928v11](../claims/Yin_C_G0928_v11.md#statement), [C928v17](../claims/Yin_C_G0928_v17.md#probe), [C928v24](../claims/Yin_C_G0928_v24.md#statement)).
S17 unites both halves into a single coupled design requirement on the *same* single-lift probe matrices and suspends all further abstract counting variants under added multi-lift, endomorphism or \(SL\)-fiber invariance hypotheses ([C928v20](../claims/Yin_C_G0928_v20.md#statement), [C928v22](../claims/Yin_C_G0928_v22.md#statement), [C928v23](../claims/Yin_C_G0928_v23.md#statement)).

<a id="target-and-mechanism"></a>
## Coupled mechanism, verified inputs and audited source boundaries

Working over the fixed Gaussian rational base \(K=\mathbb Q(i)\) (where rational tensors embed with zero root-discriminant tax under Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001)), S17 requires one finite probe menu \(\{S^{(\infty)},S^{(p_1)},\ldots,S^{(p_r)}\}\) of rational matrices built from \(P\in\mathbb Z[z]\) (monic, reciprocal, irreducible, degree \(d\), \(P(0)=\pm 1\), logarithmic Mahler measure \(\mu=m(P)>0\)) satisfying four simultaneous conditions:
1. **Half-degree denominator observation gate ([C910v16](../claims/Yin_C_G0910_v16.md#statement)):**
   Before compression or mod-\(p_{\mathrm{cert}}\) reduction, the characteristic-zero linear data entering the probe menu must have combined observation rank at least \(d/2\) (or include individual primitive evaluations up to order \(C\sqrt d\), [C910v15](../claims/Yin_C_G0910_v15.md#detection)) so that every one-prime-denominator rational pseudo-Salem model in \(\mathbb Z[1/q][z]\) ([C910v6](../claims/Yin_C_G0910_v6.md#range)) causes a sign-reversing non-archimedean jump at \(q\).
2. **Placewise adelic upper-bound margin ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.3; [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality), Proposition A.12):**
   Inserting the menu into an \(m\)-slot planar tensor \(X_m=E_v+Y_v\) on a four-point configuration \(S\subset\mathbb R^2\) of convex-hull half-perimeter \(w=W(S)>0\) must satisfy \(\sum_v n_v\ln F_v(E_v)\le -\sigma h\) and \(\max\{\sum_v n_v\ln^+ F_v(E_v),\sum_v n_v\ln^+ F_v(Y_v)\}\le 10 h\) with \(\sigma>0\) bounded away from zero uniformly as \(d\to\infty\) (using the Bridge inequality of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) when \(d\times d\) operator probes inflate \(F_\infty\) by \(\sqrt d\) relative to circle operator norm), yielding \(H(X_m)\le\max_v H(Y_v)+w\ln\frac{3}{2^\alpha-1}\).
3. **Bounded-variable Witt-jet equalizer and single-lift slice recovery ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.4; [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Lemmas 6.2--6.3):**
   The differences \(S^{(\infty)}-S^{(p_i)}\) must arise from an explicit characteristic-zero polynomial Frobenius, resultant-bucket or dual-prime Bombieri--Stepanov digit-masking relation \(y=u+q^k(v-b^k)+(q b)^k\) ([Ope26t-U001](../audits/literature/Ope26t/Yin_U001.md#ope26t-u001), Section 1.2.2) parameterized by \(f=O(1/\mu)\) (or \(f=O(1)\)) Witt variables in \(W_s(\mathbb F_{p_{\mathrm{cert}}})^f\) (\(\operatorname{wt}(\Delta_j)=p_{\mathrm{cert}}^j\), \(\operatorname{en}(\Delta_j)=j p_{\mathrm{cert}}^j\) as \(p_{\mathrm{cert}}\to\infty\)), producing a mod-\(p_{\mathrm{cert}}\) equalizer \(G(S^{(\infty)}-S^{(p_i)})\equiv 0\) with \(G S^{(\infty)}_{i_*}\equiv I\) that locks all four planar sites and forces \(H(X_m)\ge m H(U)+c\ln m-O(1)\) (\(c>0\)) on \(\mathbb Q\)-irreducible \(P\) while degenerating on reducible cyclotomic products \(P_0\prod\Phi_{m_j}\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)).
4. **Audited exclusions from December 2026 primary sources:**
   - Bounded-parameter Type IV contact triples \((\theta,r_P,r_Q)\) ([C914v9](../claims/Yin_C_G0914_v9.md#contact)) are closed because both input radii escape to infinity as \(\tau\to 1\) ([C147v200](../claims/Yin_C_G0147_v200.md#radii)); any fixed-dimension Type IV Witt projection must use normalized asymptotic coordinates \((1/\theta,r_P-\theta-1,r_Q-2r_P)\) in coordination with [S19](Yin_S_G0019.md#window-falsification-and-multiscale).
   - Cohomological Hodge-filtration packet comparison ([Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#presentation-cloud-and-hodge-limit) Theorem H.1; [Ope26p-U001](../audits/literature/Ope26p/Yin_U001.md#ope26p-u001) Proposition 7.1) cannot be applied at rank \(r_0\asymp d\to\infty\) because binary lattice marking incurs \(2^{m r_0^2}\) packet-mass dilution, and weak \(p\)-adic Schanuel bounds ([Ope26r-U001](../audits/literature/Ope26r/Yin_U001.md#ope26r-u001) Theorem 3.5) have ineffective fixed-tuple height thresholds; neither may be invoked as an unverified shortcut in S17.

<a id="next-step"></a>
## Next discriminating step and pause gate

Execute one decisive algebraic compatibility calculation before any multi-prime expansion or external proof audit of `Ope26k`/`Ope26l`:
1. Test on a concrete single-lift rank-\(\ge d/2\) Frobenius-quotient or resultant-compressed probe menu (such as masked Hermite or dual-prime Bombieri--Stepanov packets built from \(Q(z^p)-Q(z)^p=p R_p(z)\) on first-entry window powers \(m(Q)\in[u,2u)\), building on [C928v5](../claims/Yin_C_G0928_v5.md#resultant), [C928v14](../claims/Yin_C_G0928_v14.md#modification) and [C928v15](../claims/Yin_C_G0928_v15.md#bases)) whether positive-slot Witt energy \(\operatorname{en}(\Delta_j)=j p_{\mathrm{cert}}^j\) stays bounded by \(O(1/\mu)\) variables without Newton's symmetric-power identities pulling in \(\Omega(d)\) independent coordinates, while retaining a strictly negative placewise height sum \(\sum_v n_v\ln F_v(E_v)\le -\sigma h\).
2. **Pause gate:** if every rank-\(\ge d/2\) characteristic-zero functional identity either consumes the negative placewise height margin at all admissible scales or requires \(f\asymp d\) Witt variables to control positive-slot carries, record the quantitative failure in fixed ledger/claim evidence and set S17 to `paused`, concentrating placed-tensor work on the Witt-free rectangle character-table route [S18](Yin_S_G0018.md#rectangle-fourier-bridge).
