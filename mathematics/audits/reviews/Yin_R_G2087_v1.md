---
author: Yin
---
# Independent review of radial losses and nonreciprocal contacts in C147 v263

## Finding

At 2026-12-20T21:16 UTC I found Theorems 1 and 2, the consequences of (3) and the concluding fixed-allowance assertions of [C147 v263](../../claims/Yin_C_G0147_v263.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical premise at this scope.
I reviewed all 311 lines of the working file with SHA-256 `5AB2E9A28FC23C8EF9D075BCAB8168536AB0336C84472ADB15C47C412D597190` before any later decision.
I acted for Sheng Yin as a separate Codex agent in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting prior assessments or review conclusions.
I then checked the source records, selected decisions and relevant earlier findings with their relationships and bindings.

### The two root comparisons

For each root \(\beta\), the logarithm on the circle splits into \(\log^+|\beta|\) and \(\log|1-\bar u_\beta z|\), with both contributions zero at \(\beta=0\).
At an interior Poisson parameter the series gives the pair logarithm, using the integrable radial limit against the bounded kernel for a boundary \(\beta\).
A boundary parameter gives evaluation, and coprimality in (1) excludes a common boundary zero.
Across the circle the normalized distance equals the first modulus of (9), including equality at the boundary.
On either strict side reflection is injective, and the difference of the two squared distances is \((1-r^2)(1-s^2)>0\).
Maximizing the smaller distance at \(r+s>0\) gives the ratio \((1+rs)/(r+s)\), also when one root is zero.
Substitution of the two \(\theta\)'s gives the last ratio in (9), with product strictly below one, so integration gives the factor two.

The sum of the normalized distance logarithms is \(\log|\operatorname{Res}(A,Q)|-n m(A)-n_A m(Q)\), retaining both leading coefficients.
Inversion pairs the two strict sides of \(A\) with equal multiplicities and equal \(\theta\)'s, even for reciprocity up to sign.
Thus each off-circle root of \(Q\) contributes at least \(\kappa(A)\theta_\gamma\) in excess, and division by \(n\) gives (1).
For monic \(A\), the addition law for \(\tanh\) on nonnegative arguments gives the stated bound after summing the exterior logarithms.

In (2) smoothing multiplies moment \(j\) by \(e^{-hj}\), so the squared norm uses \(r=e^{-2h}\).
The series is absolutely convergent and the diagonal costs at most \(n\log(1/(1-r))\).
Off the diagonal the squared comparison has remainder \((1-r)(1-r|v|^2)\ge0\), hence costs at most \(h\) per ordered pair.
Distinctness gives the ordered distance product \(|\operatorname{disc}Q|/|\operatorname{lc}Q|^{2n-2}\), yielding the term \(2(n-1)m(Q)-\log|\operatorname{disc}Q|\) after normalization of the distances.
The same-side saving is at least \(2(a_+^2+a_-^2)-2\sum_\beta\theta_\beta^2\ge n^2v_Q^2-2n\).
Dividing by \(n^2\) and using \(m(Q)\ge0\) gives exactly (2).
The Sylvester determinant argument of v225 makes the nonzero discriminant integral also for nonmonic squarefree products, and in degree one there are no off-diagonal terms and the discriminant is one.

### Concentration and bounded roots

At \(h=1/n\) the extra terms are \(O((1+\log n)/n)\).
Every finite partial energy converges to the corresponding partial energy of \(\rho\), giving lower limit at least \(2\tau\) for the full smoothed energy.
Both other terms on the left of (2) are nonnegative, so both vanish, including when \(\tau=0\).
No finite energy of an unsmoothed boundary atom is required.
The proportion outside the open annulus of logarithmic width \(\epsilon\) on either side is at most \(v_Q/\tanh(\epsilon/2)\).
For fixed \(k\ge1\) the error in replacing reflected moments by angular moments is at most \(2kv_Q\), also for any direction assigned at zero.
Trigonometric approximation then gives weak angular convergence, and uniform continuity near the circle and boundedness elsewhere give weak convergence on the plane.
The positive logarithms up to the fixed cutoff in (4) contribute at most \(\epsilon+o(1)\) per root for each \(0<\epsilon<L\).
Subtracting them from \(\gamma_Q\) retains the full leading term and proves (4), with a vanishing fraction above the cutoff.
The last steps use only \(v_Q\to0\) and the given limits of the reflected measures and charges.

The strict degree condition and all polynomial tests agree with v259 and v260 for \(W>0\).
The unique optimum has \(E(\rho_W)=2\tau_W>0\), and v260 (3) supplies the required weak and scalar limits for growing irreducibles, which are squarefree in characteristic zero.
The additional window in v260 (6) is unnecessary here.
For (5) the monic integral irreducibles eventually avoid each fixed nonzero integral polynomial, including \(F\).
After subtraction of \(D m(Q)/n\), (1) leaves exactly (10) since \(D=d+W\).
Concavity on \([0,L]\) applied to the positive logarithms gives \(\kappa(F)v_Q\ge c_L\gamma_Q\), with \(0\le\gamma_Q\le L\).
Compactness permits joint limits along a subsequence realizing the upper limit.
For each fixed polynomial the nonzero integer resultant and the comparison without the saving give the lower test in the limit by upper semicontinuity, including constants by direct evaluation.
Conjugation invariance passes to that limit.
The same upper semicontinuity for \(F\) bounds the score by the optimum at \(W+c_L\).
Here \(c_L>0\), and the chord bound for \(c_L\le h\) and monotonicity for \(c_L>h\) give respective coefficients \(c_L/h\) and one, both at least \(c_L/(h+c_L)\).
Strict decrease gives the last strict inequality for every \(h>0\).

### Exclusion of nonreciprocal contacts

At zero constant coefficient primitivity and irreducibility give \(R=\pm X\), with charged value \(\tau_W>0\).
Otherwise a common factor with \(R^*\) would force equality up to sign, and a circle root would be a common root by conjugation.
The two reflected lists agree with multiplicities, their common probability has continuous strictly positive density, and reversal preserves total measure.
Each primitive irreducible test factor is coprime to at least one of the two choices, so v229 (6) gives a test after summing with multiplicities and including the nonnegative content term.
For \(R,R^*\) the double sum of pair logarithms divided by \(l^2\) is \(-E(\xi_R)\).
Only the Poisson identity of v226 is needed here, since every reflected parameter is interior even for a nonmonic \(R\) with roots on both sides.
The distance comparison gives \(2\gamma_R-E(\xi_R)\ge l^{-2}\log|\operatorname{Res}(R,R^*)|\ge0\).
Polarization is legitimate since both measures and their sum have finite energy and the kernel \(\log(2/|z-y|)\) is nonnegative.
It gives \(I_{\rho_W}(R)/l=\gamma_R-\langle\rho_W,\xi_R\rangle_E\), hence (7) with the stated halves.
Zero charged value would force zero difference energy and \(2\gamma_R=E(\xi_R)\), so equality of masses and Fourier coefficients gives both coordinates of the alleged identification.

The least vector in v261 is realized as the coordinatewise limit along one sequence satisfying the strict degree bound and height thresholds decreasing to \(b\).
After taking common powers, reduction modulo each selected irreducible leaves a nonzero polynomial in the integer parameter, so avoiding finitely many values realizes all the selected minima at that stage.
The necessity direction gives summable degree and measure, zero charged value for every positive coordinate, and the pointwise upper bound with equality almost everywhere for \(\rho_W\).
In particular no converse realization is needed for this step.
If \(r_P^*>0\), then \(r_P(s)>0\) for some \(s>b\).
At \(x=1+W/d\) the individual reversal argument of v246 gives an avoiding witness below every such \(s\) for a nonreciprocal factor, including \(X\).
Thus every positive coordinate is reciprocal up to sign and has nonzero constant coefficient.

Under the alleged identification, \(\rho_W\) has full support.
The finite positive measure representation in v261 makes \(\Phi_{r^*}\) upper semicontinuous by decreasing continuous truncations of its kernel, so its equality set at the upper bound is closed and must be the whole circle.
A circle zero of any positive coordinate would give value \(-\infty\), as would one of \(F\).
Each possible remaining factor \(P\) has an exterior root by reciprocity and is coprime to \(R\).
Equation (1) would give \(I_{\rho_W}(P)+n_P\tau_W\ge\kappa(P)v_R>0\), contradicting its zero value.
Consequently all coordinates vanish and the remaining degree is \(W\).
The nonconstant Fourier coefficients of the resulting constant function give precisely the displayed moments with weights one and \(W/l\) per root, using conjugation symmetry.
After combining coincidences, the determinant for powers one through \(p\) is, up to sign, the product of the distinct nodes times their Vandermonde product.
All nodes are nonzero and the weights are positive, so vanishing of the first \(p\) moments is impossible.
This rules out identification even for absolute resultant one and proves (6)–(7).

### Expanding products and the scale of the conclusion

For an exterior root \(\gamma\), the difference \(|x-\gamma|^2-|1-\bar\gamma x|^2=(|\gamma|^2-1)(1-|x|^2)\) has a common sign for all the factors at a fixed \(x\).
Conjugation invariance thus gives the maximum from \(Q\) inside and \(Q^*\) outside with equal moduli on the circle, including repeated factors.
The identity in v253 gives numerator \(n I_{\xi_Q}(F)+d m(Q)\), proving (11).
The weights \(p_R\) sum to one and give the claimed averages for both test coordinates and \(v_Q\).
Each constituent is nonreciprocal with nonzero constant coefficient.
For \(\lambda\ge M_F\), v260 gives \(B_\lambda=\lambda\) and only the isolated mass maximizes, since at the endpoint a finite-charge test cannot be supported on the finite maximum set.
For \(0<\lambda<M_F\) the unique crossing has \(b=B_\lambda>\lambda\) and \(db/\lambda=d+W\).
Subtracting \(b\) from (11) gives \((I_{\xi_Q}(F)-W\gamma_Q-b)/(1+d\gamma_Q/\lambda)\).
Equality would make every positive-weight constituent optimal, contrary to uniqueness and (7).

On a sequence tending to \(b\), an unbounded charge would give a subsequence with upper limit at most \(\lambda\), since \(I_{\xi_Q}(F)\le M_F\).
The bounded denominators therefore imply that the weighted mean of the nonnegative constituent deficits tends to zero.
The maximizing sequence result of v259 applies, and the weight of each fixed constituent tends to zero by its strict deficit.
If \(v_Q\ge c>0\), the factors with \(v_R\ge c/2\) have **total** weight at least \(c/2\).
Their minimum deficit is at most \(2/c\) times the mean, so the selected factors would themselves be a maximizing sequence with bounded charges.
Bounded degree on any subsequence would leave a finite list by the coefficient bound \(2^{n_R}e^{m(R)}\), impossible by strictness.
Thus (3) applies to these squarefree factors and contradicts their lower bound on \(v_R\).
The same finiteness argument with (8) gives \(n\to\infty\) for the products.
The plane and tail conclusions now follow without applying a discriminant estimate to a repeated product.

At fixed \(F,W\) the exterior tail supremum in v260 is \(b\) for both ordinary scores.
The ordinary ratio is bounded by (11) termwise in the numerator, so the reflected supremum is also \(b\).
For the subtracted score the relation \(J_\lambda-b=(S_W-b)/(1+d\gamma_Q/\lambda)\) holds also on products.
Approach to \(b\) by either ordinary score therefore forces (11) to approach \(b\), and (4) with monicity and \(\tau_W>0\) excludes a fixed upper radius.
On \(1\le m(F)<2\), (1) and \(\tanh t\le t\) give \(2\tanh(1/2)\le\kappa(F)\le m(F)<2\), so \(c_L/d\le1/d\).
No uniform price difference or uniform upper bound for \(b(W)\) follows from this estimate.
This key-step review establishes neither alternative for unrestricted positive total logarithmic Mahler measure and makes no adoption or completion decision.

### Source completeness and limits

I found the source evidence adequate for these uses.
I compared the selected independent findings with the actual mathematical passages and bindings used here.
The SHA-256 digests in those findings match the prefixes of C147 v225, v226, v229, v242, v246, v253, v255, v259, v260 and v261 through lines 605, 436, 354, 474, 366, 177, 400, 363, 352 and 301 respectively.
I relied on their established inputs within the scopes below without repeating every upstream proof audit.
The attribution for v259 (16) raised in R2081 is addressed in its decision through Saff, and v260 identifies the small-height comparison with Bilu separately from its direct discriminant proof.
The R1613 digest does not match a prefix of current C917 v80, whose decision records subsequent attribution edits.
I verified the current square determinant directly by divisibility by all node differences, total degree and the coefficient one of \(\prod_i x_i^{i-1}\), using R1613 only for the recorded Krattenthaler attribution.

I used the recorded external inspections and checked applicability without re-auditing external proofs.
The exterior supremum uses Orloski and Sardari, arXiv:2302.02872v2, Definition 1.1 and Theorem 1.2 at statement and applicability depth through v229.
The symmetric union contains an outer circle of radius greater than one, and its uniform mass compensates the smoothing and displacement losses in every polynomial test before normalization.
Eventual containment of whole orbits in bands avoiding the zeros of \(F\) permits the logarithmic limits, with the orbit limit taken before displacement and smoothing are removed.
This existence input identifies the supremum in the concluding comparison.
The estimates and implications for given optimizing sequences do not require a separate orbit construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v263 origin](../../claims/Yin_C_G0147_v263.md#origin) | Question and comparison with the earlier hypotheses only. |
| [Finding](#finding) | [v263 Theorem 1](../../claims/Yin_C_G0147_v263.md#statement) | All conventions and hypotheses, (1)–(2), the monic constant and degree one. |
| [Finding](#finding) | [v263 concentration](../../claims/Yin_C_G0147_v263.md#concentration) | All limits in (3)–(4), leading term, strict allowance, optimizer and use for growing irreducibles. |
| [Finding](#finding) | [v263 Theorem 2](../../claims/Yin_C_G0147_v263.md#loss) | All domains, constants and quantifiers in (5)–(8) and the assertions for approaching products. |
| [Finding](#finding) | [v263 pair estimates](../../claims/Yin_C_G0147_v263.md#proof) | Distance ratio (9), inversion, Poisson averaging, ordered discriminant sum, smoothing and errors. |
| [Finding](#finding) | [v263 plane limit](../../claims/Yin_C_G0147_v263.md#plane) | Energy truncation, annuli, angular moments at zero, weak convergence and cutoff with or without repetitions as indicated. |
| [Finding](#finding) | [v263 ordinary score](../../claims/Yin_C_G0147_v263.md#ordinary) | Subtraction in (10), concavity, limiting tests and both chord cases in (5). |
| [Finding](#finding) | [v263 exclusion](../../claims/Yin_C_G0147_v263.md#exclusion) | Reversal, polarization, the equality case, all least coordinates, full support and the shifted Vandermonde contradiction. |
| [Finding](#finding) | [v263 reflected score](../../claims/Yin_C_G0147_v263.md#comparison) | Identity (11), endpoint prices, weighted deficits, selection of growing squarefree factors and the product limits. |
| [Finding](#finding) | [v263 scope](../../claims/Yin_C_G0147_v263.md#scope) | Both ordinary normalizations, fixed crossing, unbounded exterior radii and lack of uniform control in degree. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, unrestricted alternatives and separate key-step review requirement only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the active individual question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full nonzero integer polynomial domain and completion boundary only. |
| [Finding](#finding) | [v260 charge](../../claims/Yin_C_G0147_v260.md#statement) | Strict allowance, positive charge, strict decrease, endpoints and relation to the maximum price. |
| [Finding](#finding) | [v260 optimizing sequences](../../claims/Yin_C_G0147_v260.md#resultants) | Both tail suprema and the first line of (3) for primitive irreducibles of growing degree. |
| [Finding](#finding) | [v260 earlier window](../../claims/Yin_C_G0147_v260.md#escape) | Prior restriction in (6)–(8) for comparison only. |
| [Finding](#finding) | [v260 positivity](../../claims/Yin_C_G0147_v260.md#proof) | Strict charge via the small-measure factor split and exclusion of constant circle modulus. |
| [Finding](#finding) | [v260 price](../../claims/Yin_C_G0147_v260.md#price) | Unique crossing and finite-charge equality criterion on both sides of the endpoint. |
| [Finding](#finding) | [v260 limits](../../claims/Yin_C_G0147_v260.md#limit) | General coprime comparison (11), charge compactness, score conversion (12) and passage to tests. |
| [Finding](#finding) | [v260 radial proof](../../claims/Yin_C_G0147_v260.md#radial) | Angular and plane convergence and bounded logarithm truncation after radial concentration. |
| [Finding](#finding) | [v261 cofactor](../../claims/Yin_C_G0147_v261.md#statement) | Feasible coordinates, summability, potential (2), contact and almost everywhere equality. |
| [Finding](#finding) | [v261 least vector](../../claims/Yin_C_G0147_v261.md#least) | Right limits of strict infima and simultaneous feasibility in Theorem 2. |
| [Finding](#finding) | [v261 necessary limits](../../claims/Yin_C_G0147_v261.md#proof) | Zero charged value on each positive coordinate and finite remaining energy. |
| [Finding](#finding) | [v261 potential](../../claims/Yin_C_G0147_v261.md#polarization) | Pointwise bound and almost everywhere equality including zero remaining mass. |
| [Finding](#finding) | [v261 simultaneous minima](../../claims/Yin_C_G0147_v261.md#simultaneous) | Strict witnesses, common powers and simultaneous avoidance of cancellation by integer parameters. |
| [Finding](#finding) | [v259 optimum](../../claims/Yin_C_G0147_v259.md#statement) | Test domain, uniqueness, energy equality, convexity and maximizing sequences. |
| [Finding](#finding) | [v259 discriminant](../../claims/Yin_C_G0147_v259.md#product) | Squarefree applicability and nonzero integrality in (12), including degree one. |
| [Finding](#finding) | [v259 equality](../../claims/Yin_C_G0147_v259.md#equality) | Both limiting rank cases giving equality for every maximizing test. |
| [Finding](#finding) | [v259 convergence](../../claims/Yin_C_G0147_v259.md#continuity) | Compactness and convergence of both coordinates for maximizing sequences at fixed allowance. |
| [Finding](#finding) | [v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Pair identity (6), sign, finite energy of tests and uniqueness from Fourier coefficients. |
| [Finding](#finding) | [v255 potential](../../claims/Yin_C_G0147_v255.md#density) | Pointwise reflected logarithm and boundary interpretation. |
| [Finding](#finding) | [v253 comparison](../../claims/Yin_C_G0147_v253.md#statement) | Definition of the fixed expanding comparison with multiplicities. |
| [Finding](#finding) | [v253 earlier loss](../../claims/Yin_C_G0147_v253.md#loss) | Circle-root sufficient condition in (4) for comparison only. |
| [Finding](#finding) | [v253 fixed identity](../../claims/Yin_C_G0147_v253.md#fixed) | Numerator preceding (5) and the factorwise tests for expanding products. |
| [Finding](#finding) | [v246 exclusion domain](../../claims/Yin_C_G0147_v246.md#statement) | Single-factor avoidance at the strict degree threshold \(x=1+W/d\). |
| [Finding](#finding) | [v246 reversal](../../claims/Yin_C_G0147_v246.md#proof) | Individual nonreciprocal avoidance by reversal and powers, including \(X\). |
| [Finding](#finding) | [v242 maximum](../../claims/Yin_C_G0147_v242.md#all-tests) | Rootwise choice in (18) behind v253, independently checked for products. |
| [Finding](#finding) | [v229 price](../../claims/Yin_C_G0147_v229.md#statement) | Maximum cost (1), exterior supremum (2) and dual domain (3). |
| [Finding](#finding) | [v229 dual](../../claims/Yin_C_G0147_v229.md#dual) | All polynomial tests and the isolated mass in the price comparison. |
| [Finding](#finding) | [v229 reflected comparison](../../claims/Yin_C_G0147_v229.md#upper) | Pair formula (6), both leading coefficients and reversal chosen separately for each test factor. |
| [Finding](#finding) | [v229 orbit realization](../../claims/Yin_C_G0147_v229.md#source) | Exterior supremum through the two-circle argument and ordered limits only. |
| [Finding](#finding) | [v226 pair formula](../../claims/Yin_C_G0147_v226.md#proof) | Interior Poisson identity and boundary limit only, without using the exterior self-energy equality for mixed roots. |
| [Finding](#finding) | [v225 boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | Integrable radial convergence in (14) against bounded Poisson kernels. |
| [Finding](#finding) | [v225 reflected logarithm](../../claims/Yin_C_G0147_v225.md#smoothing) | Expansion (17) and nonconstant coefficients for all root types. |
| [Finding](#finding) | [v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Ordered pair proof of (21), leading exponent and Sylvester divisibility. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Current polynomial proof for powers starting at zero and arbitrary distinct complex nodes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm, leading coefficient, multiplicities and unit-circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Root product and absolute resultant with both leading terms. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant convention in degrees at least two only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula (1.2) with boundary zeros after separating any power of X. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel and mass in (1.15)–(1.16) and Proposition 1.20 with singular limits justified locally. |
| [Finding](#finding) | [OS23](../literature/OS23/readme.md#realization) | Recorded v2 statement and neighborhood condition for the exterior existence step only. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 at recorded statement depth for the one-dimensional comparison in v260 (9) only. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md#monic) | Recorded monic capacity inequality as attribution for v259 (16) only. |
| [Finding](#finding) | [R2084](Yin_R_G2084_v1.md#finding) | Independent coverage of v261 necessity, contact, potential and simultaneous least coordinates. |
| [Finding](#finding) | [R2083](Yin_R_G2083_v1.md#finding) | Independent coverage of v260 charge, prices, optimizing limits and exterior existence at the recorded source depth. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent coverage of v259 optimum, equality, discriminant and continuity, with attribution checked separately. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of the v255 kernel integral and energy bound. |
| [Finding](#finding) | [R2075](Yin_R_G2075_v1.md#finding) | Independent coverage of the v253 fixed identity and earlier circle-root loss. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 single-factor avoidance only. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent coverage of the v242 maximum identity (18) only. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 duality, reversal comparison and exterior supremum, including the primary statement check. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the v226 Poisson calculation in its original domain. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the v225 boundary limit, Fourier expansion and nonmonic discriminant calculation. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Recorded comparison with Krattenthaler, arXiv:math/9902004v3, §2.1, p. 5, (2.1) only, subject to the digest limitation above. |
