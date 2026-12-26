---
author: Yin
---

# Independent review of the adjusted cosine fields and the angle count in C933 v108

## Finding

At 2026-12-26T05:39 UTC I found both theorems of [C933 v108](../../claims/Yin_C_G0933_v108.md#statement) supported throughout, including [Theorem 2](../../claims/Yin_C_G0933_v108.md#energy), the lower estimate at every finite length and both directions of each test equivalence.
I found no unresolved mathematical step.
The source attribution question for (8) below does not affect its proof.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the specified inputs, hashes, review scope, startup facts and original objective.
I checked the entire working candidate, lines 1–326, 16,384 bytes, SHA-256 `D276CC56B3D4DB616B7564A04680F59FDB13B8AC81DDBA5883AE06EC9B9FAF08`.
I first formed findings from the candidate and the mathematical passages of its inputs, treating embedded review links as pointers only.
I used no development dialogue, author defenses or prior review conclusions to form those findings.
Only then did I compare the relevant decisions, source evidence and findings listed below.
I verified v107 before its assessment at SHA-256 `421EDBFADD238602A7ADE4F4C1B9BCE172EC64DE7430DB80A12AC2ED5814BF88` and confirmed the same digest for its first 21,886 bytes after the decision was appended.
The interface checks below are direct and do not assume v107's transition theorem.
This is an intermediate proof review with no Claim adoption, Task verdict or formal verification.

### Pressure, past coordinates and concentration

I use the full natural logarithmic measure \(\mu\) with multiplicities and the depth \(0<\sigma\le\mu\) of the nonempty conjugation-invariant selection.
For intensity \(b\ge0\), let \(Q_n(b)=e^{-nb}Z_n(b)\) in v107's normalization.
Expanding each factor gives the characteristic function of the difference of two independent Poisson variables of mean \(b/2\).
Integration selects zero in the full remainder lattice.
The absolutely summable coefficients have total mass one, and the all-zero draws give \(Q_n(b)\ge e^{-nb}\).
Two zero residues concatenate to zero after multiplying the second by the appropriate power of \(X\).
Thus the negative logarithms are nonnegative and subadditive.
Division into blocks of any fixed length and a bounded remainder gives convergence of their quotients to the infimum \(\Psi(P,b)=b-p(b)\).

I also checked the unrestricted upper estimate in v90.
For \(n\ge d\), the first \(d\) columns give \(W_n=\sum_{k<n}v_kv_k^{\mathsf T}\ge I\).
The ellipsoid \(x^{\mathsf T}W_n x\le1/16\) projects injectively and costs at most \(b\pi^2/8\) in the exponent.
The Taylor map at all roots through orders below their multiplicities is invertible on degrees below \(d\) by divisibility.
On the remainder columns its row of order \(h\) at \(\beta\) agrees with that for the powers, of norm at most \(n^{h+1/2}\max(1,|\beta|)^n\).
Orthogonalizing rows gives \(\log\sqrt{\det W_n}\le n\mu+O_P(\log(2n))\).
The ellipsoid volume therefore gives \(\Psi\le\mu\) at fixed \(P,b\) as \(n\to\infty\).

The finite rates are nondecreasing and concave by nonnegativity of the cost and log convexity of its Laplace integral.
These properties pass to the limit.
The chord from zero to \(\mu\) and monotonicity beyond \(\mu\) yield
\[
 -n^{-1}\log Q_n(b)\ge\Psi(P,b)\ge (1-p(\mu)/\mu)\min(b,\mu).
\]
The limiting ratio attains its infimum at \(b=\mu\).
This gives exactly the finite lower estimate and the contradiction subsequence in v108 without v90's fixed bound on exterior multiplicity.

In the complexified past, applying the factors of the shift for all other reciprocal roots kills their terms and acts invertibly on the remaining polynomial factor.
A polynomial zero on all nonnegative indices vanishes identically.
Conjugate pairing gives the required real coordinates, and triangularity gives \(|\det T|=e^{-\sigma}\), counting the selected multiplicities.
Exponential decay times polynomial growth gives absolute convergence of the Gram series at fixed \(P\), and independence gives \(H>0\).
The rank-one identity \(THT^{\mathsf T}=H-f_0 f_0^{\mathsf T}\) gives \(f_0^{\mathsf T}H^{-1}f_0=1-e^{-2\sigma}\).
For \(H_l=T^lH(T^l)^{\mathsf T}\le H\), inverse order gives
\[
 f_l^{\mathsf T}H^{-1}f_l\le f_l^{\mathsf T}H_l^{-1}f_l=1-e^{-2\sigma}\le2\mu .
\]
This bounds every unit vector's squared value by \(2\mu\).
Cauchy–Schwarz bounds its mass on at most \(K/\mu\) lags by \(\sqrt{K\mathcal K_P}\).
Conversely, on \(B=\{l:|a_l|^2>\eta\mu\}\) there are at most \(1/(\eta\mu)\) lags, and
\(\mu^{-1}\sum_l |a_l|^4\le\eta+2D_P(B)\).
Taking the uniform bound first at fixed \(\eta>0\), then letting \(\eta\downarrow0\), proves the equivalence with v107 (1) alone.

### Finite fields and both extensions of the interval

The constant coefficient expansion gives nonnegative means, strictly positive at a site with positive field by its own linear term.
Differentiating the bounded finite integrands locally gives the covariance matrix, positive semidefinite with entries of modulus at most one.
For the entrywise sign take the product of two observable differences on independent copies, with expectation twice the covariance.
The substitution \((x,y)\mapsto(x+y,x-y)\) preserves product Haar probability by surjectivity.
Each difference becomes \(-2s_i(x)s_i(y)\), with \(s_i\) the corresponding sine.
Expansion of \(\exp(2\sum h_k c_k(x)c_k(y))\) then yields nonnegative multiples of squares of real integrals, with absolute convergence for every fixed finite field vector.
The transpose of multiplication by \(X\) preserves Haar probability since its determinant is nonzero by \(P(0)\ne0\).
This proves the shift invariance needed even for unequal fields.

The order-preserving map \(\mathcal T\) sends nonnegative vectors into the unit cube.
Its decreasing iteration from \(\mathbf1\) gives the maximal fixed point \(m\) and respects interval inclusion by comparison with zero fields outside the old interval.
For any \(x\ge m\), even outside the cube,
\(m\le\mathcal T^k(x)\le\mathcal T^{k-1}(\mathbf1)\) for \(k\ge1\).
The supporting plane of \(F_I\) at the field corresponding to \(x\) gives the increment \(t\epsilon\,\mathcal T(x)^{\mathsf T}(\mathcal T(x)-x)\) as a lower bound before the penalty.
Subtracting the penalty difference gives \(J(\mathcal T(x))-J(x)\ge t\epsilon\|\mathcal T(x)-x\|_2^2/2\).
Hence \(J(x)\le J(m)\) by iteration and continuity, giving (4) for \(x=m+u/(t\epsilon)\) whenever \(u\ge0\).
Neither uniqueness nor contraction is required.

Enlarging on the left after shifting preserves the lag and cannot decrease the finite mean, so the limit along all lengths exists at each lag.
Enlarging on the right takes old site \(n-1-l\) from lag \(l\) to \(l+1\).
The sum \(S_n\) of increases at old sites satisfies \(0\le S_n\le A_{n+1}-A_n\).
Since \(A_n\le n\), infinitely many lengths have \(S_n\le2\).
On these lengths the covariance bound controls every old site's increase by \(t(1+\epsilon)+t\epsilon S_n\).
The same subsequence works for each fixed lag at this \(P\), giving (5) for all lags.
At uniform field \(t=\mu\), integrating the last field from zero bounds the log integral increment by \(t\) times the uniform endpoint mean.
This mean is at most the adjusted finite endpoint mean by field monotonicity.
Telescoping and taking the limit of the averages give \(p(t)\le t m_0\).
Failure of (2) therefore gives a fixed \(0<c<1\) and a subsequence with \(m_l\ge m_0\ge c\) for the choice \(\epsilon=c/8\).

### Translation, summability and determinant

For \(n>j\), the reversed list \(a_{n-1-k}\) extends to all forward indices \(k\) by its polynomial formula.
Each term is \(\beta^k\) times a polynomial of degree below the multiplicity in \(P\).
The resulting real solution supplies the first \(d\) values even for \(n<d\).
Dividing these by \(2\pi\) gives the imaginary translation vector.
Absolute convergence of the character expansion for each fixed translation leaves the constant coefficient unchanged.
Reflection makes the initial character mean real.
Taking absolute values contributes \(e^{-a_j}\) and multiplies the field at lag \(l\) by \(\cosh a_l\), so the entire perturbation is admissible in (4).

Extend the two finite summands by zero beyond the interval.
For fixed \(P,a,j\), the coefficients converge at each lag, and \(\|a\|_\infty\le\|a\|_2\) gives summable bounds proportional to \(|a_l|^2\) and \(|a_l|^4\), independent of \(n\).
The finite mean tends to \(m_j\ge c\), so its logarithm converges.
This proves (6) before choosing the Gram vector, with no passage to a limit of varying tilted measures.

With \(w_l=m_l(1+\epsilon m_l)\) one has \(ctH\le G\le2tH\).
Thus \(q_l\le2/c\), and Cauchy–Schwarz for \(G^{-1}\) gives \(|a_l|\le\sqrt{q_lq_j}\le2/c\).
Contraction with \(G\) gives \(a_j=q_j=t\sum_l w_l a_l^2\), so \(t\sum_l a_l^2\le2/c^2\).
In (6) the linear displacement and quadratic cost combine to \(-q_j/2\).
On this bounded range, both \(\cosh a_l-1-a_l^2/2\) and \((\cosh a_l-1)^2\) are \(O_c(a_l^4)\).
Their total cost is uniform in \(j\) since
\[
 t\sum_l |a_l|^4\le t\mu\,\mathcal K_P\|a\|_2^4
 \le 4\mathcal K_P/c^4.
\]
This proves (7) for the same \(G\) at every lag without the field average or common probability measure of v107.

Put \(\Delta w_l=w_l-w_{l-1}\), \(w_{-1}=0\).
The increments are nonnegative, sum to at most two and for \(l\ge1\) are at most \((1+2\epsilon)(1+3\epsilon)t\le12t\).
Reindexing the absolutely convergent matrix series gives \(G-TGT^{\mathsf T}=t\sum_l\Delta w_l f_l f_l^{\mathsf T}\).
After conjugation by \(G^{-1/2}\) the initial term has norm at most \(4t/c\), and the rest is bounded by \(12t^2G^{-1/2}HG^{-1/2}\le(12t/c)I\).
The complement of this conjugated difference has determinant \(e^{-2\sigma}\).
For \(\rho=16t/c<1\), summing \((1-\rho)(-\log(1-x))\le x\) over the eigenvalues of the difference gives
\[
 (1-\rho)\sigma/t\le \tfrac12\sum_l\Delta w_l q_l .
\]
The total increment bound keeps the summed error in (7) at \(O_c(\mathcal K_P)\).
With \(y=m_0\) the first term uses \(w_0\le(1+2\epsilon)y\).
The later right endpoint sums for decreasing \(-\log u\) are bounded above by the integral from \(y\) to \(1\), even when the means approach a value below one.
The combined bound is \((1+2\epsilon)(1-y)+O_c(\mathcal K_P)\).
Its limit superior is at most \((1+c/4)(1-c)<1\), whereas the left side tends to one by the separate depth hypothesis.

### The two norm bounds at fixed separation

For v107 (10) the majorant \(w_1(x)e^{-hx}\) has compact support and uniformly bounded second derivative for \(0\le h\le4\gamma_+\).
The sum of absolute second differences on the mesh \(1/L\) is \(O(1/L)\).
Combining this with the direct \(O(L)\) bound yields \(CL(1+L\|\theta\|_{\mathbb T})^{-2}\), including frequency zero.
The negative indices of this cutoff are harmless since its support is bounded in the scaled variable.
For the squared norm, separation puts \(O_\delta(1)\) entries in each distance shell of width \(1/L\) per row.
The absolute row sums are \(O(L)\).
For \(M=\lfloor L\rfloor\) the translated coefficients on block \(r\) are \(u_j z_j^{rM}\).
The block factors \(e^{-2\gamma_- rM/L}\) sum uniformly since \(M/L\ge1/2\) eventually.
This proves the upper bound in (8) for all complex coefficients.

For \(d_{ij}=\|\theta_i-\theta_j\|_{\mathbb T}\), the squared chord is at least \(16|z_i z_j|d_{ij}^2\).
The radii are bounded below and \(1-|z_i|^2\asymp L^{-1}\).
The logarithms of the inverse squared product factors in \(|B'(z_j)|\) thus sum to at most \(C\sum_{k\ge1}(k\delta)^{-2}\) by ordering on each half circle.
This yields \(|B'(z_j)|\gg L\) without growing scaled separation.
The simple zeros give \(g(z_j)=\bar u_j\), and cancellation leaves poles only outside the closed disk.
On the unit circle \(|g|=|g/B|\).
The coefficients of \(g/B\) at \(-l-1\) are \(\sum_j\bar u_j z_j^l/B'(z_j)\).
Both boundary series converge absolutely at each fixed input.
Orthogonality and the already established upper bound give
\[
 \sum_l |g_l|^2\le C L\sum_j |u_j|^2/|B'(z_j)|^2
 \le (C'/L)\sum_j |u_j|^2 .
\]
The bilinear pairing \(\sum_l a_l g_l=\sum_j u_j g(z_j)=\sum_j|u_j|^2\) has the correct conjugation.
Cauchy–Schwarz now proves the lower bound without using it in the interpolation estimate.

### Counting all ordered quadruples

For \(\sum_j|u_j|^2=1\), the part on \(|u_j|>A/\sqrt{s}\) has at most \(s/A^2\) terms.
Cauchy–Schwarz bounds its squared supremum by \(s/A^2\), so its fourth moment is at most \(CLs/A^2\) by (8).
For the remaining indices the product of four coefficients costs at most \(A^4/s^2\) and translation gives \(e^{-4\gamma_- rM/L}\).
The same majorant now uses the sum of four depths.
For \(N=\lceil L\rceil\), two ordered pair sums in the same half-open bin are within \(1/L\), giving \(\sum_v b_v^2\le E_P\).
The correlation of the bin counts at each cyclic offset is at most this sum.
At circular offset distance \(k\ge1\) the scaled distance is at least \((k-1)L/N\), so the kernel bound sums over offsets with a uniform constant, including neighboring bins and wraparound.
The sum over the remaining indices therefore has fourth moment at most \(CLA^4 E_P/s^2\).
Combining the two parts with the factor eight and dividing by \(\mu\|a\|_2^4\gg\mu L^2=Ls\) gives
\[
 \mathcal K_P\le C\big(A^{-2}+A^4 E_P/s^3\big).
\]
The estimate is uniform over the coefficients.
First take the limit superior for fixed \(A>1\), then let \(A\to\infty\).

Conversely \(u_j=1\) gives a real member of the selected space by conjugation invariance, with \(a_0=s\).
Reflection conjugates each geometric term at negative lags and counts lag zero once.
For a quadruple with angular difference \(\Delta\) and radial product \(r\), the two series thus give
\[
 1+2\operatorname{Re}\frac{r e^{2\pi\mathrm i\Delta}}{1-r e^{2\pi\mathrm i\Delta}}
 =\frac{1-r^2}{(1-r)^2+4r\sin^2(\pi\Delta)}.
\]
They converge absolutely for each input.
The numerator is comparable to \(1/L\) and the denominator is \(O(L^{-2})\) when \(\|\Delta\|_{\mathbb T}\le1/L\).
Every term is positive.
The one-sided moment is half the two-sided moment plus \(s^4/2\), so \(cLE_P\le\mathcal K_P\mu(C_1Ls)^2\) for some \(c>0\).
This gives \(E_P/s^3\ll\mathcal K_P\), including all repeated indices, conjugate pairs and possible real roots.

### Scope of the tests and sources

Theorem 2 uses one copy of each selected point and needs no polynomial realization or limit for \(\sigma/\mu\).
For its use in Theorem 1 the separate condition is \(s^{-1}\sum_j\gamma_j\to1\).
The diagonal quadruples alone give \(E_P\ge s^2\), excluding the small-count test for bounded \(s\).
Under v107's stronger angle test, the \(s\) conjugate ordered pairs give \(s^2\) mutual comparisons, and each ordered pair has only boundedly many nonexceptional neighbors within \(1/L\) by covering with two arcs.
Including both orders gives \(E_P=O(s^2)\), sufficient there since \(s\to\infty\).
No growing separation, omitted pairs or common measure enter v108's count equivalence.
The zero-measure finite example in v107 lies outside the present hypotheses.
I read the large-count qualification as a statement about the failure of a sufficient test.
It gives no converse to the pressure implication and no example of a shrinking polynomial sequence.
The transition by itself supplies neither alternative in the original Lehmer question.

I checked local source records at the indicated statement, convention and method scopes without independently auditing the original source proofs.
Tao11 Theorem 1.7.15 applies to the nonnegative parts of bounded Borel integrands on finite products of tori, avoiding the repeated order in the display of Theorem 1.7.21.
For (6) the summable majorants above meet Theorem 1.4.49 on counting measure, where a constant bound alone would not suffice.
The GV14 comparison concerns only complex rotation through (3) on pp. 6–7 of arXiv:1309.2432v2.
No spin decay theorem enters the proof.
C147 v143 counts exact integer sums with signed weights in the fourth-moment expansion.
It supplies no estimate for the present angular tolerance.

One attribution follow-up remains for the coordinating agent.
After multiplying each column by \((1-|z_j|^2)^{1/2}\), (8) is a uniform Riesz bound for the normalized Hardy space kernels \((1-|z_j|^2)^{1/2}/(1-z_j z)\) at \(\bar z_j\).
The derivative estimate uses a uniform lower bound on the product of the pseudohyperbolic distances from each point to the others.
C917 v146 gives a related Cauchy inversion, without a locator for this uniform interpolation result.
I could not verify a primary attribution for that finite, uniform form within the allowed references.
The remaining source check is to match a precise interpolation or normalized kernel statement with constants independent of the number of points.
The candidate proves (8) directly, so no external interpolation theorem is needed as a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v108 Theorem 1](../../claims/Yin_C_G0933_v108.md#statement) | Statement and opening scope, natural logarithms, selected occurrences, (1), (2) and finite lower rate. |
| [Finding](#finding) | [C933 v108 Theorem 2](../../claims/Yin_C_G0933_v108.md#energy) | Theorem 2, distinct selected points, fixed depth and spacing bounds, all quadruples, both directions of (3) and scope. |
| [Finding](#finding) | [C933 v108 Concentration](../../claims/Yin_C_G0933_v108.md#fourth) | Both uniform concentration implications, with fixed threshold before passage to zero. |
| [Finding](#finding) | [C933 v108 Finite fields](../../claims/Yin_C_G0933_v108.md#fields) | Gradient and covariance, maximal iteration, interval comparison, tangent inequality and (4) for all nonnegative perturbations. |
| [Finding](#finding) | [C933 v108 Past limits](../../claims/Yin_C_G0933_v108.md#limit) | Both interval extensions, common subsequence for (5), pressure reduction and the positive lower bound. |
| [Finding](#finding) | [C933 v108 Translation](../../claims/Yin_C_G0933_v108.md#change) | Recurrence translation at unequal fields, (6), both infinite tails, Gram substitution and uniform remainder in (7). |
| [Finding](#finding) | [C933 v108 Determinant](../../claims/Yin_C_G0933_v108.md#cost) | Absolute convergence, increment bounds, spectrum, determinant, trace and strict contradiction. |
| [Finding](#finding) | [C933 v108 Norms](../../claims/Yin_C_G0933_v108.md#norm) | Both sides of (8), translated blocks, fixed scaled separation, product derivatives, interpolation and duality. |
| [Finding](#finding) | [C933 v108 Upper estimate](../../claims/Yin_C_G0933_v108.md#upper) | Large and small coefficients, cyclic bin comparison, (9), uniformity and normalization to (1). |
| [Finding](#finding) | [C933 v108 Lower estimate](../../claims/Yin_C_G0933_v108.md#lower) | Reality, reflected series, positive kernel, lag zero, tolerance and the reverse count estimate. |
| [Finding](#finding) | [C933 v108 Scope](../../claims/Yin_C_G0933_v108.md#scope) | Method comparisons, sufficiency, independent depth requirement and absence of an arithmetic conclusion. |
| [Finding](#finding) | [C933 v107 Setup](../../claims/Yin_C_G0933_v107.md#statement) | Initial columns, Haar probability, original character, integral normalization and order of limits. |
| [Finding](#finding) | [C933 v107 Distribution](../../claims/Yin_C_G0933_v107.md#distribution) | Selected multiset, real space, set supremum, (1) alone versus (2), and pressure formulation. |
| [Finding](#finding) | [C933 v107 Means](../../claims/Yin_C_G0933_v107.md#profile) | Unequal-field covariance sign, translation of intervals, uniform endpoint estimate and its application. |
| [Finding](#finding) | [C933 v107 Gram matrix](../../claims/Yin_C_G0933_v107.md#gram) | Real coordinates, tail inverse order, evaluation bound and determinant argument (5) with the new weights. |
| [Finding](#finding) | [C933 v107 Shift](../../claims/Yin_C_G0933_v107.md#shift) | Real reversal, constant coefficient and displacement sign, Gram identities and the field-change term in (7) for comparison. |
| [Finding](#finding) | [C933 v107 Summation](../../claims/Yin_C_G0933_v107.md#sum) | First increment and decreasing integral comparison, rechecked for the adjusted weights. |
| [Finding](#finding) | [C933 v107 Angle test](../../claims/Yin_C_G0933_v107.md#test) | Cutoff and second differences in (10), block translation and comparison with the stronger angle assumptions. |
| [Finding](#finding) | [C933 v107 Finite comparison](../../claims/Yin_C_G0933_v107.md#comparison) | Zero total measure and finite window only, outside the two theorems. |
| [Finding](#finding) | [C933 v90 Setup](../../claims/Yin_C_G0933_v90.md#statement) | Normalized rate and distinction between unrestricted elementary facts and the bounded-count transition. |
| [Finding](#finding) | [C933 v90 Pressure bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson normalization, subadditivity, ellipsoid, limiting rate, chord and finite lower bound. |
| [Finding](#finding) | [C933 v85 Past](../../claims/Yin_C_G0933_v85.md#past) | Independence and reciprocal shift on a restricted multiset at zero additional weight. |
| [Finding](#finding) | [C933 v85 Torus](../../claims/Yin_C_G0933_v85.md#torus) | Monic recurrence and the initial coordinates producing the translations. |
| [Finding](#finding) | [C933 v66 Taylor map](../../claims/Yin_C_G0933_v66.md#taylor) | Jet isomorphism and determinant upper bound (13) with multiplicities. |
| [Finding](#finding) | [C282 v1 Poisson identity](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Fourier square (6) at mean \(b/2\), checked on the general lattice here. |
| [Finding](#finding) | [C917 v192 Squares](../../claims/Yin_C_G0917_v192.md#rayleigh) | Two-copy square expansion in (6) only. |
| [Finding](#finding) | [C917 v192 Duplication](../../claims/Yin_C_G0917_v192.md#duplication) | Surjective sum and difference substitution and the trigonometric signs in (8)–(9). |
| [Finding](#finding) | [C917 v146 Inverse](../../claims/Yin_C_G0917_v146.md#inverse) | Common denominator interpolation and Cauchy inversion comparison only. |
| [Finding](#finding) | [C147 v143 Statement](../../claims/Yin_C_G0147_v143.md#statement) | Ordered exact integer sums for signed binomial exponents as a comparison. |
| [Finding](#finding) | [C147 v143 Fourth moments](../../claims/Yin_C_G0147_v143.md#energy) | Exact equal-sum fourth moment with signed weights, for comparison with the positive radial kernel. |
| [Finding](#finding) | [G0001 Original question](../../tasks/Yin_T_G0001_v1.md#contract) | Original unrestricted objective and total logarithmic normalization only. |
| [Finding](#finding) | [GV14 Edition](../literature/GV14/readme.md#edition) | Author manuscript arXiv:1309.2432v2 and page correspondence. |
| [Finding](#finding) | [GV14 Rotation](../literature/GV14/readme.md#rotation) | Section 2.1.1 through (3), pp. 6–7, imaginary shift and changed fields as method attribution. |
| [Finding](#finding) | [Tao11 U001 product integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, for products of torus probabilities. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary Theorem 1.4.49, p. 111, integrable domination over all lags. Remark 1.4.50 alone concerns finite measure. |
| [Finding](#finding) | [DGB16 U001 trajectories](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published Lemma 2.2 comparison for subadditivity and the infimum, proved directly for these rates. |
| [Finding](#finding) | [Smy08 U001 total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, p. 322, total logarithm with multiplicities. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, probability Haar measure and one-variable normalization. |
| [Finding](#finding) | [Den09 U001 characters](../literature/Den09/Yin_U001.md#group-fourier-convention) | Preprint v1, §2, abelian character convention and invariance under inversion. |
| [Finding](#finding) | [Den09 U001 height correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the identification with normalized height. |
| [Finding](#finding) | [Nay18 Edition](../literature/Nay18/readme.md#edition) | Theorem 1.1, arXiv:1704.05421v2, diagonal case for the row Gram determinant in v66. |
| [Finding](#finding) | [C933 v107 Decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Appended selection for the unchanged mathematical inputs and R2122. |
| [Finding](#finding) | [C933 v90 Decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary bounds distinguished from the bounded-count result and R2039. |
| [Finding](#finding) | [C933 v85 Decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selected past and recurrence passages and R2032. |
| [Finding](#finding) | [C933 v66 Decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Taylor bound and R2008. |
| [Finding](#finding) | [C282 v1 Decision](../../claims/Yin_C_G0282_v1.md#decision-complete-retained-proof-adoption) | Poisson normalization and the selected self-review. |
| [Finding](#finding) | [C917 v192 Decision](../../claims/Yin_C_G0917_v192.md#decision-two-copy-transfer) | Selected square and duplication passages and R1893. |
| [Finding](#finding) | [C917 v146 Decision](../../claims/Yin_C_G0917_v146.md#decision-integral-hankel-pair) | Inverse formula and attribution scope for the comparison. |
| [Finding](#finding) | [C147 v143 Decision](../../claims/Yin_C_G0147_v143.md#decision-additive-energy) | Exact-energy statement and fourth-moment argument for comparison. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Same v107 digest, relevant interface reasoning and bindings on pressure, fields, past, shift, summation and tests. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 rate, fixed-input volume bound, chord and finite-length scope. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | v85 repeated modes, restricted past and translation by a recurrence solution. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | v66 Taylor row bound with multiplicities and fixed determinant factor. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | C282 self-review of the Poisson Fourier normalization only. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | C917 v192 square factors and product Haar calculation. |
| [Finding](#finding) | [R1744](Yin_R_G1744_v1.md#finding) | C917 v146 Cauchy inversion and attribution scope only. |
| [Finding](#finding) | [R1397](Yin_R_G1397_v1.md#finding) | C147 v143 signed fourth moment and exact equal sums only. |
