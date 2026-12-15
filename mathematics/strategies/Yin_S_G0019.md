---
author: Yin
---
# Genuine-integer fixed-window falsification and escaping-radius multiscale constructions

<a id="window-falsification-and-multiscale"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Test whether genuine `Z[z]` multiscale families force fixed-window divergence of the boundary `L^1` logarithmic norm and `h(Q(zeta_{2n}))` on `m(Q) in [u, 2u)` (refuting the five equivalent fixed-window upper-bound proof targets) or produce shrinking positive nontorsion Mahler measures. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Execute direct genuine-Z[z] fixed-window divergence and small-measure falsification probes on growing-width irreducible cyclotomic perturbations, large-nontorsion-cofactor reciprocal factors, and escaping-radius Type IV sequences (theta -> infty, r_P = theta + 1 + O(1/theta), r_Q = 2 r_P + O(1)), suspending already-excluded fixed-sparsity, bounded-seed and bounded-radius templates. |
| parent | [Arithmetic heights and resultant route](Yin_S_G0004.md#route) |

<a id="split-lineage"></a>
## Split lineage, exact negation targets and excluded templates

2026-12-15 UTC.
Split from [parent S4](Yin_S_G0004.md#arithmetic-resultant-route) under the [proof-and-refutation organization rule](../../framework/rules/strategies.md#proof-and-refutation-direction) so that genuine-\(\mathbb Z[z]\) refutation and counterexample testing is managed independently of [S4](Yin_S_G0004.md#arithmetic-resultant-route)'s positive fixed-\(r\) torus height bounds and [S8](Yin_S_G0008.md#signed-frobenius)'s rank-\(\ge d/2\) upper-bound derivations.

S19 distinguishes two sharply different refutation levels and tracks both explicitly:
1. **Auxiliary fixed-window upper-bound falsification (highest near-term decision leverage across S4, S8, S11 and S18):**
   By [C147v200](../claims/Yin_C_G0147_v200.md#window), [C147v202](../claims/Yin_C_G0147_v202.md#equivalence), [C925v1](../claims/Yin_C_G0925_v1.md#trace) and [BPS14-U001](../audits/literature/BPS14/Yin_U001.md#fubini-study-vs-canonical-scaling), five candidate fixed-window upper bounds on irreducible reciprocal minima \(Q\in\mathbb Z[z]\) entering \(m(Q)\in[u,2u)\)—uncorrected doubling integral \(L_Q\), boundary \(L^1\) norm \(\|\log|Q|\|_{L^1(S^1)}\), signed cyclotomic-corrected logarithmic means, single-orbit dyadic grid height \(h(Q(\zeta_{2n}))\) at the least power of two \(n\ge\deg Q\), and corrected planar differential / canonical toric Bézout height—stand or fall together.
   Exhibiting *one* genuine irreducible reciprocal sequence \(Q_k\in\mathbb Z[z]\) with \(m(Q_k)\in[u,2u)\) along which \(\|\log|Q_k|\|_{L^1(S^1)}\to\infty\) (or \(h(Q_k(\zeta_{2n_k}))\to\infty\)) immediately refutes that entire class of fixed-window upper-bound proof strategies (without by itself refuting Lehmer's gap), and simultaneously tests whether small-measure unit-circle roots can cluster closer to \(2n_k\)-th roots of unity than the \(-c D^{1+\varepsilon}N^\varepsilon\) threshold of Conjecture 1.5 in [DH24b-U001](../audits/literature/DH24b/Yin_U001.md#dh24b-u001).
2. **Goal-level small-measure construction (`0 < m(P_k) -> 0` in `Z[z]`):**
   Certifying a genuine nontorsion sequence \(P_k\in\mathbb Z[z]\) with \(0<m(P_k)\to 0\) would resolve the [Task contract](../tasks/Yin_T_G0001_v1.md#contract) by counterexample, subject to exact arithmetic and [counterexample validation](../../framework/rules/computations.md#counterexample-validation).

**Suspended templates (do not rerun):**
- Fixed-sparsity and bounded-term-count scans ([C147v171](../claims/Yin_C_G0147_v171.md#bounds)), bounded-Boyd-seed completions ([C147v184](../claims/Yin_C_G0147_v184.md#ratio)), bounded nonreciprocal Pisot seeds with torsion-only complement ([C147v199](../claims/Yin_C_G0147_v199.md#returns)), irreducible perturbations of bounded exponent span ([C345v900](../claims/Yin_C_G0345_v900.md#gap)), bounded-prime-count central shifts ([L457v2](../ledger/Yin_L_G0457_v2.md#bounded-prime-count-completion)), and bounded-parameter Type IV triples ([C147v200](../claims/Yin_C_G0147_v200.md#radii)).

<a id="unexcluded-corridors"></a>
## Three active unexcluded genuine-integer corridors and next tests

All remaining viable constructions live in the multiscale regime where degree \(d\), term count, local residue degrees across primes up to \(1/\mu\) ([C147v132](../claims/Yin_C_G0147_v132.md#simultaneous)), and auxiliary seed heights grow simultaneously:
1. **Growing-width irreducible perturbations of multiscale cyclotomic products:**
   Allow both the perturbation exponent span and the number of active prime conductors to grow with \(d\) (escaping the bounded-width derivative control of [C345v900](../claims/Yin_C_G0345_v900.md#arithmetic) and the two-class / order-\(\ge 5\) rigidity of [C345v903](../claims/Yin_C_G0345_v903.md#consequences), [C345v910](../claims/Yin_C_G0345_v910.md#statement)), testing whether arc fluctuations of [C905v7](../claims/Yin_C_G0905_v7.md#cost) can be held inside a fixed measure window \(m(Q)\in[u,2u)\) while \(\|\log|Q|\|_{L^1(S^1)}\) or \(h(Q(\zeta_{2n}))\) grows.
2. **Individual irreducible reciprocal factors with large-nontorsion-measure cofactors ([C913v1](../claims/Yin_C_G0913_v1.md#cofactor-price)):**
   In [C147v199](../claims/Yin_C_G0147_v199.md#returns), boundedness of \(L_Q\) relied on the complement of the Salem factor being purely cyclotomic.
   Construct integer parents \(A(z)=Q(z)R(z)\in\mathbb Z[z]\) of controlled sparse or interlaced shape whose cofactor \(R(z)\) carries growing nontorsion Mahler measure while the isolated irreducible reciprocal factor \(Q(z)\) stays in \(m(Q)\in[u,2u)\) (or shrinks toward \(0\)), and test whether division by \(R(z)\) breaks the pair-height bound on \(Q\) alone.
3. **Escaping-radius Type IV interlacing sequences ([C147v200](../claims/Yin_C_G0147_v200.md#radii), [C914v4](../claims/Yin_C_G0914_v4.md#weighted), [C917v14](../claims/Yin_C_G0917_v14.md#degree)):**
   Since any monic Type IV representation with Salem output \(\tau_i\to 1\) forces \(\theta_i\to\infty\), \(r_{P,i}=\theta_i+1+O(1/\theta_i)\), \(r_{Q,i}=2 r_{P,i}+O(1)\) and input degree-times-log-radius growth \(k(1+\log r/\log(1/\mu))\gg\mu^{-2}\sqrt{\log(1/\mu)}\), test explicitly whether genuine integral interlacing pairs exist along this escaping-radius asymptote (either entering a fixed window with growing \(\|\log|Q|\|_1\) or pushing \(\log\tau_i\) below known Salem records).

**Decision feedback:**
- Verified fixed-window divergence of \(\|\log|Q|\|_1\) on genuine irreducible \(\mathbb Z[z]\) inputs immediately closes the fixed-window upper-bound branch of [S8](Yin_S_G0008.md#signed-frobenius) and redirects proof work exclusively to multi-power signed combinations ([C147v206](../claims/Yin_C_G0147_v206.md#alternative)), glued-lattice slopes ([S16](Yin_S_G0016.md#threshold)) and placed-tensor rigidity ([S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery), [S18](Yin_S_G0018.md#rectangle-fourier-bridge)).
- Conversely, discovering a structural obstruction that forces \(\|\log|Q|\|_1=O_u(1)\) across all three genuine-\(\mathbb Z[z]\) corridors isolates the exact rank-\(\ge d/2\) cancellation mechanism needed by [S8](Yin_S_G0008.md#signed-frobenius).
