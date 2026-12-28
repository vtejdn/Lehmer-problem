---
author: Yin
---

# Independent review of the least joint height for a prescribed numerator degree

## Finding

At 2026-12-28T13:56 UTC I found no mathematical gap in [C933 v213](../../claims/Yin_C_G0933_v213.md#statement), including the exact finite optimization, both degree estimates and the conditional conclusions on shrinking records.
I reviewed the entire candidate before assessment at SHA-256 `23B7D30A6B5BE9A8934C27E59A814717E5B550A18208E4459976ABD67C799B47`.
Sheng Yin is the human record author.
I was a separate AI reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld, then checked decisions, previous findings and source evidence.
This finding addresses the intermediate Claim alone.

### Lower bounds and the choice of a weight

Since the joint height bounds the numerator's logarithmic measure, its sublevel sets at a fixed degree contain only finitely many integer polynomials by the coefficient bounds from the root product.
This also gives attainment for bases, which necessarily contain a nonmultiple of \(P\).
The span in v212 (5) is at most \(nD-1\), the order is zero, and \(A_R\ge\mu>0\).
Thus the cap \(R+1\) and nonnegativity give the lower bound \(nJ(a)\) for all three minima.

For real \(a\ge1\) the reflected measure here is the measure in v212 divided by \(d\).
Pairing this measure with the bounded density in (4) is absolutely integrable even at the atoms of the measure because \(K\in L^1\).
This gives (5) and
\[
  \int p_Rg=C_0+a\int qf+a\int q(h_R-f)-aA_R\ge-aA_R
\]
for a feasible weight.
The cap therefore gives the lower half of (6).
The estimate (13) uses only a smoothed competitor and the root distances, so its use here is independent of (6).
It gives \(\delta_R\to0\) and excludes a positive maximum at infinity, while the constant competitor excludes one at zero.
For \(J(a)=0\), the upward shift of \(h_R\) is at most \((a-1)\delta_R\).

For the secant construction the order \(h_x\ge h_y\) follows since admissibility at \(x\) implies admissibility at \(y\).
On strict separation the upper bound for \(2\mathcal Dg_{x,y}\) is \(-x+(x+a)=a\).
The Poisson difference quotients of \(g_{x,y}-h_x\) are nonpositive on contact and converge in \(L^2\) by domination of their multipliers by \(|j|/d\).
The sign survives in the limit almost everywhere on that set.
The resulting density is bounded for each pair, with no uniform bound needed as \(y-x\) decreases.
Expanding the divided difference of \(F\) cancels the term \((x+a)(\delta_x-\delta_y)/(y-x)\) in \(\delta(g_{x,y})\).
The remaining difference is bounded in absolute value by \(\delta_x-\delta_y\) since the slope of \(X\) lies between the endpoint derivatives.
Applying the affine functional \(b\) to the same secant and using \(b(h_x)=F_x+(a-1)\delta_x\) yields the last line of (7).
The supporting line of slope \(J(a)\) puts the two adjacent slopes on opposite sides of \(J(a)\), allowing equality.
In the same convex combination the error from the factor \(x-R\) is at most the corresponding increment of \(F\) in absolute value.
Continuity thus gives both required limits without differentiating \(\delta_R\).
Adding the positive part of \(b\) preserves the density and gives feasible weights tending to the infimum.

### The two costs at finite power

The upper bound in (7a) for the height follows pointwise from \(g\ge f\) and the norm estimate.
In the reverse direction irreducibility and \(P\nmid Q\) make \(v\) continuous even at circle roots.
Using reversal padded to \(N=nD\) gives the exterior factor \(|\alpha|^N\), so summing the evaluation bounds gives
\[
 0\le \log|\operatorname{Res}(P,Q)|\le nd\left(a\mu+\int v\,d\sigma\right).
\]
Each boundary logarithm loses at most \(at/2\) under \(T_t\) after its own normalization, as constant and monomial factors have no loss and the reflected mass is bounded by the degree.
Positivity gives \(T_tv\) at least the maximum of the two smoothed functions.
Thus \(g=T_\tau v+a\tau/2\) majorizes \(v\) and has \(2\mathcal Dg\le a\) by applying \(T_\tau\) before taking the difference limit.
The norm of the same numerator is at most one, and its excess mean costs \(na\tau/2\).
The Poisson bound on the density follows from convolution with the earlier probability at \(u>0\).
Letting \(u\downarrow0\) and taking \(\tau=d/N\) costs exactly \(1/2\) and gives the cap \(1+2N\).
Letting \(\tau\downarrow0\) without the cap proves equality, also for the unit resultant minimum.

### Uniform interpolation and integral rounding

Poisson smoothing in (8) costs at most \(D/(2N)=1/(2n)\) pointwise before compensation, so the resulting weight dominates the original and \(b\) cannot increase.
The gradient bound \(O(DN)\) limits the change of the harmonic extension over distances \(O(N^{-2})\) to \(O(1)\).
Exterior reflection at that scale also costs only \(O(1)\) in the logarithm since \(d\le N\).
This proves (9) by the small disk argument, including a root at its center.
For \(1\le m<n\) the symmetric quantiles have count discrepancy at most one.
The kernel variation is at most \(2\log(4mDN)\) and its radial change has \(L^1\) norm at most \(1/(mDN)\) by the one-sided bound and zero mean.
Since \(mD\le N\) and the density is \(O(N)\), both errors in (10) are \(O(\log(2N))\) with absolute constants.
Harmonic continuation is valid because the unreversed product has no zeros in the closed disk.
Reversal handles exterior evaluation, and \(m=0\) has zero error.

Let \(v\) now count nonreal conjugate pairs.
The unscaled widths in (11) have product \(\Delta\) by the derivative product, \(\sum_\alpha(L_\alpha+\beta)=0\) and \(\sum_\alpha\log^+|\alpha|=\mu\).
The body with radii multiplied by three has volume \(2^{d-2v}\pi^v3^d\Delta>2^d\,2^{-v}\sqrt\Delta\), including \(d=1\).
The half-body argument gives a nonzero class, whose multiples by the power basis are a real basis since the rational algebra is a field.
For the integral basis choice the monic quotient is a full order and doubling one logarithmic coordinate per complex pair puts the target in the sum-zero hyperplane.
The unit lattice has bounded covering radius there for fixed \(P\), including dimension zero.
Absorbing the fixed positive widths costs a constant depending only on \(P\).

The interpolated remainder is integral by equality at the \(d\) distinct roots.
In (12) the derivative cancels, the powers \(\alpha^j\) use at most the reserved factor \(\max(1,|\alpha|)^d\), and the residual exponential is \(e^{\mu+(k-1)\beta}\le e^\mu\).
At level \(l\), \(lD\le kD-(k-l)d\) preserves the degree bound and rounding in the real basis suffices for integral remainders.
The remaining quotient has degree \(<k(D-d)\) and is zero for \(D=d\).
Each correction occurs once on reversing the divisions and multiplication by \(P\) between levels costs at most one.
The final correction has norm contribution at most \(N/2\), and there are at most \(N+1\) terms.
The prescribed residue class has nonzero field norm, of absolute value one for units.
In the unit case matching remainders successively generates the full module including the final \(n(D-d)\) monomials times \(P^n\).
The count is \(nD\), proving the basis assertion.
Taking logarithms gives (1) with absolute logarithmic coefficient and the stated distinction in the additive constants.

### Degree scales and shrinking records

Both Fourier signs yield energy \(V(r^2)/(2d)\).
For the off-diagonal pairs the reflected distance estimate applies also to mixed interior and exterior roots.
The damping loss is \(d(d-1)(-\log r)\le d\), and the diagonal bound divided by \(d\) is at most \(\log(d(R+1))+O(1)\).
This gives (13) and hence (2) by maximizing the positive logarithm divided by its argument after rescaling.
Without circle roots the bounded Poisson mixture makes \(f\) admissible for large \(R\), and \(X_R\le E(f)\) for every \(R\).
With circle roots exactly \(s\) diagonal factors vanish at \(t=1\).
The smoothed probability at \(t=e^{-2/R}\) meets the dual cap and contributes \((2V(t)-V(t^2))/d\) to the lower bound for \(2X_R\).
The matching logarithmic estimates and concavity give \(R\delta_R=O_P(1)\) for \(R\ge2\).
The upper bound for \(F_R\) discards a nonnegative term, while \(R=M_P e^{ad\mu/s}\) keeps \(a/R\) bounded uniformly in \(a\ge1\).
Increasing \(M_P\) gives the claimed positive lower bound and proves (3).
At fixed \(P\), (1) allows \(\log D=o(n)\), and arbitrarily large fixed \(D\) followed by \(n\to\infty\) suffices for the unrestricted infimum.

On shrinking strict records the constant term is eventually one, and the relative norm argument in v35 excludes every power degree drop.
The Taylor expansion is integral and the sum of the negative logarithms of the interior root moduli with pole multiplicity is \(n\mu\) by the unit constant term.
No root cancels or is torsion.
The selector \(\sigma(t)=\mathbf1_{t<0}\) in C147 v290 (3) therefore retains one copy of \(P\) regardless of \(n\), proving (14).
At \(R=2a\) the expression \(2E(h_{2a})+a\delta_{2a}\) dominates \(X_a\), so the lower bound at fixed \(a\) follows by comparison with \(X_2\).
In the large degree range (2) gives \(nJ(a)=O(1)\) since \(\Delta\ge1\).
Thus (14) forces the logarithmic lower bound for the difference when \(n\mu=o(\log(1/\mu))\).
The capped infimum in (7a) can be approached within a fixed additive constant, negligible on this scale, proving the equivalence of the two small-cost conditions with the proposed improvement.
The degree lower bound in v186 leaves the logarithmic error too large.
For \(n=1\) the integral first remainder already equals the lift.
The covering asymptotic in C936 concerns every translate together and gives no such obstruction for a specified translate.
These implications leave the unrestricted gap open.

### Sources and limits

I found the source identifications adequate for the uses checked.
I used the recorded source inspections for Deninger's total logarithmic measure, Conrad's theorem for arbitrary orders and Smyth's strict reciprocity threshold without re-auditing the original proofs.
The strict volume argument is proved locally with the attribution in C147 v227.
The mathematical texts before assessment of the nine cited Claims, with one final LF, reproduced the digests of the respective selected reviews below.
I checked the cited applications and used the earlier findings at their recorded scopes without repeating the underlying determinant and order-selection proofs.
The signed comparison in v210 provides context and imposes no extra arithmetic hypotheses on (1).
I did not inspect development discussions, the draft or strategy, or assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v213.md#origin) | Mathematical comparisons, role of the degree and limit of the uniform estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v213.md#statement) | All hypotheses, minima, constants, quantifiers and conclusions (1) through (3). |
| [Finding](#finding) | [Lower bound and optimization](../../claims/Yin_C_G0933_v213.md#dual) | Span, resultant, normalization of the reflected measure, (4) and (5), and necessity in (6). |
| [Finding](#finding) | [Two adjacent penalties](../../claims/Yin_C_G0933_v213.md#secant) | Both cases of (6), the contact inequality, bounded densities, (7) and the limiting convex combination. |
| [Finding](#finding) | [Finite cost](../../claims/Yin_C_G0933_v213.md#finite) | Both minima in (7a), separate nonnegativity, smoothing at every degree and the capped approximation. |
| [Finding](#finding) | [Regular weights](../../claims/Yin_C_G0933_v213.md#smooth) | Feasibility, (8) through (10), root evaluation and absolute error constants. |
| [Finding](#finding) | [Balancing](../../claims/Yin_C_G0933_v213.md#lifts) | Both choices in (11), interpolation, degree, residue classes and constants in (12). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0933_v213.md#round) | Each division, the final quotient, all three upper bounds and basis generation. |
| [Finding](#finding) | [Degree dependence](../../claims/Yin_C_G0933_v213.md#scales) | Growth bound (13), discriminant saving, both branches of (3) and unrestricted limit. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v213.md#limits) | Pole mass, (14), both degree ranges, sufficient subsequence criterion and covering comparison. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0933_v210.md#growth) | Earlier lower bound involving the degree budget under its arithmetic hypotheses. |
| [Finding](#finding) | [Reflected roots](../../claims/Yin_C_G0933_v210.md#statement) | Unnormalized root measure after removing zero roots and extracting the leading coefficient. |
| [Finding](#finding) | [Obstacle data](../../claims/Yin_C_G0933_v212.md#statement) | Penalty, objective, densities and normalization of the parameters. |
| [Finding](#finding) | [Density and contact](../../claims/Yin_C_G0933_v212.md#contact) | Fourier representation, Poisson means, saturation and pairing with the logarithm. |
| [Finding](#finding) | [Ordering](../../claims/Yin_C_G0933_v212.md#least) | Pointwise comparison of the minimizing majorants for ordered penalties. |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_G0933_v212.md#mixed) | Inequality (5) at order zero for all nonmultiples with the actual span. |
| [Finding](#finding) | [Penalty derivative and duality](../../claims/Yin_C_G0933_v212.md#derivative) | Continuous derivative and both signs of the Fourier sum in (6). |
| [Finding](#finding) | [Record cost](../../claims/Yin_C_G0933_v212.md#records) | Fixed penalty two in (7) under reciprocal and power degree assumptions. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0933_v211.md#evaluation) | Maximum principle with the larger degree and continuous boundary data. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_G0933_v211.md#envelope) | Symmetric sampling, variation, radial error, continuation and reversal with the new radius. |
| [Finding](#finding) | [Unit interpolation](../../claims/Yin_C_G0933_v211.md#lifts) | Full order, weighted logarithmic coordinates and real interpolation. |
| [Finding](#finding) | [Residue correction](../../claims/Yin_C_G0933_v211.md#rounding) | Successive correction, changes for a sublattice and the additional final quotient. |
| [Finding](#finding) | [Evaluation lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Monic covolume and strict volume step of (7)–(8) before rounding arbitrary translates. |
| [Finding](#finding) | [Reflected distances](../../claims/Yin_C_G0345_v1020.md#energy) | Pair inequality and damping for variable radius in (13). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, descent, reciprocity, degree preservation and equivalence to failure of the gap. |
| [Finding](#finding) | [Primitive selection](../../claims/Yin_C_G0147_v290.md#selection) | Normalization and use of nontorsion points. |
| [Finding](#finding) | [Order bound](../../claims/Yin_C_G0147_v290.md#partners) | Unrestricted degrees and one copy at each negative order in (3). |
| [Finding](#finding) | [Degree lower bound](../../claims/Yin_C_G0933_v186.md#statement) | Both sides of (1) on shrinking records. |
| [Finding](#finding) | [Volume comparison](../../claims/Yin_C_G0936_v1.md#statement) | Denominator one and the monomial directions. |
| [Finding](#finding) | [All translates](../../claims/Yin_C_G0936_v1.md#covering) | Worst-case asymptotic and its limitation for a prescribed class. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the conditional gap criterion only. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms and the root formula with circle roots. |
| [Finding](#finding) | [Conrad](../literature/Con26/Yin_U002.md#con26-u002) | Section 3, pages 3–7, full orders, complex weights and cocompactness. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2, attribution for the strict volume argument. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169, strict threshold in the strict record reduction. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | Obstacle minimization, duality and the determinant comparison in v212. |
| [Finding](#finding) | [R2516](Yin_R_G2516_v1.md#finding) | Evaluation, quantile argument and integral basis construction at the original degree. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | Root representation and scope of the signed comparison. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Lattice covolume and strict volume argument. |
| [Finding](#finding) | [R2509](Yin_R_G2509_v1.md#finding) | Reflected pair estimate and discriminant normalization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Reduction to strict records and the relative norm argument. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Uniform order selection bound for arbitrary integral pairs. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | Lower and upper determinant estimates in v186 (1). |
| [Finding](#finding) | [R2113](Yin_R_G2113_v1.md#finding) | Volume and the monomial covering asymptotic. |
