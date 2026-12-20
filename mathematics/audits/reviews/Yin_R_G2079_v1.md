---
author: Yin
---

# Independent review of exact and approximate contacts for integral multiples

## Finding

At 2026-12-20T20:36 UTC I found Theorems 1–3, the fixed degree corollary and the quartic application in [C147 v257](../../claims/Yin_C_G0147_v257.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical premise.
The comparison with v247 on line 567 has a one-sided qualification explained below.

I reviewed for Sheng Yin in a separate isolated Codex context with no role in proof development or repair.
I verified SHA-256 `9637C2FE7C078EDF29E0A36FE79E55E040C752FB8B0C6D00430931DFAD6F5404` for the entire 587-line working file before any later decision.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I first examined the candidate and formed initial findings, then checked the mathematical passages of its predecessors.
The excerpt ending the v229 argument also displayed the beginning of its assessment, including its status and reason.
I consulted earlier review findings only after forming my own findings and checked their relationships, bindings and limits against the selected uses.
For all nine predecessors below, the text before the assessment history with LF line endings and one terminal newline matches the digest in the selected review.

### The common sequence and the local variation

The monic reciprocal input is primitive, so the separation argument of v229 applies at every positive \(\lambda\).
Its auxiliary point records the degree cost, and rounding each weight upwards on a fixed list costs \(O(1)\) before division by \(k\), apart from the \(O(\log k)\) loss in passing from the circle supremum to coefficient length.
Subtracting the positive orthant from the compact truncated moment hull gives a closed convex set.
Strict separation would give nonnegative coefficients and a positive objective coefficient because the auxiliary point passes the other tests.
This contradicts the rounded bound after the truncations are removed.
A common weak subsequence of symmetric probabilities passes each fixed lower truncation and then each untruncated test by monotone convergence from a finite upper bound.
This verifies attainment in (1) with both endpoint masses allowed, without using the realization of algebraic orbits.

Admissibility excludes mass at every circle zero of a nonzero integral polynomial and makes each test finite.
Removing all the listed powers leaves an integral cofactor by primitivity, even with nonmonic factors, extra copies of \(F\) or nonunit content.
Its test is nonnegative, and the degree and circle bounds give the convex combination in (12).
The liminf step works because all the tests are nonnegative and the finite list uses one sequence.
For a strict exclusion price at \(\lambda=1\), v246 bounds the additional cost by \(n_A s\log(\mathrm e dD/s)\) at actual normalized order \(s\).
The bound tends uniformly to zero as \(s\downarrow0\) for bounded \(D\) and fixed \(F,A\), so a finite collection of strict increases gives simultaneous positive lower bounds.

Reflection in (11) preserves the leading term \(m(A)\) and counts each linear factor, including a zero root whose reflected term vanishes.
The radial logarithms converge in \(L^1(\sigma)\) at a boundary root by the lower bound \(\log|1-rw|\ge\log|1-w|+\tfrac12\log r\) and the upper bound \(\log2\) for \(|w|=1\).
This permits passage through each fixed bounded Poisson kernel.
For \(|w|\le1\) the same lower comparison makes every root contribution to \(D_t\) nonnegative.

For a finite-valued symmetric choice of time, positive times give bounded densities and time zero leaves the corresponding restriction of \(\nu\) unchanged.
Thus (13) has finite integrals, and division by \(1+\delta\) preserves the tests and restores total mass one.
The extra term on the cost side is \(B_\lambda\delta=(M/2)\int t\,d\nu\), giving exactly the penalty in (2).
First maximizers on finite time sets are symmetric Borel choices.
Including zero makes the increasing maxima nonnegative, and positive rational times suffice by continuity off the zeros and the assigned infinite values at them.
Monotone convergence therefore gives the integral of the pointwise supremum.

At a maximizer, (12) forces contact at every listed factor other than \(F\), and (2) forces the lower semicontinuous nonnegative supremum to vanish on the support.
For a circle root at chord distance \(u>0\), its contribution to \(2D_t\) is \(\log(1+4\sinh^2(t/2)/u^2)\).
At \(t=2u\) the weighted lower bound in (2) is \(s_A\log5/2-Mu\), proving (3).
At \(t=2s_A/M\) it is at least \(s_A\log(2s_A/(\mathrm e Mu))\), and time zero gives the positive part in (4).
The extended values at \(u=0\) agree with the exclusion.

### The strict degree budget

The mean bound and \(C=1\) give \(0<m(F)\le b\le\log\ell(F)\).
At \(\lambda=b/x\), degree alone costs at least \(b\) for \(D\ge x\), including equality, and height costs at least \(b\) on the strict side.
The same sequence with \(D<x,\ h\to b\) approaches this infimum, giving \(M=d+W\).
The mass change is bijective for \(a<1\), and \(a=1\) gives only \(\lambda<b\).
Using \(a\lambda=(1-a)d\tau\) yields \(L(A)=(1-a)J(A)\) and \(b-L(F)=(1-a)(b-H)\).
Division by \(1-a\) therefore gives both attainment in (5) and the claimed loss in (6), with the same chord bounds.

### The family and its multiplicities

For \(K=2^q\ge16\) the symmetric coefficients have unit endpoints and \(F(1)=2K-6\equiv2\bmod4\).
The translates of \(F(X^{2^r})\) for all \(r\ge0\) are monic and reduce to \(X^{d2^r}\) modulo two, so the monic Eisenstein criterion applies throughout.
The extended geometric sum and its derivative give \(2^{1-K}/(1-2^{-K})\) and \(4K2^{-K}/(1-2^{-K})^2\) on the half disk.
The remaining coefficient mass is seven at exponents at least \(d/2\), giving the two stated tail bounds.
The totals are below \(10^{-3}\) and \(10^{-2}\) already at \(K=16\) and decrease thereafter.
The value \(-3378/10^6\) of the quadratic at \(367/1000\) forces a positive root \(\xi\) below that point.
The distance from the negative quadratic root is at least \(\sqrt3/2\) throughout the disk, so every root there has positive real part and approaches the positive quadratic root as \(K\) grows.
For two distinct such roots the divided difference of the quadratic has modulus greater than two, contradicting the derivative bound on the remainder along the segment.
Transitivity on roots would carry any power collision to two distinct roots of modulus \(\xi\), which is impossible.
All positive powers thus retain degree \(d\), and reciprocity gives \(m(F)>\log(1000/367)>1\).

Multiplication by \(1-X^K\) telescopes the main sum.
The two middle exponents are distinct from the four end exponents divisible by \(K\), and the other eight form pairs in four distinct nonzero residue classes.
The length and squared norm are \(4+20=24\) and \(4+40=44\).
Orthogonality and concavity give \(m(F)\le(\log44)/2<2\), and \(1+1/K<\log24<4\) gives the cost bound.

At every \(K\)-th root the two conjugate pairs in the displayed evaluation of \(F\) have real sum at most four, giving \(F(\beta)\ge2K-6\).
The difference of squares and the translated monic tests give exactly \(q+1\) distinct factors of \(Y=X^K-1\).
For \(r=ks\) maximal, some factor \(Q\) is absent from \(V\), so the coefficient of order \(r\) at every root of \(Q\) uses the derivative of the entire \(Y\), with modulus \(K\).
The product of the residual values has modulus at least one, including for constant \(V\).
Taking geometric means gives \(\ell(G)\binom Nr\ge(2K-6)^kK^r\) without a factorial.
At \(r=0\) this covers every single exclusion, joint avoidance and the odd resultant restriction, since the latter excludes \(X-1\).
The bound is strict over \(\log24\) even at \(K=16\), and \(C=1,\ k=1\) gives the upper price with \(\ell(F)=2K+10\).

For \(r>0\), the binomial bound divided by \(K^r\) costs at most \((\mathrm e KD/s)^r\), giving (8).
On \([0,1]\) the correction \(s\log(4\mathrm e/s)\) is increasing and \(2-6/K\ge13/8\), giving \((1-s)\log K\le4+\log(32\mathrm e/13)<6\).
Larger \(s\) already satisfies the bound, and \(\log4096>8\) suffices for the quarter estimate.
Even when this numerical lower bound is nonpositive the strict individual prices give simultaneous positive orders at each fixed input.
Theorem 1 and factorization of \(X^{2^l}-1\) give (9) through both endpoints of the chain of squares.

### Uniformity of the masses

If \(1-a\to0\) along maximizing pairs with \(K\to\infty\), the bound from \(G_0\) tends to one, contradicting the fixed lower bound \(\log(1000/367)>1\).
For the other endpoint I checked the adaptation of v225 to arbitrary bounded conjugation-invariant probability densities with the unrestricted lower tests.
The radial \(L^1\) limit gives uniform convergence of their potentials, with \(J\) the negative sum over positive frequencies counted once.
For \(s=N+1\) and radius \(\exp(-1/s)\), the removed diagonal and radial error cost \(O(s\log(2s))\), leaving \(\limsup\log\Delta_N/(Ns)\le-J/2\).
Conjugation symmetry bounds the maximal real row determinant by the complex maximum.
Row replacement bounds all expansion coefficients by one and the half box of volume \(2^s>1\) supplies a nonzero lattice difference.
The resulting polynomial of degree at most \(N\) passes the test even if divisible by \(F\).
After division by \(N\), the integrated upper bound has upper limit at most \(J/2\) and the lower bound is \(-\tau\).
Only this last bound uses the charge, so the argument gives \(-J\le2\tau\) without the other tests or density restriction of the optimization in v225.

Poisson smoothing adds at most \(t/2\) to the probability charge and multiplies moment \(n\ge1\) by \(e^{-tn}\).
Monotone convergence as \(t\downarrow0\) gives the full sum bound, and scaling by \((1-a)^2\) with \(\tau=a/(d(1-a))\) gives (14).
The zero measure handles \(a=1\), and at \(a=0\) the vanishing moments force arclength.

If \(a\to0\), the pushed masses tend to one and each fixed nontrivial character has eventually nonzero frequency \(p_1+Kp_2+K^2p_3/2=O_p(d)\).
Its squared moment tends to zero by (14), giving weak convergence to Haar probability by uniform trigonometric approximation.
Away from \(v=0\), the quotient \((1+e^{iv})/(1-e^{iv})=i\cot(v/2)\) gives the asserted real formula for \(f_0\).
At the indicated point its value is zero and its \(w\)-derivative is \(8\sin(\arccos(1/4))>0\).
For fixed sufficiently small \(0<c<\log5/(2\log24)\) the two signs persist on one open neighborhood for all large \(K\) since the first two displacements tend to zero.
The entire segment avoids the pole and is traced by the angle changes between \(-c/d\) and \(c/d\).
A zero on it has chord distance at most \(c/d<\log5/(2dB)\), so (3) makes the neighborhood null for every such image measure.
A nonzero nonnegative continuous function supported there contradicts the Haar limit.
These two sequential contradictions are uniform over all maximizing pairs as \(K\to\infty\).

### Approximation with prescribed equalities

For \(0<a<1\), both \(c=a\lambda/d\) and \(b_0=1-a\) are positive.
Smoothing loses at most \(b_0u n_A/2\), so mixing with uniform mass leaves a margin of at least \(\epsilon c n_A/2+\epsilon b_0m(A)\) under \(b_0u\le\epsilon c\).
For each fixed integral test the smoothing inequality gives the lower limit, while continuous lower truncations majorize the logarithm and give the upper limit under weak convergence.
Thus this first step preserves the limiting logarithmic integrals even for singular initial measures.

Each reflected orbit average is a symmetric probability with a positive analytic density for fixed \(r<1\).
Exponential moment decay gives the same regularity for the smoothing of the finite initial measure.
In (16) replacing radius one by \(r\) costs at most \(n_A|\log r|/2\) after division by \(n_i\).
A singular pair at radius one would be a common circle root, impossible for distinct primitive irreducibles.
On the same side of the circle the reflected difference has modulus \(|\beta-\gamma|/(\max(1,|\beta|)\max(1,|\gamma|))\), and the disk identity bounds this by \(|1-\bar u_\beta u_\gamma|\).
Across the circle the latter expression equals the normalized distance.
The sum of the log distances after normalization is \(\log|\operatorname{Res}(A,P_i)|-n_i m(A)-n_A m(P_i)\), with both leading coefficients included.
The nonzero integer resultant gives (16) uniformly over all other irreducibles, and the finite sum has a finite limit for each fixed one.
This uses the distance inequality alone from v229 and permits circle roots of \(P_i\).

At fixed \(\epsilon,u\), precisely \(b_i\) diagonal pairs are singular because the roots are simple.
Dividing \(T\) by \(-\log(1-r)\) thus gives the invertible diagonal limit with entries \(b_i/n_i>0\).
The right side is strictly positive by (15), so the scaled solution converges to a strictly positive vector and the unscaled entries tend to zero from above.
Both inequalities in (17) hold for one sufficiently large \(r<1\) for the fixed finite list.
The correction preserves mass and symmetry, leaves a uniform component of at least \(\epsilon b_0/2\), and subtracts exactly \(Tt\) from the listed tests.
For every unlisted irreducible the two coefficients multiplying \(n_A\) and \(m(A)\) in the final lower bound are nonnegative by (17).
Additivity and the nonnegative content term extend this to all integral tests.

Taking \(r\to1\) after each choice of \(\epsilon,u\) makes the variation at most \(2\sum_i t_i\to0\).
The finite off-list limits give convergence of each fixed unlisted logarithmic integral, including the objective, without requiring uniformity over the polynomials.
The empty list needs only smoothing.
This proves the unchanged supremum at each interior \(a\).
For the unrestricted supremum, convex mixing with \((1/2,\sigma/2)\) first approximates an endpoint optimizer by admissible interior pairs, and the objective error in the subsequent approximation can tend to zero along that sequence.

### Examples, comparison and limits

For the quartic, \(u=(1+\sqrt{13})/2\) has degree two and the discriminant \(u^2-4\) of \(X^2-uX+1\) has a negative conjugate in the real quadratic field, so the exterior root has degree four.
The unique exterior conjugate remains simple after powering and the equal embedding multiplicities force degree four for every power.
The other trace gives two circle conjugates, and the bounds on the exterior root of the squared list in v216 give \(1<2\log\alpha<2\).
Consequently the positive measures \(2^i\log\alpha\) distinguish the minima and \(j=1\) is the only first entry.
For \(j\ge1\), \(B>1\) excludes \(a=1\), and (14) with (3) excludes \(a=0\).
Positive density violates the support restriction at a circle root of \(F\), so the approximants with all earlier contacts at the same mass are strictly suboptimal.

The earlier multiples \((1-X)F\) have lengths at most \(20\) and \(128\), respectively, with \(F(1)=2,4\) and growing restricted costs at two.
The phrase “stays bounded” on line 567 holds as an upper bound in the sense of the cited inequalities.
In v245 the competitors exclude \(F\), whereas v247 includes \(Q=\pm F\) with value \(-\infty\), so a finite two-sided bound over the latter domain would be false.
This qualification affects only the comparison.
The respective substitutions rule out a first same-degree preimage in v245 and a second one for either sign in v247.
In v250 the odd \(K\) gives \(Y_K(1)=K\) odd and the nontrivial factors are allowed at two, with the mixed log resultants weighted as in its (7).
Here all factors reduce to positive powers of \(X-1\) and share that root with \(F\) modulo two.
The v255 bounds concern \(w\rho_s\) at \(s>b\), with density at most \(d+W\) and the two stated angular exclusions for positive prescribed weights.
No density bound for the maximizing pairs in (1) or (5) follows from that comparison.

For the specified degree-preserving dyadic tower the powered lists give \(m(P_i)<1\) before the first entry.
The congruence modulo \(2^{i+1}\) and the norm at a root of \(P_i\) give the factor \(d(i+1)\log2\) in the log resultant lower bound.
At zero cofactor order the upper bound after division by \(kd\) is \(h+Dm(P_i)\), yielding the stated individual price.
It is at least \(j\log2/4\) throughout \(j/2\le i<j\), so \(B=o(j)\) gives strict increases at all those levels eventually.
Only a finite list at each fixed input is needed for simultaneous contacts.
Theorem 3 concerns the supremum for prescribed factors with circle roots and makes no assertion of attainment or uniformity in a growing list.
The cyclotomic chain of (7) permits degree drops, while the dyadic preimages of its \(F\) have higher degree.
On shrinking strict records v229 (8) bounds \(Dh\) below by \((j+1)\log2/(6+\log2)\), and \(\max(D,h)^2\ge Dh\) gives the cited necessary order for \(B\).

### Source coverage and scope

I found the recorded source evidence adequate for the uses below.
I checked the cited statements and limits in the local source records and the adaptations in the proof, without a new audit of the original publications.
The finite coefficient norm identity uses only orthogonality of monomials, and the volume argument is supplied in the cited proof.
The strategy link supplies context only and I did not consult it.
This independent key-step review gives no Claim adoption or Task completion decision.
Neither a degree-independent positive gap nor arbitrarily small positive total logarithmic Mahler measures for the unrestricted polynomial problem follow here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total log measure, both alternatives and the separate review duties. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual scope and its unchanged objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integral polynomials with leading coefficient and multiplicities, including constants, without degree normalization. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v257.md#origin) | Mathematical question and links to the fixed inputs only, excluding strategy history. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v257.md#statement) | Definitions, attainment in (1), common sequence, every admissible pair, support and constants (2)–(4), and strict exclusions. |
| [Finding](#finding) | [Corollary](../../claims/Yin_C_G0147_v257.md#fixed-width) | Strict degree allowance, all probability tests, attainment, (5)–(6) and both consequences. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v257.md#family) | All parameters in (7), degrees, powers, both costs, multiplicities (8), contacts (9) and asymptotic uniformity. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v257.md#approximation) | Fixed interior mass, arbitrary finite list, exact equalities, convergence and both suprema in and after (10). |
| [Finding](#finding) | [Local variation](../../claims/Yin_C_G0147_v257.md#proof) | All steps of (11)–(13), normalization, Borel selection, limiting supremum and both chord estimates. |
| [Finding](#finding) | [Fixed allowance proof](../../claims/Yin_C_G0147_v257.md#fixed-proof) | Boundary at the degree threshold, common sequence and rescaling of the loss and maximizers. |
| [Finding](#finding) | [Polynomial construction](../../claims/Yin_C_G0147_v257.md#family-proof) | Eisenstein, disk bounds, power collisions, reciprocal root, length and squared norm of the witness. |
| [Finding](#finding) | [Product multiplicity](../../claims/Yin_C_G0147_v257.md#common-factor) | Complete factor list, first nonzero coefficient, resultants, all exclusions, constants and simultaneous contacts. |
| [Finding](#finding) | [Uniform mass bounds](../../claims/Yin_C_G0147_v257.md#masses) | Both endpoints, adaptation and scaling of (14), moving frequencies, fixed neighborhood and support contradiction. |
| [Finding](#finding) | [Initial smoothing](../../claims/Yin_C_G0147_v257.md#approximation-proof) | Margin (15), weak limit and singular logarithmic integrals. |
| [Finding](#finding) | [Orbit averages](../../claims/Yin_C_G0147_v257.md#orbit-tests) | Analyticity, all root positions, nonmonic resultant, uniform lower bound (16) and individual finite limits. |
| [Finding](#finding) | [Simultaneous equalities](../../claims/Yin_C_G0147_v257.md#contact-system) | Diagonal limit, positivity, (17), admissibility, convergence, empty list and approximation of endpoint optima. |
| [Finding](#finding) | [Quartic application](../../claims/Yin_C_G0147_v257.md#quartic) | Degree persistence, first entry, interior masses and strict suboptimality of the approximants. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0147_v257.md#comparison) | Earlier examples with the qualification on line 567, density and angular bounds, conditional tower implications and record limitation. |
| [Finding](#finding) | [v229 (1) and (3)](../../claims/Yin_C_G0147_v229.md#statement) | Primitive input, positive price, coefficient cost and all tests including endpoint masses. |
| [Finding](#finding) | [v229 separation](../../claims/Yin_C_G0147_v229.md#dual) | Upward rounding, isolated point, separation and weak limiting argument for (1). |
| [Finding](#finding) | [v229 (6)](../../claims/Yin_C_G0147_v229.md#upper) | Reflected expansion, distance comparison and both leading coefficients, using only the pairwise inequality for the extension to circle roots. |
| [Finding](#finding) | [v229 smoothing](../../claims/Yin_C_G0147_v229.md#source) | Single radial comparison only, with no orbit realization input. |
| [Finding](#finding) | [v229 (8)](../../claims/Yin_C_G0147_v229.md#records) | Product lower bound at the first dyadic crossing on shrinking strict records. |
| [Finding](#finding) | [v246 degree budget](../../claims/Yin_C_G0147_v246.md#statement) | Integral multiples and the strict degree constraint. |
| [Finding](#finding) | [v246 (5)–(6)](../../claims/Yin_C_G0147_v246.md#multiplicity) | Removal error at fixed inputs and the price of an earlier level. |
| [Finding](#finding) | [v246 removal](../../claims/Yin_C_G0147_v246.md#division) | Division at inner, outer and boundary roots and uniform vanishing for bounded degree charges. |
| [Finding](#finding) | [v246 earlier minima](../../claims/Yin_C_G0147_v246.md#tower) | Power congruence, resultant and zero-order case for all preceding levels. |
| [Finding](#finding) | [v225 (14)](../../claims/Yin_C_G0147_v225.md#energy) | Integrable radial limit, bounded density, uniform potentials and negative energy with positive frequencies counted once. |
| [Finding](#finding) | [v225 (15)](../../claims/Yin_C_G0147_v225.md#direct-energy) | Determinant bound, real rows, lattice difference and identification of the only step using the charge. |
| [Finding](#finding) | [v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree-preserving unit tower and the coefficient six at two in the record comparison. |
| [Finding](#finding) | [v225 determinant](../../claims/Yin_C_G0147_v225.md#proof) | Congruence (9), integral norm, cancellation and the tower inequality behind the two comparisons. |
| [Finding](#finding) | [v245 polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive division, resultant determinant, multiplicativity, nonvanishing and reduction modulo two. |
| [Finding](#finding) | [C933 v8 quartic](../../claims/Yin_C_G0933_v8.md#example) | Trace field, irreducibility, circle pair and persistence of degree only. |
| [Finding](#finding) | [v216 first entry](../../claims/Yin_C_G0147_v216.md#quartic) | Trace of the square and bounds for its unique exterior root only. |
| [Finding](#finding) | [v245 comparison](../../claims/Yin_C_G0147_v245.md#example) | Length bound, individual coprime tests, value at one and growth at two. |
| [Finding](#finding) | [v245 depth](../../claims/Yin_C_G0147_v245.md#limits) | Irreducible dyadic substitutions and absence of a same-degree ancestor. |
| [Finding](#finding) | [v247 comparison](../../claims/Yin_C_G0147_v247.md#statement) | Second short multiple, value at one, growing price and one-sided resultant bound including the zero convention. |
| [Finding](#finding) | [v247 depth](../../claims/Yin_C_G0147_v247.md#limits) | One same-degree squaring and both signs for the second preimage. |
| [Finding](#finding) | [v250 family](../../claims/Yin_C_G0147_v250.md#statement) | Odd exponent and the excluded linear factor in the comparison. |
| [Finding](#finding) | [v250 (7)](../../claims/Yin_C_G0147_v250.md#multiplicities) | Allowed factors at two and their weighted mixed contribution at fixed degree budget. |
| [Finding](#finding) | [v250 coefficient method](../../claims/Yin_C_G0147_v250.md#lower) | First nonvanishing coefficient of the entire common divisor, with the new derivative checked in v257. |
| [Finding](#finding) | [v255 (5)](../../claims/Yin_C_G0147_v255.md#two-sided) | Scaled density and the two angular radii above the threshold, for comparison only. |
| [Finding](#finding) | [v255 support](../../claims/Yin_C_G0147_v255.md#density) | Equilibrium measure, arc bound and density limit, with no transfer of this assertion to v257. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1 for the one-variable total log mean, leading coefficient and multiplicities, excluding the height convention. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered (1.2) after removing zero roots, including integrable boundary zeros with the recorded display limitation. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit mass and continuous harmonic reproduction on pp. 12–15, with singular limits verified separately. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 in its monic form for the translated polynomials at two. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions for the absolute root product, including both leading coefficients, with no congruence theorem used. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1, Example 2.20 for a point and a nonempty closed convex set in the finite-dimensional step of v229. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2 as attribution for strict volume only, with the argument checked in v225. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 maximum, distance and radial estimates, and the conditional lower bound on records. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 fixed-input division and individual dyadic estimates. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 radial limit, determinant construction, charge use and tower estimates on their original inputs. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of v245 primitive factorization, resultant facts, example and depth limit. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent coverage of C933 v8 quartic irreducibility and power degrees. |
| [Finding](#finding) | [R1845](Yin_R_G1845_v1.md#finding) | Independent coverage of v216 quartic and first window entry. |
| [Finding](#finding) | [R2067](Yin_R_G2067_v1.md#finding) | Independent coverage of v247 prime price, one-sided normalized bound and both preimage signs. |
| [Finding](#finding) | [R2071](Yin_R_G2071_v1.md#finding) | Independent coverage of v250 allowed factors, common derivative and weighted mixed term. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 equilibrium density and angular exclusions above the threshold. |
