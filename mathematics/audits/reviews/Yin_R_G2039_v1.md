---
author: Yin
---

# Sparse digits at the expansion scale in C933 v90

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T03:58 UTC I found both theorems of [C933 v90](../../claims/Yin_C_G0933_v90.md#statement) supported, including (1)–(13), the relative lower estimate in Theorem 1 and the one-sided finite-length conclusions.
The bound on the total number of exterior roots counted with multiplicity is fixed throughout the small-measure limit.
The estimates describe a hypothetical shrinking Salem sequence and leave both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development notes or an author defense.
I received the task and allocation context, the fixed path and digest, and the points to test.
Before inspection I verified working-file SHA-256 `6168E4E41ED6870D73287AA0090AD9BD21B8AFC5D796C13428F268600A7E0310` for all 27,933 bytes, lines 1–441 before any decision append.
I read the applicable rules and task scope, the full candidate and the necessary mathematical passages, treating references to earlier reviews as pointers.
I formed my first mathematical findings before reading the prior project verdicts.
I then compared the selected decisions, review relationships and bindings, checked the source passages and verified the comparison scopes below.
I found no local `mathematics/erratum.md` or relevant pending objection.
This finding covers the specified proof by mathematical inspection, without proof-assistant verification, adoption or Task completion.

### Rates and the reduction to one intensity

Monic division gives the full integral lattice even when multiplication by \(X\) has a kernel.
The two Poisson series of mean \(a/2\) give total absolute coefficient mass one and exponent \(-a f\), agreeing with C282 (6) since \(f(t)=2\sin^2(\pi t)\).
Integration selects the zero residue, and the all-zero draws have probability \(e^{-na}\).
Two independent zero residues concatenate to zero, so the negative logarithms are finite, nonnegative and subadditive.
For each fixed block size the remainder costs a bounded amount, proving convergence to the infimum, including along multiples of any fixed length.

For \(n\ge d\), the first \(d\) columns give \(W_n\ge I\).
The ellipsoid has radius at most \(1/4\) in the ambient Euclidean norm, projects injectively and has cost at most \(a\pi^2/8\).
I checked the Taylor argument of v66 directly without its small-measure restriction on the Gaussian iteration.
Vanishing of all jets below the respective multiplicities forces divisibility by \(P\), hence the jet matrix \(T\) on degrees below \(d\) is invertible.
At a zero root, row \(h\) has only the unit entry at \(i=h\).
At any root the squared row norm is at most \(n^{2h+1}\max(1,|\beta|)^{2n}\).
The product bounds \(|\det T|^2\det W_n\) by \(n^{\sum_\beta m_\beta^2}e^{2n\mu}\).
The ellipsoid volume thus gives the upper rate \(\mu\) after taking \(n\to\infty\) at fixed \(P,a\).
For the binary support, \(W_n^{-1/2}V_n\) has orthonormal rows, so disjoint unit cubes about the integral vectors \(V_n b\) for distinct outputs fit after applying \(W_n^{-1/2}\) inside radius \(\sqrt n+\sqrt d/2\).
This gives log support at most \(n\mu+O_P(\log(2n))\), with the finitely many shorter lengths absorbed at fixed \(P\).

Hölder gives log convexity of \(Z_n\) in \(a\).
The limiting negative logarithm per position is concave, nondecreasing and zero at zero.
Thus with \(r=\Psi(P,\mu)/\mu\) the exact bounds are
\[
 r\min(a,\mu)\le\Psi(P,a)\le\min(a,\mu).
\]
The lower bound holds at every finite length by the infimum formula.
It controls arbitrarily small positive \(a\) relatively, with equality at zero, and needs no uniform ellipsoid constant as \(a\) grows.

### Angles and repeated roots

From any subsequence one can extract a fixed number of exterior indices, a fixed conjugation involution and convergent radial fractions.
The discarded indices have total fraction tending to zero because their number is bounded.
The retained limits are positive, conjugation invariant and sum to one.
The actual columns continue to use all roots.

Countability of \(\mathbb Z^m\) and compactness of the extended real line permit a single diagonal extraction for the rescaled angle representatives.
For a fixed pair of finite-limit relations the representatives are \(O(\mu)\), so addition and negation eventually have no wrap.
This proves the subgroup assertion and the additive functional extends on the rational span by clearing denominators.
Since conjugation negates that functional, antisymmetrization preserves it.
Within each class the corrected angles then differ by \(o(\mu)\) modulo one.
In a self-conjugate class doubling gives \(o(\mu)\) modulo one, so all members are near the same choice of \(0\) or \(1/2\).
For a paired class the negative representative works on its partner.
The unique small signed residuals give antisymmetric \(\omega'_i\), including zero residual at a real root.

For \(u\in\Gamma\), the common-angle substitutions leave \(u\cdot\varphi=o(\mu)\) modulo one.
For every other fixed \(u\) the distance divided by \(\mu\) still diverges after the \(O_u(\mu)\) correction.
The geometric sum bound therefore gives the character limit on each time interval, with the interval length as the constant-mode weight.
At \(A=1\) normalization to a probability changes the multiplier by a factor tending to one.
Weak compactness on the fixed torus gives a probability with Fourier coefficients \(\mathbf 1_\Gamma\).
Each relation holds almost surely since a unit complex variable of mean one equals one almost surely, and the relations are countable.
Translation by \(H\) preserves the coefficients, which determine the measure by uniform trigonometric approximation.
Consequently the coordinate characters are equal exactly within classes and orthogonal otherwise, even for disconnected \(H\).
Step approximation in time and uniform angular approximation give (4) for continuous tests.

In the recursion for \(E_j\), integration at a matching exponent raises the polynomial degree by one and at other exponents preserves the degree bound, with a possible constant coefficient at the new exponent.
This holds for both signs of time and includes exact repetitions.
At every step \(j\ge1\) uniform convergence on compact intervals passes through the integral since its length and the exponential kernels stay bounded there.
After removal of \(e^{\eta_B t}\) the limiting recursion gives \(j\int_0^t s^{j-1}\,ds=t^j\).
For \(t\le s\le0\) the two exponential bounds multiply to \(e^{\kappa t}\), leaving \(j\int_t^0 |s|^{j-1}\,ds=|t|^j\).
No inverse root separation occurs.
A fixed group has a real character, a real limiting exponent and a conjugation-closed full list, so taking real parts uses only allowed multiplicities even when an initial sublist is not closed.
Paired groups give real sums by conjugation.
This works also when two conjugate angles coalesce but their limiting exponents differ.

### Translation and the block limit

After sampling at \(\mu b\) the terms in (5) are polynomial multiples of the actual nonzero exterior powers \(\beta_i^b\).
The shift minus \(\beta_i\) lowers the polynomial degree, so its power with exponent equal to the root multiplicity annihilates each such term on the entire integer line.
A vector starting at \(-iL\) therefore adds exactly \(y_{j-iL}\) at position \(j\) by forward recurrence from its first \(d\) entries.
This never requires inversion of the full recurrence.
Compact coefficient support and summation of \((1+|\mu b|^m)e^{\kappa\mu b}\) over negative times give (6), since each unit of rescaled time contains at most \(1+1/\mu\) samples.
The resulting \(C_0\) is independent of \(A,N\) on the tail of this subsequence.

Each fixed group provides \(r_B\) real coefficients and each pair provides \(2r_B\), for \(m\) real coordinates in total.
They have independent triangular densities with Fourier transforms equal to squared moduli.
Absolute Fourier convergence thus leaves nonnegative integrated coefficients before insertion of the offset phases.
Taking absolute values bounds every offset integral by the zero-offset one.
Haar translation leaves \(Z_{NL}\) unchanged.
For each future shift the omitted part uses a subset of the negative times once each, costing at most \(2\pi C_0\) in the log by the derivative bound.
Integrating the latest remaining variable first removes exactly its own block by the offset bound.
This proves the first inequality of (7), and the fixed-input limit in \(N\) proves the second with the indicated sign.

At fixed \(A\) the uniform errors on \([0,A]\) cost \(o(1)\) in the exponent since \(\mu L\le A\).
One representative per class gives a fixed continuous test in (4) by taking the real part on the ambient torus.
Conjugacy makes the sum real on both the sample and \(H\).
The exponentials averaged against \(\sigma\) lie in \([e^{-2A},1]\), justifying bounded convergence in (8) and passage to the logarithm.

### Oscillation and real volume

After collecting equal exponents, a coefficient vector of maximum norm one cannot represent a constant.
Including exponent zero, the product of the annihilating differential operators for all other exponents is triangular and invertible on the chosen polynomial factor.
A sequence contradicting uniform oscillatory decay therefore has a normalized subsequence converging in \(C^2\) to a nonconstant real analytic function.
Its derivative has finitely many zeros even including the endpoints, by analyticity on a neighborhood.
Off intervals of arbitrarily small total length about them, the normalized first derivatives are bounded away from zero and second derivatives are bounded.
Integration by parts gives a bound tending to zero there as the original norm diverges.
Translation back by \(-a\) has polynomial coefficient norm \(O((1+A)^m)\) by the binomial formula.
This accounts for the threshold in (9) after the factor \(e^{\lambda_\eta a}\), uniformly in \(h,x\) for the limiting system.

For a fixed \((\eta,j)\) the contributing characters are distinct because identical pairs were grouped.
At nonreal \(\eta\) their coefficients are free complex numbers, with the conjugate exponent determined.
At real \(\eta\) a conjugate pair of distinct characters contributes two real coordinates and two characters, while a self-conjugate character contributes one of each.
Thus the dimension is \(b_\eta m_{\eta,j}\).
Summing over \(j\) counts each occurrence exactly once, with weight \(\lambda_\eta\) giving the second identity in (10).
Orthogonality gives a trivial common kernel of evaluations over the correct scalar field, so the required finite evaluation bases exist.
Translation multiplies free complex coordinates by phases and real fixed coordinates by signs, preserving absolute real determinant.
The different blocks use disjoint variables after conjugate pairing.
Consequently the full change of real variables has a constant nonzero absolute determinant and bounded image on the support, with no independence assumption on the new coordinates.

The indicator of a hit by some coefficient dominates the weighted average because the weights in (10) sum to one.
Only after integrating this inequality in \(h\) can each scalar term be replaced by its mean over the chosen translates.
This gives (11) with weight \(b_\eta\lambda_\eta\) per evaluation.
Convexity bounds the exponential of the negative mean from above by the mean of the exponentials.
For fixed \(h\), a bounded joint density on the product of balls then suffices for the product upper bound.
For \(0<|u|\le B_0\le R_A\) the excluded integers are at most \(1+\lambda_\eta^{-1}\log(R_A/|u|)\).
The resulting singularity has radial integral proportional to \(\int_0^{B_0} r^{\varepsilon b_\eta-1}\,dr\), finite in both dimensions.
The point zero is null.
The total exponential weight is one and the product of the powers of \(R_A\) is \(R_A^{(1-\varepsilon)m}\), giving (12).

After (7) the lower limit along this subsequence is at least
\[
 \frac{-\log I_A-2\pi C_0}{A}
 \ \ge\ 1-\varepsilon-O_\varepsilon\!\left(\frac{\log(2A)}A\right)-\frac{2\pi C_0}A .
\]
The constants may depend on the limiting system.
First let the integer \(A\) tend to infinity and then let \(\varepsilon\) decrease to zero.
Every subsequence admits this extraction, excluding any fixed positive shortfall in (3) at fixed \(m_0\).
No interchange with a growing time interval or a growing number of exterior roots is used.

### Real Rényi orders and the common mask

For fixed \(P,n\) the finite frequencies in the circle restriction eventually separate, since each nonzero difference polynomial has finitely many integer zeros.
Every fixed nonconstant torus character likewise integrates to zero on all sufficiently late circles.
Uniform approximation of the continuous \(|G|^s\) proves the required integral convergence for each real \(s\in[1,2]\).
With probability Haar and counting measure on the dual, Hausdorff–Young has constant one and gives (13).
At infinity the coefficient supremum is bounded by the \(L^1\) norm directly.
For all these orders
\[
 H_q=-s\log\|(p_y)\|_q\ \ge\ -\log\int|G|^s
 \ \ge\ -\log Z_n(P,s p(1-p)).
\]
The factor \(s=q/(q-1)\) from the log power sum cancels the \(1/s\) from the norm, with \(s=1\) at infinity.
The squared one-bit modulus is \(1-2p(1-p)f\), and the exponential bound remains valid at a zero factor.

The independent pair of block laws has additive entropy.
The map \((u,v)\mapsto u+X^n v\) merges masses, increasing the power sum at finite \(q>1\) or the largest mass at infinity in the non-strict sense.
Thus subadditivity applies also to biased bits and singular multiplication.
The zero word gives \(-s\log(1-p)\) as an upper bound per position, and the support bound gives \(\mu\) in the limit.
If \(s p(1-p)\le\mu\) then \(p\le2\mu\), so replacing this intensity by \(sp\) costs \(O(\mu^2)\).
Otherwise both minima are saturated.
The upper expansion is needed only for \(sp\le\mu\).
All constants here are uniform since \(1\le s\le2\), with no uniform circle approximation rate needed.

For a common mask the conditional difference factor is one or \(\cos^2(\pi t)\), giving \(1-(\rho/2)f(t)\) on averaging.
These nonnegative factors give the asserted upper bound on the collision probability.
The digitwise coincidence event gives \((1-\rho/2)^n\), and Cauchy–Schwarz on each conditional law gives the reciprocal full support bound before averaging.
Zero differences concatenate independently, giving the limit as an infimum.
For \(\rho/2\le\mu\) the upper rate \(-\log(1-\rho/2)\) differs from \(\rho/2\) by \(O(\mu^2)\), and for \(\rho/2>\mu\) the support bound suffices.
This proves (2), including zero bias or retention, \(p=1/2\), \(\rho=1\) and both order endpoints.
At \(p/\mu\to\tau\) the two stated examples follow by setting \(s=2,1\).
The finite conclusions are lower bounds on the normalized entropies and negative logarithms.

### Sources and arithmetic limits

I accept the external statements at the scopes below without an independent audit of their original proofs.
Walkden supplies compactness and uniqueness, and the proof of Tao10 Proposition 1 supplies uniform density on the ambient torus.
The quantitative Fejér error questioned in the source unit is unused.
The product integrands are nonnegative Borel functions on finite or \(\sigma\)-finite products, and the Fourier series used under integration are absolutely summable.
Tao11 Theorem 1.7.15 gives both orders, and Theorem 1.4.49 with dominator one covers (8).
BV04 (3.5) applies to bounded real variables, and its finite Hölder inequality applies to the continuous torus integrands by normalized Riemann sums.

C345 v637 and R562 v774 identify the normalization used at (13).
I verified the full real range directly in [Tao09, §2, equation (6) after Corollary 22](../../literature/pdf/Tao09/fourier-transform-20090406.html#hy).
This supplies a primary locator for the coefficient inequality independently of the polynomial hypotheses in C345.
Li26 supplies the entropy conventions alone.
DGB16 Lemma 2.2 uses log cardinalities, and the three subadditivity arguments here establish their own hypotheses.
I found no unresolved mathematical or source premise.

The v85 and v89 pre-decision prefixes match R2032 and R2038.
For v66 I reproduced the R2008 digest in memory through line 472 with the earlier wording of line 171 recorded in R2011.
For v68 the R2010 digest agrees through line 358 after omitting the later attribution lines 277–278.
These differences leave the used passages unchanged.
The error allowed by the v68 thinning bound need not vanish relative to \(\mu\) at fixed \(\rho/\mu\).
The basis averaging in v89 is a precedent only.
The translation argument uses the recurrence from v85 without its separate quantitative estimates.
The self-reviews of C282 and C235 concern their original settings, and I checked the lattice and merging steps here directly.

The column \(v_d=(-P_0,\ldots,-P_{d-1})^{\mathsf T}\) contains the negatives of all \(g\) free coefficients on the degree \(2g\) reciprocal perturbations, hence has rank \(g\).
This concerns the full recurrence, since a word of length at most \(d\) sees only initial basis columns.
A Salem minimal polynomial has one exterior root, so a hypothetical sequence approaching one fits the bounded-count regime.
The estimates supply neither a contradiction nor such a sequence.
Failure of a proposed stronger obstruction would concern that mechanism alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v90 statement](../../claims/Yin_C_G0933_v90.md#statement) | Theorem 1, all hypotheses, (1), relative error and uniform finite lower bound. |
| [Finding](#finding) | [v90 digits](../../claims/Yin_C_G0933_v90.md#digits) | Both experiments, Theorem 2, (2), limiting examples, real orders and finite scope. |
| [Finding](#finding) | [v90 origin](../../claims/Yin_C_G0933_v90.md#origin) | Opening summary, earlier thinning regime and stated proof antecedents. |
| [Finding](#finding) | [v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson identity, limit, ellipsoid, concavity and reduction to (3) at every intensity. |
| [Finding](#finding) | [v90 fast angles](../../claims/Yin_C_G0933_v90.md#fast) | Every extraction, conjugation, residual phases, subgroup, orthogonality and (4). |
| [Finding](#finding) | [v90 modes](../../claims/Yin_C_G0933_v90.md#modes) | Recursion, exact and limiting collisions, real dimensions, bilateral recurrence and (5)–(6). |
| [Finding](#finding) | [v90 block integral](../../claims/Yin_C_G0933_v90.md#blocks) | Offset inequality, negative-time translations, reverse integration, (7)–(8) and fixed-time convergence. |
| [Finding](#finding) | [v90 oscillation](../../claims/Yin_C_G0933_v90.md#oscillation) | Real exponential polynomials, uniform decay, inverse translation and (9). |
| [Finding](#finding) | [v90 volume](../../claims/Yin_C_G0933_v90.md#volume) | Evaluation bases, dimensions, determinant, weights, Jensen, radial bounds, (10)–(12) and ordered limits. |
| [Finding](#finding) | [v90 entropy](../../claims/Yin_C_G0933_v90.md#entropy) | Circle restriction, (13), biased-word and common-mask bounds, existence, normalization and uniform errors. |
| [Finding](#finding) | [v90 scope](../../claims/Yin_C_G0933_v90.md#scope) | Sources, rank of the full observation, conditional Salem application and limitations. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monicity, multiplicities and distinction between the small-measure theorem and the two elementary bounds used. |
| [Finding](#finding) | [v66 Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Power basis, coefficient column, \(V_n,W_n,D_n\) and identity initial block. |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | All jets, zero roots, positive definite row Gram matrix and (13) for each fixed monic input. |
| [Finding](#finding) | [v66 support](../../claims/Yin_C_G0933_v66.md#rates) | Disjoint cubes, polynomial volume loss, entropy upper bound and merging with a kernel. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Taylor and support arguments and R2008. |
| [Finding](#finding) | [v85 domain](../../claims/Yin_C_G0933_v85.md#statement) | Real bilateral modes in (2) with multiplicity and conjugation. |
| [Finding](#finding) | [v85 shift](../../claims/Yin_C_G0933_v85.md#past) | Triangular action and repeated-root dimensions only. |
| [Finding](#finding) | [v85 translation](../../claims/Yin_C_G0933_v85.md#torus) | First \(d\) entries, forward monic recurrence and translation invariance. |
| [Finding](#finding) | [v85 selection](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selection of the two recurrence passages and R2032. |
| [Finding](#finding) | [C282 domain](../../claims/Yin_C_G0282_v1.md#statement) | Original Poisson experiment at a nontorsion algebraic unit. |
| [Finding](#finding) | [C282 Poisson calculation](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Fourier square (6) at mean \(a/2\), with the general lattice calculation checked in v90. |
| [Finding](#finding) | [C282 selection](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Original argument and self-review at the Poisson interface. |
| [Finding](#finding) | [C235 domain](../../claims/Yin_C_G0235_v1.md#statement) | Original fair scalar sums and order range. |
| [Finding](#finding) | [C235 merging](../../claims/Yin_C_G0235_v1.md#renyi-rates) | Additivity and deterministic merging without relying on injectivity of multiplication here. |
| [Finding](#finding) | [C235 selection](../../claims/Yin_C_G0235_v1.md#decision-complete-retained-proof-adoption) | Original entropy argument and self-review only. |
| [Finding](#finding) | [C345 v637 domain](../../claims/Yin_C_G0345_v637.md#statement) | Conjugate real exponents and probability convention only. |
| [Finding](#finding) | [C345 v637 Fourier step](../../claims/Yin_C_G0345_v637.md#limit) | Normalized circle coefficient bound, excluding the separate moment conclusion. |
| [Finding](#finding) | [C345 v637 selection](../../claims/Yin_C_G0345_v637.md#decision-successive-rows-reviewed) | Adopted Fourier step and R562 v774. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree for the rank comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and rank of the coefficient vector. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Review of the observation convention, without invoking the perturbation theorem. |
| [Finding](#finding) | [v68 thinning](../../claims/Yin_C_G0933_v68.md#statement) | Same-mask collision comparison in (1) at bounded density ratio. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Earlier estimate and R2010 as comparison. |
| [Finding](#finding) | [v89 basis](../../claims/Yin_C_G0933_v89.md#basis) | Averaging before the exponential as method provenance only. |
| [Finding](#finding) | [v89 selection](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Earlier basis argument and R2038 as provenance. |
| [Finding](#finding) | [C642 source account](../../claims/Yin_C_G0642_v1.md#classical-source-and-reuse-scope) | Locator for the strong compact-group inequality, excluding the weak-space argument. |
| [Finding](#finding) | [v66 source edit](../../claims/Yin_C_G0933_v66.md#omissions) | Attribution on line 171 for the digest comparison only. |
| [Finding](#finding) | [C642 selection](../../claims/Yin_C_G0642_v1.md#decision-whole-reviewed-2026-10-23) | Identification of the earlier independent source check in R848. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and authority for the scoped review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization, full alternatives and completion limits only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total logarithmic measure, multiplicities and original quantifiers. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common scope for the individual participation. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC context for the full trajectory and actual observations only. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 evidence on the Taylor determinant, support, merging and their source conventions. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Earlier wording of v66 line 171 for the digest comparison alone. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Independent v85 evidence on bilateral modes and the recurrence translation, including the scope of the v66 inputs. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent v68 evidence on the earlier same-mask estimate and its density regimes. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent v89 evidence on random basis averaging and comparison of earlier inputs. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of C282 at the original Fourier-square normalization. |
| [Finding](#finding) | [R516](Yin_R_G0516_v1.md#current-greedy-renyi-finding) | Self-review of C235 at the independent pair and merging step. |
| [Finding](#finding) | [R562 v774](Yin_R_G0562_v774.md#finding) | Independent evidence on the normalized circle operator and interpolation endpoints. |
| [Finding](#finding) | [R848](Yin_R_G0848_v1.md#whole-weak-fourthirds-finding) | Independent C642 evidence restricted to identifying Tao09 (6) at strong exponents. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence on the rational rank convention in C910 v16. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm with multiplicity and leading coefficient. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique exterior conjugate of the minimal polynomial. |
| [Finding](#finding) | [Li26 definitions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Entropy conventions only, excluding any transfer of fair-bit comparisons. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | Version 2, §1.1, discrete power sums and the infinity endpoint. |
| [Finding](#finding) | [DGB16 trajectories](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditivity and infimum convention for comparison. |
| [Finding](#finding) | [DGB16 original](../../literature/pdf/DGB16.pdf#page=9) | Published p. 620, Lemma 2.2 and the scope of its Fekete argument. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Theorem 1.1 with singleton blocks for the positive definite Gram determinant, using the inspection in R2008. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Borel probability limits on a compact metric space. |
| [Finding](#finding) | [Wal18 original](../../literature/pdf/Wal18.pdf#page=64) | Printed pp. 63–64, Theorem 7.2.1 and Proposition 7.2.4 for uniqueness and subsequential limits. |
| [Finding](#finding) | [Tao10 criterion](../literature/Tao10/Yin_U001.md#tao10-u001) | Character convention and qualitative approximation. |
| [Finding](#finding) | [Tao10 limitation](../literature/Tao10/Yin_U001.md#fejer-rate) | Uniform approximation only, excluding the disputed Lipschitz rate. |
| [Finding](#finding) | [Tao10 original](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl) | Proposition 1, density in the uniform norm in its proof, for (4) and (13). |
| [Finding](#finding) | [Tao09 original](../../literature/pdf/Tao09/fourier-transform-20090406.html#hy) | Section 2, Corollary 22 and (6), probability Haar to dual counting measure with norm one for all real \(1\le s\le2\). |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Author’s preliminary version and printed page correspondence. |
| [Finding](#finding) | [Tao11 convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Printed pp. 111–112, Theorem 1.4.49 and Remark 1.4.50 on the fixed coefficient probability. |
| [Finding](#finding) | [Tao11 products](../literature/Tao11/Yin_U001.md#fubini) | Both orders of nonnegative integration, excluding the duplicated display in Theorem 1.7.21. |
| [Finding](#finding) | [Tao11 original](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, Theorem 1.7.15 for measurable nonnegative integrands. |
| [Finding](#finding) | [BV04 edition](../literature/BV04/readme.md) | Identification of the corrected seventh printing. |
| [Finding](#finding) | [BV04 Jensen](../../literature/pdf/BV04.pdf#page=91) | Printed p. 77, §3.1.8, (3.5) on bounded random variables in (11)–(12). |
| [Finding](#finding) | [BV04 Hölder](../../literature/pdf/BV04.pdf#page=92) | Printed p. 78, §3.1.9, finite inequality and normalized sums for the concavity step. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Registration of the cited Fourier, compactness, integration, determinant, entropy and convexity sources. |
