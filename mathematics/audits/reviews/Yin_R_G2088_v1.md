---
author: Yin
---

# Independent review of restrictions on cofactor irreducibles in C147 v264

## Finding

At 2026-12-20T21:21 UTC I found Theorems 1 and 2, the preliminary assertions and the final fixed-input application of [C147 v264](../../claims/Yin_C_G0147_v264.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical premise in the assigned argument.
The constants concern fixed \(F,W\), with the further parameters specified in (3) and (4).

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context outside proof development and repair.
I checked the entire 318-line working file with SHA-256 `7319512542899A9C0C5FF388198D0D8AFBF9B18AC699A63BC2D3AD1D018A8C16` before any later decision.
I received the fixed input and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies, including the radial argument in v263, before consulting assessment histories or prior review conclusions.
I then compared the relevant source records, decisions, findings, relationships and bindings with the uses below.

### Domain, exclusions and the test in (1)

The strict budget is exactly \(\deg(F^aH)/(ad)<1+W/d\) because \(a,d>0\).
The circle mean and coefficient bound give \(0<m(F)\le b\le b[\mathcal A]\le\log\ell(F)\), including the empty allowed set since \(H=1\) is admissible.
For a constant cofactor the lower bound is the logarithm of the circle maximum of \(|F|\), and taking \(H=1\) costs at most an additional \(\log(1+ad)/(2a)\) by orthogonality and Cauchy–Schwarz.
Factoring out the signed content preserves the allowed factors and the degree, and reduces the normalized log length by \(\log\operatorname{cont}(H)/a\).

For each \(s>b\), v249 (6) applies with an initial witness strictly below \(s\) after normalization.
Only singleton exclusions are used there, so the restriction in v249 (5) on the number of forbidden nonreciprocal factors is respected.
For \(R\ne F\), \(r_R(s)>0\) holds exactly when the price excluding \(R\) exceeds \(s\).
The infima increase as \(s\) decreases and are bounded by \(W/n_R\), so positivity of the right limit is equivalent to an exclusion price strictly above \(b\).
For \(F\), absorbing every extra copy into \(a\) preserves the product, keeps strict degree slack and cannot raise the nonnegative normalized log length.
Thus \(r_F(s)=0\) and v246 gives the same unrestricted price.

The hypotheses on \(F,W\) are precisely those in v259 and v260.
The unique maximizing test obeys the lower tests on all nonzero integral polynomials, including multiples of \(F\), and has \(E(\rho)=2\tau\).
The strict inequality \(b>m(F)\) in v260 excludes \(\tau=0\), since zero energy at mass one would imply arclength.
The root convention in v263 gives probability mass one after division by the degree, with arclength at a zero root and direct evaluation at a circle root.
The scalar \(m(R)\) retains the leading coefficient and all multiplicities, while both the charged height in Theorem 1 and \(\gamma_R\) use division by \(n_R\).

### Concentration in (5)–(7)

The bounded first moments in (5) make the probability of \(\gamma_R>B\) uniformly small as \(B\) increases.
For any fixed degree bound the remaining integral coefficient vectors form a finite set by \(\ell(R)\le 2^{n_R}e^{m(R)}\).
Pointwise escape from each fixed factor therefore implies divergence of the degree in probability.

Since \(\omega_R=n_R\xi_R\), division of v261 (8) by \(n_R\) gives \(E_k(\xi_R)\le(2+\eta)\gamma_R+\eta\) outside a finite set.
For fixed \(k,\eta\), the finitely many exceptions have vanishing total weight and \(E_k(\xi_R)\le\sum_{j=1}^k1/j\).
The mean energy thus has upper limit at most \((2+\eta)\tau+\eta\).
The mixed term with \(\rho\) converges to \(E_k(\rho)\) by the weak limit of the weighted probabilities, giving (6) after \(\eta\downarrow0\).
The upper bound for any fixed shorter sum tends to zero as the longer cutoff increases since \(E(\rho)=2\tau\).
Consequently each fixed finite vector of moments converges in mean square and in probability.

For \(0<\delta<\tau\) the gap between \(2\tau-\delta\) and \(2(\tau-\delta)\) is \(\delta\), allowing the stated choices of \(k\) and then \(\eta\).
The event \(\gamma_R<\tau-\delta\) outside the exceptions forces the truncated energy below a fixed number less than \(E_k(\rho)\), so its probability vanishes.
The event is empty for \(\delta\ge\tau\).
The negative deviation has bound \(\tau\), and the difference of the mean positive and negative deviations is the mean of \(\gamma_R\) minus \(\tau\).
Both deviations therefore tend to zero in mean without any higher moment assumption.

I checked v263 (2) directly for the squarefree inputs used here.
Irreducibility in characteristic zero gives distinct roots, and the polynomial discriminant is a nonzero integer, with value one in degree one.
On the same strict side of the circle the reflected distance is the original distance divided by the two radial maxima.
The difference of the squared moduli in v263 (9) is \((1-r^2)(1-s^2)\), so the modulus ratio is least at distance \(r+s>0\).
Its logarithm there is at least \(2\theta_\beta\theta_\gamma\) since the product of the two \(\theta\)'s is below one, including when one root is zero.
Across the circle or at its boundary the comparison is equality before the extra saving.
Summing over distinct ordered pairs gives \(2(n-1)m(Q)-\log|\operatorname{disc}Q|\) for the negative logarithms of the normalized distances, with leading exponent \(2n-2\).
The saving is at least \(2(a_+^2+a_-^2)-2\sum_\beta\theta_\beta^2\ge n^2v_Q^2-2n\).
Smoothing at \(h\) uses \(e^{-2h}\) in the squared moments, costs at most \(h\) per off-diagonal pair and contributes at most \(n\log(1/(1-e^{-2h}))\) on the diagonal.
Division by \(n^2\) gives the claimed constants.

For a sequence as in v263 (3), taking \(h=1/n\) leaves an error \(O((1+\log n)/n)\).
Every finite partial energy converges to that of \(\rho\), so the lower limit of the full smoothed energy is at least \(2\tau\).
Nonnegativity forces both \(v_Q\to0\) and \(\log|\operatorname{disc}Q|/n^2\to0\).
The fraction outside any fixed open annulus of logarithmic half-width \(u>0\) is at most \(v_Q/\tanh(u/2)\).
The angular moment error is at most \(2kv_Q\) at frequency \(k\), allowing any direction at zero, so trigonometric approximation and uniform continuity near the circle give the stated weak limit in the plane.
The positive logarithms through the fixed cutoff \(L\) contribute at most \(u+L v_Q/\tanh(u/2)\) per root for \(0<u<L\).
This verifies v263 (4) by letting \(u\downarrow0\) after the sequence limit.
Only the two vanishing terms from (2) are needed in v264 at this step.

The reflected formula in (7) uses the bounded-above kernel, and the lower test ensures a finite mixed integral for each \(R\).
Truncation from below by \(-K\) gives a continuous upper bound whose limiting integral decreases to \(-E(\rho)\) by v255 (6).
Thus the upper limit of \(J(R)/n_R\) is at most \(2\tau-E(\rho)=0\), and the lower test gives the reverse inequality.
This avoids any continuity assumption on \(U_\rho\) at zero limiting rank.
If the complement of (2) retained mass bounded below on a subsequence, each successive finite list of growing-degree, scalar and moment requirements could be met inside that complement by taking the total failure probability smaller than this lower bound.
The selected probabilities converge weakly by trigonometric approximation, and the scalar and radial limits and (7) then force all strict tests in (2) eventually.
This proves concentration for each fixed \(N,\epsilon\).

### Contact and the two limits of the strict rank

By v261 the least vector is feasible and \(w(s)\downarrow w_*\) as \(s\downarrow b\).
For \(w_*>0\), the count probabilities of v259 (9)–(11) have densities at most \((d+W)/w_*\) and converge weakly to the unique maximizing probability.
Nonnegative continuous tests preserve this domination in the limit.
It implies (8), atomlessness and bounded continuity of the potential by \(L^1\) translation continuity of the circle logarithm.

In this case (7) as an identity bounds \(\gamma_R\) along a sequence with \(J(R)/n_R\to0\).
For any joint cluster point \((\xi,\gamma)\) at growing degree, conjugation invariance passes to the limit.
Every fixed nonzero integral \(P\) is eventually coprime to \(R\), so v260 (11) gives \(I_{\xi_R}(P)\ge -n_P\gamma_R\) using the absolute nonzero integer resultant with both leading coefficients.
This includes constants and permits circle roots without a common zero.
Upper semicontinuity passes each lower test to the limit, without any requirement that a resultant score approach its supremum.
It follows from v255 that \(E(\xi)\le2\gamma\).
Continuity of \(U_\rho\) and polarization for the two finite-energy probabilities give
\[
  0=\gamma+\tau-\langle\xi,\rho\rangle_E
    =\gamma-E(\xi)/2+E(\xi-\rho)/2 .
\]
Both terms vanish, and equality of masses supplies the constant Fourier coefficient, giving \(\xi=\rho\) and \(\gamma=\tau\).
Compactness gives convergence along the whole sequence.
The same bound on \(\gamma_R\) applies to all exact contacts, so the coefficient estimate leaves only finitely many of any bounded degree.

If \(w_*=0\), the product \(A_s\) in v259 omits \(F\), whose strict multiplicity is zero anyway.
Every factor is in \(\mathcal B\) by monotonicity.
The degree tends to infinity by v259 (7), and (8) there gives both required averages because the product is squarefree and the measure and reflected root sums are additive.
The weight of a fixed factor is at most \(n_R/n_{A_s}\), so (5) holds.
The union of these supports must be infinite.
Choosing factors from \(\mathcal U_{k,1/k}\) for successive \(k\) gives the asserted sequence in \(\mathcal B\).

### The uniform positive fraction for fixed parameters

Failure of (3) at fixed \(N,\epsilon\) would yield witnesses with height below \(b+1/i\) and the displayed fraction below \(1/i\).
The infimum gives convergence to \(b\).
The coordinate limits of v261 after extraction satisfy \(t_R\ge r_R^*\), since each strict height \(s>b\) eventually includes these witnesses.
Both weighted sums of \(t_R\) are finite, \(0\le w\le w_*\), and each positive coordinate has \(J(R)=0\).
One such coordinate in the prescribed set gives a lower limit at least \(n_Rt_R>0\), which already settles \(w_*=0\).

When \(w_*>0\) but \(w=0\), a finite support would give the stated finite sum of logarithms equal to \(b\) almost everywhere for \(\rho\).
Its angular derivative away from zeros is rational in the circle point because the coefficients are real and conjugation sends \(z\) to \(1/z\).
An identically zero derivative is impossible in the presence of a circle zero since the positive weights force divergence to \(-\infty\) there.
Without such zeros, constancy forces every positive power sum of the weighted reflected roots to vanish by the multiplier \(-1/(2k)\) at frequency \(k\) in the stated convention.
Combine coincidences and discard zero points, leaving \(p\ge1\) points since \(F(0)\ne0\).
The matrix of powers \(1,\ldots,p\) has determinant equal to the product of those points times the product of their pairwise differences.
It is invertible, contradicting positivity of the weights.
A nonzero rational derivative has only finitely many zeros and poles, leaving finitely many arcs of strict monotonicity.
The resulting finite level set cannot have full probability under (8).
Thus the support is infinite and contains arbitrarily large degree contacts, whose convergence and the consequences of (7) again supply a prescribed factor.

For \(w>0\) the diagonal exhaustion in the proof is legitimate by convergence on each finite list.
The errors weighted by \(m(R)+n_R\) control both scalar sums and the total variation error of the included reflected measures, and summability controls the omitted limiting tails.
In subtracting from v261 (3), the normalized logarithmic content tends to zero.
The three remaining limits are therefore \(w,w\tau,w\rho\).
The degree sum outside the lists is eventually positive and normalizing it gives (5) since every fixed factor eventually belongs to the lists.
Hence the lower limit of the original fraction is at least \(w\).
These contradictions prove the existence of a single \(c>0\) serving both roles in (3) without assuming a common lower bound for all possible positive remainders.

### Equivalence and the two strict increases

Equality for \(\mathcal A\) forces every individual compulsory factor to be allowed.
For each \(N\) one can approach \(b\) within the particular constant in (3) at \(\epsilon=1/N\) using only allowed factors.
One factor from each such witness gives both sequences in Theorem 1.
Condition 2 implies condition 3 by the positive-rank argument or, at zero rank, by the sequence already in \(\mathcal B\subseteq\mathcal A\).

For condition 3 the least vector satisfies the pointwise upper bound of v261 by simultaneous attainment.
The increasing finite lists can exhaust \(\mathcal B\) while avoiding the current \(R_i\) because its degree diverges.
One may take \(a_i\to\infty\) after fixing each list and \(R_i\), absorbing the sum of their degrees and measures divided by \(a_i\) as in v261.
The floors give \(\deg H_i/a_i\le(1-\epsilon_i)W<W\), and the moving power contributes limiting normalized degree, measure and reflected measure \(w_*,w_*\tau,w_*\rho\), respectively.
At \(w_*=0\) that power is absent.
No full resultant score, exterior root condition or separate orbit existence theorem is required for this use of v261.
At a convergent subsequence of maximizing points the jointly continuous truncated kernel bounds the upper limit, and decreasing the truncations gives at most \(\Phi_{r^*}(z)\le b\).
The coefficient norm adds at most \(\log(1+a_i(d+W))/(2a_i)\), which tends to zero, and \(b\) is a lower bound for every witness.
All factors lie in \(\mathcal A\), proving sufficiency.
An infinite \(\mathcal B\) consists of contacts by feasibility, so the two rank arguments cover it.
A finite \(\mathcal B\), including the empty set, cannot supply unbounded degree and is impossible at zero limiting rank.

For \(0<t\le L\), concavity gives \(t\le L\tanh(t/2)/\tanh(L/2)\).
The exterior logarithms up to and including \(L\) therefore cost at most \(n_R L v_R/\tanh(L/2)\).
The stated choice of \(\epsilon\) is possible since \(\tau>0\), and (2) leaves at least \(n_R\tau/2\) in the leading term and strictly larger roots.
These contributions add with multiplicity, including the nonnegative content term.
Equation (3) gives (4) with \(\delta=\min(c,c\tau/2)>0\).
For monic allowed factors of bounded root modulus one may remove the signed content first and choose \(L>0\) covering the bound, giving zero on the left of the conclusion of (4).
For uniformly bounded total \(m(R)\) the normalized measures instead tend to zero along any sequence of growing degrees, contradicting condition 3.
Both obstructions persist under taking subsets.
The earlier minima at a fixed first entry form a finite list, and cyclotomics have zero measure.
The necessary height bound in v252 for degree-preserving unit towers supplies no competing uniform upper estimate here.

### Evidence and limits

I found the source evidence adequate for these uses.
I used the recorded source inspections within their stated scopes and did not re-audit external proofs or every upstream proof.
The normalized-height issue in Den09 does not affect the total logarithm, and the degree-one discriminant is a local convention.
The attribution for v259 (16) raised in R2081 is addressed through Saff in the v259 decision, independently of its local determinant proof.
The mathematical prefixes of C147 v225, v246, v249, v252, v255, v259, v260 and v261 through lines 605, 366, 495, 521, 400, 363, 352 and 301 match the SHA-256 digests in their selected findings.
The R1613 digest does not match a prefix of current C917 v80, whose decision records later attribution edits.
I used R1613 only for the recorded Krattenthaler attribution and verified the square determinant directly by divisibility by each node difference, equality of total degrees and the coefficient one of \(\prod_i x_i^{i-1}\).
I also verified the 311-line v263 input with SHA-256 `5AB2E9A28FC23C8EF9D075BCAB8168536AB0336C84472ADB15C47C412D597190` against the separate independent finding R2087, which covers (2) and the consequences of (3).
The v263 assessment became available during this review and selects R2087 on that unchanged mathematical input.

This is a fixed key-step review and makes no Claim adoption or Task completion decision.
The argument gives no uniform lower bound for the strict losses as \(F,W\) vary and establishes neither alternative for positive total logarithmic Mahler measure on all nonzero integer polynomials.
The unrestricted question retains its separate full-chain review requirement.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithms and the distinct key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | The question about factors forced into short multiples within the same contract. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, including constants, leading terms and multiplicities, with no degree normalization. |
| [Finding](#finding) | [v264 origin](../../claims/Yin_C_G0147_v264.md#origin) | Opening assertions and the scope of the extension from individual exclusions. |
| [Finding](#finding) | [v264 Theorem 1](../../claims/Yin_C_G0147_v264.md#statement) | Strict budget, constants, empty set, right limits, optimizing test (1), all three conditions and both cardinality cases. |
| [Finding](#finding) | [v264 Theorem 2](../../claims/Yin_C_G0147_v264.md#mass) | Every test in (2), quantifiers in (3) and (4), multiplicities, both restricted families and subsets. |
| [Finding](#finding) | [v264 concentration](../../claims/Yin_C_G0147_v264.md#proof) | All assumptions of (5), degree escape, truncated energy and (6), scalar deviations, (7) and selection from the complement. |
| [Finding](#finding) | [v264 positive limiting rank](../../claims/Yin_C_G0147_v264.md#contacts) | Domination (8), potential continuity, limiting tests, polarization and the infinite set of exact contacts. |
| [Finding](#finding) | [v264 zero limiting rank](../../claims/Yin_C_G0147_v264.md#zero) | Squarefree product, support inclusion, individual weights, divergence and both limits in (5). |
| [Finding](#finding) | [v264 degree fraction](../../claims/Yin_C_G0147_v264.md#degree) | Contradiction for a single constant, coordinate limits, all rank and remainder cases, finite level sets and tail normalization. |
| [Finding](#finding) | [v264 equivalence](../../claims/Yin_C_G0147_v264.md#criterion) | Necessity for arbitrary allowed sets, conversion of conditions, least vector, moving powers, strict slack, rounding and both sizes of the compulsory set. |
| [Finding](#finding) | [v264 large roots](../../claims/Yin_C_G0147_v264.md#tail) | Cutoff endpoints, concavity constant, leading terms, content, shared positive threshold and both strict losses. |
| [Finding](#finding) | [v264 application](../../claims/Yin_C_G0147_v264.md#scope) | Finite earlier list, cyclotomics, comparison with the tower bound and absence of uniformity in varying inputs. |
| [Finding](#finding) | [v263 radial estimate](../../claims/Yin_C_G0147_v263.md#statement) | Reflected probabilities, radial mean, scalar normalization and the squarefree bound (2) including linear inputs. |
| [Finding](#finding) | [v263 equality case](../../claims/Yin_C_G0147_v263.md#concentration) | Exact hypotheses in (3), both vanishing remainders, actual root limit and cutoff (4) with leading term. |
| [Finding](#finding) | [v263 pair calculation](../../claims/Yin_C_G0147_v263.md#proof) | Same-side saving in (9), all ordered pairs, smoothing scale, leading exponent and diagonal errors for (2). |
| [Finding](#finding) | [v263 limit proof](../../claims/Yin_C_G0147_v263.md#plane) | Finite energies after smoothing, annuli, angular errors at zero, weak limits and positive logarithms through the cutoff. |
| [Finding](#finding) | [v263 assessment](../../claims/Yin_C_G0147_v263.md#decision-radial-loss-and-no-nonreciprocal-contact) | The decision added during this review selects R2087 for the radial estimates and limits on the same input. |
| [Finding](#finding) | [v261 cofactor limits](../../claims/Yin_C_G0147_v261.md#statement) | Same admissible sequences, summability, contact, pointwise bound (2) and every cofactor limit in (3). |
| [Finding](#finding) | [v261 least vector](../../claims/Yin_C_G0147_v261.md#least) | Simultaneous feasibility, coordinatewise minimality and maximal remainder equal to the right rank limit. |
| [Finding](#finding) | [v261 separation](../../claims/Yin_C_G0147_v261.md#proof) | Nonnegative content and degree slacks in (6), extraction and the fixed-cutoff estimate (8) off finitely many exceptions. |
| [Finding](#finding) | [v261 equality](../../claims/Yin_C_G0147_v261.md#polarization) | Mixed integrability, real energy pairing, remaining measure and equality almost everywhere in the pointwise bound. |
| [Finding](#finding) | [v261 rounding](../../claims/Yin_C_G0147_v261.md#realization) | Only the two limits of the varying irreducibles, strict degree, floors, moving maximum and coefficient norm comparison. |
| [Finding](#finding) | [v261 simultaneous minima](../../claims/Yin_C_G0147_v261.md#simultaneous) | Eventual strict witnesses, finite simultaneous realization, exhaustion and monotone convergence of the degree sum. |
| [Finding](#finding) | [v260 optimizer](../../claims/Yin_C_G0147_v260.md#statement) | Strict first price, test domain and positive charge at each fixed positive allowance. |
| [Finding](#finding) | [v260 strictness](../../claims/Yin_C_G0147_v260.md#proof) | Discriminant and fixed-factor argument excluding equality with the circle mean, hence zero charge. |
| [Finding](#finding) | [v260 resultant comparison](../../claims/Yin_C_G0147_v260.md#limit) | Inequality (11), eventual coprimality, constants and semicontinuity giving all lower tests for growing irreducibles. |
| [Finding](#finding) | [v259 energy equality](../../claims/Yin_C_G0147_v259.md#statement) | Strict infimum, conjugation invariance, all test inequalities and uniqueness with equality in (3). |
| [Finding](#finding) | [v259 squarefree product](../../claims/Yin_C_G0147_v259.md#rank) | Definition omitting the designated factor and the vanishing-rank hypotheses and conclusions (7)–(8). |
| [Finding](#finding) | [v259 count probabilities](../../claims/Yin_C_G0147_v259.md#proof) | Domination by normalized arclength times the degree-to-rank ratio and convergence in (9)–(11). |
| [Finding](#finding) | [v259 discriminant](../../claims/Yin_C_G0147_v259.md#product) | Equation (12) for distinct roots, including integral nonmonic and degree-one inputs. |
| [Finding](#finding) | [v259 monic estimate](../../claims/Yin_C_G0147_v259.md#small) | Local evaluation determinant proving (16) with a finite-energy probability. |
| [Finding](#finding) | [v259 degree growth](../../claims/Yin_C_G0147_v259.md#oscillation) | Growth of the forced squarefree degree in (7) as the rank vanishes. |
| [Finding](#finding) | [v259 limiting pair](../../claims/Yin_C_G0147_v259.md#equality) | Identification of the count limit in both regimes and the product limit at vanishing rank with the same optimizer. |
| [Finding](#finding) | [v259 assessment](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) | Selection of R2081 and subsequent attribution of the locally proved monic estimate. |
| [Finding](#finding) | [v255 arithmetic tests](../../claims/Yin_C_G0147_v255.md#statement) | Probability symmetry, finite nonnegative charge and all nonzero integral test polynomials. |
| [Finding](#finding) | [v255 first minimum](../../claims/Yin_C_G0147_v255.md#threshold) | Maximization and uniqueness at maximal energy difference used by v259. |
| [Finding](#finding) | [v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Pair identity (6), finite-energy mixing and the bound of twice the charge for every test. |
| [Finding](#finding) | [v255 reflection](../../claims/Yin_C_G0147_v255.md#density) | Boundary representation with leading term, interior Poisson laws, circle atoms and density bound before normalization. |
| [Finding](#finding) | [v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Normalization of the count pair and equality at positive coordinates. |
| [Finding](#finding) | [v255 endpoint](../../claims/Yin_C_G0147_v255.md#limit) | Limits of the count objective and the maximal energy difference. |
| [Finding](#finding) | [v249 strict budget](../../claims/Yin_C_G0147_v249.md#statement) | Same normalized height and the allowed singleton use of (5). |
| [Finding](#finding) | [v249 exclusions](../../claims/Yin_C_G0147_v249.md#least) | Equation (6) at a strict height above the initial witness for every factor other than the designated one. |
| [Finding](#finding) | [v249 threshold proof](../../claims/Yin_C_G0147_v249.md#threshold) | Initial normalization, strict approximation and zero multiplicity at the individual exclusion threshold. |
| [Finding](#finding) | [v246 single exclusions](../../claims/Yin_C_G0147_v246.md#statement) | Strict degree price and equality in (2) on excluding the designated factor. |
| [Finding](#finding) | [v246 normalization](../../claims/Yin_C_G0147_v246.md#proof) | Absorbing extra copies and the scope of reversal for a single nonreciprocal factor. |
| [Finding](#finding) | [v225 Fourier series](../../claims/Yin_C_G0147_v225.md#energy) | Sign and radial limit of the logarithm in (14). |
| [Finding](#finding) | [v225 determinant](../../claims/Yin_C_G0147_v225.md#direct-energy) | Bounded-density argument (15) with the unrestricted lower test used in v255. |
| [Finding](#finding) | [v225 root expansion](../../claims/Yin_C_G0147_v225.md#smoothing) | Formula (17), zero roots and the moments of reflected logarithms for the finite-support contradiction. |
| [Finding](#finding) | [v225 ordered distances](../../claims/Yin_C_G0147_v225.md#discriminant) | Comparison (21), leading coefficient and integral Sylvester argument for the polynomial discriminant. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Current polynomial Vandermonde identity on arbitrary distinct complex points and the shift to powers starting at one. |
| [Finding](#finding) | [C917 v80 assessment](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Recorded attribution edits after R1613 and the limit on digest reuse. |
| [Finding](#finding) | [v252 height bound](../../claims/Yin_C_G0147_v252.md#statement) | Degree-preserving nontorsion unit hypotheses and the necessary lower estimates (1)–(2) for comparison only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total one-variable logarithm with multiplicities and leading coefficient, excluding the height identification. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention in degree at least two only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic Part I, Section 1.2, centered (1.2) after removing powers of the variable, including integrable boundary zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2, resultant product with both leading factors for the lower tests in v260. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel (1.15)–(1.16) and Proposition 1.20 for continuous data only, with the singular radial limit supplied locally. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md#monic) | Recorded v1 Lemma 1.14 and Theorem 1.18(a) for attribution of v259 (16) only. |
| [Finding](#finding) | [R2087](Yin_R_G2087_v1.md#finding) | Independent v263 coverage of the exact squarefree radial inequality and the limits under (3). |
| [Finding](#finding) | [R2084](Yin_R_G2084_v1.md#finding) | Independent v261 coverage of the cofactor limits, least vector and realization argument at the two limits used here. |
| [Finding](#finding) | [R2083](Yin_R_G2083_v1.md#finding) | Independent v260 coverage of positive charge and the growing-degree test argument in (11). |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent v259 coverage of count domination, product limits and uniqueness, with the source question for (16) tracked separately. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent v255 coverage of reflection, general test energy, density and the first minimum. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent v249 coverage of (6), including the strict height and singleton threshold. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent v246 coverage of exact multiplicity and exclusion of the designated factor. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of Fourier signs, the direct determinant argument, reflection and discriminant normalization. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Recorded comparison with Krattenthaler, arXiv:math/9902004v3, Section 2.1, p. 5, (2.1) only, subject to the digest limitation. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent v252 coverage of the unit tower hypotheses and the necessary height bound used for context only. |
