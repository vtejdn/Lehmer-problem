---
author: Yin
---

# Absolute length for a weighted three-term relation

<a id="finding"></a>
## Independent review of C345 v1033

At 2026-12-29T08:33 UTC I found the full statement and argument of [C345 v1033](../../claims/Yin_C_G0345_v1033.md#statement) valid at SHA-256 `449DE6E0ACF8F0F0E23442F1209B372396F334223F7E5897A5BDCBEF1E6CA539`.
Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical texts before consulting the inputs' assessments, source records or earlier reviews.
I received no development discussion or defense.

The conclusions hold for fixed nonzero signed integers \(a,b,c\) and on each subsequence satisfying the stated order condition.
The absolute length bound is for the pair in (3) before cancellation and is independent even of the weights, the rank and the original denominator.
The normalization in (5) permits further selection.
At infinite order the conclusion concerns the specialized triple after division by its common gcd.
For comparison, in v1030 one may fix the sign \(p_i=p\) on a subsequence and replace its \(B_i,H\) by \(-p B_i,pH\).
Agreement gives the new leading coefficient one, and the weights here become \((a,b,c)=(1,p,1)\).
The new setting also allows \(b_i=0\).

### Agreement and the exact case

Evaluation at zero gives \(a=c\) at positive order and \(a=b+c\) at order zero.
The two discrepancies differ by a nonzero constant factor.
For any fixed exponent of \(H^\dagger\), its index is eventually below \(K_i\) since it is \(O_v(N_i)\).
Only a fixed finite set of points of the two supports can have this index, and (1) separates them eventually.
Thus comparison with \(Q_i g_i\) proves integrality coefficient by coefficient.
This requires no simultaneous separation of an infinite support.
In each sufficiently late grading the positive degrees of \(Q-1\) and finite fibers justify both integral expansions by geometric division.

Under exact agreement, a gcd of \(A_i,B_i\) with constant one divides \(C_i\) over the rationals and then integrally by primitivity.
The three nonzero weights make any common factor of two reduced entries divide the third over the rationals.
A nonzero interior denominator root would therefore give a pole, and the two omissions exclude such roots of the reduced numerators.
The three first coefficients remain one, so centered Jensen after monomial removal gives conclusion 2 even with circle roots.

### Where the weights cancel

Fixing one term of \(H\) and separating the finite range up to its index gives \(b_i=O(N_i)\) by agreement.
Thus \(K=K_i>2b_i\) eventually on the finite branch.
The minors of the weighted rows in order \(12,13,23\) are \(D,D,-D\), with \(D=-ab(AF_i-B)\).
Every unweighted minor consequently has order \(K\) and the same zeros away from zero.
Its own first coefficient is a nonzero integer, including for the two minors involving \(G_i\).
This gives a lower bound independent of any ratio of the weights.
After division by the initial monomial and dilation, both paired constants equal one and the difference has order \(K-r_j-r_k>K/2\), with leading modulus at least \(e^{-1}\).

The quotients on the cylinder are unchanged by removing the common column factors and monomials.
For the local estimate the weighted rows satisfy the sum relation, so the row quotients use the targets \(0,\infty,-1\) and the cross quotients use \(0,\infty,1\).
Normalizing both rows on the enlarged disk and bounding their Green potentials gives one cross area controlled by the row zeros and a constant.
Only two determinant counts remain in (9) of C917 v20.
The normalized pair means use the unweighted constants throughout the radial argument.
Common atoms and disks meeting row zeros cost \(O(\mu_i)\) by dilation and Jensen.
Power substitution preserves weighted counts and \(Ks\) at corresponding depths.
The two disk averaging factors for the area and determinant tend to one, and only row costs need enlargement by 64.

At depth \(t>16/K\) the sum of the mean losses is at most \(W(s)\).
The exceptional fraction away from nearby zeros is bounded by \(\min(1,16W(s)/(Kt))\), whose integral against \(dt/t\) costs \(O(1+\log(2+W(s)))\).
On the good disks the harmonic loss of \(3Kt/16\) leaves a quotient error \(O(e^{-Kt/4})\), giving integrable area by the derivative estimate.
Jensen on the three differences at half depth adds at most \(\log 2+1/2+1\) and divides the next height by three.
The resulting coefficient can be made smaller than \(3/4\) before absorbing \(W(s)/8\).
Dilation gives finite \(W(0)\) for each input, so the remainder vanishes before uniform geometric summation.

For the product inequality let \(d\) be the smallest weight modulus and omit a column attaining it.
The two row maxima gain at least \(d^2\) together, while the squared minor gains \((|abc|/d)^2\).
Their product exactly accounts for the factor \(|abc|^2\) on the three cross maxima.
At radius \(e^{-2/K}\) the chosen unweighted minor has mean log modulus at least \(-2\).
Restoring monomials cannot increase the cross means, giving (6) with both summands nonnegative.

### Short presentation and integral reduction

Since \(\inf_i N_i>0\), the finite orders tend to infinity and \(j_i=\lfloor K_i/2\rfloor\) is eventually positive.
The inequality \(1/j_i\ge2/K_i\) gives the required height by monotonicity.
The local estimate of C147 v319 needs only this joint height and \(A_i(0)\ne0\).
An absolute bound on the box size and the coefficients bounds total length regardless of generator sizes.
Division by \(A_i\), agreement through \(j_i<K_i\) and multiplication by \(Q_i\) give (7).
Only \(M_i,D_i\) enter the length count.

There are countably many tests on finitely many positions, with at most one eventual lattice representative per position by (1).
The constant of \(D_i\) survives.
At \(e_i(w)\) the nonnegative indices in \(D_i\) restrict possible terms of \(H\) to a fixed finite set.
The tests for \(w-v\) therefore recover every contribution to (3), also when \(e_i(w)<0\) and the coefficient must vanish.
The other side uses just the finite support of \(Q\).
Specializing the identity is legitimate by finite fibers, and the surviving constant together with \(F_i\ne0\) gives \(P_*\ne0\).

In rank zero, agreement forces \(F=G=1\) and \(b_i=0\) eventually.
In positive rank, (1) makes \(e_i\ne0\) eventually and finite selection fixes the minimizing exponent of the reduced denominator.
In this grading \(d\) now denotes the positive generator of \(e_i(\Gamma)\).
Cancellation is legitimate in the domain \(R((x))\).
Intersecting \(R[[x]]\) with the Laurent polynomials gives \(P'\in R[x]\), and intersecting it with \((R\otimes\mathbb Q)[x]\) gives \(T'\in R[x]\) from \(Q'G\).
In particular divisibility by \(c\) follows after cancellation without a coprimality assumption on the weights.
The zero fiber gives \(G(0)=1\) in this grading, and separation on \(P'\) gives the stated monomial coefficient in degree \(b_i/d\), including degree zero.

Gauss's lemma transfers any positive-degree common divisor over the fraction field to a primitive one, which survives inversion since \(x\nmid Q'\).
Thus polynomial Bézout over the field gives (9) after clearing denominators.
For a prime divisor of \(h\), a zero reduction of \(Q'\) would also annihilate \(P'\) by (8).
Its nonzero reduction instead has positive order, forcing the constant \(D\) and then \(S\) to vanish modulo that prime.
Dividing both and repeating contradicts finite divisibility of a nonzero coefficient of \(D\), so \(h=1\).

The exceptional kernel phases with \(D(\eta)=0\) are null by logarithmic integrability.
At the other phases a nonzero interior root of \(Q'\) would also annihilate \(P'\) by taking a \(d\)-th root and using the holomorphic identity.
Both omissions now apply, and all initial coefficients have modulus one.
Jensen and Fubini in split coordinates give (4).
For each late separating direction, Jensen from both ends forces unit extreme coefficients and circle roots almost everywhere after monomial removal.
A root off the circle persists on a phase neighborhood by strict boundary comparison, proving the conclusion even at exceptional phases.
This gives (5) with unchanged orders, and (1) gives \(\|e_i\|/K_i\to0\).

### The two applications

The cone in (10) is additive and locally finite by weight.
The reciprocal Fourier identity in v1030 applies to each correction separately by absolute geometric expansion at large depth and holomorphic continuation, using compactness of the phase torus on compact subsets of the half-plane.
At radius \(e^{-r}\), taking \(s=rN_i/4\) leaves the summable bound proportional to \(e^{-rN_i\delta\|v\|_1/4}\) for the series and inverse.
The fixed slow support gives \(b_i=o(N_i)\), and only restriction of characters to the subgroup is needed.
Its own separating directions suffice without saturation, and rank zero is immediate.
The finitely many translates have nonnegative initial indices, preserving finite fibers and the uniform finite set through \(LN_i\) even at \(b_i=0\).
The unit correction constants preserve the initial terms, and (10) gives \(H^\dagger=TV\).

At the first positive order the initial coefficient of \(A_i-C_i=\kappa B_i\) forces \(\kappa=b/a\) to be a nonzero integer.
The signed coordinate change makes the limiting coordinates positive, with the adjugate preserving integrality and separation.
Scale and order acquire the same factor \(l\).
Fixing a minimizing exponent gives \(b_i/N_i\to\beta>0\) and the gap in the cleared least part.
Comparison with \((1,0,1)\) uses determinant \(\kappa B_i\) and costs \(\mu_i+\log|\kappa|\).
The additional cost of removing \(z^{b_i}\) is bounded at depth \(\tau/N_i\), and monotonicity covers \(N_i/\tau<1\).
Dependence on \(\kappa\) here affects convergence only.

For the first logarithm the constants are one, \(m(C_i)+m(A_i)\to0\), and the ratio agrees with \(1-\kappa H_i\) through every fixed multiple of \(N_i\) eventually.
The coefficient estimate and exponentiation give polydisk convergence and the first omission.
On translated disks the two errors have the required respective orders \(K_i\) and at least \(c_0N_i\).
At exact indices the first error vanishes and one may use any finite logarithmic cutoff growing faster than \(N_i\).
The height bound controls the common denominator and the excluded angles cost \(O(\mu_i)\) on either scale.
The tied terms therefore admit the successive smaller scales of v1026, ending at the unit leading monomial.
The resulting zero measure of \(P\) and full multiplicity division apply to \(H\) itself.
The second logarithm uses \(B_i^\flat/(A_ip_i)\), with unit constants, zero additional measure and agreement through every degree below \(K_i-b_i\).
The strict cone and coefficient bound give absolute convergence at every phase for all sufficiently late substitutions.
The least part has no punctured disk zeros, giving the other omission.
Every original phase lifts by the invertible real transpose and every nonzero disk point has an \(l\)-th root.
Since the selection works inside every subsequence, both omissions hold for all sufficiently late indices.

### Evidence and limits

I matched all six input claims below to the digests of their selected independent reviews using the text before assessment history with LF endings and one final LF.
I used the unchanged findings for the indicated underlying estimates and checked their applicability and the weighted changes above.
I accepted the recorded source evidence for the measure convention, centered Jensen, primitive products, polynomial Bézout, strict disk comparison and the Poisson formula.
For the three-value area estimate and disk potentials I used the source inspections in R1514 at the normalization and disk hypotheses of C917 v20.
I found no outstanding source issue at these interfaces.
I did not reopen the original publications, repeat the full Gaussian shift proof or review unrelated applications in the input claims.
This review does not establish extraction of the next series, a strict cone at subsequent scales, the original three-term relation from a general polynomial or completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted relation](../../claims/Yin_C_G0345_v1033.md#statement) | All hypotheses, (1)–(5), order alternatives, integral expansions, absolute length and exact agreement. |
| [Finding](#finding) | [Unscaled comparison](../../claims/Yin_C_G0345_v1033.md#comparison) | Weighted minors, normalized pairs, disk integration, contraction and the weight cancellation in (6). |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0345_v1033.md#lifting) | Truncation, (7), diagonal tests, coefficient identity and nonzero numerator and denominator. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v1033.md#reduction) | Rank zero, (8)–(9), third polynomial, prime descent, general and exceptional phases and orders. |
| [Finding](#finding) | [Slow subgroup](../../claims/Yin_C_G0345_v1033.md#slow) | All hypotheses of (10), subgroup, reciprocal, convergence, fibers, initial terms and both branches. |
| [Finding](#finding) | [Positive order](../../claims/Yin_C_G0345_v1033.md#first) | Integral ratio, coordinates, heights, both logarithms, all tied scales, division, exact orders, phase descent and limits. |
| [Finding](#finding) | [Earlier model](../../claims/Yin_C_G0345_v1030.md#statement) | Comparison of the sign, initial order, hypotheses, subselections, length and exact branch. |
| [Finding](#finding) | [Diagonal selection](../../claims/Yin_C_G0345_v1030.md#lifting) | Clearing the denominator, retaining positions and testing lattice coefficients. |
| [Finding](#finding) | [Prime descent](../../claims/Yin_C_G0345_v1030.md#reduction) | Laurent reduction, primitive grading, denominator constant and phase argument. |
| [Finding](#finding) | [Reciprocal](../../claims/Yin_C_G0345_v1030.md#slow) | Fourier identity (10), compactness, convergence of both series and subgroup restriction. |
| [Finding](#finding) | [Initial scale](../../claims/Yin_C_G0345_v1030.md#first) | Change of variables, infinite discrepancies and descent of all phases. |
| [Finding](#finding) | [Radial means](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen convention, minors and counts with and without multiplicity. |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | Spherical normalization, common atoms, disk hypotheses and (6)–(7). |
| [Finding](#finding) | [Local areas](../../claims/Yin_C_G0917_v20.md#local) | Weighted rows, fixed triples, Green potentials and the two counts in (8)–(9). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0917_v20.md#radial) | First alternative of (10), coefficient of the count in (11)–(12) and dependence on the enlargement. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | Central constants, common masses and power substitution in (13)–(14). |
| [Finding](#finding) | [Disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | Area and count weights and limiting factors in (15)–(16). |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Poisson majorants, (17), angular losses, exceptional fraction and area decay. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | Normalized differences, Jensen in (18), averaging and contraction. |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0917_v64.md#separate) | Pointwise product for weighted rows and (2) against a constant row with one zero entry. |
| [Finding](#finding) | [Holomorphic rows](../../claims/Yin_C_G0345_v1024.md#comparison) | Extension of (5) at positive depth, common zeros, leading coefficient loss and contraction. |
| [Finding](#finding) | [Finite presentation](../../claims/Yin_C_G0147_v319.md#local) | Joint height, real normalization, truncation through the first unequal row, denominator and bounds in (2)–(3). |
| [Finding](#finding) | [Initial term](../../claims/Yin_C_G0345_v1026.md#initial) | Minimum, separation, next weight and height in (4)–(5). |
| [Finding](#finding) | [Logarithmic coefficients](../../claims/Yin_C_G0345_v1026.md#coefficients) | Cone, reflected estimate (6)–(7), fixed coefficients and first logarithm. |
| [Finding](#finding) | [Translated disks](../../claims/Yin_C_G0345_v1026.md#disks) | Both scales, errors, angular estimates, zero exclusion and (8). |
| [Finding](#finding) | [Least part](../../claims/Yin_C_G0345_v1026.md#least) | Integrability, successive ties, measure zero and all phases in separating directions. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v1026.md#division) | Full root multiplicity, exponential sum limit and integral divisibility in (9). |
| [Finding](#finding) | [Second logarithm](../../claims/Yin_C_G0345_v1026.md#second) | Strict cone, agreement, height cost, absolute convergence and twisting. |
| [Finding](#finding) | [Dilation](../../claims/Yin_C_G0345_v1026.md#comparison) | Normalized pair means, leading moduli, contraction and (10). |
| [Finding](#finding) | [Signed cone](../../claims/Yin_C_G0345_v1026.md#limits) | Transverse simplex, integral transformation, scale and character separation. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered identity, monomial removal, multiplicities and circle zeros. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, content and primitive divisibility over unique factorization domains. |
| [Finding](#finding) | [Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example, III.3.9 and III.3.11 over the fraction field in (9). |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality, multiplicities and persistence under phase perturbation. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel, harmonic reproduction, loss and harmonic coefficients. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Ahlfors §21 (B₁), finite disk formulations, Cherry–Eremenko §3 and the radial argument in C917 v20. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Integral triples in C917 v64 (2), zero coordinate and pointwise product inequality. |
| [Finding](#finding) | [R2603](Yin_R_G2603_v1.md#finding) | Holomorphic comparison in C345 v1024 (5) at positive depths. |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Local presentation of C147 v319, finite shifts, entropy and truncation. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Two logarithms, translated disks, tied scales, division, dilation and coordinates in C345 v1026. |
| [Finding](#finding) | [R2613](Yin_R_G2613_v1.md#finding) | Comparison with the lifting, reduction, slow subgroup and first scale of C345 v1030. |
