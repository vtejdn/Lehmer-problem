---
author: Yin
---

# Random retention, interior bits and prescribed omissions in C933 v68

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T00:38 UTC I found the full [C933 v68 argument](../../claims/Yin_C_G0933_v68.md#statement) mathematically supported.
This covers (1)–(14), the interval comparisons, the Laurent consequence and the conditional conclusion for shrinking degree records.
The rate lower bound counts original positions.
The two-sided asymptotic is supported under the stated interval and size hypotheses.
The result gives neither alternative in the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or author defense.
I received the task context, fixed path and digest, requested scope and notice of a separate review of v66.
Before opening v68 I verified working-file SHA-256 `B83925BD1319DEBBB5273A33D6570126129B14EE3CC076C95580C75E3B56E8DF`.
I inspected all 20,143 bytes, lines 1–356, before any assessment append.
I read the applicable rules and Task materials, checked v68, the needed mathematics in v66 and the other inputs, and formed my first findings before consulting earlier project review verdicts.
I treated mentions of prior checks in the inputs as references to verify.
I then compared the applicable decisions, findings, relationships and bindings and completed the source checks below.
The local erratum concerning C798 v3 affects none of these steps.

I checked the Gaussian and determinant arguments directly on v66 with SHA-256 `910CBFB8C132040DCC73C178BB87084E57D0EDC4AE6863B1A761C8C80939220E`.
The independent [R2008 finding](Yin_R_G2008_v1.md#finding) available after my first findings binds the same input.
During review v66 acquired a citation to Tonelli's theorem and an assessment.
Restoring the earlier sentence at line 171 in memory and taking the first 472 lines reproduced all 27,558 original bytes by digest.
The change identifies the integration theorem already applicable to the mixtures.
I use only the indicated interfaces of v66 and make no separate whole-file finding on that version.

### Gaussian update and the limit over masks

With \(a=(W')^{-1}u\), multiplying \(W=W'-uu^{\mathsf T}\) on both sides by \((W')^{-1/2}\) gives the identity minus a matrix of rank at most one.
Its determinant is \(1-p>0\), and \(p=0\) forces \(u=0\).
The density integrates to one with covariance \((2rW)^{-1}\).
Since \(W'a=u\) and \(a^{\mathsf T}W'a=p\), the logarithmic ratio for center \(c+sa\), apart from \(\tfrac12\log(1-p)\), is \(r(t^2-2st+ps^2)\).
At \(s=-\theta\) the extra factor after multiplication by \(e^{-r(t+\theta)^2}\) is \(e^{-r(1-p)\theta^2}\).
The distance inequality holds through \(|t+\theta|=2/3\), including the half-integer prediction.

The central density remains in the sum on both tails.
Consequently the positive part still needed, divided by the old density, is at most \(1-e^{-r(t+\theta)^2}\le r(t+\theta)^2\).
This gives exactly the factor \(r((j+4)/6)^2\) in (8).
For \(s=z/p\) the derivative of the quadratic in \(|t|\) is \(2(|t|-|z|/p)\le0\) on the indicated interval, even at \(j=1,\ p=1/2\).
The value at \(|z|\) is \(-(1-p)j^2/(36p)\).
Both signs contribute, and all branches may be kept everywhere by positivity.
Their centers are fixed before integration in \(x\).
At an omission the integrand in v66 (11), including the prefactor and divided by the old density, is \(\sqrt{r/\pi}\,e^{-r(s-t)^2}\).
The mixing density itself also has integral one.
All shifts are Borel measurable, the countable tails have finite mass for fixed \(r>0\), and the center, counting and Euclidean measures are \(\sigma\)-finite.
Tonelli therefore permits the successive integrations, including across arbitrarily long finite gaps.

For the full sequence \(W_d=I\).
Monic division and the free final \(N-d\) coordinates give two integral kernel bases related by a unimodular matrix.
Block elimination gives their Gram determinant \(D_N=\det W_N\), including \(D_d=1\).
Thus \(D_{N+1}/D_N\) is the minimum **squared** coefficient norm of \(PQ\) for real monic \(Q\) of degree \(N-d\).
Shifting \(Q\) by \(X\) proves nonincrease.
Reflecting the exterior factors preserves the circle norm and makes the leading modulus \(e^\mu\), giving the lower bound \(e^{2\mu}\) for the ratio.
The Taylor map is invertible by divisibility with multiplicities.
For a root of multiplicity \(m_\beta\) its squared row bounds contribute powers \(2h+1\) of \(N\) summing to \(m_\beta^2\), with a single unit entry at \(i=h\) for a zero root.
The row Gram determinant is \(|\det T|^2D_N\), giving the upper estimate in v66 (13) also for repeated and unit-circle roots.
The decreasing nonnegative excesses \(s_i-\mu\) have sum \(O_P(\log(2N))\) and hence tend to zero.
This proves the required \(p_i\to1-e^{-2\mu}<1/2\) without a uniform cutoff or a squarefree hypothesis.

Each index advances the matrix, including every omission.
At fixed \(P,r\) the initial constant on the closed cube is finite and at most \(i_0\) factors are discarded.
On \(0\le p\le1/2\) the tails are dominated by a summable multiple of \((j+4)^2e^{-rj^2/36}\), with zero tail at \(p=0\).
The logarithms of the positive mass bounds thus converge, and only boundedly many selected indices can precede any fixed cutoff.
At the limit \(\sqrt{1-p}=e^{-\mu}\) and \((1-p)/p=1/(e^{2\mu}-1)\), proving (9) along every sequence with cardinality tending to infinity.
For \(x=r/\mu\ge1\), extracting \(e^{-x/108}\) leaves a sum bounded by a constant times \(\sum_{j\ge1}(j+4)^2e^{-(j^2-1)/108}\).
Using \(\log(1+y)\le y\) and boundedness of \(xe^{-x/216}\) gives (10).
For \(x<1\) a larger absolute constant makes (11) follow from \(J_r\le1\).
No limit uniform in the starting matrix or in \(r\) was taken.

### Annealed maximum and interval upper bounds

Monic division identifies the additive quotient with \(\mathbb Z^d\), so all target phases have modulus one in the inversion formula.
For each mask the integral of the absolute amplitude bounds every atom simultaneously, including the sole atom for the empty mask.
The maximum is taken **before** averaging.
For \(y=\operatorname{dist}(t,\mathbb Z)\le1/2\), we have \(1-|\cos(\pi t)|=2\sin^2(\pi y/2)\ge2y^2\).
Independent retention therefore gives the averaged factor \(1-\rho(1-|\cos(\pi t)|)\le e^{-2\rho y^2}=w_{\rho/2}(t)\).
The Poisson amplitude is \(e^{-2\lambda\sin^2(\pi t)}\le e^{-8\lambda y^2}=w_{2\lambda}(t)\).
The exponent with \(4\lambda\) in C282 concerns the squared amplitude.
The Poisson masses sum to one, so their character series converges absolutely and uniformly, and a largest atom exists since only finitely many atoms can exceed half a positive supremum.

For copies spaced by \(b>\max A\), condition on all retained sets \(B_l\) in their original coordinates.
Choose a maximizer \(x_l\) separately in each copy.
The joint event has probability \(\prod_l M_{B_l}\) and forces the single value \(\sum_l X^{lb}x_l\).
A kernel of multiplication can only increase the mass at that value.
Independence of the masks now gives the lower bound \((\mathbb E M_B)^k\) on the expected maximum for the union.
The Poisson product argument uses the same forward shifts.
Dividing by \(k|A|\) and sending \(k\) to infinity at each fixed input removes all initial costs in (11).
This gives the absolute bounds (1)–(2) even when parameters subsequently vary.

For each mask \(H(\nu_B)\ge-\log M_B\), and convexity gives the stated direction after expectation.
The same-mask collision probability \(\sum_x\nu_B(x)^2\) is at most \(M_B\).
On a length-\(N\) interval in the irreducible nonzero setting, zero filling embeds each support into the full binary support.
I checked C281 (1) using half-open real cells of length one and complex squares of side \(1/\sqrt2\).
A same-cell nonzero difference would have absolute norm below one.
The centered radii \(N\max(1,|\sigma\alpha|)^{N-1}/2\) give the bound \(U=(4N)^d e^{(N-1)\mu}\), counting complex places twice.
Both probabilities are at least \(1/U\) by the support bound and Cauchy–Schwarz, while the entropy is at most \(\log U\).
This gives all three upper estimates and the claimed asymptotic under both hypotheses.
For \(\rho=o(\mu)\), even the expected word entropy per original index is at most \(\rho\log2=o(\mu)\).

### An arbitrary interior position

For the two translated laws, \(w(1\pm t)\) are the two masses and their entropies agree.
Expansion gives the stated increment, and \(g''(t)\ge1\) on the open interval gives \(g(t)\ge t^2/2\) there.
The latter inequality extends to both endpoints by continuity.
Cauchy–Schwarz against \(w\) gives (12).
Convolution takes a weighted average of \(t\) at each output of positive mixture mass.
Summing the convexity bound against that mass proves decreasing increments, also when the added terms have collisions.

The multilinear expectation in the individual inclusion probabilities has partial derivative equal to the expected increment with just that position deleted.
On the diagonal this gives (13).
Nested masks make each term nonincreasing, so the slope over \([\rho/2,\rho]\) dominates the terminal derivative.
Subtracting the (1) lower bound at \(\rho/2\) from the full support upper bound at \(\rho\) cancels \(n\mu\) up to the displayed error in (14).
For \(\rho\ge\mu\) the factor \(\mu/\rho\) is bounded by one.
For \(\rho<\mu\) each increment is at most \(\log 2\) and the exponential is bounded below by an absolute positive constant.

For \(0\le h<n\), restriction of the same punctured mask to the interval starting at \(j-h\) can only increase the increment.
Both margins are needed to allow every such start.
Multiplication by \(\alpha^{j-h}\) is injective in the field and preserves both entropies, including at arbitrarily large offsets.
Averaging these \(n\) upper bounds gives \(f'(\rho)/n\).
This includes \(n=1\), and the finite expectations extend to \(\rho=1\).
When \(\chi(\alpha^j)=1/2\), translation negates the Fourier coefficient, so the test gives \(2\prod_{i\in B}|\cos(\pi\chi(\alpha^i))|\le2\operatorname{TV}(\nu_B,\tau_{\alpha^j}\nu_B)\).
Squaring and taking a supremum for each of the finitely many masks proves the adaptive assertion with the specified empty case.

### Prescribed omissions and Laurent multiples

For each \(j\in D\) the other \(g-1\) omissions have probability \((1-\rho)^{g-1}\) in its punctured experiment.
Nonnegativity allows division by this probability for \(0<\rho<1\), and the conditional mask law is the same for all \(j\).
The shifts by \(\alpha^j\) and \(-\alpha^j\) have equal variation cost by translation invariance.
The triangle inequality costs at most \(M\) times the largest individual cost.
Bounding its square by \(M^2\) times the sum of the individual squares and using Markov gives (5), with no count of the possible targets.
Off the strict exceptional event, overlap is at least \(1-\eta>0\).
At each common value \(x\) the smaller of the two word counts at \(x\) and \(x-z\) can be matched in labelled copies.
This gives the stated fraction, with digit differences in \(\{-1,0,1\}\).
The mask is simultaneous and the matchings are target dependent.

At \(\rho=\eta=1/2\) the prefactor is at most \(4(a_0/\mu)e^{(2+\log2)a_0/\mu}\).
The ceiling for \(n\) gives \(\log(4n)\le\log8+2\log d+C_0/\mu\) and \(d/n\le e^{-C_0/\mu}/d\).
Thus the second error is \(O((1+C_0/\mu)e^{-C_0/\mu})\) uniformly in \(d\).
The prescribed \((2+\log2)a_0<c/4\) and \(C_0>c\) make the probability bound tend to zero uniformly, since the first exponential is \(e^{-c/(2\mu)}\).
Rounding \(M\) down only helps.
For nonempty \(D\), shifting by \(-(\min D-n)\) supplies nonnegative indices with the required margins irrespective of the diameter.
Scaling back in \(\mathbb Q(\alpha)\) works for either sign of the shift.
Subtracting the representation leaves every prescribed coefficient unchanged.
After clearing negative powers the remainder upon monic division is integral of degree below \(d\) and vanishes at \(\alpha\), hence is zero.
Restoring the powers proves Laurent divisibility, with the zero polynomial available for empty \(D\).

### Arithmetic scope and shrinking records

In the power basis \(v_d=(-P_0,\ldots,-P_{d-1})^{\mathsf T}\), so the observation before masking has full rank \(g\) on the reciprocal perturbations of degree \(2g\) in C910 v16.
No assertion that a particular masked law recovers the coefficients is required.
The earlier C283 comparison uses each one-sided interval separately.
The interior average here yields no corresponding estimate at a lone endpoint.

The coefficient bounds at \(M(P)\le2\) in v35 give attainment at every bounded degree.
If the gap fails, infinitely many strict decreases tend to zero.
Below \(\log2\), a minimizer at a strict decrease has the new degree, leading coefficient \(\pm1\) and no zero root.
A proper factorization would give a lower-degree positive competitor by additivity.
These records therefore yield nonzero nontorsion algebraic integers of degrees \(d\to\infty\), without needing the further assertions about powers in v35.
For \(n=d^2,\ \rho=\sqrt\mu\), dividing (3) by \(\mu^A\) bounds the two contributions, up to constants, by
\[
 \mu^{-A}e^{-c/\sqrt\mu}
 \quad\text{and}\quad
 \frac{\log(4d^2)}{d\mu^{A+1/2}}
   \ll_A \frac{(\log(3d))^{3A+5/2}}{d}.
\]
Both tend to zero for every fixed \(A>0\).
On such a hypothetical sequence, even the expected supremum in (4) is eventually below any fixed positive multiple of \(\mu^A\).
This rules out a lower bound of that size in this experiment conditional on the sequence.
It neither establishes existence of the sequence nor supplies an unconditional arithmetic lower bound that would exclude it.
G0001 remains open.

### Source checks and limits

I found no unresolved external mathematical premise at this scope.
I checked the total measure against Smy08 (1)–(2) and the probability normalization against Den09, excluding its inaccurate normalized-height sentence.
For the record estimate I accept Vou96, Corollary 2, at statement scope.
The author's pp. 1, 3–4 give \(\mu=d\,h(\alpha)>2/(\log(3d))^3\) for the nonzero nontorsion inputs of degree at least two used here.
I also checked Nay18 for the positive definite determinant inequality and normal density, Li26 for the entropy conventions and Tao11, Theorem 1.7.15, for the two orders of integration.
The external proofs were not independently audited.

<a id="discrete-source"></a>
For attribution, BV20, Theorem 10, concerns differential entropy under absolute continuity hypotheses.
The matching discrete result is [Madiman, Marcus and Tetali, arXiv:0901.0055v3, p. 9, Corollary 2.6(1)](https://arxiv.org/pdf/0901.0055#page=9).
I checked that the summands \(b_i v_i\) are independent discrete variables in an abelian group and that changing the logarithm base scales all increments by the same positive factor.
The [edition record](https://arxiv.org/abs/0901.0055) gives *Random Structures & Algorithms* 40 (2012), 399–424, DOI `10.1002/rsa.20385`.
At inspection this work lacked a bibliography entry.

<a id="variation-source"></a>
I checked [Gun11, arXiv:1002.0042v2, pp. 3–4, Corollary II.3 and Example II.4](https://arxiv.org/pdf/1002.0042#page=3) against the convention in C932 v1.
The sum of the two relative entropies to the mean equals twice the increment here, and Gun11 uses half the \(L^1\) distance.
Its lower bound divided by two is \(g(\operatorname{TV})\), consistent with (12).
Both entropy comparisons are proved locally in v68.
These identifications add attribution only.
This finding is mathematical review without proof-assistant verification, adoption or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v68 statement](../../claims/Yin_C_G0933_v68.md#statement) | Entire domain, mask law, (1)–(2), same-mask collisions, interval upper bounds and both density regimes. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v68.md#origin) | Opening summary and scope of the comparison with the earlier updates and entropy arguments. |
| [Finding](#finding) | [Interior position](../../claims/Yin_C_G0933_v68.md#interior) | Irreducible nonzero input, margins, (3) and the adaptive supremum in (4). |
| [Finding](#finding) | [Omitted positions](../../claims/Yin_C_G0933_v68.md#omissions) | All parameter restrictions, simultaneous targets, (5)–(6) and the fraction of first words. |
| [Finding](#finding) | [Laurent consequence](../../claims/Yin_C_G0933_v68.md#laurent) | Constants, rounding, integer shifts, arbitrary diameter, (7), empty set and exact coefficients. |
| [Finding](#finding) | [Gaussian majorant](../../claims/Yin_C_G0933_v68.md#proof) | Normalized densities, determinant, central term retained globally, both tails and factor r in (8). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Full Gram update, arbitrary masks, limits in (9)–(11) and absolute constants. |
| [Finding](#finding) | [Random digits](../../claims/Yin_C_G0933_v68.md#random) | Conditional maximum, averaging, binary and Poisson amplitudes, disjoint replication, entropy and collision directions. |
| [Finding](#finding) | [Increment](../../claims/Yin_C_G0933_v68.md#derivative) | Convexity, (12)–(14), restriction to shifted intervals, endpoints, total variation and the character test. |
| [Finding](#finding) | [Representations](../../claims/Yin_C_G0933_v68.md#targets) | Conditioning cost, signed translations, matching, uniform probability bound, scaling back and monic division. |
| [Finding](#finding) | [Arithmetic limits](../../claims/Yin_C_G0933_v68.md#scope) | Original coefficients, comparison with one-sided tests, degree records, all fixed powers of the measure and logical limits. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Power basis, multiplicities and measure range for the Gaussian inputs. |
| [Finding](#finding) | [Gaussian identity](../../claims/Yin_C_G0933_v66.md#proof) | Normalization, determinant and center ratio (8), central estimate (10) and the earlier tail comparison. |
| [Finding](#finding) | [Omitted update](../../claims/Yin_C_G0933_v66.md#omissions) | Identity (11), Borel dependence, unit mixing mass and the later integration citation. |
| [Finding](#finding) | [Full Gram matrices](../../claims/Yin_C_G0933_v66.md#gram) | Remainder coordinates, kernel bases, monotonicity, reflection and leverage in (12). |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0933_v66.md#taylor) | Invertibility with multiplicities, (13), zero and neutral roots and convergence in (12). |
| [Finding](#finding) | [Earlier iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Comparison of the initial cube and full sequence across gaps only. |
| [Finding](#finding) | [Earlier replication](../../claims/Yin_C_G0933_v66.md#masks) | Fixed-mask Fourier inversion and forward multiplication compared with the annealed argument. |
| [Finding](#finding) | [Earlier entropy conventions](../../claims/Yin_C_G0933_v66.md#rates) | Maximum, Shannon entropy and support comparisons only. |
| [Finding](#finding) | [Earlier inputs](../../claims/Yin_C_G0933_v66.md#inputs) | Origins of the finite Gram and reflection identities, measure convention and independence of a Toeplitz limit. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Subsequent selection of the same mathematical interfaces and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent evidence for the original v66 Gaussian and determinant inputs, compared after direct inspection. |
| [Finding](#finding) | [C281 statement](../../claims/Yin_C_G0281_v1.md#statement) | Every positive integer length for a nonzero algebraic integer. |
| [Finding](#finding) | [C281 setup](../../claims/Yin_C_G0281_v1.md#argument) | Full binary support in the original number field. |
| [Finding](#finding) | [C281 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Cell injection, real and complex counts and the absolute support bound. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected proof and review of the interval support estimate. |
| [Finding](#finding) | [C282 statement](../../claims/Yin_C_G0282_v1.md#statement) | Abelian group, finite bits and separate Poisson setting. |
| [Finding](#finding) | [C282 setup](../../claims/Yin_C_G0282_v1.md#argument) | Shannon entropy, largest mass and collision conventions. |
| [Finding](#finding) | [C282 increments](../../claims/Yin_C_G0282_v1.md#entropy-set-function-thinning) | Monotonicity, one-bit cap and diminishing returns under independent additions. |
| [Finding](#finding) | [C282 Poisson comparison](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Squared amplitude in (6) on a full unit orbit, for comparison only. |
| [Finding](#finding) | [C282 decision](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Earlier finite-law and Poisson scopes. |
| [Finding](#finding) | [C283 statement](../../claims/Yin_C_G0283_v1.md#statement) | Nontorsion unit setting and finite-law divergence estimates. |
| [Finding](#finding) | [C283 setup](../../claims/Yin_C_G0283_v1.md#argument) | Natural logarithms and the finite entropy increment. |
| [Finding](#finding) | [C283 shifts](../../claims/Yin_C_G0283_v1.md#decreasing-binary-entropy-increments) | Injective index shifts and nested entropy comparisons only. |
| [Finding](#finding) | [C283 divergence](../../claims/Yin_C_G0283_v1.md#binary-increment-js-divergence) | Translation mixture, natural-log curvature, total variation and convolution. |
| [Finding](#finding) | [C283 matching](../../claims/Yin_C_G0283_v1.md#punctured-binary-near-invariance) | One-sided comparisons, labelled multiplicities and signed translations. |
| [Finding](#finding) | [C283 decision](../../claims/Yin_C_G0283_v1.md#decision-complete-retained-proof-adoption) | Earlier one-sided and matching scope. |
| [Finding](#finding) | [R535 on C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the support count. |
| [Finding](#finding) | [R535 on C282](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of the increment and Poisson conventions. |
| [Finding](#finding) | [R535 on C283](Yin_R_G0535_v1.md#current-binary-increment-finding) | Self-review of the divergence and punctured matching. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases, actual degree, irreducibility and nonzero constant below log two. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the strict-record reduction only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of the same bounded-degree and strict-decrease steps. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal perturbations in their original degree. |
| [Finding](#finding) | [Rank convention](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank before compression, for context only. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected scope of the deficient-rank comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the rank convention and its limitations. |
| [Finding](#finding) | [C209 statement](../../claims/Yin_C_G0209_v1.md#statement) | Earlier squarefree, nonzero-constant domain. |
| [Finding](#finding) | [C209 kernel](../../claims/Yin_C_G0209_v1.md#argument) | Finite integral relation basis and dual Gram determinant. |
| [Finding](#finding) | [C209 evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Distinct-root comparison in (2) only. |
| [Finding](#finding) | [C209 decision](../../claims/Yin_C_G0209_v1.md#decision-complete-retained-proof-adoption) | Separation of the earlier asymptotic input from the finite identities. |
| [Finding](#finding) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-review of the earlier finite kernel and root evaluation. |
| [Finding](#finding) | [C287 statement](../../claims/Yin_C_G0287_v1.md#statement) | Original real-cube and nonzero algebraic integer settings. |
| [Finding](#finding) | [C287 residual](../../claims/Yin_C_G0287_v1.md#endpoint-gram-mahler-entropy) | Endpoint leverage, determinant equality and monic residual in (10)–(13). |
| [Finding](#finding) | [C287 Fourier formulas](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Integer orthogonality for a maximum and a collision only. |
| [Finding](#finding) | [C287 decision](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Original finite Gram argument and review scopes. |
| [Finding](#finding) | [R537](Yin_R_G0537_v1.md#current-posterior-gram-finding) | Self-review of the earlier finite determinant identities. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g288) | Independent C287 coverage of the finite residual, shifts and Fourier formulas. |
| [Finding](#finding) | [C345 v621 domain](../../claims/Yin_C_G0345_v621.md#statement) | Earlier hyperbolic unit assumptions. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v621.md#evaluation) | Equality of boundary moduli for a linear factor only. |
| [Finding](#finding) | [Reflection decision](../../claims/Yin_C_G0345_v621.md#decision-short-numerator-reviewed) | Scope of the earlier interior reflection. |
| [Finding](#finding) | [R562 v758](Yin_R_G0562_v758.md#finding) | Independent review of the factor identity in the earlier setting. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure and total logarithmic root formula. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the inaccurate normalized-height wording. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=1) | Page 1 of arXiv:0905.0604v1 for the logarithmic mean only. |
| [Finding](#finding) | [Root convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicity, leading coefficient and conversion to absolute height. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) in arXiv:math/0701397v2. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 on total measure, at statement scope. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author's edition and page numbering. |
| [Finding](#finding) | [Vou96 original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Pages 1, 3–4 of arXiv:1211.3110v1, hypotheses, absolute height and first inequality of Corollary 2. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Positive definite matrix comparison and edition. |
| [Finding](#finding) | [Nay18](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2 for Hadamard's inequality and the multivariate normal density. |
| [Finding](#finding) | [Product integrals](../literature/Tao11/Yin_U001.md#fubini) | Both integration orders in Theorem 1.7.15 for the nonnegative mixtures. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary edition and page offset. |
| [Finding](#finding) | [Tao11 original](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, PDF pp. 216–217, Theorem 1.7.15 and Remark 1.7.16. |
| [Finding](#finding) | [Entropy conventions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Natural-log definitions only. |
| [Finding](#finding) | [Li26](../../literature/pdf/Li26.pdf#page=1) | Discrete mass and endpoint conventions on p. 1 of arXiv:2609.01529v2. |
| [Finding](#finding) | [BV20 comparison](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | Absolute continuity requirement on the differential entropy comparison. |
| [Finding](#finding) | [BV20 original](../../literature/pdf/BV20.pdf#page=11) | Sections 2.2–2.4, pp. 7–12 of arXiv:1510.04043v4, entropy types, (2.9) and Theorem 10. |
| [Finding](#finding) | [Discrete source identification](#discrete-source) | [Madiman, Marcus and Tetali, arXiv:0901.0055v3, p. 9](https://arxiv.org/pdf/0901.0055#page=9), Corollary 2.6(1) for the independent discrete summands. Attribution only. |
| [Finding](#finding) | [Divergence source identification](#variation-source) | [Gun11, arXiv:1002.0042v2, pp. 3–4](https://arxiv.org/pdf/1002.0042#page=3), Corollary II.3 and Example II.4 for half the L1 distance. Attribution only. |
| [Finding](#finding) | [C932 v1 attribution](../../claims/Yin_C_G0932_v1.md#sources) | Identification of the two-law convention in Gun11. |
| [Finding](#finding) | [R1800](Yin_R_G1800_v1.md#finding) | Independent comparison of the Gun11 normalization in C932 v1 only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities for Den09, Smy08, Vou96, Nay18, Tao11, Li26, BV20 and Gun11, and lookup of arXiv:0901.0055. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and original objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the meaning of failure of the uniform gap. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Joint scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the arithmetic coefficients, for context only. |
