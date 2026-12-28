---
author: Yin
---

# Uniform fine exclusion bounds for C933 v205

## Finding

At 2026-12-28T12:10 UTC I found no mathematical gap in [C933 v205](../../claims/Yin_C_G0933_v205.md#statement), including (1)–(8) and the prediction consequences.
For fixed \(M\ge1\), \(0<\mu\le M\) and \(L=\log(1/b)\ge16\), (1) is uniform over all degrees, exterior multiplicities, lengths and centers, and (2) holds at every nonnegative intensity.
The posterior conclusions require \(|P(0)|=1\) and a separate window limit at each input and resolution.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer and took no part in developing or repairing the proof.
I received the candidate path and digest, review scope, allocation and startup facts.
I checked the entire candidate before assessment, 230 lines and 11,792 bytes with SHA-256 `D8789A84AC3265538CE261539A218A4041AC687D7CB92ADACF5E57159A330B3F`.
I formed and reported my initial findings from the candidate and the relevant mathematical arguments before consulting prior assessments, reviews or source records.
I used no development dialogue, draft, strategy or author defense.

### Fourier reduction and the state recursion

The chord from zero to one bounds \(e^{-\mu\rho}\) by \(1-p\rho\).
For \(0\le u\le1\) the closest Gaussian contributes at least \(1-u^2\ge1-u\), and outside the strip \(1-\rho_b=0\).
Unfolding the periodization gives \(bG(2\pi bk)\), where the stated differential equation gives \(G(s)=\sqrt\pi e^{-s^2/4}\).
At each finite length the Fourier sums converge absolutely, and integration keeps precisely the zero sums of the integer columns.
The centers contribute only phases to these terms.
Taking absolute values thus reduces every choice of centers to the same uncentered majorant \(Z_n\).
The Bernoulli expansion uses unnormalized Gaussian weights and requires no division by their mass.

The characteristic polynomial of multiplication by \(X\) is \(P\) in the cyclic power basis.
The exterior generalized eigenspaces, pairing conjugates, therefore give a real invertible restriction with \(\log|\det B|=\mu\), counting multiplicities.
Neither projection nor concatenation needs invertibility on the other summands, even for zero roots.
Reversing the independent sites turns the projected sum into \(\sum_i B^{n-1-i}v k_i\).
Its vanishing is necessary for the original sum to vanish, which is the direction needed for (6).

The first \(d\) projected columns span, and applying \(B^{-d}\) gives spanning negative powers.
The inverse powers decay exponentially up to a polynomial, so the infinite matrix sum is finite and positive definite.
The inverse square root normalizes it to the identity.
Shifting the sum then gives \(BB^{\mathsf T}=I+vv^{\mathsf T}\), whose determinant is \(1+|v|^2=e^{2\mu}\).
Each \(H_i\) is positive definite by backward induction.
For \(Q=H_{i+1}^{-1}\), eliminating the scalar square at a selected site leaves the matrix \(B^{\mathsf T}(Q-Qvv^{\mathsf T}Q/(1+z_i))B=H_i^{-1}\).
Counting integers in each strict superlevel interval and integrating the levels bounds the shifted scalar sum by \(1+1/(\sqrt\pi b\sqrt{1+z_i})\).
This gives exactly (5) after multiplication by \(\sqrt\pi b\).
The terminal Gaussian dominates the zero indicator and the initial value is one, proving (6) by summing in reverse order.

### Uniform estimate and removal of the dimension factor

The exponent \(a\) is positive already at \(L=16\) and increases to \(1/2\).
Adding \(\varepsilon I\) before conjugation contributes \(\varepsilon(I+vv^{\mathsf T})\).
For a positive definite \(A\), factoring out \(A^{1/2}\) on both sides shows that a rank-one addition \(s vv^{\mathsf T}\) multiplies the determinant by \(1+s v^{\mathsf T}A^{-1}v\).
With the factor \(|\det B|^{-2a}\) and the two Bernoulli probabilities this gives (7).

The inverse order gives \(y\le z\), while \(\varepsilon y\le e^{2\mu}-1\le 2e^{2M}\mu\).
Thus \(y\le 2e^{2M}/b\) even as \(\mu\) tends to zero.
Since \(p\le\mu\), the rounding term is \(O_M(\mu\sqrt b)\).
The remaining selected term satisfies (8) by \(1+(1+\varepsilon)y\le(1+\varepsilon)(1+y)\).
For \(y\le b^{-1/2}\), the two main terms sum to at most \(e^{-\mu}(1+\mu\sqrt b)+p(1+\mu b)\).
For larger \(y\), the first term is at most \(e^{-(1-2a)\mu}\) and \((1+y)^{a-1/2}\le e^{-(1/2-a)L/2}=1/L\).
Since \(L\sqrt b\) is bounded, both regimes give the stated exponential bound on the brackets with a constant depending only on \(M\).

Averaging in increasing order of \(i\) leaves every later weight fixed and bounds the conditional mean of \(w_i R(H_i)\) by \(\exp((-2a+C_M/L)\mu)R(H_{i+1})\) at each step.
The two endpoint determinants cost at most the factor \(((1+\varepsilon)/\varepsilon)^{ra}\).
For fixed \(P,b,n\), concatenating \(h\) zero sums preserves the relation by applying successive powers of \(C^n\) and preserves their product weights.
Thus \(Z_n^h\le Z_{hn}\), and taking the \(h\)-th root before \(h\to\infty\) removes this finite factor.
No uniform bound on the factor is necessary.
Using \(2a=1-4\log L/L\) proves (1).

### Pressure and prediction

At \(t=\mu\) the comparison \(K_b\le1-\rho_b\) gives \(p_b(\mu)\le\eta\mu\).
Convexity from zero gives \(p_b(t)\le t\eta\) below \(\mu\), and \(K_b\le1\) gives (2) above it.
For unit inputs the columns give uniform phases and \(K_b\) has mean zero, so Jensen gives \(p_b(t)\ge0\).
The ellipsoid in v202 has volume at least \(\exp(-n\mu-O_{P,u}(\log(2n)))\) for each fixed \(0<u<b\).
In fact the Taylor map in v66 is invertible by multiplicity, and the squared row norms at order \(h\) are at most \(n^{2h+1}\max(1,|\beta|)^{2n}\).
Multiplying the bounds after orthogonal projection proves the needed determinant estimate without the small-measure restriction on the mask theorem.
All phases in the ellipsoid have distance at most \(u\) from zero.
Sending \(n\) to infinity and then \(u\) to zero gives \(p_b(t)\ge t-\mu\) at every fixed \(t\), sufficient for the uniform relative comparison.

In v199 the two excluded arcs overlap in length \(b(1-\rho_b)\), so the autocorrelation minus one is \(bK_b/(1-b)\).
Averaging over the Poisson count cancels this factor and gives the exact collision integral with exponent \(t\sum_j K_b(X_j)\).
For \(0\le t\le\mu\) its logarithm is at most \(ntp_b(\mu)/\mu\) by convexity.
Jensen in the data law and thinning above \(\mu\) now yield \(I_n(t)\ge n(1-\eta_b)\min(t,\mu)\), with \(0\le\eta_b\le b+\eta\) since \(1-b\le c_b\le1\).
The count and clearance upper bounds are unchanged.
The latter uses the same determinant estimate and a clearance tail bounded by \(2ntu/b\) at distance \(u<1/4\), so its extra logarithmic cost vanishes after division by \(n\) at fixed parameters.

Unimodularity gives stationarity in both time directions.
The fixed-count linear information bound permits Poisson differentiation on compact intervals, including the right derivative at zero.
The expected gain \(G\) per unit intensity lies between \(D\) and \((1+D)/2\) by the posterior overlap formula in v199.
Conditioning decreases both quantities, and for a fixed centered radius \(h\) at most \(2h\) sites lack that window in a block of length \(n>2h\).
Hence the normalized derivatives converge to the limiting gain, and concavity bounds it by the slopes to or from \(\mu\).
Writing \(\delta=b+\eta\), this gives \(1-D(t)\le2\delta\mu/(\mu-t)\) below the threshold and \(D(t)\le\delta\mu/(t-\mu)\) above it.
There is no assertion of vanishing error at equality.

The conditional common mass on \(m\) omitted sites is at least \(e^{-mt}\), giving the factor \(2e^{mt}\) by the triangle inequality, also for the stated choices based on revealed data.
For both widths the clearance calculation uses \(t/b+s/b'\).
When \(t\ge\mu\), the additional information per site is at most \(\delta\mu\) in the upper limit.
Ordering the second observations by time and extending the centered windows bounds this increment below by \(s\) times the error before deletion.
Removing the second observation at zero and the other allowed sites therefore costs the factor \(2e^{kt+(m+1)s}\) in v199 (9).
At \(t=c\mu\) for fixed \(c>1\), the deletion count of v199 with \(\delta\) costs at most \(2/\sqrt\delta\) for small \(\delta\).
In the mixed estimate \(s=\sqrt\delta\,\mu\) and the indicated omission counts keep the exponential bounded for \(\mu\le M\).
Both errors tend to zero in the specified order of limits, with no uniform window length required.

### Source checks and limits

I checked the cited Mahler normalization in the Den09 record for §1, pp. 1–2 and the Gaussian attribution in the Tao09 record for §3, Exercise 41.
The first uses the total logarithmic measure with multiplicity and leading coefficient one here.
The second concerns an even kernel, so the Fourier sign does not change the calculation.
I reused the recorded source inspections and checked the local derivations without auditing the original sources anew.
I found no missing substantive source input.

I checked the selected decisions, relevant prior findings and bindings after my initial calculation.
The mathematical prefixes of v90, v136, v199, v201, v202 and v204 match the digests of the findings listed below.
I checked the needed v66 determinant argument directly in the current text.
The negative moment argument of v201 provides context, and the fixed-input convergence of v202 and the exterior-count bound of v204 are comparisons.
I did not recheck their unused arguments or the shrinking theorem of v136.
For the latter comparison the one-site cosine integral at any fixed positive lower bound for \(\mu\) is strictly greater than one by strict convexity of the exponential and the zero mean of the nonconstant cosine.
Its logarithm divided by the intensity is nondecreasing by convexity, and the single site bounds the normalized pressure from below by concatenation as in v90.
Thus the fine exclusion result alone does not give the single-frequency conclusion.
I did not audit the development history or review Task completion, and this finding makes no adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v205.md#origin) | Prior approaches, comparison of hypotheses and the purpose of the regularization. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G0933_v205.md#statement) | Every input, length, center, width and intensity in (1)–(2), with the unit lower comparison. |
| [Finding](#finding) | [Fourier expansion](../../claims/Yin_C_G0933_v205.md#gaussian) | Scaling, (3), absolute convergence, center removal, random sites and concatenation. |
| [Finding](#finding) | [Real recursion](../../claims/Yin_C_G0933_v205.md#state) | Projection, reversal, spanning, normalization, (4)–(6) and terminal bound. |
| [Finding](#finding) | [Determinant estimate](../../claims/Yin_C_G0933_v205.md#determinant) | Conditional ratio (7), (8), both regimes, integration order and dimension factor. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0933_v205.md#consequence) | Exact collision, information, both slopes, deletions, mixed recovery and one-frequency limitation. |
| [Finding](#finding) | [Fixed-input pressure](../../claims/Yin_C_G0933_v202.md#statement) | Unit scope, exact kernel, zero mean and both lower bounds. |
| [Finding](#finding) | [Exact collision](../../claims/Yin_C_G0933_v202.md#conclusion) | Replacement of the error, restrictions on the older widths and order of limits. |
| [Finding](#finding) | [v202 decision](../../claims/Yin_C_G0933_v202.md#decision-fine-exclusions) | Adopted pressure and prediction scope. |
| [Finding](#finding) | [Random exclusions](../../claims/Yin_C_G0933_v199.md#statement) | Poisson experiment, error, (1), and single-site cosine bound. |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0933_v199.md#information) | Subadditivity, count and volume bounds, exact second moment, Jensen and thinning. |
| [Finding](#finding) | [Slopes](../../claims/Yin_C_G0933_v199.md#derivative) | Fresh mark, gains, monotonicity and passage from finite derivatives to errors. |
| [Finding](#finding) | [One-site increments](../../claims/Yin_C_G0933_v199.md#causal) | Integral of the fresh-mark gain used by the ordered experiment. |
| [Finding](#finding) | [Common mass](../../claims/Yin_C_G0933_v199.md#translation) | The overlap identity (6) used in deletion. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0933_v199.md#deletion) | Bound (8), common mass and selection using revealed data. |
| [Finding](#finding) | [Two widths](../../claims/Yin_C_G0933_v199.md#mixed) | Gain order, second observation at zero, (9) and parameter choices. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Adopted observation model, bounds and limits. |
| [Finding](#finding) | [Exterior-count comparison](../../claims/Yin_C_G0933_v204.md#statement) | Measure, exterior multiplicities, allowed width and dependence of the previous threshold on dimension. |
| [Finding](#finding) | [v204 decision](../../claims/Yin_C_G0933_v204.md#decision-posterior-profile) | Scope of the accepted comparison. |
| [Finding](#finding) | [Random matrix](../../claims/Yin_C_G0933_v201.md#determinant) | Bernoulli observations and the negative determinant moment as motivation. |
| [Finding](#finding) | [v201 decision](../../claims/Yin_C_G0933_v201.md#decision-negative-moments) | Scope of the prior moment result. |
| [Finding](#finding) | [One-frequency estimate](../../claims/Yin_C_G0933_v136.md#statement) | Critical pressure, normalization and shrinking hypothesis in (1). |
| [Finding](#finding) | [v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Scope of the adopted comparison. |
| [Finding](#finding) | [Cosine cost](../../claims/Yin_C_G0933_v90.md#statement) | Normalization of the exponential and sign of the logarithm. |
| [Finding](#finding) | [Concatenation](../../claims/Yin_C_G0933_v90.md#elementary) | Conversion between single-frequency limit and supremum for each fixed input. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of the elementary comparison. |
| [Finding](#finding) | [Mask theorem](../../claims/Yin_C_G0933_v66.md#statement) | Measure convention and small-measure restriction on the principal result. |
| [Finding](#finding) | [Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Columns and determinant in remainder coordinates. |
| [Finding](#finding) | [Taylor determinant](../../claims/Yin_C_G0933_v66.md#taylor) | Independent calculation of (13) with arbitrary multiplicities and positive measure. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Taylor calculation. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure versus the unrestricted gap question. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable normalization and multiplicities. |
| [Finding](#finding) | [Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Recorded transform locator and Fourier convention. |
| [Finding](#finding) | [Hadamard attribution](../literature/Nay18/readme.md#edition) | Recorded edition and diagonal comparison for the Gram bound. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Taylor estimate and binding at the original v66 scope. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Elementary pressure normalization and binding for v90. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Statement coverage for the v136 comparison. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Separate check of the v136 quantifiers. |
| [Finding](#finding) | [R2492](Yin_R_G2492_v1.md#finding) | Coverage of the v199 experiment, gains, omissions and mixed widths. |
| [Finding](#finding) | [R2498](Yin_R_G2498_v1.md#finding) | Scope and binding of the earlier negative moment calculation. |
| [Finding](#finding) | [R2499](Yin_R_G2499_v1.md#finding) | Coverage of the v202 unit lower bound and posterior consequences. |
| [Finding](#finding) | [R2501](Yin_R_G2501_v1.md#finding) | Exterior-count and width restrictions in v204. |
