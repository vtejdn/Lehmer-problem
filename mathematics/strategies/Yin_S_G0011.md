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
| disposition | paused |
| priority | Paused at the Phase 1 degree-scaling gate after C925v1 and BPS14-U001 established that open-disk finite pole sums vanish on integral units, smooth Fubini--Study toric metrics pay Theta(d log d) archimedean height, and canonical toric Frobenius graph intersections collapse onto the 1D unit-circle L^1 fixed-window target already owned by S8 and S19. Reopen only on a non-boundary 2D arithmetic surface model with positive finite intersection and O(d) smooth archimedean cost, or after S8/S19 settles the fixed-window boundary L^1 logarithmic norm. |

2026-12-15 UTC.
Disposition `active` -> `paused` at [Phase 1](#staged-roadmap) (this root route has no child subroutes), triggered by combining [C925v1](../claims/Yin_C_G0925_v1.md#test)--[C925v2](../claims/Yin_C_G0925_v2.md#statement) with the primary-source toric Arakelov height audit [BPS14-U001](../audits/literature/BPS14/Yin_U001.md#fubini-study-vs-canonical-scaling):
1. On the open disk, the finite-place pole sum of the fourth logarithmic differential vanishes identically on every integral unit ([C925v1](../claims/Yin_C_G0925_v1.md#test)), while bounded corrected planar area on \(m(Q)\in[u,2u)\) is already equivalent to bounded uncorrected \(\|\log|Q|\|_{L^1(S^1)}\) ([C925v1](../claims/Yin_C_G0925_v1.md#trace), [C925v1](../claims/Yin_C_G0925_v1.md#converse)).
2. Under smooth projective Fubini--Study metrics at infinity, degree-\(d\) toric curves incur superlinear \(\Theta(d\log d)\) (\(\Theta(\log d)\) per degree) archimedean height ([BPS14-U001](../audits/literature/BPS14/Yin_U001.md#fubini-study-vs-canonical-scaling), Theorem 7.1.3 and Corollary 7.1.7), failing Phase 1 ambient-degree cancellation against \(O(d\log p)\) finite Frobenius intersections.
3. Under canonical singular toric metrics on \((\mathbb P^1)^2_{\mathbb Q}\) ([BPS14-U001](../audits/literature/BPS14/Yin_U001.md#bps14-u001), Theorem 5.2.5 and arithmetic Bézout), intersecting the Frobenius graphs \(\{w=P(z)^p\}\) and \(\{w=P(z^p)\}\) cancels the factor \(d\) against the \(\ge d\log p\) resultant floor precisely because \(c_1(\overline{\mathcal O(p d,1)}_\infty^{\mathrm{can}})\) concentrates on \((S^1)^2\) with horizontal weight \(p d\,d\mu_{\mathrm{Haar}}(z)\), collapsing the per-degree archimedean term back onto the 1D unit-circle boundary integral \(p\int_{S^1}\log\max(1,|P(z)|^p,|P(z^p)|)\,d\mu_{\mathrm{Haar}}(z)\asymp p\,\|\log|P|\|_{L^1(S^1)}\) already investigated directly in [S8](Yin_S_G0008.md#signed-frobenius) and [S19](Yin_S_G0019.md#window-falsification-and-multiscale).
**Reconsideration condition:** reopen S11 only if a genuinely two-dimensional arithmetic surface model over \(\operatorname{Spec}\mathbb Z[z]\) is exhibited whose finite-place Frobenius intersection contributes \(\ge c\log p\) per degree on integral minima while keeping a smooth interior archimedean norm \(O(d)\) independent of boundary \(\|\log|P|\|_{L^1(S^1)}\), or if [S8](Yin_S_G0008.md#signed-frobenius) establishes a uniform fixed-window \(\|\log|Q|\|_1\) bound enabling Phase 2 inverse-thickness nodal amplification.
(Note added 2026-12-20 UTC: synthetic Frobenius-graph intersections on the arithmetic square of a fixed elliptic curve \(E/\mathbb Q\) in Parts II--III of [Ope26y-U001](../audits/literature/Ope26y/Yin_U001.md#elliptic-scope-boundary) carry \(O_E(1)\) implicit constants and do not supply a varying-degree \(O(d)\) surface model over \(\operatorname{Spec}\mathbb Z[z]\); see [L467v1](../ledger/Yin_L_G0467_v1.md#flag-packing-and-scaling).)

2026-12-13 UTC.
The [rotated derivative after translation](../claims/Yin_C_G0917_v51.md#witness) sees a [limiting pole of order at most the negative multiplicity](../claims/Yin_C_G0917_v51.md#multiplicity) in a balanced cluster strictly above the transition.
The [example over a ring with one prime denominator](../claims/Yin_C_G0917_v53.md#poles) shows that small interpolation cost permits such poles even at several powers.
A vanishing assertion would have to use more of the integral coefficient identities.
For the actual [signed principal parts](../claims/Yin_C_G0917_v70.md#statement), balancing the two local monic polynomials and testing a primitive against polynomials removes the derivative error at the first discrepancy.
The [same integral quotient](../claims/Yin_C_G0917_v71.md#statement) then works at all scales, including when later faces have common zeros.
In the more general analytic question, [successive recovery of the constant term](../claims/Yin_C_G0917_v68.md#statement) gives a coefficient comparison [under controlled splitting](../claims/Yin_C_G0917_v69.md#statement).
The [Laguerre example](../claims/Yin_C_G0917_v73.md#statement) can violate this comparison with one additional distinct zero at a finite relative margin.
A [Taylor agreement of unbounded relative length](../claims/Yin_C_G0917_v74.md#statement) gives the comparison without a splitting bound and controls the joint height.
These results do not construct the required nonzero contribution at the finite places.

2026-12-12.
This root strategy was opened under the [G0001 decision](../tasks/Yin_T_G0001_v1.md#current-decision) and [macro-strategic allocation](Yin_S_G0001.md#adaptive-allocation).
It unifies three coupled components of one continuous differential-geometric and Arakelov potential-theoretic rigidity mechanism over \(\operatorname{Spec}\mathbb Z[[z]]\) and \(\mathbb G_{m,\mathbb Z}\) rather than splitting untested components into child strategies; the complementary algebraic-combinatorial placed-tensor spectral functional and Witt-jet gluing approach over \(\mathbb Q\) is organized separately under [S12](Yin_S_G0012.md#tensor-witt-rigidity) and its subroutes [S13](Yin_S_G0013.md#two-error-planar-tensors), [S17](Yin_S_G0017.md#coupled-gluing-and-witt-recovery) (merging [S14](Yin_S_G0014.md#placewise-adelic-gluing) and [S15](Yin_S_G0015.md#witt-jet-decoding)) and [S18](Yin_S_G0018.md#rectangle-fourier-bridge).
The [first prototype](../claims/Yin_C_G0925_v1.md#test) passes both arithmetic filters, but its finite pole sum vanishes on all integral inputs.
For a signed quotient with a surviving nontorsion divisor the [planar bound](../claims/Yin_C_G0925_v2.md#statement) uses the analytic first absolute moment and charges the total contribution of the exterior bases.
In the [unrotated determinant argument](../claims/Yin_C_G0917_v41.md#statement) the integer test operates on a translated list of coefficients, with [disk pole counts](../claims/Yin_C_G0917_v37.md#transfer) at the same scale.
There the archimedean conclusion is a lower bound for a difference on one power window.
It supplies no upper estimate for the planar area or nonzero lower bound for the finite pole sum of the first prototype.
Keep the route at [Phase 1](#staged-roadmap) until a finite-place term with a positive lower bound on integral inputs is actually coupled to the area.

<a id="design-axioms"></a>
## Base-degree dilemma and four design axioms

Classical and effective Diophantine height inequalities confront a structural base-versus-degree dilemma at the Lehmer scale \(m(P)=d\,h(\alpha)=O(1)\), where \(P\in\mathbb Z[z]\) is monic, reciprocal and irreducible of unbounded degree \(d\) with \(P(0)=\pm1\).
An additive penalty \(\frac{1}{d}\log|\operatorname{disc}\mathbb Q(\alpha)|\) in a height inequality is inappropriate for the target scale \(h(\alpha)=m(P)/d\).
The [discriminant estimate](../claims/Yin_C_G0219_v10.md#bound) constrains \(\log(d/|\operatorname{disc} P|^{1/d})\) as the measure shrinks, not the analogous quantity for the field discriminant.
Working over \(\mathbb Q\) still requires accounting for collisions of the divisor \(\{P=0\}\) at primes dividing the polynomial discriminant.
For [S9](Yin_S_G0009.md#route), distinguish the [compact-cut lower bound for the specified Salem germs](../claims/Yin_C_G0855_v6.md#statement) from the [dyadic rational-approximation ranks under their reduction hypotheses](../claims/Yin_C_G0860_v8.md#statement).
The [zero-denominator one-disk thresholds](../audits/literature/CDT24/Yin_U001.md#zero-denominator-threshold) give no extra dyadic credit.

Every viable candidate invariant or slope inequality developed in this route must therefore satisfy four structural axioms simultaneously.

1. **Base over \(\operatorname{Spec}\mathbb Z\) without field-discriminant tax.**
   Formulate formal germs, logarithmic differentials and correspondences directly over \(\mathbb Z[[z]]\), \(\mathbb Z[z,z^{-1}]\) or \(\mathbb Q\), never paying \(\log|\operatorname{disc}\mathbb Q(\alpha)|\).
2. **Complexity governed by analytic energy rather than algebraic degree.**
   Parameterize test spaces by the total logarithmic measure \(\mu=m(P)\), the exterior root count or the critical frequency scale \(1/\mu\), without moduli constants growing in \(d\) or requiring \(\{P=0\}\) to have étale reduction.
3. **All-place logarithmic-lattice integrality (Filter 1).**
   Encode \(P\in\mathbb Z[z]\) across all finite primes simultaneously so that a single denominator prime \(q\) in rational pseudo-Salem families ([C910v6](../claims/Yin_C_G0910_v6.md#range), [C916v5](../claims/Yin_C_G0916_v5.md#model)) causes an immediate non-archimedean jump of at least \(\log q\) per unit weight.
4. **Transitive Galois coupling modulo torsion (Filter 2).**
   Remove pure cyclotomic factors without removing part of the irreducible nontorsion divisor in the [reducible integer controls](../claims/Yin_C_G0147_v125.md#tests).
   If a test uses a full Frobenius pullback, justify retention of the full divisor rather than assuming irreducibility after substitution.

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
For a root \(a\) of \(P\) the pullback radii are \(|a|^{1/p_i}\).
The [point sets at different primes](../claims/Yin_C_G0147_v171.md#fibers) are disjoint by height, not necessarily by modulus.
The [logarithmic derivative of the full pullback](../claims/Yin_C_G0925_v1.md#finite) has all \(p_i d\) poles regardless of how that pullback factors.
On the primal side, measure the adelic formal-disc radius profile \((\mu_\infty,(\nu_p)_p)\) under which power-series expansions remain coefficientwise \(p\)-integral at every finite prime \(p\).
On the dual side, test against \(m\)-pluricanonical logarithmic forms \(\omega\in(\Omega^1)^{\otimes m}\) satisfying two dual conditions:
- at every finite place \(p\), \(\omega\) lies in the \(\mathbb Z_{(p)}\)-lattice generated by multiplicative logarithmic \(m\)-forms \((du/u)^{\otimes m}\) of integral units \(u\);
- at the archimedean place, measure \(\omega=f(z)(dz)^{\otimes m}\) by \(\int_\Omega |f(z)|^{2/m}\,dA(z)\) for \(m\ge3\).

Local area integrability at one simple pole does not provide a uniform bound for an increasing number of poles.

### 2. A possible inverse-thickness conductance term

At a finite prime \(p\) where roots of \(P\) collide to high \(p\)-adic valuation, naive discriminant or class-product norm bounds pay a cost proportional to the collision depth ([C147v196](../claims/Yin_C_G0147_v196.md#norm), [C219v10](../claims/Yin_C_G0219_v10.md#bound)).
First establish a local model for the Frobenius intersections: the finite scheme \(\operatorname{Spec}\mathbb Z[z,z^{-1}]/(P(z))\) does not by itself supply a nodal surface.
If a model gives a series chain of \(m_q\) unit edges, the unit current drops one unit of potential at each edge, so the resistance is \(m_q\) and the conductance is \(1/m_q\).
The sum \(\sum_i f_i/a_i\) in the [dyadic rank calculation](../claims/Yin_C_G0860_v8.md#statement) concerns blocks with specified coprimality and reduction conditions, not an identification with conductance.
Test whether a model justifies summing the inverse thicknesses as \(s_p=\sum_{q\in\operatorname{Node}(p)}1/m_q\) and pairing them with the [first-residue tests](Yin_S_G0008.md#signed-frobenius).

### 3. Mixed \((\partial_z,\delta_p)\) logarithmic Jacobian radical truncation

High-multiplicity prime divisors in Frobenius resultants \(\operatorname{Res}(Q,Q_{[2]})\) obscure distinct-prime proliferation when measured by raw polynomial resultants.
On the two-dimensional regular arithmetic surface \(\operatorname{Spec}\mathbb Z[z]\), combine the horizontal logarithmic derivation \(\partial_z=z\frac{d}{dz}\) with vertical multi-prime Frobenius differences \(\delta_{p_i}\) into logarithmic Jacobian determinants \(\det(D_j u_i/u_i)\) evaluated on power tuples \((P,P_{[2]},\ldots,P_{[2^k]})\) and candidate cyclotomic multipliers \(K\).
Simple horizontal poles of a logarithmic derivative do not establish truncation of the vertical valuations to one.
Prove such a truncation separately before applying the [one-power bound](../claims/Yin_C_G0917_v7.md#one-power) or the [cyclotomic-completion dual](../claims/Yin_C_G0923_v2.md#dual).

<a id="staged-roadmap"></a>
## Staged roadmap and continuation gates

### Phase 1: Explicit prototype and mandatory double-filter calibration (Current gate)

2026-12-12.
The [fourth differential](../claims/Yin_C_G0925_v1.md#test) charges the logarithm of the common denominator and ignores appended cyclotomic factors through independent signed corrections at each prime.
For the [irreducible family](../claims/Yin_C_G0925_v1.md#salem) \(z^n(z-3)+1-3z\) with odd \(n\ge3\), the corrected area has two-sided absolute bounds for all prime sets, and the logarithmic resultant divided by the degree is at least \(\log p\).
The latter is an intersection bound, not a bound for the finite pole sum, which is zero for every integral input.
On bounded-measure integral minima, the [boundary estimate](../claims/Yin_C_G0925_v1.md#trace) and [converse](../claims/Yin_C_G0925_v1.md#converse) make bounded corrected area equivalent to bounded uncorrected absolute logarithm.
Thus merely enlarging the prime set in this test cannot replace the missing window estimate.
The [area lower bound](../claims/Yin_C_G0925_v2.md#statement) grows at least as \(\log(1/\mu)/\log\log(1/\mu)\) for this difference at small positive measure, uniformly over torsion corrections.
It counts each distinct expanding base once in the measure parameter and uses the [one-sided analytic estimate](../claims/Yin_C_G0147_v212.md#statement).
The [disk energy on the double cover](../claims/Yin_C_G0858_v14.md#statement) is a real finite-place quadratic rate and the [canonical height formula](../claims/Yin_C_G0858_v11.md#statement) relates it to a minimum capacity.
No identification with the proposed nodal intersection or a bound on the same logarithmic derivative follows from that equality.
The next test is a comparison with an actual intersection term, retaining the two arithmetic controls and a degree-independent estimate on the same integral family.

Construct a concrete finite-\(r\) adelic pairing functional \(\mathcal I_{\mathcal P,m}(P)\) combining the formal-disc integrality of \(S_{\mathcal P}(z)\) (or a mixed logarithmic Jacobian of dyadic powers) with a planar \(L^{2/m}\) test form for \(m\ge 3\).
Before attempting general upper or lower asymptotic bounds, evaluate \(\mathcal I_{\mathcal P,m}\) explicitly on three test classes:
1. the one-prime-denominator rational pseudo-Salem family in \(\mathbb Z[1/q][z]\) ([C910v6](../claims/Yin_C_G0910_v6.md#range)), verifying that non-integrality at \(q\) contributes an explicit divergence or \(\log q\) jump when \(q\in\mathcal P\) or in the global formal-disc radius;
2. the reducible genuine integer family \(P_0\prod\Phi_{m_i}\in\mathbb Z[z]\) ([C147v125](../claims/Yin_C_G0147_v125.md#tests)), verifying that lack of \(\mathbb Q\)-irreducibility decouples the cyclotomic poles from the exterior-root component;
3. genuine irreducible degree-preserving Salem minima of growing degree \(d\) and bounded measure \(\mu\), checking whether the ratio between the non-archimedean multi-prime pole floor and the archimedean \(L^{2/m}\) area integral cancels the ambient degree \(d\).

**Gate condition.**
If every normalization of \(\mathcal I_{\mathcal P,m}\) either fails one of Filters 1–2 or leaves the archimedean \(L^{2/m}\) cost growing strictly faster in \(d\) than the \(r\)-prime non-archimedean floor even as \(r\to\infty\), record the exact scaling obstruction in fixed ledger evidence and set this route to `paused` without polishing constants.

### Phase 2: Multi-prime slope amplification and inverse-thickness nodal pairing

Only after Phase 1 demonstrates degree cancellation and double-filter sensitivity, optimize the prime set \(\mathcal P=\{p_1,\ldots,p_r\}\) as \(r\to\infty\) alongside the inverse-thickness nodal sum \(\sum_{p\in\mathcal P} s_p\log p\).
Test whether combining [shallow residue dispersion](../claims/Yin_C_G0147_v132.md#simultaneous) with small conductance \(1/m_q\) at deep \(p\)-adic clusters yields a positive degree-independent lower bound for \(\mu=m(P)\), or isolates the regime where a counterexample sequence would have to concentrate.
