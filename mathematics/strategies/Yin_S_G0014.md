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
| disposition | active |
| priority | Test the placewise-choice height balance sum_v n_v ln F_v(E_v) <= -sigma h and single-point difference extraction max_v H(Y_v) on a multi-prime Frobenius probe menu {S^(infty), S^(p_1), ..., S^(p_r)} over Q(i), verifying uniform sensitivity to single-prime denominators q before full-scale assembly with S15. |
| parent | [Arithmetic tensor geometry and Witt-jet route](Yin_S_G0012.md#route) |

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

**Automatic resolution of Filter 1 across all primes.**
Suppose \(P\) is replaced by a rational pseudo-Salem polynomial in \(\mathbb Z[1/q][z]\setminus\mathbb Z[z]\) ([C910v6](../claims/Yin_C_G0910_v6.md#range), [C916v5](../claims/Yin_C_G0916_v5.md#model)) having a genuine denominator at *any* prime \(q\) (even \(q\notin\mathcal P\) arbitrarily large).
Then \(X_m\) fails \(\mathbb Z_{(q)}\)-integrality at \(v\mid q\): the non-archimedean term \(\sum_{v\mid q} n_v\ln F_v(E_v)\) jumps from \(\le 0\) to a large positive multiple of \(\ln q\) proportional to the denominator pole order in the Frobenius probes, destroying the negative adelic height sum \(\sum_v n_v\ln F_v(E_v)\le -\sigma h\).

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
## Next discriminating step and decision conditions

1. **Concrete height-budget prototype on \(\mathcal P\subset\{2,3,5,\ldots\}\):**
   Design an explicit rational probe menu \(\{S^{(\infty)},S^{(p)}:p\in\mathcal P\}\) from divided power-sum trace blocks \((T_{p^e n}-T_{p^{e-1}n})\) or cyclotomic-corrected Frobenius differences of \(P\in\mathbb Z[z]\), and compute the exact ratio
   \[
   \sigma = \frac{-\ln F_\infty(E_\infty)-\sum_{p\in\mathcal P}\ln F_p(E_p)}{h}
   \]
   as a function of \((d,\mu,|\mathcal P|)\), checking:
   - whether \(\sigma>0\) stays bounded away from zero as \(d\to\infty\) and \(\mu\to 0\) (for fixed or slowly growing \(\mathcal P\)), and
   - how \(\sum_v n_v\ln F_v(E_v)\) flips positive on the one-prime-denominator family [C910v6](../claims/Yin_C_G0910_v6.md#range).
2. **Decision gates:**
   - **Continue and couple with [S15](Yin_S_G0015.md#route):** if an explicit trace or cyclotomic-packet probe menu achieves \(\sigma\ge\sigma_0>0\) uniformly in \(d\) at small \(\mu\) while keeping \(S^{(\infty)}-S^{(p)}\) extractable at a single planar site \(M\), immediately feed that exact probe family into [S15](Yin_S_G0015.md#route) to test for a mod-\(p_{\mathrm{cert}}\) equalizer giving the \(+\Omega(\ln m)\) GHZ lower bound.
   - **Redirect or pause:** if every rational probe family whose \(p\)-adic valuations sum to \(-C\ln p\) inevitably incurs an archimedean norm \(\ln F_\infty(E_\infty)\) exceeding \(\sum_{p\in\mathcal P}|\ln F_p(E_p)|\) even at \(\mu\to 0\) (for example, due to uncancelled unit-circle root sums of size \(d\) per trace), record the exact archimedean-versus-adelic norm obstruction in ledger evidence and pause S14 unless a cyclotomic damping multiplier from [S4](Yin_S_G0004.md#arithmetic-resultant-route)/[S8](Yin_S_G0008.md#signed-frobenius) removes the circle sum.
