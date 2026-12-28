---
author: Yin
---

# Fine exclusions, posterior couplings and the dimension of limiting displacements in C933 v202

## Finding

At 2026-12-28T11:48 UTC I found no mathematical gap in [C933 v202](../../claims/Yin_C_G0933_v202.md#statement), including (1)–(10) and the conclusions following (10).
The convergence in (1) is uniform in nonnegative intensity for each fixed polynomial.
The later restrictions concern weak limits at fixed first width and intensity and give no uniform lower bound for posterior error along a shrinking sequence.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the argument.
I received the assigned candidate, digest, scope and startup facts and checked all 420 lines before assessment, 28,149 bytes with SHA-256 `C1299386B27D03D36CB59368A8AA52BCF292571371AC62034A7B1C59D04FBB33`.
I formed and reported my first findings from the candidate and mathematical passages of its inputs before consulting their selected decisions, prior findings and source evidence.
I used no development dialogue, draft, strategy or author defense.
This review makes no Claim or Task decision.

### Pressure at a fixed polynomial

For \(b\le1/2\) the extra forbidden length is \(b\rho_b(z)\), including at the antipode.
The autocorrelation of the allowed density minus one is therefore \(bK_b/(1-b)\).
Its nonconstant Fourier coefficients are squared moduli, decay quadratically and give the weights in v199 after rescaling and pairing.
Pullback by integral columns, multiplication and the exponential series at \(t\ge0\) preserve absolute summability and nonnegativity of the coefficients.
The constant term of a product dominates the product of the constant terms.
Since \(T\) is unimodular, this proves superadditivity of the logarithms even across shifted blocks.
The integrals are at least one by Jensen and at most \(e^{nt}\), so their normalized logarithms converge to the stated supremum.

I checked the determinant bound directly because the mask theorem in v66 imposes a small-measure condition.
The Taylor evaluations up to order \(m_\beta-1\) at each distinct root give an invertible map by divisibility.
On the first \(n\) remainder columns, the squared row norm at order \(h\) is at most \(n^{2h+1}\max(1,|\beta|)^{2n}\).
The product bounds the Gram determinant up to a fixed factor and gives exactly the exponential \(e^{2n\mu}\) with multiplicities, for every \(\mu>0\).
The ellipsoid lies in the cube of radius \(u<1/2\) and on it every summand is at least \(1-u/(b(1-b))\).
Taking the length limit before decreasing \(u\) gives \(p_b(t)\ge t-\mu\).
The chord to \(\mu\) and the upper slope bound one give the claimed uniform comparison, including zero and the threshold.

Fix \(q\) from \(P\) as in the proof.
Distinct eigenvalues of \(B\) remain distinct under every positive power, and local inversion of that power uses the nonzero derivative at each eigenvalue.
The simultaneous polynomial identity therefore retains all Jordan orders.
Since \(B\) is invertible on \(W_r\), a progression from any column spans \(W_r\).
If a proper subspace \(E\) containing a column had the same dimension as \(E\cap B^{-k}E\) for any \(k>0\), it would be invariant under \(B^k\).
Each positive difference thus contributes at most \(a_{h-1}(m)\) to the pair count.
Starting at \(a_0=0\) gives \(a_h=o(m)\) and a common length over the finitely many residues.

The spectral projection onto each generalized eigenspace preserves the complexified invariant subspaces and commutes with \(A\).
All residues together span the ambient space, so the projected union supplies a basis.
Each labelled basis vector is counted in exactly \(|R|\) cyclic translates, whose spans all have equal dimension.
This dimension is the algebraic multiplicity on the restricted space.
Weighting by the nonnegative expansion rates gives (2) even for coincident powers of distinct roots.

### Covering and the order of limits

For a fixed residue with excess visits the disjoint length-\(m\) partition yields a spanning subset in one piece.
The denominator depends only on finitely many rational systems at fixed \(P,\delta\).
The inverse powers used to transport its constraints to time zero have integral coefficients of at most exponential growth by the characteristic relation.
In particular the resulting list in (3) is independent of the selected starting times.
There are finitely many possible rounded right sides on the unit cube.
Solving the independent row equations and bounding the first \(N\) operator norms gives (4) after increasing the exponential constant.

The quotient of \(B^{\mathsf T}\) by the annihilator is dual to \(B|_{W_R}\), so the remaining real expansion sum is \(q(\mu-\sigma_R)\).
Counting the mesh in real coordinates, twice for a conjugate pair, gives (5) with only a polynomial loss for Jordan blocks.
The intermediate powers below \(q\) cost a constant.
This includes the empty list and the zero-dimensional annihilator.
For points with one block description at every start, the diameter bound eliminates all integer discrepancies between successive centered differences.
In real coordinates the last expanding projection restricts the initial expanding volume by \(e^{-(n-1)\mu}\), and the complementary initial projection is bounded.
Thus the volume constant is paid once for the concatenation.
The strip count costs at most \(\mu N(|R|/q+\delta)\) in the exponent per block, leaving at most \(\mu N\delta\) after (2) and the volume factor.
The number of residue sets is fixed.
Taking \(l\to\infty\) at fixed \(N,b\) proves (6).
For each \(\delta\) the multiple \(N\) can be taken arbitrarily large before choosing the upper bound on \(b\), proving (1).

The exact second moment in v199 has log at most \(ntp_b(\mu)/\mu\) for \(0\le t\le\mu\) by convexity.
Thus the lower information bound uses \(\eta_b\), including the extension by thinning, and the clearance and count upper bounds are unchanged.
The normalized gains \(G\) from a fresh mark still lie between \(D\) and \((1+D)/2\).
Averaging over sites loses at most \(2L/n\) for fixed centered radius \(L\), so the slopes to and from \(\mu\) give the two error estimates without differentiating a limit.
For \(t=c\mu\) with \(c>1\), the deletion factor is at most \(2/\sqrt{\eta_b}\) against an error of order \(\eta_b\).
The ordered second experiment costs \(2\exp(kt+(m'+1)s)\) including deletion at zero, against \(\eta_b\mu/s=\sqrt{\eta_b}\).
This exponential stays bounded under the stated omission rates for bounded \(\mu\).
An independent third draw bounds the cost of any posterior coupling by twice the independent error.
The window limit is taken separately for each choice of parameters.
For varying \(P\) one may make the error in (6) divided by \(\mu\) arbitrarily small at each input and then choose \(b\) tending to zero within (4).
The comparison for arbitrary \(b\to0\) when \(\mu\to0\) uses the separate v136 estimate via the harmonic average in v199.

### Coupling and entropy

For any finite family the translated joint law is a product of Haar measure and independent residual Poisson laws.
The event of avoiding the additional intervals has probability \(e^{-a(w)}>0\).
Multiplying the two conditional densities against \(Q_0\) leaves precisely the exponential of the intersection cost, giving the second moment in (7).
Changing variables to \(x+w,-w\) translates each common allowed set to that for the reversed difference.
Reflection preserves all intersection lengths and gives the same second moment for \(g\), including for singular proposal laws.

The two marginal densities are positive almost surely under \(\Gamma\) at their respective arguments.
The weight \(1/(f+g)\) is bounded by each reciprocal there, giving both marginal dominations.
The deficits have a common data projection and admit conditional distributions since the torus and finite point configurations are standard Borel spaces.
Completing their product over that projection gives the correct posterior marginals.
Cauchy–Schwarz uses \(0\le R\le1\) and \(\mathbb E_\Gamma(f+g)=2M\), and the independent third draw supplies the remaining factor two in (8).

For finite \(H\), the entropy inequality bounds the truncated expectations of the total count under the residual marginal by its divergence from \(Q_0\) plus the log exponential moment of the count under \(Q_0\).
Both test functions are therefore integrable.
Their exponentials have expectation one under the respective reference laws, and the count terms cancel upon adding the entropy inequalities.
The remaining integrand increases up to the stated optimizer, with limit one for \(p=1\).
Integrating \(p^2\) gives the mean intersection by taking two independent displacements, proving (9).
For a posterior coupling the first state and data have their actual law, so the residual marginal is \(Q_0\).

For retention the weight \(1/(1+f+g)\) also ensures domination by \(\Gamma\) itself and gives the stated denominator \(1+2M\).
For any admissible retained part of mass \(a>0\), normalization bounds both original density ratios by \(1/a\).
Splitting off the displacement marginal subtracts its nonnegative divergence and gives \(H\le2\log(1/a)\).
This argument needs no uniform second moment.

### Weak limits and projected dimension

Jensen or (9) bounds the mean intersection cost uniformly on the selected subsequence.
Discarding extra observations and restoring a bounded number of missing first sites increases the bound by at most \(t\) per omission.
The overlap lengths are continuous by continuity of interval translation in measure.
Weak convergence of product laws on each fixed subwindow and then monotone convergence give the summed squared coverage bound, since \(t/b\) is fixed and positive.
Each of the two test arcs stays in the allowed set even at \(b=1/2\), and their integrals can be bounded separately if the arcs overlap.
The far tail contributes at most \((1-b)\int_S p^2/b\) to the integral of its squared probability by Cauchy–Schwarz.
Squaring the three-term bound and integrating gives (10) by the tail formula and \(\min(r,s)\ge rs\).

The centered lifts satisfy \(|u_j|\le r_j\), so the sequence of their first absolute moments lies in \(\ell^2\).
A nonzero integer recurrence residual has modulus at least one.
Separating a finite core from arbitrarily small square-summable tails gives the stated \(o(\sqrt n)\) expected count.
Markov's inequality gives a subsequence with summable probabilities of exceeding \(\sqrt n\) nonzero entries, hence eventual membership in the sparse word covers almost surely.
Equal residual words cancel on both halves of the recurrence, so the bounded endpoint differences contract exponentially on the respective unstable and stable projections when transported back to zero.
This dominates the subexponential word count at every positive Hausdorff exponent.
The countable union of intersections of closed covers gives a Borel set of full projected measure and dimension zero.
This conclusion concerns a full-measure set and imposes no dimension bound on the neutral projection.

An atom contributes its squared mass times its entire clipped displacement sum to (10).
For irreducible \(P\) with a circle root, absolute summability gives a finitely supported integer residual and a Laurent polynomial divisible by \(P\) by evaluation at that root.
The quotient has integral coefficients by monicity, so Fourier uniqueness forces the centered phases to vanish.
A countable limiting law must then be concentrated at zero.
Either individual hyperbolic projection is a linear image of the combined projection and hence also concentrated on a set of dimension zero.
For Salem inputs this excludes any absolutely continuous component there.
At fixed target width the mean distance passes to weak limits by continuity, and domination of normalized retained laws passes by testing nonnegative continuous functions.
A positive upper limit of the unnormalized contribution would force retained mass bounded below on a subsequence and hence bounded entropy.
These facts justify the final restrictions even for a fixed proposal without a uniform second moment.

### Evidence and limits

I checked the selected decisions and the relevant prior findings, relationships and input bindings after the independent calculation.
The candidate prefixes of v136 and v199 match the digests in their respective reviews.
I used the accepted v136 conclusion for the comparison only and did not repeat its proof or audit all transitive dependencies.
I checked the current v66 determinant argument directly and the v199 steps needed for the new kernel.
I verified the Lalley and Nobel comparison in the journal layout on printed pages 259 and 266–268.
Their Theorem 4 assumes a homoclinic coupling with positive probability of distinct trajectories of summable separation and hypotheses on the additive noise.
I checked its statement and related definitions only.
No denoising theorem enters the proof, and I did not assess the development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed-input pressure](../../claims/Yin_C_G0933_v202.md#statement) | All input quantifiers, (1), Fourier series, length limit, ellipsoid lower bound and uniformity in intensity. |
| [Finding](#finding) | [Frequent visits](../../claims/Yin_C_G0933_v202.md#span) | Root quotients, polynomial inversion with multiplicities, progressions and the dimension induction. |
| [Finding](#finding) | [Expansion loss](../../claims/Yin_C_G0933_v202.md#loss) | Spectral projections, cyclic averaging and (2) for every residue set. |
| [Finding](#finding) | [Block cover](../../claims/Yin_C_G0933_v202.md#cover) | Small-diameter volume, integral transport, (3)–(5), affine pieces and Jordan estimates. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0933_v202.md#conclusion) | Concatenation, (6), choice of widths, threshold, omissions, mixed observations and order of limits. |
| [Finding](#finding) | [Feasibility coupling](../../claims/Yin_C_G0933_v202.md#coupling) | All finite observation families, (7)–(8), reflected marginal, reweighting and completion. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v202.md#adaptation) | Arbitrary joint law, (9), truncation, optimized tests, retained submeasures and both mass bounds. |
| [Finding](#finding) | [Weak limits](../../claims/Yin_C_G0933_v202.md#thin) | Fixed-parameter hypotheses, (10), Borel covers, projections, atoms, proposal restrictions and comparison. |
| [Finding](#finding) | [Mask theorem](../../claims/Yin_C_G0933_v66.md#statement) | Measure convention and restriction on the principal theorem. |
| [Finding](#finding) | [Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Remainder coordinates, initial basis and definition of the determinant. |
| [Finding](#finding) | [Taylor determinant](../../claims/Yin_C_G0933_v66.md#taylor) | Independent calculation of (13) for all positive measures including multiplicities. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection and scope of the Taylor estimate. |
| [Finding](#finding) | [One frequency](../../claims/Yin_C_G0933_v136.md#statement) | Critical pressure along arbitrary shrinking monic inputs, used only in the comparison. |
| [Finding](#finding) | [v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Adoption of the pressure statement and the two independent findings. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0933_v199.md#statement) | Poisson counts, conditional density, information, distances, limits and (1). |
| [Finding](#finding) | [Information bounds](../../claims/Yin_C_G0933_v199.md#information) | Clearance estimate, (2), exact collision integral in (3), harmonic averaging, convexity and thinning. |
| [Finding](#finding) | [Marginal gains](../../claims/Yin_C_G0933_v199.md#derivative) | Fresh mark, (4), derivative limits and both slope comparisons. |
| [Finding](#finding) | [One-site increments](../../claims/Yin_C_G0933_v199.md#causal) | Integration in the final-site intensity as used for ordered gains. |
| [Finding](#finding) | [Translation test](../../claims/Yin_C_G0933_v199.md#translation) | Avoidance probability and common mass in (6), plus exclusion of summable translations for irreducible inputs with a circle root. |
| [Finding](#finding) | [Deletion bound](../../claims/Yin_C_G0933_v199.md#deletion) | Common mass, (8), omissions chosen from revealed sites and the third-draw argument. |
| [Finding](#finding) | [Mixed widths](../../claims/Yin_C_G0933_v199.md#mixed) | Ordered data, deletion at zero, (9), separate window limit and omission rates. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Adopted threshold and supporting error estimates. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from a uniform gap. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Earlier relationship and determinant calculation at the original reviewed scope. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent finding and binding for v136 (1). |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Separate independent challenge and binding for the unrestricted pressure quantifiers. |
| [Finding](#finding) | [R2492](Yin_R_G2492_v1.md#finding) | Independent finding and bindings for the v199 identities, omissions, mixed experiment and circle-root exclusion. |
| [Finding](#finding) | [LN06 edition](../literature/LN06/readme.md#edition) | Journal layout and page correspondence for the comparison. |
| [Finding](#finding) | [LN06 title](../../literature/pdf/LN06--author.pdf#page=1) | Authors, title, venue, volume, year and printed pagination. |
| [Finding](#finding) | [LN06 noise](../../literature/pdf/LN06--author.pdf#page=8) | Printed page 266, hypotheses (13)–(15). |
| [Finding](#finding) | [LN06 pairs](../../literature/pdf/LN06--author.pdf#page=9) | Printed page 267, summability in (17). |
| [Finding](#finding) | [LN06 Theorem 4](../../literature/pdf/LN06--author.pdf#page=10) | Printed page 268, process (18), homoclinic coupling, weak consistency and Theorem 4 at statement scope. |
