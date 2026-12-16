---
author: Yin
---

# Independent review of the tower determinant and the finite logarithmic test in C147 v225

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T03:27 UTC I found Theorems 1–3, the conditional implication (22) and the stated limitations of [C147 v225](../../claims/Yin_C_G0147_v225.md#statement) supported at the exact constants given.
The uniform bound on \(\mathcal B(F)\) remains a hypothesis.
This finding gives no unconditional gap, vanishing sequence or Task completion.

I reviewed the proof for Yin as a separate agent outside its development, without proposer dialogue or a role in any repair.
Before inspecting the candidate I verified its working-file SHA-256 as `FE245192A45907EF034B62188369E23DB0BB23595512E09C3DA50A781918A56A`.
I read the assignment, rules and Task scope, then the fixed mathematics, the primary OS23 statement and the needed project arguments.
I formed my first findings before consulting prior review conclusions.
I then compared the source records, dependency decisions and findings bound below at their actual scopes.
The review covers the supplied text before any later decision append.

### Multiplicities and the resultant

The logarithms of nonzero polynomials are integrable even at common circle zeros.
Jensen's formula on the nonzero linear factors and the unit modulus of the removed monomials give the stated total measure, including the leading scalar.
Thus \(h(U,V)\ge m(U)\ge k m(F)\), and \(U=F,V=1,k=1\) gives a finite cost.

The degree condition in Theorem 1 is needed only on the indicated tower.
The full powered lists are simple and give \(m(P_i)=p^i m(P_0)>0\), since bounded coefficients of all full power polynomials at measure zero would force the nonzero unit to be torsion.
This separates the irreducibles.
On monic coefficient vectors the power map has coordinates \(c_t^p+pH_t(c)\) with integral \(H_t\) by symmetry and reduction in the formal roots.
It fixes the first residue and raises every positive congruence exponent by at least one, including at two.
Telescoping gives the modulus \(p^{i+1}\) in (9) for every \(l>i\).
Taking the norm of the nonzero integral quotient evaluated at a root of \(P_i\) gives all \(d\) factors of this modulus.

Removing the primitive gcd of the two product rows preserves integrality by primitive factorization.
Any remaining common scalar is harmless.
Powering is unramified at each nonzero root, so the signed order after division is \(a_i-a_{i+1}\) even with arbitrary common factors in the original rows.
Coprimality puts its positive and negative parts on separate rows.
The degree budget gives \(\sum |a_i|\le kD\), while \(a_j\ge k\) and finite support give the tail sum in (11).
The earlier weighted sum dominates \(j a_j-\sum_{i<j}a_i\ge(j+1)a_j-kD\), with zero also available, including for \(j=0\).
Each retained pair appears with the product of its two multiplicities.
The two disjoint index ranges therefore contribute at least \(dk^2(j+1-D)_+\log p\).
Every discarded resultant is a nonzero integer.
The product example has only \(b_j=k\) among the nonzero differences and claims no equality for the full determinant.

The tail forces \(\deg X>0\), so the coprime complex row estimate includes the possible constant \(Y\).
I checked its positive Laurent factorization, the analytic root on a neighborhood of the closed disk, and the triangular multiplication on truncated columns.
Parseval and Hadamard bound the determinant by the modulus of that root at zero raised to \(\deg X+\deg Y\).
The error in the logarithmic mean at auxiliary exponent \(t\) is at most \(\log(2)/(2t)\).
Powering preserves arclength and cancellation subtracts the nonnegative measure of the gcd.
Thus \(0\le h(X,Y)\le2kH\) and the degree sum is at most \((p+1)kdD\).
Comparison gives (2) with coefficient six at two, and \(D(H+c_p)\ge c_p(j+1)\) gives (3) by arithmetic and geometric means.

### The two sets of logarithmic constraints

Removing integer contents cannot increase the primal cost and preserves divisibility by the primitive factor.
Contents contribute nonnegatively to both lower tests.
The even indicator selecting the larger logarithm realizes the pointwise maximum almost everywhere.
After removing contents the two lists in (13) vary independently, including simultaneous occurrences of the same cofactor.
Extra copies of \(F\) are permitted precisely in the first list.
A common denominator realizes every pair of finitely supported nonnegative rational lists, and on fixed support the uniform bounds on the log integrals give continuity of the maximized expression.
Passing to real nonnegative lists therefore preserves the infimum.
On the feasible weights every added term is nonnegative, giving \(T(F)\ge1+\sup_{\mathcal W(F)} I_w(F)\).

Dyadic limits are consistent under averaging.
Orthogonality of successive refinements gives the stated difference of squared norms and an even \(L^2\) limit in \([0,1]\).
Truncation at the zeros costs a uniform \(L^1\) error against all weights, and dyadic approximation of the continuous truncations recovers all moments along the same subsequence.
This gives attainment on the feasible set containing \(1/2\) and finite incompatibility for every strictly larger objective by countable exhaustion.
The finite moment image is convex and compact, so subtracting the nonnegative orthant gives a closed convex set.
Strict separation forces every coordinate of the normal to be nonnegative by the downward rays.
A vanishing first coordinate contradicts strict separation at the feasible constant weight.
Normalization therefore supplies the multipliers in (13) with the required upper sign.
Letting \(b\) decrease to the maximum proves the reverse inequality without assuming an integral minimizer.

### Both energy calculations

Zero mean forces \(w=0\).
For \(a>0\) the lower bound \(K_r\ge K_1+\tfrac12\log r\) near radius one and the upper bound \(\log 2\) give \(L^1\) convergence.
The density is bounded by \(1/a\), hence the potentials converge uniformly to a continuous even \(G\).
Absolute convergence before the limit and monotone convergence of the negated energy series give \(J=-E(w)/a^2\) with positive frequencies counted once.

I checked [OS23 v2](https://arxiv.org/html/2302.02872v2) at (3), p. 3, and §1.4, Theorem 1.8(1)–(2) and (10), p. 6.
For each fixed \(R>1\), the added circle pays at least \(n/d\) by the radius-\(R\) root formula, so the normalized compactly supported conjugation-invariant probability passes every univariate test.
I accept the stated implication for \(X-Y\) at statement and applicability depth.
On each circle the logarithmic singularity is integrable against the bounded densities, and the two circles are disjoint.
Undoing the squared normalization gives the inner, mixed and outer terms \(-E(w),2a/d,1/(d^2\log R)\), respectively.
Only this scalar inequality passes to \(R\to\infty\).

The direct argument is independent of OS23.
The maximum defining \(\Delta_N\) exists and is positive by continuity and a choice of distinct points.
Each term of the smoothed energy of \(\lambda-\rho\) is a nonpositive multiple of a squared absolute moment, even for atomic \(\lambda\).
Removing the empirical diagonal and using \(K_1\le K_r-\tfrac12\log r\) on unordered distinct pairs gives the correction
\(-s\log(1-r)/2-s(s-1)\log r/4\).
At \(r=e^{-1/s}\) this is \(O(s\log(2s))\).
The potential terms against the varying measure have residual bounded by \(s^2\|G_r-G\|_\infty+s\|G\|_\infty\).
Dividing by \(Ns\) bounds the upper limit in (15) by \(-J/2\).

If every real row annihilated a coefficient vector, varying the phase at each point would force the corresponding polynomial to vanish on the circle and hence identically.
Expansion of the real rows averages \(2^s\) complex determinants with modulus at most \(\Delta_N\) by conjugation symmetry.
Row replacement bounds the expansion coefficients in the maximizing real basis by one.
The preimage box has volume \(4^s\), so the half-body has volume \(2^s>1\) and yields a nonzero lattice difference.
Maximizing over the phase bounds the weighted modulus by \(2s\Delta_N^{1/s}\), allowing degree below \(N\) and divisibility by \(F\).
After integration the unrestricted first test gives
\[
 -\frac{1}{ad}\le J+\frac{\log(2s)}{N}+\frac{\log\Delta_N}{Ns}.
\]
Taking the upper limit at fixed \(d,w\) gives \(-1/(ad)\le J-J/2\).
This gives exactly \(E(w)\le2a/d\).

### Smoothing, finite tests and return to the maximum

The sine identity and zero mean double the positive-part integral bound \(2\pi|u|\) to an \(L^1\) bound of \(4\pi|u|\).
The fourth-power kernel has mass one after division by \((2q^3+q)/3\) and degree \(2q-2\le d\).
Each side of the split at \(1/(2q)\), counting both signs of the variable, contributes at most \(q^2/4\) to the unnormalized first moment.
Even averaging consequently gives \(3\pi/(2q)\le3\pi/d\) in (16).
Reflection extracts exactly the leading and exterior terms in (17).
The Poisson identity follows first at radii below one by geometric summation and then by \(L^1\) contraction, covering every nonzero reflected root, with the boundary case given by translation alone.
A zero root contributes zero.
The preserved mean permits centering the weight at \(1/2\), giving \(3\pi n/(2d)\le5n/d\).
Division by eight yields norm at most \(1/16\), energy at most \(1/(32d)\) and the ordinary test bound \((m(A)/2+6n/d)/8\).
At \(F\) the loss is at most five before division, so (19) gives the upper constant \(6\) and multiplier \(8\).

The coefficient bound \((2\mathrm e)^n\) and the degree cutoff give a finite list.
The norm bounds the Fourier coordinates and all constraints are closed, so the maximum exists on a compact set containing zero.
The cosine recurrence permits the stated critical-point test, including the constant case.
The mean and pointwise upper bound on \(g_A\) give \(\|g_A\|_1\le m(A)+2n\log2\), which suffices for \(m(A)\ge n\).

The Fourier convention in (20) pairs \(\widehat f(h)\) with \(b_h\) under the real part.
In (21) the diagonal costs at most \(n\log(1/(1-r))\).
The damping factor is \(\sqrt r\) per ordered off-diagonal pair.
Reflection gives equality across the circle and the disk inequality on either common side.
Each radial denominator occurs \(2(n-1)\) times, and the ordered distances contribute \(|\operatorname{disc} A|/|a|^{2n-2}\).
This restores the full \(2(n-1)m(A)\) for nonmonic inputs.
Separability and the top row of the Sylvester determinant of \(A,A'\) give a nonzero integral discriminant, including value one at degree one.

For \(x=n/d>16\log(2d)\) the choice \(r=e^{-1/n}\) gives \(1-r\ge1/(2n)\), \(r^h\ge e^{-1}\) through \(d\) and \(\log(2n)+1\le2x\).
The Cauchy–Schwarz term is at most \(\sqrt{\mathrm e\,x(x+m(A))/16}\le(x+m(A)/2)/2\).
Adding \(m(A)/8\) stays within (6).
Contents and multiplicities extend the bound to all polynomials avoiding \(F\).
Changing the sign of a maximizer makes its exceptional integral nonnegative.
Then \(1/2+f\) passes both tests away from \(F\), and every extra copy of \(F\) adds \(m(F)/2+\mathcal B(F)\ge0\) to the first integral.
This gives the lower side of (8) with coefficient one on \(\mathcal B(F)\).

### Arithmetic scope and logical limits

The \(g\) coefficients from degree \(2g-1\) through \(g\) are independent coordinates on the reciprocal perturbations.
The test uses the full polynomial and its exact exception, and the determinant uses integer resultants.
No injectivity of the single optimized value follows.

For \(0<m(A)<\log\theta<\log2\), removing zero roots leaves both endpoints of absolute value one and trivial content.
Additivity selects a positive-measure unit factor.
I checked the descent directly in C231 v1, whose adopted finding in R515 is a self-review.
Over each embedding of \(L=\mathbb Q(\alpha^n)\) the \(e\) extensions have equal root modulus.
Their product gives \(m(\alpha)=f\,m(\gamma)\) for the relative norm \(\gamma\) with \(f=[L:\mathbb Q(\gamma)]\).
Here \(e=[\mathbb Q(\alpha):L]>1\).
The norm remains a unit of degree \(d/(ef)<d\) at every drop.
Termination thus gives positive \(\mu\le m(A)\) with all positive powers preserving degree.
Smyth's strict threshold gives reciprocity at this endpoint, and the distinct inverse pairs persist under powering with no fixed point.

Since \(\mu<1\), the first \(j\) with \(2^j\mu\ge1\) gives \(1\le2^j\mu<2\), and further powers still preserve degree.
With \(c=\log(2)/6\), (3) and (8) imply \(2\sqrt{c(j+1)}\le7+8B+c\) under the proposed bound.
Thus \(j+1\le L_B\) and \(m(A)\ge2^{-j}\ge2^{1-L_B}\), giving (22) also after including the complementary branch \(m(A)\ge\log\theta\).

Gap failure would force \(j\to\infty\) and the stated divergent lower bound along actual powered inputs.
By attainment and sign symmetry, the exact negation of the proposed bound is that for every \(B\ge0\) there exist \(F\in\mathcal F\) and \(f\) satisfying (6)–(7) with \(I_f(F)>B\).
Such pairs alone supply no small ancestors and do not refute G0001.
At \(n=d\), (21) gives the displayed residual logarithmic loss.
The cosine example has positive coefficient \(1/16\) at \(d\), zero mean and energy \(1/(256d)\).
Equation (20) bounds its integral by \(n/(16d)\) even for repeated roots, confirming the obstruction to a uniform \(o(1/d)\) energy bound.

I found no outstanding source issue affecting these uses.
I reused the recorded primary inspections for the other external inputs and checked their hypotheses and conventions.
The older monic energy estimates and the rounding estimate identify methods whose extensions and constants were checked here.
I did not re-audit the original external proofs or check unrelated applications in the dependency files.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole proof](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole proof](#finding) | [Context](../../claims/Yin_C_G0147_v225.md#origin) | Task scope and the two motivating comparisons only. |
| [Whole proof](#finding) | [Statement](../../claims/Yin_C_G0147_v225.md#statement) | Total log measure, circle probability, Fourier conventions and pair height. |
| [Whole proof](#finding) | [Cost](../../claims/Yin_C_G0147_v225.md#cost) | All admissible triples, common factors, degree denominator, infimum and elementary bounds. |
| [Whole proof](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v225.md#tower) | All allowed towers and triples, (2)–(3), including index zero. |
| [Whole proof](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v225.md#weights) | The asymmetric tests, attained maximum and exact energy bound (4)–(5). |
| [Whole proof](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v225.md#finite) | Feasible class, exceptional factor, finite list, extension and both inequalities (6)–(8). |
| [Whole proof](#finding) | [Determinant](../../claims/Yin_C_G0147_v225.md#proof) | Full proof (9)–(12), cancellation, both resultant bounds, constants and product example. |
| [Whole proof](#finding) | [Primal lists](../../claims/Yin_C_G0147_v225.md#dual) | Contents, even maximization, independent multiplicities, real approximation and lower bound (13). |
| [Whole proof](#finding) | [Moment limits](../../claims/Yin_C_G0147_v225.md#compact) | Dyadic selection, norm convergence, singular integrands and attainment. |
| [Whole proof](#finding) | [Separation](../../claims/Yin_C_G0147_v225.md#separation) | Finite incompatibility, downward closure, sign and normalization of the normal, and reverse inequality. |
| [Whole proof](#finding) | [Energy identity](../../claims/Yin_C_G0147_v225.md#energy) | Zero mass, bounded density, uniform limit and signed Fourier identity (14). |
| [Whole proof](#finding) | [Two circles](../../claims/Yin_C_G0147_v225.md#arithmetic-measure) | All univariate tests, normalized product test, integrability, both cross terms and radius limit. |
| [Whole proof](#finding) | [Direct energy](../../claims/Yin_C_G0147_v225.md#direct-energy) | Weighted Vandermonde maximum, diagonal, upper limit (15), real determinant, lattice point and integrated lower test. |
| [Whole proof](#finding) | [Approximation](../../claims/Yin_C_G0147_v225.md#smoothing) | Second difference, normalized kernel, all root types and losses in (16)–(19). |
| [Whole proof](#finding) | [Finite cutoff](../../claims/Yin_C_G0147_v225.md#cutoff) | Coefficient finiteness, compactness, norm constraint and large measures. |
| [Whole proof](#finding) | [Discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Fourier sign, nonmonic (21), large degrees, constants, contents and multiplicities. |
| [Whole proof](#finding) | [Converse](../../claims/Yin_C_G0147_v225.md#converse) | Choice of sign, both tests off the exception and the first test on its multiples. |
| [Whole proof](#finding) | [Conditional gap](../../claims/Yin_C_G0147_v225.md#criterion) | Full arithmetic input, interval, descent, reciprocal powers and exact unrestricted implication (22). |
| [Whole proof](#finding) | [Limits](../../claims/Yin_C_G0147_v225.md#limits) | Necessary divergence, precise negation, degree loss and single-frequency example. |
| [Whole proof](#finding) | [Individual assignment](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope only. |
| [Whole proof](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and primitive reduction. |
| [Whole proof](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives, for comparison only. |
| [Whole proof](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Current original-input requirement and restrictions on routes only. |
| [Whole proof](#finding) | [C147 v206](../../claims/Yin_C_G0147_v206.md#powers) | Motivation from reduced signed products only. |
| [Whole proof](#finding) | [C901 v14](../../claims/Yin_C_G0901_v14.md#dual) | Motivation from cyclotomic separation only. |
| [Whole proof](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total measure and integrable circle zeros. |
| [Whole proof](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) for center-nonzero factors and boundary zeros. |
| [Whole proof](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Definition (1) with common factors allowed. |
| [Whole proof](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker attribution for the nonzero irreducible case and normalization. |
| [Whole proof](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3), integer norm and the initial unit reduction only. |
| [Whole proof](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal contraction on monic coefficient vectors, including repeated residues. |
| [Whole proof](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | MP10, Theorem 1.1(ii), p. 184, for the integral companion raised to consecutive prime powers. |
| [Whole proof](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | Inequality (1) only, including one constant row. |
| [Whole proof](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, exterior roots and analytic root on a neighborhood of the closed disk. |
| [Whole proof](#finding) | [Truncated determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Column normalization, determinant and vanishing logarithmic error. |
| [Whole proof](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor attribution for the strictly positive Laurent polynomial. |
| [Whole proof](#finding) | [BV04](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1, Example 2.20, finite-dimensional strict point separation. |
| [Whole proof](#finding) | [OS23 edition](../literature/OS23/readme.md#edition) | Version 2 of 5 April 2024, matching the primary HTML and PDF. |
| [Whole proof](#finding) | [OS23 condition](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Equation (3) for all nonzero univariate integer polynomials. |
| [Whole proof](#finding) | [OS23 implication](../../literature/pdf/OS23--arxiv-v2.pdf#page=6) | Theorem 1.8(1) to (2), equation (10) at two variables, statement and applicability only. |
| [Whole proof](#finding) | [L453 v2](../../ledger/Yin_L_G0453_v2.md#fixed-test-limits-and-os23-scope) | Source scope and distinction from finite atomic product tests. |
| [Whole proof](#finding) | [C147 v205](../../claims/Yin_C_G0147_v205.md#application) | Strict volume argument on the integer lattice only. |
| [Whole proof](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2, attribution for half-body and difference. |
| [Whole proof](#finding) | [C147 v51](../../claims/Yin_C_G0147_v51.md#cutoff) | Fourth-power kernel and midpoint cancellation method. |
| [Whole proof](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability kernel (1.15)–(1.16) and Proposition 1.20. |
| [Whole proof](#finding) | [C147 v45](../../claims/Yin_C_G0147_v45.md#energy) | Monic reflected estimate (2) with conjugated parameters. |
| [Whole proof](#finding) | [C926 v18](../../claims/Yin_C_G0926_v18.md#distances) | Monic separable ordered-distance comparison (4) only. |
| [Whole proof](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Reciprocal perturbation space and full coordinate rank. |
| [Whole proof](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D on degree-lowering relative norms. |
| [Whole proof](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree, unit and positive measure, termination in existence scope. |
| [Whole proof](#finding) | [Smy08 comparison](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocity convention and survey threshold in the earlier reduction. |
| [Whole proof](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for a nonzero algebraic integer other than one. |
| [Whole proof](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Recorded primary inspection and inapplicability of the coefficient lemma endpoint issue. |
| [Whole proof](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Earlier independent check of C911 v1 powering and descent. |
| [Whole proof](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Earlier independent check of the coefficient contraction and iteration. |
| [Whole proof](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Matrix congruence and prior MP10 source inspection only. |
| [Whole proof](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent analytic factor and Sylvester estimate through (1). |
| [Whole proof](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained norm argument, compared at the embedding product and termination. |
| [Whole proof](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rank and the distinction between observations and output dimension. |
| [Whole proof](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Pair-height convention at common zeros. |
| [Whole proof](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Strict-volume reasoning and prior Fuk19 source check. |
| [Whole proof](#finding) | [R1303](Yin_R_G1303_v1.md#finding) | Kernel normalization and midpoint method only. |
| [Whole proof](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Monic reflected product and ordered pairs. |
| [Whole proof](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Separable monic discriminant calculation and diagonal only. |
