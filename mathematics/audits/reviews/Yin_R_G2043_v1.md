---
author: Yin
---

# Independent review of the sparse binary entropy rates in C933 v91

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T04:01 UTC I found the full [statement of C933 v91](../../claims/Yin_C_G0933_v91.md#statement) supported by the argument through (14) and the concluding limits.
For monic integer polynomials with at most \(m_0\) exterior roots counted with multiplicity and total logarithmic measure \(\mu>0\), the rates exist for independent binary digits with probability \(\tau\mu\in(0,1)\) of one.
Take the length limit first at each polynomial and fix \(m_0,\tau\).
As \(\mu\downarrow0\), \(h_q/\mu\) tends uniformly over these polynomials to \(\min(1,q\tau/(q-1))\) for each fixed real \(1<q<\infty\), and \(h_1/\mu\) tends uniformly to one.
The finding gives no uniform convergence assertion for growing \(m_0\) or varying orders.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the assigned revision, digest, scope and questions for scrutiny.
Before inspecting v91 I verified working-file SHA-256 `5DD30E2E2626C7976F8C79FABE72F66035CE7DBDC27F1BBC5F5E81BC74D2605E`.
This finding covers its 30,523 bytes, lines 1–471, before any decision append.
I read the applicable rules and Task context, examined v91 and the mathematical passages it cites in the Claims, and formed my first findings before consulting prior review conclusions.
I then checked sources, selections and earlier findings with their relationships and bindings at the scopes below.
I used neither v90 nor a verdict on it.
There was no local `mathematics/erratum.md` or applicable pending objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Full residues and the two upper bounds

The independent pair of residues maps deterministically to \(R_{n+k}\) even when multiplication by \(T^n\) has a kernel.
Product masses give additivity before merging.
Combining positive masses \(x,y\) gives \((x+y)^q\ge x^q+y^q\) and \(-(x+y)\log(x+y)\le-x\log x-y\log y\), so neither entropy increases.
For each fixed block size the bounded remainder disappears after division by length, giving the infimum of all normalized entropies as the limit.
This works throughout the stated probability range.

For the support estimate I checked the Taylor map and the volume argument in v66 directly.
Vanishing of the first \(m_\beta\) Taylor coefficients at every distinct root forces divisibility by \(P\), hence injectivity below degree \(d\).
The row of order \(h\) at zero has just its unit entry at index \(h\).
For \(n\ge d\) the squared row bounds multiply to at most \(n^{\sum_\beta m_\beta^2}e^{2n\mu}\), including all neutral roots.
The Taylor determinant is a fixed nonzero factor at fixed \(P\).
The rows of \(W_n^{-1/2}V_n\) are orthonormal, so the normalized binary images have norm at most \(\sqrt n\).
The first \(d\) columns give \(W_n\ge I\), so adding a centered unit cube costs at most \(\sqrt d/2\) in that norm.
The disjoint cubes around the integral remainders thus fit in the ellipsoid of volume \(O_P(n^{d/2}\sqrt{\det W_n})\).
This gives the support bound for any probabilities on the binary cube.
The \(O_P(\log(2n))\) error disappears before varying \(P\), and the measure restriction of v66 holds eventually.
The column at index \(d\) consists of all the negated lower coefficients.
On the reciprocal perturbations in degree \(2g\), positions \(1,\ldots,g\) alone give the negatives of the \(g\) free increments.
This verifies full rank for the original recurrence without asserting recovery from a short word, its entropy or the real projection.

Log support bounds both entropies above.
The zero residue has mass at least \((1-\tau\mu)^n\), giving the second upper bound in (2) with \(a=(q-1)/q\).

### Arbitrary overlap and the one-block limit

The cell mass vector has summable entries.
Weighting normalized nonzero vectors by their norms and applying convexity gives the triangle bound for averages, with nonnegative summation over the grid.
Translation uses at most two common offsets per coordinate even with atoms on faces.
For an input cell \(z+Q\) of \(\eta\) the translated contributions therefore have combined norm at most \(2^D N_q(\nu)\eta(z+Q)\).
If the output meets \(u+Q\) with positive mass, writing the two cell offsets as \(h,h'\in Q\) gives
\[
 z-M^{-1}u=M^{-1}h'-M^{-1}y-h
\]
for a contributing \(y\) from \(\nu\).
Thus at most \(s=O_{D,C}((1+R)^D)\) input cells contribute at that output.
The convexity factor \(s^{q-1}\) in the sum of powers becomes \(s^a\) after taking the root, proving (3) for nonintegral orders as well.

For \(K\le A^2\) domination by the full law controls the norm and the backward bound gives radius \(CA^2\).
For \(K=k>A^2\) the radius is \(Ck\) and the norm is bounded by the mass.
Since \(L\tau\mu\le\tau A\), the bound \((e\tau A/k)^k\) absorbs the fixed polynomial weight and leaves the stated geometric tail for large \(A\).
Iteration from a point mass uses the same \(M\) and independent blocks at each fixed \(P,A\).
Passing from the exact residue to the image cell only merges masses, so \(N_q\le F_A^r\) for the cells gives \(H_q(R_{rL})\ge-r\log F_A/a\).
The existing rate limit along these lengths gives (5).

For fixed \(A\), \(L\mu\to A\) gives the displayed Poisson mass at each fixed count.
The bound \(k(k-1)/(2L)\) on the repeat probability tends to zero, so sampling without replacement has the same limit for each such \(k\).
Compact product approximation applies to a bounded continuous test of the sum, and the uniform mean bound controls the omitted counts.
The multinomial factors cancel the factorial of the total count, giving independent Poisson counts and independent conditional marks on the pieces of the sampling space.
The pieces need not have disjoint images.
The same count tail and the common jump bound give a uniform tail outside finite boxes of cells.
On each finite box, continuous majorants give the upper bound by closed-cell masses, and the sum over neighboring translates gives (6) even at boundary atoms.

In the scalar case the two parity grids for a negative root give a fair sign independent of time.
Given the counts, a selected jump in the last occupied interval has density at most \(e^{-j}\) for either sign by the scalar substitution.
The remaining independent sum preserves this bound.
A probability vector bounded by \(p\) has norm at most \(p^a\).
The empty sum and the probability of no later jump then give (7), including the factor of order \(A\) when the two exponents agree.

### Root collisions and angular extraction

On a subsequence the number of exterior entries and their conjugation pairing are fixed and every radial ratio converges.
The entries with limiting radial ratio zero together lose only \(o(\mu_\ell)\).
The retained entries have positive lower bound \(\delta\) on their ratios and limiting sum one.
Bounded scaled angular distance is transitive, and in a self-conjugate class doubling an angle places it within \(O(\mu_\ell)\) of \(2\pi\mathbb Z\).
The centers \(0,\pi\) and opposite centers for paired classes therefore permit conjugate signed offsets, including at the angle cut.

In each coefficient quotient the exponential difference is divisible by the corresponding linear factor in \(Z\).
Multiplying over the full class kills \(P_\ell\) with all repeated factors, so (8) descends to residues.
Coefficient multiplication converges even when distinct roots coalesce.
Conjugation fixes a real space of dimension \(D\), counting both entries of each nonreal pair.
In an orthonormal triangular basis the off-diagonal entries of the generator stay bounded.
Integrating the equation one row at a time gives at most one extra power of \(1+t\) per row above the diagonal, with the same \(e^{-\delta t}\) decay.
This bounds the inverse block map and the backward images at \(t=L\mu_\ell\) and \(t=(L-j)\mu_\ell\) independently of \(A\).
Forward images are uniformly bounded for each fixed \(A\).

The diagonal extraction gives an extended real limit for every integer combination of the centers and \(2\pi\) divided by \(\mu_\ell\).
In the rational span modulo \(O(\mu_\ell)\), \(2\pi\) is nonzero and can be extended to a basis from the centers.
Clearing denominators gives (9), with finite drift limits and opposite data for conjugate centers.
Equal characters would force bounded scaled angular distance and thus a single class.
For fixed \(k\ne0\) a bounded subsequence of the scaled distance to \(2\pi\mathbb Z\) would use one nearest integer infinitely often.
The extracted limit would then be finite, contradicting basis independence.
On a fixed label and time interval of positive length the geometric sum divided by the count is consequently \(O(\mu_\ell/\operatorname{dist}(k\cdot\alpha_\ell,2\pi\mathbb Z))=o(1)\).
The zero character gives the time and label proportions, also covering \(s=0\).
Uniform approximation on the fixed torus and subdivision in time give the product law.
The phase errors \(j\,o(\mu_\ell)\) vanish uniformly in the block and the matrix exponentials converge uniformly for bounded times.
The resulting real generator has trace one because the drifts cancel in conjugate pairs and the real parts sum to one.

### Trace and density for a single label

An annihilator on an open time interval vanishes at all times by analyticity, so differentiation preserves each span.
In the complexification, orthogonality of the distinct characters on the label group times the torus isolates each constant vector \(v_g\).
Powers of \(B-i\omega_g I\) on it produce the entire coefficient basis, including repeated limiting roots.
This proves full span.
Invariant quotients have positive trace when nonzero, by their spectra.
Trace additivity and \(W_{S\cap U}\subseteq W_S\cap W_U\) give submodularity with the direction in v91.
The label shift is real, invertible and commutes with \(B\).
Each increment in the full order is at most the corresponding increment restricted to a subset containing that label.
Summing over all \(J\) translates counts each full increment exactly \(|S|\) times even when translates repeat, giving (10).

Invertibility on \(W_c\) makes the possible time derivative columns span \(W_c\).
The independent parameters therefore admit a nonsingular tuple of \(d_c\) columns.
In real coordinates the separate time and phase dependences extend to entire functions.
A nonzero slice in the other variables excludes a null exceptional set by induction, and outside it the isolated one-variable zeros have measure zero.
This also works without phase variables.
On each chosen box the derivative differs from one fixed invertible map by at most half its least singular value.
Integration on segments at fixed marks then gives the lower Lipschitz bound and \(O(h^{d_c})\) preimage volume for a cube of side \(h\).
Cube covers and integration over marks give domination on Borel sets.
A countable cover off the singular set permits a finite union losing arbitrarily little mass.

For each label the probability of too few jumps is a fixed polynomial in \(b\) times \(e^{-\tau b/J}\).
One \(b\) works for all labels with the slack in (11).
At that fixed \(b\) the count cutoff and finite union can meet the remaining error budget.
The other jumps at each retained count are independent of the restriction on the first \(d_c\), and the cutoff bounds the support.
Normalization costs a finite constant since the good probability is positive.
Independent choices on disjoint label and time pieces give the translated decompositions used below.

### Successive quotients and the final exponents

Fixing the last good endpoints imposes independent conditions on individual intervals, leaving all earlier unrestricted contributions independent as well.
Each label has exactly \((A-t_c)/b\) forced bad intervals, including all intervals if \(t_c=0\).
This gives (12).
In decreasing endpoint order the orthogonal quotient map
\[
 \pi_i:V_i\longrightarrow V_i\cap V_{i-1}^{\perp}
\]
maps \(W_{c_i}\) onto the quotient because \(V_i=V_{i-1}+W_{c_i}\).
Bounded support controls the volume of each kernel section, and the restriction to the orthogonal complement of the kernel in \(W_{c_i}\) has a fixed nonzero Jacobian.
Both spaces in the quotient are invariant, so the induced exponential intertwines with \(\pi_i\) even if the orthogonal complement is not invariant.
Its volume factor is \(e^{(t_{c_i}-b)\lambda_i}\) by trace additivity and triangularization.
The inverse factor gives (13) with \(e^{b\lambda_i}\) absorbed uniformly over the finitely many ordered lists.
A zero-dimensional quotient contributes unit mass and zero trace.

In the convolution step the integral over \(V_{i-1}\) is unchanged by the component of \(X_i\) parallel to \(V_{i-1}\).
The marginal bound (13) can thus be applied to the remaining section integral using independence from the preceding sum.
No independence of the two components of \(X_i\) is assumed.
Orthogonal integration multiplies the density bounds.
Every translated unit cube cuts a section of bounded intrinsic volume in \(V_r\), so the remaining independent contributions preserve the resulting cube bound by averaging.
For \(r=0\) the trivial bound suffices.

With a terminal zero in the ordered list, all successive time differences are nonnegative, including ties.
Summation by parts against (10) yields \(\sum_i t_{c_i}\lambda_i\ge J^{-1}\sum_c t_c\).
After taking the \(a\)-th power of the mass bound and weighting by (12), the decay exponent is at least
\[
 \sum_c\left((\tau/J-\epsilon)(A-t_c)+(a/J)t_c\right)
 \ \ge\ A\min(\tau-J\epsilon,a).
\]
The number of endpoint vectors grows only polynomially in \(A\) for the fixed system, proving (14).

At fixed \(\epsilon,b\) and fixed multiple \(A\) of \(b\), (6) bounds the upper limit in (4).
The factorial tail is negligible against \(e^{-\gamma A}\) with \(\gamma=\min(a,\tau-J\epsilon)>0\).
Using \(L\mu_\ell\to A\) in (5) gives a lower limit of \(h_q/\mu_\ell\) at least \(\gamma/a-O_{b}(\log(2A)/A)\) with the extracted system and other parameters fixed.
Letting \(A\) grow through the multiples and then letting \(\epsilon\) decrease to zero matches (2), also when \(\tau=a\).
The system and \(J\) may depend on the subsequence.
Every sequence violating a fixed tolerance would admit this extraction, which proves uniformity without a common bound for those constants.
Concavity of the logarithm gives \(H_1\ge H_q\) for the finite law.
Choosing a single order with \(a<\tau\) proves the Shannon limit by (2), without interchanging an order limit and a measure limit.

### Dependency and source findings

I checked the parts of v66 used above against the independent finding R2008.
In memory I restored only the earlier nonnegativity clause on line 171 identified in R2011.
The resulting 27,558 bytes on lines 1–472 match the SHA-256 recorded in R2008.
The later Tonelli attribution leaves the Taylor and entropy passages unchanged.
No fair-bit lower estimate from v66 or v85 enters v91.
The earlier C235 argument concerns nonzero scalar multiplication, and the direct deterministic merging check covers the possibly singular quotient action here.
The rational rank definition of C910 v16 and the slicing precedent in C345 v537 impose no irreducibility or separation condition on v91.

I checked the original normalization and entropy definitions in Smy08 and Li26 and the determinant and subadditivity references used in v66.
The product formula counts multiplicities and a monic leading coefficient contributes zero to the logarithm.
Li26 gives the finite-law conventions and monotonicity on p. 1.
Its fair-law estimates and the diffusion comparison in KPV22 supply no premise.
The count limit, splitting, sampling comparison and cell estimates in v91 follow by the displayed elementary calculations.

I checked the retained Tao10 text at Propositions 1 and 9.
The qualitative density of trigonometric polynomials suffices for the varying arrays.
The separate Lipschitz error estimate questioned in R2029 is unused.
In MT10, arXiv:0901.0044v2, Lemma IV (5) and the upper-bound argument of Theorem I on p. 4 give the ordered increment comparison reproduced in (10).
For nonempty \(S\) each translate has weight \(1/|S|\) in the fractional partition, counting repeats.
The empty case is immediate.

I checked Tao11 in the preliminary edition at printed pp. 41 and 200–201.
I accept Theorem 1.7.15 at statement scope for the nonnegative product-measurable functions on the finite or sigma-finite factors here.
Both integration orders are present, and the separate display issue in Theorem 1.7.21 is immaterial.
Exercises 1.2.20–21 identify translation and square linear volume scaling.
The section argument uses the latter only between equal dimensions in orthonormal coordinates, with the dimension loss treated by integrating over the kernel.
I found no unresolved source premise or attribution at the inspected scope.
This review does not certify entire external proofs.

The conclusion constrains hypothetical shrinking sequences of bounded exterior multiplicity.
It neither produces such a sequence nor establishes an unrestricted gap.
Failure of a proposed entropy obstruction would leave the original Lehmer alternatives undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v91 statement](../../claims/Yin_C_G0933_v91.md#statement) | All hypotheses, both rates in (1), order of limits, uniformity, allowed roots and multiplicities. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v91.md#origin) | Stated project scope, block construction and distinction from the fair law. |
| [Finding](#finding) | [Upper estimates](../../claims/Yin_C_G0933_v91.md#proof) | Rate existence, full support count, rank, zero word and (2). |
| [Finding](#finding) | [Joining blocks](../../claims/Yin_C_G0933_v91.md#blocks) | Translation, mixtures, overlap for real orders, tail, iteration and (3)–(5). |
| [Finding](#finding) | [One-block convergence](../../claims/Yin_C_G0933_v91.md#limit) | Sampling, Poisson counts and marks, weak convergence, tightness and boundary cells in (6). |
| [Finding](#finding) | [Real exterior root](../../claims/Yin_C_G0933_v91.md#scalar) | Either sign, parity, empty event, last interval, density and (7). |
| [Finding](#finding) | [Exterior quotient](../../claims/Yin_C_G0933_v91.md#projection) | Subsequence, conjugation, repeated and coalescing roots, (8) and backward bounds. |
| [Finding](#finding) | [Times and angles](../../claims/Yin_C_G0933_v91.md#phases) | Rational span, drift in (9), all fixed characters, product limit, real trace and independent label laws. |
| [Finding](#finding) | [Label spans](../../claims/Yin_C_G0933_v91.md#trace) | Analyticity, cyclic basis, invariant quotients, submodularity, translation and (10). |
| [Finding](#finding) | [One-label density](../../claims/Yin_C_G0933_v91.md#density) | Derivative, null set, local domination, bounded support, count cutoff, (11) and shifts. |
| [Finding](#finding) | [Successive quotients](../../claims/Yin_C_G0933_v91.md#quotients) | Conditioning, (12)–(14), section bounds, ties, zero quotients, missing labels and the empty list. |
| [Finding](#finding) | [Limits and Shannon entropy](../../claims/Yin_C_G0933_v91.md#conclusion) | Constants, successive limits, uniformity by subsequence extraction, equal exponents and fixed-order squeeze. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0933_v91.md#inputs) | Every cited use, comparison, attribution and restriction on the conclusion. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monic polynomial, admissible measure, all roots and fair binary support. |
| [Finding](#finding) | [Remainder coordinates](../../claims/Yin_C_G0933_v66.md#gram) | Integral columns, initial identity and row Gram notation. |
| [Finding](#finding) | [Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Taylor isomorphism, row estimates and determinant inequality (13) with multiplicities. |
| [Finding](#finding) | [Support and merging](../../claims/Yin_C_G0933_v66.md#rates) | Ellipsoid volume, log support, product masses, deterministic merging and subadditive limit only. |
| [Finding](#finding) | [Product integration note](../../claims/Yin_C_G0933_v66.md#omissions) | Line 171 in the digest comparison only. |
| [Finding](#finding) | [Earlier attributions](../../claims/Yin_C_G0933_v66.md#inputs) | Determinant, entropy and subadditivity references for the reused calculations. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Adopted Taylor and entropy arguments and scope of R2008. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and distinction from the hypotheses on the center. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the full perturbation space of dimension \(g\). |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Original rank criterion and selected review only. |
| [Finding](#finding) | [C345 v537 slicing](../../claims/Yin_C_G0345_v537.md#phases) | One-variable slicing for trigonometric polynomials as precedent only. |
| [Finding](#finding) | [C345 v537 selection](../../claims/Yin_C_G0345_v537.md#decision-undilated-power-schedules-reviewed) | Original tied-block scope of the earlier review. |
| [Finding](#finding) | [C933 v85 setting](../../claims/Yin_C_G0933_v85.md#statement) | Exterior multiset and small-measure conditions for the comparison. |
| [Finding](#finding) | [Fair residues](../../claims/Yin_C_G0933_v85.md#applications) | Fair binary law in the polynomial application, without importing an estimate. |
| [Finding](#finding) | [C933 v85 selection](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Scope of the earlier polynomial application and its review. |
| [Finding](#finding) | [C235 domain](../../claims/Yin_C_G0235_v1.md#statement) | Fair digits and nonzero scalar in the earlier entropy comparison. |
| [Finding](#finding) | [Earlier merging argument](../../claims/Yin_C_G0235_v1.md#renyi-rates) | Product law and deterministic merging as used in v66. |
| [Finding](#finding) | [C235 selection](../../claims/Yin_C_G0235_v1.md#decision-complete-retained-proof-adoption) | Self-reviewed scope of the earlier rate argument. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage of v66 Taylor rows, support packing, merging and conventions at its original digest. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Earlier wording of v66 line 171 for digest comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the reciprocal observation space and full rank. |
| [Finding](#finding) | [R562 v671](Yin_R_G0562_v671.md#finding) | Independent review of the earlier torus zero sets only for comparison with the time and mark calculation. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Independent review of the fair-law application and the full recurrence observation. |
| [Finding](#finding) | [R516](Yin_R_G0516_v1.md#current-greedy-renyi-finding) | Self-review of the scalar product and merging argument, with its original hypotheses. |
| [Finding](#finding) | [R2029](Yin_R_G2029_v1.md#finding) | Independent source finding on qualitative approximation and the excluded Lipschitz rate in Tao10. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithm with multiplicities and monic leading coefficient. |
| [Finding](#finding) | [Li26 conventions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite-law Shannon and Rényi definitions in nats and the separate fair-law hypothesis. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identity and singleton blocks in the Taylor determinant comparison. |
| [Finding](#finding) | [DGB16 trajectory limit](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditive sequence argument only, without identifying the two notions of entropy. |
| [Finding](#finding) | [Tao10 edition](../literature/Tao10/readme.md#edition) | Original HTML and formula convention of the 28 March 2010 notes. |
| [Finding](#finding) | [Character test](../literature/Tao10/Yin_U001.md#tao10-u001) | Qualitative criterion for a fixed torus and its use through character averages. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative density and exclusion of the quantitative rate. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv:0901.0044v2, page numbering. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary text and printed to PDF page correspondence. |
| [Finding](#finding) | [Product measures](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for both orders with nonnegative Borel functions on sigma-finite factors. |
| [Finding](#finding) | [KPV22 comparison](../literature/KPV22/Yin_U001.md#symmetric-diffusion-criterion) | Interval diffusion test for a stationary measure and correlation dimension only. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2), product convention. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | Definitions and monotonicity on p. 1 of arXiv:2609.01529v2. |
| [Finding](#finding) | [Nay18 original](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2, positive definite matrix inequality applied to the row Gram matrix. |
| [Finding](#finding) | [DGB16 original](../../literature/pdf/DGB16.pdf#page=9) | Printed p. 620, Lemma 2.2 and the attribution to Fekete. |
| [Finding](#finding) | [Tao10 Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl) | Uniform density argument following (2), restricted to the fixed torus. |
| [Finding](#finding) | [Tao10 Proposition 9](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Product multiplier and kernel formula in the proof, excluding its claimed error rate. |
| [Finding](#finding) | [MT10 original](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV (5), ordered increments and the upper-bound argument of Theorem I for an exact cover. |
| [Finding](#finding) | [Tao11 volume formulas](../../literature/pdf/Tao11--author-preliminary.pdf#page=57) | Printed p. 41, Exercises 1.2.20–21, translation and invertible linear volume scaling. |
| [Finding](#finding) | [Tao11 product integral](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, Theorem 1.7.15, measurability and equality with the iterated integrals. |
| [Finding](#finding) | [Tao11 reverse order](../../literature/pdf/Tao11--author-preliminary.pdf#page=217) | Printed p. 201, completion of Theorem 1.7.15(ii). |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities of Smy08, Li26, Nay18, DGB16, Tao10, MT10, Tao11 and KPV22. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial objective, normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer polynomial scope and both alternatives, for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 directions on the original polynomial and the cost of the whole sum, as context only. |
