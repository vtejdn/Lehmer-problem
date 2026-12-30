---
author: Yin
---

# Independent review of the derivative of the least circle majorant cost

<a id="finding"></a>
## Density thresholds, the atomic limit and the two polynomial consequences

At 2026-12-30T01:31 UTC I found no mathematical gap in (1) through (5) or their stated consequences in [C933 v227](../../claims/Yin_C_G0933_v227.md#statement).
I checked the entire candidate before assessment at SHA-256 `04B76C77BD69030FD36155E395DEAEEC05B249F541E9E68AFA7C5C020010A068`.
Sheng Yin is the human record author.
I worked as a separate AI reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages with assessments withheld, then consulted the input decisions, earlier findings and source evidence.
I received no development discussion, author defense or prior verdict on the candidate.

### The obstacle for positive measures

The real parts of the radial logarithm series converge in \(L^2\) by square summability and identify \(K\) by the almost everywhere radial limit.
Thus the zero mode vanishes and \(\widehat K(\pm j)=-1/(2j)\) for \(j>0\).
Convolution with a finite positive measure preserves \(L^2\) and gives \(2\mathscr L f=d\,dx-\sigma\).
Poisson averaging gives \(2\mathscr L_u f\le d\) even for a singular measure.
The symmetric difference form contracts under upper truncation, and its multipliers increase to those of the energy.
The order interval is bounded, closed and convex in the reflexive space \(L^2\), with a finite constant competitor.
Weak lower semicontinuity and strict convexity off the zero mode give attainment and uniqueness since the positive penalty fixes the mean.
On the same interval all gap integrals are bounded, so the change in the objective tends uniformly to zero over the finite energy trials as the penalty tends to \(R\).
Every weak cluster point therefore minimizes at the limiting positive penalty.
Uniqueness gives continuity of the gap integral, and the two secant inequalities give \(X_R'=\delta_R\).

Raising a finite energy trial by \(a=(f-v)_+\) costs at most \(d\int a\) in energy since \(\langle a,\mathscr L_u(v+a-f)\rangle=-\langle a,P_u*(v+a-f)\rangle/u\le0\).
This argument precedes the energy limit and requires no finite energy of \(f\).
Division by \(d\) makes the linear term in the unconstrained objective pay the full increase.
For \(R\ge1\) the same increase is covered by \(R\int(f-v)_+\), so the minimum with absolute error in v210 equals \(X_R\) for this potential.
The right derivatives of the positive part along \(\phi\) and \(-\phi\) give \(\phi\) and \(-\phi\) on strict separation and \(\phi^+\) and \(\phi^-\) on contact.
These bounds extend by \(L^1\) density and give the cap \(b=d(R+1)\), saturation on strict separation and mass \(d\) by the zero mode.
Fourier inversion yields (6) with no symmetry assumption.

For (7), Poisson convolution preserves the distributional order, so \(2\mathscr L_u w\) is bounded above by the averaged convolution of \(g\).
Both sides are \(L^2\) functions for fixed \(u>0\) and can be integrated against \(w_+\).
The positive part inequality for scalar differences bounds \(2\langle w_+,\mathscr L_u w_+\rangle\) by this pairing, and the averages of \(g\) converge in \(L^2\).
This permits a negative singular term in \(2\mathscr Lw\), as needed in (12).
For the comparison of majorants, saturation makes \(q-p\le0\) wherever \(w>0\).
A constant positive part strictly above zero would force mass \(b>d\), giving the asserted least element.

### The two density thresholds

The parent bound and strict cutoff give the factors 16 and 8 even for atoms at dyadic endpoints.
Off the maximal arcs the restriction satisfies the density bound on the generating dyadic algebra.
Positivity and nesting bound the sum of squared masses at the higher threshold by that at the lower one, giving the factor four in (8).
In the finite selection of v210, averaging the kernel of each larger arc over the smaller disjoint arcs bounds \(\sum_Q\ell_Q^2 S_Q\) by a constant times \(B\).
At a retained arc minimizing length plus distance to the test point, its \(S_Q\) controls the larger scales and disjoint averaging controls the smaller ones.
On each retained arc the loss due to \(p\) is at most \(2d(R+1)\ell_Q^2\), leaving at least \(4dR\ell_Q^2\) for \(R\ge1\).
Retention of half the squared lengths and (6) give the lower estimate after exhaustion.

The iteration in (9) increases coordinatewise and is bounded since the total length is at most one.
At fixed \(W\) the diagonal contributes at most \(1/s\) to the kernel sum for \(s\ge\ell_W\).
For \(Q\ne W\) the distance between centers is at least \(\ell_Q/2\), so averaging over \(Q\) costs at most a factor four.
Thus an absolute \(\kappa\) makes the weighted sum in the next iterate at most \(\sum_Q\ell_Q^2\) plus half the previous one.
Monotone convergence applies to this sum and to each coordinate equation.

For \(u>0\) the chosen center is within \(2u\) of \(x\).
On \(s_W\ge2u\) moving to this center increases the denominator before squaring by at most a factor two, and the numerator \(\ell_W s_W\) is at most \(\ell_W s_W^2/(2u)\).
The resulting bound is \(2\kappa s_Q/u\le4\kappa\).
On \(s_W<2u\) the denominator before squaring is at least \(\max(u,\rho(x,x_W))\), and \(\ell_W<2u\) permits disjoint averaging with the kernel of scale \(u\).
When the infimum is zero the first estimate alone holds at every positive cutoff \(2v\) using a center with \(s_Q+\rho(x,x_Q)\le2v\).
Letting \(v\) decrease to zero covers every term.

For \(0<s\le2\) the Poisson denominator is comparable to \(s^2+\rho^2\), uniformly under translation by at most \(s/2\).
The upper mass bound and (9) give density \(O(dr)\) with total mass preserved.
The identity \(|1-tz|^2-t|1-z|^2=(1-t)(1-t|z|^2)\) for \(0<t\le1,\ |z|\le1\) gives the compensating increase \(s/2\) per unit mass at \(t=e^{-s}\).
The series of convolutions is absolutely summable in \(L^1\) by total mass.
The empty family already gives a capped density and zero cost in mean.
Otherwise the least element at \(Cr\) costs at most \(O(dr\sum_Q\ell_Q^2)\) in mean, proving (1).
For \(y\ge CR\) the threshold comparison applies directly, and for \(R\le y<CR\) monotonicity of \(\delta\) suffices.
Integrating on \([R,y]\) and \([1,R]\) gives both bounds of (2), using \(X_R\ge R\delta_R\) also at \(R=1\).

### One atom and arbitrary residual measures

The derivative of \(V\) is \(-\sqrt{1-t^2}/t\) inside the support off zero.
The logarithmic singularity gives \(tV(t)\to0\), so integration by parts gives \(\pi/2\) and replacing the Jacobian factor \(1/(1+t^2/A^2)\) by one costs \(O(A^{-3})\) in (10).
The branch of the square root specified at infinity gives \(F'\) purely imaginary on both exterior rays and real part \(V'\) on the interior intervals.
The common normalization at infinity is valid since \(F'=O(w^{-2})\) there.
At zero the pole has residue \(-1\), so adding \(\log(1-z)\) cancels the logarithmic singularity of the primitive under the disk substitution.
The derivative of the regular part is continuous even at the branch endpoints and the antipode.
For \(\theta=2\pi x\) and \(0<|x|<1/2\), the angular derivative of the imaginary part of the full primitive is
\[
 \frac{A(1+u^2)}2
 \left(\operatorname{Re}\frac{\sqrt{(Au)^2-1}}{Au}-1\right)
 =-p_A(x)/2
\]
with boundary values taken from above.
The term \(-K\) contributes \(\delta_0^{\rm pt}-dx\) to twice the multiplier, so the singular coefficient is exactly one and the zero mode forces \(\int p_A=1\).
Inside the support \(A\le p_A\le A+1/A\), and rationalizing the exterior expression gives the same upper bound and the stated tail estimate.

In (12) one has \(b/m>1\), and subtraction leaves a nonpositive residual measure besides the bounded density difference.
Where the difference of gaps is positive, \(mp_{b/m}\ge b\), so (7) applies and the complement of the support rules out a positive constant.
For each fixed finite set of distinct atoms their supports eventually separate, giving the lower coefficient \(m_i^2/2\) after multiplication by \(b\).
For a bounded residual density the upper construction reserves \(M+1\) from the cap.
At each point there is at most one nearby atom, contributing at most \(b-M-1+O_\sigma(1/b)\), with all distant tails together \(O_\sigma(1/b)\).
Expanding (10) at these parameters proves (14), including eventual equality with zero gap for a bounded density alone.

By (1) and (8) the quantity \(bD(b,\sigma)\) is bounded for large \(b\) by a constant times the sum of squared masses of the indicated shrinking disjoint arcs.
Compactness of centers and continuity from above give (15) even with a singular continuous component.
For fixed \(0<\eta<1\) and a fixed finite atomic submeasure, both allocated caps eventually exceed their masses.
Addition preserves majorization, masses and the sum of the caps.
After the upper limit in \(b\) the residual contribution is at most an absolute multiple of \(d\sup_x\sigma_2(\{x\})/\eta\).
Exhaustion sends this to zero since only finitely many atoms exceed any positive threshold.
The zero measure convention covers an empty component.
Then \(\eta\downarrow0\) gives the sharp upper limit and \(R/b\to1/d\) restores (3).
Averaging the derivative in \(\log R\) gives the second limit, and the \(O_\sigma(R^{-2})\) derivative remainder from (14) has integral \(O_\sigma(1/R)\) on the tail.

### Polynomial applications

The reflected roots contribute mass one each, counting multiplicities, with total logarithmic mean \(\mu\).
The trial \(h_R\) has absolute error \(\delta_R\) in v210 (3), giving the upper bound for the determinant.
For each allowed interior displacement in v183 the compensated sum is feasible by the factor identity above.
The mean increase is \(\sum_i s_i/2\), and the two Fourier signs give \(2\mathcal E/d=A(b)\).
This gives \(2X_y\le\mathcal B(dy)\) even with tied displacements.
At the minimizer for \(t\), the lower comparison in v183 (1) includes the smaller penalty \(t/3\), so its affine cost dominates \(\mathcal B(t/3)\).
The kernel bound puts \(4(d+t)/L\le1/64\) throughout the stated range.
For both choices of \(t\), the range holds for all sufficiently large \(R\) independently of the polynomial.
The ratio \(3dR/t\) is \(1536R/(R+1)\) for the first choice and \(1536R\log R/(R+1)\) for the second.
Both smaller penalties have logarithms comparable to \(\log R\), so (2) and monotonicity of \(X\) yield the two errors in (4).
For bounded \(R\ge2\) the prediction minima give \(\gamma_L\ge0\), and either proposed error dominates a fixed positive multiple of \(X_R\) on this bounded range.
Dividing the second error by \(X_R\) gives convergence when \(R\to\infty\) and \(X_R\log R\to\infty\).

The energy in v213 is \(\mathcal E/d\) and its capped density is \(p/d\).
Its interpretation of \(J(a)\) applies at fixed integral \(D=ad\ge d\) after dividing the excess by the power and taking that power to infinity.
For fixed \(P\) in (5), separability gives \(s\) unit atoms and the finitely many other roots have bounded Poisson densities.
Thus \(2X_R=c\log R+C_P+O_P(R^{-1})\) and \(R\delta_R=c/2+O_P(R^{-1})\).
Positivity of the numerator forces \(R\) to escape every bounded interval and then \(R\gg_P T\) by the upper bound \(2X_R-(a+1)\mu\).
Since \(\mu,c>0\), the error \(O_P((a+1)/R)\) tends uniformly to zero on that range.
The positive part is Lipschitz, so division by \(R+1\) contributes an error \(o(1/T)\).
The maximum of \(\log^+(R/T)/R\) occurs at \(eT\), where replacing \(R+1\) by \(R\) is asymptotically harmless.
This gives \(c/(eT)\) and the exponent \(-3/2\) in (5) for real \(a\to\infty\), without uniformity in \(P\).

### Source evidence and limits

I found the source evidence sufficient for these uses.
Deninger's preprint v1 supplies the total logarithmic convention and one-variable root formula, including boundary zeros.
The height normalization questioned in the source unit plays no role.
I used the recorded inspections of Ringer's Hexagon preprint 2612.06106v1 on pages 7–8 and 12–14 for the obstacle and arc methods.
The higher-dimensional theorem supplies no premise here.
I did not re-audit the external works.

The mathematical texts of C933 v181, v183, v210, v212 and v213 before assessment with one final LF reproduce the respective review digests below.
I checked the direct uses against the selected proved decisions and the indicated prior findings, and verified the current circle expansion in C917 v5 directly.
The conditional arithmetic conclusions later in v183 are unnecessary for its finite comparison.
I used the earlier coverage of the underlying determinant and integral lifting arguments without rechecking every transitive proof.
This finding addresses the intermediate Claim alone.
I did not inspect the strategy, development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Earlier estimates](../../claims/Yin_C_G0933_v227.md#origin) | Mathematical comparisons with the arc cost, obstacle method, determinants and degree dependence. |
| [Finding](#finding) | [Density thresholds](../../claims/Yin_C_G0933_v227.md#statement) | All positive finite masses, normalization, real penalties, fixed dyadic grid, (1) through (3) and both remainders. |
| [Finding](#finding) | [Polynomial hypotheses](../../claims/Yin_C_G0933_v227.md#polynomials) | Multiplicity, reciprocal and integral cases, quantifiers and conclusions of (4) and (5). |
| [Finding](#finding) | [Least majorant](../../claims/Yin_C_G0933_v227.md#obstacle) | Existence, uniqueness, derivative, contact, distributional comparison and least element in (6) and (7). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0933_v227.md#lower) | Complementary measure, nesting in (8), selection, test constants and exhaustion. |
| [Finding](#finding) | [Simultaneous radii](../../claims/Yin_C_G0933_v227.md#radii) | Countable monotone iteration, weighted sum and both cases of the infimum in (9). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0933_v227.md#upper) | Poisson density, mean increase, cap, both ranges of the penalties and integration in (2). |
| [Finding](#finding) | [Single atom](../../claims/Yin_C_G0933_v227.md#atom) | Mean, complex primitive, boundary derivative, singular mass and density estimates in (10) and (11). |
| [Finding](#finding) | [Atomic coefficient](../../claims/Yin_C_G0933_v227.md#limit) | Comparison (12), disjointness, (13) through (15), residual measure, order of limits and tail integral. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0933_v227.md#determinants) | Trial costs, constrained minimum, two displacement parameters, bounded penalties and varying inputs. |
| [Finding](#finding) | [Degree asymptotic](../../claims/Yin_C_G0933_v227.md#height) | Fixed polynomial constant, localization of the positive numerator, uniform error and maximizing scale. |
| [Finding](#finding) | [Circle expansion](../../claims/Yin_C_G0917_v5.md#coefficient) | Square summable boundary coefficients and real parts at both frequency signs. |
| [Finding](#finding) | [Prediction conventions](../../claims/Yin_C_G0933_v181.md#statement) | Monicity, unit constant modulus, shift length and squared norm. |
| [Finding](#finding) | [Prediction ratios](../../claims/Yin_C_G0933_v181.md#shifts) | Nonnegativity from (9), including repeated roots. |
| [Finding](#finding) | [Displaced minimum](../../claims/Yin_C_G0933_v183.md#statement) | Pair constraints, normalization, minimizers, kernel bound and length range of (1). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0933_v183.md#finite) | Use of the kernel maximum and repeated-point limit in (6) and (7). |
| [Finding](#finding) | [Factor comparison](../../claims/Yin_C_G0933_v183.md#compare) | Reflection, pointwise sign, mean shift and sign of the Gram comparison. |
| [Finding](#finding) | [Stationarity](../../claims/Yin_C_G0933_v183.md#stationary) | Smaller penalty in the lower half of (1) and the kernel range. |
| [Finding](#finding) | [Arc and Gram costs](../../claims/Yin_C_G0933_v210.md#statement) | Grid convention, comparison (2), admissible trials and determinant inequality (3). |
| [Finding](#finding) | [Arc selection](../../claims/Yin_C_G0933_v210.md#packing) | Retained squared lengths, supports and uniform multiplier bound in the proof of (8) and (9). |
| [Finding](#finding) | [Nested thresholds](../../claims/Yin_C_G0933_v210.md#thresholds) | Comparison by squares of disjoint masses. |
| [Finding](#finding) | [Root potentials](../../claims/Yin_C_G0933_v210.md#determinants) | Linear factors including boundary roots, energy normalization and the upper bound in (3). |
| [Finding](#finding) | [Earlier obstacle](../../claims/Yin_C_G0933_v212.md#statement) | Energy, normalized density and the original polynomial and symmetry hypotheses. |
| [Finding](#finding) | [Contact argument](../../claims/Yin_C_G0933_v212.md#contact) | Truncation, maximum operation and directional derivatives after rescaling. |
| [Finding](#finding) | [Positive parts](../../claims/Yin_C_G0933_v212.md#least) | Scalar contraction and exclusion of a strictly positive constant. |
| [Finding](#finding) | [Penalty derivative](../../claims/Yin_C_G0933_v212.md#derivative) | Continuity of gap integrals and secant bounds. |
| [Finding](#finding) | [Height excess](../../claims/Yin_C_G0933_v213.md#statement) | Meaning of the limiting minimum at integral degree, energy convention and parameters of the supremum. |
| [Finding](#finding) | [Earlier degree estimate](../../claims/Yin_C_G0933_v213.md#scales) | Fixed polynomial bound with positive circle root count and its comparison with (5). |
| [Finding](#finding) | [Total logarithm](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms and the one-variable root formula. |
| [Finding](#finding) | [Ringer edition](../literature/Rin26/readme.md#edition) | Recorded preprint identification for the method attribution. |
| [Finding](#finding) | [Ringer methods](../literature/Rin26/readme.md#obstacle) | Single-circle arguments and higher-dimensional restriction. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Prior scope for boundary logarithms in C917 v5. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | Independent coverage of v181 (9). |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | Independent coverage of v183 (1), including tied displacements and coincidences. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | Independent coverage of v210 arc selection and determinant bound, with Ringer source checks. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | Independent coverage of v212 contact, order and derivative arguments and the source restriction. |
| [Finding](#finding) | [R2520](Yin_R_G2520_v1.md#finding) | Independent coverage of v213 height interpretation and fixed polynomial degree estimates. |
