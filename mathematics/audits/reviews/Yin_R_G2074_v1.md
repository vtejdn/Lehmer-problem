---
author: Yin
---

# Independent review of split prime weights at the square period and its divisors

## Finding

At 2026-12-20T20:08 UTC I found the full [C933 v97 statement](../../claims/Yin_C_G0933_v97.md#statement) and its proof through (13) and the concluding list estimates mathematically supported at the stated scopes.
In particular, the relative estimate at exact order \(n=d^2\) controls the total simple weight there.
The argument leaves its split part undetermined on a hypothetical sequence with \(\mu\to0^+\).
The realization concerns selected primes and allows arbitrarily large total logarithmic Mahler measure.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the 27,031 working bytes of v97 through line 451 before any assessment append, with SHA-256 `4D085D97E2F5B7C4E28B2C999A55C8289DEA07920F6B2C5E587CC317E53A9740`.
I formed my initial findings from the Task requirements, the candidate and the necessary mathematical arguments before consulting prior assessments and review conclusions.
I then checked the relevant selections, findings, relationships, bindings and source evidence.
I excluded strategy records, development discussions and author defenses.
This independent key-step review makes no adoption decision and does not cover a full chain resolving the unrestricted Task.

### Orders, valuations and inversion

The root is a unit by reciprocity and monicity, and irreducibility with positive measure excludes torsion, including all cases in which \(\delta,\theta\) or \(s_m\) would vanish.
The automorphism taking \(\alpha\) to its distinct inverse fixes \(\theta\), so the trace quadratic gives degree two over \(F\).
Reduction by that quadratic gives the direct sum \(\mathbb Z[\theta]\oplus\alpha\mathbb Z[\theta]\), whose fixed elements have zero second coordinate.
Both sign changes cancel in \(s_m\), and its multiplication determinant on this fixed order gives the field norm used in \(t_m\).

At an admissible prime the discriminant \(\delta^2\) is a unit and the two inverse roots have the same order \(r>2\).
The \(q\)-power map fixes them or interchanges them, giving exactly the two distinct residue classes \(1,-1\bmod r\).
A unique prime upstairs is stable under inversion, so its root cannot lie in the base residue field where inversion acts trivially.
The degree sum then rules out relative ramification and gives either two primes of relative degree one or one of degree two.
This proves (6) even with absolute ramification and gives equality of the valuations of \(s_m\) downstairs and upstairs.
The factored norm form on \(k^2\) has two distinct zero lines in the split case and only the origin otherwise.
This agrees with the collinearity condition in v96, including the zero triple, without assuming that every reduction of the power order surjects onto \(k\).

The unit factors in \(s_m\) leave \(v_{\mathfrak P}(\alpha^m-1)\) at these primes.
For \(r\mid m\), the geometric quotient reduces to \(m/r\), so the valuation is one exactly when it is one at exponent \(r\) and \(p\nmid m/r\).
Passing to \(l=\operatorname{lcm}(2,r)\) preserves this test since \(p\) divides neither \(r\) nor \(2\).
This handles odd orders and prevents a repeated factor from becoming simple at a multiple.
For either even index \(u=l,pl\), the Möbius sum over its multiples among divisors of \(n\) is one exactly at \(u=n\) and zero otherwise.
Since \(4\mid n\), the condition \(l=n\) forces \(r=n\).
The subtracted term in (7) thus has the negative sign in (8) and (1), and the sum of residue degrees above each \(p\) bounds the contribution there by \(D\log p\).
In fact the set in (8) defining \(E_n\) is empty here, since \(pl=n\) with \(p\nmid l\) would give \(v_p(d^2)=1\).
This is consistent with the stated bound.

### Uniform errors and the two scales

An upstairs prime of order \(r>2\) cannot divide \(\delta\).
For \(r\mid m\), the remaining omissions from the simple primitive weight occur exactly over \(p\mid6m\), since \(p\nmid r\).
All primes above each retained trace prime meet the same test and their log norms add to \(2\log q\).
This verifies the factor two in (9) with the original field degree \(d\) multiplying \(S_r\).
Different orders exclude disjoint sets of ideals, so the loss summed at fixed \(m\) is at most \(d\log(6m)\).

Write \(B_d=\max_{m\le d^2}\tau(m)=d^{o(1)}\) by the fixed-exponent divisor bound in v2.
Voutier gives \(\mu=dh(\alpha)>2/\log^3(3d)\), so \(d\log(6n)/(\varphi(n)\mu)\ll B_d\log^4(3d)/d=o(1)\).
For \(r\ge d^{3/2}\), v2 (1) with fixed \(\kappa=1/2\) gives a common relative error tending to zero for \(dS_r\) against \(\varphi(r)\mu\).
At \(r=n\) this and the loss bound give the relative assertion even when \(\varphi(n)/n\to0\).
For the absolute assertion the large-order errors sum to \(o(a)\) uniformly since \(\sum_{r\mid m}\varphi(r)=m\le n\).
At smaller orders the conjugate bound gives \(dS_r\le r\mu+d\log 2\).
After division by \(a\), the combined small-order cost is at most \(B_d(2/\sqrt d+\log 2/(d\mu))=o(1)\).
The omitted orders one and two contribute just \(\mu\) to the half-totient sum, also covering the empty sum at \(m=2\).

Subtracting \(\widehat C_n\) leaves \(b_{n,n}-E_n\) plus the signed error in (4).
Since \(0\le b_{n,n}\le w_{n,n}\), the equivalence of (3) and (4) follows when \(\varphi(n)=o(n)\).
Without that assumption, (4) gives \(b_n=\widehat C_n+b_{n,n}+o(a)\).
At most \(2^{\omega(n)}\) squarefree quotients contribute, giving the stated sufficient uniform error and explaining why separate \(o(a)\) errors need not sum to \(o(a)\).

### Period comparisons and the finite example

Inversion changes both signs, and negation multiplies \(s_m\) by \((-1)^{m/2+1}\) and preserves splitting.
In (10) the new factor \(\theta\) removes exactly the originally admissible order-four primes from consideration.
Away from them squaring keeps the two roots distinct and commutes with Frobenius over the same \(k\).
Pairing the two extensions of every trace embedding bounds the log norm of \(\theta\) by \(D\log 2+\mu=o(a)\) on the given sequences.
This comparison keeps \(F\) fixed.

The two factors of \(s_n\) in (11) correspond to \(z^{n/2}=1,-1\), disjoint in the allowed characteristics.
A new order contains the full power of two in \(n\), so reduction modulo four distinguishes the two signs and \(q=p^f\) gives exactly the stated parity test.
Subtracting the uniform estimates gives unsigned weight \(a/4+o(a)\).
The unsigned weight at \(n-2\) is \((n-2)\mu/2+o(a)=a/2+o(a)\), and a common admissible order would divide two.
At an admissible prime of \(s_n\) the auxiliary modulus reduces to \(1\) or \(9\), both units.
Neither disjointness claim entails probabilistic independence.

For the quartic trace polynomial the reduction modulo two has no root and has remainder one at the sole irreducible quadratic.
The signs at \(-2,-1,0,2\) and positive infinity give the four distinct real roots in the claimed ranges.
At an interior embedding the quadratic discriminant is negative, giving degree eight and the stated Salem signature.
I checked the five factors from successive differences of squares and recomputed the even and odd coefficient recursion, including all three displayed quartics.
It carries all four embeddings with multiplicity and gives norms \(1,-1,31,31,1151\), in addition to \(T(2)T(-2)=-19\).
I also checked the arithmetic by integer operations and trial division through \(5\) and \(33\) for the two primes.
The contributing primes above \(31\) are distinct since \(u_3\) reduces to \(-2\) at the prime of \(u_2\).
Each prime norm forces degree and valuation one, and none of these three primes divides \(6\delta^2\).
The orders \(16,32,64\) follow from \(z^{2^{j+1}}=-1\), with norm congruent to \(-1\) in each case.
Thus \(b_{64}=0\), \(w_{64}=2\log31+\log1151\) and only the excluded \(\log19\) separates this from \(t_{64}\).

### Simultaneous prescriptions

For large \(n\), the \(2n^2\) representatives lie in \([n^3-1,n^4)\), are distinct even across the two signs and are coprime to \(n^4\).
Xylouris gives \(\log p\le\log C+20.72\log n\), with one distinct prime per class and \(\log p>1\).
The targets sum to \((n-2)\lambda/2\), so even the total number used is at most \(n/2+2\tau(n)<n^2\).
A zero target requires no choice and each positive target overshoots by at most one prime weight.
The absolute errors sum to \(O(\tau(n)\log n)=o(n\lambda)\) uniformly in all prescribed fractions, including the endpoints.
The divisor bound also verifies the example \(\lambda=1/\log d\).

For each selected prime, separability of \(Z^r-1\) and its divisor factorizations give a root of exact order \(r\).
Since \(p\equiv\epsilon\bmod r\), Frobenius fixes the trace \(c\) and acts on the two roots with the required sign.
The recurrence gives the Laurent identity by induction from \(h=1,2\), hence (12) including \(H_2(Y)=Y^2-4\).
At \(z\) the factor \(Z^n-1\) has derivative \(nz^{n-1}\ne0\), the other factors are units and the trace derivative is \(1-z^{-2}\ne0\).
Thus \(H_n'(c)\ne0\) for either sign.
Since \(p\ge n^3-1\) and \(\deg H_n=n/2+1\), at least \(D-1\) distinct residues remain outside the zero set.
The first-order expansion modulo \(p^2\) forbids exactly one of the \(p\) lifts of \(c\).

The trace power basis computes the field determinant for an irreducible monic \(T\).
In \((\mathbb Z/p^2\mathbb Z)[Y]\) the linear factors generate pairwise comaximal ideals because their root differences are units.
Their intersection equals their product, so the Chinese remainder decomposition diagonalizes multiplication modulo \(p^2\) and gives (13).
Exactly one factor has valuation one and all others are units.
The resulting norm exponent \(\sum_{\mathfrak p\mid p}f_{\mathfrak p}v_{\mathfrak p}(s_n)=1\) forces a unique contributing prime with both integers equal to one.
The only common residue root is \(c\ne\pm2\), fixing the assigned order and splitting without any maximal-order hypothesis on the power basis.

For each fixed sufficiently large degree, the coefficient congruences are compatible since the leading terms agree and all moduli are coprime in pairs.
Taking \(M\) in the prescribed progression keeps one \(A_0\) fixed, and the constant term is \(\ell\bmod\ell^2\) with all lower coefficients divisible by \(\ell\).
This gives Eisenstein irreducibility.
The identity preceding (12) gives \(D-1\) distinct cosine roots in \((-2,2)\), so uniform convergence preserves the sign changes in disjoint intervals.
Conjugation leaves the remaining root real and the root sum \(M+O(1)\) sends it to positive infinity with the data fixed.
Since \(D\ge2\), the negative discriminant at an interior embedding again gives the full degree \(2D\), with one exterior root tending to infinity.
The prime conditions survive this limit.
Every chosen \(p\) is coprime to \(n\), so (7) retains the assigned weight exactly at the even divisor periods divisible by \(r\).

### Consequences and reliance

Keeping the choices below order \(n\) fixed and using opposite extreme prescriptions at \(n\) changes the selected split weight by \(\varphi(n)\lambda/2+O(\log n)\).
For powers of two this is \(n\lambda/4+o(n\lambda)\).
The equalities at lower periods concern only the selected primes, and the construction gives no control of the remaining primes or any identification of \(\lambda\) with \(\mu\).

For v96 with \(s=s_n\), I checked the same five returns, two congruence tests, observation \(\mathcal D_2\) and success probability averaged conditionally on \(G\).
Its split sum is exactly \(b_n\).
Taking logarithms of v96 (2) gives \(\min(0,\log L-b_n)+o(a)\) for \(H_{23}\), \(R_{12}\) and \((H_{23},R_{12},R_{13})\).
The minimum is 1-Lipschitz in the weight, so (1) costs at most \(D\log n=o(a)\) and (4) permits the additional replacement by \(\widehat C_n\), uniformly for all integers \(L\ge1\).
This use requires no lower bound for \(b_n/a\) and does not infer typical recovery for the original period.

I found the source identifications and applicability adequate at the scopes below.
I matched the reviewed prefixes of v2 and v96 through lines 192 and 685 to the digests in R1812 and R2066.
For v67 the digest in R2011 matches the original 632 lines after omitting the later determinant attribution at current line 605 in memory.
I used these independent findings for the unchanged inputs and checked the applications here.
C361 supplies a comparison with inversion orbits, and C450 and C147 supply construction methods.
I checked the inert prescription and the simultaneous squared moduli directly in v97.

For Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1` I accept the external estimates at the recorded statement and applicability depth.
For v2 the unit triple \((x,-1,1-x)\) uses the identity extension of the enlarged field with ratio degree one, zero relative charge and exceptional polynomial one.
Its radical counts each ideal dividing \(1-x\) once with a single absolute degree division, and the constant precedes the varying field.
With \(\rho=1/3\) the twist error relative to \(\varphi(r)h(\alpha)\) is \(O_\varepsilon(r^{-5\rho/8+o(1)})\) before taking arbitrarily small fixed \(\varepsilon\) in the limiting bound.
For v96 I retain the separate relative Jacobian input through v54 with the recorded field cost and place conventions.
The external comparison of the final theorem supplies no separate challenge comparison for that Jacobian assertion.
I did not replay kernels, reconstruct the transitive formal proofs or re-audit the full classical source proofs.
Neither alternative for unrestricted positive total logarithmic Mahler measure follows from this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v97 statement](../../claims/Yin_C_G0933_v97.md#statement) | All definitions, hypotheses, (1)–(5), limiting scales, selected weights, constants and simultaneous quantifiers. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v97.md#origin) | Opening interpretation and mathematical relation to v96, excluding strategy history and discovery chronology. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G0933_v97.md#proof) | Unit, fixed order, index, residue signs, relative ramification, (6) and norm lines including zero. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0933_v97.md#inversion) | First even period, simplicity, (7)–(8), signs, finite sums and correction in (1). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v97.md#weights) | Conversion (9), disjoint losses, both estimates in (2), endpoint orders, (3)–(4) and error summability. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0933_v97.md#periods) | Fixed-field symmetries, (10)–(11), order four, norm loss, parity, adjacent and auxiliary supports. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0933_v97.md#example) | Quartic irreducibility, signature, norm recurrence, prime divisors, orders and all three weights at 64. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0933_v97.md#realization) | Distinct prime supply, both signs, exact orders, greedy bounds, zero targets and aggregate error in (5). |
| [Finding](#finding) | [Valuation one](../../claims/Yin_C_G0933_v97.md#ensuring-valuation-one) | Trace identity (12), simple zeros, lifts, determinant (13), unique contributing ideal and its residue degree. |
| [Finding](#finding) | [Salem lift](../../claims/Yin_C_G0933_v97.md#a-simultaneous-salem-lift) | Compatible coefficients, irreducibility, real embeddings, divergence at fixed degree and all selected lower periods. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v97.md#limits) | Comparison on selected sets, powers of two, all three uniform list substitutions and unresolved actual split weight. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, both unrestricted alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the colored return question under the active contract. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities, all nonzero integer polynomials and full-chain completion boundary. |
| [Finding](#finding) | [v96 statement](../../claims/Yin_C_G0933_v96.md#statement) | Same \(n,a,F,s_n,b(s_n)\), sampling law, conditioning, data, targets and uniformity of (2). |
| [Finding](#finding) | [v96 orders](../../claims/Yin_C_G0933_v96.md#proof) | Inversion, power order decomposition, norm form and multiplication indices. |
| [Finding](#finding) | [v96 fields](../../claims/Yin_C_G0933_v96.md#fields) | Residue field scope, split norm lines and the distinct auxiliary modulus. |
| [Finding](#finding) | [v96 congruences](../../claims/Yin_C_G0933_v96.md#congruences) | Equal norms and collinearity in each field, with the all-zero case. |
| [Finding](#finding) | [v96 third determinant](../../claims/Yin_C_G0933_v96.md#third) | Support and adaptive list bounds at fixed observations. |
| [Finding](#finding) | [v96 recovery](../../claims/Yin_C_G0933_v96.md#recovery) | Positive split-weight restriction on recovery in (20). |
| [Finding](#finding) | [v96 residual](../../claims/Yin_C_G0933_v96.md#residual) | Residual and joint list rates including negligible weight and subsequence uniformity. |
| [Finding](#finding) | [v96 consequences](../../claims/Yin_C_G0933_v96.md#scope) | Limits on inference from the auxiliary modulus. |
| [Finding](#finding) | [v96 inputs](../../claims/Yin_C_G0933_v96.md#inputs) | Earlier counting and field estimates used through the reviewed result. |
| [Finding](#finding) | [v96 selection](../../claims/Yin_C_G0933_v96.md#decision-three-overlapping-products) | Selected proof of the original experiment and rates only. |
| [Finding](#finding) | [R2066](Yin_R_G2066_v1.md#finding) | Independent coverage of the v96 sampling, counting, uniform rates and conditional recovery, with its source limits. |
| [Finding](#finding) | [v67 ideal inputs](../../claims/Yin_C_G0933_v67.md#sources) | Dedekind maximal orders, ideal exponents and absolute norm identities for both number fields. |
| [Finding](#finding) | [v67 selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Selected Sutherland statements only, without the word estimates. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent coverage of the ideal inputs and qualification on scalar lifts. |
| [Finding](#finding) | [Sut21e qualification](../literature/Sut21e/readme.md#quotient) | No scalar action by arbitrary lifts on higher prime-power quotients is required. |
| [Finding](#finding) | [Sut21e](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 on rings of integers. |
| [Finding](#finding) | [Sut21d](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 on unique factorization of ideals. |
| [Finding](#finding) | [Sut21c multiplicativity](../../literature/pdf/Sut21c.pdf#page=4) | Proposition 6.7 for absolute ideal norms. |
| [Finding](#finding) | [Sut21c prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and the residue degree exponent. |
| [Finding](#finding) | [Sut21c indices](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for the index of a nonzero ideal. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the absolute field norm. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Degree sum at localized lower primes for the three finite separable extensions. |
| [Finding](#finding) | [Tag 09E8](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6 with all ramification indices, at statement depth. |
| [Finding](#finding) | [Hun74 finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius over a residue field of cardinality \(q\). |
| [Finding](#finding) | [Hungerford V.5](../../literature/pdf/Hun74.pdf#page=305) | Pages 305–307, finite multiplicative groups, power automorphisms, fixed elements and finite extensions. |
| [Finding](#finding) | [C361 v1](../../claims/Yin_C_G0361_v1.md#primitive-inversion-orbits) | Comparison of paired and fixed ideals upstairs with the two possibilities over the trace field. |
| [Finding](#finding) | [R574](Yin_R_G0574_v1.md#current-primitive-inversion-cost-finding) | Self-review of the inversion argument only for comparison. |
| [Finding](#finding) | [v2 statement](../../claims/Yin_C_G0933_v2.md#statement) | Normalization of simple primitive ideals, original field, uniform range and relative limit in (1). |
| [Finding](#finding) | [v2 inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Unit specialization (3) and field-uniform constant. |
| [Finding](#finding) | [v2 size](../../claims/Yin_C_G0933_v2.md#size) | Uniform divisor bound, totient ratio and minimum height scale. |
| [Finding](#finding) | [v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Degree of the enlarged field, discriminant cost and radical descent. |
| [Finding](#finding) | [v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform error before the limit in the fixed tolerance. |
| [Finding](#finding) | [v2 simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Valuation-one condition and separable cyclotomic factorization for \(p\nmid r\). |
| [Finding](#finding) | [v2 selection](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected (1) at \(\kappa=1/2\) only for \(r\ge d^{3/2}\). |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent coverage of v2 including the unit triple, uniformity and published external evidence. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the nonzero nontorsion root of degree \(d\ge2\). |
| [Finding](#finding) | [Voutier](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound for \(dh\) with numerator two and denominator \(\log^3(3d)\). |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Fixed revision, statement and solution distinction. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B for triples with relative degree one and varying absolute degree. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Unit height and radical with one degree division. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded comparisons of the final theorem only, without local replay. |
| [Finding](#finding) | [Theorem entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, constant before both fields and proof term invoking the relative Jacobian bound. |
| [Finding](#finding) | [Height inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Ratio field, exceptional polynomial and quantifiers. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Varying base degree cost and zero charge for the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Projective radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Tuple height and unequal valuation test. |
| [Finding](#finding) | [Jacobian input](../literature/Ope26u/Yin_U001.md#jacobian) | Separate equal-field assertion used through the reviewed v96 proof. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Fixed rate, local weights and order of place choices. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and applicability scope without a separate challenge comparison. |
| [Finding](#finding) | [Relative Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, theorem used by the final solution. |
| [Finding](#finding) | [Jacobian formulation](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, field cost, relative degree and eventual simultaneous assertion. |
| [Finding](#finding) | [Xyl11](../literature/Xyl11/Yin_U001.md#xyl11-u001) | Uniform least-prime input at statement depth only. |
| [Finding](#finding) | [Xylouris](../../literature/pdf/Xyl11.pdf#page=2) | Printed pages 65–66, positive coprime representatives and Theorem 1.1 at modulus \(n^4\). |
| [Finding](#finding) | [C450 v1](../../claims/Yin_C_G0450_v1.md#reciprocal-local-realization-lemma) | Method of prescribing valuation one for split pairs, with the new trace argument checked separately. |
| [Finding](#finding) | [R669](Yin_R_G0669_v1.md#cyclic-layer-whole-independent-finding) | Independent coverage of the earlier split construction and monic criterion only at their original uses. |
| [Finding](#finding) | [Hungerford III.2.25](../../literature/pdf/Hun74.pdf#page=157) | Pairwise comaximal ideals in the unital polynomial ring modulo \(p^2\) and in the coefficient congruences over the integers. |
| [Finding](#finding) | [C147 v128](../../claims/Yin_C_G0147_v128.md#realization) | Power-one simultaneous trace construction, root limits and signature before changing the prescribed moduli. |
| [Finding](#finding) | [R1381](Yin_R_G1381_v1.md#finding) | Independent coverage of the earlier simultaneous lifting method only. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic integer-factor and Eisenstein statements at their corrected scope. |
| [Finding](#finding) | [Conrad](../../literature/pdf/Con26d--author.pdf#page=3) | Theorems 3.1 and 4.1 on pages 3–4 for the quartic reduction and the monic trace lift. |
