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
| disposition | paused |
| priority | Paused after both two-coordinate Bombieri--Stepanov masked Taylor packets (C928v25) and two-mark exterior shift chains (C928v26) failed the signed placewise height-sum threshold on a single integral lift. Reopen only on a concrete full-reciprocal characteristic-zero identity over Q(i) achieving a uniform negative placewise height sum and bounded-variable Witt-jet recovery on the same lift. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Placewise adelic tensor choice and multi-prime Frobenius quotient gluing](Yin_S_G0014.md#placewise-adelic-gluing) | Merged on 2026-12-15 UTC together with the placewise height-sum and rank-at-least-d/2 denominator-observation conditions (C910v16, C928v2 to v15). |
| predecessor | [Dual-weight Witt-vector Frobenius jets and auxiliary residue-field decoding](Yin_S_G0015.md#witt-jet-decoding) | Merged on 2026-12-15 UTC together with the bounded-variable (f = O(1/mu)) mod-p_cert Witt-jet equalizer and target-count obstructions (C928v5 to v24). |

<a id="pause-decision"></a>
## Pause after single-lift height-versus-recovery deficits

2026-12-16 UTC.
Disposition `active` -> `paused` along with [parent S12](Yin_S_G0012.md#tensor-witt-rigidity) under the [diminishing-returns rule](../../framework/rules/strategies.md#choosing-and-revising-a-route) and [macro-strategic reallocation](Yin_S_G0001.md#adaptive-allocation).
Across [C928v2](../claims/Yin_C_G0928_v2.md#statement)--[C928v26](../claims/Yin_C_G0928_v26.md#statement), every tested single-lift probe menu over \(K=\mathbb Q(i)\) has hit the same structural tradeoff: uncoupled powered-coefficient slices achieve negative placewise height sums without bounded-variable Witt recovery ([C928v3](../claims/Yin_C_G0928_v3.md#rank), [C928v17](../claims/Yin_C_G0928_v17.md#probe)), two-coordinate base-\(5\) masked monomial packets achieve constant-decoder recovery with positive placewise height sums \(\Sigma_i^{\mathrm{full}}\ge H_i/16>0\) and no uniform trimmed negative fraction ([C928v25](../claims/Yin_C_G0928_v25.md#statement)), and two-mark exterior shift chains gain less than \(w\log 5\) at finite places against a placewise loss exceeding \(w\log 7\) ([C928v26](../claims/Yin_C_G0928_v26.md#placewise)).
**Reconsideration condition:** reopen S17 only if a new explicit characteristic-zero polynomial or resultant identity on the full reciprocal coefficient space is exhibited whose single integral lift simultaneously achieves a uniform negative placewise loss (either via \(\sum_v n_v\ln F_v(E_v)\le-\sigma h\) in [Ope26l Proposition 9.3](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) or via nested variable specializations and Newton cuts in Theorem 2.11 of [Ope26v-U001](../audits/literature/Ope26v/Yin_U001.md#newton-cuts)) and fits the \(f=O(1/\mu)\) Witt-slot energy budget (including Frobenius-collision jet windows \(J_j(D,t)\) in Theorem 15.5(vi) of [Ope26v-U001](../audits/literature/Ope26v/Yin_U001.md#witt-jet-windows); see [L467v1](../ledger/Yin_L_G0467_v1.md#tensor-gluing-reassessment)) while separating one-prime rational pseudo-Salems and reducible cyclotomic controls.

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
2. **Placewise comparison.**
   For the insertion \(X_m=E_v+Y_v\) on a four-point configuration \(S\) of convex-hull half-perimeter \(w=W(S)>0\), check the hypotheses of [Ope26l Proposition 9.3](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001).
   These include \(\sum_v n_v\ln F_v(E_v)\le -\sigma h\) and \(\max\{\sum_v n_v\ln^+ F_v(E_v),\sum_v n_v\ln^+ F_v(Y_v)\}\le 10h\) with \(\sigma\) bounded away from zero in the application.
   The target is \(H(X_m)\le\max_v H(Y_v)+w\ln(3/(2^\alpha-1))\).
   The [bridge inequality](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) has its own geometric and dyadic terms.
   Any proposal to use it needs a derivation relating its local functionals to the required entry norms.
3. **Bounded-variable Witt-jet equalizer and single-lift slice recovery ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.4; [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Lemmas 6.2--6.3):**
   The differences \(S^{(\infty)}-S^{(p_i)}\) must arise from an explicit characteristic-zero polynomial Frobenius, resultant-bucket or dual-prime Bombieri--Stepanov digit-masking relation \(y=u+q^k(v-b^k)+(q b)^k\) ([Ope26t-U001](../audits/literature/Ope26t/Yin_U001.md#ope26t-u001), Section 1.2.2) parameterized by \(f=O(1/\mu)\) (or \(f=O(1)\)) Witt variables in \(W_s(\mathbb F_{p_{\mathrm{cert}}})^f\) (\(\operatorname{wt}(\Delta_j)=p_{\mathrm{cert}}^j\), \(\operatorname{en}(\Delta_j)=j p_{\mathrm{cert}}^j\) as \(p_{\mathrm{cert}}\to\infty\)), producing a mod-\(p_{\mathrm{cert}}\) equalizer \(G(S^{(\infty)}-S^{(p_i)})\equiv 0\) with \(G S^{(\infty)}_{i_*}\equiv I\) that locks all four planar sites and forces \(H(X_m)\ge m H(U)+c\ln m-O(1)\) (\(c>0\)) on \(\mathbb Q\)-irreducible \(P\) while degenerating on reducible cyclotomic products \(P_0\prod\Phi_{m_j}\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)).
4. **Audited exclusions from December 2026 primary sources:**
   - Bounded-parameter Type IV contact triples \((\theta,r_P,r_Q)\) ([C914v9](../claims/Yin_C_G0914_v9.md#contact)) are closed because both input radii escape to infinity as \(\tau\to 1\) ([C147v200](../claims/Yin_C_G0147_v200.md#radii)); any fixed-dimension Type IV Witt projection must use normalized asymptotic coordinates \((1/\theta,r_P-\theta-1,r_Q-2r_P)\) in coordination with [S19](Yin_S_G0019.md#window-falsification-and-multiscale).
   - Cohomological Hodge-filtration packet comparison ([Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#presentation-cloud-and-hodge-limit) Theorem H.1; [Ope26p-U001](../audits/literature/Ope26p/Yin_U001.md#ope26p-u001) Proposition 7.1) cannot be applied at rank \(r_0\asymp d\to\infty\) because binary lattice marking incurs \(2^{m r_0^2}\) packet-mass dilution, and weak \(p\)-adic Schanuel bounds ([Ope26r-U001](../audits/literature/Ope26r/Yin_U001.md#ope26r-u001) Theorem 3.5) have ineffective fixed-tuple height thresholds; neither may be invoked as an unverified shortcut in S17.

<a id="next-step"></a>
## The masked Taylor test and its remaining alternatives

2026-12-15T09:02 UTC.
Set aside the [two marks on the same exterior action](../claims/Yin_C_G0928_v26.md#statement) for a strict saving at a finite place in the stated bandwidth.
The [integral shift chains](../claims/Yin_C_G0928_v26.md#chains) survive reduction, and the [descent calculation](../claims/Yin_C_G0928_v26.md#descent) does not require a large residue field.
Under the indicated functional hypotheses, the gain is below \(w\log 5\), while the [loss in the placewise estimate](../claims/Yin_C_G0928_v26.md#placewise) exceeds \(w\log 7\).
A different insertion or an archimedean saving alone still needs the two checks of height and recovery on the same lift.


2026-12-15T05:37 UTC.
Suspend the full monomial lists and the trimmed lists at growing sampling radius.
The [two-coordinate construction](../claims/Yin_C_G0928_v25.md#statement) recovers the full polynomial with a constant decoder and has no positive-slot cost.
The [full height sum](../claims/Yin_C_G0928_v25.md#height) is at least \(H_i/16>0\), and the [trimmed estimate](../claims/Yin_C_G0928_v25.md#trimmed) precludes a uniform negative fraction as the radius grows.
The [width bound](../claims/Yin_C_G0928_v25.md#width) for other selections requires (11).

Keep the original question for a single characteristic-zero identity using the full reciprocal coefficient space.
A proposed selection needs to account for the surviving extremal rows and the actual number of witnesses on each line.
A decoder with positive Witt slots must fit the energy budget for \(f=O(1/\mu)\) variables while the same lift has \(\sum_v n_v\ln F_v(E_v)\le-\sigma h\) for fixed \(\sigma>0\).
The denominator and cyclotomic comparisons of [S12](Yin_S_G0012.md#calibration-gates) are still required.
The tested lists give no impossibility theorem for all such identities.
The separate [Fourier test](Yin_S_G0018.md#next-step) is paused.

<a id="new-price"></a>
## Prescribed prices and the common decoder

On 1 January 2027 UTC the [new common-target test](../claims/Yin_C_G0928_v27.md#statement) gave an upper bound \(O(w\mu\log(1/\mu))\) for the excess at every tested length under the stated price and transport hypotheses, with \(f=O(1/\mu)\).
The packet obstruction holds independently of those existence hypotheses.
Outside a bounded exceptional list the target meets the sum of the difference images in dimension at least \(rb^n/4\) in the indicated units.
Even exact individual ranks after a replacement do not account for that intersection.
One needs the rank of the combined image on the same diagram.
[The marked exterior powers](../claims/Yin_C_G0928_v28.md#statement) have a separate loss from the repeated eigenvalues, with the mixed-place estimate depending on the common discount.
These tests leave the original simultaneous recovery condition open.
I keep this route paused pending a different decoder on the required integral lift.
