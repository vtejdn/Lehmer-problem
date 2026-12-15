---
author: Yin
---

# Angular Gaussian moments on reciprocal orders in C926 v54

<a id="finding"></a>
## Independent review of the statement and complete argument

At 2026-12-15T23:11 UTC I found the full [statement](../../claims/Yin_C_G0926_v54.md#statement) and argument through (23) and the [record implication](../../claims/Yin_C_G0926_v54.md#transfer) mathematically supported.
The failure of (4) on the larger class holds even with the finer time-orbit mark.
The total logarithmic measures in the counterfamily stay bounded away from zero.
The inverse on strict records and both alternatives of the unrestricted Lehmer problem remain undecided.
There are attribution and locator qualifications below.

Sheng Yin is the human author of this record.
I reviewed as a separately assigned Codex agent outside all proof development and repair, with no collaborator dialogue, development briefing or author defense.
Before inspecting v54 I verified the working-file SHA-256 `14AFCC8774756D2D81A7937BDAFC132B99424EF5A37C7AC8DBA5C06A9CD6FF08`.
The input was 50,280 bytes, lines 1–839, before any assessment append.
I used the assignment, current rules, contracts and allocation, then the candidate and the necessary mathematical texts and source evidence.
The candidate itself names earlier findings.
I formed my first findings before opening prior project verdicts and then compared the relevant decisions, reviews, bindings and source passages.
I found no local erratum file.
This is a mathematical review at the specified revision, with no adoption, completion review or machine formalization.

### Geometry and the two contours

Reciprocity and the two distinct inverse roots give the order involution and the quadratic extension of the trace field.
The paired logarithms give \(h>0\), \(r\ge2\) and \(S\le 2\mu h\).
The complexified normal operator has simple spectrum, so orthogonality leaves exactly the positive weights equal on conjugate lines.
Repeated angles of \(U\) can still occur.
The companion column reads every free reciprocal coefficient, of rank \(d/2\) on the perturbation space of C910 v16.
This verifies the observation requirement without assuming the scalar moment determines that column.

The observed product is integrable by the covariance bound and Cauchy–Schwarz, also for complex vectors.
Refinement to individual \(A^{\mathbb Z}\)-orbits cannot decrease the sum of absolute values.
Opposite orbits have equal complex contributions, so merging them costs nothing even when the original mark separates signs.
The zero tuple contributes zero.
Marginalizing over all entries except the first gives the comparison with \(D_{1,\delta}\).
Independent phase choices on the countable marks realize the absolute sum as a weighted scalar supremum.

I checked the current v5 Gaussian input directly.
Unfolding the periodization gives nonnegative dual coefficients \(s^d e^{-\pi s^2\|y\|^2}/\operatorname{vol}L\) by the product Gaussian transform.
The maximum is at the center, where the log Hessian at width one is \(4\pi^2\operatorname{Cov}-2\pi I\preceq0\).
Polynomial lattice counting justifies the differentiations, including after any fixed invertible real change of coordinates.
The log-mass derivative against \(H\) is bounded in absolute value by \(\mu\) since the two traces against the normalized covariance separately lie in \([0,\mu]\).
Commutation and \(AL=L\) give period one for the mass, hence the half-period cost.
For a positive definite symmetric contraction the derivative against \(\log C\) is at most \(-\log\det C\).

In (6) compact substrips with bounded real part give summable Gaussian majorants with polynomial factors.
The bilinear transpose preserves holomorphy and changing the common tuple by \(A\) gives \(U^{-1}M(z)U\) in (7).
On the deformed lattice each linear form costs at most \(\|C_y^{-1}\|\), including the transpose since \(e^{\mathrm i yH}\) is unitary.
Thus the two forms cost one inverse cosine, while the mass ratio costs \(k\) copies of the determinant bound with real multiplicities.
This verifies (8) in operator norm.

For nonempty spectral sets the two extreme lifted differences are realized and belong to \([\Delta,2\pi-\Delta]\).
The left and right twists cancel (7).
The norm costs on the upper and lower lines are respectively \(e^{-\Delta Y}\) and \(e^{(2\pi-\Delta)Y}\).
The Fourier multiplier contributes \(e^{2\pi jY}\) above for \(j\le0\) and \(e^{-2\pi jY}\) below for \(j\ge1\).
Periodicity cancels the vertical integrals.
The Laurent expansion on the annulus recovers the value at zero in the strip, with two geometric sums of first bound \(A_Ye^{-\Delta Y}\) and ratio \(e^{-2\pi Y}\).
This gives exactly \(B_k\), also for antipodal singletons, without summing bounds over matrix entries.
Empty choices give zero.

For \(\mu\le 3/10\) and \(Y=1/(8kh)\) the log product costs at most \(2kY^2 S\le\mu Y/2\), and \((1-\mu/2)/8\ge 0.85/8>1/10\).
The other factors satisfy the displayed \(C_k\) bound because \(h\le\mu\).
At \(Y=a/h\) with \(0<a<\pi/4\) fixed, multiplying all log costs other than \(-\Delta Y\) by \(h\) gives \(o(1)\) since \(S/h\le2\mu\) and \(h\to0\).
The loss in then sending \(a\) to \(\pi/4\) is at most \(\pi(\pi/4-a)\), even for moving \(\Delta\).

### Angles and marked lower bounds

The \(W\)-action preserves both the law and the pairing mark.
Character orthogonality here amounts to multiplying each cross entry by its character ratio.
Only equal restrictions survive, and the block operator norm is the maximum over those blocks, so the contour argument uses the restricted minimum.
Conversely in the norm-one fiber the embedding metric has minimum squared length \(d\) exactly on \(W\), by the integral norm and finiteness of bounded powers.
In embedding coordinates these terms all have the same positive product for matching restrictions.
Discreteness gives a strictly larger next length if any other terms occur, and Gaussian domination makes their relative contribution tend to zero under dilation.

For the one-radian assertion suppose no pair agreeing on \(W\) has distance at least one.
If \(W=\{\pm1\}\), comparison with complex conjugates forces all angles into the same half-radian neighborhood of one sign.
The displayed modulus bound is strictly below one there, impossible for the nonzero integer \(P(\pm1)\) at that sign.
If \(W\) is larger, \(F=\mathbb Q(W)\) is totally imaginary, with conjugation induced by \(\iota\).
Equality \(F=K\) would force every image of \(\alpha\) onto the circle.
Thus \(e\ge2\), and every radial logarithm occurs at least twice by conjugation, giving \(h\le0.15\) and \(S\le0.09\).
Within the restriction groups the product of the normalized squared differences is the absolute norm of a nonzero integral discriminant since the total denominator is one.
In degree four the group involution fixes neutral labels and exchanges a nonneutral pair at equal angle, so every factor would be below one.
For \(d\ge6\) the sum of squared log differences is at most \(eS\) by subtracting group means.
Dividing by \(d(e-1)/2\) gives at most \(0.06\).
The mean of the factors would be less than \(0.92+1.021(0.06)<1\), again impossible.
This checks the one-radian assertion in all signatures.

A nonzero diagonal entry and its column force a single relative scalar for the entire tuple.
Primitivity puts that scalar in the order and involution gives its inverse there, so restriction to primitive tuples is a union of whole pairing fibers.
At fixed order and metric the finite quotient conditions in (9) have the stated proportions by coprimality of distinct maximal ideals.
A maximal ideal over \(p\) fixes at most one constant-coefficient residue for each choice of the other coefficients.
The omitted primes up to the box radius have summable tail for \(k\ge2\).
Above that radius, outside the negligible \(x_1=0\) slice, the nonzero norm of size \(O_P(R^d)\) leaves boundedly many primes for each \(x_1\).
Testing \(x_2\) then costs \(O_P(1/R)\).
Rescaled coset sums converge on bounded boxes for the stated almost everywhere continuous tests, and polynomial point counts control the Gaussian tails after polynomial weighting.
The full normalizer cancels the covolume factor.
Enlarging the local factor list to all monic irreducibles gives reciprocal product \(\sum_{j\ge0}p^{(1-k)j}\) by unique factorization, giving (10) for \(k\ge3\).
No uniform width or maximal order is required.

The logarithmic image has finite intersection with bounded sets and kernel \(W\).
Reduction by independent vectors gives finite index, hence the indicated lattice basis and the real lift of the character exactly when it kills \(W\).
The phase of \(G\) transforms by \(\chi_{ij}\), so (11) cancels the change of \(\bar G/|G|\).
The zero sets of the coordinate factors are invariant and negligible in the limiting integral.
The first vector gives mean absolute coordinates \(1/\pi\) and \(1/(2\sqrt2)\) at real and complex places, with product mean \(1/(2\pi)\) for conjugate labels.
All cases give at least \(1/\pi^2\).
The independent radii from entries two through \(k\) have real dimensions \((k-1)d_\nu\).
Substitution \(t=\pi R^2\) gives (13), and the two base gamma ratios squared dominate \(e^{-\pi|y|}\), with continuity at zero and nondecreasing ratios under unit increments.
With \(y=\lambda_\nu/2\) this gives the exponential factor \(e^{-\pi\|\lambda\|_1/4}\) in (12).

Evaluation at \(\alpha\) forces \(h\|\lambda\|_1\) at least the circular distance.
When \(E=W\langle\alpha\rangle\), one extremal place realizes equality for matching restrictions by the shortest signed lift divided by the signed radial logarithm.
Taking a closest eligible pair in (12) and using (10) gives the claimed lower bound for \(D_{k,\delta}\) for \(k\ge3\).
For the signed time mark only the common power and sign matter, so the first vector suffices for every \(k\), with no torsion restriction or primitive density loss.
Its radial integral shifts the real dimension by precisely the number of selected labels at that place, including two for a conjugate pair.
The same gamma estimate gives (3) and completes the rate argument.
Widths can be sent to infinity separately for each input inside the supremum.
For the time mark the two-sided criterion follows from \(r\ge2\), \(\Delta\le\pi\) and \(h\le rh/2\).
Only the necessary direction is claimed in general for the pairing mark.

### The Salem path and the unmarked moment

Multiples of 60 avoid all four excluded residues of C345 v131.
The simple outer root increases to \(\theta<4/3\), giving the asserted measure, \(r=2\) and a positive lower bound for \(h\).
A torsion quotient of distinct conjugates could be transported to a second root of maximal modulus, which is impossible.
The logarithms of relative units vanish at neutral places and are opposite on the two real ones.
The logarithm map at the expanding place has a nonzero discrete cyclic image and kernel \(\{\pm1\}\).
A proper exponent for \(\beta\) after choosing the generator positive would give a positive prime radical in the field.
The annihilator has degree \(n+3\), coefficient one-norm six and no root strictly between one and \(\beta\).
The norm test gives \(p\le6(4/3)^{63/124}<7\).
Reversing the annihilator and removing the root one gives \(s_1=-1\) and \(s_p=p-1\) for \(p=2,3,5\).
For a radical the trace congruence at \(p^2,p\) in its integral companion would make this difference divisible by \(p^2\), including at two.
Thus the generator claim and the uniform three-vector consequence follow.

The path recurrence and triangular power columns give the full integral trace lattice.
The weights \(p(y)/2\) split each trace pair equally, so the two summands in (14) are orthogonal with the stated absolute quadratic form on \(b\).
The exceptional line reverses sign in \(I-Q^2/4\), giving the correction \(\kappa ww^t\) and the inverse correction \(8ww^t/(y_*^2-4)\).
Neither endpoint \(\pm2\) occurs.
Conditioning on \(b\) leaves independent symmetric integer or half-integer coordinates of \(c\).
Thus the cross covariance vanishes and (15) holds before the fixed multiplier \(B/\pi\).

The first diagonal entries of the two resolvents are \(2\) and \(2/(9-2m)\), the latter from the trailing minor two.
The last boundary condition in (17) is \(w_{m+1}=-w_m\).
The ratios tend to \(\theta^{2-j}\) for fixed \(j\ge2\) and have uniform geometric tails, giving the stated positive coordinate limits by normalization.
Using \(Qe_1=e_2-e_1\) and \(Q^2 e_1=2e_1+e_3\) reproduces the three expressions following (17).
The rational bracket on \(\theta\) gives \(p_\infty<0.044\), \(0.324<y_\infty^2-4<0.326\), hence \(\lim\xi_m<88/81\).
With \(g_m\to2\) the three limits are below \(3.09,3.81,8.70\), respectively.
These strict upper bounds and the prime cutoff also check by rational arithmetic.

Completing the square uses the centered mass maximum on the entire lattice in (14).
Orthogonality adds the dual costs for each choice of signs.
On the event that site one is odd the \(c_1\) cost is \(1/4\).
The first two cases add at least \(1/3.9\) via \(b_1\) or \(b_3-4b_1/5\).
In the remaining case \(b_2\) and \((Qb)_2\) are odd, adding \(1/4+1/10\).
The sign counts are four, four and eight, yielding (18).

For the interior translation, \(t\) alternating sites give \(\|Qb'\|^2=4t-2\), hence cost one before the uniformly small exceptional term.
Translation by either sign maps the event with no odd sites in \(J_B\) bijectively onto the same specified pair event, so averaging introduces the hyperbolic cosine without double counting.
Different pairs are disjoint.
Since \(\binom{N_B}{2}e^{-B-1}\to1/(2e)\), their bound forces \(1-p_0\) away from zero.
The resulting lower bound of order \(e^{-B/2}\) for the maximum dominates (18), and \(V_1-V_0\to1/4\).
Thus \(B\) and the entire finite set of sites can be fixed before taking \(m\to\infty\).

The trace vector \(w\) belongs to angle zero since both real images are positive.
The second arc has length \(0.2\) and selects one of each conjugate pair above \(I\), giving the factor \(1/2\) in the squared norm (20).
Self-adjointness identifies this projection norm with the supremum of the absolute unmarked moment for this \(u\) over unit \(v\) on the second arc.
On a putative vanishing subsequence bounded diagonals have coordinatewise limits after extraction.
The recurrence bound on \(U_t\) and \(qR<1\) give uniform convergence on the annulus image, an open connected neighborhood including both endpoints.
On each closed interval of positive length inside \(I\), the recurrence gives \(p(y)\gg1/m\).
The sine eigenvalues supply linearly many points there and the rank-three perturbation loses at most six by the two threshold counts.
Any nonzero limiting value in the interior would thus give a positive lower bound for the projected mass on a smaller interval by uniform convergence.
The limiting holomorphic function would therefore vanish on the interior, hence on \([-2,2]\).
The total spectral mass is one, so the entire component perpendicular to \(w\) would vanish in norm.
The positive limiting coordinates at the fixed sites and at one would then force their variance differences to vanish, contradicting (19).
This proves the positive lower limit at the fixed rescaling.
The separate positivity result handles the finitely many remaining indices for \(D_1\).

### The counterfamily and the records

The left side of (21) increases strictly, and its values at \(c\log N/N\) tend to zero or infinity on the two sides of \(c=1\).
Equality in the first reverse triangle bound for an exterior root requires the positive real ray.
By monotonicity in (21) the positive exterior root is therefore strictly maximal in modulus, and the same conjugacy argument shows that all its positive powers have the original degree.

The specialization is \((N-1,N)\), with primitive perpendicular vector \((N,1-N)\) and relation length \(N\).
Only the fixed integral and strict comparison from C345 v306 transfer from the other direction \((1,p)\).
The quadratic fiber contributes precisely for \(\cos t>1/2\), and the concavity bound for three times the integral is strictly below \(3\log\theta\).
The selected factor has positive measure at most the whole measure, so the strict Smyth threshold applies eventually to its nonzero algebraic integer root different from one.
Reciprocity then identifies \(h\) with the positive exterior logarithm.

Even \(N\) gives exactly (22) with \(M=2N-1\), \(a=z^2+1\), \(b=z\).
Each nonzero root has two preimages with half its radial logarithm and the same multiplicity, halving the square sum while preserving total measure.
The all-root estimate applies before discarding factors.
Some monic irreducible rational factor of the sign-normalized \(R_N(-z^2)\) has positive logarithmic measure by additivity, and it divides the same fixed template.
The C879 bound uses the actual-degree inequality \(d\sum u_i^2\ge1/10\) for nontorsion units together with the whole-template third moment \(O(M^{-2})\) and \(d=O(M)\).
Indeed \((\sum u_i^2)^2\le2m(f)\sum |u_i|^3\) for that unit factor \(f\).
This gives a positive floor without irreducibility of either composite polynomial.

Consequently \(rh=S/h=O(1/\log N)\), while \(h\log C_k\to0\) for fixed \(k\).
For each fixed \(K_0>0\) their weighted sum \(K_0rh+h\log C_k\) is eventually strictly below \(1/(10k)\).
Thus even \(T_k\) satisfies (5), which implies the stated exact negation for \(D_k\) on \(\mathcal P\).

On any family satisfying (4), the upper estimate (2) forces \(1/(10k)\le\mu(\log C_k+2K_0)\).
Under zero unrestricted infimum, the coefficient bound \(2\binom dj\) at logarithmic measure at most \(\log2\) yields attained positive minima through each degree bound.
Least attaining degree excludes zero roots and reducibility, and a measure below \(\log2\) excludes constants and forces a monic unit after sign normalization.
Smyth gives eventual reciprocity.
For any proper power field, the relative norm is a unit with a nontorsion power, and the sum of positive log parts over extension fibers bounds its total log measure from above by the original one, even if the norm generates a smaller field.
This contradicts strictness for each \(j\), with no degree-dependent restriction on \(j\).
These records would eventually belong to \(\mathcal P\).
An inverse there for just one fixed \(k\) would therefore suffice.
The counterfamily has degrees tending to infinity by bounded-degree finiteness and \(h\to0\) with \(h>0\).
Under the same zero-infimum hypothesis its measure floor rules out every sufficiently late member as a strict record.

### Evidence and attribution limits

The recorded pre-assessment digests match the present prefixes of C926 v52 and v53, C910 v16 and C917 v225.
For C926 v5, lines 1–308 presently hash to `67FD4CEFA0D9338371ABCF748B56AC85C6600D816BF192BC793088C494A1169B`, different from R1584's `221770BC…D9213081`.
The assessment mentions clarifications and the strategy records a locator change.
I do not infer byte identity or the complete edit history.
The direct check above covers the current Gaussian conventions and inequalities.
R1584 agrees on those steps at its own revision.
The earlier displacement example concerns the spectral variation bound only.
R659 is self-review of C454, and the cyclic group argument here is direct.
I reused the other indicated independent results only at the interfaces below, including C855 Part A through C879, without recursively re-auditing the capacity argument.

I accept the classical gamma identities at their checked statement level.
The modulus at \(1+\mathrm i y\) uses the recurrence from \(\mathrm i y\) for \(y\ne0\) and continuity at zero.
I checked the cited density statements, which provide attribution only.
KMP12 allows orders, FM16 takes the ring of integers, and Poo03 gives a large-prime estimate in boxes for coprime polynomials, as with norm forms on disjoint variables.
None supplies a uniform Gaussian width here.
I checked the specialization and reciprocity statements directly in Den09 and Smy71 and the general specialization theorem in BGMP24.
The last check concerns convergence only and avoids the questioned effective constant in BGMP24 §4.
I did not inspect Lawton's original proof or independently review the external proofs.

The C879 citation at v54 line 755 points to the radial preparation.
Equation (2) itself is in [the following sector count](../../claims/Yin_C_G0879_v1.md#angular-count).
The density references are already registered under KMP12, FM16 and Poo03, keys absent from the source paragraph of v54.
The [Hir10 formula](../../literature/pdf/Hir10--arxiv-v2.pdf#page=9) identifies the polynomial \(F_N\), whose source is missing in v54, as the Lanneau–Thiffeault polynomial \(LT_{(N-1,N)}\).
Indeed \(0<N-1<N\) and the parameters are coprime.
Equation (4) and Proposition 3.1 unambiguously give \(X^{2N}-X^N(1+X^{N-1}+X^{1-N})+1\), resolving the mixed variable names on p. 2.
This attribution concerns the polynomial and largest root, without importing a factor or moment estimate.
The Salem numerator is the minus choice in Hir06, §3.1 (4).
The bindings also supply attribution for the locally derived torsion, logarithmic lattice, power-sum and finite-rank count facts and identify the analytic background.
These source details do not change the proof, and I make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v54 statement](../../claims/Yin_C_G0926_v54.md#statement) | Reciprocal unit, embeddings, logarithmic measure, radial parameters and full conclusions. |
| [Finding](#finding) | [v54 marks](../../claims/Yin_C_G0926_v54.md#marks) | Normal metrics, scaling, arbitrary marks, matrix and signed orbit comparisons in (1). |
| [Finding](#finding) | [v54 estimates](../../claims/Yin_C_G0926_v54.md#estimates) | Quantifiers, empty choices, constants, (2)–(3) and the moving angular minimum. |
| [Finding](#finding) | [v54 pairing-results](../../claims/Yin_C_G0926_v54.md#pairing-results) | Necessary and sufficient condition, one-radian existence and cyclic case. |
| [Finding](#finding) | [v54 families](../../claims/Yin_C_G0926_v54.md#families) | Class, uniform quantifiers in (4), Salem test and eventual strict inequality (5). |
| [Finding](#finding) | [v54 proof](../../claims/Yin_C_G0926_v54.md#proof) | Mass differentiation, deformation, transpose and dimension-free estimate (6)–(8). |
| [Finding](#finding) | [v54 contour](../../claims/Yin_C_G0926_v54.md#contour) | Lifted arcs, both Fourier shifts, geometric sums and both limiting regimes. |
| [Finding](#finding) | [v54 angles](../../claims/Yin_C_G0926_v54.md#angles) | Torsion blocks, vanishing, shortest norm-one fiber and lower-dimensional cases. |
| [Finding](#finding) | [v54 existence](../../claims/Yin_C_G0926_v54.md#existence) | Both torsion cases, discriminant product, degree four and the mean estimate. |
| [Finding](#finding) | [v54 primitive](../../claims/Yin_C_G0926_v54.md#primitive) | Exact common scalar, integrality, inverse and whole primitive fibers. |
| [Finding](#finding) | [v54 density](../../claims/Yin_C_G0926_v54.md#density) | Finite conditions, both prime tails, Gaussian tests and monogenic product (9)–(10). |
| [Finding](#finding) | [v54 mellin](../../claims/Yin_C_G0926_v54.md#mellin) | Character lifting, invariant weight, dependent conjugate coordinates, (11)–(13) and sharp choice. |
| [Finding](#finding) | [v54 time](../../claims/Yin_C_G0926_v54.md#time) | Common sign and exponent, overlapping radial coordinates, sharp rate and inverse criterion. |
| [Finding](#finding) | [v54 salem](../../claims/Yin_C_G0926_v54.md#salem) | Signature, degree preservation, prime radical exclusion and group at the actual order. |
| [Finding](#finding) | [v54 path](../../claims/Yin_C_G0926_v54.md#path) | Trace basis, metric, parity-conditioned covariance and rescaling (14)–(15). |
| [Finding](#finding) | [v54 head](../../claims/Yin_C_G0926_v54.md#head) | Resolvents, eigenvector limits, rational bounds and joint tail costs (16)–(18). |
| [Finding](#finding) | [v54 interior](../../claims/Yin_C_G0926_v54.md#interior) | Uniform tail site, translation bijections, disjoint pairs and fixed contrast (19). |
| [Finding](#finding) | [v54 angular](../../claims/Yin_C_G0926_v54.md#angular) | Projection (20), holomorphic limit, spectral mass and contradiction at the fixed sites. |
| [Finding](#finding) | [v54 counterfamily](../../claims/Yin_C_G0926_v54.md#counterfamily) | Root scale, unique maximal modulus and all power degrees in (21). |
| [Finding](#finding) | [v54 specialization](../../claims/Yin_C_G0926_v54.md#specialization) | Exact direction, integral comparison and eventual reciprocity of the selected factor. |
| [Finding](#finding) | [v54 quadratic](../../claims/Yin_C_G0926_v54.md#quadratic) | Substitution (22), multiplicities, (23), positive factor floor and strict decay. |
| [Finding](#finding) | [v54 transfer](../../claims/Yin_C_G0926_v54.md#transfer) | Negation, necessary bound, strict minimizers, norm descent and conditional conclusions. |
| [Finding](#finding) | [v54 sources](../../claims/Yin_C_G0926_v54.md#sources) | Mathematical dependencies, earlier evidence, comparison claims and source qualifications. |
| [Finding](#finding) | [C926 v5 gaussians](../../claims/Yin_C_G0926_v5.md#gaussians) | Width convention, full real span and covariance normalization. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Current centered maximum and normalized covariance bound, checked directly. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Clarifications recorded at adoption and selection of R1584 at its own scope. |
| [Finding](#finding) | [C589 v1 primitive-reciprocal-singular-model](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Gaussian transform and differentiation argument at lines 192–202 only. |
| [Finding](#finding) | [C914 v26 uniform](../../claims/Yin_C_G0914_v26.md#uniform) | Gaussian periodization and unfolding at lines 157–163 only. |
| [Finding](#finding) | [C926 v5 variation](../../claims/Yin_C_G0926_v5.md#variation) | Comparison only, variation bound for a common observation. |
| [Finding](#finding) | [C926 v5 variation-proof](../../claims/Yin_C_G0926_v5.md#variation-proof) | Symmetric divergence and contraction of the spectral bound. |
| [Finding](#finding) | [C926 v5 family](../../claims/Yin_C_G0926_v5.md#family) | Comparison only, vanishing displacement at positive limiting total measure. |
| [Finding](#finding) | [C910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Fixed monic reciprocal degree and power-field convention. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank of the full companion column. |
| [Finding](#finding) | [C910 v16 filters](../../claims/Yin_C_G0910_v16.md#filters) | Scope of the deficient-data comparison only. |
| [Finding](#finding) | [C345 v75 cyclic](../../claims/Yin_C_G0345_v75.md#cyclic) | Discreteness comparison only, without assuming a neutral place in v54. |
| [Finding](#finding) | [C345 v131 minus](../../claims/Yin_C_G0345_v131.md#minus) | Negative completions, unique expanding root, monotonicity and limit. |
| [Finding](#finding) | [C345 v131 torsion](../../claims/Yin_C_G0345_v131.md#torsion) | Four conductor exclusions and the simple root removed at one. |
| [Finding](#finding) | [C454 v1 actual-order-relative-unit-generator](../../claims/Yin_C_G0454_v1.md#actual-order-relative-unit-generator) | Comparison with the order-specific cyclic group, independently checked in v54. |
| [Finding](#finding) | [C345 v206 norm-test](../../claims/Yin_C_G0345_v206.md#norm-test) | Arbitrary annihilator inequality (2) at prime exponent and nonzero evaluation. |
| [Finding](#finding) | [C345 v206 congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Trace congruence at powers \(p^2,p\), including \(p=2\). |
| [Finding](#finding) | [C926 v52 salem](../../claims/Yin_C_G0926_v52.md#salem) | Allowed progression, actual degree and exterior root bounds. |
| [Finding](#finding) | [C926 v52 path-metric](../../claims/Yin_C_G0926_v52.md#path-metric) | Trace order, polynomial recurrence, weights and endpoint calculations (19)–(20). |
| [Finding](#finding) | [C926 v53 counting](../../claims/Yin_C_G0926_v53.md#counting) | Normal disk count comparison only, applied to a real interval. |
| [Finding](#finding) | [C926 v53 sources](../../claims/Yin_C_G0926_v53.md#sources) | GR09 inspection on the normal rank inequality only. |
| [Finding](#finding) | [C345 v306 limit](../../claims/Yin_C_G0345_v306.md#limit) | Value of the fixed two-variable integral and strict comparison only. |
| [Finding](#finding) | [C879 v1 statement](../../claims/Yin_C_G0879_v1.md#statement) | Fixed integral template and all sufficiently large exponents. |
| [Finding](#finding) | [C879 v1 root-moments](../../claims/Yin_C_G0879_v1.md#root-moments) | Annulus, pole estimate and radial cutoff before (2). |
| [Finding](#finding) | [C879 v1 angular-count](../../claims/Yin_C_G0879_v1.md#angular-count) | Sector count and unnormalized square and cube sums in (2), with multiplicity. |
| [Finding](#finding) | [C879 v1 factor-bounds](../../claims/Yin_C_G0879_v1.md#factor-bounds) | Positive rational factor floor and the actual unit-degree input. |
| [Finding](#finding) | [C855 v2 statement](../../claims/Yin_C_G0855_v2.md#statement) | Part A for nontorsion units as used in C879. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | Checked the square norm and unit normalization in (SC15)–(SC17), relying on R1086 for the full Part A proof. |
| [Finding](#finding) | [C855 v2 explicit-radial-square-mass-consequences](../../claims/Yin_C_G0855_v2.md#explicit-radial-square-mass-consequences) | Scope and normalization of the reciprocal endpoint (SC15). |
| [Finding](#finding) | [C855 v2 raw-p-two-norm-descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | All-embedding identity (SC17) for units. |
| [Finding](#finding) | [C855 v2 decision-whole-independent-review-2026-11-04](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Adopted universal raw square norm bound underlying C879. |
| [Finding](#finding) | [C901 v80 statement](../../claims/Yin_C_G0901_v80.md#statement) | Strict minimum through the degree, with no smaller attaining degree. |
| [Finding](#finding) | [C901 v80 records](../../claims/Yin_C_G0901_v80.md#records) | Strict drops and minimizing units under zero infimum. |
| [Finding](#finding) | [C917 v225 criterion](../../claims/Yin_C_G0917_v225.md#criterion) | Full polynomial reduction at lines 460–471 only. |
| [Finding](#finding) | [C345 v588 statement](../../claims/Yin_C_G0345_v588.md#statement) | Strictness against all smaller-degree nontorsion units. |
| [Finding](#finding) | [C345 v588 norm](../../claims/Yin_C_G0345_v588.md#norm) | Relative norm for each proper power field, lines 28–33. |
| [Finding](#finding) | [R1584 v1](Yin_R_G1584_v1.md#finding) | Historical Gaussian conventions, duality and prime comparison, with the prefix qualification above. |
| [Finding](#finding) | [R786 v1](Yin_R_G0786_v1.md#primitive-model-current-independent) | One-dimensional transform inside the reviewed C589 argument. |
| [Finding](#finding) | [R1462 v1](Yin_R_G1462_v1.md#finding) | Gaussian coefficient computation in the C914 v26 periodization. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Observation rank and limits of common-data tests. |
| [Finding](#finding) | [R562 v75](Yin_R_G0562_v75.md#small-relative-units-review) | Bounded logarithmic boxes and rank comparison within its signature hypotheses. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Negative completions, torsion eliminants and residues. |
| [Finding](#finding) | [R659 v1](Yin_R_G0659_v1.md#current-affine-salem-profile-whole-finding) | Self-reviewed order-generator comparison in C454 only. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Annihilator norm and trace congruence, independent of the prime-block application. |
| [Finding](#finding) | [R1982 v1](Yin_R_G1982_v1.md#finding) | C926 v52 Salem indices, path recurrence, integral basis, weights and resolvents. |
| [Finding](#finding) | [R1981 v1](Yin_R_G1981_v1.md#finding) | Normal disk count and GR09 attribution in C926 v53 only. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Fixed integral, normalization and plastic-number threshold only. |
| [Finding](#finding) | [R1104 v1](Yin_R_G1104_v1.md#fixed-template-whole) | Fixed-pair radial moments and rational positive-factor bound. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | Independent coverage of C855 v2 Part A at the actual degree, with its source limits. |
| [Finding](#finding) | [R562 v1139](Yin_R_G0562_v1139.md#finding) | C901 v80 strictness and existence of records given zero infimum. |
| [Finding](#finding) | [R1940 v1](Yin_R_G1940_v1.md#finding) | C917 v225 minimizer selection and strict reciprocity threshold. |
| [Finding](#finding) | [R562 v725](Yin_R_G0562_v725.md#finding) | Proper-subfield norm and all positive powers in C345 v588. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and original scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted gap and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two exact alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective, without a completion assessment. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope and full-coefficient requirement only. |
| [Finding](#finding) | [Lattice route](../../strategies/Yin_S_G0016.md#threshold) | Provenance only, including the locator history at the file entrance. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral, Jensen formula and monomial invariance with circle zeros. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U002.md#den09-u002) | Edition and depth of the Theorem 14 inspection. |
| [Finding](#finding) | [Lawton statement](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Fixed Laurent polynomial and shortest nonzero integer relation in sup norm. |
| [Finding](#finding) | [Den09 p. 12](../../literature/pdf/Den09.pdf#page=12) | Theorem 14 in arXiv:0905.0604v1, restatement of Law83 including zeros. |
| [Finding](#finding) | [BGMP24 p. 1409](../../literature/pdf/BGMP24.pdf#page=4) | Published matrix substitution, kernel length and Theorem 1.1 at one row. |
| [Finding](#finding) | [BGMP24 p. 1416](../../literature/pdf/BGMP24.pdf#page=11) | Theorem 3.1 for the fixed nonzero Laurent polynomial with relation length tending to infinity. |
| [Finding](#finding) | [BGMP24 limits](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Edition and separation from the later effective constant objection. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, main theorem and coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the counterfamily and the record reduction. |
| [Finding](#finding) | [Smy71 p. 169](../../literature/pdf/Smy71.pdf#page=1) | Original statement for algebraic integers other than zero and one. |
| [Finding](#finding) | [Nat26](../../literature/references.bib) | DLMF 1.2.8, [5.2.1](https://dlmf.nist.gov/5.2#E1) for positive real part, [5.4.3](https://dlmf.nist.gov/5.4#E3), [5.4.4](https://dlmf.nist.gov/5.4#E4) and [5.5.1](https://dlmf.nist.gov/5.5#E1) for real frequencies and recurrence. |
| [Finding](#finding) | [KMP12](../../literature/references.bib) | [arXiv:1001.2873v2](https://arxiv.org/pdf/1001.2873#page=15), §3, pp. 13–16, basis boxes and Theorems 3.3 and 3.5 with coordinate generators or rank one. |
| [Finding](#finding) | [FM16](../../literature/references.bib) | [arXiv:1409.6527v5](https://arxiv.org/pdf/1409.6527#page=7), Theorem 9, p. 7, coprime tuples over the ring of integers only. |
| [Finding](#finding) | [Poo03](../../literature/references.bib) | [Revised author copy](https://math.mit.edu/~poonen/papers/sqfree.pdf#page=6), 28 September 2003, §2 and Lemma 5.1, p. 6, large common primes in integer boxes. |
| [Finding](#finding) | [Hir10 edition](../literature/Hir10/readme.md) | arXiv:0909.4517v2 and the distinction between the two polynomial specializations. |
| [Finding](#finding) | [Hir10 p. 2](../../literature/pdf/Hir10--arxiv-v2.pdf#page=2) | LT notation, range and largest real root. |
| [Finding](#finding) | [Hir10 p. 8](../../literature/pdf/Hir10--arxiv-v2.pdf#page=8) | Primitive pairs and Teichmüller polynomial (4). |
| [Finding](#finding) | [Hir10 p. 9](../../literature/pdf/Hir10--arxiv-v2.pdf#page=9) | Proposition 3.1, explicit specialization at \((a,b)=(N-1,N)\). |
| [Finding](#finding) | [Hir06 construction](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Published pp. 497, 504, §3.1 (4), reciprocal convention and negative Salem–Boyd numerator. |
| [Finding](#finding) | [Hir06 scope](../literature/Hir06/Yin_U001.md#hir06-u001) | Construction and exterior-root background, without a topology inference. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | MV226 §3, nonzero algebraic integer with all conjugates of modulus one in the shortest fiber. |
| [Finding](#finding) | [Logarithmic lattice](../literature/Con26/Yin_U002.md#con26-u002) | Order-level unit kernel and discreteness before restriction to the relative subgroup. |
| [Finding](#finding) | [Con26 pp. 6–7](../../literature/pdf/Con26.pdf#page=6) | §3, complex log weights divided by two here, an invertible rescaling preserving kernel and discreteness. |
| [Finding](#finding) | [Salem field](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 and Proposition 3, power degree and fixed-field comparison only. |
| [Finding](#finding) | [Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a), p. 2, initial power sums and coefficient comparison within degree. |
| [Finding](#finding) | [GR09](../../literature/references.bib) | [Theorem 2.4, printed p. 305](https://journals.uwyo.edu/index.php/ela/article/download/631/631#page=4), normal disk count inequality checked at statement level, covering closed real intervals. |
| [Finding](#finding) | [McM25 pp. 8–9](../../literature/pdf/McM25.pdf#page=9) | December 2025 notes, Theorem 1.1 for the shifted rectangles. |
| [Finding](#finding) | [McM25 p. 17](../../literature/pdf/McM25.pdf#page=18) | Theorem 1.11 and Corollary 1.12 on a connected domain containing the trace interval. |
| [Finding](#finding) | [McM25 pp. 21–22](../../literature/pdf/McM25.pdf#page=22) | Theorems 1.25, 1.27 and 1.29 on compact convergence, Laurent expansion and coefficients. |
