---
author: Yin
---

# Height cost for a fixed Salem factor with a long gap in real neutral padding

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:30 UTC I found [C917 v210](../../claims/Yin_C_G0917_v210.md#statement) supported in full at its stated scope.
Fix \(P,Q,k,H,\kappa,t_0\) as in the theorem and any \(\delta>0\).
Under (1) and \(Ns_N\ge t_0\), simultaneous values of modulus at most \(e^{-\delta N}\) on \(Z\) force \(L_N\ge\epsilon N\) for some uniform \(\epsilon>0\) at all sufficiently large even degrees.
Both short-gap examples establish the claimed failures of estimates.
They leave divisibility with a merely diverging gap open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and scope and verified SHA-256 `B629B20967C3AEA6EA1F9345CB3FE2BBB77289D1603E3A88214EDC2B30C911D0` before reading the working file, prior to any decision append.
I read the rules and Task context, examined the complete candidate and checked the mathematical inputs.
The candidate named the dependency reviews, and the passage on the negation of (C) in v193 appeared alongside that earlier claim's assessment.
I formed my first findings on v210 before reading any earlier review findings, then compared the applicable dependency reviews and their bindings with the uses below.
There was no `mathematics/erratum.md`.
This finding covers the fixed proof and its limits and makes no Claim or Task decision.

### The uniform implication and the entire padding

Failure for one fixed \(\delta>0\) gives arbitrarily large even counterexamples for each \(\epsilon=1/n\).
Taking strictly increasing degrees gives precisely the sublinear heights and simultaneous exponential upper bound used in the contradiction.
Conjugation preserves the tested moduli since the output has real coefficients.

After reducing \(\kappa\) as allowed, \(J<q=\lfloor\kappa N\rfloor<N/2\) eventually.
The constant terms are one, so congruence modulo \(z^q\) persists under the logarithmic derivative multiplied by \(z\).
The roots on the unit circle, counted with multiplicity, bound all padding power sums by \(N-d\).
For \(H>0\), \(aH\le q-1\) places every power sum in the Newton recurrence within that congruence.
The \(i\) summands each have modulus at most \(N^i\), and division by \(i\) gives the claimed bound.
Outside radius \(2N\) the relative sum of the lower terms is bounded by \(\sum_{i=1}^H 2^{-i}<1\).
Since \(a\) grows linearly, taking \(a\)-th roots gives (4), also allowing missing factors.
For \(H=0\) the constant prefix gives \(p_j(C_N)=0\) for \(1\le j<q\) directly.

The logarithm of \(C_N\) normalized at zero is analytic in the open disk.
On the prescribed circle the initial sum in (5) is \(O(H\log N)\) and the tail is \(O(N^{1-A\kappa}/\log N)\), including the rounding of \(q\).
Recovering any coefficient costs at most \(\rho_N^{-N}=N^A\).
This gives (6) even for arbitrary real middle coefficients subject to the neutral root and gap conditions.
The bounded inverse roots admit a joint convergent subsequence, and every limiting factor is nonzero inside the disk.

### From the heat equations to two powers

The collision probability in sampling with replacement is at most \(\binom j2/N\), with a difference of conditional means of modulus at most two.
This verifies (7) for the normalized kernel, including repeated roots.
Reciprocity reflects exactly the two disjoint ends in (8).
On the remaining interval the damping exponent is at least \(t_0 q(N-q)/N\), linear in \(N\).
It absorbs both (6) and the number of terms.
At \(r\) the reflected end costs only \(O(r^{N-J})\), giving one common positive exponential rate in (9).

The bound on \(x e^{-x/2}\) for \(x=t_Nj\ge0\) makes (10) uniform before any upper bound on time.
Since \(D(ur)\ne0\) and \(P(0)=1\), the interior equation forces \(P(ur)=0\) and \(0<|u|\le e^{-t_0}<1\).
It follows that \(e^{-t_N}\ge |u_N|\) stays bounded below and both specialized parameters remain bounded.
For either sign of \(u\), distinct vanishing neutral pairs use disjoint sets of four nonreal roots, separate from the real reciprocal pair.
Fewer than two usable pairs would require \(2+4(m-2)=2e-6\ge e\) roots, including at \(e=6\).
The two chosen denominators therefore have nonzero limits.
Only (9) supplies the exponential accuracy used after this selection.

The nonzero constant term of \(G\) ensures injectivity of multiplication by \(G\).
Counting monomials through degree \(M\) leaves at most \(D_*(M+1)\) dimensions modulo its multiples, even if its degree drops to zero.
The fixed choice of \(l\) gives more columns than this.
The first dependent column is a product \(U_{ab}\), and its coefficient after clearing the invertible minor is nonzero.
Independence of the preceding columns makes the solution on the chosen rows valid on every row.
All minors have bounded size and involve boundedly many operations on fixed algebraic numbers and the two prefixes in the fixed field \(E\).
Their heights are \(o(N)\), hence their moduli are at most \(\exp(o(N))\) at the chosen embedding.
The same upper bound holds for the specialized \(V_N\).
Dividing by \(B_1^lB_2^l\) and using \(A_i/B_i=\zeta_i^N+O(e^{-c_1N})\) costs only a subexponential factor, proving (13) with a smaller positive rate.
This uses no height for the times or for any omitted coefficient.

### Power separation and source scope

In the splitting field of \(Q\), sending one representative to \(\beta\) sends its inverse to \(r\) and leaves the other pair on the circle.
Taking absolute values in any torsion relation isolates the selected exponent.
Doing this for each pair shows that distinct exponent vectors give bases with nontorsion quotient.
There is no need to fix the coefficient field under those automorphisms.

I checked the moving-coefficient argument of C345 v436 at power \(N\) on a fixed nonempty support.
Outside the fixed places the absolute logarithms of the coordinates sum to at most twice the sum of the coefficient heights.
For at least two terms the coordinate proximities thus total the support size times the projective height up to \(o(N)\).
For a nonzero exponentially small sum the change of form at the chosen place gains a positive multiple of \(N\) up to \(o(N)\), sufficient since the projective height is \(O(N)\).
The Subspace Theorem then gives a fixed relation on a subsequence.
Exact zeros give such a relation immediately.
After choosing a minimal subsum and dividing by one term, each remaining coordinate has outside-place sum \(o(N)\) and height at least \(N h(\theta_i/\theta_j)-o(N)\) with positive slope.
Thus for \(p\ge2\) remaining coordinates each separately satisfies the almost-unit condition for any fixed \(0<\delta'<1/(p(p+1))\).
Minimality excludes vanishing subsums, so finiteness contradicts growth.
For \(p=1\) the coordinate would equal one, and an original singleton support is bounded below directly by the local height inequality.
Consequently the lower bound with rate \(c_2/2\) contradicts (13), including possible exact cancellation.

I found the source evidence sufficient for these uses.
I reused the recorded primary checks of Xiao's arXiv v3, Definition 1.2, Remark 2.9, Theorem 2.1 and Lemma 2.11, accepting the two results at statement scope.
The Smy08 source unit records the absolute height normalization, the finite-place contribution and the height-zero criterion for nonzero algebraic numbers.
Mas12, Problem 7(a), identifies the Newton identities derived in the proof.
I did not re-audit the external proofs.
The earlier splitting and elimination arguments in v197 and v200 serve only as comparisons.

### Short gaps and the limits of the obstruction

For even \(n\), both \(N=n^3\) and \(N=n^3+2\) are even, and the two middle blocks are disjoint for large \(n\) and reverse into one another at degree \(N\).
One can fix \(t\ge t_0\) with \(P(e^{-t}\zeta)\ne0\) since the limit as \(t\to\infty\) is one.
After rotation by \(\zeta^{-N/2}\) they are conjugate.
Factoring out \(e^{-tn}\) leaves the correction \(e^{t(n+j)^2/N}=1+O_{P,t}(n^2/N)\) uniformly for \(0\le j\le d\).
Increasing \(N\) by two rotates the main phase by \(\zeta^{-1}\).
Since the fixed amplitude is nonzero and \(\zeta\) is nonreal, the two real projections have a positive uniform lower bound on their maximum absolute value on the unit circle.
Choosing the better degree for each \(n\) gives a middle contribution of order \(e^{-tn}\), larger than any fixed exponential decay in \(N\).
For odd \(n\), \(B_n\equiv d\bmod 2\) makes \(N=d+nB_n\) even.
The largest coefficient has logarithm at least \(B_n\log 2-\log(B_n+1)\), whereas \(\log N=O(n)\).
Both paddings are integral and neutral with the asserted diverging initial gap.
These examples test the discarded middle and the coefficient bound separately, without assuming exponentially small output.

Exact divisibility forces the tested values to vanish.
For integral padding the fixed prefix has height \(O_H(\log N)\), and for an integral kernel the reduced numerator and denominator of each \(b_{j,N}\) are bounded by \(\binom Nj\).
Consequently integral padding forces a linear height cost in the normalized kernel prefix under divisibility, and an integral kernel excludes divisibility for any permitted padding prefix of sublinear height.
On the subsequence leading to (11), (7) and the lower bound on \(|\lambda_N|\) keep all normalized kernel coefficients through \(J\) nonzero eventually.
For specified \(C_N,K_N,s_N\), undoing these coefficients and the positive heat factors through \(d\) followed by triangular division using \(C_N(0)=1\) recovers every coefficient of \(P\).
The resulting injection has rank \(g\) on the rational perturbations at \(d=2g\).
Recovery concerns the coefficient data on this subsequence, without claiming that the tested root values alone identify \(P\).

For a fixed eligible record and fixed higher degree the scaled time floor in (C) is positive.
The onset in (2) need not be uniform in the source or target, and the original binomial padding lacks the gap.
Negating (C) requires one nonterminal record with \(0<m(P)\le1/4\) excluding every positive-measure monic integral factor of every degree \(d<e\le N\) for all admissible even \(N\), kernels and times.
The variable-padding variant also requires exclusion for every allowed padding at that record.
This result establishes neither negation and settles neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed target and height cost](../../claims/Yin_C_G0917_v210.md#statement) | All hypotheses, uniform implication (2), representatives, divisibility and both integral consequences. |
| [Finding](#finding) | [Real padding](../../claims/Yin_C_G0917_v210.md#proof) | Contradiction sequence, full gap, (3)–(6), missing factors, constant prefix and limiting disk condition. |
| [Finding](#finding) | [Interior root and neutral pairs](../../claims/Yin_C_G0917_v210.md#interior) | Sampling, (7)–(11), both ends, exponential remainder, unbounded scaled time and two nonzero denominators. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0917_v210.md#elimination) | Dimension, nonzero signed minor, fixed field, sublinear heights and exponential specialization in (12)–(13). |
| [Finding](#finding) | [Power separation](../../claims/Yin_C_G0917_v210.md#powers) | Galois isolation, fixed support, singleton case, exact zeros and the contradictory rates. |
| [Finding](#finding) | [Short gaps](../../claims/Yin_C_G0917_v210.md#short-gap) | Both parity choices, (14), uniform phase selection and failure of a polynomial coefficient bound. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0917_v210.md#scope) | Recovery with specified data, full rank, scaled time floor, both negations and limits of the fixed-pair conclusion. |
| [Finding](#finding) | [Input roles](../../claims/Yin_C_G0917_v210.md#origin) | Comparison arguments, direct inputs, source attribution and scope of cited evidence. |
| [Finding](#finding) | [Record definition](../../claims/Yin_C_G0917_v193.md#statement) | Positive total logarithmic measure, degree record and nonterminal condition. |
| [Finding](#finding) | [Heat and composition](../../claims/Yin_C_G0917_v193.md#operators) | Equation (2), kernel class, binomial normalization and symmetric multipliers. |
| [Finding](#finding) | [Property (C)](../../claims/Yin_C_G0917_v193.md#condition) | Eligibility, factor and quotient domains, time cost and both padding choices. |
| [Finding](#finding) | [Negations](../../claims/Yin_C_G0917_v193.md#remaining) | Quantifier order for one record and the distinction from the full Task. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and fixed monic reciprocal center for the rank comparison only. |
| [Finding](#finding) | [Perturbation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational dimension and injectivity for full coefficient data. |
| [Finding](#finding) | [Neutral phases](../../claims/Yin_C_G0345_v52.md#powers) | Independence modulo torsion for one representative per Salem pair. |
| [Finding](#finding) | [Moving coefficients](../../claims/Yin_C_G0345_v436.md#small-coefficients) | Entire proof of (1) with fixed bases, variable heights, subsequences, exact zeros and nonzero support. |
| [Finding](#finding) | [Absolute heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed pp. 322–327, PDF pp. 1–6, field normalization, local bounds, rational heights, zero and torsion. |
| [Finding](#finding) | [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, signs and attribution only. |
| [Finding](#finding) | [Xiao source unit](../literature/Xia24/Yin_U001.md#xia24-u001) | ArXiv v3 and scope of the statements used in the moving-coefficient lemma. |
| [Finding](#finding) | [Place conventions](../literature/Xia24/Yin_U001.md#almost) | Definition 1.2, pp. 1–2, local weights and the scalar outside-place condition. |
| [Finding](#finding) | [Fixed forms and almost units](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | Theorem 2.1, p. 8, Remark 2.9 and Lemma 2.11, p. 11, at statement and application scope. |
| [Finding](#finding) | [R562 v52](Yin_R_G0562_v52.md#power-interlacing-density) | Independent evidence for isolation of each exponent in a Salem torsion relation. |
| [Finding](#finding) | [R562 v568](Yin_R_G0562_v568.md#finding) | Independent coverage of C345 v436 (1), proximity gain and minimal vanishing subsums. |
| [Finding](#finding) | [R562 v578](Yin_R_G0562_v578.md#finding) | Separate scalar almost-unit conditions and the admissible range in Xiao's lemma only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Operator normalization, scope of (C), fixed padding injection and both negations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation convention and full rank on the reciprocal perturbations only. |
| [Finding](#finding) | [Earlier splitting](../../claims/Yin_C_G0917_v197.md#split) | Reflected end formula as motivation only. |
| [Finding](#finding) | [Earlier denominator bound](../../claims/Yin_C_G0917_v200.md#statement) | Comparison with rational inputs on two short intervals and arbitrary positive times only. |
| [Finding](#finding) | [Earlier elimination](../../claims/Yin_C_G0917_v200.md#elimination) | Two-variable heat substitution as motivation only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted degrees and distinction from a sufficient condition. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC scope of the factor question and full observation requirement only. |
