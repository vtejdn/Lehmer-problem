---
author: Yin
---
# Adelic logarithmic pluriforms, fractional area capacity and nodal resistance

<a id="adelic-pluriform-rigidity"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Develop a degree-independent global arithmetic rigidity framework over `Spec Z[[z]]` coupling all-prime logarithmic-differential integrality, fractional planar area norms and inverse-thickness nodal accounting without number-field discriminant loss. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Calibrate the multi-prime Frobenius formal-capacity and fractional L^(2/m) logarithmic-pluriform prototype over Spec Z[[z]] against the one-prime-denominator and reducible cyclotomic-product entry filters before any analytic grinding or substrategy splitting. |

2026-12-12.
This root strategy is active under the [current G0001 decision](../tasks/Yin_T_G0001_v1.md#current-decision) and [macro-strategic allocation](Yin_S_G0001.md#adaptive-allocation).
It unifies three coupled components of one continuous differential-geometric and Arakelov potential-theoretic rigidity mechanism over \(\operatorname{Spec}\mathbb Z[[z]]\) and \(\mathbb G_{m,\mathbb Z}\) rather than splitting untested components into child strategies; the complementary algebraic-combinatorial placed-tensor spectral functional and Witt-jet gluing approach over \(\mathbb Q\) is organized separately under [S12](Yin_S_G0012.md#tensor-witt-rigidity) and its subroutes [S13](Yin_S_G0013.md#two-error-planar-tensors)--[S15](Yin_S_G0015.md#witt-jet-decoding).
No child route or extended analytic campaign may be opened until the Phase 1 prototype passes both mandatory countermodel filters below.

<a id="design-axioms"></a>
## Base-degree dilemma and four design axioms

Classical and effective Diophantine height inequalities confront a structural base-versus-degree dilemma at the Lehmer scale \(m(P)=d\,h(\alpha)=O(1)\), where \(P\in\mathbb Z[z]\) is monic, reciprocal and irreducible of unbounded degree \(d\) with \(P(0)=\pm1\).
Treating a root \(\alpha\) as a point over the varying number field \(F=\mathbb Q(\alpha)\) introduces an additive root-discriminant penalty \(\frac{1}{d}\log|\operatorname{disc} F|\), which stays near \(\log d\) along any hypothetical shrinking-measure sequence ([C219v10](../claims/Yin_C_G0219_v10.md#bound)) and swamps the target scale \(h(\alpha)\asymp 1/d\).
Conversely, staying over the fixed base \(F=\mathbb Q\) eliminates the base-field discriminant, but treating \(\Delta_P=\{P=0\}\subset\mathbb P^1_{\mathbb Q}\) as an étale degree-\(d\) divisor reintroduces the prime divisors of \(\operatorname{disc} P\) and causes moduli constants to explode with \(d\).
In [S9](Yin_S_G0009.md#route), working over \(\mathbb Z[[z]]\) at the single finite prime \(p=2\) avoided the base discriminant, but the one-dimensional compact-cut capacity lower bound \(\log\operatorname{cap}(K)\ge m(P)^2/\log d\) ([C855v6](../claims/Yin_C_G0855_v6.md#statement)) dominated the single-prime rational-approximation rank certificate ([C860v8](../claims/Yin_C_G0860_v8.md#statement)), while zero-denominator one-disk thresholds gave no extra dyadic credit ([CDT24-U001](../audits/literature/CDT24/Yin_U001.md#zero-denominator-threshold)).

Every viable candidate invariant or slope inequality developed in this route must therefore satisfy four structural axioms simultaneously.

1. **Base over \(\operatorname{Spec}\mathbb Z\) without field-discriminant tax.**
   Formulate formal germs, logarithmic differentials and correspondences directly over \(\mathbb Z[[z]]\), \(\mathbb Z[z,z^{-1}]\) or \(\mathbb Q\), never paying \(\log|\operatorname{disc}\mathbb Q(\alpha)|\).
2. **Complexity governed by analytic energy rather than algebraic degree.**
   Parameterize test spaces by the total logarithmic measure \(\mu=m(P)\), the exterior root count or the critical frequency scale \(1/\mu\), without moduli constants growing in \(d\) or requiring \(\{P=0\}\) to have étale reduction.
3. **All-place logarithmic-lattice integrality (Filter 1).**
   Encode \(P\in\mathbb Z[z]\) across all finite primes simultaneously so that a single denominator prime \(q\) in rational pseudo-Salem families ([C910v6](../claims/Yin_C_G0910_v6.md#range), [C916v5](../claims/Yin_C_G0916_v5.md#model)) causes an immediate non-archimedean jump of at least \(\log q\) per unit weight.
4. **Transitive Galois coupling modulo torsion (Filter 2).**
   Degenerate or vanish on pure cyclotomic factors while using \(\mathbb Q\)-irreducibility to lock any exterior pole \(\tau^{\pm 1/p_i}\) to its entire degree-\(p_i d\) divisor, explicitly separating irreducible minima from reducible integer products \(P_0\prod\Phi_{m_j}\in\mathbb Z[z]\) ([C147v27](../claims/Yin_C_G0147_v27.md#gaussian), [C147v125](../claims/Yin_C_G0147_v125.md#tests)).

<a id="coupled-components"></a>
## Three coupled components of the global rigidity mechanism

The candidate theory combines three interdependent components inside one adelic slope pairing; they are jointly needed parts of a single mechanism rather than separate routes.

### 1. Adelic formal-disc capacity paired with fractional \(L^{2/m}\) logarithmic pluriforms

Let \(\mathcal P=\{p_1,\ldots,p_r\}\) be a selectable finite set of primes and consider multi-prime Frobenius generating objects over \(\mathbb Z[[z]]\), starting from the reciprocal Frobenius quotient sum
\[
S_{\mathcal P}(z)=\sum_{i=1}^r c_i\,\frac{P(z)^{p_i}}{P(z^{p_i})}
=\sum_{i=1}^r\frac{c_i}{1+p_i R_{p_i}(z)},
\qquad
R_p(z)=\frac{P(z^p)-P(z)^p}{pP(z)^p}\in\mathbb Z[[z]]
\]
from [C147v171](../claims/Yin_C_G0147_v171.md#bounds), together with dyadic logarithmic-derivative differences \(\mathcal L(P_{[2^j]}K)-\mathcal L(P_{[2^{j-1}]}K_{[-1]})\) where \(\mathcal L(F)=zF'(z)/F(z)\).
When \(\mu=m(P)>0\), the exterior roots of \(P(z^{p_i})\) lie on mutually disjoint concentric circles \(|z|=e^{\pm\mu/p_i}\) across distinct primes \(p_i\) ([C147v171](../claims/Yin_C_G0147_v171.md#fibers)), and \(\mathbb Q\)-irreducibility forces every global test object cancelling an exterior pole to carry all \(p_i d\) roots of \(P(z^{p_i})\).
On the primal side, measure the adelic formal-disc radius profile \((\mu_\infty,(\nu_p)_p)\) under which power-series expansions remain coefficientwise \(p\)-integral at every finite prime \(p\).
On the dual side, test against \(m\)-pluricanonical logarithmic forms \(\omega\in(\Omega^1)^{\otimes m}\) satisfying two dual conditions:
- at every finite place \(p\), \(\omega\) lies in the \(\mathbb Z_{(p)}\)-lattice generated by multiplicative logarithmic \(m\)-forms \((du/u)^{\otimes m}\) of integral units \(u\);
- at the archimedean place, instead of one-dimensional \(S^1\) norms that diverge or pay a factor of \(d\) on clustered unit-circle zeros, measure \(\omega=f(z)(dz)^{\otimes m}\) by its two-dimensional planar fractional Finsler area mass \(\int_\Omega |f(z)|^{2/m}\,dA(z)\le 1\) for \(m\ge 3\), where the exponent \(2/m<1\) makes simple logarithmic poles locally area-integrable uniformly under arbitrary angular root clustering.

### 2. Arakelov inverse-thickness nodal resistance across all primes

At a finite prime \(p\) where roots of \(P\) collide to high \(p\)-adic valuation, naive discriminant or class-product norm bounds pay a cost proportional to the collision depth ([C147v196](../claims/Yin_C_G0147_v196.md#norm), [C219v10](../claims/Yin_C_G0219_v10.md#bound)).
On the arithmetic curve \(\mathcal Z_P=\operatorname{Spec}\mathbb Z[z,z^{-1}]/(P(z))\) and its Frobenius correspondences, a local root collision modeled on \(X_0 X_1-p^{m_q}=0\) of thickness \(m_q\ge 1\) resolves into a chain of \(m_q-1\) projective lines whose Arakelov Green-function effective resistance is the inverse thickness \(1/m_q\).
In [C860v8](../claims/Yin_C_G0860_v8.md#statement), this exact inverse-depth sum \(\sum_i f_i/a_i\) already governs the 2-adic rational-approximation rank slope of \(\sqrt{P_4/P_2}\).
Extending the inverse-thickness nodal weight \(s_p=\sum_{q\in\operatorname{Node}(p)} 1/m_q\) across all primes \(p\in\mathcal P\) turns deep \(p\)-adic root clustering (\(m_q\gg 1\), small resistance \(1/m_q\)) and shallow modulo-\(p\) collisions (\(m_q=1\), immediately detected at first residue precision in [S8](Yin_S_G0008.md#signed-frobenius)) into complementary cases within one global inequality.

### 3. Mixed \((\partial_z,\delta_p)\) logarithmic Jacobian radical truncation

High-multiplicity prime divisors in Frobenius resultants \(\operatorname{Res}(Q,Q_{[2]})\) obscure distinct-prime proliferation when measured by raw polynomial resultants.
On the two-dimensional regular arithmetic surface \(\operatorname{Spec}\mathbb Z[z]\), combine the horizontal logarithmic derivation \(\partial_z=z\frac{d}{dz}\) with vertical multi-prime Frobenius differences \(\delta_{p_i}\) into logarithmic Jacobian determinants \(\det(D_j u_i/u_i)\) evaluated on power tuples \((P,P_{[2]},\ldots,P_{[2^k]})\) and candidate cyclotomic multipliers \(K\).
Logarithmic division converts higher-order local factors into simple first-order poles, truncating prime-ideal multiplicities to one without introducing a number-field discriminant and feeding directly into the [S4](Yin_S_G0004.md#arithmetic-resultant-route) and [S8](Yin_S_G0008.md#signed-frobenius) cyclotomic-completion linear-programming duals ([C917v7](../claims/Yin_C_G0917_v7.md#one-power), [C923v2](../claims/Yin_C_G0923_v2.md#dual)).

<a id="staged-roadmap"></a>
## Staged roadmap and continuation gates

### Phase 1: Explicit prototype and mandatory double-filter calibration (Current gate)

Construct a concrete finite-\(r\) adelic pairing functional \(\mathcal I_{\mathcal P,m}(P)\) combining the formal-disc integrality of \(S_{\mathcal P}(z)\) (or a mixed logarithmic Jacobian of dyadic powers) with a planar \(L^{2/m}\) test form for \(m\ge 3\).
Before attempting general upper or lower asymptotic bounds, evaluate \(\mathcal I_{\mathcal P,m}\) explicitly on three test classes:
1. the one-prime-denominator rational pseudo-Salem family in \(\mathbb Z[1/q][z]\) ([C910v6](../claims/Yin_C_G0910_v6.md#range)), verifying that non-integrality at \(q\) contributes an explicit divergence or \(\log q\) jump when \(q\in\mathcal P\) or in the global formal-disc radius;
2. the reducible genuine integer family \(P_0\prod\Phi_{m_i}\in\mathbb Z[z]\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)), verifying that lack of \(\mathbb Q\)-irreducibility decouples the cyclotomic poles from the exterior-root component;
3. genuine irreducible degree-preserving Salem minima of growing degree \(d\) and bounded measure \(\mu\), checking whether the ratio between the non-archimedean multi-prime pole floor and the archimedean \(L^{2/m}\) area integral cancels the ambient degree \(d\).

**Gate condition.**
If every normalization of \(\mathcal I_{\mathcal P,m}\) either fails one of Filters 1–2 or leaves the archimedean \(L^{2/m}\) cost growing strictly faster in \(d\) than the \(r\)-prime non-archimedean floor even as \(r\to\infty\), record the exact scaling obstruction in fixed ledger evidence and set this route to `paused` without polishing constants.

### Phase 2: Multi-prime slope amplification and inverse-thickness nodal pairing

Only after Phase 1 demonstrates degree cancellation and double-filter sensitivity, optimize the prime set \(\mathcal P=\{p_1,\ldots,p_r\}\) as \(r\to\infty\) alongside the inverse-thickness nodal sum \(\sum_{p\in\mathcal P} s_p\log p\).
Test whether combining shallow modulo-\(p\) residue dispersion ([C147v132](../claims/Yin_C_G0147_v132.md#simultaneous)) with small effective resistance \(1/m_q\) at deep \(p\)-adic clusters yields a positive degree-independent lower bound for \(\mu=m(P)\), or isolates the exact multiscale regime where a counterexample sequence would have to concentrate.
