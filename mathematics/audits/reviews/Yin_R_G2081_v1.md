---
author: Yin
---

# Independent review of equality in the energy bound at the first minimum in C147 v259

## Finding

At 2026-12-20T20:44 UTC I found Theorems 1 and 2, the auxiliary estimates and the conditional record inequality of [C147 v259](../../claims/Yin_C_G0147_v259.md#statement) mathematically supported at their stated scope.
I found no proof gap or unresolved mathematical premise.
One bibliographic question about (16) remains below.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context with no role in proof development or repair.
I received the fixed input and Task requirements without proposer discussion or defenses.
I checked the entire 363-line working file before any decision append, with SHA-256 `80E8620878B8058C45C9AE28974BE49C5295E49962CA8B6BB16D27C106AB4E12`.
I formed my initial findings from the candidate and the necessary mathematical arguments before consulting earlier assessments and review conclusions.
I then compared the source records, decisions, independent findings and their exact bindings with the uses below.

### The two extrema and convergence in (11)

For \(x=1+W/d\) the condition \(\deg H<\lceil aW\rceil\) is exactly \(\deg H<aW\), also for integral \(aW\).
The circle mean retains the leading coefficient and all multiplicities, permits removal of powers of \(X\) and includes integrable circle zeros.
Thus \(0<m(F)\le b(W)\le\log\ell(F)\), using the nonnegative measure of any nonzero integral cofactor and the choice \(a=1,H=1\).
A single strict witness at \(s>b\) bounds the support of \(r(s)\) and bounds its weighted degree strictly below \(W\).

I checked the use of v254 through (4).
At a common exponent the separate approximations to the infima give a primitive greatest common divisor whose degree divided by that exponent is arbitrarily close to \(\sum_R n_Rr_R(s)\).
Products and shifts of the quotients span the remaining degrees, by reduction modulo a member of maximum degree or by shifts alone in degree zero.
The strict margins absorb the bounded residual exponent.
Products also give convex nonincreasing multiplicities on each compact subinterval with common finite support, so \(w\) is positive, nondecreasing and concave.
The volume errors in the occupied spans are \(O(a\log(2a))\), negligible in the logarithmic count divided by \(a^2\).
Integration of the strict ranks yields the closed count including zero, and continuity of that integral removes any effect of ties on this scale.
The prescribed covolume uses mass \(w_t\) and half the logarithmic pair integral, with the factorial in the Gram integral negligible on the same scale.
At \(t=r(s)\) the lattice with floored powers contains every strict witness and its rank excess is \(o(a)\), giving the asserted maximum of \(w_t s-V(t)\).

I checked v255 with the same finite supports, positive mass and probability arclength.
The pair identity counts positive frequencies once and holds for every finite positive measure, including those without conjugation symmetry.
The bound \(E(\rho)\le2\tau\) uses symmetry for the real determinant in v225 and the lower test even on multiples of \(F\).
For the integral polynomials \(A_N\) constructed there, \(-\tau\le I_\rho(A_N)/N\) and the upper limit of these quotients is at most \(-E(\rho)/2\).
Poisson convolution costs at most \(-\tfrac12\log r\) per root at radius \(0<r<1\), so lower semicontinuity extends the bound to all test pairs.

The equilibrium measure has mass \(w\), and the generating mass of its potential including the prescribed roots is \(w+d+\sum_R n_Rt_R=D\).
The contact argument gives equality on the support, excludes the active circle zeros and bounds the measure by \(D\sigma\) before division by \(w\).
At a positive coordinate, variation gives \(I_{\mu_s}(R)=-n_R(s-c_s)\).
Dividing by \(w\) and summing once per active factor gives \(-N\tau_s^c\), including zero for the empty product.
The identity \(C=w(s-c_s)-E(\mu_s)/2\) and the variation at all coordinates give the test pair and both equalities in (9).
The threshold comparison of v255 gives uniqueness on the face \(H_W=b\) at maximum \(q=\tau-E(\rho)/2\) and \(q_*=1/(2K)\) without assuming \(K=\infty\).

Near \(b\), \(C/w\le s-b\) gives \(H_W\to b\), so \(W>0\) bounds the charges.
Upper semicontinuity by lower truncation passes every lower test and forces \(H_W=b\) at each cluster point.
Energy lower semicontinuity gives \(q\ge q_*\) there, hence equality and the same limiting pair for all subsequences.
The charges and \(C/w^2\) then give convergence of energies.
The vectors of moments weighted by \(1/\sqrt k\) converge weakly in \(\ell^2\) by boundedness and coordinate convergence, and convergence of norms gives (11).

### The squarefree product and the strict cutoffs

Distinct primitive irreducibles with the chosen signs have disjoint simple root lists.
In v225 (21) the diagonal contributes at most \(N\log(1/(1-e^{-2u}))\), and each ordered off-diagonal pair costs \(u\) from the square root of the damping factor.
The reflected distance denominators and the factor \(|\operatorname{lc} A|^{2N-2}\) in the discriminant give exactly \(2(N-1)h\).
With shifts as columns, the highest coefficient row of the Sylvester matrix for \(A,A'\) is divisible by \(\operatorname{lc} A\), so the nonzero discriminant is integral even for nonmonic products.
Degree one gives discriminant one.
These checks justify (12) for the full product, including pairs from different factors.

Each reflected root logarithm has mean zero before and after smoothing.
The identity \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) for \(|z|\le1\) bounds the negative change by \(u/2\) at \(r=e^{-u}\).
The positive and negative parts have equal integrals, so either sign of the integrated error costs at most \(NDu/(2w)=1/2\).
Absolute convergence after smoothing gives \(h-N\langle\rho_s^c,\eta_s\rangle_E\) as the smoothed integral, proving the sign in (13).
Since \(0<w\le W<D\), the choice \(u=w/(ND)\) gives \(0<u<1\), \(1-e^{-2u}\ge u/2\) and \((N-1)u<1\).
Division of (12) by \(N^2\), followed by Cauchy–Schwarz in (13) and \(\tau_s^c\ge0\), gives both bounds in (14).

In the expansion of \(NE(\rho_s^c-\eta_s)\), the cross term is at most \(-2h-2N\tau_s^c+1\).
Adding (12) divided by \(N\) to the other terms leaves the loss \(1+(N-1)u<2\) and the remainder \(-(2h+\log|\operatorname{disc} A|)/N\).
This gives (15) with its strict constant.
Integrating the rank chord from \(b+\delta\) to \(s\) and sending \(\delta\downarrow0\) gives \(2C\ge(s-b)w\) even if \(w(b+)>0\).
For \(s\ge b+\varepsilon\) both \(y=N\varepsilon/w\) and \(2h/N\) are strictly below \(B+\log y\), where \(B=\log(2\mathrm e^2D/\varepsilon)\).
Since \(\log y\le y/2\), first \(y<2B\) and then \(B+\log y<2B\).
This gives (6) with \(w\) itself and excludes \(N>0\) in this range if \(B\le0\).

### Small values and the lower bound on degree

Finite energy excludes atoms and makes the pair logarithm absolutely integrable since its positive part is bounded.
In (16) the degrees \(kl+i\) run once through \(0,\ldots,lm-1\), and monicity gives a triangular change with determinant one.
The square Vandermonde identity follows from its linear factors, total degree and coefficient of \(\prod_i z_i^{i-1}\).
The expected log modulus is \(-\binom{lm}{2}E(\lambda)\) by independence, whereas each permutation term has modulus at most \(\exp(-Hl m(m-1)/2)\).
After division by \(\binom{lm}{2}\), the log factorial vanishes in the limit and the coefficient of \(H\) tends to \(1/l\).
This holds for each fixed positive \(l\) and for complex monic polynomials.

Under \(w\to0\), failure of the eventual positive lower bound in (7) permits a sequence with \(N/L\to0\).
For \(N>0\), absorbing the term of order \(\sqrt{Nh}\) in (14) costs at most \(h/2+O_{F,W}(N)\).
Here \(\log(2ND)=O_{F,W}(\log L)\) eventually, so \(h=o(L)\), also true when \(A=1\).
The product of the linear-factor lengths with the leading coefficient gives \(\log\ell(T)\le l\log2+m(F)+h=o(L)\), with \(l=d+N=o(L)\).

A nonreciprocal irreducible can be avoided individually by reversal and powering with subexponential length overhead, including \(X\).
Thus every active factor is reciprocal up to sign.
For each such factor \(R\), \(zR'/R\) plus its conjugate on the circle equals \(n_R\) off the zeros.
The real part subtracted from the weighted sum is \(p/2\), giving exactly the sign and real value in (17).
Clearing the denominators uses just one copy per factor and leaves leading coefficient \(p\,\operatorname{lc}(T)/2\ge1\) because \(p\ge d\ge2\).

The uniform bound on \(E(\rho)\), the pair identity and \(U_\rho\le\log2\) give the asserted \(L^1(\rho)\) bound.
By (10) and Markov's inequality, one fixed \(C_0>1\) suffices for mass at least \(3/4\) in (18).
The leading coefficients of \(iS\pm\sqrt w\,T\) are nonzero, and cutting also at the zeros of \(T\) leaves at most \(3l+1\) intervals in an angular parametrization.
Endpoints are null.
On each interval with absolute derivative above \(\sqrt w\) the derivative has constant sign, so two points of (18) there differ in angle by at most \(2C_0\sqrt w\).
The nonnegative kernel \(\log(2/|z-y|)\) therefore gives
\[
  \left(\sum_i p_i\right)^2
     \le \frac{(3l+1)(E(\rho)+\log2)}{L/2-\log C_0}=o(1)
\]
for large \(L\).
The remaining mass is at least \(1/2\), and restriction and normalization multiply the integral of the nonnegative kernel by at most four.
On this restriction the monic normalization of \(S\) has modulus at most \(\exp(-L/2+o(L))\le\exp(-L/3)\).
Applying (16) separately at each index forces \(E(\lambda)\ge L/(3l)\to\infty\), contradicting the uniform bound and proving (7).

### Limiting energy and the derivative

If \(w(b+)>0\), (9) gives \(K=\infty\) and \(q_*=0\) directly.
Otherwise (7) gives \(N\to\infty\) and \(L=O_{F,W}(N)\).
In (14) the bound on \(h/N\) is then of order \(1+\sqrt{h/N}\), which bounds both \(h/N\) and \(E(\eta_s)\).
The unsmoothed probabilities \(\omega_A/N\) have the same weak subsequential limits as \(\eta_s\) since \(u\to0\) and each fixed moment changes by a factor tending to one.
No finite energy of the unsmoothed measures is required.

For fixed \(v>0\), division of (12) at \(v\) by \(N^2\) makes the diagonal vanish in the limit and bounds every finite damped energy sum of \(\eta\) by \(2m_0+v\).
Removing this damping at fixed cutoff before increasing the cutoff proves \(E(\eta)\le2m_0\), even though \(L/N\) need not tend to zero.
The bounded vectors for the varying \(u\) converge weakly along the subsequence, so (11) gives convergence of the pairing in (13) after division by \(N\).
The error is at most \(1/(2N)\).
Consequently
\[
  0\le q_*=\tau_*-E(\rho_*)/2
       = E(\eta)/2-m_0-E(\rho_*-\eta)/2\le0 .
\]
Equality of the Fourier vectors and equal masses force \(\eta=\rho_*\), and then \(m_0=\tau_*\).
Compactness gives (8) along the full limit in the vanishing-rank case.

In both cases \(q_*=0\) forces \(K=\infty\) and every maximizing pair has \(q=0\).
The uniqueness at maximum \(q\) in v255 now applies to all maximizers of \(H_W\).
This proves (2)–(3), and (9) and the chord bound give all three limits in (5).
For arbitrary maximizing sequences the new equality squeezes the energies between the lower semicontinuity bound and the limiting upper bound \(2\tau_W\).
The same Hilbert space argument gives strong convergence.

The test domain is independent of \(W\), so its affine objectives have a finite convex supremum continuous on the open interval.
At \(W'\to W>0\), the bound \(W'\tau_{W'}\le\log\ell(F)-b(W')\) gives locally bounded charges.
The value at \(W\) of each optimizer at \(W'\) is \(b(W')+(W'-W)\tau_{W'}\to b(W)\), giving continuity in both stated coordinates.
The two tests of the secant slope bound it between the negative charges at the ordered endpoints, giving (4) from both sides with continuous derivative.

### Conditional application and source limits

Along a hypothetical shrinking sequence of strict records, each sufficiently late minimizer is a monic reciprocal irreducible polynomial of a nontorsion unit.
A degree drop under a positive power would make the relative norm to the smaller field a unit of lower degree with positive total log measure at most the record value, since extensions of each embedding give the same modulus.
This contradicts strict decrease.
Thus the first crossing \(1\le 2^j m(P_0)<2\) gives the powered minimum \(F=P_j\) with all degrees preserved.
I checked the depth estimate and the two multiplicity sums in v252 for the prime two.
The initial depth bound and iteration give \(E_2(F)\ge j+1\), and the preimage and forward sums after cancellation give the valuation bound with at least \(a^2dE_2(F)\), allowing extra copies of \(F\).
The coprime rows have positive degree sum at most \(3\deg G\), and cancellation subtracts the nonnegative log measure of the integral gcd from the boundary mean.
The integrated resultant estimate therefore gives
\[
  (j+1)\log 2\le 3\,\frac{\deg G}{ad}\,\frac{\log\ell(G)}a .
\]
The degree ratio \(\deg G/(ad)\) is strictly below \(1+W/d\) and the height is positive, so taking the infimum gives exactly the weak bound in the final paragraph.
The equality of energy leaves all tests (1) in force and supplies no uniform estimate along these records.
This is a fixed key-step review with no Claim assessment or Task completion decision.
Neither alternative over all nonzero integer polynomials follows here.

I used the recorded source inspections at the indicated depths and checked their applicability without re-auditing external proofs.
The mathematical texts of C147 v225, v226, v229, v246, v252, v254, v255, v256 and C933 v35 through lines 605, 436, 354, 366, 521, 432, 400, 361 and 438 respectively match the corresponding review digests.
The v254 decision records the Andréief attribution raised in R2076.
The current C917 v80 decision records attribution edits after R1613, whose digest I could not reproduce from a prefix of the current file.
I checked the current square determinant directly and used R1613 only for its recorded comparison with Krattenthaler (2.1).
I did not verify the Haj26 abstract or assess novelty, and no assertion from it or from arithmetic intersection theory enters the proof.

The attribution question for (16) concerns the classical inequality \(\operatorname{cap}(K)^l\le\|P\|_K\) for monic \(P\) of degree \(l\) on a compact set \(K\).
On \(K=\operatorname{supp}\lambda\), continuity gives \(\|P\|_K\le e^{-H}\), and the convention \(-\log\operatorname{cap}(K)=\inf_{\nu}E(\nu)\) over probabilities on \(K\) gives the same direction as (16).
I found no checked passage identifying that bound in the permitted fixed inputs.
Verification of a source and its normalization for that attribution remains with the responsible agent.
The determinant proof establishes (16) locally without an external capacity theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | The unrestricted gap, its negation and separate key-step and completion review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the forced-factor question under the same contract. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithms on all nonzero integer polynomials and the uniformity required for either resolution. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v259.md#origin) | Opening claims, finite-slope question, method and absence of reliance on the abstract lead. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v259.md#statement) | All hypotheses, energy topology, strict infimum, (1)–(4), maximizing sequences and continuity on \(W>0\). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v259.md#rank) | All multiplicities, rank and count conventions, empty product, strict bounds and conditional versus unconditional limits in (5)–(8). |
| [Finding](#finding) | [Count tests](../../claims/Yin_C_G0147_v259.md#proof) | Admissibility, active equalities, support, contact, compactness and strong convergence in (9)–(11). |
| [Finding](#finding) | [Squarefree product](../../claims/Yin_C_G0147_v259.md#product) | Entire product in (12)–(15), smoothing signs, nonmonic and linear cases, polarization, chord and strict constants in (6). |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0147_v259.md#small) | All monic inputs in (16), triangular change, integrability, factorial and order of limits. |
| [Finding](#finding) | [Degree growth](../../claims/Yin_C_G0147_v259.md#oscillation) | Negation of (7), length, reversal, sign and leading term in (17), mass in (18), all arcs, restriction and contradiction. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0147_v259.md#equality) | Both rank limits, separate smoothing scales, subsequences, pairing, equality cases, identification, (2)–(3), (5) and (8). |
| [Finding](#finding) | [Continuity](../../claims/Yin_C_G0147_v259.md#continuity) | Arbitrary maximizing sequences, moving positive budgets, secant bounds and continuous derivative in (4). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v259.md#scope) | First dyadic crossing, product bound, infimum, all arithmetic tests and lack of an unrestricted conclusion. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Identical strict lattice, integer ceiling, infimum, support and rank. |
| [Finding](#finding) | [C147 v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Mass and pair conventions in (2), strict rank limit, positivity, monotonicity and concavity in (3). |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#count) | Closed count including zero, integral and maximum at the actual multiplicities in (4). |
| [Finding](#finding) | [C147 v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Common divisors, separate witnesses, shifts, bounded remainder and convexity on the open range. |
| [Finding](#finding) | [C147 v254 lattice](../../claims/Yin_C_G0147_v254.md#lattice) | Volume and successive minima estimates in each occupied span and integration of strict ranks. |
| [Finding](#finding) | [C147 v254 determinant](../../claims/Yin_C_G0147_v254.md#vandermonde) | Prescribed covolume through (8), Gram normalization, truncation, smoothing and sampling. |
| [Finding](#finding) | [C147 v254 maximum](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, rank deficit and strict versus closed comparison giving the variation domain. |
| [Finding](#finding) | [C147 v254 selection](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Selection of R2076 and subsequent attribution of the Gram integral. |
| [Finding](#finding) | [C147 v255 test pairs](../../claims/Yin_C_G0147_v255.md#statement) | Identical polynomial tests and the count optimizer in (2)–(3). |
| [Finding](#finding) | [C147 v255 threshold](../../claims/Yin_C_G0147_v255.md#threshold) | Both maxima in (4) and uniqueness at maximum difference, including \(K=\infty\). |
| [Finding](#finding) | [C147 v255 tests](../../claims/Yin_C_G0147_v255.md#two-sided) | Density, active equalities and circle exclusions only. |
| [Finding](#finding) | [C147 v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Pair identity (6), lower semicontinuity, strict convexity, charge bound and upper bound on the objective. |
| [Finding](#finding) | [C147 v255 equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Positive mass, uniqueness, contact mean and measure variations in (7)–(8). |
| [Finding](#finding) | [C147 v255 density](../../claims/Yin_C_G0147_v255.md#density) | Poisson representation, contact on the entire support, sharp density and exclusion of active circle roots. |
| [Finding](#finding) | [C147 v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Changing mass, derivative signs, all lower tests including the designated factor and normalized equalities. |
| [Finding](#finding) | [C147 v255 minimum](../../claims/Yin_C_G0147_v255.md#minimum) | Comparison (14) with all positive differences and uniqueness for the logarithmic count. |
| [Finding](#finding) | [C147 v255 limit](../../claims/Yin_C_G0147_v255.md#limit) | Rank quotient, both regimes in (15), compactness and maximization of the energy difference. |
| [Finding](#finding) | [C147 v256 setup](../../claims/Yin_C_G0147_v256.md#statement) | Common budget, degree, measure and energy conventions. |
| [Finding](#finding) | [C147 v256 cutoff](../../claims/Yin_C_G0147_v256.md#cutoff) | Individual strict bounds in (4) for comparison with the full product. |
| [Finding](#finding) | [C147 v256 deficit](../../claims/Yin_C_G0147_v256.md#deficit) | Single irreducible and smoothed distribution in (7) only. |
| [Finding](#finding) | [C147 v256 energy](../../claims/Yin_C_G0147_v256.md#energy) | Reflected root error and polarization with retained discriminant, rechecked for the squarefree product. |
| [Finding](#finding) | [C147 v256 list](../../claims/Yin_C_G0147_v256.md#list) | Single-factor rank chord and logarithmic cutoff argument only. |
| [Finding](#finding) | [C147 v225 kernel](../../claims/Yin_C_G0147_v225.md#energy) | Radial convergence in arclength and bounded-density potential in (14). |
| [Finding](#finding) | [C147 v225 direct bound](../../claims/Yin_C_G0147_v225.md#direct-energy) | Weighted Vandermonde estimate (15), real rows and integral polynomial for v255. |
| [Finding](#finding) | [C147 v225 reflection](../../claims/Yin_C_G0147_v225.md#smoothing) | Expansion (17) for all root types and Fourier coefficients of Poisson probabilities. |
| [Finding](#finding) | [C147 v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Ordered distances in (21), leading coefficient, integrality and degree one, with distinct roots sufficient. |
| [Finding](#finding) | [C147 v246 definitions](../../claims/Yin_C_G0147_v246.md#statement) | Strict prices and individual nonreciprocal exclusion. |
| [Finding](#finding) | [C147 v246 reversal](../../claims/Yin_C_G0147_v246.md#proof) | One factor at a time, including the monomial, with vanishing normalized overhead. |
| [Finding](#finding) | [C147 v246 span](../../claims/Yin_C_G0147_v246.md#spanning) | Product span (8) in the strict rank argument only. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Current polynomial proof of the square Vandermonde identity on exponents starting at zero. |
| [Finding](#finding) | [C917 v80 selection](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Recorded attribution changes after R1613 and limit on digest comparison. |
| [Finding](#finding) | [C147 v252 bounds](../../claims/Yin_C_G0147_v252.md#statement) | Unit and power-degree assumptions, arbitrary integral cofactors and (1)–(2) at two. |
| [Finding](#finding) | [C147 v252 depths](../../claims/Yin_C_G0147_v252.md#proof) | Frobenius, initial depths, iteration and lower bound by the number of levels. |
| [Finding](#finding) | [C147 v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | Two multiplicity sums, integral cancellation and passage to the price product with coefficient three. |
| [Finding](#finding) | [C147 v226 Poisson integral](../../claims/Yin_C_G0147_v226.md#proof) | Single-root reproduction at interior points with the radial argument for boundary data. |
| [Finding](#finding) | [C147 v226 entry](../../claims/Yin_C_G0147_v226.md#records) | First dyadic crossing and power stability only. |
| [Finding](#finding) | [C147 v229 smoothing](../../claims/Yin_C_G0147_v229.md#source) | Initial reflected logarithm comparison at mass one without orbit realization. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | Identification of the original record and powered polynomial only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), eventual unit and reciprocity, relative norm and degree preservation. |
| [Finding](#finding) | [C345 v366 bound](../../claims/Yin_C_G0345_v366.md#statement) | Integrated resultant inequality (1) for coprime complex rows with positive degree sum. |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Exterior roots and analytic normalization of the two rows. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated columns, determinant scaling and limit giving the exact degree coefficient. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithm with multiplicities and leading coefficient, excluding normalized height. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic Part I, Section 1.2, centered (1.2) after removing powers of the variable, including integrable boundary zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention in degree at least two only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk probability and reproduction for continuous data, with singular boundary limits supplied locally. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Recorded Theorem 1.3 at statement depth for the one-norm body in its actual span. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Recorded v1 (1.7) attribution for the Gram integral in v254, proved there by expansion. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 strict multiplicative threshold for eventual reciprocity of the record unit. |
| [Finding](#finding) | [Bui15 U001](../literature/Bui15/Yin_U001.md#bui15-u001) | Recorded unramified representatives at two of odd order for nonzero residues. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09ED for lifting Frobenius in a finite Galois number field even at ramified primes. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 resultant product convention with leading coefficients and multiplicities. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor attribution on survey page 2 only, with the positive case proved in C345 v366. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent v254 coverage through the count maximum, including its original attribution question. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent v255 coverage of the count, tests, equilibrium, variation and endpoint, including its direct determinant check. |
| [Finding](#finding) | [R2078](Yin_R_G2078_v1.md#finding) | Independent v256 coverage of the single-factor energy estimate and strict cutoffs. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the direct weighted determinant, radial limit, reflection and (21). |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent v246 coverage of individual reversal and the product span. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent v252 coverage of local depths, preimages, cancellation and the integrated bound. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 coverage of Poisson reproduction and the first dyadic entry. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of the initial smoothing comparison and record hypotheses. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent C933 v35 coverage of strict records and descent by the relative norm. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Recorded attribution of the square determinant to Kra99, Section 2.1, (2.1) only, subject to the digest limitation above. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent C345 v366 coverage of the positive factor and Sylvester columns through (1). |
