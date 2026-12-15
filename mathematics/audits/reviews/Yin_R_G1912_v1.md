---
author: Yin
---

# Simultaneous restrictions on prescribed factors under convolution and circular heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:03 UTC I found [C917 v203](../../claims/Yin_C_G0917_v203.md#statement) supported, including the [finite tests](../../claims/Yin_C_G0917_v203.md#tests).
For each weak limit of the initial \(V_N\) root probabilities, a further subsequence gives one \(\omega\) for the whole fixed factor and one \(w\) for the heat evolution.
The conclusion requires fixed \(P,Q\), even \(N\to\infty\), exact divisibility (1) and finite limiting scaled time, including zero.
It gives necessary conditions only.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the locator, digest and requested checks.
I verified SHA-256 `79DA0F3CCCA6022468311A3AE68DA6D9D066E1903E9840C9EA40BE3D29218FFA` before reading the working file.
I reviewed all 286 lines (17,075 bytes) before any decision append.
I read the rules and Task scope, examined the statement, proof, required mathematical inputs and source records, and formed my first findings before consulting prior project verdicts.
I then compared the applicable decisions, findings and bindings and completed the source checks.
The first 595 lines of v193 and 404 lines of v195 match the digests reviewed in R1897 and R1901 respectively.
I checked the required argument in v206 directly on the 279-line working file with SHA-256 `FC46568EF0C605BF9769AAFD940AE0E3E0916BBA03CB9BC7E90A45A42DB04482`, independently of R1911 and without using v205.
There was no local `mathematics/erratum.md`.

### Uniformity under a swap

The coefficient multiplier is \(k_j/\binom Nj\).
For \(V_N\), both inputs have measure one, so the composition bound and the two unit end coefficients force every root onto the circle.
For the complex polarization take \(R'>R\) so close to \(R\) that every \(|R'a_s|<1\).
The input with factors \(1+R'a_s Z\) has measure one even for complex entries, and at \(Z=z/R'\) the convolution equals \(f(\mathbf a;z)\).
Constant term one and measure at most one exclude interior zeros, since any such zero would increase the measure above the modulus of the constant term.
For zero entries the full-degree approximants converge uniformly on compact sets, and a small circle isolating a putative zero gives the strict Rouché comparison.
The constant term excludes an identically zero limit.

Put \(\delta=(R^{-1}-1)/2\) and \(B_R=(1+R)/(1-R)\).
On the polydisk of radius \(1+\delta\), a nonconstant affine slice has its zero at distance at least \(\delta\) from the current entry.
Thus \(|L_i|\le1/\delta\), also for constant slices.
The aligned complex direction in a disk of radius \(\delta\) gives \(\sum_j|\partial_{a_j}L_i|\le\delta^{-2}\) with no dimension factor.

Writing \(f=A+a_k B\) makes the numerator \(A B_i-A_i B\), independent of \(a_k\) and at most quadratic in \(a_j\).
Swapping \(j,k\) fixes \(i\) and takes the selected derivative exactly to \(D_k(v,u)\).
Changing \(u\) to \(v\) in slot \(k\) costs at most \(B_R^2\) from the squared denominator.
Interpolating the numerator in slot \(j\) costs at most \(2\) per basis value on the unit disk, with another factor \(B_R^2\) for its denominator comparison.
For each fixed interpolation node the vectors used in the sum differ from the original vector only in slot \(j\), independently of \(k\).
Consequently
\[
 (N-2)|\partial_{a_j}L_i|\le 6 B_R^4\delta^{-2}.
\]
This gives (5) even at \(N=3\) since \(N/(N-2)\le3\).
No equality of derivatives at unequal entries of the original vector is presumed.

### Approximation for the whole factor

At the zero slots symmetry gives a common logarithmic derivative.
Conjugation permutes the padding entries and fixes the real kernel, so \(\omega_N(\bar z)=\overline{\omega_N(z)}\).
The forbidden radius \(1/|z|\) bounds its modulus by \(|z|\), with value zero at zero.
Each slot replacement has the exact affine ratio used in (6).
Integrating (5) along the preceding segments costs \(O_R(d/N)\) in the next derivative, and the bounded product has fixed length \(d\).
The denominator at the original vector stays fixed in interpolation, so the error for arbitrary fixed complex entries costs at most the vertex error times \(\prod_j(|b_j|+|1-b_j|)\).
This covers exterior slot values without integrating through possible zeros.
For all ones the approximating denominator has modulus at least \((1-R)^d\), so the true ratio to the initial value is bounded away from zero for all sufficiently large \(N\).
This gives (7) uniformly over padding and kernel, with constants allowed to depend on \(P,R\).

First select the given weak limit \(\sigma\), then take the diagonal Taylor subsequence for \(\omega_N\).
The coefficient bound one gives geometric tails on every compact subdisk, preserving the disk bound, the fixed zero and conjugation symmetry.
For the identity kernel the product formula gives \(\omega_N(z)=z\), and the extra mass at \(-1\) is \(d/N\).

### Heat and the order of the limits

In v193 the pair equation follows by implicit differentiation of the polynomial heat equation at simple roots.
Exterior interactions cancel in the derivative of the logarithmic measure, and every remaining interaction with a smaller radius contributes with the decreasing sign.
The discriminant in \(e^{-s}\) is nonzero at zero, where the polynomial is \(z^N+1\).
Continuity of the root multiset across finitely many collisions therefore prevents growth from zero measure even with repeated initial roots.
This applies both to \(V_N\) and to \(K_N\).

The two diagonal operations commute, so (7) with the evolved kernel bounds \(R_N\) uniformly for all scaled times on a slightly larger compact subdisk.
Cauchy's estimate there bounds \(\mathcal D^2 R_N\) on the smaller one.
In the product rule for \(A=R_N B\) the terms multiplying \(R_N\) cancel, and the cross term is \(2(\mathcal D B/B)\mathcal D R_N/N\).
This gives precisely the sign and factor of \(G_N\) in (8).
Taking the logarithmic derivative of \(B=\prod_v(1-z\bar v)\) gives the stated probability transform \(1-2\mathcal D B/(NB)\) even at collisions.

In v195 all logarithmic radii now vanish, so the error in the angular equation is zero.
The pair sum of the divided differences removes the diagonal \(Na_k\) from each mixed power sum, giving \(N(N-k)a_k\) as the remaining linear term.
This yields transport coefficient one and viscosity \(1/N\).
The field \(ZG_N\) is continuous in time and Lipschitz on compact subdisks, and \(\rho'=\rho\Re G_N\) keeps the backward solution in \(|Z|\le |z|\), with the zero path at zero.
For \(|z|\le R\) the change of the transform is bounded by integrating \(2\rho'/[N(1-\rho)^2]\) across the simple intervals with continuous endpoints.
Thus the transform anywhere on the path differs from its final value by at most \(2/[N(1-R)]\).
Equation (8) bounds the change of the ratio along that same path by \(O_{P,R}(t_N/N)\).

For v206 (5) the circle polynomial here is \(V_N\) itself, of degree \(N\) and scaled time \(Ns_N=t_N\).
On any further weakly convergent subsequence of final root measures the final transforms converge locally uniformly to \(G\) by the geometric series, while the initial ones converge to \(G_\sigma\).
The initial point is \(z\exp(-t_N G_N(t_N,z)+O_R(t_N/N))\).
Its limit \(w=z\exp(-tG)\) satisfies \(G=G_\sigma(w)\) by the comparison at time zero and compact containment.
On \(|W|=r\) with \(|z|<r<1\), the modulus of \(z\exp(-tG_\sigma(W))\) is at most \(|z|\).
Rouché gives exactly one solution counted with multiplicity, and every solution lies in \(|W|\le |z|\).
This determines the same \(G,w\) on every such subsequence, giving local uniform convergence along the selected sequence.
The inverse identity implies injectivity and, by differentiation, \(w'\ne0\).
At \(t=0\) one has \(w(z)=z\).
Evaluating (7) at the moving initial points is valid on each compact subdisk and gives (2) with the already selected \(\omega\).
No limit of time-dependent choices of \(\omega\) is needed.

### Simultaneous assignments, positivity and multiplicity

The denominator has no interior zeros and the limit equals one at zero.
Cauchy's estimate preserves all derivatives of orders below \(n_i\) that vanish at \(z_i\).
Thus \(p_i\) is an interior root of \(P\), and \(\omega\) cannot be constant since it fixes zero and \(P(0)=1\).
The \(z_i\) and \(p_i\) are nonzero by the unit constant coefficients.
The inverse identity makes the \(u_i\) distinct and nonzero, and uniqueness together with real symmetry gives conjugate assignments.
Since \(w'(z_i)\ne0\) and the limiting denominator is nonzero, the order at \(z_i\) is exactly \(m_{p_i}\operatorname{ord}_{u_i}(\omega-p_i)\).
This justifies the ceiling in (4), including when different nodes have the same image.

For (3) the sum of the two transform kernels cancels the factor \(2(1-u_i\overline{u_j})\), leaving the Gram integral in the proof.
For the other matrix, integrating on radii below one and then taking increasing limits of the weighted coefficient sums proves contractivity of multiplication by \(\omega\).
With the first variable linear, the adjoint multiplier on \(k_{u_i}\) is \(\overline{p_i}\).
The decrease in squared norm on \(\sum_i a_i k_{u_i}\) is the quadratic form of the second matrix in (3), with coefficients \(\bar a_i a_j\).
Both checks include the index zero, where \(G_\sigma(0)=1\) and \(\omega(0)=0\).

For the original nodes \(c_i=b_i+t\Re h_i\), and the Poisson kernel is at least \((1-|u_i|)/(1+|u_i|)\).
For a fixed \(p\) the indicated finite disk factors divide \(g\) holomorphically and approach modulus one uniformly on circles increasing to the boundary.
The maximum modulus bound on the quotient includes the constant case and gives \(|p|\le\prod_{p_i=p}|u_i|^{\lceil n_i/m_p\rceil}\) at zero, with the empty product allowed.
Taking negative logarithms gives the asserted direction.
For the identity kernel \(p_i=u_i\), so assignments are injective and \(n_i\le m_{p_i}\).
For \(t>0\) the values \(t h_i\) themselves give compatible logarithms, with no principal branch requirement.

### Sources and limits of this finding

I found the source evidence adequate for these uses.
I accepted the complex de Bruijn–Springer inequality at statement scope from the retained Pri08 reading, L461 and the explicit complex-coefficient check in R1897.
The author-hosted PDF was inaccessible to my reader.
I checked the disk estimates, the compactness statement and the two comparisons with McCarthy and Zhong at the locators below.
The disk estimates apply on neighborhoods of the closed subdisks used, and weak convergence on the compact circle applies to real and imaginary parts separately.
McCarthy's matrix is the transpose of the second matrix in (3).
Zhong uses positive time and excludes Haar initial data in the cited setup.
For conjugation-invariant data in that range the exponent agrees at source time \(2t\).
The local argument also covers Haar data and zero time.
I used no external interpolation sufficiency or free-probability limit and did not re-audit the original source proofs.

The general kernel construction alone has no injectivity guarantee for \(\omega\).
For example, before imposing (1), \(K_N=1+z^N\) gives \(f=1+z^N\prod_s a_s\), so the last derivative vanishes with the other zero slots present.
It gives no admissible divisor with an interior root.
For each specified nonzero padding, multiplication uses all coefficients of \(P\) and is injective by cancellation, even over the reals.
A kernel can discard coefficients, and the finite tests supply no recovery or integrality assertion.
The estimates do not give uniformity for varying records.
Failure for one prescribed pair or one limiting regime would leave the other choices in v193 (C) available.
Negating a specified version of (C) requires an eligible nonterminal record for which every allowed choice of degrees, padding, kernel, time and divisor fails its requirements.
Even that negation alone would leave both alternatives of the unrestricted Task to be decided.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v203.md#statement) | All hypotheses, (1), every initial weak limit, further subsequence, (2), uniqueness, injectivity, derivative and identity kernel. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0917_v203.md#tests) | All assignments, conjugation, (3), (4), multiplicities and logarithms at positive time. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G0917_v203.md#polarization) | Complex inputs, zero slots, affine bounds, directions, swap, interpolation and dimension dependence in (5). |
| [Finding](#finding) | [Fixed factor](../../claims/Yin_C_G0917_v203.md#limit) | Common derivative, (6), vertex extension, division in (7), compact convergence and identity case. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G0917_v203.md#transport) | Both heat evolutions, uniform derivatives, (8), backward integration and all limit passages in (2). |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G0917_v203.md#matrices) | Vanishing orders, root matching, Gram identity, contraction and adjoint convention, including the origin. |
| [Finding](#finding) | [Budget](../../claims/Yin_C_G0917_v203.md#budget) | Radial bound, finite disk factors, boundary limit, logarithms and identity specialization. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v203.md#scope) | Source roles, general map construction, full input, degree dependence and limits on implications. |
| [Finding](#finding) | [v193 measure](../../claims/Yin_C_G0917_v193.md#statement) | Total logarithm and nonterminal record convention only. |
| [Finding](#finding) | [v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | Unsigned binomial normalization, scaled heat multiplier and preservation of the kernel class. |
| [Finding](#finding) | [v193 heat](../../claims/Yin_C_G0917_v193.md#heat) | Simple-root motion, sign, collisions, continuity and persistence of zero measure. |
| [Finding](#finding) | [v193 transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Pri08 substitution, unit end coefficients, reciprocity and observation before convolution. |
| [Finding](#finding) | [v193 condition](../../claims/Yin_C_G0917_v193.md#condition) | Quantifiers and sufficiency of the integral factor mechanism as a scope comparison only. |
| [Finding](#finding) | [v195 setting](../../claims/Yin_C_G0917_v195.md#statement) | Even degrees and monic real reciprocal evolution. |
| [Finding](#finding) | [v195 radii](../../claims/Yin_C_G0917_v195.md#dissipation) | Time scaling, angular velocity and vanishing radial error for circle roots. |
| [Finding](#finding) | [v195 moments](../../claims/Yin_C_G0917_v195.md#angular) | Transform, pair sum and (6)–(7) with zero radial error. |
| [Finding](#finding) | [v195 characteristics](../../claims/Yin_C_G0917_v195.md#characteristics) | Backward solution, compact containment and (8) for zero initial logarithmic measure. |
| [Finding](#finding) | [v206 setting](../../claims/Yin_C_G0917_v206.md#statement) | Probability transform, growing degrees and bounded scaled time only. |
| [Finding](#finding) | [v206 neutral evolution](../../claims/Yin_C_G0917_v206.md#neutral) | Root formula and complete argument for (5), using degree \(N\) and time \(t_N\) for \(V_N\), including inverse and uniqueness. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product over complex coefficients with multiplicity and leading coefficient. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1) and Theorem 1.1 for complex polynomials. |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition, attribution and statement acceptance. |
| [Finding](#finding) | [L461 multiplier](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned composition and measure bound with degree \(N\). |
| [Finding](#finding) | [Weak compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Sequential compactness of probabilities on a compact metric space. |
| [Finding](#finding) | [Wal18](../../literature/pdf/Wal18.pdf#page=65) | Section 7.2, printed pp. 62–65, Proposition 7.2.4 and weak convergence convention. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison with multiplicities for zero exclusion and the inverse equation. |
| [Finding](#finding) | [Sha23 disk comparison](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 on the corresponding closed disks. |
| [Finding](#finding) | [Sha23 derivatives](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 for directions, Taylor coefficients, spatial derivatives and vanishing orders. |
| [Finding](#finding) | [Sha23 maximum](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on interior disks for the holomorphic quotient. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for a quadratic at three distinct nodes. |
| [Finding](#finding) | [McC03](../../literature/pdf/McC03.pdf#page=1) | Theorem 1, p. 36, necessary Pick matrix and conjugation convention only. |
| [Finding](#finding) | [Zho15 data](../../literature/pdf/Zho15--arxiv-v3.pdf#page=2) | Preprint v3, pp. 1–2, positive time and exclusion of Haar data in the comparison. |
| [Finding](#finding) | [Zho15 inverse](../../literature/pdf/Zho15--arxiv-v3.pdf#page=3) | Equation (2.2) and Proposition 2.3, pp. 3–4, inverse formula and time change only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent v193 coverage of normalization, circle preservation, complex Pri08 statement and multiplier. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent v195 coverage of scaled angular evolution and (8) specialized to the circle. |
| [Finding](#finding) | [v199](../../claims/Yin_C_G0917_v199.md#statement) | Single exterior pair setting as motivation only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank before convolution, with real injectivity checked separately. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and limits of a necessary test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer-polynomial alternatives for scope comparison only. |
