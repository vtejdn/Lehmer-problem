---
author: Yin
---

# Spectral concentration of second-order theta constants on reciprocal orders

<a id="finding"></a>
## Independent finding on C926 v56

At 2026-12-16T02:31 UTC I found the full [statement](../../claims/Yin_C_G0926_v56.md#statement) and argument through (25), including the [even-index example](../../claims/Yin_C_G0926_v56.md#control), mathematically supported.
The exponential upper bounds hold for every specified unit, including on reducible squarefree inputs.
The lower bounds on strict records are hypotheses.
The example disproves the extension of (23) to the larger class preserving all power degrees.
It establishes neither (25) on strict records nor a resolution of Lehmer's problem.

Sheng Yin is the human record author.
I reviewed as a separately assigned Codex agent outside proof development and repair, without collaborator dialogue, development notes or an author defense.
Before inspection I verified the working file of 51,661 bytes, lines 1–863, SHA-256 `A7E875C9E85A7F54C7B8AF653E6326DCFB1E4893AB6F7C889A599EF9067FC291`.
This finding covers that revision before any assessment append.
I used the assignment, current rules, contracts and allocation, then the candidate, mathematical dependencies and source evidence.
The candidate and some inputs themselves identify earlier reviews.
I formed my first findings before opening the earlier project findings, then compared the applicable decisions, arguments, relationships and bindings.
I found no local erratum file.
This review makes no assessment selection, Task completion judgment or claim of machine verification.

### Arithmetic and Euclidean coordinates

The reciprocal recurrence is triangular with unit diagonal, including the independent middle coefficient.
Each trace root contributes two distinct inverse roots since the endpoints are excluded, and distinct traces give disjoint pairs.
Thus the hypotheses are equivalent to squarefreeness in the indicated monic reciprocal class.
Each pair contributes a total positive part of size \(\ell_\sigma\) to \(\mu\) and \(2\ell_\sigma^2\) to the square sum, with both nonreal trace maps counted.
For \(h>0\) this gives \(2\le q\) and \(hq\le2\mu\).

The top coefficient pairing has unit antidiagonal before twisting.
Multiplication by a unit is integrally invertible and self-adjoint for that pairing, so \(B\) is unimodular and \(BT\) is symmetric.
Interpolation gives precisely \(u_\sigma/S'(x_\sigma)\).
Sending \(t\) to \(\alpha+\alpha^{-1}\) and \(\xi\) to \(\alpha\) in the quadratic presentation has inverse \(\alpha\mapsto\xi\), and monic division gives the two free summands over \(R\).
In \(\alpha B^{-1}p-q\) coordinates multiplication gives \((MB^{-1}p-Bq,B^{-1}p)\), agreeing with all three symplectic factors in (7).
No integral splitting into fields or coprimality after reduction is needed.
The last column of \(B^{-1}M=T\) recovers every free trace coefficient up to sign, giving rank \(g\) on C910 v16's perturbations.
This concerns the original observation only.

For the real dual norm, pairing the vector \(2\overline{c_\sigma a_\sigma}/(|c_\sigma|b_\sigma)\) against the evaluation column of a real vector in the \(Y\) metric yields the required real functional.
Its squared norm gives the factor \(2|c_\sigma|/b_\sigma\).
Completing the two squares gives (9), with the coordinates \(w_\sigma-\lambda q_\sigma\) scaled by \(\lambda^{-1}\).
The equal conjugate weights turn conjugate coordinates into one real rotation and dilation plane per pair.
A neutral real trace gives two zero logarithms, an exterior real trace gives opposite logarithms, and a nonreal trace pair gives each opposite logarithm twice.
This proves normality in the stated metric and accounts for all \(2g\) real dimensions.

### The forward transformation and its phase

The current C926 v5 periodization follows by unfolding the Gaussian Fourier coefficients in the real span.
On \(D^{1/2}\mathbb Z^g\) the dual change is \(D^{-1/2}\) and the volume is \(\sqrt{\det D}\), giving (10).
Polynomial lattice counting and positive lower eigenvalue bounds on compact sets justify summation, products and differentiation.
The centered log Hessian is \(4\pi^2\operatorname{Cov}-2\pi I\preceq0\) by the nonnegative dual coefficients, giving the required normalized covariance bound.

The bijection \((m,n)\mapsto(m+n,m-n)\) onto equal-parity pairs gives the cross term \(2\pi\mathrm i m^tXn\).
The shift \(-Xn\) with precision \(D^{-1}\) then gives exactly (11), including the inverse square root of the determinant and strict positivity.
At \(Z\), removing \(C_{ss}\) leaves the sign \((-1)^{n^tMs+n^tMn}\) for \(a=s+2n\).
Translation by \(M\) instead multiplies the column by \(C^2\).
Inversion at \(\mathrm iD\) uses precision \(2D^{-1}\) and shift \(s/2\), giving the factor \(2^{-g/2}\sqrt{\det D}\) against the unnormalized sign matrix.
Continuation along \(\mathrm iD+zX\) is valid on the connected strip of positivity.
The branch of \(\mathfrak d\) is fixed on the imaginary locus.
The integral basis change permutes row labels by \(B\) modulo two, giving \(F_B\) with orthonormal rows and \(K=CF_BC\) symmetric unitary.
Thus the forward factor in (12) is exact.
Since \(j(A,\tau)=\det(B^{-1}\tau)\), its square identity introduces no additional square root of \(\det B\).

The positive form on the graph proves invertibility of the lower block and the imaginary-part law.
Fixing \(\mathrm i I\) is equivalent to commuting with \(J\), hence to orthogonality for a real symplectic matrix, giving the metric transport in (15).
The relation \(HJ=-JH\) permits the orthonormal symplectic pairs \(e,-Je\), including on the kernel.
Commutation of the polar factors gives (13) with constant \(j(G,\cdot)\).
All intermediate graphs exist because the diagonal imaginary parts are \(e^{2x\ell_\sigma}\cos(2y\ell_\sigma)>0\) in the open strip.
The normalized holomorphic root of \(j_z\) therefore exists.
The multiplier of \(K\) has constant square of modulus one, so evaluation at zero fixes its sign throughout the strip.

The real evaluation congruence divides \(\mathfrak d\) by \(|\det L|\) and conjugates the normalized displacement by equal orthogonal blocks, preserving \(j_z\) and its chosen root.
It preserves the argument of the quotient in (14).
For a real trace with \(|x_\sigma|<2\) the block is orthogonal and the scalar root contributes \(-\operatorname{sgn}(c_\sigma)\arcsin(x_\sigma/2)/2\).
For a real trace with \(|x_\sigma|>2\), write \(\epsilon=\operatorname{sgn}(c_\sigma x_\sigma)\).
The positive polar factor has off-diagonal \(\epsilon\sinh\ell_\sigma\).
Along the real segment \(j_z=\cosh(z\ell_\sigma)+\mathrm i\epsilon\sinh(z\ell_\sigma)\) stays in the right half-plane.
So does \(-\mathrm iZ'=|c_\sigma|(-\mathrm i\epsilon)j_1\) at the endpoint, giving the difference of half-arguments \(-\epsilon\pi/4\).

For a nonreal pair the \(\sqrt2\) scaling gives \(Y'=y_0I\) and opposite eigenvalues of \(X'\), so the determinant of \(-\mathrm iZ'\) stays positive as \(X'\) is scaled from zero.
Both \(B'\) and \(X'\) anticommute with \(J_2\), making the two diagonal blocks of the displayed \(A_0\) commute with \(J_2\) and the other blocks anticommute.
The symmetry by the orthogonal \(R_2\) passes to \(A_0^t A_0\) and \(E(z)\).
For real \(z\), conjugating \(d_z+\mathrm i c_z\) by \(J_2\) gives its complex conjugate.
The determinant starts at one and cannot vanish, so its continued root also contributes zero argument.
Block roots multiply by their common normalizations, proving \(\eta=\rho_u\) with no projective ambiguity.
For \(h=0\) the displacement is constant and (14) gives the claimed eigenvector.

### Strip growth, localization and constants

Multiplying \(\sqrt{\det\Im Z(z)}\) by \(|j_z|=e^{-\mu x}|j(V_0,\tau_0(z))|\) leaves \(\sqrt{\det Y}\prod_\sigma\sqrt{\cos(2y\ell_\sigma)}\).
The lattice left in (15) has the real change \(D(-x)\) before the complex-direction metric.
After discarding the orthogonal factor of a real deformation of absolute determinant one, write its positive factor as \(e^D\).
The derivative along \(e^{tD}\) of the log mass is \(-\operatorname{tr}(D\mathcal C_t)\) with \(0\preceq\mathcal C_t\preceq I\).
Since \(\operatorname{tr}D=0\), the absolute change is bounded by the sum of the positive log singular values.
The commuting orthogonal part of the lattice automorphism gives period one for the mass before the second change, hence cost at most \(\mu/2\).
For \(s=\sin(2y\ell_\sigma)\), \(c=\cos(2y\ell_\sigma)\), the largest squared singular value of the remaining block is \((1+|s|)/c\).
Its square root times \(c^{-1/2}\) equals \((1-|s|)^{-1/2}\), yielding (16) with no cost at neutral indices.

Removing the multiplier on each eigenspace gives a periodic holomorphic function with a Laurent expansion on the annulus in \(e^{2\pi\mathrm i z}\).
Compact subannuli give absolute convergence on smaller strips.
Orthogonality in the real period within each eigenspace and orthogonality between eigenspaces give the averaged \(\cosh(2y\nu)\) weights.
Weighted Cauchy–Schwarz at zero yields (17).
The absolute frequencies form two lists starting at \(d_\lambda\) and \(2\pi-d_\lambda\) with step \(2\pi\), counting both nearest terms at \(\pi\).
Bounding the reciprocal hyperbolic cosine by \(2e^{-2y|\nu|}\) gives exactly the factor \(4/(1-e^{-4\pi y})\) in (4).

Convexity and the stated Taylor bounds give \(-\log(1-\sin t)\le2t\) on \([0,1]\).
At \(y=1/(2h)\) the log product costs at most \(\mu/h\), and the prefactor after taking square roots is at most \(2e^{3/40}/\sqrt{1-1/16}<3\).
Also \((\pi/4-3/10)/2>1/10\).
At \(y=1/(2\mu)\) the log product costs at most one.
The maximum of \(d^2e^{-d/\mu}\) is \(4\mu^2e^{-2}\), giving the coefficient \(16e^{-1+\mu/2}/(1-e^{-2\pi/\mu})<8\) by the stated estimates.
Both choices are inside the strip.
For fixed \(0<a<\pi/4\), the chord on \([0,2a]\) gives \(h\log B(a/h)\le h\mu/2+b(2a)\mu/2\to0\).
The remaining geometric prefactor has vanishing scaled logarithm.
Taking the upper limit before \(a\uparrow\pi/4\) proves (6) uniformly over units, including zero leakage.

### Powers and coordinate tests

Conjugation by \(F_B\) exchanges shifts and signs with the two indicated changes of label.
The phase ratio for \(C^2\) is \(\mathrm i^{a^tMa}(-1)^{s^tMa}\), unchanged by lifting modulo two.
This gives \(\bar A\) on labels in the order \((b,a)\).
At power \(o\) the residual factors square to one because the squares of the labeled operators are scalar.
Thus \(U^{2o}\) commutes with every sign and shift and is scalar.
Its modulus-one scalar in \(2^{-go}\mathbb Z[\mathrm i]\) is a fourth root of unity by successive reduction of the norm equation modulo four, proving \(K^{8o}=I\).

The recurrence for \(\alpha^{j+1}\) gives \(\bar Q_j(\bar T)\bar B^{-1}b\) as the shift label of the transported sign.
The diagonal entry of the transported coordinate projector is \(2^{-g}\) times a character sum over the kernel of this map.
Cancellation of the gcd in the polynomial divisibility condition gives kernel dimension \(k_j\) even with repeated factors.
Consequently the nonzero squared entries are \(2^{k_j-g}\), unchanged by diagonal conjugation.
The Hilbert–Schmidt bound on each compressed power and adjunction give the refined sum in (18).
Indeed \(2\sum_{j=1}^{L-1}2^{(j-1)/2}\le4\,2^{L/2}\).
Each coefficient of \(H_LH_L^*\) in the indicated power sum is at most \(L\).
The geometric inverse has \(\|H_L^{-1}v_u\|^2\le (L^{-2}+8\mu^2)/(1-e^{-1})^2\) by \(a^L\le e^{-1}\) and the unitary norm identity.
Multiplication gives (18), including \(L=1\).
The stated floor choice gives \(L^{-1}\le2\max(1/b,\mu)\), \(L\mu^2\le\mu\) and \(m2^{(L-g)/2}\le1\).
For nonempty sets of size \(o(2^{g/2})\), \(b\to\infty\), and the empty case is immediate.

The same entry bound controls the normalized trace moment for every fixed nonzero exponent, also for negative powers by conjugation.
The kernel of length \(L\) thus averages to \(1+o(1)\) uniformly in the center.
Its maximum \(L\) and off-arc bound \(b<1\) give the asserted eventual fraction \((1-b)/(2L)\).
The real and imaginary parts of \(K\) commute by symmetry and unitarity, so real amplitudes alone allow an eigenvector in that arc.

For nonzero \(\Pi_I\), maximizing a diagonal functional on the indicated density matrices gives the compression eigenvalue.
The closest Euclidean pair separates their diagonals from the translated zero-sum ball of radius \(2a\) in \(\ell^1\).
Normalizing the nonconstant separating vector to range \([0,1]\) costs exactly \(a\) on that ball, which has no coordinate positivity constraint.
This proves the reverse distance inequality in (20).
Reality of the projection permits maximization over real unit vectors and all independent signs, including arbitrary signs at zero entries.
The normalized projection gives the half-\(\ell^1\) bound by Cauchy–Schwarz on the sum and difference.
A vanishing projection of a given vector costs one, and for \(\Pi_I=0\) the choice \(W=I_V\) gives \(D_u=E_u=L_u=1\).

A square twist preserves the real signs of \(c_\sigma\) and changes the metric by the same integral congruence as the pairing.
The representative change in \(C\) contributes only diagonal signs, so the common signed permutation transports the three tests.
Bounded log boxes have finite preimage by invertible real evaluation, giving both a finite kernel and finitely many representatives modulo the span over the integers of a maximal independent subset of the image.
This proves finiteness of squareclasses for each order, including reducible ones.
Congruence modulo \(4R\) instead fixes \(U\).
Conjugating the first vector at \(\bar z\) in (21) gives a holomorphic pairing with the ratio of the two multipliers.
Its modulus on either horizontal line is at most \(B(y)\).
Integrating nonnegative frequencies below and negative ones above gives the two geometric sums in (21), including \(\Delta=0,\pi\).
The same order of limits as in (6) gives \(-\pi\Delta_0/4\) as an upper rate when separation is supplied.
With no real traces the center is always one.

### Records and the scope of the obstruction

Finitely many projection choices and unit squareclasses suffice for the extrema in (22).
For the minimum over arcs in a diagonal lower certificate the unit precedes the choice of arc and the witness may follow it.
Every test is bounded above by \(L_{\rm c}\).
Under zero infimum the bound \(2\binom rj\) for the absolute coefficients at measure at most two gives attained minima through each degree and forces unbounded least attaining degrees.
Below \(\log 2\) in logarithmic units the leading sign can be normalized to one, constants are excluded, removal of zero roots preserves measure and additivity excludes reducibility at the least degree.
The root product then forces unit constant term in absolute value.
Smyth applies eventually at the strict multiplicative threshold, giving reciprocity and hence even degree without either endpoint.
For \(F=\mathbb Q(\alpha^j)\) and \(K_\alpha=\mathbb Q(\alpha)\), the relative norm \(v\) has \(v^j=\alpha^{j[K_\alpha:F]}\).
An expanding conjugate therefore persists, while summing positive log parts along extension fibers and removing repetitions gives \(0<m(v)\le\mu\).
Strictness excludes every proper such field.

On the resulting sequence (23) would force \((\pi/4-\mu)/2\le\mu(\log 3+2D)\), and a fixed positive mass on sets with the stated growing deficit contradicts (18).
Equation (6) gives an upper limit at most \(-\pi^2/16\) for each scaled log test.
The reverse implication for the universal condition (24) uses vacuity under a gap.
Negating (23) requires arbitrarily large degrees for every positive \(D\), with strict failure for every unit, on some possibly unit-dependent arc for \(J_*\) and on the prescribed arc for \(J_{\rm c}\).
It requires no decay of \(\mu\).

For the second family of v54, the increasing hyperbolic product at \(t=c\log N/N\) is asymptotic to \(cN^{c-1}\log N\).
Equality in the first exterior reverse triangle inequality requires the positive real ray.
The positive exterior root is therefore uniquely maximal in modulus.
Any collision of powered conjugates could be transported to this root by a field automorphism, so all power degrees are preserved.
The specialization row \((N-1,N)\) has shortest integral relation of sup norm \(N\).
Only the integral for the fixed Laurent polynomial \(F(x,y)=y+y^{-1}-1-x-x^{-1}\) and its strict comparison transfer from C345 v306.
The quadratic Jensen fiber is positive exactly for \(\cos t>1/2\), and concavity gives \(3m(F)\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))<3\log\theta\).
Here \(13/10<\theta<4/3<e^{3/10}\) by the cubic and the exponential series.
Thus Smyth applies eventually even to the selected positive factor.

For even \(N\) the substitution \(-z^2\) gives the fixed pair \(z^2+1,z\) at exponent \(2N-1\).
Each nonzero root has two preimages with half its radial logarithm and unchanged multiplicity.
The square sum halves and the total logarithmic measure is preserved.
The pole cutoff and sector count in C879 give square and absolute cube sums \(O(N^{-1})\) and \(O(N^{-2})\).
Additivity supplies a monic rational irreducible factor \(f\) of \(R_N(-z^2)\) with \(m(f)>0\).
Write \(u_i\) for the logarithms of the moduli of its roots.
The unit bound \(d\sum u_i^2\ge1/10\) at its own degree \(d=O(N)\) and \((\sum u_i^2)^2\le2m(f)\sum |u_i|^3\) give the fixed positive floor.
This requires no irreducibility of either composite.
Thus \(h\asymp(\log N)/N\), \(hq=O(1/\log N)\) and bounded-degree finiteness forces degrees tending to infinity.
For each fixed \(D>0\), \(h\log3+Dhq\to0\) while \((\pi/4-\mu)/2\) stays bounded below by a positive constant.
This yields strict failure even for \(L_{\rm c}\) on \(\mathcal A\), where degree preservation replaces the whole record condition.
Under zero infimum the measure floor would exclude late members from \(\mathcal R\).

### Source and review limits

I found the direct source uses supported.
I inspected the retained 33-page DPvG09 preprint, arXiv:0804.3769v2 of 5 May 2008, at the pages bound below.
The zero lower characteristic and argument \(2\tau\) give the specified parity series.
Appendix B.1 leaves a common scalar, B.2 evaluates an inverse translation, and the sign in §1.6 uses the shifted label, differing from the input-label sign by \((-1)^{a^tb}\).
Only the conventions and method are used.
The preceding checks fix the forward scalar and order of operators directly.

I checked the following standard references for attribution to the analytic steps.
Nat26 gives [Poisson summation in one variable](https://dlmf.nist.gov/1.8#E14) for the smooth integrable Gaussian with integrable second derivative, the [Laurent expansion and coefficients](https://dlmf.nist.gov/1.10#E6) on an open annulus and the [Fejér kernel](https://dlmf.nist.gov/1.15#E15) with index \(L-1\).
The full lattice calculation uses the current v5 proof.
Its first 308 lines match the prefix digest reported by R1998, beginning `67FD4CEFA0D93383`, and differ from R1584's reviewed digest.
I use R1584 only for historical comparison.
R1998 predates the Hir10 attribution and corrected C879 locator in v54.
I checked the present arguments and locators directly at the used scopes.
The first 526 lines of C917 v225 match R1940's reviewed digest.

I accept the strict Smy71 threshold and qualitative specialization at the checked statement and application level.
Den09 restates Lawton, and published BGMP24 Theorem 3.1 covers this row including torus zeros independently of the questioned effective constant in §4.
Hir10 identifies the polynomial.
Con26 supplies attribution for the field case, counting one pair per complex place as clarified in Con26-U002.
I used R1086 for the established Part A input to C879 at the unit normalization checked above.
I did not re-audit all ancestor arguments or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0926_v56.md#origin) | Task scope, earlier comparisons and identification of the theta source. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v56.md#statement) | Whole reciprocal class, squarefreeness, total measure, logarithmic house and square sum. |
| [Finding](#finding) | [Theta data](../../claims/Yin_C_G0926_v56.md#data) | All definitions and normalizations in (1)–(3), sign conventions, unitarity and real amplitudes. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0926_v56.md#estimates) | Zero house logarithm, (4)–(6), uniformity, coordinate and converse claims. |
| [Finding](#finding) | [Original order](../../claims/Yin_C_G0926_v56.md#proof) | Integral pairing, interpolation, (7), quadratic presentation and full observation rank. |
| [Finding](#finding) | [Metric](../../claims/Yin_C_G0926_v56.md#metric) | Dual norm, (8)–(9), normality and trace multiplicities in all signatures. |
| [Finding](#finding) | [Gaussian transformations](../../claims/Yin_C_G0926_v56.md#generators) | Graph action, (10)–(12), nonvanishing, translation, basis change and inversion branch. |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_G0926_v56.md#strip) | Polar decomposition, symplectic basis, strip, cocycle and constant multiplier (13)–(14). |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0926_v56.md#phase) | Congruence, real elliptic and hyperbolic blocks, complex pairs, square root signs and neutral case. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0926_v56.md#norm) | Cancellation in (15), lattice transformations, period and singular value costs in (16). |
| [Finding](#finding) | [Spectral estimate](../../claims/Yin_C_G0926_v56.md#spectrum) | Laurent coefficients, (17), both frequency tails, all constants and the order of limits. |
| [Finding](#finding) | [Coordinate setup](../../claims/Yin_C_G0926_v56.md#coordinates) | Recurrence and reduction on the original module. |
| [Finding](#finding) | [Finite powers](../../claims/Yin_C_G0926_v56.md#powers) | Heisenberg phases, order bound, subgroup character, gcd with multiplicity and exact entry sizes. |
| [Finding](#finding) | [Coordinate mass](../../claims/Yin_C_G0926_v56.md#smallsets) | Both versions of (18), endpoint cases, floor choice and uniform little-o conclusion. |
| [Finding](#finding) | [Eigenangles](../../claims/Yin_C_G0926_v56.md#phase-only) | Trace bound, uniform arc multiplicity and real orthonormal eigenbasis. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0926_v56.md#separation) | All of (19)–(20), compact separation, extremal signs and zero projections. |
| [Finding](#finding) | [Square twists](../../claims/Yin_C_G0926_v56.md#twists) | Signed permutations, invariance, finite squareclasses and the reducible case. |
| [Finding](#finding) | [Two units](../../claims/Yin_C_G0926_v56.md#pairs) | Common operator modulo four, holomorphic pairing, (21), separated limit and its hypothesis. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0926_v56.md#inverse) | All six extrema, (22)–(25), set condition, unrestricted reduction, logical directions and exceptions. |
| [Finding](#finding) | [Larger class](../../claims/Yin_C_G0926_v56.md#control) | Even indices, selected minimal polynomial, positive floor, growing degrees and strict failure on the larger class. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G0926_v56.md#sources) | Edition, conventions, external statements, project arguments, review reuse and limits. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and scope of the two alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and required uniformity, without completion review. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the deficient-rank comparison, without using the perturbation theorem. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and rank convention only. |
| [Finding](#finding) | [C883 v22](../../claims/Yin_C_G0883_v22.md#shears) | Top coefficient pairing and self-adjoint multiplication before the unit twist. |
| [Finding](#finding) | [C926 v6](../../claims/Yin_C_G0926_v6.md#metrics) | Quadratic decomposition and conjugate coordinates in the field case only. |
| [Finding](#finding) | [C883 v3](../../claims/Yin_C_G0883_v3.md#cyclic-homology) | Cyclic quotient gcd calculation as a comparison only. |
| [Finding](#finding) | [C926 v11](../../claims/Yin_C_G0926_v11.md#statement) | Prior finite Fourier examples as context only. |
| [Finding](#finding) | [C926 v5 conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Width one, dual, real span and covariance scale. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Actual periodization, derivatives and centered covariance bound on full lattices. |
| [Finding](#finding) | [C926 v5 selection](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Identification of the selected Gaussian proof and its earlier review. |
| [Finding](#finding) | [C589 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional Gaussian integral, phase and scaling in the proof of (6). |
| [Finding](#finding) | [C914 periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Fundamental-cell unfolding only. |
| [Finding](#finding) | [C926 v54 conventions](../../claims/Yin_C_G0926_v54.md#statement) | Total measure, square sum and conversion of \(r\) to \(q\). |
| [Finding](#finding) | [C926 v54 estimates](../../claims/Yin_C_G0926_v54.md#estimates) | Earlier angular estimate as comparison only. |
| [Finding](#finding) | [C926 v54 mass](../../claims/Yin_C_G0926_v54.md#proof) | Covariance derivative, commuting lattice isometry and half-period bound. |
| [Finding](#finding) | [C926 v54 frequencies](../../claims/Yin_C_G0926_v54.md#contour) | Two contour directions and summation method only. |
| [Finding](#finding) | [C926 v54 second family](../../claims/Yin_C_G0926_v54.md#families) | Precise class and eventual estimates for even indices. |
| [Finding](#finding) | [C926 v54 maximal root](../../claims/Yin_C_G0926_v54.md#counterfamily) | Equation (21), asymptotics, strict maximality and power degrees. |
| [Finding](#finding) | [C926 v54 specialization](../../claims/Yin_C_G0926_v54.md#specialization) | Primitive row, strict ceiling and selected-factor reciprocity. |
| [Finding](#finding) | [C926 v54 substitution](../../claims/Yin_C_G0926_v54.md#quadratic) | Parity in (22), all-root estimate (23) and positive factor floor. |
| [Finding](#finding) | [C926 v54 transfer](../../claims/Yin_C_G0926_v54.md#transfer) | Relative norm, original degree and the conditional exclusion of late records. |
| [Finding](#finding) | [C926 v54 sources](../../claims/Yin_C_G0926_v54.md#sources) | Attributions for the Gaussian inputs and the second family only. |
| [Finding](#finding) | [C926 v54 selection](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | Adoption of the relevant interfaces, corrected locator and Hir10 attribution. |
| [Finding](#finding) | [C917 v225](../../claims/Yin_C_G0917_v225.md#criterion) | Strict record convention and whole-polynomial selection only. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Identification of the record reduction and R1940. |
| [Finding](#finding) | [C901 v80 convention](../../claims/Yin_C_G0901_v80.md#statement) | Least attaining degree among all positive measures through that degree. |
| [Finding](#finding) | [C901 v80 records](../../claims/Yin_C_G0901_v80.md#records) | Strict drops under zero infimum only. |
| [Finding](#finding) | [C345 v588 hypotheses](../../claims/Yin_C_G0345_v588.md#statement) | Strict comparison with nontorsion units of lower degree. |
| [Finding](#finding) | [C345 v588 norm](../../claims/Yin_C_G0345_v588.md#norm) | Proper power fields and relative norm only. |
| [Finding](#finding) | [C345 v306 integral](../../claims/Yin_C_G0345_v306.md#limit) | Fixed Laurent integral and strict comparison, excluding the different specialization. |
| [Finding](#finding) | [C879 v1 scope](../../claims/Yin_C_G0879_v1.md#statement) | Fixed rational pair and all sufficiently large exponents. |
| [Finding](#finding) | [C879 radial bound](../../claims/Yin_C_G0879_v1.md#root-moments) | Annulus and logarithmic cutoff at the pole directions. |
| [Finding](#finding) | [C879 sector bound](../../claims/Yin_C_G0879_v1.md#angular-count) | Multiplicity and both unnormalized moments of (2). |
| [Finding](#finding) | [C879 rational factors](../../claims/Yin_C_G0879_v1.md#factor-bounds) | Unit square bound, degree, third moment and measure floor. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | Actual rational degree and square lower bound for nontorsion units. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | Unconditional capacity comparison, integral germ and reciprocal square bound at R1086's scope. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Embedding weights, ordinary norm descent and endpoint alternatives for units. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | Adoption of the unit input used by C879. |
| [Finding](#finding) | [DPvG09 edition](../literature/DPvG09/readme.md#edition) | Preprint identification, projective scope and normalization. |
| [Finding](#finding) | [DPvG09 p. 1](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=1) | Title, authors and arXiv version. |
| [Finding](#finding) | [DPvG09 p. 4](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=4) | Sections 1.4–1.6, fractional action, determinant, doubled argument and group labels. |
| [Finding](#finding) | [DPvG09 p. 5](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=5) | Section 1.6, shift and output-label sign. |
| [Finding](#finding) | [DPvG09 p. 26](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=26) | Appendix A.2, row convention and theta series with zero lower characteristic. |
| [Finding](#finding) | [DPvG09 p. 29](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=29) | Appendix B.1, Fourier signs up to a common scalar. |
| [Finding](#finding) | [DPvG09 p. 30](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=30) | Appendix B.2, inverse substitution for the even diagonal example. |
| [Finding](#finding) | [DPvG09 p. 31](../../literature/pdf/DPvG09--arxiv-v2.pdf#page=31) | Appendix B.3.1, conjugation of labels up to scalar only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, earlier proof inspection and qualification at the coefficient endpoint. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in record selection and in the example. |
| [Finding](#finding) | [Smy71 p. 169](../../literature/pdf/Smy71.pdf#page=1) | Original theorem for algebraic integers other than zero and one. |
| [Finding](#finding) | [Con26 inspection](../literature/Con26/Yin_U002.md#con26-u002) | Order hypothesis, complex pair count and the first-page wording qualification. |
| [Finding](#finding) | [Con26 p. 1](../../literature/pdf/Con26.pdf#page=1) | Theorem 1.1 on finite generation in the number-field case. |
| [Finding](#finding) | [Con26 p. 7](../../literature/pdf/Con26.pdf#page=7) | Bounded logarithmic coordinates in the discreteness argument. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | Jensen, normalized torus integrals and monomial invariance with circle zeros. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U002.md#den09-u002) | Retained edition and scope of the Lawton statement check. |
| [Finding](#finding) | [Den09 specializations](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Relation length in the sup norm and full Laurent limit. |
| [Finding](#finding) | [Den09 p. 12](../../literature/pdf/Den09.pdf#page=12) | Theorem 14 as a restatement of Lawton's theorem. |
| [Finding](#finding) | [BGMP24 inspection](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Published edition and separate effective-constant objection. |
| [Finding](#finding) | [BGMP24 p. 1409](../../literature/pdf/BGMP24.pdf#page=4) | Substitution, kernel length and Theorem 1.1. |
| [Finding](#finding) | [BGMP24 p. 1416](../../literature/pdf/BGMP24.pdf#page=11) | Theorem 3.1 for one row and a fixed nonzero Laurent polynomial. |
| [Finding](#finding) | [Hir10 p. 8](../../literature/pdf/Hir10--arxiv-v2.pdf#page=8) | Primitive parameters and polynomial (4). |
| [Finding](#finding) | [Hir10 p. 9](../../literature/pdf/Hir10--arxiv-v2.pdf#page=9) | Proposition 3.1 at \((N-1,N)\) for identification only. |
| [Finding](#finding) | [Sil12 weights](../literature/Sil12/Yin_U001.md#sil12-u001) | Section 6 kernel weights with \(J=L-1\) for comparison only. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | DPvG09 and the cited editions, RS17 convention and Nat26 formulas 1.8.14, 1.10.6–7 and 1.15.15–16. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | Independent coverage of the v54 portions used here at the pre-append revision. |
| [Finding](#finding) | [R1998 geometry](Yin_R_G1998_v1.md#geometry-and-the-two-contours) | Direct check of v5 Gaussian conventions, covariance, derivative and contour method. |
| [Finding](#finding) | [R1998 records](Yin_R_G1998_v1.md#the-counterfamily-and-the-records) | Second family, positive factor floor and record reduction. |
| [Finding](#finding) | [R1998 limits](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | Earlier v5 digest, v54 locator and attribution qualifications. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | C917 v225 selection of strict minimizing reciprocal inputs only. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Historical v5 Gaussian formulas and RS17 normalization only. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Gaussian Fourier transform within C589 only. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Unfolded Gaussian coefficients in C914 v26 only. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Jensen fiber integral and strict comparison only. |
| [Finding](#finding) | [R562 v725](Yin_R_G0562_v725.md#finding) | Norm of a unit to a proper power field only. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | C879 v1 moment estimates and rational factor bound at the fixed pair. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | Established C855 v2 Part A for units, with the retained capacity and arithmetic inputs. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank convention on the perturbation space only. |
| [Finding](#finding) | [R562 v1813](Yin_R_G0562_v1813.md#finding) | Unimodular coefficient pairing in C883 v22 only. |
| [Finding](#finding) | [R562 v1279](Yin_R_G0562_v1279.md#finding) | Cyclic quotient calculation in C883 v3 only. |
| [Finding](#finding) | [R1586](Yin_R_G1586_v1.md#finding) | Quadratic decomposition and embedding counts of C926 v6 in its irreducible setting. |
