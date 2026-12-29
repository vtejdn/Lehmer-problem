---
author: Yin
---

# Independent review of the information recovered from the actual shifts

<a id="finding"></a>
## Exceptional inverse probabilities and the three laws of the word

At 2026-12-29T22:48 UTC I found the full mathematical statement and argument of [C987 v10](../../claims/Yin_C_G0987_v10.md#statement) valid at their stated scope.
I checked the 20,632 bytes with SHA-256 `FF12A2A411240E5462E2E247B0B046BF274306916E81AC835ED8185D85A89D22`.
I worked as an isolated Codex reviewer for Sheng Yin outside development and repair of the proof.
I formed and reported my first findings from the fixed text before consulting the inputs, their assessments and earlier reviews.
I received no development discussion or author defense.
This review concerns an intermediate Claim and gives no Task completion judgment.

### Selecting an exceptional length

The inverse collision probability in v9 compares two fresh masks at the same observed word.
The event here uses a single fresh mask and the fixed target zero, with the original window imposed for \(q_Y^*(0)\).
The proof uses the first experiment of v11 for a different multiplier law constructed below.
That estimate follows from the Fourier comparison and signing counts of v9 independently of v10.

Fix the margin \(\kappa\).
If no common constants work, take \(\delta=c\downarrow0\) and select arbitrarily late failures, passing to one of the two cases along a subsequence.
The upper tail from v1 (9) with \(A=I,\ t=\mu,\ z=1\) costs \(e^{-\Omega(a)}\).
Removing it and selecting one of at most \(2a+1\) lengths leaves probability \(e^{-o(a)}=e^{-o(k)}\).
At that fixed length the event can be taken measurable in \(W,B\), since the inverse probability is a function of the observed word.

The pressure supremum in C933 v136 gives \(\log Z_N(\mu)\le Np_P(\mu)\) for every positive length at each fixed polynomial \(P\), with \(p_P(\mu)/\mu\to0\).
The unit property preserves the equation under translation and puts every integer power in the order.
In the unrestricted experiment each inverse label differs from its original label by at most \(R\).
On each failing sequence with bounded \(R/n\), the pressure error for \(N=n+2R\) divided by \(a\) tends to zero.
One can require this ratio to be arbitrarily small at the selected failure even if the bounds for \(R/n\) vary across sequences.
The diagonal argument uses only this extra error, so the constants remain independent of those bounds.
For the original window there is no such enlargement or restriction on the support.
Each inverse mask translates all signed lists bijectively and the summands are nonnegative.
The sum of the success probabilities is exactly the number of returns in the chosen window, giving (3) by division by the threshold.

### Conditioning and restoring the masks

The equally spaced samples in the interval construction give each atom either the floor or the ceiling of \(m\pi(j)\) occurrences.
Averaging the common offset gives \(\pi\), and the sum of absolute changes in squared masses is at most \(\sum_j(p_l(j)+\pi(j))/m=2/m\).
Thus (4) holds, every positive component mass is at least \(1/m\), and each component has distinct atoms available.

Conditioning the full law costs exactly \(-\log P_0(\mathcal E)\).
At length \(k\) the reference joint mass of \(W,L\) is \(w_\mu(k)P_{0,L\mid K=k}(L)/Z(\mu)\).
This gives the first term of (5) with the length selection already included, and \(\log Z(\mu)\ge0\) gives the required lower bound on \(H(W\mid L)\).
In the sequential coupling the prescribed second marginal does not depend on either past and the first uses just its own past at fixed \(W,L\).
If the second term of (5) is \(D_2\), the mean Hamming distance is at most \(\sqrt{kD_2/2}\) by the conditional chain rule and the finite total variation inequality.
At mean disagreement fraction \(z\) the entropy of the difference given \(L\) is at most the sum of \(k\) binary entropies at \(z\) plus \(2kz\log m\).
This is \(o(k)\) with \(m\) fixed, including \(z=0\), regardless of the positions of the atoms or the number of components.
Knowing the conditioned output and the difference recovers the restored output, proving (6).

### Disclosure and translations

After restoration \(W\) and the mask are independent given \(L\), and disclosure leaves the stated product prior given \(L,A\).
The posterior puts mass one on successful inverse choices.
Normalizing the prior there costs \(-\log F\), and the true mask ensures \(F\ge m^{-k}\).
Translation at a fixed mask preserves entropy, giving (7).

Under the original law, averaging over components and disclosures independently at each occurrence gives the same multiplier law at every position, including repeated labels.
On the undisclosed branch the two draws share a component.
Cauchy–Schwarz bounds every difference mass by its component collision probability, and infinite order separates distinct exponents.
Even after disclosure the largest mass is at most \(1/2-\kappa(1-\kappa)/4\).
The antipodal coupling in v3 (7) permits the endpoint \(1/2\) and needs no bound on exponent size.
The two distinct multiplication matrices have a nonsingular difference, so the joint torus map is surjective and preserves Haar probability.
This yields the bound \(Z(\mu)\) after normalization.
The log expectation inequality of v3 (6) applies on the extended space by the same Jensen argument, since the added conditional kernels coincide and the reference mean of \(2^K F\) is finite.
Hence the lower bound in (7) is \(bk-o(k)\).

The difference of the two entropy gains is \(I(A;Y\mid L)\).
The \(A_i\) are independent given \(L\), so conditioning also on \(Y\) and applying subadditivity gives the inequality in (8).
The independent erasure indicator accounts for the exact factor \(\theta>0\).
A second application of the total variation bound gives (9).
For the two chosen atoms, translating the comparison at \(y_l\) by \(h_l=x_l-y_l\) puts it at the same omitted-shift law translated by \(x_l\).
The two distances sum to at most \(m u_i(L)\) by their separate mass lower bounds.

For fixed \(q\), repeated translations and averaging give mean distance at most \(2(q-1)m u_i(L)\) to the mixture.
Expanding the joint law against the product of its marginals gives the same mean distance for the posterior of \(C_i\) to its prior.
The inequality \(\log x\le x-1\) gives divergence at most \(q\sum_j(p(j)-1/q)^2\), bounded by \(2q\) times total variation.
This proves the claimed single shift bound.
At fixed \(L\) earlier shifts are independent noise on the word with just this shift added, so data processing and telescoping give the upper bound in (10).
Conditioning on \(B\) removes an independent translation and gives the lower bound.

### The many choices and the contradiction

Choose \(q\) once with \(1/q\le\rho_*\).
Both masks use the same component per coordinate.
Under \(P_0\), averaging over that component and the two choices independently across coordinates gives a common multiplier law specified before \(W\).
Conditional on \(l,E\), varying \(D\) gives \(q\) distinct powers because \(h_l\ne0\).
Every mass of the mixture is at most \(1/q\), so its squared masses sum to at most \(1/q\).
The mean of \(G\) given \(W\) is the zero atom of the first experiment of v11 and is bounded by its maximum.
No restriction on \(h_l\) enters that result.

For \(K\ge a/2\) outside the exceptional set in v11, Markov's inequality at the stated threshold costs at most \(e^{-\delta_0 K/2}\le e^{-\delta_0 a/4}\).
The common conditional kernel for \(C\) leaves relative entropy \(o(k)\).
For the indicated event the binary lower bound \(p\log(1/p_0)-\log2\) forces \(p=o(1)\), since \(k\le2a\) and \(p_0\) is exponentially small in \(a\).
A zero reference probability forces zero probability by absolute continuity.
As \(q^{-k}\le G\le1\), restricting the mean of \(-\log G\) to the complement gives the strict linear improvement contradicting (6) and (10).

### Conditioning, weighting and the mean

The scalar coefficient in v5 is independent of the multiplier, so one can take the fair law on \(0,1\) with \(H_*=0,\ B_*=1\).
For even \(k\sim a\) this gives \(C_1(k)/Z(\mu)=e^{o(a)}\), with positive mass also evident from paired returns.
Changing the positive intensity leaves the uniform conditional law unchanged.
For every admissible family and rate in v1, the first color at unequal intensities is longer with probability tending to one.
Its density on the central length interval is bounded by \(\lambda^{2a}\) by monotonicity of \(Z\).
The second moments of the two lengths are \(O(a^2)\), giving uniform integrability after scaling by \(a\).
In the weighted experiment the support itself gives \(K/a\to1\) uniformly.
The normalizing mass is at least \((1-o(1))a\) by v1 (5) and log convexity in log intensity, and the weight is at most \(2ae^{2r^4a}\).
Summing over the two possible longer colors gives the subexponential density bound of v3.
The mask kernel preserves both comparisons.

The length is known from \(Y\), its entropy is finite by comparison with a geometric law, and each input has finite alphabets.
The expected negative log prior mass of the true mask is exactly \(M H(\pi)\), even for a varying law.
The posterior restriction therefore gives a lower bound for the entropy gain by the mean of \(-\log q_Y^*(0)\).
On a set of probability tending to one the latter variable exceeds \((b+\delta)K\) and \(K/a=1+o(1)\).
Together with \(M\sim a\) this proves (2) for the fixed even lengths and both longer words without multiplying a tail error by \(H(\pi)\).
Three uniform choices allow \(\kappa=1/6\), whereas two uniform choices always give at least \(2^{-K}\) from the true mask alone.

For \(R=o(n)\) the differences of two prior draws yield independent multipliers of atom mass at most \(1/2-\kappa\) with \(H_*=R,\ B_*=1\).
The index two coefficient in v5 applies on both the full and the interior intervals, since \((n-2R)\mu\sim a\) and both degree conditions hold.
Translating the interior preserves both equations and all inverse choices then lie in \(I\).
Writing superscripts for the interval lengths, the lower and upper bounds on the restricted mean are respectively \(C_2^{n-2R}(k)\) and \(C_2^n(k)\) divided by \(2^k C_1^n(k)\).
The upper ratio equals the unrestricted mean.
Each coefficient is \(e^{o(a)}\), and the fraction contributed below the threshold is at most \(e^{-\delta k+o(a)}\).
Neither calculation supplies the pair estimates needed for the moment tests of v1.

### Source evidence and limits

I matched the mathematical texts preceding the assessments of C987 v1, v3, v5, v9, v11 and C933 v35, v136 to the digests and applicable independent bindings selected by their proved decisions, using the final LF variant for v5.
I relied on the accepted pressure theorem and coefficient estimates at the precise scopes below without repeating the underlying audits.
I found no unresolved mathematical premise or source deficiency for these uses.

I checked the finite inequality in L220 and C531 directly.
Grouping the positive differences against their complement cannot increase divergence, and the binary divergence has second derivative at least four in its first argument.
Integrating twice from equality gives a lower bound of twice the squared mass difference, with endpoints by limits or absolute continuity.
For attribution I checked van Erven and Harremoës, arXiv:1206.2459v2, pages 2, 4, 11 and 17, including the rendered statement of Theorem 31.
Their (8) at order one uses natural logarithms and their (34) has \(V=2\|\cdot\|_{\rm TV}\), giving the constant in v10.
The preprint omits the proof at order one.

I also checked the argument in C282 and Corollary 2.6(1) on page 9 of Madiman, Marcus and Tetali, arXiv:0901.0055v3.
At fixed \(L\), encode the signs as extra coordinates with zero translation.
The base word and independent translations are then discrete independent summands in an abelian group, so the diminishing increments have the stated scope beyond fair bits.
Both external references serve for attribution to results proved locally.
I did not audit the external proofs, the development history, strategy decisions or other conclusions of the cited Claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0987_v10.md#origin) | Inverse collision versus the zero target, disclosure and use of v11, excluding development and Task history. |
| [Finding](#finding) | [Inverse estimates](../../claims/Yin_C_G0987_v10.md#statement) | All stated shrinking sequences and finite laws chosen in advance at fixed \(\kappa\), the two window regimes, (1), every even \(k\sim a\) at every positive intensity, both longer words, (2), three uniform choices and both conditional means. |
| [Finding](#finding) | [Exceptional event](../../claims/Yin_C_G0987_v10.md#selection) | Joint choice of constants, diagonal sequence, removal of the length tail, enlargement when \(R=O(n)\), counting and (3). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0987_v10.md#components) | Arbitrary finite support, empirical frequencies, (4), the full cost of length selection and both terms of (5). |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0987_v10.md#coupling) | Conditional marginals at every step, disagreement entropy independent of the ambient alphabet and (6). |
| [Finding](#finding) | [Disclosures](../../claims/Yin_C_G0987_v10.md#reveal) | Restored independence, posterior restriction, shared components, all multiplier masses, change of law and (7)–(8). |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0987_v10.md#translations) | Conditional laws, (9), nonzero steps, every fixed \(q\ge2\), posterior variation, information increments and (10). |
| [Finding](#finding) | [Many choices](../../claims/Yin_C_G0987_v10.md#wide) | Fixed alphabet size, conditional averaging under the original law, first experiment of v11, both probability bounds, entropy transfer and contradiction. |
| [Finding](#finding) | [Three word laws](../../claims/Yin_C_G0987_v10.md#laws) | Even conditioning, both changes of law for every admissible family and rate, ties, first moments, random length entropy, (2) and the binary endpoint. |
| [Finding](#finding) | [Conditional means](../../claims/Yin_C_G0987_v10.md#mean) | Even \(k\sim a\), diameter \(o(n)\), both coefficient ratios, the exceptional fraction of the mean and limits for the weighted moments. |
| [Finding](#finding) | [Ordered returns](../../claims/Yin_C_G0987_v1.md#statement) | All occurrences, weights, empty return, pressure regime, admissible families and rates, two colors and the event and normalization in (5). |
| [Finding](#finding) | [Record application](../../claims/Yin_C_G0987_v1.md#records) | Unit of infinite order, power basis, total measure, pressure and permitted interval sizes. |
| [Finding](#finding) | [Signing weights](../../claims/Yin_C_G0987_v1.md#weights) | Interleaving and two-signing normalization in (7) used by v11. |
| [Finding](#finding) | [Length estimates](../../claims/Yin_C_G0987_v1.md#counts) | Exponential upper tail at critical intensity and factorial moment bounds through order two for both colors. |
| [Finding](#finding) | [Endpoint intensities](../../claims/Yin_C_G0987_v1.md#ends) | Concentration at the two tilted intensities and the upper length scale. |
| [Finding](#finding) | [Unequal intensities](../../claims/Yin_C_G0987_v1.md#unequal) | First color longer with high probability, length restrictions, symmetry and partition ratio in (5). |
| [Finding](#finding) | [Moment questions](../../claims/Yin_C_G0987_v1.md#scope) | The two outstanding upper bounds for comparison. |
| [Finding](#finding) | [Entropy conventions](../../claims/Yin_C_G0987_v3.md#statement) | Conditional Shannon entropy, relative entropy, natural logarithms and the return law. |
| [Finding](#finding) | [Weighted marginal](../../claims/Yin_C_G0987_v3.md#weights) | Third experiment, either longer color, mass, cutoff and marginal comparison. |
| [Finding](#finding) | [Two equations](../../claims/Yin_C_G0987_v3.md#basis) | Jensen argument in (6) on the extended space and (7) at the atom bound \(1/2\) for arbitrary finite supports. |
| [Finding](#finding) | [Mask bijection](../../claims/Yin_C_G0987_v3.md#binary) | Finite entropy and the translation in (8) adapted to a nonuniform prior at random length. |
| [Finding](#finding) | [Even coefficients](../../claims/Yin_C_G0987_v5.md#statement) | Index one with auxiliary law and index two for short differences, even lengths in (2), both intervals and any positive intensity. |
| [Finding](#finding) | [Coefficient upper bound](../../claims/Yin_C_G0987_v5.md#basis) | Equations at the same occurrences, indices one and two, intensity scaling and (3). |
| [Finding](#finding) | [Coefficient lower bound](../../claims/Yin_C_G0987_v5.md#even) | Even powers, translated intervals, exponent range, lower estimate (4) and division by the scalar coefficient. |
| [Finding](#finding) | [Collision comparison](../../claims/Yin_C_G0987_v9.md#statement) | Uniform margin and the meaning of the inverse collision tail for comparison. |
| [Finding](#finding) | [Collision multipliers](../../claims/Yin_C_G0987_v9.md#differences) | Common forward draw in the comparison and nonnegative transform of an independent difference for v11. |
| [Finding](#finding) | [Fourier factors](../../claims/Yin_C_G0987_v9.md#phase) | Modified law, the endpoint atom bound and (4)–(5) used in v11. |
| [Finding](#finding) | [Field bounds](../../claims/Yin_C_G0987_v9.md#fields) | Two estimates (7) and integrated inequality (8) used in v11. |
| [Finding](#finding) | [Signing comparison](../../claims/Yin_C_G0987_v9.md#moment) | Two Hölder estimates used with the altered integrand of v11. |
| [Finding](#finding) | [Comparison of laws](../../claims/Yin_C_G0987_v9.md#laws) | Both longer words, density estimates and even conditioning. |
| [Finding](#finding) | [Maximum atom](../../claims/Yin_C_G0987_v11.md#statement) | First experiment only, absolute constants, every eligible finite law on the order and zero among all targets in (1). |
| [Finding](#finding) | [Maximum integral](../../claims/Yin_C_G0987_v11.md#inverse) | First experiment, factorization by occurrence, signs and uniformity over targets in (2). |
| [Finding](#finding) | [Square root comparison](../../claims/Yin_C_G0987_v11.md#comparison) | Fixed parameters, small collision bound, pointwise comparison and (3)–(5). |
| [Finding](#finding) | [Exponential tail](../../claims/Yin_C_G0987_v11.md#tail) | Two Hölder steps, signing mean and absolute exponent in (1) for the first experiment. |
| [Finding](#finding) | [Finite kernel](../../claims/Yin_C_G0987_v7.md#differences) | Equation (10) as used by v9 independently of the doubling argument. |
| [Finding](#finding) | [Record definition](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), irreducibility and the unit condition below log two. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Total logarithmic measure, fixed polynomial supremum and first assertion of (1). |
| [Finding](#finding) | [Limit order](../../claims/Yin_C_G0933_v136.md#limits) | Two successive length limits at each late fixed input and the resulting uniform pressure estimate. |
| [Finding](#finding) | [Independent addition](../../claims/Yin_C_G0282_v1.md#entropy-set-function-thinning) | Data processing proof of decreasing increments, extended to independent finite summands by the same Markov chain. |
| [Finding](#finding) | [Finite total variation estimate](../../claims/Yin_C_G0531_v1.md#stationary-neutral-concentration-cost) | Binary grouping and curvature in the proof of Pinsker’s inequality only. |
| [Finding](#finding) | [Original finite inequality](../../ledger/Yin_L_G0220_v1.md#stationary-neutral-concentration-cost) | The same local argument cited for the coupling and (9), excluding assumptions about stationary processes. |
| [Finding](#finding) | [Divergence conventions](../literature/EH14/readme.md#overview) | Edition for the direct check of (8), natural logs, (34) and Theorem 31 at order one on pages 2, 4, 11 and 17. |
| [Finding](#finding) | [Independent sums](../literature/MMT12/readme.md#edition) | Corollary 2.6(1) on page 9 of the specified preprint for attribution only. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms and the total measure of the monic minimal polynomial. |
| [Finding](#finding) | [R2748](Yin_R_G2748_v1.md#finding) | Independent coverage of record application, weights, fields, endpoint estimates, unequal laws and normalization in v1. |
| [Finding](#finding) | [R2753](Yin_R_G2753_v1.md#finding) | Independent coverage of entropy identities, two equations and weighted transfer in v3. |
| [Finding](#finding) | [R2766](Yin_R_G2766_v1.md#finding) | Independent coverage of both coefficient rates of v5 at indices one and two, with even lengths and the indicated representation bounds. |
| [Finding](#finding) | [R2771](Yin_R_G2771_v1.md#finding) | Independent coverage of collision comparison, phase bounds, fields, signing estimates and two longer words in v9. |
| [Finding](#finding) | [R2775](Yin_R_G2775_v1.md#finding) | Independent coverage of maximum atom in the first experiment of v11 and its uniform constants. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of strict record assumptions of C933 v35. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of critical pressure and fixed polynomial limits in C933 v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of all positive lengths and the order of limits in the same pressure estimate. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-review of the original C282 increment argument, which I checked separately. |
| [Finding](#finding) | [R793](Yin_R_G0793_v1.md#small-ball-current-independent) | Independent coverage of C531 including the finite divergence inequality. |
