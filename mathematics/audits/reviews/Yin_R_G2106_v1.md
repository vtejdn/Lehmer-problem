---
author: Yin
---

# Independent review of the Cauchy sums and the pair height in C147 v281

## Finding

At 2026-12-20T22:54 UTC I found Theorems 1–3 and the quantitative consequence (5) of [C147 v281](../../claims/Yin_C_G0147_v281.md#statement) mathematically supported under their stated hypotheses.
I found no gap in the argument or unresolved mathematical premise.
I checked the entire 458-line working file with SHA-256 `59D772F2DCA2D04C23C35046DBE4B3F8580C6F12A5D37B4C5FE1C8F38CDFE7C6` before any later decision.

I reviewed for Sheng Yin in a fresh isolated Codex context outside the development and repair of the proof.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting prior assessments or review conclusions.
I then compared the relevant source records, decisions, findings, relationships and bindings with the uses below.

### Domain and the pencil

Full degree makes each powered conjugate list simple and complete.
If all conjugates lay in the closed disk, bounded integral coefficients at fixed degree would leave only finitely many possible power polynomials and hence finitely many powers of \(\alpha\).
Thus nontorsion gives \(\mu>0\), and the distinct total measures \(j\mu\) distinguish the monic irreducibles.
The coefficient of degree \(d-i\) has modulus at most \(\binom di e^\mu\), so positive \(\mu\to0\) forces \(d\to\infty\).
The strict bound on \(\deg G\) is exactly \(\deg H<aW\), giving \(\lceil aW\rceil\) free coefficients even at integral \(aW\).
The circle mean and \(G=P\) at \(a=1\) give \(\mu\le b\le\log\ell(P)\).

The maximum defining \(h\) gives the quotient identity away from finitely many zeros of \(B\).
For integral \(V\) the nonzero integral resultant with \(R\) contributes its log modulus to \(J_n\), with the additional nonnegative term \((n-\deg V)\log|\operatorname{lc}R|\).
For complex \(V\), coprimality rules out a zero member of the pencil even at a parameter where its degree drops.
The leading coefficient vanishes at most once, and at each root of any fixed test polynomial the value of the pencil vanishes at most once.
A nonconstant linear expression in the phase has only an integrable logarithmic singularity there.
All exclusions are finite for each fixed witness.

The centered circle mean gives \(\log\max(|u|,|v|)\), including equal moduli, with either zero argument handled directly.
For (7) the two measures are finite, the positive part is bounded and the phase mean is bounded below by the logarithm of the positive minimum of \(\max(|B|,|V|)\) on the circle.
Tonelli applied separately to both parts therefore gives finite integrals in both orders.
In (8) almost every member has degree \(n\), so the leading term is \(n\log|\operatorname{lc}F|\) even for a shorter numerator or a constant \(F\).
At roots of \(R\mid B\) the phase term vanishes, giving exactly \(J_n\).

Removing all shared powers from \(H\) leaves an integral cofactor coprime to \(B\), whose mean log resultant is nonnegative by (8).
The \(a\) copies of \(P\) contribute at least \(a\log|\operatorname{Res}(P,B)|\).
In the reverse evaluation, \(|\operatorname{lc}Q_\xi|^{\deg G}\) supplies the leading term in \((\deg G)m(Q_\xi)\).
Replacing \(\deg G/a\) by \(D\) is valid after averaging since \(h\ge m(B)\ge0\), even if some individual measures are negative.
This gives (9) with every shared multiplicity retained.
For admissible \(V\) the shared terms are nonnegative, so approaching the infimum of the cost proves (1) without requiring attainment.

### Residues, omissions and the upper tail

Squarefreeness gives \(V(\gamma)=v_\gamma B'(\gamma)\ne0\) even if leading terms of the numerator cancel.
For \(l_R=\operatorname{lc}R\), the derivative product contributes \(l_R^{2-n_R}|\operatorname{disc}R|\), and evaluation of \(B/R\) contributes \(|\operatorname{Res}(R,B/R)|/l_R^{n-n_R}\).
Including \(l_R^n\) leaves \(l_R^2\) in (10), also for a linear factor or the cofactor one.
The nonzero discriminant is integral even for nonmonic \(R\), since the top coefficients in the Sylvester determinant of \(R,R'\) supply the factor \(l_R\) in the resultant formula for the discriminant.
The linear discriminant is one.
Thus arbitrary unit phases give admissibility, all ones give the integral numerator \(B'\), and replacing omitted residues by \(1/d\) costs at most \(e_R\log d\) at each factor.
The replacement keeps coprimality throughout the averaging step.

For \(|\gamma|\ge1/2\) the rotated distance is bounded below by a constant times \(|\theta|\) on \([-\pi,\pi]\).
For smaller moduli the distance is at least \(1/2\).
Integration gives the uniform bound \(O((1-q)^{-1})\) for the negative \(q\)-th moment of distance.
For \(0<q<1\), subadditivity controls the \(q\)-th moment of the sum by the sum of the moments.
Using \(\log^+ u\le q^{-1}\log(1+u^q)\) and concavity under the indicated probability gives (12).
At \(q=1-1/H_d\) one has \(d^q=d/\mathrm e\), so the bound is \(O(1+L+\log H_d)=o(H_d)\) when \(n=O(d/\beta^2)\) and \(L=o(H_d)\).
This estimate applies to the sum of the omitted fractions before multiplication by \(1/d\).
The triangle inequality in the candidate then transfers the lower mean to the actual sum, and (12) on that sum bounds the positive excess over \(H_d\).
The integral of the negative part equals that excess integral plus \(H_d\) minus the mean, proving the claimed \(L^1\) limit.

### Prime sums and the two height bounds

Reduction of the elementary symmetric functions gives \(P_p\equiv P\bmod p\) at every prime, including ramified primes.
The norm of the nonzero algebraic integer \(P_p(\alpha)/p\) gives the factor \(p^d\).
At fixed \(z>0\), the prime count uses \(Z/\log Z\sim3/(2\beta^2)\), and discarding higher powers from the von Mangoldt sum costs \(O(\sqrt{zZ}\log^2(2zZ))=o(Z)\).
Integrating \(u\) against the rescaled prime counts on \([0,z]\) gives \(\mu\sum_{p\le zZ}p\sim3z^2M/4\).
The identities \(c^3=1/12\), \(A^2c=3/16\) and \(T=1/(2A)\) give \(3T^2/4=c\).

Under (2), v268 and v274 give \(H_d\sim cM\), \(\delta/M\to c\) and \(b/L\to1/6\).
The symbol \(D\) in v274 denotes \(\delta/M\), whereas here \(D=dx\) and \(W/D\to1\).
Thus \(L=o(H_d)\), \(m(B_*)\sim H_d\) and \(n_*\sim(3/2)Td/\beta^2\).
The coefficient in (14) is \(3T/(4A)=2c\).
The derivative gives the matching upper bound by (12) with no omissions, so both infima and the derivative height have the asserted asymptotic.

A witness chosen for each input with cost \(b+o(L)\) meets v274 (5).
Since \(P_p\ne P\), its multiplicity in \(G\) is exactly that in \(H\).
The prime weights are \(O(\beta)\), and \(e_{P_p}\le d\), so the weighted number omitted is \(O(\beta)|E|+o(W)=o(D)\).
In (9) this costs \(o(H_d)\) after division by \(D\), while \(n_*o(L)/D=o(M)\).
Subtracting \(m(B_*)\) gives the required lower mean uniformly over phases and every prescribed \(o(n_*)\) bound on the number omitted.
In the Salem case full degree preserves exactly two off-circle conjugates per prime, so their fraction is \(2/d\).

### The quantitative consequence without (2)

On a subsequence realizing a finite lower limit put \(q_d=\beta H_d/\log H_d\).
Then \(q_d^3\) tends to that limit, and \(L=3\log H_d-3\log\log H_d-3\log q_d\) gives the stated lower asymptotic bound on \(L\).
The bound \(M=O(H_d)\) from v268 gives \(L/3+\log L\le\log H_d+O(1)\).
Hence \(L\sim3\log H_d\) and \(H_d/(cM)\to r=\lim q_d/(3c)\), with \(r\ge1\) by v268 (2) and \(q_d^3\to(9/4)r^3\).
An infinite lower limit satisfies (5) directly.

In (1) the lower bound \(d\sum_{p\le TZ}\log p\) for the log resultant divided by \(n_*L\) tends to \(2/3\), and \(DcM/(n_*L)\to1/4\).
This argument needs no asymptotic upper bound for the resultant.
The assumed angular bound therefore gives \(b/L\ge5/12-(1-\rho)r/4+o(1)\).
For \(u=(1-(1-\rho)r)_+/4>0\), every fixed \(0<u'<u\) puts the entire interval \([1/6,1/6+u']\) in the plateau \(U=1\) eventually.
Using \(\delta\le H_d\) in the first inequality of v274 (1) and then taking \(u'\uparrow u\) gives
\[
 r-1\ge 2\int_0^u(4h-4h^2)\,dh
       =4u^2-\tfrac83u^3\ge\tfrac{10}{3}u^2 .
\]
This holds also at \(u=0\) and uses \(u\le1/4\).
For \(e=r-1\) the function \(x\mapsto(x_+)^2\) at \(x=\rho-(1-\rho)e\) is bounded below by its tangent at \(\rho\), giving \((24+10\rho(1-\rho))e\ge5\rho^2\).
Thus \(e\ge10\rho^2/53\ge\rho^2/6\), including \(\rho=1\).
This proves (5) for the stated admissible numerators, including the full phase sums by (10).

### The complementary measure and changing products

For fixed \(1/6<y<2/3\), the strict price \(s=yL>b\) eventually allows a witness, which bounds the support of \(r\) and gives \(\sum n_Rr_R<W\).
This permits the prescribed vector in v255 with \(F=P\), positive mass \(w\) and the same strict degree allowance.
In v255 the maximizing measure at that vector is \(\lambda=w\rho_s\) for the minimizing test pair, and its contact constant is \(s-w\tau_s=a_s\).
Its pointwise upper bound and equality on the support give (15) since \(U_\sigma=0\) on the circle.
Pointwise validity matters because the measure for the roots of \(Q\) can have atoms.

Each interior reflected root contributes a Poisson probability, including arclength for a zero root.
The radial boundary logarithms converge in \(L^1(\sigma)\) by \(|1-rz|^2\ge r|1-z|^2\) for \(|z|=1\) and the uniform upper bound \(2\) on the modulus.
Thus a fixed interior Poisson kernel integrates the limiting logarithm, while a boundary parameter uses direct evaluation.
Coprimality excludes coincident boundary roots of \(F,Q\).
The absolute kernel integral against \(\kappa\otimes\omega_Q\) is finite by domination by \(D\sigma\) in the first variable and rotation invariance.
None of these steps requires real coefficients of \(Q\).

For opposite sides the reflected factor equals the normalized distance.
On the same side the normalized distance is \(|u_\gamma-u_\zeta|\), so the difference of the two squares is \((1-|u_\gamma|^2)(1-|u_\zeta|^2)\ge0\).
Summing the logarithms of the normalized distances gives
\[
 \log|\operatorname{Res}(F,Q)|-n m(F)-(\deg F)m(Q).
\]
The term \(n m(F)\) is restored in \(I_{\omega_Q}(F)\).
In (16) the coefficient of \(m(Q)\) cancels exactly because \(d+\sum n_Rr_R=D-w\), with all active factors included.
The integral of \(a_s\) against \(\omega_Q\) is \(na_s\).
For almost every phase the required coprimalities hold, and (8) retains \(J_n\) on each active factor since every one divides \(B\).
The lower test \(I_\lambda(B)\ge n(a_s-s)\) applies to the integral product even with active divisors.
Subtracting \(I_\kappa(B)\le Dm(B)+n(s-a_s)\) gives the sign and total cost \(sn\) in (17).
Admissibility now gives the first inequality in (6).

The family inclusions and common \(\varepsilon_d\to0\) are exactly those of v276.
Its eventual finiteness and positive limiting degree on the indicated scale give a nonconstant primitive squarefree product coprime to \(P\).
The missing prime minima number \(o(\beta^{-2})\), so their loss of \(d\log p\) each totals \(o(dZ)\).
All extra factors contribute nonnegative log resultants, and v276 controls the entire \(m(B)\), including leading coefficients.
With \(z_0=t/A\) the coefficient of \(dZ\) left after both costs is
\[
 (1-3y/2)z_0-3Az_0^2/4=3t^2/(4A)=4t^2Ac .
\]
This matches \((D-w)H_d/(dZ)\) in the limit since \(w/W\to1-4t^2\).

For omissions in (17), v274 (4) controls the separate infima at this fixed \(y\).
The prime part of \(\sum r_Re_R\) is at most \(O(\beta)|E|+o(W)\), and \(e_R\le n_R\) bounds the remaining part by \(o(W)\).
Consequently the loss is \(o(H_d)\) after normalization by \(D-w\sim4t^2D\).
Since \(\lambda\) has mass \(w\) and \(0\le\lambda\le D\sigma\), the measure \(\bar\kappa\) is a probability with density at most \(D/(D-w)\).
This bound stays finite uniformly at the fixed \(y\), so the same tail argument works for changing families, phases and omissions.
A set of probability bounded below on which the sum has modulus at most \(d^{1-\eta}\) would contribute at least \(\eta\) times that probability to the absolute error.

### Source coverage and limits

I found the recorded source evidence sufficient for the uses bound below.
I checked the local deductions and applicability of the recorded statements without re-auditing the original publications or the full proofs of all earlier claims.
The historical coefficient is used as a benchmark, with its attribution recorded in v268 and checked in R2092.
The strategy link supplies provenance only and was outside the isolated inputs.

The review digests for v225, v226, v255, v268, v274 and v276 match the current file prefixes through lines 605, 436, 400, 278, 308 and 324 respectively.
I could not match the digest in R1473 to a whole-line prefix of the current v199 file.
Only its definition of pair height is compared here, and I checked the identity directly without using its presentation theorem or relying on that digest.
R515 is a self-review, and I verified the needed power-list argument independently.

These are restrictions on hypothetical sequences.
No choice giving the indicated obstruction is exhibited, and the proof gives no uniformity as the price approaches the first minimum.
Even the improved coefficient in (5) gives a bound tending to zero with degree.
This is an independent key-step review only, with no adoption or completion decision and no full-chain review of either unrestricted alternative.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v281.md#origin) | Opening assertions, comparison with the earlier positive weights and mathematical role of the pencil only. |
| [Finding](#finding) | [Pair height and prime sums](../../claims/Yin_C_G0147_v281.md#statement) | All hypotheses, normalization, admissibility, Theorems 1–2, (1)–(5), both infima, phase and omission quantifiers and the Salem case. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v281.md#fixed-price) | Strict threshold, optimizer, changing family, finiteness, degree scale, both inequalities in (6) and the probability in the limit. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0147_v281.md#proof) | Exceptions at infinity and finite roots, integrability, both resultant evaluations, multiplicities and passage from (7)–(9) to (1). |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0147_v281.md#residues) | Polynomial degree, coprimality, nonmonic and linear factors, the derivative and the cost per omitted root in (10)–(11). |
| [Finding](#finding) | [Upper tails](../../claims/Yin_C_G0147_v281.md#tails) | Uniform fractional moment, probability normalization, (12), deletion estimate and both parts of the absolute error. |
| [Finding](#finding) | [Full prime range](../../claims/Yin_C_G0147_v281.md#full-range) | Congruences, (13)–(14), all constants, upper witness, prime multiplicities and uniformity of (3)–(4). |
| [Finding](#finding) | [Quantitative loss](../../claims/Yin_C_G0147_v281.md#loss) | Finite and infinite lower limits, both scale comparisons, strict interior plateau, integration and all constants through (5). |
| [Finding](#finding) | [Complementary measure](../../claims/Yin_C_G0147_v281.md#complement) | Pointwise (15), complex root representation, atoms, pair comparison, masses, leading coefficients and averaging in (16)–(17). |
| [Finding](#finding) | [Short prime range](../../claims/Yin_C_G0147_v281.md#short-range) | Changing products, missing and extra factors, coefficient in (6), omission costs and density after normalization. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v281.md#scope) | Positive probability obstruction under each measure, fixed price, absence of an exhibited obstruction and degree dependence. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Full lists in part A and disjointness for distinct powers in part B only under full degree. |
| [Finding](#finding) | [C231 v1 power lists](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equal embedding multiplicities in (1) and the simple list when the field extension has degree one. |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | Definition in (1) only, compared by the pointwise maximum of the two logarithms. |
| [Finding](#finding) | [C147 v225 radial limit](../../claims/Yin_C_G0147_v225.md#energy) | The \(L^1\) domination preceding (14) for the boundary logarithm used through v226. |
| [Finding](#finding) | [C147 v225 reflection](../../claims/Yin_C_G0147_v225.md#smoothing) | Root expansion (17), zero roots and Poisson convolution only. |
| [Finding](#finding) | [C147 v225 integrality](../../claims/Yin_C_G0147_v225.md#discriminant) | Sylvester determinant argument following (21) as a check of the nonmonic and linear discriminants. |
| [Finding](#finding) | [C147 v226 Poisson integral](../../claims/Yin_C_G0147_v226.md#proof) | Individual root formula before (3) at interior parameters and the reflected distance, with boundary atoms checked separately here. |
| [Finding](#finding) | [C147 v255 setup](../../claims/Yin_C_G0147_v255.md#statement) | Reciprocal monic input, strict degree and length, mass, prescribed vector and minimizing pair at \(s>b\). |
| [Finding](#finding) | [C147 v255 tests](../../claims/Yin_C_G0147_v255.md#two-sided) | Equation (5) for the density and lower integral bound on all integral factors and their product. |
| [Finding](#finding) | [C147 v255 equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Maximizer and potential at prescribed multiplicities in (7)–(8). |
| [Finding](#finding) | [C147 v255 density](../../claims/Yin_C_G0147_v255.md#density) | Root measures, pointwise inequality, contact on the support and domination by \(D\sigma\). |
| [Finding](#finding) | [C147 v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Identification at \(r(s)\), lower tests, equality at active factors and the normalization of \(\tau_s\). |
| [Finding](#finding) | [C147 v255 comparison](../../claims/Yin_C_G0147_v255.md#complement) | Pair distances and resultant normalization before discarding the resultant, with the complex pencil checked here. |
| [Finding](#finding) | [C147 v255 optimizer](../../claims/Yin_C_G0147_v255.md#minimum) | Identification of the minimizing pair in (14) with the prescribed maximizing measure after normalization. |
| [Finding](#finding) | [C147 v268 attribution](../../claims/Yin_C_G0147_v268.md#origin) | Historical coefficient and scope of the comparison through the recorded Voutier inspection only. |
| [Finding](#finding) | [C147 v268 scaling hypotheses](../../claims/Yin_C_G0147_v268.md#statement) | Power degree, growth of \(d\), prime weights, nonnegative remainders and (1)–(2) for arbitrary shrinking sequences. |
| [Finding](#finding) | [C147 v268 orbits](../../claims/Yin_C_G0147_v268.md#proof) | Diagonal and mixed terms in (5)–(7) supporting the scale estimate on these sequences without the benchmark hypothesis. |
| [Finding](#finding) | [C147 v268 prime limits](../../claims/Yin_C_G0147_v268.md#primes) | Both rescaled prime sums, the first moment, (8) and \(M=O(\log d)\). |
| [Finding](#finding) | [C147 v268 scale](../../claims/Yin_C_G0147_v268.md#scale) | Finite subsequences and the benchmark implications for \(H_d\) and \(\delta\). |
| [Finding](#finding) | [C147 v274 distribution](../../claims/Yin_C_G0147_v274.md#statement) | Lattice and infima, plateau at the threshold, the first bound of (1) and the limiting price in (3). |
| [Finding](#finding) | [C147 v274 factors](../../claims/Yin_C_G0147_v274.md#factors) | Equation (4) for all coordinates at fixed price and (5) for individual near-minimal witnesses. |
| [Finding](#finding) | [C147 v274 prime step](../../claims/Yin_C_G0147_v274.md#proof) | The norm bound preceding (6) for the original polynomial at every prime. |
| [Finding](#finding) | [C147 v274 plateau](../../claims/Yin_C_G0147_v274.md#stability) | Positive excess in (1), the equality hypothesis and the first minimum in (3). |
| [Finding](#finding) | [C147 v274 witnesses](../../claims/Yin_C_G0147_v274.md#copies) | Distinct roles of strict infima and single witnesses in the weighted error estimates. |
| [Finding](#finding) | [C147 v276 products](../../claims/Yin_C_G0147_v276.md#statement) | Exact family inclusions, vanishing tolerance, eventual finiteness, symmetric difference in (1), total degree and measure. |
| [Finding](#finding) | [C147 v276 rank](../../claims/Yin_C_G0147_v276.md#proof) | Equation (3) at the same fixed price for the complementary mass. |
| [Finding](#finding) | [C147 v276 totals](../../claims/Yin_C_G0147_v276.md#finish) | Endpoint intervals and both limits for arbitrary intermediate families. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm, leading coefficient, multiplicities and circle zeros, excluding the height convention. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention for coefficient length and the explicit absolute resultant product over complex roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic Part I, Section 1.2, centered (1.2) with integrable boundary zeros, using the recorded modulus interpretation and treating zero center separately. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15 at statement depth for nonnegative Borel parts on finite measures, independent of the duplicated order in Theorem 1.7.21. |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9 polynomial discriminant convention in degree at least two, with the linear case checked directly. |
| [Finding](#finding) | [Smy08 U003 Salem numbers](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Reciprocal pair and the remaining unit-circle conjugates for the omission fraction only. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4 at statement depth for prime counting and von Mangoldt sums at modulus one, without effective thresholds. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk kernel, probability mass and continuous harmonic reproduction on printed pages 12–15 through v226, with singular boundary data checked separately. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed C231 power multiplicities and distinct exponents only, checked independently here under full degree. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent review of the pair identity in v199 for comparison only, without a verified digest match. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent checks of the radial logarithm, reflected expansion and integral discriminant in v225. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent review of the Poisson formula and distance comparison of v226 at their original scope. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of the v255 count input, optimizer, density, pointwise potential, first variation and polynomial tests. |
| [Finding](#finding) | [R2092](Yin_R_G2092_v1.md#finding) | Independent review of v268 prime sums, the scale argument and recorded Kedlaya and Voutier inspections. |
| [Finding](#finding) | [R2096](Yin_R_G2096_v1.md#finding) | Independent review of v274 distribution, prime congruences, strict infima and single-witness multiplicities. |
| [Finding](#finding) | [R2097](Yin_R_G2097_v1.md#finding) | Independent review of v276 rank and uniform degree and measure estimates for changing families at fixed price. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original total logarithmic measure, both unrestricted alternatives and separate key-step and completion reviews as scope only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the individual Task and unchanged objective only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain of nonzero integer polynomials and the completion boundary as scope only. |
