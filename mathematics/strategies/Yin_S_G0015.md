---
author: Yin
---
# Dual-weight Witt-vector Frobenius jets and auxiliary residue-field decoding

<a id="witt-jet-decoding"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether dual-weight Witt-vector jets (`wt = p^j`, `en = j p^j`) and residue-field tensor functionals over `F_p` (`p -> infty`) compress Frobenius carry growth on bounded-window trace or cyclotomic-packet summaries of dimension `f = O(1/mu)` and supply a multi-point GHZ lower bound. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-15 by merging S14 and S15 into S17 for coupled single-lift placewise Frobenius gluing and bounded-variable Witt-jet recovery alongside sibling S18. Carry all active obligations in S17. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

2026-12-15 UTC: merged with [S14](Yin_S_G0014.md#placewise-adelic-gluing) into [S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery) (with Witt-free four-corner Fourier character-table and bridge-inequality probes separated into [S18](Yin_S_G0018.md#rectangle-fourier-bridge)), consolidating single-lift rank-\(\ge d/2\) probe construction and bounded-variable (\(f=O(1/\mu)\)) Witt-jet recovery on one shared functional identity; all retained evidence and obligations continue in [S17](Yin_S_G0017.md#merge-lineage).

<a id="target-and-mechanism"></a>
## Current question and concrete mechanism

When iterating prime-power Frobenius maps \(P\mapsto P_{[q^e]}\) or analyzing deep prime-power trace congruences \(T_{q^e n}\equiv T_{q^{e-1}n}\pmod{q^e}\) in [S8](Yin_S_G0008.md#signed-frobenius) and [S4](Yin_S_G0004.md#arithmetic-resultant-route), base-\(q\) arithmetic carries mix low-order and high-order digits nonlinearly, preventing naive linear differential operators in characteristic zero from annihilating probe differences without exponential height growth.

OpenAI's \(abc\) and Vojta proofs ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Sections 1.6 and 2--4; [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Section 6, Lemmas 6.2--6.3) overcome carry explosion by decoupling the prime \(q\) where divisibility occurs from an **arbitrarily large auxiliary certificate prime \(p\to\infty\)** chosen *after* all characteristic-zero integer matrices are fixed:
1. **Dual-weight \(p\)-typical Witt-vector jets:**
   Map bounded-height integer digit or trace tuples \(z_i\in\mathbb Z^f\) modulo \(p^s\) into length-\(s\) Witt vectors \(W_s(\mathbb F_p)\cong\mathbb Z/p^s\mathbb Z\) ([Bor11](../literature/references.bib)), equipping the Witt coordinate slots \(\Delta_0,\ldots,\Delta_{s-1}\) with two simultaneous weights:
   \[
   \operatorname{wt}(\Delta_j)=p^j\quad(\text{degree weight}),
   \qquad
   \operatorname{en}(\Delta_j)=j p^j\quad(\text{energy weight}).
   \]
   Under high-power multiplicative or Frobenius-type substitutions \(X=G^e\), total degree scales by \(e\) while the energy upper bound on positive carry slots \(j>0\) is preserved, forcing almost all excess multiplicity into the base slot \(\Delta_0\).
   Separating \(\xi_0^P-u\) (\(P=p^{s-1}\)) splits ordinary characteristic-zero Taylor coefficients—forming the global integer probes \(S_{i,\ell}\in\operatorname{Mat}(\mathbb Z)\) used in [S14](Yin_S_G0014.md#route)—from a bounded-degree **mod-\(p\) Witt-jet equalizer \(G\)** over \(\mathbb F_p\) satisfying
   \[
   G\bigl(S_{i,1}-S_{i,\ell}\bigr)\equiv 0\quad(\text{as Witt jets at }z_i),
   \qquad
   G S_{i_*,1}\equiv I_d\quad(\text{at target }z_{i_*}).
   \]
2. **Multi-prime \(\ell\)-adic local simulation for a single input ([Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Section 1.5 and Appendix A):**
   To extract a contradiction from a *single* hypothetical small-measure polynomial \(P\in\mathbb Z[z]\) (or a finite window of its powers) without assuming an infinite tower of separated witnesses, auxiliary simulation primes \(\ell\) supply small-entry congruence approximations \(S_1-S_2\equiv D_\ell\pmod{\ell^b}\) paired with lattice transference so one fixed characteristic-zero probe matrix remains full-rank across every large certificate prime \(p\).
3. **Residue-field tensor decoding ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.4):**
   For a fixed finite list of rational placed tensors \(X_m\), as \(p\to\infty\) the residue-field tensor functional \(H_p\) on \(\mathbb F_p\)-tensors satisfies \(H_p(\overline X_m)=H(X_m)+o(1)\) and obeys \(\operatorname{soft}_{W(S)}\) direct-sum rules.
   Guessing the probe-insertion slot \(j\in\{1,\ldots,m\}\) at one planar point and applying \(G\) over \(\mathbb F_p\) kills all mismatched slots \(j\ne k\) and locks \(j=k\) across all four planar vertices, forcing a four-point GHZ half-perimeter gain \(H(X_m)\ge m H(U)+c\ln m-O(1)\) (\(c>0\)).

<a id="inputs-and-obstructions"></a>
## Verified inputs, conditional premises and the variable-dimension bottleneck

- **Verified inputs:** Proposition 9.4 of [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) (proof checked conditional on Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001)), power-sum trace discrepancy and affine-independence bounds on short windows \(n\ll 1/\mu\) ([C147v102](../claims/Yin_C_G0147_v102.md#discrepancy), [C147v103](../claims/Yin_C_G0147_v103.md#primes), [C147v115](../claims/Yin_C_G0147_v115.md#first)), fixed-dimension three-parameter Type IV contact relations ([C914v9](../claims/Yin_C_G0914_v9.md#contact), [C914v20](../claims/Yin_C_G0914_v20.md#height)), and reducible cyclotomic-product countermodels ([C147v27](../claims/Yin_C_G0147_v27.md#gaussian), [C147v125](../claims/Yin_C_G0147_v125.md#tests)).
- **Conditional external premises:** Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), the Witt-jet derivative-ideal Lemmas 6.2--6.3 of [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), and the upper-unitriangular Hermite packet-transport estimates in Sections 5--7 of [Ope26l](../audits/literature/Ope26l/readme.md).
- **The decisive Lehmer bottleneck (Witt variable count \(f\) vs. polynomial degree \(d\), Filter 3):**
  In `Ope26l` and `Ope26m`, the number of Witt variables \(f\) is bounded purely by the exponent-bucketing cutoff \(E=O(1/\eta)\) and the base-expansion parameter \(k\), completely independent of the growing logarithmic height \(H\).
  For a polynomial \(P\in\mathbb Z[z]\) of unbounded degree \(d\), encoding all \(d+1\) coefficients as independent Witt variables would set \(f\asymp d\), causing the monomial count \(\binom{D+f}{f}\) and Hermite packet-transport height cost to explode exponentially in \(d\) and destroy any fixed-\(\mu\) saving.
  **Mandatory structural restriction:** S15 must *never* assign one Witt variable per polynomial coefficient of \(P\); instead, \(f\) must be bounded exclusively in terms of the target measure threshold \(1/\mu\) by operating on one of two fixed-dimension projections over \(\mathbb Q\):
  1. **Short-window trace / Frobenius-exponent buckets (\(f=O(1/\mu)\)):** encode the first \(K=\lceil C/\mu\rceil\) power-sum traces or logarithmic coefficients along a finite power window \([u/\mu,v/\mu]\), where exterior-root dominance concentrates the discrepancy ([C147v102](../claims/Yin_C_G0147_v102.md#discrepancy), [C147v118](../claims/Yin_C_G0147_v118.md#coefficient)) and prime-ideal Frobenius divisors can be grouped into capped valuation buckets as in Lemma 6.2 of [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001).
  2. **Asymptotic escaping-radius Type IV or resultant-bucket projections (\(f=O(1)\)):** because [both Type IV input radii and the intermediate Pisot root escape to infinity](../claims/Yin_C_G0147_v200.md#radii) whenever the Salem output tends to one, the earlier bounded-parameter Type IV contact triple \((\theta,r_P,r_Q)\) ([C914v9](../claims/Yin_C_G0914_v9.md#contact), [C914v10](../claims/Yin_C_G0914_v10.md#prefix)) is closed; any fixed-dimension Type IV Witt-jet test must operate on normalized escaping-radius coordinates \((1/\theta,r_P-\theta-1,r_Q-2r_P)\) in coordination with [S4](Yin_S_G0004.md#arithmetic-resultant-route), and priority shifts to rank-\(\ge d/2\) Frobenius-packet or resultant identities shared directly with [S14](Yin_S_G0014.md#next-step).

<a id="next-step"></a>
## Next discriminating step and decision conditions

2026-12-15 UTC.
Under the [parent convergence](Yin_S_G0012.md#tensor-witt-rigidity), S15 suspends all further abstract counting obstructions under multi-lift, endomorphism or \(SL\)-fiber invariance hypotheses ([C928v11](../claims/Yin_C_G0928_v11.md#statement), [C928v16](../claims/Yin_C_G0928_v16.md#statement), [C928v20](../claims/Yin_C_G0928_v20.md#statement), [C928v22](../claims/Yin_C_G0928_v22.md#statement), [C928v23](../claims/Yin_C_G0928_v23.md#statement), [C928v24](../claims/Yin_C_G0928_v24.md#statement)), which have settled the impossibility of generic multi-target decoding on algebraically uncoupled rational matrices.
S15 narrows strictly to testing single-lift Witt-jet annihilation and target recovery on rank-\(\ge d/2\) ([C910v16](../claims/Yin_C_G0910_v16.md#rank)) probe matrices supplied by [S14](Yin_S_G0014.md#next-step) that satisfy an explicit characteristic-zero Frobenius or resultant functional identity, pausing immediately if every such identity either requires \(f\asymp d\) Witt variables or forfeits S14's negative height sum.

By the [rank test for joint observations](../claims/Yin_C_G0910_v16.md#rank), adding nonlinear functions of an unchanged trace prefix cannot recover a hidden denominator, including when a later reduction prime is chosen.
A successful bounded-variable proposal must specify what information reaches the coefficient matrices beyond that prefix.
The [Witt-coordinate calculation](../claims/Yin_C_G0928_v5.md#chains) treats finite trace lists and their native Frobenius discrepancies.
At large certificate primes the changes of coordinates are invertible, so this substitution alone gives no excess of base multiplicity.
The [full doubling resultant](../claims/Yin_C_G0928_v5.md#resultant) can detect the missing information.
Its [two scalar probes](../claims/Yin_C_G0928_v5.md#interpolation) fail already at a repeated target label with unequal ratios, and the degree of the explicit interpolant at distinct labels grows with their number.
The [degree count in higher slots](../claims/Yin_C_G0928_v11.md#statement) applies at arbitrary matrix sizes, with a dependence on the ratio between input and output dimensions.
At fixed tuple dimension and bounded aspect this excludes recovery at unboundedly many targets when the number of those degrees stays below the order by the specified margin.
The [growth of independent derivative rows](../claims/Yin_C_G0928_v16.md#statement) also treats arbitrary positive-slot degrees for separated spaces of allowed rows.
In particular, for [disjoint invertible blocks](../claims/Yin_C_G0928_v16.md#square) at one variable the uniform bound on the number of targets uses no height bound on the labels.
For several variables the earlier labels can lie on a hypersurface.
Control restriction to that hypersurface and the number of independent columns lost there.
Track whether the digit parameter has to be chosen after the number of variables or the aspect ratio.
The [bound with small excess row dimension](../claims/Yin_C_G0928_v17.md#statement) is uniform as the widths grow.
This excludes long decoder lists for the [corresponding coefficient matrices](../claims/Yin_C_G0928_v17.md#probe).
In the general rectangular setting the [cyclic iteration of the derivatives](../claims/Yin_C_G0928_v18.md#iteration) transfers the test to ordinary Taylor coefficients at a controlled loss.
Use the [same testing columns](../claims/Yin_C_G0928_v18.md#valuation) for the different output combinations.
The [descent on finite covers](../claims/Yin_C_G0928_v19.md#descent) gives a bound for a fixed aspect ratio with the label height sufficiently small after the dimensions are set.
It leaves open the [reverse order of choices](../claims/Yin_C_G0928_v19.md#limits).
The [endomorphism bound](../claims/Yin_C_G0928_v20.md#statement) removes the restriction on label heights when maps of sufficiently small rank preserve each required difference space and their sum approximates the identity in rank.
The [moving blocks of aspect ratio six](../claims/Yin_C_G0928_v21.md#statement) give local savings on integral inputs yet obey this counting obstruction.
A [single decoder on many lifts](../claims/Yin_C_G0928_v22.md#statement) gives ordinary Taylor conditions even on rectangular probes.
For square labels the [special linear argument](../claims/Yin_C_G0928_v23.md#statement) uses invariance on geometric fibres.
At length two the specified finite invariance suffices.
At greater lengths the [example](../claims/Yin_C_G0928_v23.md#finite) leaves the count with only finite invariance undecided.
A [common family of rational matrices](../claims/Yin_C_G0928_v24.md#statement) is obstructed if the net saving is a uniform positive fraction of the prescribed height scale.
A fixed additive saving does not meet that hypothesis.
The remaining issue is whether the original single-lift data give enough equations without the additional endomorphism, lift or invariance assumptions.
Set aside repetitions of the counting argument under those additional hypotheses.

For the transport comparison, distinguish an ideal tensor used for comparison from a tensor obtained by applying local maps.
The [four-label obstruction](../claims/Yin_C_G0928_v3.md#rank) applies to the actual small transport of [S14](Yin_S_G0014.md#next-step).

1. **Monomial-versus-jet dimension test at fixed \(f=O(1/\mu)\):**
   Take a \(K\)-tuple of integer traces or powered resultant differences (\(K\asymp 1/\mu\)) satisfying simultaneous Frobenius congruences \(T_{q^e n}-T_{q^{e-1}n}\in q^e\mathbb Z\) across primes \(q\le Q_0\), and test whether a polynomial in \(W_s(\mathbb F_p)^f\) of degree weight \(\le D P\) and energy weight \(\le B P\) (\(P=p^{s-1}\)) gains a base-slot excess factor large enough to construct a nonzero equalizer \(G\) with \(G(S_1-S_\ell)\equiv 0\) and \(G S_{i_*,1}\equiv I\) at height cost \(o(\text{Frobenius saving})\):
   - first check algebraically whether the polynomial identity linking \(T_{q n}\) and \(T_n^q\) (which involves symmetric sums of \(d\) roots rather than a single scalar power \(X=G^e\)) preserves the positive-slot energy conservation law \(\operatorname{en}(\Delta_j)=j p^j\), or whether Newton's identities inject uncontrollable lower-trace carries of complexity proportional to \(d\);
   - second verify **Filter 2** on reducible cyclotomic products \(P_0\prod\Phi_{m_i}\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)), checking where cyclotomic trace contributions force the target Jacobian/probe \(S_{i_*,1}\) to lose rank or decouple from the exterior measure \(\mu\).
2. **Decision gates:**
   - **Continue and assemble with [S14](Yin_S_G0014.md#route):** if a bounded-\(f\) trace, resultant-bucket or Type IV relation preserves positive-slot Witt energy without injecting \(d\)-many independent symmetric variables, build the explicit four-point placed tensor \(X_m\) with [S14](Yin_S_G0014.md#route) and audit the required Witt-jet and Hermite-transport lemmas of `Ope26l`/`Ope26m`.
   - **Pause:** if symmetric-power trace coupling \(T_{qn}\leftrightarrow T_n^q\) unavoidably pulls in \(\Omega(d)\) independent symmetric coordinates to bound positive-slot Witt carries (violating Filter 3) and no bounded-\(f\) resultant or Type IV projection retains a nontrivial radical excess, record the exact Witt-carry dimension obstruction in ledger evidence and pause S15.
