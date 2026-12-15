---
author: Yin
---

# Exterior roots, neutral padding and the limiting time for a factor

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:50 UTC I found [C917 v202](../../claims/Yin_C_G0917_v202.md#statement) supported for the degree-indexed limits in (1)–(4).
In (4) I take limit points as \(N\to\infty\) through the even degrees admitting the stated divisors.
This qualification matters for the phrase “any unbounded sequence” at [the factor assertion](../../claims/Yin_C_G0917_v202.md#time).
A reading that includes subsequential limits from repeated visits to a bounded degree is false, as shown below.
The strict improvement counts exterior roots with multiplicity.
Sharpness for a prescribed factor has exactly the single-positive-pair scope of v199.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `97E15C70DE23C33560D78B2506B927096AF6FAB637AF53DA8ED9402CC7A02F29` before inspecting the working file.
I reviewed all 235 lines (13,222 bytes) before any decision append.
I read the applicable rules, Task and allocation, examined the claim, its mathematical inputs and the source records, and formed my first findings before consulting the earlier reviews of those arguments.
I then compared the selected decisions, relationships, bindings and reviewed texts, checked the original passages identified below and tested the degree quantifier.
I found no local `mathematics/erratum.md` or relevant pending source objection.
This finding makes no Claim or Task decision.

### Heat and the evolving padding

Both degrees \(N\) and \(n=N-d\) are positive and even.
Monic reciprocity fixes both extreme coefficients at one and pairs every interior root with an exterior inverse.
This gives \(m(P)=\sum_i a_i\), including repetitions, without any zero root.
In v193 the generator is \(z^2\partial_{zz}-(N-1)z\partial_z\).
At simple times the exterior interactions cancel in the derivative of the total log measure, and each reflected partner contributes \(\coth v_i\) to \(-m_s'\) for log radius \(v_i\).
The remaining interior and neutral terms give at least \((N-2)\tanh(m_s/2)\) by concavity and the ordered sum \(2(k_s-1)m_s\) for \(k_s\) exterior roots.
Thus \(Y=\cosh m_s-1\) satisfies \(-Y'\ge 1+(N-1)Y\) on simple positive intervals.
The discriminant in \(e^{-s}\) is nonzero at zero, where the polynomial is \(z^N+1\).
Continuity joins the finitely many intervals and prevents a positive component from starting at zero.
This verifies monotonicity and, in degree \(n\), preservation of all the padding roots on the circle even from collisions.

For \(F_N\) the constant term gives the product in v202 and logarithmic differentiation gives \(G_N\) with the conjugated circle variable and factor \(2/n\).
In v195 the angular equation applies to the actual neutral input with \(m(C_N)=0\), so all radial error terms vanish.
For the evolving transform \(G(u,z)\) in v195, the moment equation gives transport coefficient one and a positive sign on \(n^{-1}(z\partial_z)^2G\) in scaled time.
Along the backward characteristic the radius \(\rho\) never exceeds the terminal radius and satisfies \(\rho'=\rho\Re G\) in forward time.
For each summand \(g=(1+\xi)/(1-\xi)\), the bound on \(\lvert(z\partial_z)^2g\rvert/\Re g\) is \(2\rho/(1-\rho)^2\).
Integration therefore costs at most \(2/[n(1-r)]\) on every terminal subinterval for \(|z|\le r<1\), also across collisions by continuity.
This use of v195 requires no integer or squarefree hypothesis.

The padding time is \(sn=t_N(1-d/N)\to t\).
It is bounded, so integrating the characteristic equation backwards gives the negative exponent in \(w_N\) with uniform error \(O_r(1/n)\).
At zero the path is constant.
Weak convergence gives uniform convergence of the transforms on each closed subdisk by the geometric series tail bound.
This applies along a convergent subsequence of the final probabilities and to the initial probabilities at the moving points \(w_N\), which stay in the same subdisk.
The endpoint comparison then gives both identities in (5).

For \(|z|<r'<1\), the holomorphic perturbation of \(W\) has modulus at most \(|z|<r'\) on \(|W|=r'\) by positivity of the real part.
Every solution has modulus at most \(|z|\), so the disk count is one with multiplicity throughout the open unit disk, including \(t=0\).
All subsequential transform limits therefore agree, which by sequential compactness gives convergence on the full sequence.
For \(h(p)=p\exp(tG_\sigma(p))\) we have \(h(w(z))=z\).
Differentiation gives \(w'(z)\ne0\), and uniqueness gives \(w(p\exp(tG_\sigma(p)))=p\) whenever the image is interior.

### Ratio, multiplicities and total measure

In the term with indices \(j,l\), subtracting \(j(N-j)+l(n-l)\) from \((j+l)(N-j-l)\) leaves \((d-2j)l\).
This gives exactly the dilation in (6).
For \(|z|\le r<1\), all the integration paths stay in a common larger closed subdisk for large \(N\), since \(sd\to0\).
There \(F_N\) is zero-free.
Differentiation along the real dilation gives \(n(1-G_N(e^u z))/2\), with the same oriented integral for negative endpoints.
The integrand after removal of \(n/2\) converges uniformly to \(1-G(z)\) on these shrinking paths.
The signed length times \(n\) tends to \(t(2j-d)\), while \(sj(N-j)\to tj\).
The combined exponent tends to
\[
 -tj+\tfrac12t(2j-d)(1-G(z))
 =-\tfrac12td(1-G(z))-tjG(z).
\]
The finite sum gives (7) for any such \(t_N\), without a rate of convergence to \(t\).

The prefactor never vanishes and the limit equals one at zero.
The interior condition on \(h(p_i)\) is precisely the strict inequality in (1).
Distinct surviving roots have distinct images by uniqueness, and \(w'\ne0\) preserves the order of every repeated root.
On each isolating circle in the open disk the limiting modulus has a positive minimum, so the uniform error eventually satisfies the strict Rouché inequality.
Uniform convergence also excludes zeros from any disjoint compact set.
The denominator has no disk zeros.

Centering gives a real periodic trigonometric polynomial with at least \(N-2k\) zeros per period.
The order at each old zero drops by at most one under \(1+c\partial_\theta\).
The real smooth function \(e^{\theta/c}T(\theta)\) vanishes at both ends of each cyclic gap, so its derivative supplies the missing count, including a single zero and its translate.
No Fourier multiplier \(1+ic\ell\) vanishes.
The paired factors with \(c=\pm\sqrt{s/L}\) give the limit
\[
 e^{-sN^2/4}(1+s(j-N/2)^2/L)^L\longrightarrow e^{-sj(N-j)}
\]
at fixed \(N,s>0\), with leading coefficient tending to one.
The closed circle retains the lower count by continuity of the root multiset, and \(s=0\) is immediate.
Reciprocity bounds the interior count by \(k\).
For a radius \(r<1\) enclosing all listed roots strictly, their contributions converge by the local counts and separation from zero.
The remaining contribution is at most \(-k\log r\), which tends to zero independently of \(N\).
This includes equality in the survival threshold, extinction of the full list and \(k=0\).
It proves (2) for the heated product before any optional convolution.

### Optimization and time

The multiplier at index \(j\) after both operations is \(e^{-sj(N-j)}k_j/\binom Nj\) in either order.
Both extreme coefficients stay one and the symmetry is preserved.
The de Bruijn–Springer comparison applies to the heated degree-\(N\) polynomial with kernel of multiplicative measure one, so convolution cannot increase its log measure.
The identity kernel \((1+z)^N\) realizes equality for every padding.
This argument needs no interior count after convolution.

All suprema are bounded by \(m(P)\).
Taking a subsequence for the upper limit, padding within \(1/N\) of each supremum and a further weakly convergent subsequence justifies using (2) without a uniform convergence assumption over padding.
Real coefficients imply conjugation symmetry of the limiting probability.
Taking real parts in the kernel gives \(L_i\), whose integral thus equals that of \(B_i\).
For each index the average of the positive part dominates both zero and the average itself.
Summing gives the upper bound by the maximum of the continuous sum over a single common \(u\).
The equal two-point measure at \(u,\bar u\) gives exactly \(B_i(u)\) for every \(i\), including coincident points at either real endpoint.
The proposed power is admissible at every degree, so (2) gives the matching lower limit and proves (3).

A monic real divisor leaves a monic quotient of nonnegative logarithmic measure.
Thus its log measure is at most the output's and \(b\le a\) is necessary.
Since \(|u-p_i|\le1+|p_i|\), every \(B_i\ge\tanh(a_i/2)>0\).
Taking fixed \(T>\max_i a_i/\tanh(a_i/2)\) in (3) makes the supremum eventually less than \(b\).
For each chosen convolution the semigroup and monotonicity extend the exclusion to every \(Ns_N\ge T\).
Hence the scaled times are bounded and (3) applies along every convergent subsequence with \(N\to\infty\).

At a maximizing angle the active sum \(A\) is at least \(b>0\).
The addition law gives \(\sum_{i\in J}\tanh(a_i/2)\ge\tanh(A/2)\), strictly for two or more positive summands.
The derivative of \((A-b)\coth(A/2)\) is \((\sinh A-A+b)/(2\sinh^2(A/2))>0\).
If \(0<b<a\) and \(k\ge2\), positive time therefore gives strict improvement whether \(A<a\) or all indices remain active.
Zero time is already strictly below the bound, and \(b=a\) forces zero limiting time.
Coincident exterior directions do not defeat strictness.

### Sharpness and the degree quantifier in (4)

When \(k=1\) and the expanding root is positive, the two nonneutral roots are simple and equal to \(e^{\pm a}\).
All remaining roots of \(P\) may have arbitrary neutral multiplicities.
The minimum of \(B_1\) occurs at \(-1\), giving the bound \((a-b)\coth(a/2)\).
The sharpness statement invokes v199 only for \(0<b<a\) and a fixed monic target with simple roots \(e^{\pm b}\) and any number of distinct simple nonreal conjugate pairs on the circle, including zero such pairs.

I checked the interpolation and upper comparison behind v199 (1)–(4).
The heated binomial recurrence determines the analytic limit coefficient by coefficient.
At \(x=e^{-b}\) the interior solution maps to \(p=e^{-a}\), with \(\Delta\ge1-(a-b)/\sinh a>0\).
The fixed-time expansion gives \(c=tuh(1+2\lambda u)/\Delta^2\) and \(\beta=tu^2h^2/\Delta>0\) in the notation of v199.
The monomial recurrence preserves the expansion for bounded coefficients in fixed degree, and the reversed row at \(x\) decays exponentially even after multiplication by \(N\).
At the nonreal nodes the phase in (17) cancels the real part of the centered sum.
The remaining derivative coefficient \(2\beta L'(u_0)\ne0\) gives a double zero in the limiting kernel at \(u_0\).
Together with zero and the \(2r\) nonreal nodes this exceeds degree \(2r+2\).
The exponential interpolants have a uniform positive lower modulus, and the two bounded inverse corrections retain it while imposing all exact rows.
The \(N-d\) positive argument contributions in (19) give admissible padding, and the cyclic count leaves a neutral quotient.
This works also for \(r=0\) and \(\lambda=0\).
For the upper comparison the Gaussian has variance \(2\tau/N\), the relative weight is nondecreasing in \(|y|\), and the unique positive maximizer solves \(y-\tau\tanh(y/2)=b\).
For \(\tau>(a-b)\coth(a/2)\) it lies beyond \(a\), so the positive contribution dominates the negative interval.
The single exterior root stays positive until extinction, giving the strict upper exclusion by evaluation at \(e^b\) and then convolution.
As \(\lambda\) runs through \((-1,1)\), v199 (1) covers the open interval between \((a-b)\tanh(a/2)\) and \((a-b)\coth(a/2)\).
This proves limiting sharpness of both suprema without asserting exact endpoint attainment or a uniform threshold over varying targets.

The following test distinguishes a limit in degree from a limit along visits to one degree.
Take \(P(z)=(z-4)(z-1/4)\), \(a=\log 4\), \(N=4\), \(C_4=(1+z)^2\) and the identity kernel.
At scaled time \(\tau\), division of the heat output by \(z^2\) gives, with \(X=z+z^{-1}\),
\[
 f(\tau,X)=X^2-\tfrac94 e^{-3\tau/4}X-2-\tfrac{13}{2}e^{-\tau}.
\]
The root \(X=2\cosh v(\tau)\) through \(v(0)=a\) is simple.
At \((0,17/4)\) the derivatives \(f_X=25/4\) and \(f_\tau=875/64\) give \(v'(0)=-7/12\), whereas \(\tanh(a/2)=3/5\).
For sufficiently small fixed \(\tau>0\), set \(b=v(\tau)\).
Then \(0<b<a\) and \(b>a-\tau\tanh(a/2)\), violating both inequalities in (4) at that time.
The same divisor with roots \(e^{\pm b}\) occurs at every sufficiently large even degree at scaled time \(a-b\) by v199 with \(\lambda=0\).
Interleaving those degrees with repetitions of the degree-four example gives an unbounded sequence having \(\tau\) as a subsequential limit from degree four alone.
This blocks the stronger reading of (4) while leaving every limit as \(N\to\infty\) intact.

### Evidence and arithmetic scope

I found the source evidence adequate for these uses.
I checked the Smy08 product formula, the Wal18 compactness argument for probabilities on a compact metric space and the Sha23 disk comparison with orders against the passages below.
I accepted the representation theorem and argument principle at statement scope.
I used the retained Pri08 reading in L461 and v193 for (1.1) and Theorem 1.1 at statement scope, without a new inspection of its original proof.
Off26 starts at a point mass and has transport coefficient \(1/2\), so its time \(2t\) corresponds to \(t\) here.
This comparison supplies no general initial-value result for the padding.
The mathematical texts of C917 v193, v195, v196 and v199 through lines 595, 404, 395 and 592 matched the respective digests in R1897, R1901, R1903 and R1905.
I used their independent findings only for the interfaces below.

For known padding and time, multiplication by the padding is injective and all heat multipliers are nonzero.
The identity kernel used for the lower bound thus retains the entire input before factor extraction, including every rational reciprocal perturbation in C910 v16.
No such recovery is assumed from an arbitrary kernel, the maximum value or a divisor alone.
The limit uses fixed \(P\) both in the finite sum and in the bound \(-k\log r\).
It neither produces integer factors generally nor excludes all witnesses at any eligible record.
Negating the variable-padding mechanism in v193 (C) requires one nonterminal record of degree \(d\) with \(0<m(P)\le1/4\) for which every even \(N\), every \(d<e\le N\), every admissible padding and kernel and every \(Ns\ge m(P)^{1/3}\log(e/d)/20\) exclude every positive-measure monic integral divisor of degree \(e\).
For the fixed-padding version the exclusion concerns the prescribed padding.
Even that failure would establish neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0917_v202.md) | Entire working file at the stated digest, including the opening claims and limits. |
| [Finding](#finding) | [Limit and maximum](../../claims/Yin_C_G0917_v202.md#statement) | All hypotheses, weak convergence, varying times, multiplicities, (1)–(3) and attaining padding. |
| [Finding](#finding) | [Factor assertion](../../claims/Yin_C_G0917_v202.md#time) | Boundedness, both inequalities in (4), strictness and sharpness for limits in degree, with the repeated-degree qualification above. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0917_v202.md#neutral) | Polynomial degree, transforms, uniform characteristic error, uniqueness, inverse and (5). |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_G0917_v202.md#ratio) | Coefficient identity (6), both directions of dilation, local uniform limit (7) and zero counts. |
| [Finding](#finding) | [Interior count](../../claims/Yin_C_G0917_v202.md#count) | Cyclic multiplicities, fixed-degree heat limit, closed-circle count and the uniform logarithmic remainder. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0917_v202.md#optimization) | Commutation, kernel reduction, upper and lower limits, factor argument, active sums and every strictness case. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0917_v202.md#scope) | Source roles, fixed-input restriction and absence of an arithmetic conclusion. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, primitive reduction and criteria for the original polynomial problem. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer domain and both alternatives, without a completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 degree comparison, multiple exterior pairs and full input requirement, for context. |
| [Finding](#finding) | [Arithmetic observation](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator obstruction only. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and full coefficient observation before extraction. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank convention and its evidence. |
| [Finding](#finding) | [v193 records](../../claims/Yin_C_G0917_v193.md#statement) | Total log measure, strict records and the nonterminal condition. |
| [Finding](#finding) | [v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | Reciprocity, even degrees, unsigned binomial multipliers, heat (2) and preservation in (4). |
| [Finding](#finding) | [v193 heat](../../claims/Yin_C_G0917_v193.md#heat) | Generator, simple-root derivative, dissipation, collisions, monotonicity and persistence of zero. |
| [Finding](#finding) | [v193 transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Pri08 substitution, symmetry and monic quotient only. |
| [Finding](#finding) | [v193 condition](../../claims/Yin_C_G0917_v193.md#condition) | Witness and cost quantifiers for both padding regimes. |
| [Finding](#finding) | [v193 negation](../../claims/Yin_C_G0917_v193.md#remaining) | Exact failure at one eligible record and limits of such a failure. |
| [Finding](#finding) | [v193 decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected proof and independent evidence at those uses. |
| [Finding](#finding) | [v195 notation](../../claims/Yin_C_G0917_v195.md#statement) | Ambient degree, heat parameter and measure convention. |
| [Finding](#finding) | [v195 motion](../../claims/Yin_C_G0917_v195.md#dissipation) | Equation (4), time scaling, zero radial errors and continuity across collisions for neutral input. |
| [Finding](#finding) | [v195 angular moments](../../claims/Yin_C_G0917_v195.md#angular) | Purely circular specialization of (6)–(7), signs, conjugation and second derivative. |
| [Finding](#finding) | [v195 comparison](../../claims/Yin_C_G0917_v195.md#characteristics) | Backward solution, radial bound and uniform estimate (8) at degree \(N-d\). |
| [Finding](#finding) | [v195 source](../../claims/Yin_C_G0917_v195.md#source) | Off26 point-mass comparison and the time change only. |
| [Finding](#finding) | [v195 decision](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Selected angular argument, characteristics and evidence. |
| [Finding](#finding) | [v196 circle count](../../claims/Yin_C_G0917_v196.md#quotient) | Cyclic gap argument with multiplicities and the fixed-degree multiplier limit. |
| [Finding](#finding) | [v196 decision](../../claims/Yin_C_G0917_v196.md#decision-two-record-interpolation) | Selection and review of the count only. |
| [Finding](#finding) | [v199 sharpness](../../claims/Yin_C_G0917_v199.md#statement) | Exact target signature, fixed parameters, (1)–(4) and the empty neutral list. |
| [Finding](#finding) | [v199 binomial](../../claims/Yin_C_G0917_v199.md#proof) | Recurrence, differentiated convergence, interior node and positive denominator. |
| [Finding](#finding) | [v199 first correction](../../claims/Yin_C_G0917_v199.md#correction) | Fixed-time expansion and coefficients of the derivative rows. |
| [Finding](#finding) | [v199 polynomial rows](../../claims/Yin_C_G0917_v199.md#polynomial) | Monomial recurrence and bounded-degree errors in (13)–(14). |
| [Finding](#finding) | [v199 reversal](../../claims/Yin_C_G0917_v199.md#reflection) | Decay at the interior sample with no division at the reflected point. |
| [Finding](#finding) | [v199 simultaneous rows](../../claims/Yin_C_G0917_v199.md#interpolation) | Distinct nodes, phases, degree bounds, last derivative coefficient and invertibility. |
| [Finding](#finding) | [v199 correction of the rows](../../claims/Yin_C_G0917_v199.md#zero-free) | Uniform exponential approximation and both corrections at fixed degree. |
| [Finding](#finding) | [v199 padding](../../claims/Yin_C_G0917_v199.md#padding) | Admissibility, neutral quotient and open interval of times. |
| [Finding](#finding) | [v199 comparison](../../claims/Yin_C_G0917_v199.md#upper) | Gaussian normalization, sign comparison and maximizer at times above the endpoint. |
| [Finding](#finding) | [v199 suprema](../../claims/Yin_C_G0917_v199.md#kernels) | Sign of the exterior root, later times, all kernels and both limiting suprema. |
| [Finding](#finding) | [v199 limits](../../claims/Yin_C_G0917_v199.md#sources) | Prescribed real target and absence of uniformity as the radii vary. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0917_v199.md#decision-poisson-interpolation-and-supremum) | Selection and independent evidence for interpolation and the upper endpoint. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and scope of the product convention. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, leading coefficient, multiplicities and additivity. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness for both sequences of circle probabilities. |
| [Finding](#finding) | [Sha23 edition](../literature/Sha23/readme.md) | May 2023 notes and page correspondence. |
| [Finding](#finding) | [Sha23 inspection](../literature/Sha23/Yin_U001.md#sha23-u001) | Orders in Theorem 7.43 and the proof boundary. |
| [Finding](#finding) | [Sha23 disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Holomorphic functions near each closed disk and both strict boundary comparisons. |
| [Finding](#finding) | [Pri08 reading](../literature/Pri08/readme.md) | Pritsker, printed pp. 255–256, (1.1) and Theorem 1.1 at the retained statement scope. |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition and scope of the accepted statement. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned multipliers and the multiplicative measure inequality. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (2) for complex coefficients before the integer restriction. |
| [Finding](#finding) | [Wal18 setting](../../literature/pdf/Wal18.pdf#page=63) | Section 7.2, printed pp. 62–63, topology and representation theorem statement. |
| [Finding](#finding) | [Wal18 compactness proof](../../literature/pdf/Wal18.pdf#page=65) | Printed pp. 64–65, Proposition 7.2.4 and its diagonal argument. |
| [Finding](#finding) | [Sha23 orders](../../literature/pdf/Sha23.pdf#page=81) | Theorem 7.43 counts zeros with their orders. |
| [Finding](#finding) | [Sha23 comparison](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 and the homotopy argument on pp. 83–84. |
| [Finding](#finding) | [Off26 comparison](../../literature/pdf/Off26--arxiv-v1.pdf#page=9) | Preprint v1, initial point mass in the unit circle discussion. |
| [Finding](#finding) | [Off26 equation](../../literature/pdf/Off26--arxiv-v1.pdf#page=10) | Transport coefficient in the display before (1.14) only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the observation convention and rank distinction only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of v193 heat, kernel normalization, Pri08 use and scope of (C). |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent coverage of v195 motion, angular transport, (8) and the Off26 comparison. |
| [Finding](#finding) | [R1903](Yin_R_G1903_v1.md#finding) | Independent coverage of the v196 cyclic count and continuity argument only. |
| [Finding](#finding) | [R1905](Yin_R_G1905_v1.md#finding) | Independent coverage of v199 (1)–(4), including the exact simultaneous construction and both suprema. |
