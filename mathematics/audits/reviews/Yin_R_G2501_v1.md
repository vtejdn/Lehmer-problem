---
author: Yin
---

# Independent review of the recovery threshold and strict past in C933 v204

## Finding

At 2026-12-28T12:01 UTC I found no mathematical gap in [C933 v204](../../claims/Yin_C_G0933_v204.md#statement), including (1)–(8) and the concluding identity and lower bound.
For monic integral \(P\) with \(|P(0)|=1\) and \(0<\mu\le1\), the bounds are uniform in degree after taking the window limit at each fixed input.
The admissible parameters are \(0<b\le(32e^3r^2)^{-1}\), \(c>1\), \(0<\gamma\le1\) and \(\gamma<c-1\).
The constants retain their dependence on the number of exterior roots counted with multiplicity.
The strict-past comparison concerns the clipped error and the profile averaged over an interval of width \(b\).

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the assigned candidate, scope, allocation and startup facts.
I formed and reported my first findings from the candidate and the necessary mathematical inputs before reading their assessments, earlier findings or source records.
I used no development discussion, draft or author defense.
After identifying the Auerbach basis construction I checked the added attribution and verified that it leaves the argument unchanged.
The final candidate before assessment has SHA-256 `F722B0F8B32458C5AC6743FDDFBEBEE834F9833C2DEB843A72373F674893AEBE`.

### From the expanding space to finite boxes

The transpose companion action is invertible over the integers and preserves Haar measure.
The real expanding subspace has dimension \(r\ge1\) and its determinant in absolute value is \(e^\mu\), also for conjugate pairs and repeated roots.
The first \(d\) successive readings of \(U^{-d}u\) give its coordinates and equal the first \(d\) strict-past readings of \(u\) in reverse order.
Thus the rows span and their exponential decay up to a polynomial makes \(H\) a norm.
Applying v200 (2) to \(Uu\) gives \(\mu|\ell u|\le(e^\mu-1)H(u)\) and \(H(Uu)=H(u)+\mu|\ell u|\).

The maximal determinant is positive by full dimension.
Replacing a column by \(u\) multiplies the determinant by \(f_i u\), giving the claimed dual norm at most one, with equality at \(v_i\).
The basis rows of \(D_j\) are \(f_iA^j\) and remain bounded by \(H\).
On \(D_0\) the expansion in the \(v_i\) gives \(H\le rR\).
For \(j\le n\), the bound \(j\mu\le1+\mu\le2\) gives \(H\le e^2rR\) on \(D_j\).
Applying \(A^k\) cannot increase \(H\).
Taking differences and using the first-coordinate estimate proves (4), including \(k=0\) and \(j=n\).

Haar translation makes \(Y_j\) uniform conditional on \(Z_j\), even if the state parametrization has more than one preimage.
Bayes' formula at a fixed count vector restricts Lebesgue measure on the parameter box to feasible parameters.
After centering at the true phase the conditional law of every mark process is independent of the state and the box center.
Scaling lengths by \(1/b\) gives intensity \(t\), and (4) keeps the entire interval of relevant marks inside one representative interval.
Thus adding independent points beyond that interval preserves feasibility and gives the prescribed independent real processes.
The same extensions can be used for every box.

### Information and the threshold

The width condition gives \(R\ge r\), so v203 (2) applies with each row basis above and \(c+r/(2R)\le c+1/2\).
This gives positive finite volumes, integrable logarithms and the common bound \(0\le S-S_j\le\epsilon\) without a lower bound on the least singular value of the basis matrix.
For finite \(L\) each likelihood is constant on its feasible set conditional on counts.
The ratio at the true state is the reciprocal of the fraction surviving the present observation.
Under \(w=Uu\) the present and \(L\) past rows become the first \(L+1\) strict-past rows, and \(UY_j\) is uniform in \(D_{j+1}\).
Returning to \(u\) multiplies the volume by \(e^{-\mu}\).
The negative log fractions relative to the original box increase to integrable limits, so the two expected log volumes tend respectively to \(S_j\) and \(S_{j+1}-\mu\).

Conditional independence given the state gives \(B_L-B_{j,L}=I(Z_j;\mathcal N_0\mid\mathcal F_L)\ge0\).
The unanchored increments decrease to the rate by stationarity and averaging.
The entropy upper bound in v199 uses the fixed-input Taylor estimate, where each distinct root \(\beta\) of multiplicity \(m\) contributes \(m\) row factors bounded by \(e^{N\log^+|\beta|}\) times a polynomial in the block length \(N\).
Consequently
\[
  0\le n(\mu-I(t))\le S_n-S_0\le\epsilon,\qquad
  0\le\frac1n\sum_{j<n}(I(t)-B_j)
       =\frac{S_n-S_0}{n}-(\mu-I(t))\le\mu\epsilon .
\]
This checks both uses of (5), with no nesting of the boxes required.

Concavity from the finite-window gains gives \(I(\mu)\ge I(c\mu)/c\).
Taking the supremum of these lower bounds gives (2) without assuming an optimizer.
Monotonicity above \(\mu\) and the chord below it give the lower bound for all nonnegative intensities.
The slopes to and from \(\mu\) in v199 then give the claimed bounds on \(1-D\) below and \(D\) above the threshold.
Using the shorter chord from \((1+\alpha/2)\mu\) to \((1+\alpha)\mu\) gives (6).
The deletion estimate uses only conditional common mass, and the two-width estimate needs the first block lower bound \(I_m(t)\ge mI(t)\ge m(1-\epsilon)\mu\).
For fixed admissible \(c,\gamma\) one has \(\log\epsilon=-(\gamma/2)\log(1/b)+O_{c,\gamma}(r+\log r+1)\).
Thus \(r=o(\log(1/b))\) eventually ensures the width condition and makes the loss vanish before taking \(c\) down to one.

### Strict-past errors and profiles

The count bound for a new site holds with any prior by subtracting the nonnegative divergence of its output mixture from the uniform reference law.
It controls differentiation of the Poisson sum, including at zero.
Since \(q\) is the conditional mean of \(q_j\), their integrated squared difference divided by \(b\) has expectation \(P_L(s)-P_{j,L}(s)\) by the interval overlap formula.
The entropy integrand plus \(q^2/2\) has second derivative \(1-1/(1-q)\le0\) in the interior and is continuous at both endpoints.
This gives the factor two in the gain comparison.

A fresh mark has density \((1-q)/(1-b)\), so a mark with \(q=1\) has zero predictive mass.
Conditioning away the excluded event changes the law by total variation \(q\).
The mean change is at most \(b/(1-b)\), and comparison of two marginals costs at most twice that amount.
The Poisson mean \(s(1-b)/b\) therefore gives the loss bound \(2s\).
As the anchored error can only decrease, the integrated error difference on \([0,s_0]\) is at least \(s_0(P_L(0)-P_{j,L}(0))-s_0^2\).
The integrated gain difference on the whole interval is \(B_L-B_{j,L}\).
Averaging and taking the fixed-parameter limit gives \(2\mu\epsilon/s_0+s_0\) as an upper bound.
For \(0<\epsilon\le1\), \(s_0=\mu\sqrt\epsilon\le t\), proving (7).

The random shift in \(p_L\) still integrates over exactly one circle for each realization.
This transfers the squared difference above to the profiles with Jacobian \(1/b\).
By (4) the anchored profile is the unit-interval average of the projected uniform law on the translated feasible set.
Those sets decrease inside a finite box to a set of positive volume, giving convergence of the normalized restrictions in total variation.
Their limit has total variation distance \(1-W_j/W\) from the full real law.
The profile difference has squared \(L^2\) norm at most its \(L^1\) norm, bounded by twice that distance.
Taking expectations uses \(1-W_j/W\le\log(W/W_j)\).
The squared triangle inequality and (7) now give (8).

Conditional on the data and anchor, the true state and a fresh posterior draw have the joint law of two independent posterior samples.
After centering at the truth the loss is \(\min(1,|\ell u|)\) in the box, so the last total variation comparison costs at most \(\epsilon\) in expectation.
This proves (3) after averaging.
At fixed \(P,c\), both profile norms are at most one, so (8) controls the difference of the expected squared norms by Cauchy–Schwarz.
With (3) and the overlap identity this gives the stated formula for \(d_{\rm real}\) as \(b\downarrow0\).
The initial present-site gain dominates \(I(t)/t\ge(1-\epsilon)/c\), while v199 bounds it by \(C\sqrt{D^-(t)}\) in the length limit.
Passing to the width limit gives \(d_{\rm real}\ge1/(C^2c^2)\).
For a single positive expanding root the coordinate \(\ell u\) identifies the line and the past rows are multiplication by \(e^{-(j+1)\mu}\) in that coordinate.
Any coordinate volume factor cancels in the normalized average.

### Source check and limits

I matched the mathematical bodies of v199–v203 to the candidate digests and applicable bindings in R2492, R2496, R2498, R2499 and R2500 respectively.
I checked the interfaces directly and used the earlier independent findings for the unchanged inputs.
The fixed-polynomial width choice in v202 and the shrinking-sequence estimate in v199 serve as comparisons.
The new estimate uses neither pressure limit.
For v203 the recorded geometric Brascamp–Lieb inequality applies to the unit rows resolving the identity with their weights.
Its Lebesgue form gives \(2^r\) for the one-dimensional exponential inputs of mass two.

I checked the opening paragraph of Section 1 on page 1 of Weber and Wojciechowski, [arXiv:1608.00495v2](https://arxiv.org/pdf/1608.00495v2#page=1), and the corresponding [author manuscript](https://www.mimuw.edu.pl/~aweber/ps/AuerbachBases.pdf#page=1).
It identifies the Auerbach basis and the extremal construction.
Every column of a nonzero maximizing tuple lies on the unit sphere by scaling.
The symmetric convex hull has volume \(2^r/r!\) times the absolute determinant by splitting into simplices, so the two maximizations agree over the reals.
The reference supplies attribution only and the local argument proves the needed bound.
I found no remaining source gap at the checked scope.
I did not re-audit all transitive prerequisites, the original external proofs, the development history or Task completion.
The result gives no uniform rate in the length of the observation window and no conclusion on the unrestricted Lehmer gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prediction question](../../claims/Yin_C_G0933_v204.md#origin) | Quantifiers in the earlier results and the distinction between fixed measure and a shrinking sequence. |
| [Finding](#finding) | [Claim](../../claims/Yin_C_G0933_v204.md#statement) | Model, parameters, expanding roots, (1)–(3), both threshold errors and sequence limits. |
| [Finding](#finding) | [Anchor](../../claims/Yin_C_G0933_v204.md#box) | Maximal determinant, norm growth, (4), uniform conditional prior and real lifts. |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0933_v204.md#chain) | Likelihood, Jacobian, log limits, both inequalities in (5) and averaged information loss. |
| [Finding](#finding) | [Other intensities](../../claims/Yin_C_G0933_v204.md#threshold) | Concavity, slopes, (6), deletions and the substitution in the mixed-width bound. |
| [Finding](#finding) | [Strict past](../../claims/Yin_C_G0933_v204.md#past) | Conditional gain, total variation per mark, integration and (7). |
| [Finding](#finding) | [Profiles](../../claims/Yin_C_G0933_v204.md#profile) | Random centering, (8), (3), the limiting identity, lower bound and one-dimensional case. |
| [Finding](#finding) | [Haar observations](../../claims/Yin_C_G0933_v199.md#statement) | Polynomial and count conventions, normalized errors, (1) and the shrinking-sequence comparison. |
| [Finding](#finding) | [Block information](../../claims/Yin_C_G0933_v199.md#information) | Constant likelihood, count bound, subadditivity, infimum formula and entropy upper bound. |
| [Finding](#finding) | [Gains](../../claims/Yin_C_G0933_v199.md#derivative) | Fresh-mark density, interval overlap, derivatives, monotonicity and two-sided slopes. |
| [Finding](#finding) | [Boundary increment](../../claims/Yin_C_G0933_v199.md#causal) | Integrated last-site gain and square-root inequality for past-only prediction. |
| [Finding](#finding) | [Common mass](../../claims/Yin_C_G0933_v199.md#translation) | Finite-site survival in (6) and the positive expanding mode. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0933_v199.md#deletion) | Common-mass comparison in (8) and the restriction on the selection of missing sites. |
| [Finding](#finding) | [Two widths](../../claims/Yin_C_G0933_v199.md#mixed) | First-block lower bound, ordered second observations and (9) with omissions. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Selected observation model, estimation bounds and evidence. |
| [Finding](#finding) | [Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Fixed-input Gram determinant (13) with repeated and neutral roots. |
| [Finding](#finding) | [Contracting rows](../../claims/Yin_C_G0933_v200.md#statement) | Norm hypotheses and weighted integral used by the real-volume estimate. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0933_v200.md#growth) | Shift of the norm and the first inequality of (2) evaluated one step forward. |
| [Finding](#finding) | [v200 decision](../../claims/Yin_C_G0933_v200.md#decision-absolute-volume) | Selected growth and integral results. |
| [Finding](#finding) | [Observability](../../claims/Yin_C_G0933_v201.md#scope) | Expanding subspace, generalized eigenvalues, determinant and spanning by strict-past readings. |
| [Finding](#finding) | [v201 decision](../../claims/Yin_C_G0933_v201.md#decision-negative-moments) | Selection of the spanning argument only. |
| [Finding](#finding) | [Fixed-input pressure](../../claims/Yin_C_G0933_v202.md#statement) | Width limit at fixed polynomial, for comparison. |
| [Finding](#finding) | [Fixed-input recovery](../../claims/Yin_C_G0933_v202.md#conclusion) | Dependence of width on the input and separate length limit. |
| [Finding](#finding) | [v202 decision](../../claims/Yin_C_G0933_v202.md#decision-fine-exclusions) | Selection of the fixed-input result. |
| [Finding](#finding) | [Real exclusions](../../claims/Yin_C_G0933_v203.md#statement) | Exact rows, intensity, box basis, independent center and integrable log bound (2). |
| [Finding](#finding) | [Real determinant estimate](../../claims/Yin_C_G0933_v203.md#determinants) | Frame hypotheses and the bound in (3). |
| [Finding](#finding) | [Real cell estimate](../../claims/Yin_C_G0933_v203.md#partition) | Grid phases, stationarity and control of reciprocal volume. |
| [Finding](#finding) | [Logarithmic loss](../../claims/Yin_C_G0933_v203.md#loss) | Positive volume, integrability, weighted loss and constants used for each box. |
| [Finding](#finding) | [v203 decision](../../claims/Yin_C_G0933_v203.md#decision-translated-cells) | Adoption of the translated box estimate and its independent review. |
| [Finding](#finding) | [R2492](Yin_R_G2492_v1.md#finding) | Threshold, derivative, last-site, deletion and mixed-width proofs of v199. |
| [Finding](#finding) | [R2496](Yin_R_G2496_v1.md#finding) | Norm growth and weighted integral of v200. |
| [Finding](#finding) | [R2498](Yin_R_G2498_v1.md#finding) | Expanding subspace and observations of v201. |
| [Finding](#finding) | [R2499](Yin_R_G2499_v1.md#finding) | Quantifiers and fixed-input pressure limit of v202. |
| [Finding](#finding) | [R2500](Yin_R_G2500_v1.md#finding) | Real translated boxes, positivity and logarithmic loss of v203. |
| [Finding](#finding) | [Geometric data](../literature/BCCT08/Yin_U001.md#geometric-data) | Recorded Lebesgue and unit-row conventions used in v203. |
| [Finding](#finding) | [Geometric inequality](../literature/BCCT08/Yin_U001.md#gaussian-frame) | Recorded Proposition 2.8 at statement scope for the normalized frame. |
| [Finding](#finding) | [WW16](../literature/WW16/readme.md#edition) | Section 1, first paragraph on page 1 of arXiv:1608.00495v2, for Auerbach attribution only. |
| [Finding](#finding) | [Prediction test](../../strategies/Yin_S_G0043.md#threshold) | Opening question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the intermediate result. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction from the full gap question. |
