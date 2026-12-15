---
author: Yin
---

# Exterior roots under circular heat flow and the exact time threshold for total measure

<a id="finding"></a>
## Independent review of C917 v206

At 2026-12-15T16:03 UTC I found the full statement and argument of [C917 v206](../../claims/Yin_C_G0917_v206.md#statement) supported, including (4) for even \(N\to\infty\) and (5a) with the supremum over all nonnegative times.
The threshold in (5a) is sharp for total logarithmic measure with \(P\) fixed.
The sharpness for a specified divisor in (4) has the narrower hypotheses of v199.
I found no blocking mathematical defect or unresolved source input at these scopes.

Sheng Yin is the human author of this record.
I reviewed as a separate Codex agent with no role in developing or repairing the proof and no collaborator dialogue.
I received the task context, fixed locator, digest and requested checks.
Before inspecting v206 I verified the working file's SHA-256 `FC46568EF0C605BF9769AAFD940AE0E3E0916BBA03CB9BC7E90A45A42DB04482`.
The reviewed input comprises all 279 lines (15,910 bytes) before any decision append.
I read the applicable rules and task materials, inspected the statement, proof, mathematical dependencies and source evidence, and compared the mathematical text of v202.
I formed my first findings before reading the earlier verdicts, including the review cited in the scope paragraph.
I then checked that paragraph in full, the earlier findings, their relationships and bindings, and the selected dependency decisions.
I checked the Off26 and Kab25 passages during the initial inspection and the Smy08, Wal18 and Sha23 originals after consulting the reviews.
The mathematical texts of v193, v195, v196 and v199 through lines 595, 404, 395 and 592 match the digests in R1897, R1901, R1903 and R1905 respectively.
The full v202 file and the first 239 lines of C910 v16 match the digests in R1910 and R1668 respectively.
I found no local `mathematics/erratum.md` or applicable outstanding source objection.
This finding makes no Claim or Task decision.

### Heat and the two degree scales

Reciprocity and monicity give constant term one, exclude zero roots and pair each interior root with its inverse outside.
The product formula therefore gives \(m(P)=\sum_i a_i\), with repetitions.
Both \(N\) and \(n=N-d\) are positive even degrees.

I checked the heat estimate in v193 for a general even degree \(q\).
The multiplier gives the generator \(z^2\partial_{zz}-(q-1)z\partial_z\), hence the simple-root velocity in (7) of that version.
Reflection fixes a simple unit root locally on the circle.
In the derivative of the sum of exterior logarithmic radii, exterior interactions cancel in pairs.
Each reflected partner contributes \(\coth v_i\) to the loss at radius \(e^{v_i}\).
For \(h\) exterior roots and total \(m>0\), the remaining exterior and interior pairs give differences \(v_i+v_j\) with \(i\ne j\), summing to \(2(h-1)m\).
The differences from the neutral roots sum to \((q-2h)m\).
Each difference is at most \(m\), so concavity gives a combined lower bound \((q-2)\tanh(m/2)\).
The partner sum is at least \(\coth m\).
Consequently \(Y=\cosh m-1\) satisfies \(-Y'\ge 1+(q-1)Y\) on simple positive intervals.
The discriminant in \(e^{-s}\) is nonzero at zero, and continuity of the root multiset joins the integrated estimates over the finitely many exceptional times.
No positive interval can start at \(Y=0\).
This gives monotonicity, the uniform finite-degree cutoff in v193 (4) for bounded initial measure, and persistence of circle roots for a neutral input even at initial collisions.

For the padding alone the scaled duration is \(sn=t_N(1-d/N)\to t\).
The constant term in \(F_N\) gives the product with factors \(1-z\bar u\), so logarithmic differentiation gives the stated transform with the minus sign and factor \(2/n\).
In v195 the angular moments average \(e^{-ij\theta}\).
Pairing the angular velocities gives the negative sign in (6) there, and removing the diagonal in the mixed powers gives the term \(1-j/n\).
With \(D=z\partial_z\) and \(H\) the evolving transform, the resulting equation is
\[
 \partial_u H+H D H=n^{-1}D^2 H .
\]
All radial errors vanish since \(m(C_N)=0\).
The moment bounds give convergent differentiated series on compact subdisks at simple times.
Continuity suffices at the intervening collisions.

On the backward characteristic \(Z'=ZH\), the forward radial derivative is \(\rho'=\rho\Re H\) for \(\rho=|Z|\).
Positivity keeps the backward path in the terminal subdisk, where the spatial derivative is bounded, so the solution extends uniquely to zero time.
For a kernel summand \(g\), \(|D^2g|\le 2\rho\Re g/(1-\rho)^2\).
Averaging and integrating thus bounds the change in \(H\) on any terminal subinterval by \(2/[n(1-r)]\) for \(|z|\le r<1\).
Integrating \(Z'/Z\) backwards for bounded duration gives the exponent \(-snG_N(z)+O_r(n^{-1})\) in v206.
The zero path is constant.
Weak compactness supplies subsequential limits of the final probabilities.
The geometric series tail bound gives local uniform convergence of their transforms and of the initial transforms, so evaluation at the moving initial points is valid in (5).

For fixed \(z\), every solution of \(W=z\exp(-tG_\sigma(W))\) in the disk satisfies \(|W|\le |z|\).
On \(|W|=r'\) with \(|z|<r'<1\), the perturbation of \(W\) has modulus at most \(|z|<r'\).
Rouché gives exactly one zero counted with multiplicity, also for \(t=0\).
Equation (5) now determines both limiting functions independently of the subsequence, giving convergence of the whole sequence by compactness.
For \(h(p)=p\exp(tG_\sigma(p))\), differentiation of \(h(w(z))=z\) gives \(h'(w(z))w'(z)=1\).
Thus \(w\) is injective with nonvanishing derivative, and uniqueness gives \(w(h(p))=p\) whenever \(p,h(p)\in\mathbb D\).

### Zeros of the quotient and the logarithmic remainder

For a term with indices \(j,l\), the difference between the joint heat exponent before multiplication by \(-s\) and \(j(N-j)+l(n-l)\) is \((d-2j)l\).
This gives the dilation in (6).
Since \(sd\to0\), on each compact subdisk both directions of dilation stay in a common larger subdisk for large \(N\).
There \(F_N\) has a holomorphic logarithm normalized at zero.
Along the dilation its derivative in the real parameter \(u\) is \(n(1-G_N(e^u z))/2\).
Uniform convergence on the larger disk and the shrinking paths give the combined limiting exponent
\[
 -tj+\tfrac12t(2j-d)(1-G(z))
 =-\tfrac12td(1-G(z))-tjG(z).
\]
There are only \(d+1\) terms, so this proves (7) locally uniformly, with value one at zero.

The exponential factor is zero-free.
The identity \(-\log|h(p_i)|=a_i-t\Re G_\sigma(p_i)\) gives both the strict interior test and the logarithmic contribution of each surviving image.
The inverse identity separates distinct surviving images and the derivative identity preserves the full order at a repeated root.
On each isolating disk compactly contained in \(\mathbb D\), the limiting modulus has positive minimum on its boundary.
The uniform error eventually lies strictly below this minimum, giving the count by Rouché.
The same minimum argument on disjoint compact sets excludes other zeros there.
The denominator has no interior zeros.

To check the count globally I applied the cyclic argument of v196 to the \(N-2k\) unit roots of \(PC_N\).
Centering gives a real periodic trigonometric polynomial and preserves the orders.
At each distinct zero of order \(h\) the operator \(1+c\partial_\theta\) leaves order at least \(h-1\).
Rolle's theorem for \(e^{\theta/c}T\) supplies a zero in every open cyclic gap, including the gap to the translate of a single distinct zero.
All multipliers \(1+ic\ell\) are nonzero.
For fixed \(N,s>0\), pairing the two choices \(c=\pm\sqrt{s/L}\) gives normalized multipliers
\[
 e^{-sN^2/4}(1+s(j-N/2)^2/L)^L\longrightarrow e^{-sj(N-j)}.
\]
The leading coefficient tends to one and the circle is closed, so convergence of root multisets retains the lower count even when roots merge.
Time zero needs no limit.
Reciprocity leaves at most \(k\) interior roots.
For a fixed radius \(r<1\) strictly enclosing the limiting list, the log contribution inside \(r\) converges since every listed image is nonzero.
The remaining contribution lies in \([0,-k\log r]\) uniformly in \(N\).
Taking \(r\uparrow1\) proves (2), including equality in the survival test, extinction and \(k=0\).
No such count after arbitrary convolution is needed.

### Optimizing the measure and bounding divisor times

Heat and convolution commute coefficientwise.
Each preserves the two extreme coefficients and reciprocal symmetry here.
With \(\lambda_j=k_j/\binom Nj\) for the kernel coefficients \(k_j\), the de Bruijn–Springer inequality applies to the heated polynomial and \(M(K_N)=1\).
Thus the identity kernel realizes the supremum over kernels for each padding and time, and every measure is at most \(a=m(P)\).

Choose padding within \(1/N\) of the supremum along a subsequence realizing the upper limit.
Weak compactness then gives a further subsequence to which (2) applies.
The limiting probability is conjugation invariant, and the real part of the kernel at \(p_i\) is \(L_i(u)\).
Its average thus equals the average of \(B_i\).
The average of each positive part dominates both zero and the average of the untruncated expression.
Summing gives the upper bound by the maximum over a single common angle, which exists by continuity.
Conversely the conjugate pair at any maximizing angle gives exactly these \(B_i\) simultaneously.
The stated power is admissible for every even \(N>d\), including the repeated endpoint cases \(u=\pm1\).
This yields the lower limit in (3) without assuming uniform convergence over the padding class.

A monic real divisor leaves a monic quotient of nonnegative logarithmic measure, so \(b\le a\) is necessary.
By the triangle inequality \(B_i(u)\ge\tanh(a_i/2)>0\).
Taking \(T>\max_i a_i/\tanh(a_i/2)\) in (3) gives an eventual supremum below \(b\) at \(T\).
For each already convolved polynomial the semigroup and v193 (4) exclude all later times.
Thus every sequence in (4) has bounded scaled times and (3) applies along every convergent subsequence because its degrees still tend to infinity.

At a maximizing angle, the active set \(J=\{i:a_i>tB_i(u)\}\) satisfies \(A=\sum_{i\in J}a_i\ge b>0\).
The addition law for \(\tanh\) gives \(b\le A-t\tanh(A/2)\), strictly for \(t>0\) with at least two active indices.
The derivative of \((A-b)\coth(A/2)\) is \((\sinh A-A+b)/(2\sinh^2(A/2))>0\).
This gives the second bound of (4), forcing \(t=0\) when \(b=a\).
For \(0<b<a\) and \(k\ge2\), the bound is strict at zero, and at positive time either \(A<a\) or every index is active and the addition inequality is strict.
Repeated roots count separately.

### Supremum over all scaled times

Write \(A_J=\sum_{i\in J}a_i\) and \(D_J=\min_{|u|=1}\sum_{i\in J}B_i(u)\).
For fixed \(u,t\) the positive parts select a maximizing subset, with the empty subset allowed.
The two maxima commute and \(t\ge0\), so the line for \(J\) is \(A_J-tD_J\).
The minimum uses the same \(u\) for every member of \(J\).
For \(J\ne\varnothing\), \(D_J\ge\sum_{i\in J}\tanh(a_i/2)>0\).
A line maximizing at a later time with positive value has strictly larger value at any earlier time.
Thus \(W\) is continuous and strictly decreasing while positive, starts at \(a\), and reaches zero in finite time.
For \(0<b<a\) the full set has \(A_J>b\), and lines with \(A_J\le b\) cannot determine the positive crossing time.
The last time at level at least \(b\) is consequently the unique crossing \(t_b=\max_{A_J>b}(A_J-b)/D_J\).
The same active-index comparison gives the strict improvement in (5a).

For each \(N\) the identity kernel at zero makes the defining set nonempty.
With initial measure at most \(a\), v193 (4) bounds all eligible \(Ns\) above by
\[
 \frac{N}{N-1}\log\!\big(1+(N-1)(\cosh a-1)\big).
\]
This bound need only be finite at each degree.
For \(0<\epsilon<t_b\), (3) at \(t_b-\epsilon\) puts the supremum strictly above \(b\) eventually, so some admissible input exceeds \(b\) there.
At \(t_b+\epsilon\) every input is strictly below \(b\) eventually.
Monotonicity for each such input excludes a witness at any larger time even when the padding and kernel are chosen anew at that time.
This brackets \(\Theta_N(b)\) between the two times and proves (5a) without assuming attainment of either finite-degree supremum or exchanging a limit with an unbounded supremum.

### Fixed targets and the distinction from v202

When \(k=1\) and the exterior root is positive, the nonneutral pair is simple and \(B_1\) is minimized at \(-1\).
For \(0<b<a\), v199 treats exactly the fixed monic targets with simple \(e^{\pm b}\) and distinct simple conjugate nonreal neutral pairs, including the empty neutral list.
I checked the argument for the sharpness invoked in (4).
The heated binomial recurrence determines the analytic limit recursively in \(\lambda\), with differentiated convergence from the geometric coefficient bounds.
At \(x=e^{-b}\) the interior solution maps to \(p=e^{-a}\).
For negative \(\lambda\) the needed sign follows from \(2q\log(1/q)<1-q^2\) at \(q=|\lambda|w\).
At that sample \(\Delta\ge1-(a-b)/\sinh a>0\).
Expanding the step \(y=\lambda e^{2t/N}\) in v199 (7) at fixed \(t\) gives \(N f(U_N)\to tu(1+2\lambda u)/\Delta\) and \(f'(u)=\Delta/(1+\lambda u)\).
The monomial recurrence adds \((U_N^2-U_N')A''(U_N)/(2N)\) to the leading evaluation to first order, uniformly in bounded coefficients of fixed degree.
Thus \(\beta=tu^2(1+\lambda u)^2/\Delta>0\), also at \(\lambda=0\).

The reflected term at \(x\) decays exponentially by (15) even after scaling by \(N\).
At the nonreal samples the phases in (17) annul the centered real parts exactly.
Distinct nodes and \(2\beta L'(u_0)\ne0\) force \(2r+3\) zeros with multiplicity in the limiting kernel on degree at most \(2r+2\).
This gives the fixed inverse.
The bounded polynomial logarithms give a uniform positive lower modulus for their exponentials on the compact disk.
Uniform truncation with the first derivative and the two inverse corrections preserve a positive lower bound while imposing all rows together.
The \(N-d\) disk factors in (19) have positive argument derivatives with integral \(2\pi\) each.
This produces admissible padding, and the cyclic count leaves a neutral quotient.
The time in v199 (1) approaches \((a-b)\coth(a/2)\) as \(\lambda\downarrow-1\).
For the matching upper exclusion in v199, the Gaussian variance is \(2\tau/N\), the relative weight is nondecreasing in \(|y|\), and the unique positive maximizer solves \(y-\tau\tanh(y/2)=b\).
For \(\tau>(a-b)\coth(a/2)\) it lies beyond \(a\), so a fixed positive interval dominates the negative part.
The sole exterior root stays positive until extinction, making positive evaluation at \(e^b\) sufficient for strict exclusion, extended to all later times and kernels as above.
These arguments establish limiting sharpness and leave exact endpoint attainment and uniformity over targets undecided.

The proofs from the neutral evolution through optimization agree with v202.
The explicit degree hypothesis in v206 removes the ambiguity of “any unbounded sequence” in v202 (4).
I checked the example in R1910 with the identity kernel by multiplying \((z-4)(z-1/4)(1+z)^2\).
The coefficients at degrees one and two are \(-9/4\) and \(-13/2\).
For scaled time \(\tau\), the trace polynomial \(f(\tau,X)=X^2-\tfrac94 e^{-3\tau/4}X-2-\tfrac{13}{2}e^{-\tau}\) has derivatives \(f_X=25/4\) and \(f_\tau=875/64\) at \((0,17/4)\).
The simple root there gives a branch \(X=2\cosh v(\tau)\) through \(v(0)=\log4\).
Since \(2\sinh(\log4)=15/4\), this gives \(v'(0)=-7/12>-3/5=-\tanh((\log4)/2)\).
Hence for small fixed positive \(\tau\), \(b=v(\tau)\) violates (4) at that degree.
The same divisor with roots \(e^{\pm b}\) is available in all sufficiently large even degrees by v199 at \(\lambda=0\).
A sequence alternating those degrees with degree four is unbounded but does not tend to infinity.
The example leaves v206 intact.
R1910 supplies no review of the new threshold or its proof.

### Sources and limits of the finding

I found the source coverage adequate for the uses above.
I checked the complex root product in Smy08 (2), the compact metric setting and diagonal argument in Wal18 Proposition 7.2.4, and the order convention and disk comparison in Sha23 Theorem 7.43 and Corollary 7.44.
I accepted the representation theorem and argument principle at statement scope.
For Pri08 (1.1) and Theorem 1.1 I used the retained original reading in L461 and the source notes.
I did not inspect the original proof of that inequality.
The time in Kab25 (2.17)–(2.19) is \(-2s\) before scalar normalization.
Theorem 2.16 there concerns a weak limit for all-circle inputs at a fixed positive scaled parameter.
Off26 starts the circle discussion at a point mass and uses transport coefficient \(1/2\), corresponding to time \(2t\) for the comparison with v195.
Neither comparison is needed for the finite-degree characteristic estimate or the off-circle zeros.

The proof uses the full polynomial in (6).
With known padding and time, multiplication by the nonzero padding is injective and every heat multiplier is nonzero.
The identity kernel thus preserves the whole input before extraction, including the reciprocal perturbations in C910 v16.
Recovery from an arbitrary kernel, a divisor or the scalar maximum has not been shown.
The fixed sum in (6) and the uniform remainder \(-k\log r\) give no uniform conclusion for varying records.

Negating the variable-padding assertion in v193 (C) requires one nonterminal record of degree \(d\) with \(0<m(P)\le1/4\) for which every even \(N\), every integer \(d<e\le N\), every admissible padding and kernel and every \(Ns\ge m(P)^{1/3}\log(e/d)/20\) exclude all monic integral divisors of degree \(e\) and positive log measure.
For the fixed-padding assertion the exclusion concerns the prescribed padding.
The threshold for total measure proves neither exclusion and provides no general supply of such divisors.
Even failure of the sufficient mechanism would settle neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v206](../../claims/Yin_C_G0917_v206.md) | Whole working revision at the stated digest, including the opening claims. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v206.md#statement) | Fixed input, even degrees, varying scaled times, weak convergence, multiplicities, (1)–(3) and attaining padding. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0917_v206.md#time) | Every degree sequence tending to infinity, boundedness, both parts of (4), strictness and the exact scope of sharpness. |
| [Finding](#finding) | [Time threshold](../../claims/Yin_C_G0917_v206.md#threshold) | All nonnegative times, admissible inputs, positive levels below the initial measure, (5a), uniqueness and strict bound. |
| [Finding](#finding) | [Neutral evolution](../../claims/Yin_C_G0917_v206.md#neutral) | Degree and angular normalization, compactness, characteristic estimate, moving points, (5), uniqueness and inverse. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0917_v206.md#ratio) | Exponents, dilation paths, local uniform convergence in (6)–(7), zero locations and orders. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G0917_v206.md#count) | Centering, cyclic gaps, repeated roots, fixed-degree convergence and the uniform bound on the remaining logarithms. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0917_v206.md#optimization) | Kernel comparison, both limits for (3), common angle, monic divisors, time bound and strictness cases. |
| [Finding](#finding) | [Level crossing](../../claims/Yin_C_G0917_v206.md#level) | Subset maxima, strictly negative slopes for nonempty subsets, crossing formula, finite-degree cutoff and both bounds for the supremum. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v206.md#scope) | Relationship to v202, source roles, fixed source polynomial and restrictions on arithmetic conclusions. |
| [Finding](#finding) | [v202](../../claims/Yin_C_G0917_v202.md) | Earlier working text and comparison of unchanged proof sections only. |
| [Finding](#finding) | [v202 statement](../../claims/Yin_C_G0917_v202.md#statement) | Original degree convention and unchanged (1)–(3). |
| [Finding](#finding) | [v202 time](../../claims/Yin_C_G0917_v202.md#time) | Earlier unbounded-sequence wording of (4) and its two readings. |
| [Finding](#finding) | [v202 evolution](../../claims/Yin_C_G0917_v202.md#neutral) | Comparison of the unchanged characteristic argument. |
| [Finding](#finding) | [v202 quotient](../../claims/Yin_C_G0917_v202.md#ratio) | Comparison of the unchanged local limit. |
| [Finding](#finding) | [v202 count](../../claims/Yin_C_G0917_v202.md#count) | Comparison of the unchanged multiplicity and remainder bounds. |
| [Finding](#finding) | [v202 optimization](../../claims/Yin_C_G0917_v202.md#optimization) | Comparison of the earlier argument with the degree condition in v206. |
| [Finding](#finding) | [v202 scope](../../claims/Yin_C_G0917_v202.md#scope) | Comparison of fixed-input limitations and source roles. |
| [Finding](#finding) | [R1910](Yin_R_G1910_v1.md#finding) | Earlier independent finding on v202 only, including the checked degree-four example and interleaving. |
| [Finding](#finding) | [v193 definitions](../../claims/Yin_C_G0917_v193.md#statement) | Logarithmic measure and nonterminal record convention. |
| [Finding](#finding) | [v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | Kernel class, coefficient convention, time, semigroup and (4) including extinction. |
| [Finding](#finding) | [v193 heat](../../claims/Yin_C_G0917_v193.md#heat) | Simple-root dynamics, dissipation, extension across collisions and persistence at zero. |
| [Finding](#finding) | [v193 transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Pri08, normalization, monicity, cutoff and coefficient information before convolution. |
| [Finding](#finding) | [v193 factor test](../../claims/Yin_C_G0917_v193.md#condition) | Integral divisor, cost and witness quantifiers for both regimes. |
| [Finding](#finding) | [v193 negation](../../claims/Yin_C_G0917_v193.md#remaining) | Scope of a failure at one nonterminal record. |
| [Finding](#finding) | [v193 selection](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected arguments and review for the preceding uses. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent evidence on v193 heat, kernel comparison, attribution and scope of (C). |
| [Finding](#finding) | [v195 notation](../../claims/Yin_C_G0917_v195.md#statement) | Degree, real reciprocal inputs, heat and logarithmic measure. |
| [Finding](#finding) | [v195 motion](../../claims/Yin_C_G0917_v195.md#dissipation) | Scaled equation (4), zero radial error and collision limits for circle roots. |
| [Finding](#finding) | [v195 angular equation](../../claims/Yin_C_G0917_v195.md#angular) | Conjugated angular variables, divided differences, diagonal terms and (6)–(7) for neutral input. |
| [Finding](#finding) | [v195 characteristics](../../claims/Yin_C_G0917_v195.md#characteristics) | Backward solution, disk bound, differentiation and (8) on all terminal subintervals. |
| [Finding](#finding) | [v195 Gaussian](../../claims/Yin_C_G0917_v195.md#sharpness) | Centered identity (14) as used in v199, without importing the example's time restriction. |
| [Finding](#finding) | [v195 comparison](../../claims/Yin_C_G0917_v195.md#source) | Point-mass initial condition and change of time in Off26. |
| [Finding](#finding) | [v195 selection](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Selected proof and evidence for the angular and Gaussian formulas. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent evidence for v195 motion, transform, uniform estimate, Gaussian normalization and source comparison. |
| [Finding](#finding) | [v196 evaluation](../../claims/Yin_C_G0917_v196.md#proof) | Translated Gaussian formula (6) at the real sample only. |
| [Finding](#finding) | [v196 count](../../claims/Yin_C_G0917_v196.md#quotient) | Rolle argument with cyclic gaps and convergence on the closed circle, generalized locally in v206. |
| [Finding](#finding) | [v196 scope](../../claims/Yin_C_G0917_v196.md#sources) | Time conversion and full coefficient observation for fixed padding. |
| [Finding](#finding) | [v196 selection](../../claims/Yin_C_G0917_v196.md#decision-two-record-interpolation) | Selection of the evaluation and count. |
| [Finding](#finding) | [R1903](Yin_R_G1903_v1.md#finding) | Independent evidence for the v196 count with multiplicities. |
| [Finding](#finding) | [v199 statement](../../claims/Yin_C_G0917_v199.md#statement) | Single positive pair, simple target signature, real interpolation and the two limits in (1)–(4). |
| [Finding](#finding) | [v199 binomial](../../claims/Yin_C_G0917_v199.md#proof) | Analytic limit, derivatives, uniqueness, node identification and positive denominator. |
| [Finding](#finding) | [v199 correction](../../claims/Yin_C_G0917_v199.md#correction) | First-order expansion at fixed time and positivity in (11)–(12). |
| [Finding](#finding) | [v199 polynomial rows](../../claims/Yin_C_G0917_v199.md#polynomial) | Monomial recurrence and bounded coefficient expansions in fixed degree. |
| [Finding](#finding) | [v199 reversal](../../claims/Yin_C_G0917_v199.md#reflection) | Scaled reversed evaluation at the interior node. |
| [Finding](#finding) | [v199 interpolation](../../claims/Yin_C_G0917_v199.md#interpolation) | Distinct points, simultaneous real and complex equations, derivative and rank. |
| [Finding](#finding) | [v199 nonvanishing](../../claims/Yin_C_G0917_v199.md#zero-free) | Varying phases, fixed truncation and two corrections including the empty neutral list. |
| [Finding](#finding) | [v199 padding](../../claims/Yin_C_G0917_v199.md#padding) | Disk factors, circle roots, quotient and open interval of times. |
| [Finding](#finding) | [v199 upper bound](../../claims/Yin_C_G0917_v199.md#upper) | Translated Gaussian, sign comparison and dominant interval above the endpoint. |
| [Finding](#finding) | [v199 kernels](../../claims/Yin_C_G0917_v199.md#kernels) | Positive branch, later times and suprema with either kernel choice. |
| [Finding](#finding) | [v199 observation](../../claims/Yin_C_G0917_v199.md#penalty) | Recovery before extraction for fixed padding, time and identity kernel only. |
| [Finding](#finding) | [v199 scope](../../claims/Yin_C_G0917_v199.md#sources) | Parameter conventions and limits of the fixed-target assertion. |
| [Finding](#finding) | [v199 selection](../../claims/Yin_C_G0917_v199.md#decision-poisson-interpolation-and-supremum) | Adopted arguments and evidence for (1)–(4). |
| [Finding](#finding) | [R1905](Yin_R_G1905_v1.md#finding) | Independent evidence for simultaneous interpolation, sharp upper limit and source scope of v199. |
| [Finding](#finding) | [C230 evaluation](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Value and first derivative columns for comparison with the local rank argument. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Recorded (7.2)–(7.3) for the argument derivative of the disk factors in v199. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and scope of the product convention. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, leading coefficient, repetitions and additivity. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (2), complex coefficient setting. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness for both sets of circle probabilities. |
| [Finding](#finding) | [Wal18 setting](../../literature/pdf/Wal18.pdf#page=63) | Printed pp. 62–63, weak topology and representation theorem statement. |
| [Finding](#finding) | [Wal18 proposition](../../literature/pdf/Wal18.pdf#page=65) | Printed pp. 64–65, Proposition 7.2.4 and diagonal proof. |
| [Finding](#finding) | [Sha23 source](../literature/Sha23/readme.md) | May 2023 edition and page numbering. |
| [Finding](#finding) | [Sha23 inspection](../literature/Sha23/Yin_U001.md#sha23-u001) | Multiplicity convention and proof depth. |
| [Finding](#finding) | [Sha23 comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison on the auxiliary disk and each isolating disk. |
| [Finding](#finding) | [Sha23 orders](../../literature/pdf/Sha23.pdf#page=81) | Theorem 7.43, counting by order. |
| [Finding](#finding) | [Sha23 disk theorem](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 and its homotopy proof on pp. 83–84. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1) and Theorem 1.1 at statement scope. |
| [Finding](#finding) | [L461 source](../../ledger/Yin_L_G0461_v1.md) | Lines 14–21 of “Sources and scope” for the selected edition and original reading. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő multiplication and multiplicative inequality before any sign conversion. |
| [Finding](#finding) | [Off26 setting](../../literature/pdf/Off26--arxiv-v1.pdf#page=9) | Point-mass initial condition in the unit circle discussion. |
| [Finding](#finding) | [Off26 equation](../../literature/pdf/Off26--arxiv-v1.pdf#page=10) | Coefficient in the equation before (1.14), for comparison only. |
| [Finding](#finding) | [Kab25 convention](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Section 2.5.2, centered real input and (2.16)–(2.17). |
| [Finding](#finding) | [Kab25 comparison](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | (2.18)–(2.19), sign, normalization and limited scope of Theorem 2.16. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual task and objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and criteria for resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure on all nonzero integer polynomials and both alternatives. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 fixed-input question, degree restriction and full observation requirement. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the deficient-rank obstruction only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational rank before extraction. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Evidence for the observation convention. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the meaning and limits of rational linear observation. |
