---
author: Yin
---

# Arc counts and the denominator of a unitary characteristic polynomial

<a id="finding"></a>
## Independent review of C933 v225

At 2026-12-30T01:30 UTC I found the full argument of [C933 v225](../../claims/Yin_C_G0933_v225.md#statement) valid at its stated scope, including (1)–(10).
Sheng Yin is the human record author.
I reviewed the 15,423 bytes at SHA-256 `02A2F35C2C5BBBD1E970170EDC204952785B7342A288507DBBD2CFEEB2F1A14F`.
I worked in a separate Codex context with no role in proof development or repair.
I formed and reported my initial findings from the candidate alone before checking the cited mathematics, source records, assessments and earlier reviews.
I received no development discussion or author defense.
My initial reading placed all three operators on the same space.
I verified that deleting just the later clarification of this point restores the original candidate digest.

### The lengths before averaging

For the data of (4), fix the selected factors and even \(\kappa\ge2\) of v224.
Passing to \(W=T^h\) multiplies the orders in each maximum, gcd and lcm by \(h\), leaving the fractional losses unchanged.
The degree and the surviving sum therefore become \(d=hD\) and \(h\rho_*\).
The residual resultant bound of v224 uses these quantities before any determinant is replaced by one at the largest length.
Its sampling step has \(dS=\kappa(d\kappa/2)\) shifts and gives the length \(d+d\kappa/2=db\), with error \(d(\kappa^2+S)e_\kappa\) independent of root separation.
The last sampled exponent for the image at \(p\) is \(p(d(\kappa+S)-1)\).
This gives exactly (7), with \(e_\kappa\) independent of \(h\).

The two radial bounds of v181 apply to every monic \(W\) with constant term of modulus one.
The upper bound costs \(2(s-1)h\lambda\) in the unnormalized logarithm.
After weighting, the cost is at most \(2dh\lambda(\kappa^2 b+(\kappa+S)\Pi)\) before division by \(\kappa^2+S\).
Consequently the weighted mean of the \(A_s\) is at least \(dh(V_\kappa-e_\kappa/h)\).
Here only the finite comparison of v181 is needed, with no irreducibility condition.

Since \(j=\lceil yd\rceil>e^{12}d\), the common grid supplies one \(K_j\) for all these lengths, including \(s<j\) and repeated projected points.
The mean of \(\log(s/d)\) is at most \(\Lambda\) by the upper bounds on \(t_p/d\).
The terms \(A_j-K_jL_j\) and \(K_jL_j\) are nonnegative and sum to \(A_j\).
Weighting them by \(1\) and \(\Lambda/L_j\) respectively bounds the weighted mean of the \(A_s\) from above, regardless of which weight is larger.
Both \(L_j\) and \(\Lambda\) are positive.
Dividing by the larger weight and using \(d\gamma_j(W)\ge A_j-2(j-d)h\lambda\) gives (8) even if \(V_\kappa\) is negative.

### The density and the two limits

Inversion preserves the roots with multiplicity, so even \(h\) makes \(W\) reciprocal with constant term one and \(d\ge2\).
A Laurent monomial shift leaves the absolute root product unchanged, so coprimality and the integral monic denominator give a nonzero integer resultant in absolute value.
For \(F^h,W\) the log product is \(h^2DR\), the span is \(hn\) and the normalized log product is \(hR\).
These facts also cover span zero.
At \(t=xd\) both thresholds \(100d\) and \(5(hn+d)/2\) in v180 hold.
Equation (6) there gives the coefficient in (4) with \(j/d\) in place of \(y\), including the possible zero numerator.
The density bound is \(4(1+x)\), and multiplication of the logarithm by \(h\) cancels on division.
Taking the supremum for each \(h\) leaves a scalar inequality in which \(j/d\to y\) and \(e_\kappa/h\to0\).
No limit of densities or interchange of a supremum with an integral is needed.

For (5), \(S=\kappa^2/2\) and the prime count at modulus one give \(\theta\sim\kappa^2\log\kappa\) and \(\Pi\sim\kappa^4\log\kappa/4\) by partial summation.
The three terms \(\kappa^2\log b\), \(\theta\) and \(S\log(\kappa+S)\) in the numerator of \(\Lambda\) each contribute asymptotically \(\kappa^2\log\kappa\).
In units of \(\rho k\log k\), the positive term of \(V_\kappa\) is at least \(4/3-o(1)\), the prime sum costs at most \(2/6+o(1)\) and the \(b\) term costs \(o(1)\).
This uses only the specified lower bound on \(\rho_*/\rho\) and upper bound on \(\lambda k^3/\rho\).

For every \(x\to\infty\) with \(x\le k^2\), \(y=x/\log x\) eventually exceeds \(e^{12}\).
Since \(\log x/(2\log k)\le1\), taking the minimum with one preserves the lower bound \((1-o(1))\log x/(2\log k)\), even for arbitrarily slow growth of \(x\).
The condition \(n/D=o(x)\) ensures admissibility and a prefactor tending to one.
The remaining measure costs are \(O(\lambda k^2)=o(\rho k)\).
At \(x=k^2\) the density logarithm is \(O(\log k)\) and the weight loss in the doubled inequality of v224 is at most \(4(1+k^2)\int-\log w\,d\nu\).
Both are negligible on the scale \(\rho k\log k\) under the extra hypotheses in (6).
For comparable scales with \(\lambda\asymp\rho/k^3\), the new weight allowance includes losses of order \(k\lambda\), beyond the fixed multiples of \(\lambda\) in v224.
The log moduli are integrable against bounded densities, including at circle roots and poles, and the moment inequality is immediate for an infinite moment.

### The integral denominator and the surviving factors

The monic common divisor is rational with algebraic integer coefficients and all its roots are on the circle.
It is integral with constant term of modulus one and measure zero.
Monic division leaves integral coprime polynomials of equal degree with nonzero constant terms.
No selected irreducible can divide the common factor because each has an exterior root.
The real numerator has its root multiset invariant under inversion, so its reversal agrees up to sign and shares no root with the reversed denominator either.
Dividing \(T_0T_0^*\) by \(T_0(0)=\pm1\) makes it monic reciprocal.
The total measure doubles by reversal invariance and each selected order doubles by reciprocity of \(P_i\), while the boundary quotient modulus is squared almost everywhere.

For the new denominator the selected sum is \(2D\rho/D_0\), the degree ratios are multiplied by \(D_0/D\), and the measure ratios stay fixed.
Reversing a monic unit factor preserves irreducibility after restoring the monic sign and preserves measure since the sum of the log radii is zero.
Thus the positive-measure factor count at most doubles.
The full degree assumption holds at every prime in every chosen list.
The bounds of v224 give uniformly vanishing losses in the first two cases by the estimates \(O(J/\kappa^2)\) and \(O(\max_i K_i/\kappa)\), where \(J\) counts the original distinct monic irreducible factors of positive measure.
For strict records the cutoff \(\kappa^2\) gives \(O(1/\log\kappa+\max_i\lambda/(a_i\mu_i\kappa^3))\).
These bounds suffice for growing selections by weighted averaging.
Using the lower reference \(2\rho\) with measure \(2\lambda\) keeps the scale ratio exactly two.
The relative span is one, so discarding the nonnegative resultant and halving (5) gives (9).

### Arc counts, rank and the two choices

Each logarithm is analytic with imaginary part bounded by \(\pi/2\) in absolute value.
Equal dimensions cancel the boundary slopes, and the change between two gaps is \(-\pi\) times the signed count on the intervening arc.
Small common shifts of the endpoints realize the half-open convention even for simultaneous or repeated eigenvalues.
Every pair of gaps gives such a count, so the width is precisely \(\pi\Delta\).
Zero discrepancy gives identical multiplicities everywhere.
For positive discrepancy Poisson averaging on inner circles passes to the boundary by bounded convergence at each fixed interior point, since the kernels there stay uniformly bounded as the radii approach one.

Centering the interval and multiplying by \(s/\Delta\) bounds the absolute argument by \(s\pi/2\).
The exponential has nonnegative real part whose mean is \(\cos(sc/\Delta)\le1\) by evaluation at zero.
Fatou's lemma gives the stated boundary moment for every \(0<s<1\).
Concavity under the probability \(\phi\,d\nu\) gives (10) since \(\cos(\pi s/2)\sim\pi/(2\log x)\) at the chosen \(s\).
The relative error is \(O((1+\log\log x)/\log x)\) independently of both spectra.
Adding the constant and the positive part of the remaining logarithm costs at most \(\log q+4(1+x)\eta\), giving (1).

The shifted Hermitian real part counts precisely the eigenvalues on an arc with endpoints off both spectra by its positive index.
On \(\ker(U-V)\) the two quadratic forms agree, and each restricted index lies between the full index and that index minus the codimension.
Their difference is thus at most one codimension, also for arcs longer than a semicircle.
For the radial choice the factors \(|\beta|\) in the squared distance bounds multiply to one, giving \(\eta=0\).
At \(x=k^2\), division by \(2\log k\) and absorption of the relative error using \(\log q\ge0\) give (2).

The determinant hypothesis in C950 v1 holds with equality.
Conjugating the circle variable and subtracting the logarithmic mean \(\lambda\) converts its maximum bound to \(\eta\le E_A-\lambda\).
In the polar decomposition \(A=VS\), \(S+I\) is invertible, so the rank of \(A-V\) equals that of \(S^2-I\), at most twice the rank of \(A-U\).
For (3) the selected sum \(d_1/D\) stays bounded below and the second loss condition holds independently of the unselected factor count.
With \(x=k\) the rank and integral terms together are \(O(\log k+k)=o(\rho k\log k)\).
The proof supplies no approximation with a prescribed cost.

### Source evidence and limits

The direct Claim inputs all have selected proved decisions covering the uses below.
I matched the mathematical texts of C933 v35, v178, v180, v181, v198 and v224 to the candidate digests in their selected independent reviews.
The C950 v1 prefix matching R2428 includes the entire polar argument before the later attribution section.
I checked the cited arguments at the interfaces used here and relied on existing coverage for their earlier supporting results.
The comparison with v198 concerns its retained extra-factor integral and rank estimate, and the comparison with v181 concerns using a common grid.
Neither comparison imports an arithmetic conclusion outside its hypotheses.

The recorded source inspections support the total measure, monic resultant and prime count used here.
The normalized height issue noted in Den09 does not affect the total logarithm.
The attribution of the geometric series determinant raised in R2305 is supplied by the subsequent Kra99 check.
I found no outstanding source or applicability issue at these interfaces.
I did not reread the original publications, re-audit the entire earlier dependency chain, assess the development strategy or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v225.md#origin) | Mathematical comparison with the earlier denominator, joint lengths and weight loss. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v225.md#statement) | Common space, all selections and sequence quantifiers, the three alternatives, (1)–(3) and rank replacement. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0933_v225.md#density) | Finite (4), reference sum, span and growth conditions in (5), measurable weights and infinite moments in (6). |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0933_v225.md#lengths) | Even powers, sampling, (7)–(8), one grid, density thresholds and the scalar limit. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0933_v225.md#scales) | Constants, arbitrary growth of the density parameter and both weight costs. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v225.md#reduction) | Cancellation, reversal, all three survival estimates and division by two in (9). |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G0933_v225.md#arcs) | Count jumps, endpoints, harmonic bounds, uniform (10), (1) and restriction of positive indices. |
| [Finding](#finding) | [Choices](../../claims/Yin_C_G0933_v225.md#choices) | Projection, polar integral, rank and the limiting costs in (2)–(3). |
| [Finding](#finding) | [C933 v224 definitions](../../claims/Yin_C_G0933_v224.md#statement) | Even parameter, multiplicities, determinant normalization, functional and weighted bound (3). |
| [Finding](#finding) | [Residual moduli](../../claims/Yin_C_G0933_v224.md#residual) | Bound after sampling before using the maximum length. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0933_v224.md#density) | Scaling of orders, resultant, error and weighted concavity. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0933_v224.md#loss) | Uniform consequences of (4)–(5) at full degrees and comparison of the weight hypotheses. |
| [Finding](#finding) | [C933 v181 finite estimates](../../claims/Yin_C_G0933_v181.md#statement) | Both radial inequalities and a simultaneous grid for every length and repeated points. |
| [Finding](#finding) | [Joint lengths](../../claims/Yin_C_G0933_v181.md#joint) | Weighted decomposition in (15) and use when a length is shorter than the grid. |
| [Finding](#finding) | [C933 v180 density](../../claims/Yin_C_G0933_v180.md#statement) | Equations (1)–(2) for one Laurent numerator and a reciprocal denominator with repetitions. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v180.md#transfer) | Nonnegative coefficient in (6) including equality at the threshold. |
| [Finding](#finding) | [C933 v178 primes](../../claims/Yin_C_G0933_v178.md#primes) | Partial summation and all three scales in (9). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease and same-degree minimum in (9). |
| [Finding](#finding) | [C933 v198 comparison](../../claims/Yin_C_G0933_v198.md#comparison) | Additional integral in (8) and the rank estimate for the polar factor. |
| [Finding](#finding) | [C950 v1 polar bound](../../claims/Yin_C_G0950_v1.md#polar) | First inequality of (1) with determinant modulus one and circle conjugation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, pp. 1–2, Haar probability, total root formula and logarithmic integrability. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3 at modulus one with error exponent greater than one. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic root product with multiplicities in Section 2. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros for the polar determinant. |
| [Finding](#finding) | [Kra99](../literature/Kra99/readme.md#cauchy) | Attribution of the geometric series determinant in v180 to (2.7), p. 6 of v3. |
