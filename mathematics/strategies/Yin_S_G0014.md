---
author: Yin
---
# Placewise adelic tensor choice and multi-prime Frobenius quotient gluing

<a id="placewise-adelic-gluing"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Glue prime-specific Frobenius divisibility probes across arbitrarily many primes together with an archimedean small-Mahler-measure probe over Q(i) using place-dependent tensor decompositions X = E_v + Y_v without number-field discriminant loss. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-15 by merging S14 and S15 into S17 for coupled single-lift placewise Frobenius gluing and bounded-variable Witt-jet recovery alongside sibling S18. Carry all active obligations in S17. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

2026-12-15 UTC: merged with [S15](Yin_S_G0015.md#witt-jet-decoding) into [S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery) (with Witt-free four-corner Fourier character-table and bridge-inequality probes separated into [S18](Yin_S_G0018.md#rectangle-fourier-bridge)), because [C928v2](../claims/Yin_C_G0928_v2.md#probes)--[C928v24](../claims/Yin_C_G0928_v24.md#statement) proved that designing negative placewise height sums independently of low-variable Witt-jet recovery is mathematically sterile; all retained evidence and rank-\(\ge d/2\) single-lift obligations continue in [S17](Yin_S_G0017.md#merge-lineage).

<a id="target-and-mechanism"></a>
## Current question and concrete mechanism

Across [S6](Yin_S_G0006.md#integral-minor-proliferation-2026-11-05), [S8](Yin_S_G0008.md#signed-frobenius) and [S11](Yin_S_G0011.md#adelic-pluriform-rigidity), multi-prime Frobenius congruences
\[
P(z^p)-P(z)^p = p\,Q_p(z)\quad(Q_p\in\mathbb Z[z]),
\qquad
T_{p^e n}-T_{p^{e-1}n}\equiv 0\pmod{p^e}
\]
supply independent \(p\)-adic integrality constraints at every prime \(p\) ([C147v171](../claims/Yin_C_G0147_v171.md#bounds), [C147v195](../claims/Yin_C_G0147_v195.md#minimum), [C217v2](../claims/Yin_C_G0217_v2.md#statement)).
Yet no scalar determinant has been able to combine an unbounded prime set \(\mathcal P=\{p_1,\ldots,p_r\}\) without paying archimedean coefficient blow-up: the integral probe \(S^{(p_i)}\) divisible by a high power of \(p_i\) differs from the probe \(S^{(p_j)}\) divisible by \(p_j\) and from the archimedean comparison probe \(S^{(\infty)}\) controlled by small Mahler measure \(\mu=m(P)\).

This substrategy adapts the **Placewise Choice** mechanism of [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) (Lemma 9.2 and Proposition 9.3, whose proofs were verified conditional on Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001)) directly over the fixed Gaussian rational field \(K=\mathbb Q(i)\) (where every rational tensor embeds with ordinary Euclidean norm \(F_\infty\) at the unique complex place, \(n_\infty=1\), and **zero** root-discriminant penalty):

Let \(X_m\ne 0\) be an \(m\)-slot placed tensor over \(\mathbb Q\subset\mathbb Q(i)\) supported on a planar point set \(S\subset\mathbb R^2\) of convex-hull half-perimeter \(w=W(S)>0\), built by inserting rational probe matrices from a finite menu \(\{S^{(\infty)},S^{(p_1)},\ldots,S^{(p_r)}\}\).
At each place \(v\) of \(\mathbb Q(i)\), choose a place-specific decomposition
\[
X_m = E_v + Y_v\qquad(E_v\ne 0),
\]
selecting \(E_\infty\) from the small-\(\mu\) archimedean probe \(S^{(\infty)}\), selecting \(E_v\) at \(v\mid p_i\) from the \(p_i\)-divisible Frobenius probe \(S^{(p_i)}\), and taking \(Y_v=X_m-E_v=0\) at all finite places outside \(\mathcal P\) where the entire probe menu is \(\mathbb Z_{(v)}\)-integral (\(F_v(X_m)\le 1\)).
Whenever there exist \(\sigma>0\) and scale \(h>2\ln(2)/\sigma\) such that
\[
\sum_v n_v\ln F_v(E_v)\le -\sigma h,
\qquad
\max\left\{\sum_v n_v\ln^+ F_v(E_v),\ \sum_v n_v\ln^+ F_v(Y_v)\right\}\le 10 h,
\]
Proposition 9.3 of [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) yields the global geometric-functional upper bound
\[
H(X_m)\le \max_v H(Y_v)+w\ln\frac{3}{2^\alpha-1},
\qquad
\alpha=\frac{\sigma}{2(\sigma+20)},
\]
with an additive loss **independent of the number of slots \(m\), the polynomial degree \(d\), and the cardinality \(r=|\mathcal P|\) of the prime menu** as long as \(\sigma\) is bounded away from zero.
If every probe difference \(S^{(\infty)}-S^{(p_i)}\) enters \(Y_v\) through a local block extraction applied at a *single* planar point \(M\in S\), single-point monotonicity of \(H\) forces \(\max_v H(Y_v)\le m H(U)+O(1)\) uniformly in \(m\).

**Detecting a prime in the denominator of the input.**
A polynomial with coefficients in \(\mathbb Z[1/q]\) may give integral probes even at \(q\).
The [rank calculation for a fixed minimum](../claims/Yin_C_G0910_v16.md#rank) shows that the first \(k\) power sums and a joint cyclotomic remainder of degree \(\ell\) can be kept exactly when \(k+\ell<d/2\).
A genuine denominator can then be introduced at any prescribed prime outside the congruence menu without changing the degree, signature, or any of the observed values.
Consequently [a test using only those values](../claims/Yin_C_G0910_v16.md#filters) gives the same height sum for the two inputs.
For a tensor using the whole polynomial, exhibit an entry that still has the denominator after all restrictions and estimate the norm of the actual selected error \(E_v\).
A positive local contribution needs to be compared with the entire negative sum.

<a id="inputs-and-obstructions"></a>
## Verified inputs, conditional premises and exact obstructions

- **Verified inputs:** Lemma 9.2 and Proposition 9.3 of [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) (proofs checked conditional on Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001)), multi-prime Frobenius quotient and trace-divisibility identities ([C147v171](../claims/Yin_C_G0147_v171.md#bounds), [C147v195](../claims/Yin_C_G0147_v195.md#minimum), [C217v2](../claims/Yin_C_G0217_v2.md#statement)), dyadic cyclotomic-multiplier congruence floors ([C917v7](../claims/Yin_C_G0917_v7.md#one-power)), and rational pseudo-Salem denominator countermodels ([C910v6](../claims/Yin_C_G0910_v6.md#range)).
- **Conditional external premise:** Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) (existence of \(H\) and the local Radon distributions \(P_v\) over \(K=\mathbb Q(i)\)).
- **Obstruction A (Achieving strict negativity \(\sum_v n_v\ln F_v(E_v)\le -\sigma h\) without degree loss):**
  On a raw degree-\(d\) polynomial \(P(z)\), the naive coefficient supremum can be as large as \(e^{d\ln 2+d\mu}\) because of unit-circle binomial factors, whereas \(Q_p(z)=(P(z^p)-P(z)^p)/p\) saves only a single factor of \(p\) unless iterated to high powers or evaluated at cyclotomic/trace functionals where circle oscillation cancels.
  Specifically, the archimedean probe \(S^{(\infty)}\) must live on **logarithmic derivatives / power-sum traces \(T_n\)** or **cyclotomic-multiplied boundary packets** ([C147v58](../claims/Yin_C_G0147_v58.md#limit), [C147v72](../claims/Yin_C_G0147_v72.md#minimum), [C911v6](../claims/Yin_C_G0911_v6.md#boundary)), where archimedean log-norm grows with \(d\mu\) (or \(O(1)\) per normalized packet) rather than \(d\ln 2\), so summing \(p\)-adic valuations across \(p\in\mathcal P\) strictly beats \(\ln F_\infty(E_\infty)\) when \(\mu\) is small.
- **Obstruction B (Matching upper and lower tensor bounds via Filter 2):**
  Proposition 9.3 alone gives an *upper* bound on \(H(X_m)\).
  Deriving a contradiction requires a matching *lower* bound \(H(X_m)\ge m H(U)+c\ln m-O(1)\) (\(c>0\)), which holds only if the probe differences \(S^{(\infty)}-S^{(p_i)}\) lie in a common kernel under either a characteristic-zero multi-point contraction or a mod-\(p_{\mathrm{cert}}\) Witt-jet decoder supplied by [S15](Yin_S_G0015.md#route), and that kernel nondegeneracy must critically use \(\mathbb Q\)-irreducibility of \(P\) (Filter 2).

<a id="next-step"></a>
## Current comparison and next test

2026-12-15 UTC.
Under the [parent convergence](Yin_S_G0012.md#tensor-witt-rigidity), S14 suspends prime-menu expansions on algebraically uncoupled coefficient rows and generic transport tweaks lacking an underlying polynomial relation.
Because the [uncoupled powered-coefficient menu](../claims/Yin_C_G0928_v2.md#probes) samples separate maximum-modulus indices at distinct high powers \(6H_i,7H_i,8H_i\), its slices share no characteristic-zero functional identity and force transport extraction or decoder target-count obstructions ([C928v3](../claims/Yin_C_G0928_v3.md#extraction), [C928v17](../claims/Yin_C_G0928_v17.md#probe), [C928v24](../claims/Yin_C_G0928_v24.md#statement)).
The next test in S14 must build single-lift probe matrices of rank at least \(d/2\) ([C910v16](../claims/Yin_C_G0910_v16.md#rank)) directly from an intrinsic characteristic-zero Frobenius or resultant equation—such as \(P(z^p)-P(z)^p=pQ_p(z)\) evaluated on cyclotomic-corrected packets or companion factorizations—and verify that a uniform negative placewise height sum survives on the exact matrices handed to [S15](Yin_S_G0015.md#next-step); pause S14 if enforcing an algebraic recovery relation eliminates the negative height margin at all admissible scales.

The [complete powered coefficient lists](../claims/Yin_C_G0928_v2.md#probes) give an explicit three-matrix choice with \(h=tH_i\) in the [four-site insertion](../claims/Yin_C_G0928_v2.md#tensors).
For the specified decomposition and \(0\le\mu\le1/6\),
\[
 \sum_v n_v\log F_v(E_v)\le-(\log 6-6\mu-0.06)h\le-h/2.
\]
At a [single denominator prime](../claims/Yin_C_G0928_v2.md#denominator) with least denominator \(q^J\) the same sum is at least \((6J\log q-2\log 6)h>0\).
A [torsion factor](../claims/Yin_C_G0928_v2.md#torsion) drops the three ranks to one.
The scale \(H_i\) can be very large compared with \(d\).
The row count and number of digit variables at a fixed digit parameter have no such dependence.

For the transport of size two in that construction, after four earlier labels a map at the insertion site already produces the [distinguished term from the earlier differences](../claims/Yin_C_G0928_v3.md#extraction).
The [rank across that site](../claims/Yin_C_G0928_v3.md#rank) precludes the exact matched sum for every \(m\ge2\) with the stated auxiliary wires.
The [two-error comparison](../claims/Yin_C_G0928_v3.md#errors) also limits approximate recovery under the indicated functional assumptions.
Changing the transport must address both this obstruction and the [jet test for the original matrices](Yin_S_G0015.md#next-step).
The [masked Hermite change of nodes](../claims/Yin_C_G0928_v14.md#modification) can separate the slices at the insertion site under its three packet assumptions.
Its [height comparison](../claims/Yin_C_G0928_v14.md#height) must be made before invoking the further assumption needed to identify the two decoding errors.
For a fixed mask the [test with two bases](../claims/Yin_C_G0928_v15.md#bases) supplies a criterion for simultaneous extraction.
Equality in the [valuation test](../claims/Yin_C_G0928_v15.md#equality) alone does not determine whether extraction is possible.
For symmetric powers, verify that the intended polynomial identities survive the [determinant tensor](../claims/Yin_C_G0928_v13.md#packets) and the [uniform bound on the number of targets](../claims/Yin_C_G0928_v17.md#probe).
An abstract linear section or independence of the changed slices alone supplies no such identities.

Keep the [two-row resultant comparison](../claims/Yin_C_G0928_v5.md#cost) separate.
It supplies a negative sum before transport, and repeated trace labels at the target can already prevent recovery.
For a proposed family compute the term \(m(H(U')-H(U))\) for the enlarged stack, as well as both errors of the actual decoder and the cost of the wires.
A sufficient upper bound by ranks of cuts need only control the [signed excess](../claims/Yin_C_G0928_v10.md#statement) in the direction required.
The lower bound must apply to the same tensor with the same charged operations.

### Selection criteria

The [uniform height and denominator test](../claims/Yin_C_G0928_v2.md#statement) meets the condition for coupling with [S15](Yin_S_G0015.md#next-step) at the two primes \(2,3\).
For a replacement probe menu, retain a positive saving separated from zero as \(d\to\infty\), test prime denominators and cyclotomic padding again, and exhibit the extraction of the difference from a specified stack.
Prefer an input relation that supplies a recovery identity to increasing the number of primes in a height calculation alone.
If the cost of the new stacking or correction consumes the saving at all admissible scales, record the quantitative failure before pursuing further transports.
