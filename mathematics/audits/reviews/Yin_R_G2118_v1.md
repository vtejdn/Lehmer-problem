---
author: Yin
---

# Independent review of the cost of a single periodic observation in C933 v103

## Finding

At 2026-12-26T04:16 UTC I found both theorems of [C933 v103](../../claims/Yin_C_G0933_v103.md#statement) supported at their stated scopes.
I checked the entire working candidate, lines 1–280, 14,971 bytes, SHA-256 `086C7BA748471F3ABFEBE5842C6A5C0FCF869F7F7274D330C84AAEE1F4D87655`, including the comparisons and qualifications.
I found no mathematical gap or unresolved source dependency in this argument.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context, with no role in proof development or repair.
I received the fixed input, questions, Task objective and startup facts, including notice that v100 had an assessment.
I first formed my findings from the candidate and the mathematical passages of its cited inputs, including the qualifications attached to the source formulas.
I then compared the selected decisions, the relevant portions of their review findings and bindings, and the source inspection evidence.
I used no development dialogue or author defense.
This review concerns the intermediate proof and makes no assessment of Task completion.

### Admissible mixtures and determinant weights

For \(G'=G+vv^{\mathsf T}\), congruence by \((G')^{-1/2}\) takes \(G\) to \(I-uu^{\mathsf T}>0\), so \(0<p=\|u\|^2<1\) and \(1-p=e^{-2s}\).
At each scale the determinant multiplier from \(H+\epsilon G\) satisfies
\[
 1+\epsilon v^{\mathsf T}(H+\epsilon G)^{-1}v\le 1+v^{\mathsf T}G^{-1}v=e^{2s}.
\]
The unit atom at \((H,c)\) dominates the observation because \(w\le1\), giving the finite upper bound after logarithmic averaging.
Compact support inside \((0,\infty)\) makes \(V_G(0)>0\) and gives continuity there.

For (4) the joint integrand \(F(x)g_{K,a}(x)\) is nonnegative and product measurable by continuity of the Gaussian in all its variables and Borel measurability of \(F\).
Lebesgue measure is \(\sigma\)-finite and \(\Lambda\) is finite.
Tonelli therefore bounds the tested integral in (1) by \(\int V_{G'}(K)\,d\Lambda\), even for infinite weighted cost.
The comparison need hold only almost everywhere.
The bound applies to every finite nonnegative Borel mixture on positive definite matrices and real centers, without countability, a common covariance, unit total mass or attainment of the infimum.
A test may depend on the incoming data and must work simultaneously for all outgoing pairs.

The Jacobian of \(x\mapsto (G')^{1/2}x\) is \(\sqrt{\det G'}\).
The transformed probability has covariance \((2L)^{-1}\), and \(\det(K+\epsilon G')=\det G'\det(L+\epsilon I)\).
Since \(\rho\) has mass one, (5) leaves exactly the factor \(\sqrt{\det G'}\) multiplying the test.
In the block split the conditional center is shifted by \(-B^{-1}L_{12}(y_2-c_2)\) from \(c_1\) in transformed coordinates.
The conditional parameter is \(B\) and the marginal parameter is \(S\).
Replacing \(B^{-1}\) by \((B+\epsilon I)^{-1}\) decreases the subtracted positive form, so the new Schur complement dominates \(S+\epsilon I\).
Taking determinants and averaging their logarithms gives (6), with the empty determinant equal to one.

The derivative of \(\log f(e^t)\) is \(a_{e^t}/2\) by bounded differentiation, and it increases since each \(e^t/(e^t+\epsilon)\) increases.
The tangent at \(\log\lambda\) thus gives the stated lower bound for \(f(r)\).
The singularity of \(L_\lambda\) is locally integrable because \(0<a_\lambda<1\).
Integrating over its interval superlevel sets maximizes the Gaussian expectation at zero shift, where scaling gives exactly \(f(\lambda)(r/\lambda)^{a_\lambda/2}\).
Successive conditioning and (6) prove (7) for arbitrary correlations.
At the matching diagonal parameter and center the independent factors attain equality, also after translating the test and center together.
Changing the values on the singular hyperplanes affects none of these integrals.

### The two ranges of scales in Theorem 1

The affine cosine weight lies in \([1-2\mu,1]\) and the exponential weight dominates it by \(e^{-x}\ge1-x\).
The law \(\rho\) may depend on \(G,v,\mu\) and is fixed before \(H\) is chosen.
For any outgoing \(L\), the variable \(u^{\mathsf T}y\) has variance \(R/2\).
The real scalar transform in v71 with phase \(2\pi j t\) gives modulus \(e^{-\pi^2 Rj^2}\), independently of the center.

If at least half the mass has \(\epsilon\le1000p\), then \(R\ge p/\lambda_{\max}(L)\) gives the fourth root bound in the candidate by retaining one eigenvalue and this half of the scale mass.
For \(\delta=1/256\) and \(x=\delta e^{-\pi^2R}\), expansion gives \((1+x)^4-1\le5x\).
Here \(5Rx\le5/(256\pi^2 e)<1/1000\), proving admissibility.
For \(H=\eta G'\) the phase variance is \(p/(2\eta)\), so the constant coefficient \(1-\mu+\delta\mu/2\) is the limiting expectation of the product with the affine weight.
The denominator tends to \(e^{-s}\sqrt{\det G'}f(0)^d\).
Taking the supremum over positive \(\eta\) suffices.
Writing \(z=(1-1/512)\mu\), we have \(z^2\le\mu^2<\mu/1024\), so \(\log(1-z)\ge-z-z^2\) gives (2).

In the complementary case more than half the mass has \(\epsilon>\lambda=1000p\).
At \(H=\lambda G'\), the factor \(1-p\epsilon/(\lambda+\epsilon)\) in the denominator gives a log gain at least \(p/8\) by \(-\log(1-t)\ge t\).
The product test attains equality before observation.
After normalization its first coordinate has density proportional to \(|x|^{-a_\lambda}e^{-\lambda x^2}\).
The boundary terms from \(x^{1-a_\lambda}e^{-\lambda x^2}\) vanish at zero and infinity, giving second moment \((1-a_\lambda)/(2\lambda)\).
Aligning \(u\) with this coordinate bounds the loss by \(2\pi^2\mu p(1-a_\lambda)/(2\lambda)\le\pi^2\mu/1000\).
Since \(p\ge2s-2s^2\) and \(\pi^2<10\), the logarithm is at least
\[
 \frac{\mu(1-1.01\cdot10^{-4})}{4}-\frac{\mu}{100}
             -\left(\frac{\mu}{100}\right)^2>\frac{\mu}{5}.
\]
The required exponent is at most \((0.01+1/1024)\mu<\mu/50\).
This covers atoms at the split as well as continuous laws.
The excess \(\mu/1024\) over \(s-\mu\) rules out a uniform \(o(\mu)\) remainder even for centered inputs.
The matrix range exists for arbitrarily small \(\mu\), for example with scalar \(G=1\) and \(v^2=e^{2\mu}-1\).

### The periodic test for arbitrary outgoing covariances

For positive integer \(m\), expansion gives Fourier coefficients \((1-|j|/m)_+\) and mean one.
The absolute values of the Gaussian factors then give the first bound of (8) for every offset.
Put \(q_0=e^{-\pi}<1/20\).
For \(R\ge1/\pi\) and \(q=e^{-\pi^2R}\), summing the geometric majorant gives
\[
 \Theta(R)^2-1\le\frac{4q}{(1-q_0)^2}<5q,
 \qquad 5Rq\le5q_0/\pi<1/2.
\]
For \(0<R\le1/\pi\), the periodized Gaussian converges uniformly on \([0,1]\) by its summable tails for fixed \(R\).
Termwise integration gives Fourier coefficients \(e^{-\pi^2 Rj^2}\), whose absolute sum is finite.
Uniform Fejér approximation identifies their sum at zero with the value of the periodization there.
Since \(e^{-1/R}\le q_0\), this value is at most \((1+q_0)/((1-q_0)\sqrt{\pi R})<1/\sqrt{2R}\), using \(2(21/19)^2<\pi\).

For \(u_1\ne0\) the largest eigenvalue of \(B\) is at least \(p_1/R\).
Thus \(\epsilon\le2p_1\) throughout the support gives \(D(B)/f(0)^l\ge\sqrt{1+1/(2R)}\).
Conditioning on the second block permits both its phase offset and the conditional center in (8).
Applying the translated form of (7) to the marginal and then (6) proves admissibility of (9), including an empty second block.

### Late indices in Theorem 2

The monic polynomial has total natural logarithmic measure \(0<\mu\le1/10<(\log 2)/2\), in the range of v66.
I checked the determinant limit there with multiplicities.
Monic division gives the two integral kernel bases, hence equal Gram determinants by a unimodular basis change.
The consecutive ratio is the squared minimum coefficient norm of \(PQ\) for real monic \(Q\) of the indicated degree.
Shifting \(Q\) proves nonincrease, and reflection of each exterior factor preserves the circle norm and gives leading coefficient of modulus \(e^\mu\).
The Taylor map is injective by divisibility by \(P\).
Its row bounds, including the single unit entry for each order at a zero root, give \(|\det T|^2\det G_N\le N^{\sum_\beta m_\beta^2}e^{2N\mu}\) by orthogonal projection.
Thus the nonnegative nonincreasing excesses \(s_i-\mu\) have vanishing averages.
In particular \(s_i\downarrow\mu\) and \(p_i\to p_*=1-e^{-2\mu}\in(0,1)\), with \(v_i\ne0\) throughout.

Taking traces in the inverse update gives
\[
 \sum_{i=d}^{N-1}\frac{\|G_{i+1}^{-1}v_i\|^2}{1-p_i}
                  =d-\operatorname{tr}G_N^{-1}\le d .
\]
This proves (10) for every fixed \(H>0\).
For the determinant factor in (11) we have
\[
 p_i-\epsilon u^{\mathsf T}(A_i+\epsilon I)^{-1}u
   =u^{\mathsf T}A_i(A_i+\epsilon I)^{-1}u
   \in[0,u^{\mathsf T}A_i u/\epsilon].
\]
The positive minimum of the fixed support gives uniform convergence of the factor to \(1-p_*>0\), hence (11).

In the eigenbasis of \(A_i\), the squared norm of the projection of \(u\) onto the eigenspaces above \(\eta_i=\sqrt{u^{\mathsf T}A_i u}\) is at most \(\eta_i^2/\eta_i=\eta_i\).
Thus \(p_1\to p_*\), so the strict support bound ensures a nonempty first block and admissibility of (9) eventually.
For fixed \(m\) the incoming blocks are independent, and the first phase has variance at least \(p_1/(2\eta_i)\to\infty\).
Approximate \(wF_m\) uniformly by a trigonometric polynomial.
Each nonconstant mode vanishes uniformly in all phase shifts by the Gaussian transform, including shifts from unbounded centers and the second block.
The translated factors on the second block integrate to \(\prod_{j>l}f(\lambda_j)\).
Consequently the lower bound (4) with (9) is
\[
 \frac{V_{G_{i+1}}(H)}{V_{G_i}(H)}
 \prod_{j\le l}\frac{f(0)}{f(\lambda_j)}
 \left(\int_0^1 w(t)F_m(t)\,dt+o_i(1)\right).
\]
The product lies between \((f(0)/f(\eta_i))^d\) and one, so tends to one even when the split varies.
Taking the lower limit in \(i\) first and then letting \(m\to\infty\) gives \(e^\mu w(0)=e^\mu\).
Omission supplies the matching upper bound.
No convergence rate in \(m\) or uniformity over changing polynomials is required.

### Actual omissions, scale comparison and source limits

In v100 the full \(G_i\) advances on every omission, while the Gaussian retains both its matrix and its center.
Starting from the initial Gaussian, \(r\) successive omissions at fixed retention probability \(\alpha=\mu\in(0,1)\) have coefficient \((1-\alpha)^r>0\) and leave the same centered input at arbitrarily late finite times.
Theorem 2 allows arbitrary centers even though a single such history has constant center.
The decay observation concerns fixed positive retention probability.
There is no uniform decay assertion for arbitrary varying probabilities or estimate of the history's share of total weighted mass.

Let \(\rho_k\) be the image of the v100 scale law under \(\epsilon\mapsto k\epsilon\).
The v100 Gaussian density becomes \(g_{kH,c}\) and \(V^{\rho_k}_{G_i}(kH)=k^{d/2}V_i(H)\).
The common factor cancels in the cost.
At unit precision normalization the unscaled range \(q e^{-t}\), \(0\le t\le T<\infty\), has maximum \(q=e^{2\mu}p_*<2p_*\).
This compares scale formulas only.
The actual large-\(k\) proof in v100 takes \(T=(\log k)/2\ge1\), and its rescaled maximum \(kq\) exceeds \(2p_*\).
Also \(1-\alpha+\alpha\cos^2(\pi t)=1-(\alpha/2)(1-\cos(2\pi t))\), so the affine weight in Theorem 1 corresponds to \(\alpha=2\mu\) for one bit.
Neither obstruction excludes estimates that combine histories or establishes either alternative of the original Mahler problem.

I accepted the source inputs at the cited U passages and checked their applicability without re-auditing the external proofs.
Den09 supplies the total root sum with multiplicities, with no division by degree.
Tao11 Theorem 1.7.15 supplies the nonnegative interchange independently of the duplicated display in Theorem 1.7.21.
Only qualitative Fejér approximation from the kernel in Tao10 is needed.
Indeed outside any fixed neighborhood of the integers its sine formula gives \(F_m=O(1/m)\), which together with positivity, unit integral and uniform continuity suffices.
The disputed Lipschitz error rate is unused.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v103 statement](../../claims/Yin_C_G0933_v103.md#statement) | Entire candidate, opening comparison, definition (1), quantifiers, both weights, (2) and (3), normalization and limits. |
| [Finding](#finding) | [Tests and matrices](../../claims/Yin_C_G0933_v103.md#dual) | (4)–(7), arbitrary outgoing measures, congruence, conditional parameters, singular tests and equality. |
| [Finding](#finding) | [Two scale regimes](../../claims/Yin_C_G0933_v103.md#scales) | Mass split, constants, limit over broad inputs, matching narrow input and logarithmic comparison in (2). |
| [Finding](#finding) | [Periodic test](../../claims/Yin_C_G0933_v103.md#periodic) | Both ranges in (8), periodization, offsets and admissibility of (9) for general covariances. |
| [Finding](#finding) | [Late omissions](../../claims/Yin_C_G0933_v103.md#omissions) | (10)–(11), spectral split, uniformity in centers, ordered limits in (3), occurrence and weight of histories. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic degree, total natural logarithm, root multiplicities and measure range for (12). |
| [Finding](#finding) | [C933 v66 density](../../claims/Yin_C_G0933_v66.md#proof) | Unit precision normalization, covariance and rank one determinant factor. |
| [Finding](#finding) | [C933 v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Remainder basis, Gram update, squared residual, monotonicity and lower bound in (12). |
| [Finding](#finding) | [C933 v66 Taylor bounds](../../claims/Yin_C_G0933_v66.md#taylor) | Confluent rows including zero roots, (13) and convergence in (12). |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the density and determinant proof and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Prior coverage of the Gaussian normalization and both bounds yielding the endpoint limit. |
| [Finding](#finding) | [C933 v71 scalar transform](../../claims/Yin_C_G0933_v71.md#shift) | Real one-dimensional Gaussian integral in (8), differentiation and frequency scaling. |
| [Finding](#finding) | [C933 v71 decision](../../claims/Yin_C_G0933_v71.md#decision-weighted-carry-transitions) | Selection of the transform calculation and R2016. |
| [Finding](#finding) | [R2016](Yin_R_G2016_v1.md#finding) | Prior check of the real scalar integral and its normalization. |
| [Finding](#finding) | [C933 v100 statement](../../claims/Yin_C_G0933_v100.md#statement) | Comparison with the mask law, digit count and stated range of the many-digit bound. |
| [Finding](#finding) | [C933 v100 Gram convention](../../claims/Yin_C_G0933_v100.md#upper) | Full Gram matrices and indices in (4). |
| [Finding](#finding) | [C933 v100 updates](../../claims/Yin_C_G0933_v100.md#gaussian) | Density at precision \(kH\), changed matrices and centers on measurement, unchanged Gaussian on omission. |
| [Finding](#finding) | [C933 v100 potential](../../claims/Yin_C_G0933_v100.md#potential) | Range of scales, log average and rescaling of the weight. |
| [Finding](#finding) | [C933 v100 iteration](../../claims/Yin_C_G0933_v100.md#iteration) | Initial centered Gaussian, critical probability and the estimate on individual branches. |
| [Finding](#finding) | [C933 v100 digit comparison](../../claims/Yin_C_G0933_v100.md#boundary) | One-bit factor and fixed-digit limitation. |
| [Finding](#finding) | [C933 v100 decision](../../claims/Yin_C_G0933_v100.md#decision-averaged-determinant-and-digit-count) | Adopted comparison scope, weight calculation and R2115. |
| [Finding](#finding) | [R2115](Yin_R_G2115_v1.md#finding) | Prior checks of v100 normalization, matrix updates, scale range and iteration at the critical probability. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, total logarithmic measure, Jensen formula and unit-circle zeros. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, both integration orders for a nonnegative product-measurable function. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | Proof of Proposition 9, period one kernel, Fourier multipliers, unit mean and qualitative approximation only. |
