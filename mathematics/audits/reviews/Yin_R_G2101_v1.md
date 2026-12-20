---
author: Yin
---

# Independent review of the optimal prime weights in C147 v277

## Finding

At 2026-12-20T22:25 UTC I found both theorems of [C147 v277](../../claims/Yin_C_G0147_v277.md#statement), the strict comparison and the necessary condition (13) mathematically supported under their stated hypotheses.
I found no proof gap or unresolved mathematical input.
The optimum is for the score (2) over all finitely supported nonnegative real prime weights with base coefficient one.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context with no role in proof development or repair.
I checked the entire working file before any later decision, with SHA-256 `D2968F35AFBF494BFE2D113C6E64F6ACFFA0D097C28EED31E80A6C0564BCE1FC`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting assessments or prior review findings.
I then checked the applicable source records, decisions, relationships and bindings.
The mathematical texts of v272 and v274 through their final line endings, excluding the blank separators before the appended assessments, match the respective working-file hashes in R2098 and R2096.

### Optimization over finite supports

With \(b_p=\beta f(p/Z)\), the factors in the linear and quadratic sums after division by \(M\) are respectively \(\beta L/M=\beta^2\) and \(\mu\beta^2Z/M=\beta^4\) when the logarithm is written as \(L l\) and the kernel evaluated at scaled arguments.
This gives (5) with the base contributing one to the denominator.
For every fixed \(t>0\), \(\beta^2\pi(tZ)\to gt\) since \(\beta^2Z=L\) and \(\log(tZ)/L\to2/3\).
A single endpoint costs at most \(\beta^2\), and the limiting mass of \([0,\epsilon]\) is \(g\epsilon\).
Step approximation on bounded intervals and rectangles therefore gives the stated limits, including products.
The logarithmic factor is uniformly bounded on the atoms there and tends uniformly to \(1/g\) away from zero.
These estimates apply to real \(\mu\downarrow0\) independently of the algebraic hypotheses in v274.

A fixed nonzero nonnegative continuous test function on \([1,2]\) vanishing at the endpoints has positive limiting linear term, and its quadratic cost is largest at \(r=0\).
Scaling it down once gives a common positive lower bound \(\kappa\) for small \(\mu\).
For a score at least \(\kappa\) the numerator is at least \(\kappa\).
The tangent to the logarithm at \(H/C\) and the cost bound from below by \(CH\) give the first upper bound in (6).
The derivative in \(H\) of this upper bound is \(C(2/(LH)-1)\).
At \(H=2/L\) the value is \(O(C(1+|\log C|))\) as \(C\downarrow0\), uniformly for \(L\ge1\) since \(\log L/L\) is bounded.
This forces \(C\ge c_0\), after which the first bound divided by \(C\) is negative for all sufficiently large \(H\).

The mass of \(f\,d\nu\) above \(R\) is at most \(H_0/R\), and \(l(z)/z\to0\) uniformly for \(L\ge1\) as \(z\to\infty\).
Since \(B_r(z,u)\ge\max(z,u)\), both orders of the interaction with the retained mass together cost at least \(c_0\int_{z>R}zf\,d\nu\) for the stated choice of \(R\).
For a nonempty positive tail this exceeds its linear gain, so deletion strictly raises the positive numerator and lowers the denominator.
This excludes every such tail without any prior restriction on the number, size or positions of the primes.
The remaining finite-dimensional orthant contains the test weights, and the linear term divided by the denominator tends to zero at infinite norm while the cost is nonnegative.
Thus a maximum exists and every maximizer has the asserted support.

### Limit and uniqueness

On this support \(K_\mu\le\|l\|_{L^2(\nu|_{[0,R]})}\) by \(2t/(1+t^2)\le1\) and Cauchy–Schwarz.
At each atom the derivative has the sign of \(l-\int B_r f\,d\nu-K_\mu f\).
The two-sided condition at positive coordinates and the one-sided condition at zero give (7), even for a newly added prime.
Thus \(f\) is uniformly bounded on the atoms by the support bound and \(K_\mu\ge\kappa\), and \(C\) is bounded.
Multiplying (7) by \(f\) and integrating eliminates the quadratic term from (5), leaving \(K_\mu=\int lf\,d\nu\).

The extensions in (7) have Lipschitz bound \((1/(sL)+C)/\kappa\) on compact intervals with left endpoint \(s>0\).
The diagonal extraction therefore gives local uniform convergence along a further subsequence, and density of the atoms in every fixed open subinterval above \(R\) forces the limit to vanish there.
On bounded rectangles \(B_r\to B_{r_0}\) uniformly as \(r\to r_0\).
For each fixed positive \(z\), the omitted part \(u<\epsilon\) of the integral in (7) costs \(O_z(\epsilon)\) in the upper limit, and the same estimate holds for \(\int lf\,d\nu\).
The remaining integrals use uniform convergence on compact intervals away from zero.
This yields (8) and (9) with continuous extension to zero by the integral in (8).

The kernel is nondecreasing in the first variable, so positivity of \(K_*=\int f_*\) and compact support give a single positive interval starting at zero.
Splitting the minimum integral at \(z\) gives (10), with interior endpoint slopes \(-g(1-2r_0)\) and \(-g\).
For \(r_0>0\) the right endpoint fixes the sine and monotonicity restricts \(\omega a\) to \((0,\pi/2]\), including the horizontal left tangent at \(r_0=1/2\).
The left slope then gives \(\omega a=\theta\).
The first moment is \(g(\theta-\sin\theta)/\omega^3\), so (8) at zero gives \(\omega^3=g^3(\theta-\sin\theta\cos\theta)\) and \(K_*=2r_0g/\omega^2\).
At \(r_0=0\) the linear solution gives \(a^3=4/9\) and \(K_*=ga^2/2=K(0)\).
The expansions \(1-\cos\theta\sim\theta^2/2\) and \(\theta-\sin\theta\cos\theta\sim2\theta^3/3\) verify continuity of \(K\) there.

Every sequence of maximizing choices has this same further limit whenever \(r\to r_0\), proving the compact-interval assertion for all maximizers and, by compactness in \(r\), uniformity of (3).
For a fixed nonnegative continuous compactly supported profile the prime limits give (11), bounded above by (3), with equality for (4) by (8) and (9).
At any maximizer of (11) nonnegative continuous variations give the nonpositive residual stated in v277, including at zero by continuity.
Negative variations supported inside the positive set force equality there.
Multiplication by the profile and subtraction from the score identity again give (9), so the same endpoint calculation proves uniqueness in this class.

### Transfer of the arithmetic estimate

The unit norm balances the two logarithmic sums, and vanishing would put all powers among the roots of finitely many monic integral polynomials with coefficients bounded by \(2^d\), contradicting nontorsion.
The diagonal contributes \(2\mu\) to the numerator of \(D\) and each strict-sign row contributes at most \(\mu\), giving the stated range.
Full degree makes each powered conjugate list simple and complete, so its measure is \(a\mu\) and distinct exponents give coprime minimal polynomials.
The integral change of power basis in C231 has determinant equal to the quotient of the two Vandermonde determinants, giving the factor \(I_a^2\) in the absolute polynomial discriminant.
Frobenius on the symmetric coefficients gives \(P_p\equiv P_1\bmod p\), so the nonzero integral norm of \(P_p(\alpha)/p\) gives divisibility of the resultant by \(p^d\).
Together with the other nonzero integral resultants this gives \(\mathcal R\ge0\).

I rechecked v272 (4) for arbitrary weights as used here.
At positive depths the series converges absolutely and (7) of v272 decomposes each kernel into a product and integrals of products giving nonnegative squared moduli, including when a logarithmic radius vanishes.
For distinct labels the damped distance inequality costs at most half the sum of depths plus the larger logarithmic radius minus the log root distance.
The depth cost divided by \(d\) is at most \(dvC'H'\).
The diagonal of the maxima sums to zero by the unit norm, so the full maximum sum divided by \(d\) is \(2\mu C'H'-\mathcal J\).
The weighted sum of ordered off-diagonal log distances gives \(N'(\log d-\delta)+\mathcal R+2\sum_p b_p\log p\) after division by \(d\).
The diagonal logarithmic kernel costs at most \(N'\log(2/v)\) on that scale since \(1-e^{-2u}\ge u/2\) for \(0\le u\le1\).
These terms give exactly the sign and normalization of v272 (4).

For the maximizers at \(r=D\), \(pv\le R\beta/d\) and \(v=\mu/(dL)\) satisfy the depth restrictions eventually.
We have \(C'=1+C/\beta\), \(H'=1+ZH/\beta\) and \(N'=1+\int f^2\,d\nu=O(1)\).
The prime part of \(\mathcal J\) equals \(2\mu D\sum_{p,q} b_pb_q\min(p,q)+\mathcal L\), with nonnegative difference term by the two same-sign minima.
The omitted base terms of \(\mathcal J\) are nonnegative.
The exact cost identity is
\[
  2\mu C'H'=\mu\sum_{p,q}b_pb_q(p+q)+2\mu(C'+H'-1).
\]
Thus the base cost is \(O(L)\), the depth cost is \(O(1/\beta)\), and \(N'\log(2/(dv))=N'(L+\log(2L))=O(L)\).
Division by \(N'M\) gives (12) with uniform vanishing error and the full nonnegative term \(\mathcal L/(N'M)\).

The nonzero integer discriminant and the positive minimum of \(K\) imply \(M=O(\log d)\) and \(d\to\infty\).
Any subsequence violating the scaled bound by a fixed amount has bounded \(s_d=\beta\log d/\log\log d\).
There \(L\ge3\log\log d-3\log\log\log d-O(1)\), while \(Le^{L/3}=O(\log d)\) gives the matching upper bound on the ratio.
Hence \(L/\log\log d\to3\), and (12) gives \(s_d\ge3K(D)-o(1)\), ruling out the violation after cubing.

### Constants and equality

For the dilated linear profile in the application, the denominator of (11) is \(3/2\).
In units of \(T^2\), the numerator has linear term \(3\sqrt\rho/2\), cost \(3\rho^2/8\) from \(z+u\) and gain \(9r\rho^2/40\) from the minimum.
These follow from \(T^3=4/9\) and the minimum integral \(\int_0^T(T-u)^4\,du/4=T^5/20\) before the profile factors.
With \(h=1-3r/5\) the choice \(\rho=h^{-2/3}\in[1,2]\) gives \(K(0)h^{-1/3}\).
For \(r>0\) the optimizer is strictly concave inside its positive interval, so uniqueness makes the comparison strict.
Cubing \(3K(r)\) gives the stated \(64r^3/(\theta-\sin\theta\cos\theta)^2\) for \(r>0\), with endpoint coefficients \(9/4\) and \(32/\pi^2\).

Equality up to \(o(1)\) in the scaled bound forces \(s_d=3K(D)+o(1)\) and \(\log d/M=K(D)+o(1)\).
Consequently (12) and bounded \(N'\) force \(\mathcal L/M\to0\).
On any subsequence with \(D\to r_0\) the two separated interior intervals supply \(\gg\beta^{-4}\) ordered prime pairs with \(b_pb_q\gg\beta^2\), \(p\gg Z\) and \(q/p\ge1+\epsilon\).
For each sign the indicated conjugate pairs contribute a difference of
\(\frac{p\mu}{d}\min(u_i-u_j,(q/p-1)u_j)\ge\frac{p\mu}{d}\min(b-a,\epsilon a/2)\).
The outer \(1/d\) turns the conjugate counts into the two fractions, and \(\mu Z/\beta^2=M\) gives (13) on this subsequence and hence on the original sequence.
For a Salem unit the unique outside root forces its powered embedding fiber to be a singleton, and the two nonzero logarithms \(\pm\mu\) give \(D=1/d\).

### Sources and limits

I found the recorded sources adequate for the uses below.
I used Kedlaya's Theorem 4 at statement depth with \(q=a=1\) and error exponent two, through the recorded inspection of the Spring 2007 lecture, page 3.
No effective threshold or proof of that theorem was needed, and I did not re-audit the original literature proofs.
The attribution of the unit positivity argument to Kronecker is supplied in the v272 decision.
The interval calculation uses no reciprocal polynomial or lattice hypothesis.
The strategy reference is context only and was outside the review inputs.

This is a key-step review of a degree-dependent bound and a specified optimization.
It gives no optimum with the full radial or arithmetic terms or composite exponents, no construction of small positive measures and no uniform gap for unrestricted integer polynomials.
I make no Claim adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, unrestricted alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed individual Task. |
| [Finding](#finding) | [Joint Task](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain, leading coefficient, multiplicities and limits of a degree-dependent result. |
| [Finding](#finding) | [v277 origin](../../claims/Yin_C_G0147_v277.md#origin) | Opening assertions, relation to v272 and restrictions on what is optimized. |
| [Finding](#finding) | [v277 Theorem 1](../../claims/Yin_C_G0147_v277.md#statement) | All unit and degree assumptions, signs, range of \(D\), normalization, (1), continuity and coefficient comparison. |
| [Finding](#finding) | [v277 Theorem 2](../../claims/Yin_C_G0147_v277.md#score) | Domain of (2), uniform supremum (3), existence, common cutoff, all maximizing choices and uniqueness of the sampled limiting profile (4). |
| [Finding](#finding) | [v277 compactness](../../claims/Yin_C_G0147_v277.md#proof) | Prime measures, rescaling (5), positive test, uniform bounds (6), strict tail deletion and finite-dimensional attainment. |
| [Finding](#finding) | [v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | All coordinate variations, boundedness, compactness away from zero, passage at zero and normalization in (7)–(9). |
| [Finding](#finding) | [v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | Equation (10), both endpoint cases, uniform subsequence argument, sampling and the full continuous maximizer test in (11). |
| [Finding](#finding) | [v277 application](../../claims/Yin_C_G0147_v277.md#application) | Depth, base and ordered pair terms in (12), degree scaling, cubing, dilation range and strict gain. |
| [Finding](#finding) | [v277 radii](../../claims/Yin_C_G0147_v277.md#radii) | Vanishing loss, both signs and all fixed thresholds in (13), subsequences, Salem example and Task limits. |
| [Finding](#finding) | [v272 statement](../../claims/Yin_C_G0147_v272.md#statement) | Exact unit assumptions, positivity, sign sums, dispersion bounds and earlier coefficient. |
| [Finding](#finding) | [v272 energy](../../claims/Yin_C_G0147_v272.md#energy) | Ordered sums (3) and inequality (4) with base one and arbitrary finite nonnegative prime weights at admissible depths. |
| [Finding](#finding) | [v272 proof](../../claims/Yin_C_G0147_v272.md#proof) | Power arithmetic, positivity, convergence, diagonal and off-diagonal terms proving (4). |
| [Finding](#finding) | [v272 optimization](../../claims/Yin_C_G0147_v272.md#optimization) | Minimum inequality (8) and uniform integrals (9)–(10) at the specified dilation. |
| [Finding](#finding) | [v272 scaling](../../claims/Yin_C_G0147_v272.md#equality) | Comparison of the logarithmic scales and the earlier coefficient only. |
| [Finding](#finding) | [v272 scope](../../claims/Yin_C_G0147_v272.md#scope) | Salem signature and concentration example. |
| [Finding](#finding) | [v272 decision](../../claims/Yin_C_G0147_v272.md#decision-two-logarithmic-radii) | Selected evidence for (4) and the linear comparison, including the Kronecker identification. |
| [Finding](#finding) | [v274 interval count](../../claims/Yin_C_G0147_v274.md#density) | Fixed interval prime asymptotic including zero and bounded step approximation only. |
| [Finding](#finding) | [v274 decision](../../claims/Yin_C_G0147_v274.md#decision-distribution-at-the-prime-scale) | Selection of the interval calculation and its modulus-one evidence only. |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A on full powered lists and rank under degree preservation. |
| [Finding](#finding) | [C231 power basis](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) on embedding multiplicity, index and polynomial discriminant. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the power basis argument and its self-review only. |
| [Finding](#finding) | [v268 conventions](../../claims/Yin_C_G0147_v268.md#statement) | Discriminant deficit, index, normalized absolute resultant and prime floor used in v272. |
| [Finding](#finding) | [v268 comparison](../../claims/Yin_C_G0147_v268.md#proof) | Checked the normalization of (7) against the energy retained in v272, without relying on the reflected estimate. |
| [Finding](#finding) | [v268 prime sums](../../claims/Yin_C_G0147_v268.md#primes) | Unit dilation and prime normalization for comparison with v272. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm from the root formula including circle roots. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for prime counts, at statement depth with ineffective constants. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture, printed and PDF page 3, using the existing page inspection. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention only. |
| [Finding](#finding) | [Smy08 Salem signature](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique outside conjugate, reciprocal partner and circle roots. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed page 322, Kronecker attribution for the directly proved unit case. |
| [Finding](#finding) | [Smy08 multiplicity](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Printed page 326, corrected prime resultant argument under full power degree. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention as specified in the source unit, for absolute monic products only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the full power lists and determinant, rechecked here. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent evidence for the retained page inspection of Kedlaya's Theorem 4 only. |
| [Finding](#finding) | [R2096](Yin_R_G2096_v1.md#finding) | Independent coverage of the v274 interval count and its prime theorem input only. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | Independent coverage of v272 (4), its hypotheses and the linear profile integrals, consulted after the independent derivation. |
