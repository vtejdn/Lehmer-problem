---
author: Yin
---

# Independent review of the almost scalar input and the gap for integral finite free sums

## Finding

I found no unresolved mathematical gap in (1)–(11) or in the stated consequences for the whole lift.
The concentration assertion allows two varying, noncentered inputs of unrestricted initial range.
The separation in (3) assumes integral output, two integer means and two nonscalar inputs.
The gap for integral scalar multiples also covers an initially nonintegral monic convolution.

I reviewed the complete working copy of Yin_C_G1003_v2 for Sheng Yin at 2026-12-30T21:29 UTC.
Its SHA-256 was `A00EDE175C4572F5AFD9DCFA1BF256E6267047946E08112F871B11D2DFCC597F`.
I was the isolated Codex reviewer and took no part in developing the proof.
The assignment identified earlier adoptions, including v1, and supplied no prior verdict on v2.
I formed my findings from the candidate and the cited mathematical passages before checking the selected decisions for C1003 v1 and C904 v341 and the remaining source inspection details.
I used no earlier review as proof of any step.
This finding covers the intermediate theorem only.

### Finite convolution and control of the lists

The signs in (1) absorb both signs in MSS15 since the indices add to the coefficient index.
The ratio of the numbers of allowed and total placements of the second subset is \(\binom{n-i}{j}/\binom{n}{j}\), exactly the factorial weight.
The permutation average gives both the shift rule and the mean identity.
I accept MSS15 v2, Theorem 1.3, at the recorded statement scope for real-rooted inputs, including repeated roots and every real replacement of one entry.
No positivity condition on those roots enters the symmetric additive operation.

In \(F_t=F_0-tB\) the coefficient of \(-t\) is monic of degree \(n-1\).
Uniform convergence on a small circle isolating a putative nonreal zero of \(B\) makes the disk comparison strict for \(-F_t/t\) at large positive \(t\).
Thus \(F_0/B\) is holomorphic in the upper half-plane and avoids every real value there.
Its behavior at imaginary infinity fixes the positive sign of its imaginary part.
For \(n>1\) the quotient \(F_t/B\) is consequently nondecreasing to the right of the last zero of \(B\).
If this zero lay beyond the last zero of \(F_t\), the quotient would start at positive infinity there.
It follows that \(B\) is nonnegative at the largest root of \(F_t\), so increasing \(t\) makes the new polynomial nonpositive at that root.
This also covers a common last zero, and the linear case follows directly.

At the largest root after pair averaging, lowering both entries to \(-T\) makes the polynomial value nonnegative.
Division by \(T^2\) and passage to the limit give the sign of the mixed coefficient.
Averaging adds \((v_i-v_j)^2/4\) to their product, so the original largest root is at least the averaged one.
The sum of squared deviations controls the sum of squared ranges in the iteration.
Hence the range tends to zero, and disjoint circles about the limiting roots preserve the multiplicity counts.
Symmetry and reflection now give both inequalities in (4).
When \(\rho(F)\le3\), taking \(d\) a nearest integer to \(\bar v\) bounds the moduli of \(u_i+d\) and \(v_j-d\) by \(3+1/2\) and \(3+3+1/2\), respectively.
These opposite integer shifts preserve the original output even for unbounded input means.
In the centered case the two half sums of squares are then \(O(n)\) by (4), so (11) forces each to grow at least linearly for nonscalar inputs.

### Integrality and the limiting output

The diagonal extraction for monotone quantile functions gives almost everywhere convergence off a countable set, simultaneously for the three bounded lists.
Gauss's primitive product rule over the integers and monicity give integral monic irreducible factors.
The discriminant bound implies \(b\le 1+l\sqrt{\log C/\log(1/\delta)}\).
Choosing the square root below \(1/8\) makes two intervals capture at most half of every sufficiently large factor.
The vanishing exterior mass therefore controls the full degree fraction of those factors, with repetitions included.
In bounded degrees the coefficient bounds leave only finitely many roots, so smaller disjoint neighborhoods isolate the exact limiting points.
A single limiting point must be integral because each nonlinear irreducible contributes at most half its roots at any one value.

For growing output factors the trace lift is squarefree since the irreducible traces are distinct and avoid both branch values.
The maximum absolute logarithm of the moduli tends to zero by the quadratic formula.
Put \(D_{ij}=|z_i-z_j|/(\max(1,|z_i|)\max(1,|z_j|))\) and \(u=w_i\bar w_j\).
For a pair on opposite sides of the circle one has \(|1-u|=D_{ij}\).
For a pair on the same side one has \(|1-u|^2-D_{ij}^2=(1-|w_i|^2)(1-|w_j|^2)\).
Smoothing gives \(|1-su|^2-s|1-u|^2=(1-s)(1-s|u|^2)\ge0\).
Together with \(D_{ij}\ge e^{-2\varepsilon}|z_i-z_j|\) this gives exactly the required lower bound.
These are the pointwise identities from C904 v341, with no hypothesis about records or embeddings needed here.
The ordered sum of the off-diagonal logarithms of the original distances is the log absolute discriminant and is nonnegative.
The diagonal contributes at most \(l^{-1}\log(1/(1-s))\) after normalization by \(l^2\).
The remaining bound \(2\varepsilon-\tfrac12\log s\) suffices for each fixed Fourier mode by taking the degree limit first.
The phases have the same limits, conjugation supplies negative modes, and each trace occurs twice.
Uniform approximation on the rescaled compact interval gives the arcsine limit.
For any continuous test function a persistent error beyond increasing degree cutoffs would select growing factors violating that limit.
Thus the diagonal limits of the fixed factor weights give precisely the atomic part in (5).

### Transform identity for varying inputs

After the bounded opposite shifts one can use the same two positive shifts along the entire subsequence.
The permutation products have fixed sign outside the range of possible sums.
Expansion and integration give the factor \(n^{n+1}(n-j)!/(n!\,n^{n-j+1})\) on \(e_j s^j\), as required.
Formula (1) then gives the product through degree \(n\).
The tail is bounded by \(\sum_{j>n}(2eCs)^j\) in the stated range and all values are at least one.
Thus the normalized logarithms add in the limit.

The derivative of the normalized logarithm of the integrand decreases through zero in \([1-sC,1]\), a common compact subset of the positive axis.
Weak convergence and local equicontinuity suffice there, even when some roots vanish.
A fixed interval about the limiting maximizer gives the lower rate, and the maximum controls the bounded part of the upper integral down to zero.
The maximum is at least \(-1\) by evaluation at one, so a sufficiently distant tail bounded by \(\exp(-nt/2)\) is negligible.
The prefactor contributes one to the limiting rate.
The stationarity equation gives \(G_\eta(-t/s)=-s\) with \(-t/s\) tending to negative infinity.
Differentiating the equality of limiting rates cancels the derivatives of the maximizers and yields \(t_\sigma=t_\lambda+t_\rho-1\) in the shifted coordinates.
This proves (6) at negative arguments, and the shifts cancel on returning to the original coordinates.
Analyticity after pole cancellation gives the germ identity without differentiating any sequence of approximants.

### Subordination, atoms and both edges

Cauchy–Schwarz gives \(\Im h_\eta\ge0\), and compact support gives a uniform bound for \(h_\eta\) above any fixed positive height.
Thus the outer evaluation in the fixed point map is bounded locally uniformly in \(z\), with the resulting image separated from the real axis.
In disk coordinates a circle strictly enclosing the image has radius below one and the comparison with the identity is strict.
Rouché gives exactly one zero counted with multiplicity inside that circle, and every fixed point lies there.
Simplicity gives holomorphic dependence.
At high imaginary arguments both subordinate variables are \(z+O(1)\), so (6) applies to their common Cauchy value on the correct inverse branches.
It gives \(K_\sigma(w)=z\), which proves the final equality of (8) by analytic continuation.

At an output atom the common Cauchy value diverges, keeping both arguments bounded by compact support.
The imaginary part of (8) gives the finite subsequential ratios \(s_i\ge1\) and their sum \(1+1/a\).
Multiplying the common transform by the corresponding imaginary part gives limiting modulus \(as_i\).
The kernel has modulus at most one and tends to zero off the limiting point, so the input atom has at least that mass even for tangential approach.
Distinct output atoms require distinct pairs since their coordinates sum to the output location.
Disjoint pairs would have total mass greater than two.
Once two pairs share a first coordinate and differ in the second, every further pair must share that first coordinate to meet both.
The other case is symmetric.
For a common mass \(b<1\), every nonempty finite subsum is at most \(1+k(b-1)\le b\), also for a single pair.
This leaves positive nonatomic mass, hence \(c>0\) in (5).

The arcsine term forces divergence from outside at both ends since all terms on each side have the same sign.
On compact subintervals above two, \(G_\sigma\) is real and positive on the line, so (8) bounds each imaginary part between \(y\) and \(O(y)\).
The first Fourier coefficient on the circle of radius \(y/2\) has modulus \(y|\omega_i'|/4\).
The resulting local derivative bound gives continuous real boundary values, reflection gives analyticity, and the lower imaginary bound gives real derivative at least one.
Each real image is therefore an open interval unbounded above.
Fatou gives a locally uniform inverse-square integral bound there since compact image intervals have compact inverse intervals.
Integration in the image variable and positivity exclude any input mass in the interior, even singular mass.
Consequently the values lie strictly above each support and divergence forces approach to the upper endpoints.
The sum in (8) gives \(b_1+b_2=2\).
Multiplying \((\omega_1-b_1)+(\omega_2-b_2)=x-2+1/G_\sigma(x)\) by \(G_\sigma(x)\) gives \(\lambda(\{b_1\})+\rho(\{b_2\})=1+\sigma(\{2\})\) by bounded convergence.
Reflection preserves (6) and gives the lower identity.
With distinct endpoints in each input the two identities exhaust both input probabilities and leave no endpoint atoms in the output.

### Reduction at a prime and the gap

The two-point conclusion gives two fixed algebraic integers in each bounded input with positive limiting proportions.
For fixed \(\delta\) the two errors in Dus10 tend to zero above the stated cutoff, leaving the positive difference \(-\log(1-\delta)\).
The norms of the two differences can be taken in a fixed number field before passing to any larger splitting field.
The selected primes eventually avoid both norms.
At any prime above such a prime the two dominant values of each list stay distinct.
Every reduced root misses at least one block of more than \(3\delta n\) entries, and at most two values plus the exceptional entries contribute to the distinct count.
Thus all multiplicities are below \(l\) and both counts are \(o(n)\).

A missing block in (10) gives \(\deg C\le l-s-1\).
In characteristic \(l\) differentiation kills \(X^l\), and \(VC-UC'\) has degree at most \(l-2\) when nonzero.
Divisibility by \(X^l\) forces it to vanish.
The logarithmic derivatives then have equal residues, and the multiplicities in \(B\) are also below \(l\) since \(r<l\).
Equality of all multiplicities at the reduced roots would require degree at least \(n\), even when \(r=0\).
The first surviving indices above \(r\) therefore exist and have sum at most \(2r+o(n)<n\).
After clearing the coefficient as in the candidate, indices at most \(r\) contribute a factor of \(l\) through a factorial.
Every competing pair above \(r\) has a smaller index on one side and hence zero coefficient there modulo \(l\).
The unique survivor has two factorial arguments below \(l\), contradicting integral output.

Failure of (2) along a subsequence survives opposite integer translations and excludes either limiting point mass by exact concentration.
This contradicts the prime calculation.
An integer of maximal multiplicity in the bounded coordinates is itself bounded eventually, so translating it to zero and compensating on the other side preserves uniform bounds.
The chosen side and the integer may vary with the index.

For (3) the proof applies (2) before independently subtracting the two means.
Separate centering shifts the output by minus their sum and preserves integrality for integer means, with no need for the new output to satisfy the original edge bound.
By (4) both centered lists have modulus at most six eventually.
On the dominant side the variance is at most the mean squared distance to its repeated root, which tends to zero.
Thus \(hk=o(n^2)\) even if the dominant side alternates.
Both half sums of squares are positive integers by the centered second coefficients.
For \(n\ge4\) the only mixed term at order four is \(hk(n-2)(n-3)/(n(n-1))\).
Reduction modulo \(n\) gives \(n\mid6hk\) and reduction modulo \(n-1\) gives \(n-1\mid2hk\).
Coprimality yields (11), incompatible with the product estimate.
This direct calculation avoids extending the interval hypothesis of C1003 v1.

The triangular lift recovers each coefficient successively, and each exterior trace contributes the stated inverse hyperbolic cosine with multiplicity.
At bounded degree and bounded total measure the integer coefficients are bounded by binomial coefficients times the exponential of the measure.
A nonzero scalar giving an integral polynomial equals its integer leading coefficient, so its modulus either contributes at least \(\log 2\) or leaves the integral monic case up to sign.
The gap gives no bound for an individual factor.
For general nonintegral means (2) still allows an unbounded exceptional count.

### Source limits

I checked the cited local source records at their recorded editions and inspection depths.
Den09 supplies the total natural logarithm with leading coefficient, Sha23 the strict disk comparison with multiplicities, Hun74 the primitive product rule and Enc26 uniform approximation after affine rescaling.
I accept Dus10, Theorem 6.11, at the weighted-sum statement level.
AP16 v2 supplies the transform convention and a precedent in Proposition 3.6 and Theorem 5.2.
The local note flags the index shift in (2.9), already visible in the missing constant term for the point mass at one.
The varying-list proof uses neither that series nor a uniform cumulant estimate.
Bel06 v2, Theorem 2.16, matches the system in (8), and Theorem 4.1 (2) concerns two laws neither of which is a point mass.
The latter comparison requires no quantitative lower bound and the local atom argument establishes the mass needed here.
I did not independently audit the original source proofs or the numerical checks behind Dus10.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1003 v2 scope](../../claims/Yin_C_G1003_v2.md#origin) | I checked the earlier centered variance obstruction as context for the two-input theorem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1003_v2.md#statement) | I checked the signed formula, quantifiers, integrality, integer multiplicity, integer means and rescaling clause. |
| [Finding](#finding) | [Extreme roots](../../claims/Yin_C_G1003_v2.md#bounds) | I checked monotonicity, pair averaging, reflection and bounded opposite translations. |
| [Finding](#finding) | [Integral limits](../../claims/Yin_C_G1003_v2.md#integer) | I checked exact concentration and the discriminant argument for the arcsine and atomic decomposition. |
| [Finding](#finding) | [Inverse transforms](../../claims/Yin_C_G1003_v2.md#transform) | I checked the truncation, integral limit, differentiation of limiting functions and removal of shifts. |
| [Finding](#finding) | [Analytic system](../../claims/Yin_C_G1003_v2.md#analytic) | I checked the holomorphic fixed point, common transform, atom inequalities and positive nonatomic mass. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G1003_v2.md#edges) | I checked the real boundary extensions, support exclusion and both endpoint identities. |
| [Finding](#finding) | [Prime obstruction](../../claims/Yin_C_G1003_v2.md#prime) | I checked distinct reductions, multiplicity residues and uniqueness of the surviving factorial term. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1003_v2.md#conclusion) | I checked subsequences, translating the dominant root, separate centering, divisibility and the total gap. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the restricted class with the unrestricted question solely for scope. |
| [Finding](#finding) | [Earlier hypotheses](../../claims/Yin_C_G1003_v1.md#statement) | I checked the interval and centering hypotheses of the earlier variance condition. |
| [Finding](#finding) | [Centered divisibility](../../claims/Yin_C_G1003_v1.md#variance) | I compared the divisibility conclusion with the direct fourth-coefficient argument in v2. |
| [Finding](#finding) | [Triangular lift](../../claims/Yin_C_G1003_v1.md#gap) | I checked coefficient recovery and the quadratic factors of the lift. |
| [Finding](#finding) | [Reflected distances](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the pairwise and smoothing inequalities used before taking logarithms. |
| [Finding](#finding) | [MSS15 formula](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.1 at dimension n with the signs absorbed into ordinary coefficients. |
| [Finding](#finding) | [MSS15 real roots](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked statement-level coverage of Theorem 1.3 for all real changes of the input lists. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula including boundary roots and leading coefficient. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict disk comparisons for zero persistence, continuity with multiplicities and the simple fixed point. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content rule used to pass to integral monic factors. |
| [Finding](#finding) | [Enc26](../literature/Enc26/readme.md#uniform) | I checked uniform polynomial approximation on a rescaled closed interval. |
| [Finding](#finding) | [AP16 transforms](../literature/AP16/Yin_U001.md#transforms) | I checked the Cauchy kernel sign and the inverse branch near infinity. |
| [Finding](#finding) | [AP16 indexing](../literature/AP16/Yin_U001.md#indexing) | I checked the series caveat and the limited role of the two cumulant results as precedents. |
| [Finding](#finding) | [Bel06 convention](../literature/Bel06/Yin_U001.md#real-line) | I checked the reciprocal transform convention against the inverse Cauchy identity. |
| [Finding](#finding) | [Bel06 subordination](../literature/Bel06/Yin_U001.md#subordination) | I compared the locally proved system and high imaginary normalization with Theorem 2.16. |
| [Finding](#finding) | [Bel06 continuous part](../literature/Bel06/Yin_U001.md#continuous) | I checked the hypotheses on both laws for the qualitative comparison with Theorem 4.1 (2). |
| [Finding](#finding) | [Dus10](../literature/Dus10/readme.md#weighted) | I checked the fixed relative prime interval by subtracting the two weighted estimates. |
