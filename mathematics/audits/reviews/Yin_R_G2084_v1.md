---
author: Yin
---

# Independent review of limiting cofactor multiplicities in C147 v261

## Finding

At 2026-12-20T20:56 UTC I found both theorems and the concluding fixed-input application of [C147 v261](../../claims/Yin_C_G0147_v261.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical dependency.
The vectors covered by (4) are the feasible vectors, those satisfying the equivalent conditions of Theorem 1.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context with no role in developing or repairing the proof.
I checked the entire 301-line working file with SHA-256 A83C5A06C802E995089FF7BD024026A43622CC77D7314FCFF3917E9A63134F41 before any later decision.
I received the task requirements and fixed input without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies, including v260, before consulting prior assessments or review conclusions.
I then checked the source evidence, decisions and relevant findings with their relationships and bindings.

### The strict constraint and the optimizing test

The hypotheses on \(F\) and \(W\) agree with v259, with \(x=1+W/d\) in v254 and v255.
For integer degrees, \(\deg H<\lceil aW\rceil\) is equivalent to \(\deg H<aW\) even at integral \(aW\).
The circle mean includes the leading coefficient and all roots with multiplicity.
Removing powers of \(X\) before the centered formula handles a zero at the origin, and circle zeros give integrable logarithms for arclength.
Thus \(0<m(F)\le b\le\log\ell(F)\), since \(m(H)\ge0\) for integral cofactors and \(H=1\) is allowed.
Reflection gives mass \(n_P\), arclength for each zero root and a point mass for each circle root.
The upper bounds in (2) are summable, so subtraction from those bounds justifies the potential representation even at a point of divergence to \(-\infty\).

I checked the equality \(E(\rho)=2\tau\) and uniqueness at this same strict infimum.
The test bound in v255 is \(E(\rho')\le2\tau'\) for every conjugation-invariant probability satisfying the polynomial lower tests with a finite nonnegative charge.
The real determinant argument uses symmetry and the lower test on every nonzero integral polynomial, including multiples of \(F\).
Poisson convolution costs at most \(-\tfrac12\log r\) per root for \(0<r<1\).
In v259 the maximum difference \(\tau'-E(\rho')/2\) on the maximizing face is zero immediately for positive limiting rank by (9).
For vanishing rank, (7) and (14) there bound both the measure per degree and the energy of the smoothed probability.
The fixed smoothing limit gives \(E(\eta)\le2m_0\) in the notation of v259, while the varying smoothing in (13) pairs weakly with the strongly convergent count tests.
Thus \(m_0+\tau_*=\langle\rho_*,\eta\rangle_E\le E(\rho_*)/2+m_0\), forcing the same zero difference.
Uniqueness at maximum difference in v255 therefore applies to the whole maximizing face.

For strict positivity I checked the contradiction in v260.
If \(b=m(F)\), the upper bound on the normalized logarithm and its mean force convergence to \(m(F)\) in \(L^1(\sigma)\) and \(m(H)/a\to0\).
At a subsequential degree ratio \(w_0\), the nonconstant Fourier coefficients then give \(\omega_F+\omega_H/a\to(d+w_0)\sigma\).
Fixed positive-measure factors have vanishing multiplicity per copy, and a fixed zero-measure irreducible other than \(X\) would give a forbidden atom if its multiplicity stayed positive per copy.
The factor \(X\) contributes only arclength.
The discriminant bound gives vanishing fixed nonconstant moments for irreducibles of growing degree and vanishing measure per degree.
For any positive cutoff on measure per degree the high-measure factors use \(o(a)\) degree, and the low-measure factors of bounded degree form a finite list.
This forces \(\omega_H/a\to w_0\sigma\), which would make \(|F|\) constant on the circle despite the nonzero degree-\(d\) Fourier coefficient of \(|F|^2\).
Consequently \(b>m(F)\), and zero charge is impossible since it would force arclength.

### Limits of the factors in (6)–(8)

Writing the cofactor as a signed content times its primitive factors yields (6) exactly, with \(I_\rho(F)=b+W\tau\).
For each nonzero integral polynomial the lower test and the upper bound make the logarithmic integral finite.
Every excess term in (6) is nonnegative and tends to zero.
Since \(\tau>0\), the degree ratio tends to \(W\).
The logarithmic content per copy vanishes and every positive limiting coordinate has \(J(R)=0\).
In particular \(J(F)=b+(d+W)\tau>0\).
The circle mean bounds \(m(H_i)/a_i\) by the normalized log length minus \(m(F)\).
Countability and the coordinate bounds \(W/n_R\) allow diagonal extraction, and finite subsums give both summability conditions.
The same finite subsums tested against nonnegative continuous functions show that the remaining measure \(\eta\) is positive with mass \(w\), and the remaining scalar \(h\) is nonnegative.

For (8) the proof of v259 (12) applies to a single irreducible regardless of whether it is forced.
The roots are distinct in characteristic zero and the nonzero polynomial discriminant is integral even for nonmonic inputs, with value one in degree one.
The leading coefficient occurs with exponent \(2n-2\) in the discriminant and gives the full \(2(n-1)m(R)\) term with the reflected distances.
At \(u=1/n\), \(1-e^{-2/n}\ge1/(2n)\) and \(n(n-1)u=n-1\).
Undoing smoothing through frequency \(k\) costs at most \(e^{2k/n}\) in squared norm.
Thus after division by \(n\) the coefficient of \(m(R)\) is at most \(2e^{2k/n}\) and the remaining upper bound is \(e^{2k/n}(\log(2n)+1)=o(n)\) for fixed \(k\).
For bounded \(n\) the trivial moment bound in the proof forces bounded \(m(R)\) at every exception, so \(\ell(R)\le2^n e^{m(R)}\) gives only finitely many exceptions.

The finite Fourier norm inequality uses weights \(t_{i,R}n_R\) on the vectors for \(\omega_R/n_R\).
For fixed \(S\) containing the exceptions, the two scalar tails in degree and measure tend to \(W-\sum_{R\in S}n_Rt_R\) and \(h_0-\sum_{R\in S}m(R)t_R\), using the vanishing content term.
The truncated energy passes to the limit by continuity of finitely many moments.
Exhausting the indices then gives \(E_k(\eta)\le w((2+\epsilon)h+\epsilon w)\).
Removing \(\epsilon\) before increasing \(k\) yields (7) without assuming finite energy for any individual boundary atom.

### The pointwise bound and the equality case

At fixed \(0<r<1\) the smoothed logarithm has a continuous kernel, including for reflected point masses.
The limiting mass is \(d+W\), so the unsmoothed potential exceeds the smoothed one by at most \(-(d+W)\log r/2\), which tends to zero.
This proves (9) at every point, including those with potential \(-\infty\).
For two positive measures of finite energy their sum has finite energy by the Fourier norm inequality.
The nonnegative kernel \(\log(2/|z-y|)\) therefore has finite mixed integral, and polarization of v255 (6) gives the sign \(-\langle\eta,\rho\rangle_E\).
For the infinite series of polynomial logarithms the summable upper bounds and \(I_\rho(R)\ge-n_R\tau\) justify termwise integration with finite result.
By contact on all positive coordinates the integral of the fixed part is \(b+w\tau\).
Hence (9) gives
\[
  w\tau+h\le\langle\eta,\rho\rangle_E
     \le\sqrt{2wh}\sqrt{2\tau}\le w\tau+h .
\]
This forces \(h=w\tau\), including \(h=0\) when the remaining mass is zero.
For \(w>0\), expansion gives \(E(\eta-w\rho)\le 2wh-2w(w\tau+h)+2w^2\tau=0\).
Equal masses supply the missing constant Fourier coefficient, so \(\eta=w\rho\), also true for \(w=0\).
These identities determine every further cluster point at the given coordinates, proving (3) along the original coordinate-convergent sequence.
The nonnegative difference \(b-\Phi_t\) has zero integral against \(\rho\), giving the asserted almost everywhere equality.

### The converse and the exterior sequence

For \(D=d+W\) and \(\lambda=db(W)/D\), the strict budget gives \(B_\lambda=b(W)\).
Indeed crossing the degree bound costs at least \(b(W)\), and below it the height costs at least that much with arbitrarily close witnesses.
In v260 (12) one has \(J_\lambda-b=(S_W-b)/(1+d\gamma/\lambda)\) and \(S_W\le\log\ell(F)-W\gamma\).
Unbounded \(\gamma=m(Q)/n_Q\) would give a subsequence along which the upper limit of \(J_\lambda-b\) is at most \(-W\lambda/d<0\).
Either score approaching \(b\) therefore bounds \(\gamma\) and gives convergence of both scores.
For any fixed nonzero integral \(P\), irreducibility and growing degree give eventual coprimality with \(Q\).
The resultant bound (11) includes both leading coefficients and allows reciprocal \(Q\) and direct evaluation at circle roots.
Upper semicontinuity of each logarithmic integral gives all lower tests at every joint cluster point of \((\omega_Q/n_Q,\gamma)\), and the score gives objective at least \(b\).
Uniqueness in v259 gives exactly the two limits used in v261, without any restriction on the rate of growth of \(n_Q\).

For existence I checked the two-circle argument of v229 and the retained Orloski–Sardari arXiv:2302.02872v2, pages 1–3.
In the notation of v229 the loss on a degree-\(p\) test after smoothing and radial displacement is at most \(p\epsilon\).
The outer mass contributes at least \(pt\log R=p(a\lambda/d+\epsilon)\), compensating both this loss and the original lower bound.
The resulting symmetric probability satisfies condition (3) on a symmetric compact union with transfinite diameter at least \(R>1\).
I accept Theorem 1.2 at statement and applicability depth only.
Definition 1.1 supplies distinct complete conjugate sets eventually in each prescribed neighborhood, so the two bands can lie strictly outside the circle and avoid all zeros of \(F\).
Bounded roots and distinctness force growing degrees by coefficient finiteness, and the two logarithms are continuous on those bands.
Taking the orbit limit first, then the radial displacement to zero before removing the smoothing, gives the denominator \(1+a/b\) with the auxiliary radius parameter \(b\) of v229.
Allowing that parameter to approach the band limit and then increasing the limit gives the exterior tail supremum.
Hence a diagonal sequence of monic exterior irreducibles exists.
This external realization enters the existence argument for positive remaining degree.
The limit calculation for any given optimizing sequence is independent of it.

Each fixed finite list is eventually avoided by \(Q_i\), permitting an increasing exhaustion avoiding the current \(Q_i\).
The chosen \(a_i\) absorb the rounding losses in both degree and total measure, and the degree error bounds the error in reflected mass.
The summability hypotheses control both omitted tails.
The factor \(1-\epsilon_i\) keeps the degree strictly below \(a_iW\) even if all the available degree is prescribed.
The moving power gives the limits \(w\tau\) and \(w\rho\) and changes no fixed limiting coordinate.
If \(w=0\) the construction uses only the finite products.
At a converging subsequence of maximizing points the kernel truncated below at \(-K\) is jointly continuous and uniformly continuous on the compact square.
Its integral bounds the upper limit from above, and decreasing the truncations to the kernel gives \(\Phi_t(z)\le b\).
The coefficient norm costs at most \(\log(1+a_i(d+W))/(2a_i)\) on the normalized logarithmic scale by orthogonality and Cauchy–Schwarz.
The infimum supplies the reverse bound, proving sufficiency.

### Simultaneous attainment, rank and comparison

At \(s>b\) the strict witnesses exist and increasing \(a\) to absorb any extra \(F\) reduces the degree ratio and cannot raise the nonnegative normalized log length.
Thus \(r_F(s)=0\), consistent with the omission in v254.
The infima increase as \(s\) decreases and are bounded by \(W/n_R\).
Eventual strict feasibility at each fixed \(s>b\) gives the claimed coordinatewise lower bound for every limiting vector.

For each finite list, taking powers to a common exponent preserves normalized multiplicities and strict degree and height bounds.
After dividing by the minimum power of \(R\), reduction in the field \(\mathbb Q[X]/(R)\) leaves at least one nonzero coefficient at its own distinct power of \(u\).
Primitivity identifies this order with integral multiplicity even for nonmonic \(R\).
The field has characteristic zero, so at most \(l-1\) integer choices fail per factor and \((l-1)|S_i|+1\) choices suffice, including \(l=1\).
A surviving sum is nonzero and realizes every selected minimum simultaneously.
Its degree stays below \(akW\), and the stated sum of coefficient weights is independent of \(k\) for the fixed list.
The logarithm of that sum divided by \(ak\) can be made smaller than \(s_i-h_i\) before selecting the surviving integer.
Thus each fixed coordinate is eventually squeezed between \(r_R(s_i)\) and \(r_R(s_i)+\epsilon_i\) along one sequence whose prices approach \(b\).

Theorem 1 gives summability and feasibility of this vector.
Monotone convergence in the weighted degree sum and v254 (3) identify \(w_*\) with the right limit of the normalized strict rank, allowing a jump at \(b\).
Every increase of a coordinate consumes positive degree, so \(w_*\) is maximal.
When \(w_*=0\), all coordinate cluster points equal \(r^*\), and diagonal extraction on every subsequence gives convergence without extraction.

For (4) the lower tests for \(\rho'\) again ensure integrability of the series, and \(E(\rho')\le2\tau'\) justifies the mixed integral.
Integrating the feasible bound \(\Phi_t\le b\) leaves the coefficient of \(w\) equal to
\[
  \tau'+\tau-\langle\rho',\rho\rangle_E
  =\tau'-E(\rho')/2+E(\rho'-\rho)/2 .
\]
Both the test slack and the squared difference are nonnegative, including at zero charge.
Feasibility is essential to the quantifier in (4).
For example, the summability conditions alone allow \(t_F=W/d\) and all other coordinates zero, which would give a strictly positive right side at the optimizing test with zero left side.
At \(W'>0\) the new optimizing test has zero energy slack, and substitution of \(I_{\rho_{W'}}(F)=b(W')+W'\tau_{W'}\) gives (5) with the stated sign for either ordering of the allowances.

### Scope and source evidence

For the final paragraph I checked the hypothesis \(k_D>0\) of v260 with the same \(D=d+W\).
The singleton variation in v257 allows time zero and \(1/D\), and the arc estimate gives gain at least \(\log16\) per covering arc against the single penalty \(1/2\).
A positive limiting average of the minimum Poisson densities would give \(\rho_W\ge v\sigma\) for some \(v>0\), contradicting the loss \(vk_D/(64\pi D)\) at the optimizer.
Thus above each fixed radius \(\exp(L)\), \(L>0\), the fraction tends to zero while the monic logarithmic sum per root tends to \(\tau_W>0\).
Repetition in the moving power preserves that fraction among its roots and gives contribution \(w\tau_W\) per copy.
This is an existence conclusion for fixed \(F,W\), with no assertion about every realizing factor or uniform cost on varying records.

I found the source evidence adequate for these uses.
I checked the cited conventions and the local extensions without re-auditing external proofs.
The height normalization issue in Den09 does not affect the total logarithm used here.
I matched the mathematical prefixes of v229, v254, v255, v259 and v260 through lines 354, 432, 400, 363 and 352 to the respective SHA-256 digests in R2046, R2076, R2077, R2081 and R2083.
The v259 decision supplies the subsequent attribution for its locally proved monic estimate.
The [v260 decision](../../claims/Yin_C_G0147_v260.md#decision-optimal-orbits-and-large-roots) became available during the review and selects R2083 on the unchanged proof.
This finding covers the fixed key step only and makes no adoption or completion decision.
Neither alternative for total logarithmic Mahler measure over all nonzero integer polynomials follows from the fixed-input result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted question and separate key-step and complete-chain review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about factors forced into short multiples. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives, total logarithm, unrestricted degrees, coefficients and leading term. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v261.md#origin) | Opening claims, fixed-factor question and role of the dual supremum. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v261.md#statement) | All definitions, tests in (1), countable sums in (2), equivalence, every limit in (3), contact and the choice of a moving factor. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v261.md#least) | Strict infima, least vector, maximal remainder, uniqueness at zero remainder, right rank limit and the domains and signs of (4)–(5). |
| [Finding](#finding) | [Separation of factors](../../claims/Yin_C_G0147_v261.md#proof) | Content and degree in (6), compactness, positivity, exceptional sets in (8) and the ordered limits giving (7). |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G0147_v261.md#polarization) | Poisson passage to (9), mixed integrability, equality in (10), both mass cases and identification of all limits. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v261.md#realization) | Choice and existence of irreducibles, strict degree, rounding, convergence of both sums, moving maxima and length comparison. |
| [Finding](#finding) | [Simultaneous minima](../../claims/Yin_C_G0147_v261.md#simultaneous) | Common powers, field reductions, integer avoidance count, strict height, diagonal limits, rank and uniqueness. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v261.md#stability) | Integration for feasible vectors, all test pairs, nonnegativity and substitution at every positive allowance. |
| [Finding](#finding) | [Tower scope](../../claims/Yin_C_G0147_v261.md#scope) | Monic realization under the near-circle hypothesis, zero remainder and absence of uniformity in varying inputs. |
| [Finding](#finding) | [v260 charge](../../claims/Yin_C_G0147_v260.md#statement) | Strict inequality and positive charge in (1) at precisely the same fixed input. |
| [Finding](#finding) | [v260 positivity proof](../../claims/Yin_C_G0147_v260.md#proof) | Low-measure tail, Fourier convergence, fixed factors including the monomial, and exclusion of zero charge. |
| [Finding](#finding) | [v260 price](../../claims/Yin_C_G0147_v260.md#price) | The crossing at \(\lambda=db(W)/(d+W)\) giving the required maximum price. |
| [Finding](#finding) | [v260 resultant limits](../../claims/Yin_C_G0147_v260.md#resultants) | Primitive positive-leading irreducibles, either score at growing degree, monic exterior existence and the first line of (3). |
| [Finding](#finding) | [v260 limit argument](../../claims/Yin_C_G0147_v260.md#limit) | Bounds (11)–(12), eventual coprimality, charge compactness, test inequalities and identification of the limiting probability. |
| [Finding](#finding) | [v260 root window](../../claims/Yin_C_G0147_v260.md#escape) | Hypothesis \(k_D>0\), vanishing proportion and monic logarithmic sum in (6)–(7) for every fixed positive cutoff. |
| [Finding](#finding) | [v260 radial proof](../../claims/Yin_C_G0147_v260.md#radial) | Loss in (13), minimum densities, limits of proportions and removal of the bounded radial contribution. |
| [Finding](#finding) | [v260 assessment](../../claims/Yin_C_G0147_v260.md#decision-optimal-orbits-and-large-roots) | Selection of R2083 and limit on the use of orbit realization. |
| [Finding](#finding) | [v259 optimum](../../claims/Yin_C_G0147_v259.md#statement) | Same strict allowance, all polynomial tests, attainment, uniqueness and equality of energy with twice the charge in (2)–(3). |
| [Finding](#finding) | [v259 count tests](../../claims/Yin_C_G0147_v259.md#proof) | Maximal difference, strong convergence and normalization in (9)–(11) used for equality. |
| [Finding](#finding) | [v259 discriminant](../../claims/Yin_C_G0147_v259.md#product) | Estimate (12) for a single primitive irreducible, damping at \(1/n\), and product estimates (13)–(14) in the equality argument. |
| [Finding](#finding) | [v259 small values](../../claims/Yin_C_G0147_v259.md#small) | Monic determinant estimate used in the vanishing-rank case. |
| [Finding](#finding) | [v259 degree growth](../../claims/Yin_C_G0147_v259.md#oscillation) | Logarithmic lower bound (7) for the squarefree product when the rank tends to zero. |
| [Finding](#finding) | [v259 equality](../../claims/Yin_C_G0147_v259.md#equality) | Both rank cases, fixed smoothing limit and the pairing forcing zero difference and uniqueness. |
| [Finding](#finding) | [v259 assessment](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) | Selection of R2081 and the later attribution for the locally proved (16). |
| [Finding](#finding) | [v255 tests](../../claims/Yin_C_G0147_v255.md#statement) | Conjugation symmetry, probability mass and charge conventions. |
| [Finding](#finding) | [v255 threshold](../../claims/Yin_C_G0147_v255.md#threshold) | Maximum at fixed allowance and uniqueness at maximal energy difference. |
| [Finding](#finding) | [v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Pair identity (6), finite-energy polarization, the general charge bound and zero charge. |
| [Finding](#finding) | [v255 reflection](../../claims/Yin_C_G0147_v255.md#density) | Pointwise formula for all root types and interior Poisson averaging of the boundary logarithm. |
| [Finding](#finding) | [v255 endpoint](../../claims/Yin_C_G0147_v255.md#limit) | Identification of the maximum difference in the two rank regimes used in v259. |
| [Finding](#finding) | [v255 assessment](../../claims/Yin_C_G0147_v255.md#decision-degree-charge-and-energy) | Selection of R2077 for the reflected potential and energy arguments. |
| [Finding](#finding) | [v254 definitions](../../claims/Yin_C_G0147_v254.md#statement) | Strict lattice convention, infima in (1), finite support at fixed height and omission of \(F\). |
| [Finding](#finding) | [v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Strict dimension per copy in (3) above \(b\) and its distinction from the value at \(b\). |
| [Finding](#finding) | [v254 dimension proof](../../claims/Yin_C_G0147_v254.md#proof) | Common divisor, product span, shifts and strict margins for the rank formula. |
| [Finding](#finding) | [v254 assessment](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Selection of R2076 for the strict rank. |
| [Finding](#finding) | [v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | Degree-tail equality in (2) and the normalization of (3). |
| [Finding](#finding) | [v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Admissibility and attainment for the mass split used in the two-circle construction. |
| [Finding](#finding) | [v229 comparison](../../claims/Yin_C_G0147_v229.md#upper) | Reflected distance with both leading coefficients and the unrestricted tail upper bound. |
| [Finding](#finding) | [v229 realization](../../claims/Yin_C_G0147_v229.md#source) | Two radii, all integer tests, diameter, complete orbits, degree growth, continuous logarithms and ordered limits. |
| [Finding](#finding) | [v229 assessment](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selection of R2046 and the statement-level source scope. |
| [Finding](#finding) | [v225 boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | Radial series and convergence in arclength for the singular logarithm. |
| [Finding](#finding) | [v225 direct energy](../../claims/Yin_C_G0147_v225.md#direct-energy) | Weighted determinant and real rows used with the rescaled lower test in v255. |
| [Finding](#finding) | [v225 expansion](../../claims/Yin_C_G0147_v225.md#smoothing) | Reflected logarithms in (17) and Fourier multipliers for Poisson smoothing. |
| [Finding](#finding) | [v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Ordered distances and integral discriminant including the nonmonic case in (21). |
| [Finding](#finding) | [v226 Poisson formula](../../claims/Yin_C_G0147_v226.md#proof) | Interior reproduction and boundary data via radial convergence in the reflected identity. |
| [Finding](#finding) | [v257 local variation](../../claims/Yin_C_G0147_v257.md#statement) | Singleton list, weight one and the supremum including zero in (2). |
| [Finding](#finding) | [v257 fixed budget](../../claims/Yin_C_G0147_v257.md#fixed-width) | Inequality (6) with \(M=d+W\) in the radial application. |
| [Finding](#finding) | [v257 proof](../../claims/Yin_C_G0147_v257.md#proof) | Nonnegative contribution per root and measurable choice of time. |
| [Finding](#finding) | [v257 conversion](../../claims/Yin_C_G0147_v257.md#fixed-proof) | Transfer to a fixed strict degree allowance by division by the circle mass. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded v1 Section 1 convention, natural logarithm, leading coefficient, all roots and logarithms at zeros. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the normalized-height statement on page 1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded electronic Part I, Section 1.2, centered (1.2) with integrable circle zeros after removing monomials. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk kernel, total mass and continuous harmonic reproduction, with the boundary logarithm limit checked locally. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant normalization in Section 9 for degrees at least two, with integrality established locally. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 resultant product convention including leading coefficients and multiplicities. |
| [Finding](#finding) | [OS23 record](../literature/OS23/readme.md#realization) | Identification of v2 and the scope of the complex orbit realization theorem. |
| [Finding](#finding) | [OS23 diameter](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Definition and circle value for the outer radius lower bound. |
| [Finding](#finding) | [OS23 definition](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 on weak limits of distinct complete orbits with eventual containment in each fixed neighborhood. |
| [Finding](#finding) | [OS23 theorem](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 on the symmetric compact union, checked at statement and applicability depth only. |
| [Finding](#finding) | [R2083](Yin_R_G2083_v1.md#finding) | Independent v260 coverage of positivity, the score limits, exterior existence and the radial conclusion. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent v259 coverage of equality, uniqueness and the discriminant estimate with the original attribution limit. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent v255 coverage of the test domain, energy inequality, pair identity, boundary representation and threshold. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent v254 coverage of the strict lattice, multiplicity infima and dimension formula. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of both degree tails and the two-circle construction at the recorded source depth. |
