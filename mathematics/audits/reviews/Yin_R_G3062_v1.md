---
author: Yin
---

# Independent review of prescribed spectra and extreme roots under finite free multiplication

## Finding

I found no unresolved mathematical gap in the full statement of Yin_C_G1011_v7, its proofs through (17), or the stated limits of the construction.
I reviewed the working file `mathematics/claims/Yin_C_G1011_v7.md` at 2026-12-31T06:24 UTC for Sheng Yin.
Its SHA-256 was `74ECE1F31CB3CDBBE48E5868D384026F3B8088AC0D8B6CE07384443786AE83E0`.
I served as an isolated Codex reviewer in a fresh context and took no part in developing the proof.
The assignment identified earlier adoptions and supplied no verdict on this candidate.
I formed my initial findings from the mathematical bodies of the candidate and the cited project inputs before checking the relevant decision rows, source records and R2963.
I checked the integral limit directly and used R2963 only to confirm the scope of its earlier inspection.
This finding concerns the intermediate claim and gives no Task verdict.

### Spectrum, cost and inverse construction

The product of signed coefficients in dimension \(n\) carries a single binomial denominator \(\binom n\ell\) and a factor \(X^{n-r}\).
The coefficient of degree \(r-1\) in \(f\) gives \(\sum_i\lambda_i=S\sum_i a_i/n\), in agreement with both formulas for \(\mu\).
Each lifted quadratic has product one and sum \(\lambda-2\), with a double root at one for \(\lambda=4\).
The missing zero traces give pairs at \(-1\).
The circle formula therefore counts exactly one positive logarithm per exterior pair, including multiplicity, and yields \(L\le 2+2\cosh\mathcal E(f)\) when the cost is positive.
For an integral lift of zero cost the characteristic polynomials of powers of its companion matrix have integral coefficients bounded by the fixed binomial coefficients.
Their finite union of root sets contains every positive power of each nonzero root, forcing torsion.
The coefficient of \(z^\ell\) in \(z^\ell(1+z)^{2(d-\ell)}\) is one and all lower coefficients vanish.
This triangular recovery survives common scaling and padding to dimension \(n\), so a nonzero clearing scalar for a nonintegral rational output has modulus at least two and contributes at least \(\log 2\).

In (5) the divisibility \((s)_j\mid n\mid(n)_j\) applies for \(1\le j\le r\), and \(\binom sj/\binom nj\) cancels the entire multiplier.
For \(s>r\ge2\) both inputs have zero and positive roots once the positivity of \(A\) is established.
At fixed \(U\) the scaled coefficients converge termwise and the opposite endpoint signs on disjoint intervals in the positive half-line give all the roots.
For the prescribed dimensions the integral trace matrix is the Gram matrix of the Vandermonde matrix.
Its positive integral determinant bounds each separation below by \(5^{1-\binom r2}\) when the remaining differences are bounded by five.
The nonzero constant term gives \(\min\xi_i\ge5^{1-r}\).
Both bounds exceed \(2d_0\), so the endpoint signs are opposite with moduli at least \(d_0^r\).
Since \(0\le\log M_j\le r^2/s\le1/2\), the perturbation there is at most \(2r^2 11^r/s<5^{-r^3}\) for every \(s\ge s_r\).
This gives simultaneous realization of the entire prescribed spectrum.
The example gives \(35^2-4\cdot165=565\) and recovers coefficients \(-5,3\) at \(n=56\).

Positivity gives the implication from a uniform trace gap to exclusion of the unrestricted sequences, and \(r/n_r\le r/s_r\to0\) gives the specialization.
In the reverse direction a factor containing an exterior root has positive cost bounded by the original cost.
Primitivity over \(\mathbb Z\) and monicity give an integral monic irreducible factor, which is separable in characteristic zero.
Its roots are eventually at most five and bounded degrees would allow only finitely many positive costs.
Thus the factor degrees tend to infinity and the prescribed construction contradicts the last exclusion even for originally reducible outputs with repetitions.

### Polarization, motion and the outlier estimate

In (6) uniform sampling without replacement gives each coefficient with the original list lengths held fixed.
For the diagonal specialization the \(m\) identical partial derivatives sum to \(Q'\).
When \(\Im z\le0\), each nonzero reciprocal \(q\) on the right of the diagonal zero equation satisfies \(\Im q>(-\Im z)|q|^2\).
Averaging preserves strictness even with zero padding if the diagonal is nonconstant, whereas the left side satisfies the reverse weak inequality.
A nonzero constant persists unchanged.
Padding the other list with zeros introduces only \(t^{n-r}\), harmless for \(\Im t>0\).
Conjugation, the common sign for \(t<0\), and \(e_r(a)e_r(b)>0\) give precisely \(r\) positive roots.

With the opposite list nonnegative the location of the vanishing increment \(1/R_w\) gives \(\Im R_w\le0\) even for a varied list with negative real entries.
The angular sign at a real pole forces order one and a positive residue, and decay removes the polynomial part.
Each positive coordinate increase replaces one copy per pole by a larger root in the next interval, including the final unbounded interval.
Roots surviving cancellation remain counted even if a new root coincides with them.
Decreasing two coordinates without bound and dividing by the square of the decrease gives the mixed derivative sign above the largest root and then at it by continuity.
At the new largest root the old value is the negative of the mixed partial times \((w_i-w_j)^2/4\), so averaging cannot increase the maximum.
The sum of squared deviations falls by half the squared range at each extreme pair averaging step, forcing that range to vanish.
Bounded roots and uniqueness of the limiting factorization justify passage to the constant list.
Averaging \(y\) and separately keeping only \(H\) give \(\max x_i\le L\) and \(H\sum_i x_i/n=\mu\Delta\le L\).

For the common shift the transformed entries are bounded by \(t x_i/(t-qM_x)\) with positive denominator.
The scaled maximum is below \(t\) whenever \(t>L_0+qM_x\), and the prefactor is positive.
Monotonicity then permits increments anywhere in \([0,q]\).
At \(t>L\) the leading coefficient of \(-\Phi_{y_j}\) ensures a nonempty residue sum, hence \(D_j>0\).
Both Euler identities give \(rW\), and \(\Phi-x_i\Phi_{x_i}\) equals \(t\) times the average product omitting slot \(i\), giving the equality in (8).
The mixed derivative sign orders \(E_i\) with \(x_i\), hence also \(x_iE_i\) with \(x_i\).
The resulting inequality \(\sum_i x_i^2 E_i\ge\mu rW\) gives \(T\ge\mu G(t)\).

For \(\Im w>0\) the direction \(H-y_j\) keeps the second list in the closed upper half-plane and fixes position \(p\).
At \(t-i\epsilon\) the vanishing increment at \(p\), when it exists, must have negative imaginary part.
Its reciprocal has positive imaginary part, giving the weak sign for \(g\) at regular points in the limit.
An interior pole would violate that sign on a small circle, and conjugation excludes the other half-plane.
For real \(w\le0\) monotonicity and (7) keep \(g\) regular and nonnegative.
For \(0\le w<(t-L)/(HL)\) the shift bound keeps the maximum strictly below \(t\).
Thus the real poles have the asserted positive lower bound and negative residues.
The sign along upper rays excludes polynomial terms above degree one and forces the linear slope to be nonnegative.
Nonnegativity at negative infinity forces that slope to vanish.
The remaining constant is nonnegative, giving \(g'(0)\le HL D_p/(t-L)\) also for a constant function.
Summing \((H-y_j)\Phi_{y_py_j}/\Phi=D_p-D_j\) gives \(nD_p-rT\), with zero contribution at ties.
I obtain \(rT(1+HD_p)=(n+rW)D_p+g'(0)\).
Dropping the nonnegative \(rT\) term and dividing by \(rHD_p>0\) gives (1) with the error \(L/[r(t-L)]\).

### Projection and ordered support bounds

Differentiating \(p\) and normalizing by \(r!/n!\) gives the coefficient ratio \(\binom r\ell/\binom n\ell\) and hence (10).
The rank condition \(s\ge r\) excludes a zero of \(Q\) at the origin.
Above the largest root, \(M_1M_3-M_2^2=\sum_{i<j}w_iw_j(w_i-w_j)^2\) proves concavity of \(K\).
At \(K(z)=\alpha>0\) the strict bound \(1/\alpha>1/(z-\max_i\gamma_i)\) ensures \(w=z-\alpha>\max\gamma_i\) for degree at least two.
The tangent inequality gives \((1-K'(w))/K(w)\le1/\alpha\).
The decreasing logarithmic derivative of \(p_0'\) then bounds the largest shifted derivative root by \(w\), including the step to degree one.
Iteration keeps \(\alpha=1/(n A_+(z))\) fixed, and the final unshifted maximum is at most the shifted one.
Reflection gives the lower estimate with \(A_-\), valid also when the reflected largest root is zero.
For the upper choice of \(z\), \(\rho z=\Delta+\sqrt\Delta\) and \(z/(z-H+1)\le1+\sqrt\Delta\).
For the lower choice, \(\rho z=\sqrt\Delta\) and \(z/(z+H-1)\ge1/(1+\sqrt\Delta)\).
These give the constants in (2), including \(n=r\) with zero derivative steps.
Replacing the \(q_i\) by their actual positive extremes preserves the ordered comparisons even if the numerical lower estimate is negative.
Division by each \(x_i>0\) is uniform down to the smallest entry.

### Integral limits and multiplicities

Translation by \(-2\) gives the interval of the growing irreducible factor argument in C1003 v2.
Such factors eventually avoid both branch values and give distinct lifted roots with moduli uniformly tending to one.
With smoothing parameter \(0<s<1\), the pointwise reflected distance inequality and \(|1-su|^2-s|1-u|^2=(1-s)(1-s|u|^2)\) for \(|u|\le1\) justify the smoothed bound there.
The ordered off-diagonal log distances of the original lift roots sum to the log absolute discriminant, which is nonnegative.
The normalized diagonal error is at most \(\log(1/(1-s))/l\) for lift degree \(l\).
Taking \(l\to\infty\) before \(s\uparrow1\) gives zero for each limiting nonzero Fourier mode of the phases.
Uniform convergence of the moduli to one transfers phase moments to trace moments.
Each trace occurs twice and uniform approximation on a compact interval gives the cosine law.
For squarefree outputs bounded-degree factors contribute vanishing mass by finiteness, and any persistent large-degree test error would select a contradicting sequence of factors.
This proves the translated law and \(\mu\to2\).
At fixed \(t>4\) the eventual separation from the roots permits the resolvent test and the tangent substitution gives \(1/\sqrt{t(t-4)}\).
For every integral output \(\mu\ge1\) by the nonzero integral product, so (1) gives (11) if \(\Delta\ge\epsilon>0\).
The divergence as \(t\downarrow4\) excludes that subsequence for squarefree outputs.
Then (2) gives relative convergence and \(r/s\le\Delta\) gives (3) there.

At a multiple root the simple poles in (7) force all first partials in the second list to vanish.
Two unequal entries force the mixed partial to vanish as well, so leaving those slots last gives a zero form by degree two.
In the basis \(e=(b_\ell,1)\), \(e'=(1,0)\), differentiation in direction \(e\) gives \(V^{d-1}p_0'(T/V)\).
A constant \(p_0\) gives annihilation and all \(d\) roots at \([e]\).
Otherwise the multiplicity at \([e]\) stays \(d-\deg p_0\).
Each finite root loses one copy and Rolle's theorem exhausts the remaining degree with simple gap roots.
The old point at infinity is finite in this chart, so no additional multiple root escapes the count.
Immediately before the first annihilation \(d\ge3\), and tracing the multiple direction back adds one copy exactly at each different earlier direction.
Thus \(m_\alpha=d+\#\{\text{earlier different slots}\}\) and \(n-m_\alpha\) earlier slots equal \(c=t_0/\alpha>0\).
The annihilating slot adds one, so the multiplicity is at least \(n-m_\alpha+1\ge n-r+1\), proving squarefreeness for \(s\le n-r\).
Eventually this multiplicity exceeds \(n/2\), forcing a unique \(c\) with no distinct conjugate and hence a positive integer.
Nonscalarity gives \(1\le k<r\), and \(s\ge n-k\) gives (3) on the repeated subsequence.

### Residual laws and exceptional coefficients

In (12) the unique type of term of order \(m_\alpha-k\) for \(m_\alpha\ge k\) selects all \(k\) positions among the copies of \(\alpha\).
Its coefficient is nonzero since \(e_k(z)\) is the product of the nonzero deviations.
The backwards count covers every multiple root, so division removes each in full.
Truncation respects complete conjugacy classes, giving monic integral residuals of the same degree \(h\ge k\) with \(F_c\) squarefree.
By (13) both spectra lie in \((0,4+o(1)]\).
Every removed value survives in \(B_c\) since \(k\ge1\).
Bounded \(h\) along a subsequence would leave only finitely many possible maxima of \(f\), incompatible with \(L>4\) and \(L\to4\).
Thus \(h\to\infty\) and the squarefree law applies to \(F_c\).

Raising the entries below \(c\) leaves at most \(k\) deviations and preserves the divisor \(D_c\).
Subtracting its counting function from all three lists preserves both ordered comparisons.
The shift bound and (13) give the common upper bound \(15\) eventually.
Cancelling the common trace in the first comparison gives a difference at most \(\rho Lk/(1-k/n)=o(h)\), so the raised residual has the same weak limit.
The product of the \(\beta_i/c\) is a positive integer and the limiting log integral is \(2m(1+z)=0\).
For fixed \(\epsilon>0\), the derivative lower bound \(1/(15+\epsilon)\) in (16) controls the mean ordered difference and \(\log c\) simultaneously.
Taking upper limits before decreasing \(\epsilon\) is justified by weak convergence for the regularized test and then domination by \(|\log x|+\log5\) for the limit law.
Thus \(\log c\to0\) and \(h^{-1}\sum_i(\tau_i^+-\beta_i)\to0\).
Integrality gives \(c=1\) eventually, and uniform continuity of test functions on the common compact interval gives the same limiting law for \(B\) and \(F\).
The second trace difference and \(u\ge1\) give \(\rho\sum_j(b_j-1)_+=o(h)\).
A block of \(k\) equal retained roots with nonvanishing proportion would give an atom by compactness, proving \(k=o(h)\).
If \(\Delta\) stays bounded below, a positive lower bound for \(h/r\) on any further subsequence would transfer the divergent edge resolvent of \(F\) to \(G\), contradicting (11).

The first \(k\) rows defining \(D_k(A)\) form a triangular integer matrix with positive diagonal \(e_1(a),\ldots,e_k(a)\).
The determinant clears every admissible last coordinate, so the least positive clearing integer exists.
Translation of \(P_b\) gives integral deviation sums, and the count \(\binom{n-j}{\ell-j}\) gives the admissible vector in the proof.
Its last coordinate is nonzero, hence \(D_k(A)|d_k|\ge1\).
The bound \(ru\max b_j/n\le L\le5\) and \(u\ge1\) give \(|z_j|\le5n/r\), and \(\binom nk\ge(n/k)^k\) gives (17).
The proposed upper bound \(D_k(A)^{1/k}=o(r/k)\) would contradict (17) on the stated residual class and remains an open condition.
The realization requires the prescribed polynomial as input, and the integral limits use the whole output.
A general exclusion for extracted factors and the unrestricted gap both lie outside these conclusions.

### Source checks

I found the cited evidence sufficient for the uses above.
I accepted the recorded Haar convention, centered Jensen formula including circle zeros, primitive product rule and compact interval approximation at their stated scopes.
The centered corollary and the boundary argument in Hay59 justify the root sum after removing any power of the variable.
The Smy08 references identify the torsion characterization and discriminant product, both justified locally here.
I checked MSS15 arXiv v2 at the cited definition and root statement and directly compared the operator on page 10 and inequality (18) on page 22.
The application uses positive shift and the inequality alone.
I checked the local proofs of positivity and of the derivative estimate and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1011_v7.md#origin) | I checked the distinction between unequal ranks, the earlier tests and extraction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v7.md#statement) | I checked all rank and integrality hypotheses, quantifiers, normalizations and conclusions. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1011_v7.md#lift) | I checked the quadratic factors, total cost, torsion test and clearing scalars. |
| [Finding](#finding) | [Prescribed spectrum](../../claims/Yin_C_G1011_v7.md#inverse) | I checked divisibility, sign stability, the uniform dimensions and the example following (5). |
| [Finding](#finding) | [Trace gap](../../claims/Yin_C_G1011_v7.md#gap) | I checked all implications, factor selection and the passage to unbounded degrees. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_G1011_v7.md#slots) | I checked (6), specialization on the closed half-plane, padding and strict positivity. |
| [Finding](#finding) | [Coordinate comparisons](../../claims/Yin_C_G1011_v7.md#interlace) | I checked (7), root multiplicities, mixed partials, averaging and both maximum bounds. |
| [Finding](#finding) | [Common shift](../../claims/Yin_C_G1011_v7.md#shift) | I checked the factorization at fixed test point and the bound for unequal increments. |
| [Finding](#finding) | [Largest entry](../../claims/Yin_C_G1011_v7.md#outlier) | I checked the ordering in (8), the pole and constant terms in (9) and the derivation of (1). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1011_v7.md#projection) | I checked (10), iteration of the barrier shift, reflection and both ordered bounds in (2). |
| [Finding](#finding) | [Squarefree limits](../../claims/Yin_C_G1011_v7.md#arcsine) | I checked the translated limit, its transform, (11) and the squarefree part of (3). |
| [Finding](#finding) | [Multiple roots](../../claims/Yin_C_G1011_v7.md#multiple) | I checked the annihilating direction, backwards multiplicities, the support threshold and the rest of (3). |
| [Finding](#finding) | [Residual factors](../../claims/Yin_C_G1011_v7.md#residual) | I checked (12), exact removal, integrality, (13) and divergence of the residual degree. |
| [Finding](#finding) | [Residual distributions](../../claims/Yin_C_G1011_v7.md#log) | I checked (14)–(16), the eventual integer value, both laws, (4) and the conclusion for a large entry. |
| [Finding](#finding) | [Exceptional entries](../../claims/Yin_C_G1011_v7.md#coefficients) | I checked the triangular system, the deviation vector, (17) and the conditional exclusion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1011_v7.md#scope) | I checked the limits of realization, of the edge hypothesis and of whole-output integrality. |
| [Finding](#finding) | [C1011 v1](../../claims/Yin_C_G1011_v1.md#statement) | I checked the equal-rank denominator comparison in the introduction. |
| [Finding](#finding) | [C1011 v1 lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked that triangular coefficient recovery is independent of equality of ranks. |
| [Finding](#finding) | [C1011 v2](../../claims/Yin_C_G1011_v2.md#statement) | I checked the positive limiting multiplicity assumptions for the prime comparison. |
| [Finding](#finding) | [C1011 v3](../../claims/Yin_C_G1011_v3.md#statement) | I checked the separate rational factor setting and its extraction hypotheses. |
| [Finding](#finding) | [C999 v2](../../claims/Yin_C_G0999_v2.md#composition) | I checked the diagonal derivative identity used for the half-plane specialization. |
| [Finding](#finding) | [C1003 v2](../../claims/Yin_C_G1003_v2.md#integer) | I checked the proof for growing irreducible factors in (5) after translating the interval. |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the pointwise reflection and smoothing inequalities used by C1003 v2. |
| [Finding](#finding) | [R2963 v1](Yin_R_G2963_v1.md#finding) | I checked the independent coverage of the integral limit against its binding to C1003 v2. |
| [Finding](#finding) | [MSS15 U001](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched Definition 1.4, page 3, (4) to the signed dimension-dependent coefficients. |
| [Finding](#finding) | [MSS15 U001 scope](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the recorded statement-level inspection of Theorem 1.6 on page 4. |
| [Finding](#finding) | [MSS15 edition](../literature/MSS15/readme.md#yin-arxiv-v2) | I matched the retained preprint to arXiv v2 for the cited pages. |
| [Finding](#finding) | [MSS15 notation](../../literature/pdf/MSS15--arxiv-v2.pdf#page=10) | I checked the real-rooted class and the sign of the derivative in the operator in Section 1.5. |
| [Finding](#finding) | [MSS15 Lemma 4.4](../../literature/pdf/MSS15--arxiv-v2.pdf#page=22) | I checked (18) for positive shift and degree at least two as attribution for the local inequality. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the total natural logarithm convention in Section 1 of v1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient and multiplicities retained. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability in Part I, Section 1.2. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the characterization on page 322 with products and multiplicities allowed. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of the discriminant in Section 9. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 over the integers for monic factors and multiplicity truncation. |
| [Finding](#finding) | [Enc26](../literature/Enc26/readme.md#uniform) | I checked the uniform approximation input to C1003 v2 after affine rescaling. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the restricted trace domain with the full polynomial question. |
