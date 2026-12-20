---
author: Yin
---

# Independent review of cyclotomic corrections to covolume and Fourier energy in C147 v265

## Finding

At 2026-12-20T21:30 UTC I found all three theorems, the auxiliary estimates and the stated consequences of [C147 v265](../../claims/Yin_C_G0147_v265.md#statement) mathematically supported under their respective hypotheses.
I found no proof gap or unresolved mathematical premise in this scope.
The saving in (15) is a bound for fixed \(F\) without circle roots, with no uniform starting allowance.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context, with no part in proof development or repair.
I checked the entire 549-line working file before any decision append, with SHA-256 `2B5FFA0796E75C1475910836DE69ACA156F77F07D1DE99D0FB5C7CE231CFA132`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the proof and necessary mathematical arguments before consulting prerequisite assessments and earlier review conclusions.
I then compared the selected decisions, review relationships, bindings and source records with the uses below.

### Domain and common power comparisons

For monic reciprocal irreducible \(F\) of degree \(d\ge2\) and positive total log measure, all roots are nonzero and none is a root of unity.
The degree of the free cofactor is strictly less than \(\lceil rW\rceil-\sum_q\varphi(q)k_q(r)\), including when \(rW\) is integral.
At fixed \(F,W,t\) this rank divided by \(r\) tends to \(W-T>0\).
The prescribed factors are among the allowed primitive irreducibles of v254, so (8) there gives \(V(t)\) on the \(r^2\) scale and (5) gives \(b_F(W)\le H(t)\).
The pair integral is \(-E\) with the positive frequencies counted once, including the extended value for infinite energy.
The maximum exists by upper semicontinuity on a compact set of measures and finiteness at a multiple of arclength.

For Theorems 1 and 2, degree preservation identifies each list of powers of the conjugates of \(\alpha\) with the full simple conjugate list of the corresponding power.
Thus \(m(P_i)=2^{i-j}m\), so \(j\ge1\) and \(1\le m<2\) give the first dyadic entry.
The proof needs reciprocity of \(F\) in the covolume inputs and uses no extra reciprocity hypothesis on \(P_0\).
For \(a=2^i<b=2^l\), the minimal polynomials \(P_{j+i}\) and \(P_{j+l}\) have different total measures and are coprime.
Evaluation on the roots of \(F\) gives the absolute resultant in (4) without any extra factor of \(b\).
The adjacent congruences telescope from \(j+i\), so \((P_{j+l}-P_{j+i})/2^{j+i+1}\) has integral coefficients.
Its value at a root of \(P_{j+i}\) has nonzero integral norm, giving the factor \(2^{d(j+i+1)}\) in the resultant.

For \(a=b\), monic division removes the original list once, leaving the nonidentity rotations with all multiplicities.
Degree preservation excludes any rotated coincidence with a root of \(F\) in the nontorsion quotient.
The equal-index product is \(a^d\) by the unit norm, and the other ordered pairs give the square of the integral power-basis determinant, of absolute value at least one.
This product uses no bandwidth condition.
At \(a=1\) the quotient is one.
The transformed cyclotomic polynomials split into complete cyclotomic factors, possibly repeated or shared with the original list.
All real weights enter additively, including in the degree and in the pushforward of the reflected measures.

In (6) the all-ones vector gives a nonnegative sum.
Each \(a_i\) occurs in \(L-1\) unordered off-diagonal pairs, giving \(2L(\sum_i a_i-1)=2LK_L\) after adding the diagonal.
The subtracted coefficient divided by \(d\log 2\) is \(\binom L2+L(L-1)(j+1)+2\binom L3\), giving exactly (7) also for \(L=2\).

### Theorem 1

The box includes zero coordinates and has \(w=D-n\ge W-T>0\) throughout.
The continuity and density arguments in v255 apply on this finite support.
The pointwise bound on \(U_{\omega+\mu}\) extends to circle atoms by Poisson averaging, and the sharp density bound gives \(D\sigma-\mu\ge0\).
Zero arclength mean and the defining value of \(c\) give \(m\le c\le H(s)\) and \(E(\mu)=2w(H(s)-c)\).
Differentiating \(V/w\) includes the variation of both the mass in \(V\) and the denominator.
At every positive coordinate the left derivative is nonpositive at the minimum, even at the upper face, so (9) holds.

For a coprime monic integral \(P\), reflection gives equality in the distance comparison across the circle and a squared surplus \((1-|u_\beta|^2)(1-|u_\gamma|^2)\) on the same side.
The radial contribution \(m\deg P\) cancels in \(\int g_B\,d\omega_P\), and the losses \(n m(P)\) and \(w m(P)\) combine to \(D m(P)\) in (10).
The pointwise bound is valid on every atom of \(\omega_P\), and bounded density makes the mixed integral with \(\mu\) absolutely integrable.
Only the nontorsion polynomial and absent cyclotomic factors require coprimality in this estimate.
For each present order (9) is stronger than the bound \(c\varphi(q)\), so arbitrary overlap costs at most \(c\) times the cyclotomic degree without any zero resultant.

The pushforwards satisfy \(\mu_b\le D\sigma\), and summing the potential over the \(a\)-th roots of a point gives the bound \(a(c-m)\).
Polarization gives the positive semidefinite Gram matrix using only bounded densities.
The complementary measure has mass \(n\), so the off-diagonal upper estimate adds \(na(c-m)\) to \(nam+bnc-d(j+i+1)\log 2\).
On the diagonal the identity rotation gives \(E(\mu)\), and the other rotations together contribute at most \(n(a-1)(c-m)+n(a-1)(m+c)-d\log a\).
These give (6) with \(Z=nc\).
In (7), \(w\) and \(nK_L\) are bounded by \(M_L\) on the two nonnegative differences \(H(s)-c\) and \(c-m\).
Using \(H(s)\le H(t)\) gives (1), and \((d+T)K_L\le W\) gives \(dA_L\le 2WH(t)\).
For \(R=W/(d+T)\to\infty\), the stated floor ensures \(K_L\le R\) and \((L-1)\log 2\ge\log R-2\log 2\).
This gives the asserted growth since \(H(t)>0\), and \(1/R=1/(x-1)+T/W\) tends to zero in the specified regime.

### Theorem 2

The exponential series gives \(-\log|1-e^{-2u}z|\) and the radial inequality loses \(u\).
The finite majorant for \(\log|1-z|\) has constant \((\log 2)/N\) and coefficient \(-w_{k,N}\) on \(\operatorname{Re}(z^k)\), giving \(h(k)/k=w_{k,N}\) on the left of (11).
After the substitution \(y=r^k\), the integrand lies between zero and one and decreases with \(k<N\), with the prescribed zero extension.
Both choices give absolutely convergent pairings on the box, so a separate minimum exists even at \(T=W\).

At a positive minimizing coordinate, downward variation gives \([B,\Phi_q]_h\le0\).
For coprime \(P\), summing (11) charges \(\delta\) on \(n\deg P\) weighted pairs, and the two radial terms are exactly those in (12).
The bound \((m+n\delta)\varphi(q)\) therefore applies to each cyclotomic order, whether present or absent.
For each frequency the kernel with entries \(\min(h(ak),h(bk))\) is represented by the overlaps of the indicator intervals in the proof.
The squared modulus then gives positivity for real vectors.
The moment of the full preimage at \(bk\) is \(bR_{ak}\) and the moments at positive indices indivisible by \(b\) vanish, so the factor \(b\) cancels in the denominator \(bk\).
This identifies the pairing also on the diagonal, where the original list contributes exactly \(\mathcal E_h(s)\).
The error terms \(bn^2\delta\) and \((a-1)n^2\delta\) fit (6) with \(Z=D(m+D\delta)\) since \(n\le D\).
Division of (7) by \(d\) and comparison with the original vector yield (3).

For \(j/x\to\infty\), the second floor gives \(K_L\le j/x\) and \(A_L\ge j(\log(j/x)-2\log 2)\) eventually.
The subtracted term is at most \(2(2+C)j\) under \(D\delta\le C\).
If \(W\ge d\), the stated \(N\) gives \(D\delta\le2\log 2\) and support through \(\lfloor W\rfloor\), so the unweighted sum dominates the finite weighted sum.

### Theorem 3 and the transform

Here the original hypotheses on \(F\) suffice without the tower.
The two Poisson radii cost \(u/2\) per root of \(F\) and \(v/2\) per unit of cyclotomic degree in the pointwise upper bound.
The potential of \(\lambda\) has an absolutely convergent series, including at \(u=0\) under the stated exclusion of circle roots.
The mixed integral is the negative Fourier scalar product, giving the square completion for every finite-energy competitor.
Infinite energy gives value \(-\infty\) since \(\phi_t\) is bounded above.

The diagonal cyclotomic sum is \(B_v\sum_q\varphi(q)t_q^2\).
Within each order the distinct ordered pairs give minus the log absolute discriminant times \(t_q^2\), including zero contribution in degree one.
Between different orders both orientations give nonpositive sums by the two absolute resultants.
The radial error is at most \(vT^2\) since the weights are nonnegative.
The mixed term is \(2\sum_q t_q A_q\) by conjugation symmetry, so substitution of (13) gives the net term \(-G/B_v\).
This establishes (16) independently of the mass restriction, and (14) follows for \(T<W\).
When \(F\) has no circle roots, \(D\sigma-\omega_F\) is positive for sufficiently large \(W\), has mass \(W\) and cancels all positive moments in the square at \(t=0\).
This gives the exact comparison following (15).

For fixed \(K\), only finitely many smooth orders can contribute because \(v_p(r)\le 1+\max_{k\le K}v_p(k)\) is necessary at each prime \(p\le K\).
At different valuations the local sum in (18) is \(p^{\min(v_p(k),v_p(l))}\) minus the same number.
At a common valuation \(h\) it is \(p^h+p^{2h}/\varphi(p^{h+1})=p^h/(1-1/p)\).
The primes through \(K\) distinguish all the indices, so the diagonal is \(kZ_K\), including \(K=1\) by the empty product.

For rough orders the squarefree restriction gives the sum of the two signs.
After removing the harmonic convolution, the absolute sums of the nonconstant local coefficients for \(p>K\) are \(2/(p(p-1))\).
The product at one is \(1/Z_K\), and the harmonic sums divided by \(\log X\) are bounded by two for \(X\ge e\) and tend to one at each fixed divisor.
For the signed difference, removing the convolution with \(\mu_{\rm M}(l)/l\) gives the absolute tail \(1/(p-1)^2\) at each such prime.
The remaining finitely many local series are absolutely summable in both cases.
The floor identity gives a bound of two for the partial Möbius harmonic sums, so the signed difference is \(O_K(1)\).
This proves (19) with the factor \(1/2\).
For each smooth part \(r\), a nonzero inner sum selects exactly one sign, whereas a zero sum contributes nothing.
Since \(\log(X/r)/\log X\to1\) for each of the finitely many relevant \(r\), (18) yields (17) with the factor \(k/k^2=1/k\).

For fixed \(F\) without circle roots, the reflected moments decay geometrically and cannot all vanish since the reflected product has degree \(d\).
The gcd bound controls the truncation uniformly in \(q\), and the square of the negative part is Lipschitz with constant \(2\sum_k|S_k|\) on the required interval.
The bound for \(\sum_{q\le X}q/\varphi(q)\) gives a bounded contribution to \(\sum 1/\varphi(q)\) on each dyadic interval.
After division by \(\log W\), the damping error vanishes first at fixed \(K\) as \(W\to\infty\), then the tail vanishes as \(K\to\infty\).
Thus \(G/\log W\to E_0/2\), and \(B_v=2\log W+O(1)\) gives \(G/B_v\to E_0/4\).
In (20) the bound \(\sum_{q\le X}\varphi(q)\le X^2\) gives \(T/W=O_F(1/\sqrt{\log W})\).
Multiplying (14) by \(2W\) gives \(2W(H(t)-m)\le T/W+(E_0-G/B_v+(T/W)^2)/(1-T/W)\), so the limit superior is at most \(3E_0/4\).

For \(r_0>0\) circle roots only the \(r_0\) circle diagonals diverge since those roots are distinct and every off-circle reflected modulus is less than one.
With \(u=1/W\) this gives \(E_u=r_0\log W+O_F(1)\).
Using (20) at \(X=\sqrt W\) in (16) gives \(G(1-vW/B_v)\le B_v E_u\) before assuming \(T<W\).
The factor tends to one, so \(T=O_F(\sqrt W)\) and (14) applies eventually.
The geometric tail estimate used to deduce (15) is unavailable in this case.

### Source coverage and limits

I found the recorded source evidence sufficient for the uses below.
I checked the local proofs and applicability of the cited results, using the existing inspections for external statements and attributions without a new audit of the originals.
For the finite majorant, R1122 identifies Carneiro and Vaaler, arXiv:0809.4050v1, page 9, Theorem 1.5, (1.47)–(1.50), at degree \(N-1\).
The disk extension and its exact coefficients follow from C909 v1.
The attribution questions in R2076 and R2081 are addressed in the respective v254 and v259 decisions.
For C147 versions 225, 229, 254, 255, 258, 259 and 260, the recorded review digests match prefixes of the current files before the appended decisions.
I used prior independent findings only for the unchanged inputs specified below.

The strict allowance and energy normalization coincide in v259 and v260, so \(b_F(W)-m=\int_W^\infty E(\rho_v)\,dv/2\) uses the optimal arithmetic probability at each \(v\).
The equilibrium measure for a prescription has mass \(W-T\) and supplies no identification with that optimizer.
The common weight in Theorem 2 also differs from the two independent smoothing scales in (13).
The lower bounds do not extend by taking an infimum over arbitrary irreducibles, and the fixed-polynomial upper estimate supplies no uniform construction on shrinking records.
This independent key-step review makes no adoption or completion decision and establishes neither alternative of the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v265.md#origin) | Mathematical aim and comparison with earlier powers, excluding strategy and development history. |
| [Finding](#finding) | [Setup](../../claims/Yin_C_G0147_v265.md#statement) | All initial hypotheses, moments, strict degree and lattice limit, real prescriptions, tower assumptions and constants. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v265.md#covolume) | Inequalities (1)–(2), growing allowance and the unweighted case with positive residual mass. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v265.md#fourier) | Both weights, (3), full allowance, both floor choices, asymptotic constants and the finite unweighted sum. |
| [Finding](#finding) | [Power comparisons](../../claims/Yin_C_G0147_v265.md#proof) | Weighted lists, pushforward, substitution, divisibility, coprimality and both resultant bounds (4)–(5). |
| [Finding](#finding) | [Matrix sum](../../claims/Yin_C_G0147_v265.md#matrix) | Positive semidefinite summation and exact coefficients in (6)–(7). |
| [Finding](#finding) | [Equilibrium](../../claims/Yin_C_G0147_v265.md#equilibrium) | Existence, (8)–(10), mass variation, signs, all root types and shared cyclotomic factors. |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0147_v265.md#images) | Pushforward and rotation potentials, both Gram estimates, comparison at the minimum and (1)–(2). |
| [Finding](#finding) | [Weighted energy](../../claims/Yin_C_G0147_v265.md#projection) | Majorants, monotonicity, separate variation, (11)–(12), overlap, positivity, moment scaling and (3). |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v265.md#upper) | Tower-free domain, (13)–(15), smoothing restrictions and exact unweighted comparison. |
| [Finding](#finding) | [Finite upper estimate](../../claims/Yin_C_G0147_v265.md#upper-proof) | Poisson losses, square completion, discriminants, resultants, weights, (16) and equality for the unweighted choice. |
| [Finding](#finding) | [Ramanujan transform](../../claims/Yin_C_G0147_v265.md#transform) | All real finite inputs in (17), orthogonality (18), both convolutions and signs in (19), including the empty prime product. |
| [Finding](#finding) | [Fixed polynomial](../../claims/Yin_C_G0147_v265.md#fixed) | Positivity, uniform truncation in the order, iterated limits, (20), residual mass and both constants in (15). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v265.md#scope) | Circle roots, integrated energy identity, absence of uniformity and limits for the unrestricted question. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original total logarithmic measure, unrestricted alternatives and separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual scope only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, positive gap or arbitrarily small positive measures and completion boundary. |
| [Finding](#finding) | [Strict allowance](../../claims/Yin_C_G0147_v254.md#statement) | Ceiling convention and allowed primitive factors other than the prescribed polynomial. |
| [Finding](#finding) | [Energy functional](../../claims/Yin_C_G0147_v254.md#energy) | Finite real multiplicities, positive residual mass and sign of the pair integral. |
| [Finding](#finding) | [Price](../../claims/Yin_C_G0147_v254.md#count) | Equation (5) over all finite prescriptions and the upper comparison for the restricted list. |
| [Finding](#finding) | [Covolume](../../claims/Yin_C_G0147_v254.md#vandermonde) | Equation (8) for fixed support and arbitrary approximating powers, Euclidean determinant in the span. |
| [Finding](#finding) | [Variational comparison](../../claims/Yin_C_G0147_v254.md#maximum) | Sublattice comparison at the first price and the direction of the infimum. |
| [Finding](#finding) | [Entry](../../claims/Yin_C_G0147_v258.md#statement) | First dyadic entry and degree convention only. |
| [Finding](#finding) | [Earlier powers](../../claims/Yin_C_G0147_v258.md#volume) | Context for compulsory factors in (2)–(3) only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient contraction in (3) at the prime two. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree-preserving prime powers of a nontorsion unit. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0147_v225.md#proof) | Telescope and norm in (9) at the two shifted indices. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full-degree Vandermonde quotient and monogenic order index in (2)–(3). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0909_v2.md#rotation) | Exact unit product before any frequency truncation, independent of divisibility of a bandwidth. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0147_v255.md#energy) | Extended identity (6) and polarization on bounded densities. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0147_v255.md#proof) | Equation (7), finite active integrals and the contact inequalities for arbitrary fixed prescriptions. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0147_v255.md#density) | Poisson representation, pointwise potential bound and sharp domination by total mass times arclength. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v255.md#derivative) | Continuity including vanished coordinates and derivative (11) of the unnormalized value. |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0147_v255.md#complement) | Rootwise reflected comparison and mixed integral for coprime inputs only. |
| [Finding](#finding) | [Boundary reproduction](../../claims/Yin_C_G0147_v226.md#proof) | Single-root Poisson identity with the integrable radial limit and both sides of the reflected distance comparison. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0909_v1.md#finite-band) | Integral normalization and range for integer bandwidth at least two. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_G0909_v1.md#majorant) | Fourier coefficients, mean and extension from the circle to the closed disk. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0147_v259.md#product) | Diagonal and ordered-pair calculation of (12), with the real weights checked separately here. |
| [Finding](#finding) | [Primitive characters](../../claims/Yin_C_G0147_v10.md#characters) | Multiplicativity, prime-power values and the gcd bound only. |
| [Finding](#finding) | [Divisor sums](../../claims/Yin_C_G0147_v7.md#sampling) | Inclusion-exclusion, bounded Möbius harmonic sums and the mean bound for the reciprocal totient ratio. |
| [Finding](#finding) | [Arithmetic optimizer](../../claims/Yin_C_G0147_v259.md#statement) | Test domain, strict allowance, uniqueness, energy and derivative in (2)–(4). |
| [Finding](#finding) | [Energy equality](../../claims/Yin_C_G0147_v259.md#equality) | Identification of the optimizer and its energy using the reviewed rank alternatives. |
| [Finding](#finding) | [Differentiation](../../claims/Yin_C_G0147_v259.md#continuity) | Continuous dependence and the two secant inequalities for positive allowances. |
| [Finding](#finding) | [Integral identity](../../claims/Yin_C_G0147_v260.md#statement) | Equation (1) for the same total measure and arithmetic tests. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0147_v260.md#proof) | Limit at infinity and integration of the continuous derivative. |
| [Finding](#finding) | [Record criterion](../../claims/Yin_C_G0147_v229.md#records) | Subsequence quantifiers and the outstanding sufficient construction following (8). |
| [Finding](#finding) | [Determinant attribution](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Later identification of the Gram integral raised in R2076. |
| [Finding](#finding) | [Capacity attribution](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) | Later identification of the monic bound raised in R2081. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total natural logarithm with multiplicities and leading term, excluding the height assertion. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, primitive roots, degree and integrality including order one, with irreducibility accepted at statement depth. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions for the root product and multiplicities only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered formula (1.2) with integrable boundary zeros for the circle mean. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk probability and reproduction of continuous harmonic data, with boundary logarithms handled locally. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 discriminant normalization in degree at least two only. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Page 2, (1.7), attribution of the Gram integral in v254. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md#monic) | Lemma 1.14 and Theorem 1.18(a), attribution of v259 (16) only. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent v254 coverage of the strict lattice, prescribed determinant and price, with the original attribution limit. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent v255 coverage of the energy, arbitrary prescriptions, density, variation and reflected distances. |
| [Finding](#finding) | [R2082](Yin_R_G2082_v1.md#finding) | Independent v258 coverage of the entry assumptions and earlier-power comparison only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the congruence and norm bound (9) including prime two. |
| [Finding](#finding) | [R1125](Yin_R_G1125_v1.md#finding) | Independent C909 v2 coverage of the rotation product and order index. |
| [Finding](#finding) | [R1122](Yin_R_G1122_v1.md#finding) | Independent C909 v1 coverage of the disk majorant and recorded Carneiro–Vaaler statement and normalization comparison. |
| [Finding](#finding) | [R1262](Yin_R_G1262_v1.md#finding) | Independent v10 coverage of the prime-power formula and gcd estimate. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Independent v7 coverage of the divisor sums and reciprocal totient bound. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent v259 coverage of the product calculation, energy equality and derivative, with the original attribution limit. |
| [Finding](#finding) | [R2083](Yin_R_G2083_v1.md#finding) | Independent v260 coverage of the fixed allowance, endpoint and integral identity. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of the conditional record application only. |
