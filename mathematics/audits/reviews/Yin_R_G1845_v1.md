---
author: Yin
---

# Simultaneous characters, the signed dyadic average and the quartic sign reversal

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T10:11 UTC I found the [complete claim](../../claims/Yin_C_G0147_v216.md#statement) supported at its stated scope.
The strict weight condition suffices for the finite character identities.
The quartic verifies separation directly for its smaller parameters.
The eventual weight and original-polynomial recovery assertions use the accepted external theorem identified below.
The prediction result concerns an auxiliary random phase.
It gives no deterministic upper bound and resolves neither alternative of the Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
The assignment supplied the fixed locator, digest, scope and checking instructions.
Before inspecting the candidate I verified SHA-256 `15240800C1058C31B122A3BF95AA4701DBCF644E3718DCB52F9A05DFDB053ABF` for the 24,498-byte working file, lines 1–437 before any assessment append.
I read the applicable rules and Task context, examined the statement, proof, necessary mathematical arguments and source units, and formed my first findings before consulting prior project verdicts.
I then compared the dependency decisions, findings and bindings with the actual uses and checked the cited source passages.
I found no local erratum file.
This finding makes no Claim or Task decision.

### Which polynomial relations survive

The powered lists are complete conjugate lists with multiplicity one by the degree hypothesis.
Inversion pairs their roots and gives constant term one and the reciprocal lift.
The root product gives total logarithmic measures \(k\mu\).
Each powered trace has degree at least \(g\) by the quadratic equation for \(\alpha^k\), and at most \(g\) by the monic integral trace expansion.
Thus \(Q_k\) is its minimum, and evaluation at \(\xi_1\) followed by monic division gives \(Q_1\mid Q_k(D_k)\) integrally.
These steps from C933 v8 and the corank calculation below use no bound \(\mu\le1\) from that claim.
The order condition forces odd characteristic and \(z^{N/2}=-1\), so the nonzero resultant gives finitely many labels.
Every label satisfies \(Q_1(t)=0\), hence both powered relations, including when their images merge.

The full-power congruence applies to the integral companion matrix with prime two and parameter \(1+\log_2 b\), giving precisely \(G\equiv F\bmod 2b\), including \(b=1\).
In the coefficient argument the first squaring fixes integral vectors modulo two and every subsequent squaring gains at least one digit of congruence.
The lower part of the lift reads off \(\Delta_j\) at degree \(g-j\), with just one copy at the middle because \(E_0=1\).
The measures differ, so \(1\le s\le g\), \(i_*=g-s\) and \(a=\Delta_{i_*}\ne0\).

For \(r=0,1\) the expansion of \(B_{i,\tau}U^r\) has top terms \(rE_g,-rE_g\) and lower indices \(m_j,n_j\) strictly between \(-H\) and \(H\).
The second character carries the multiplier \(L\) on the whole polynomial \(S\).
By independence and the finite geometric sum, a term survives the average only if \(A=R(D_b)+LS(D_{2b})\) vanishes at each original trace in \(J=\mathcal A\setminus I\).
For \(k_p\) such traces over \(p\), evaluation on the quotient by \(Q_1\) gives \(k_p\) independent functionals killing the multiplication image modulo \(p\).
Products of the other \(k_p-1\) linear factors separate the traces even if \(Q_1\bmod p\) has multiple roots.
An integral lift of an invertible row operation makes \(k_p\) rows divisible by \(p\) without changing the determinant valuation.
Thus a nonzero determinant has modulus at least \(\exp(w(J))\).

In characteristic zero the eigenvalues are the evaluations at the \(g\) distinct traces.
For each chosen \(\beta_k\), their individual bounds are \(2(g+1)H(1+L)|\beta_k|^{2bg}\), also for a circle pair.
The product of these bounds equals \(\exp(B_*)\) since the sum of the exterior logarithms is \(\mu\).
Since \(w(J)>B_*\), the determinant vanishes and irreducibility gives \(A(\xi_1)=0\).
Composition of the trace maps gives (4) over the integers.
Reduction modulo the monic \(Q_b\) and the unitriangular basis show that \(L\) divides each \(m_j-rf_j\).
The length bounds \(2^de^M,2^de^{2M}\) are both below \(H\), so these differences have modulus strictly less than \(L=2H\).
Hence \(R=rQ_b\), and evaluation at \(\xi_{2b}\) forces \(S=-rQ_{2b}\), including the zero pair at \(r=0\).

This unique pair fits the box and annihilates the fixed labels too.
The untranslated character factors there are one, while the shift contributes \(e(r\Delta_i\tau/(2b))\) since \(m_j=rf_j\) and \(n_j=-rh_j\).
Counting ordered pairs of indices in the kernel gives weight \(1-|k|/H\) at frequency \(k\).
The loss in their product at \(r=1\) is at most \(2^d(e^M+e^{2M})/H\le2^{1-d}\).
This proves (2) for every fixed assignment, including \(g=1\), and identifies both powered lifts from \(J\) and the given parameters.
The finite condition does not assert anything at equality of the weights.

### Conditioning and the frequency

The first identity normalizes the tilted law and leaves each admissible marginal of \((\tau,\lambda_I)\) equal to the original product.
The second then gives conditional mean \(C\int_0^1 e(\Delta_i\tau/(2b))\,d\tau\) for \(U\) given \(\lambda_I\).
For a nonzero difference it vanishes because the frequency is a nonzero integer.
Linearity kills the cross term against every allowed sum even for overlapping sets covering all labels.
Since \(|U|=1\), (3) follows with minimum error one.
For zero difference the mean is \(C\), giving error \(1-C^2\) for the constant \(C\).
Arbitrary nonlinear combinations and access to the full character vector lie outside the conclusion.
The deterministic function \(Z_i\) is a single exponential with \(Z_i(0)=C>0\), so (5) recovers the signed integer exactly and detects the largest nonconstant index.

### Weight at one order and recovery

For C933 v6 take \(q=2\), odd part one and \(k=2\), independently of the powering parameter \(b\) here.
Then \(\kappa=2\) is admissible and \(kd/\varphi(N)=4d/N\to0\).
C933 v2 uses \(h=\mu/d\).
In its twist argument at dyadic \(N\) the small squarefree part is eventually two and the only twist is \(-\alpha^{N/2}\ne1\).
The equal-field unit triple has exceptional polynomial one, relative degree one and no relative ramification charge.
The height dominates \((N/2)h\) and each prime ideal dividing \(1+\alpha^{N/2}\) contributes once to the normalized radical.
With \(\rho=2/3\), the general summed field cost relative to \(\varphi(N)h\) is \(O_\varepsilon(N^{-5\rho/8+o(1)})\).
The constant is uniform in the base field for fixed rates, and the large-order limit precedes decreasing \(\varepsilon\).
The simple-prime lower bound \(2R_K-L_K-\log N\) and the upper bound \(R_K\) therefore give the same leading term.
Multiplication by \(d\) restores \(\varphi(N)\mu\).

The Frobenius collision in v6 charges exceptional ideals to the derivative of the polynomial of squared roots, since the cofactor of the difference of \(N\)-th powers reduces to a unit.
The residue layers account for the full multiplicity even for a nonmaximal order.
After deleting derivative divisors, a surviving trace counts two degree-one ideals or one degree-two ideal.
Inversion preserves the valuation on a split pair.
The loss is at most \(d\log d+4(d-1)\mu=o(\varphi(N)\mu)\), giving \(W_N\sim N\mu/4\).
Voutier gives \(\mu>2/\log^3(3d)\).
Since \(\log H=O_u(d)\), \(B_*=O_u(d^2)\) and \(N/(d^2\log^3(3d))\to\infty\), every fixed positive fraction eventually suffices, even if \(d\) stays bounded.

For recovery of \(P\) test both inverse roots.
If the competitor were coprime to \(P\), its monic squarefree part \(H_0\) would satisfy \(2w(J)\le\log|\operatorname{Res}(P,H_0)|\le O_u(d\log(2d))\) by the two-root count and the product discriminant.
This is impossible for that fraction.
Monicity and degree at most \(d\) force equality once \(P\) divides the competitor.
The labels thus retain the full input on the specified integral class with measure at most \(2u\).
C910 v16 concerns rational linear observations of rank below \(g\) and rational competitors, where finitely many prescribed reductions can miss a denominator prime.

### Transfer to the signed average

For the single row the data in C147 v214 are \(A=F_b,\ B=1,\ R=W=1,\ X=\log|F_b|\) and combined measure \(3M\).
The first discrepancy in \(G/F\) contributes \(sa\) to the coefficient at \(s\) of \(B_F B_G z(\log(G/F))'\).
After division by \(s\), the exterior derivatives give weights \(1-2j/s\) and absolute contribution at most \(e^{3M}\) by the two boundary norms.
At positive indices the Taylor coefficients of the remaining analytic logarithm equal twice the corresponding Fourier coefficients of \(\log|G/F|\).
For a reflected base \(\rho\) of modulus at most one these Fourier coefficients for a single factor are \(-\rho^k/(2k)\) at \(k>0\).
Radial approximation converges in square mean by summability of \(k^{-2}\) and identifies the logarithm off its possible boundary zero.
Thus the remaining term has the positive sign and factor \(2e^{3M}\) against \(K\).
The Fejér mean gives \(|K|\le1\), also at \(s=1\).
Taking the product of \(F\) over both square roots of \(z\) gives \(G(z)\), hence the integral against \(X\) uses \(2K(z^2)-K(z)\).

There are no torsion zeros.
For reflected roots \(x_j\) of \(F\) the complete nonzero integral resultant gives \(\sum_j\log^-|1+x_j^n|\le d\log2+nM\).
The interpolation estimate with parameter \(\bar x_j\) and rotation \(-1\) sums to \(O(M+d/n)\), with boundedly many near cells per root and summable inverse-square errors elsewhere.
The affine functions each have mass \(1/n\), so integrating the interpolant against the bounded kernel gives exactly \(\mathcal A_n(F)\).
Division of the identity by \(2e^{3M}\) leaves the stated \(1/2\) exterior error.
Since \(d/n\le1\) and \(3M<6u\), dividing again by \(be^{-3M}\) gives (6) uniformly in the independent grid \(n\), without an error from differentiating \(Z_{i_*}\).

### The two finite checks

For the quartic the trace discriminant \(u_1^2-4\), where \(u_1=(1+\sqrt{13})/2\), has a negative conjugate, so adjoining a root of the trace quadratic gives degree four.
The unique exterior root stays simple after powering and equal embedding multiplicities force full degree.
I recomputed the doubling remainders modulo \(T^2-T-3\) and obtained \(9925797T+12931085\) for \(D_{32}\), with norm \(-54278657=-127\cdot257\cdot1663\).
The three given traces annihilate both polynomials with nonzero residues of the linear coefficient \(112,200,1013\) respectively.
The relation \(z^{64}=-1\) forces order 128, and any prime factor of a listed modulus is consequently \(\pm1\bmod128\) by Frobenius.
The moduli are less than \(127^2\), proving primality, and the norm and slopes prove exhaustiveness.

The maps \(x=t+1,\ y=3x-1\) give the lower coefficient lists \((1,-3)\) and \((-15,-7)\).
The given radical and series bounds give \(e<q<e^2\), hence \(1<M<2\) and \(\mu=M/2<1\).
For \(H=24,L=32\), reduction gives \(A_0=m_0-r+32(n_0-n_1-8r)\) and \(A_1=m_1+3r+96(n_1-7r)\).
At the three labels the simultaneous zeros force their prime product to divide \(A_0^2+3A_0A_1-A_1^2\).
The stated bounds \(|A_0|\le2200, |A_1|\le2906\) give modulus at most \(42224180<54278657\).
The vanishing norm and irreducibility force both coefficients to vanish.
Reduction modulo 32 then separates \(R\) since its lower remainder coefficients have modulus at most 26.
Both lower lists fit the box, so the unique pair gives \(Z_1(\tau)=(2737/12288)e(-\tau)\) and mass one for the full average.
Here \(s=1,\ a=-4\), and neither the general lower bound on \(C\) nor conditional separation for proper complements is needed.

For the cosine means the unreflected sums \(3,7\) lose \(\sqrt{v^2-4}\) and \(v\sqrt{v^2-4}\) on reflection.
Thus \(2c_2-c_1>1\) since \((23/10)(131/50)>6\), and four disk terms give \(|c_2|\le1\).
Squaring the rational endpoints in the indicated order gives all four intervals and \(D_{16}(v')<(707/1000)^2-2<-3/2\).
Hence \(|1+\rho^{32}|\ge1\) for every occurrence.
The finite geometric remainder at each grid point tends to zero because \(\min_{0\le t\le1}|1-t\rho y|>0\).
Filtering finite partial sums first leaves precisely \(k\) and \(32j\pm k\), with signs \((-1)^j\) on the latter.
Each progression has numerator partial sums bounded by \(2/|1+\rho^{32}|\) and decreasing reciprocal weights tending to zero.
Summation by parts gives convergence and the bound \(2/(32-k)\) per progression.
The cosine factor \(1/2\) and four occurrences give the claimed \(8/(32-k)\) error without absolute convergence at circle roots.

The centered affine integral contributes \(\sigma_k^2\) by evenness and direct integration.
Thus \(e^{3M}\mathcal A_{32}(F)/\sigma_1^2=2\cos^2(\pi/32)c_{2,32}-c_{1,32}\).
Here \(\sigma_2=\sigma_1\cos(\pi/32)\) and \(\sigma_1\ne0\).
The two sampling losses total at most \(16/30+8/31=368/465<4/5\), and the loss on \(2c_2\) is at most \(2\sin^2(\pi/32)<1/5\).
This proves strict positivity at the original degree despite the negative discrepancy.

### Quantifiers and limits

Below \(\log2\), after removing zero roots, positive measure supplies a positive-measure unit factor by multiplicativity and the endpoint bounds.
If a power drops degree, set \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^m)\) for such a power and \(\gamma=N_{K/L}(\alpha)\).
The norm remains a unit of lower degree, and equal moduli in each embedding fiber give \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]>0\).
Descent terminates and Smyth's bound gives reciprocity at the endpoint below \(\log\theta\), where \(\theta>1\) solves \(\theta^3-\theta-1=0\).
This is an existence reduction from gap failure.

Fix \(u,\kappa>0\).
On any genuine shrinking sequence the least dyadic multiplier eventually has \(u\le b\mu<2u\) and \(b\to\infty\).
An independent sufficiently large dyadic \(N\ge d^3\) gives (5)–(6), with nonzero integral frequency at \(i_*\).
Hence \(|\mathcal A_n(F)|/b\ge e^{-6u}-O_u(1/b)\) uniformly for dyadic \(n\ge d^{1+\kappa}\).
The exact negation of the proposed subsequence test requires one such sequence and a fixed \(\delta>0\) bounding these ratios below eventually for every allowed grid.
Without that lower bound one can choose increasing indices and an allowed grid at each with ratios below \(1/j\), and the converse follows immediately.
The quartic supplies only a fixed positive measure, and the compatible units in v215 allow a larger degree.
Neither supplies the required sequence.

### Dependency and source coverage

I matched the reviewed prefixes of C933 v2, v6 and v8 through lines 192, 263 and 446 with R1812, R1817 and R1822, and the Ope26u unit with the digest in R1812.
I reuse their checks of the cited arguments and the accepted equal-field triple case of relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I did not re-audit the external proof, run Lean or obtain an effective rate.
The finite separation proof and quartic do not depend on this input.

The v214 proof through line 494 reproduces R1798's digest after excluding only the added attribution at lines 384–385.
The v215 and v52 proofs through lines 395 and 115 match R1816 and R1304.
The digest of the current C909 v7 text through line 211 differs from R1483's candidate digest.
I checked the present reflected coefficient directly as above and compared the convention with R1483 and R1484, without transferring a whole-proof verdict to a different revision.
R0515's norm finding is a self-review.
I checked that descent directly and compared R1126's independent application.

I found the source identifications and applicability sufficient for the uses reviewed.
I inspected the rendered statements of Mazur and Petrenko and Voutier and the kernel calculation on Silverman's printed p. 771, where \(J=H-1\).
The kernel expansion and the power congruence have direct proofs in the project.
Voutier is used at statement scope.
I reused the other source checks at the scopes listed below without a new audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_G0147_v216.md) | Complete fixed working revision, introduction, provenance and scope before any assessment. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v216.md#statement) | Power degrees, total measure, window, trace basis, coefficient index, divisibility in (1) and original labels. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0147_v216.md#characters) | Product law, shared coordinates, integral representatives, phase, shifts, kernel and expectation. |
| [Finding](#finding) | [Formula](../../claims/Yin_C_G0147_v216.md#formula) | Strict weight condition, all assignments, constants, eventual range, tilted law and predictors in (2)–(3). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v216.md#proof) | Minima, power congruence, Fourier expansion, original-label corank, determinant bounds, (4), uniqueness, signs and amplitude. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0147_v216.md#prediction) | Marginals, hidden shift, both frequency cases, overlapping sets and recovery from the complement. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0147_v216.md#scale) | Uniform dyadic asymptotic, threshold, recovery class and denominator limitation. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0147_v216.md#signed) | Derivative in (5), uncorrected row, exterior products, weights, sign and uniform error in (6). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0147_v216.md#quartic) | Power degrees, complete order-128 data, first window entry, norm bound, smaller box and full average. |
| [Finding](#finding) | [Sign reversal](../../claims/Yin_C_G0147_v216.md#finite-sign) | Reflected sums, rational intervals, grid convergence, both progressions, affine multiplier and strict sign. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v216.md#limits) | Degree restriction, descent, grid quantifiers, exact negation and absence of either Task conclusion. |
| [Finding](#finding) | [C933 v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Selected powers and example with R1822. |
| [Finding](#finding) | [C933 v8 setup](../../claims/Yin_C_G0933_v8.md#statement) | Full-degree hypothesis and trace conventions, with the measure restriction distinguished. |
| [Finding](#finding) | [C933 v8 powers](../../claims/Yin_C_G0933_v8.md#powers) | Minimal traces, integral divisibility and lifted row operation in (5) before merging. |
| [Finding](#finding) | [C933 v8 example](../../claims/Yin_C_G0933_v8.md#example) | Irreducibility, degree preservation, six remainders, resultant, primality and complete list only. |
| [Finding](#finding) | [C933 v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Adopted single-order estimates and R1817. |
| [Finding](#finding) | [C933 v6 hypotheses](../../claims/Yin_C_G0933_v6.md#statement) | Reciprocal unit, preserved degree at two and discriminant cost. |
| [Finding](#finding) | [C933 v6 labels](../../claims/Yin_C_G0933_v6.md#labels) | Rational pairs, (3)–(4) and fixed positive fraction recovery at bounded degree and measure. |
| [Finding](#finding) | [C933 v6 inputs](../../claims/Yin_C_G0933_v6.md#inputs) | Dependence of the asymptotic on the primitive weights and scope of the finite estimates. |
| [Finding](#finding) | [C933 v6 collisions](../../claims/Yin_C_G0933_v6.md#collision) | Frobenius lift, full derivative valuation and discriminant loss at the square power. |
| [Finding](#finding) | [C933 v6 count](../../claims/Yin_C_G0933_v6.md#count) | Residue layers, split and nonsplit multiplicities and both sides of (10). |
| [Finding](#finding) | [C933 v6 recovery](../../claims/Yin_C_G0933_v6.md#overlap) | Both roots, squarefree part, resultant bound (11) and monic equality. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected proof of (1) and external scope adopted with R1812. |
| [Finding](#finding) | [C933 v2 statement](../../claims/Yin_C_G0933_v2.md#statement) | Original field, normalized simple ideals and uniform relative asymptotic (1). |
| [Finding](#finding) | [C933 v2 inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Equal-field unit triples and uniform constant in (3). |
| [Finding](#finding) | [C933 v2 size](../../claims/Yin_C_G0933_v2.md#size) | Height floor and cyclotomic norm upper bound. |
| [Finding](#finding) | [C933 v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Small squarefree part at dyadic orders, lattice cost and radical comparison. |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Field error relative to the main term and order of limits. |
| [Finding](#finding) | [C933 v2 multiplicity](../../claims/Yin_C_G0933_v2.md#simple) | Valuation-one weight, excluded primes and exact order. |
| [Finding](#finding) | [C933 v2 range](../../claims/Yin_C_G0933_v2.md#limits) | No control on separate logarithmic parts from the weight asymptotic. |
| [Finding](#finding) | [C345 v707](../../claims/Yin_C_G0345_v707.md#resultants) | Squared cross resultant in the product discriminant only. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Adopted proof of congruence and descent with R1126. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full powers, (3) at two, extraction of a unit, degree descent and reciprocity. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral polynomials for powering and gain of a binary digit. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix congruence, closed walks and source attribution. |
| [Finding](#finding) | [C231 v1 multiplicities](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equal embedding fibers in (1) for every positive power. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm field index, product formula (18), strict degree drop and existence endpoint. |
| [Finding](#finding) | [C910 v16 hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal center and degree preservation for the scope comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on reciprocal perturbations and rational denominator example. |
| [Finding](#finding) | [C910 v16 perturbations](../../claims/Yin_C_G0910_v16.md#irreducibility) | Fixed prime and bounded complementary denominators in the comparison. |
| [Finding](#finding) | [C910 v16 powers](../../claims/Yin_C_G0910_v16.md#powers) | Preservation of finite congruences, power degrees and least denominator in (1). |
| [Finding](#finding) | [C910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Only postprocessing of the specified observations is covered. |
| [Finding](#finding) | [C147 v214 decision](../../claims/Yin_C_G0147_v214.md#decision-clipping-and-signed-powers) | Selected signed comparison with R1798 and the added MP10 attribution. |
| [Finding](#finding) | [C147 v214 conventions](../../claims/Yin_C_G0147_v214.md#statement) | Grid, reflected roots, complete product, row, empty factors and logarithm. |
| [Finding](#finding) | [C147 v214 product](../../claims/Yin_C_G0147_v214.md#clipping) | Integral resultant and negative logarithm budget for interpolation. |
| [Finding](#finding) | [C147 v214 dyadic pair](../../claims/Yin_C_G0147_v214.md#tower) | Full powers, fixed positive window, first discrepancy and combined measure. |
| [Finding](#finding) | [C147 v214 weights](../../claims/Yin_C_G0147_v214.md#weights) | Exterior factors, mass-one Fejér mean, affine basis and (11). |
| [Finding](#finding) | [C147 v214 transfer](../../claims/Yin_C_G0147_v214.md#signed) | Coefficient identity, square preimages, interpolation and absolute error independent of the index. |
| [Finding](#finding) | [C147 v214 consequence](../../claims/Yin_C_G0147_v214.md#scope) | Signed lower bound specialized to the single row. |
| [Finding](#finding) | [C147 v215 decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Original test and enlarged-class comparison selected with R1816. |
| [Finding](#finding) | [C147 v215 row](../../claims/Yin_C_G0147_v215.md#statement) | Only the uncorrected pair, grid statistic and modification scope independent of its recovery hypothesis. |
| [Finding](#finding) | [C147 v215 units](../../claims/Yin_C_G0147_v215.md#units) | Compatible classes and unit quotient including the value at one. |
| [Finding](#finding) | [C147 v215 products](../../claims/Yin_C_G0147_v215.md#powers) | Preimage identity and powered units for comparison. |
| [Finding](#finding) | [C147 v215 kernel](../../claims/Yin_C_G0147_v215.md#kernel) | Original weights, affine normalization and top frequencies. |
| [Finding](#finding) | [C147 v215 change](../../claims/Yin_C_G0147_v215.md#signed) | Dyadic correction (14), first altered coefficient and signed change at the original weights. |
| [Finding](#finding) | [C147 v215 degree](../../claims/Yin_C_G0147_v215.md#degree) | Degree obstruction, fixed-row sufficient assertion and its negation. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Identity (2) before absolute values, exterior factors and positive frequencies. |
| [Finding](#finding) | [C917 v7](../../claims/Yin_C_G0917_v7.md#transfer) | Product over both square roots and normalization of the integral. |
| [Finding](#finding) | [C147 v52](../../claims/Yin_C_G0147_v52.md#interpolation) | Estimate (1) at rotation minus one, including integrable boundary singularities. |
| [Finding](#finding) | [C147 v52 product](../../claims/Yin_C_G0147_v52.md#convex) | Root product for a single rotation, with no nonlinear averaging needed. |
| [Finding](#finding) | [C909 v7 conventions](../../claims/Yin_C_G0909_v7.md#support) | Numerator with constant term one, trivial denominator and probability arclength. |
| [Finding](#finding) | [C909 v7 reflection](../../claims/Yin_C_G0909_v7.md#coefficients) | Fourier coefficients at positive indices only, independently checked without a small-measure assumption. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, multiplicities and leading coefficient. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Scope of the nonreciprocal input in C911. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1, (15), and exclusion of the anti-reciprocal exception. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original strict threshold at printed p. 169 for the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Equation (33) with total measure and squared Vandermonde. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength and integrability of the one-variable logarithm. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary zeros and nonzero constant term. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral divisor factorization and degree of cyclotomic polynomials. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for residue lifts and degree sums, allowing ramification. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius over a prime field on the two inverse roots. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Identity of the source inspection matched to R1812. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B and distinction between challenge and solution. |
| [Finding](#finding) | [Ope26u theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Equal fields, triple, exceptional polynomial one, relative degree one and constant uniform in the field. |
| [Finding](#finding) | [Ope26u conventions](../literature/Ope26u/Yin_U001.md#normalization) | Unit height domination and exactly one contribution per prime ideal divided by field degree. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | External acceptance and limits of published verification evidence reused through R1812. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for every nontorsion unit of degree at least two. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Identification of the retained author version and pagination. |
| [Finding](#finding) | [Voutier p. 1](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Normalization of the minimal polynomial, measure and absolute height. |
| [Finding](#finding) | [Voutier p. 3](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Nontorsion and degree hypotheses of the theorem. |
| [Finding](#finding) | [Voutier p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound for total logarithmic measure in Corollary 2. |
| [Finding](#finding) | [Mazur and Petrenko](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii), printed p. 184, for powers of the integral companion matrix. |
| [Finding](#finding) | [Silverman](../literature/Sil12/Yin_U001.md#sil12-u001) | Triangular coefficients at order one less than the kernel length, for attribution. |
| [Finding](#finding) | [Silverman edition](../literature/Sil12/readme.md#edition) | Journal copy with cover and printed page correspondence. |
| [Finding](#finding) | [Silverman §6](../../literature/pdf/Sil12.pdf#page=20) | Printed pp. 769–771, including the geometric square and triangular weights on p. 771. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of Smy08, Smy71, Vou96, MP10, Sil12 and Ope26u. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent review of v2 (1), primary equal-field statement, normalization and external comparison evidence. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent v6 coverage through single-order recovery, including ideal norms, discriminant loss and source checks. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent v8 coverage of power traces, corank and the complete quartic labels. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Independent v214 signed estimate and MP10 attribution, excluding unrelated comparisons. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Independent v215 verification of the signed comparison, enlarged degree and quantifiers. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent power congruence, full-degree unit reduction and application of Smyth. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed embedding count and norm descent only. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction in C904 v244. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent integral matrix congruence and MP10 identification. |
| [Finding](#finding) | [R562 v844](Yin_R_G0562_v844.md#finding) | Independent product discriminant calculation in its original coefficient-class setting. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent scope of the deficient-rank comparison at the original degree. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Independent coefficient identity and boundary-logarithm convention. |
| [Finding](#finding) | [R1214](Yin_R_G1214_v1.md#finding) | Independent full-power product and Haar transfer only. |
| [Finding](#finding) | [R1304](Yin_R_G1304_v1.md#finding) | Independent single-grid interpolation and root-product coverage. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | Independent reflected logarithm convention on its own v7 candidate only. |
| [Finding](#finding) | [R1484](Yin_R_G1484_v1.md#finding) | Subsequent comparison of v7 reflected coefficients only, excluding conclusions on v8. |
| [Finding](#finding) | [Task selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Individual decision specifying the unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total measure and both completion criteria for scope only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and distinction from completion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Original arithmetic data and limits on method claims on 15 December 2026. |
| [Finding](#finding) | [S4](../../strategies/Yin_S_G0004.md#arithmetic-resultant-route) | Single-order observation and degree restriction for context only. |
