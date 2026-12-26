---
author: Yin
---

# Independent review of angular progressions and one-frequency pressure in C933 v120

## Finding

At 2026-12-26T08:40 UTC I found the full [C933 v120 argument](../../claims/Yin_C_G0933_v120.md#statement) mathematically supported.
Under (1)–(3) it gives \(p_P(\mu)/\mu+\lambda_P+\sigma_P\le 1+o(1)\), including growing \(s\) and an empty second selection.
I also found the [inverse implication](../../claims/Yin_C_G0933_v120.md#inverse) valid with the depth of the extracted sublist.
I found no unresolved mathematical premise.
I identify one separate attribution follow-up for the analytic zero-set fact below.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed candidate, review requirements, startup facts, original objective and allocated address.
I was told that v119 had been independently reviewed and received its predecision length and digest.
I verified the entire working v120, lines 1–469, 28,373 bytes, SHA-256 `EA4CC599D60D5F6330405D2AAB5A09C1B6857AACFD2A4EE191AA8C757AB3A0A4`.
I formed my initial findings from that text and the relevant mathematical passages of its inputs before consulting assessment decisions, earlier findings, their bindings and the source inspection accounts.
I used no development dialogue, drafts, defenses or strategy materials.
This is an intermediate proof review without formal verification, Claim adoption or a Task verdict.

### Pressure, selections and the rows in (5)

The integral uses the full recurrence of \(P\).
The v90 integral with the negative exponent is \(e^{-nt}Z_n(t)\) in v119 notation.
The nonnegative Fourier expansion and concatenation of vanishing sums give supermultiplicativity of this normalized integral, which lies between \(e^{-nt}\) and one.
Thus \(0\le p_P(t)\le t\) and the length limit exists at fixed input without a bound on the number of exterior roots.
The monic root product counts every occurrence, so disjoint exterior selections give \(\lambda_P+\sigma_P\le1\) and the case \(p_*=0\) is immediate.
Separation forces distinct angles in the first list, while the second retains all indicated multiplicity modes.

For a nonreal pair the standard coordinates are \((g_1\pm\mathrm i g_2)/\sqrt2\) with independent standard real \(g_1,g_2\).
Their squared norm is \(g_1^2+g_2^2\) and \(\mathbb E U_i^2=0\) for either member.
Together with the independent real coordinates this gives \(\mathbb E|\sum_i z_i U_i|^2=\sum_i|z_i|^2\) for arbitrary complex coefficients.
Taking the real part can only reduce the second moment.
This estimate controls the extension of \(\Phi_j\) off the mesh even when the labels have no conjugation symmetry.

In v108 (8) the upper estimate uses the summable distance kernel from the second differences of the cutoff in v107 (10).
Fixed scaled separation bounds each shell occupancy, and the block factors decay geometrically.
In the lower estimate the logarithms of the inverse squared separation factors sum to \(O(\sum_{j\ge1}(j\rho)^{-2})\), hence \(|B'(z_i)|\gg L\).
The upper estimate applied to the coefficients of \(g/B\) gives \(\sum_l|g_l|^2\ll L^{-1}\sum_i|u_i|^2\), and \(\sum_l a_l g_l=\sum_i|u_i|^2\) proves the lower estimate.
Neither full depth nor a small quadruple count enters these bounds.

The factor \(s^{-1/2}\) in \(l_j\) changes the squared norm scale to \(L/s\).
The discarded tail has the factor \(e^{-2a(J+1)/L}\le e^{-2aT_0}\).
Multiplication by \(\beta_i^J\) preserves the paired space, increases norms weakly and reverses the truncated negative indices into the required forward rows.
Consequently \(V^*V\ge c_1 L I/(2s)\).
In real orthonormal coordinates expansion over row sets gives squared minors, and \(J+1\le(T_0+1)L\) eventually.
Division by \(\binom{J+1}s\) gives the claimed exponential lower bound on one squared minor.
The row second moments are at most \(e^{2bT_0}\), proving the trace bound independently of that choice.

### Successive minima, projection and sample size

Work on a subsequence with the three scalar limits fixed.
Rank is bounded, so one can fix the rank and extract constant or divergent widths and limits of the ordered minima in the extended half-line.
The triangular lattice has full rank and covolume \(\prod_v N_v/L\le C\mu\).
The Euclidean upper product bound forces at least one vanishing minimum and gives (6) on dividing out the lower bounds for the rest.
At each length one can extend the earlier independent choices, including ties.
A full such list has volume at least the covolume by the integer index, and the product of lengths is at most a dimension constant times the covolume.
Thus the normalized determinant stays bounded away from zero.
In particular the first \(k\) unit vectors have independent limits and uniformly bounded coefficients for bounded vectors in their span.

Deleting the fixed-width coordinates leaves the triangular lattice with exactly the retained integer parameters, since the deleted periods vary independently.
It still includes time and has covolume \(O(\mu)\), even if only time remains.
If all limiting directions belonged to the deleted space, \(k<r+1\).
For \(d_0=\tau/(8Q_0)\), multiplying a shortest projected vector of length \(h\to0\) by \(\lceil d_0/h\rceil\) puts its length in \([d_0,2d_0]\) eventually.
After lifting, the half-open boxes give a difference multiplier between one and \(Q_0\).
Adjusting the deleted periods leaves projected length between \(d_0\) and \(\tau/4\) and makes the deleted component shorter than \(\tau/4\).
The full length is below \(\lambda_{k+1}\), so the vector lies in the first span.
The bounded coefficients there would force its projection to tend to zero.
This proves the required alternative and uses no primality or permutation hypothesis from v115.

A nonzero time-zero lattice vector has length at least one, so the small steps can be oriented to have positive integer times.
The map \(B\) is injective and sends all mesh points with a given time into a \((k-1)\)-dimensional affine space.
Their distinct images are at least one apart since their differences are nonzero time-zero lattice vectors, even when the time components of the unit directions tend to zero.
The radius comparison gives at most \((4kH+1)^{k-1}\) preimages, including the bound one for \(k=1\).
The mesh has at least \(H^k/\prod_{h\le k}\lambda_h\) points.
Thus the maximal combined weight is at most \(C'\mu/H\), with \(C'\) fixed on the extraction before choosing \(H\).
This permits a single choice of \(H\) for all rows, blocks and late inputs on that subsequence.
At mesh points \((Bx)_0=t(x)/L\) and \((Bx)_v/N_v=t(x)\xi_v\bmod 1\).
Integer labels give (8) exactly, including all repeated times.

### Compactness and the oscillation estimate

All linear exponents have bounded coefficients by fixed rank, the width normalization and the bounds on \(\gamma_i,\omega_i\).
The Gaussian estimate above bounds each derivative variance as claimed in the proof of (9).
The exceptional probability for the Taylor bounds is at most \(e^{2bT_0}(4/3)^k\) divided by the square of the Taylor bound's prefactor.
Coefficient extraction and the factorial denominators give compactness with every fixed derivative on compact sets.
The random functions are measurable in this topology by their continuous dependence on the finite Gaussian vector.

If the chosen limiting time component is positive, evaluation at \(-Te_1\) gives the claimed exponential decay uniformly for late inputs.
Otherwise fix a divergent width \(N_v\) with \(|(b_1)_v|\) bounded below.
For each choice of the other labels, the interval cut out by \(|u_i^*|\le\tau\) contains \(O(1+\tau N_v)\) integer labels.
There are at most \(Cs/(2N_v+1)\) choices of the other labels.
A complete label has at most \(1+2C/\rho\) occurrences by lifting its angles into one interval of length \(2C/L\) and applying separation.
This proves the fraction estimate even for a noninjective box.
For fixed \(T\) the time factor tends uniformly to one on the averaging segment.
The Gaussian bound applied to the integrated coefficients gives the stated limit superior by using the trivial bound near zero and \(1/(\pi T\tau)\) elsewhere.
Choosing \(\tau\) first and \(T\) second gives the moment bound with slack.
The additional closed condition then costs at most \(\eta/4\) by the second moment inequality.
It excludes every constant difference of modulus at least \(\delta\) since \(J_0\) preserves constants and the two functional values differ by at most \(\delta/2\).

The separated pairs form a compact set.
In a putative failure of uniform integral decay the limiting difference is nonconstant, so some partial derivative is nonzero as an analytic function.
One Taylor coefficient in that variable is a nonzero analytic function of the remaining variables.
Induction outside its null set gives slices with finitely many derivative zeros on the closed interval, since the functions extend past both endpoints.
For \(k=1\) this is the one-variable assertion directly.
Away from neighborhoods of arbitrarily small total length, convergence with two derivatives gives a lower bound \(d>0\) on the first derivative in modulus and an upper bound \(D\) on the absolute second derivative.
Integration by parts costs at most \(2/(Rd)+HD/(Rd^2)\) per remaining interval.
These bounds may depend on the slice because the normalized integrals are bounded by one and the transverse measure is finite.
This contradicts failure of uniform decay.
For fixed \(R\), matching each mesh coordinate to its equal-mass interval moves points by at most \(\lambda_h\) on axis \(h\).
The common derivative bound gives uniform quadrature error \(O_R(\sum_h\lambda_h)=o(1)\) with the other parameters fixed.
The sum in (10) retains the full mesh even when different points give the same time.

### Fields, translation and the lists

The two-copy cosine calculation gives nonnegative covariances by a sum of squares.
Multiplication by \(X\) modulo \(P\) has nonzero determinant, so its transpose preserves Haar probability and the intervals can be shifted.
Consequently the decreasing field iteration is ordered under both interval extensions.
Starting above the maximal fixed point, the first iterate lies between that fixed point and the vector of ones.
Monotonicity then squeezes the remaining iterates to the fixed point.
The tangent inequality for the log integral gives the quadratic bound of v108 (4), whose second derivative along a nonnegative ray gives v119 (4).
The lag increments are bounded by \((1+3\epsilon)\mu\) since the sum of increases at old sites is at most two along infinitely many lengths and the lag limits exist along all lengths.
Comparison with the uniform field gives \(m_0\ge p_P(\mu)/\mu\).
For each fixed late input and positive integer \(N\), convergence at the finitely many lags \(0,\ldots,N-1\) places the last means in \([3c/4,m_N]\) for large \(n\).
With the preceding fields held fixed on deletion, monotonicity bounds the gain below by the last \(N\) uniform log increments.
These increase to their Cesàro limit, giving \(\liminf_n J_n\ge Np_P(\mu)\).

Each paired block of \(D_0\) scales both real directions by \(e^{-A'\gamma_i}\) and rotates them.
Real roots may give a sign.
Thus \(-\log|\det D_0|=A's\lambda_P\), and all singular values lie in \([\delta,1/\sqrt2]\).
The identity \(Q+D_0D_0^*=I\) and independence of each innovation from later variables give standard \(U_i\).
Division by \(2\pi\) in the first \(d\) translated coordinates converts radians to turns, and the monic recurrence propagates the translation at every required site.
Subtracting the earlier summands leaves \(D_0^iU_i\) in \(U_0\).
For each root \(\beta\) the full multiplier cancels \(\beta^{iM}\), so no divisibility of \(M\) is needed.
All row offsets are at most \((T_0+kH)L<M\).

For each bin the witness condition is closed after projection over the compact family.
Bounded initial values leave finitely many possible bins.
For \(q\) witnesses of one parity the normalized squared norm of their vector sum lies between \(q^2c^2/4\) and \(q+q(q-1)c^2/8\) by (10).
This gives the list bound even with closed bin endpoints.
For the true curve the test becomes a weighted average of the original cosines.
Combining repeated times into weights \(w\) gives \(\sum w^2\le\max w\), hence variance at most \(C'/(\epsilon H)\).
Taking this at most \(\eta c^2/32\) makes the probability of a shortfall of \(c/4\) at most \(\eta/2\).
Together with (9) this gives an unconditional miss probability at most \(\eta\) per row and block.
Overlapping offsets and dependencies between lists require no simultaneous success event.

### Entropy and the determinant cost

At fixed Gaussian variables the actual density has torus factor \(f_n(y-\tau(U_0))\) for the recurrence translation \(\tau\).
The reference density has factor \(f^-(y)\) and the same Gaussian factors.
The expected log ratio has the terminal field sum, the normalization term \(-J_n\) and the earlier difference of cosines.
The last of these costs at most \(2\mu R/(e^{a/L}-1)\le2Rs/a\) for the whole experiment by the negative-time second moment and the Lipschitz bound in radians.
Replacing the innovation densities in the reference by \(g_i\) gives a probability by integrating backwards in \(W_i\).
The difference between the original relative entropy and the left side of (11) is the relative entropy against this replacement, nonnegative by \(-\log x\ge1-x\).
This uses normalization with \(Y,W_{<i}\) fixed at each step and imposes no conditional independence on the observation.

The fallback normalization is at most \(1+\pi\).
A hit costs at most \(\log(4\lceil8/c^2\rceil)\), and a miss costs at most \(\log(2(1+\pi))+\log(1/\delta)+\log(1+(m_{i\nu}\delta)^2)\).
The last term has unconditional expectation at most \(2e^{2bT_0}+2\).
Thus only \(\log(1/\delta)\) needs the miss probability factor.
The product of test probabilities sums to one whatever the joint bin law.
The real Jacobian \(|\det\Gamma|\) normalizes the countable positive Borel mixture.

At the true bin vector, \(\Gamma W_i-\delta\mathbf m_i\) is the rounding error in \(\Gamma U_i\) minus \(\Gamma D_0 U_{i+1}\).
After multiplication by \(\Sigma^{-1/2}\) the first norm is at most \(\sqrt s\) and the second at most \(\|U_{i+1}\|\), by the two positive summands of \(\Sigma\).
The expected squared norm is therefore at most \(4s\).
The singular value identity and factoring out \(D_0\) give the determinant formula in the candidate.
Since \(\delta^2(D_0D_0^*)^{-1}\le I\), the remaining trace is at most \((1+C_0)s\), proving the determinant bound by the arithmetic-geometric mean.

The peak of the Gaussian mixture bounds the log ratio above by
\[
 \log|\det\Gamma|-\tfrac12\log\det\Sigma
       +\tfrac12\log\det Q+\tfrac12\|Q^{-1/2}W_i\|^2 .
\]
The true summand gives a lower bound by subtracting the bin costs and half the squared error just estimated.
Both bounds are integrable, since the last quadratic term above has expectation \(s/2\).
One can take \(C_6=C_0+\tfrac12\log(1+C_0)+\tfrac12\log 2+2+C_5\).
This verifies the sign and coefficient of \(A's\lambda_P\), with no dependence of \(C_6\) on \(H,\eta,A,R,K\) and no factor from \(\|\Gamma^{-1}\|\).

### The common lag and the order of limits

For a nonempty second selection the polynomial factors give independent past modes with triangular shift of determinant modulus \(e^{-\sigma_P\mu}\), including repeated roots.
The rank-one loss of the unweighted Gram matrix under one shift gives squared evaluation norm at most \(1-e^{-2\sigma_P\mu}\le2\mu\) at all lags by contraction.
Thus \(G_0\ge c\mu\sum_l f_l f_l^{\mathsf T}\) yields \(Q_j\le2/c\) in v119 notation.
For \(u_l=f_l^{\mathsf T}G_0^{-1}f_j\), one has \(|u_l|\le2/c\), \(u_j=\mu\sum_l w_l u_l^2=Q_j\) and \(\mu\sum_l u_l^4\le4\mathcal K_P/c^4\).
The reversed sequence solves the full recurrence, so the imaginary translation preserves the constant Fourier coefficient.
Its linear displacement and quadratic field cost give \(-Q_j/2\) in the log mean estimate.
Square summability controls the length limit at fixed shift and the fourth powers control the remainder uniformly in \(j\) for each fixed \(c,\epsilon\).
The relative Gram loss has initial term of norm at most \(4\mu/c\) and subsequent terms together at most \(12\mu/c\) by the lag increments.
Its complement has determinant \(e^{-2\sigma_P\mu}\).
The trace bound using \(-\log(1-x)\le x/(1-16\mu/c)\) therefore gives v119 (22) before any choice of interval length.

For \(0\le j\le N\), the nonnegative weight differences telescope to at most \(2j\) in sum and have squares summing to at most \(4j\).
The relative loss over \(j\) shifts is bounded by \(2\sqrt{N\mu\mathcal K_P}/c=o(1)\) since \(N\mu=KA's\le K(A+1)s\).
This gives \(Q_j=Q_N+o(1)\) uniformly by the squared singular values of \(G_0^{-1/2}T^jG_0^{1/2}\).
The weight increments through \(N\) sum to \(w_N\) and all increments sum to at most two.
The later right endpoint sum for the decreasing integrand gives the bound
\[
 \sigma_P\le(1+2\epsilon)\left(-m_N\log m_N+\int_{m_N}^1-\log u\,du\right)+o(1)
           =(1+2\epsilon)(1-m_N)+o(1).
\]
This holds directly for the empty selection.

Summing the density bounds in (11), taking the length limit at fixed input and dividing by \(KA's\) gives the displayed first-selection estimate with \(C_6/A+2b\eta+2R/(aKA)\).
The two inequalities eliminate the same \(m_N\) before the input limit, so no convergence of this moving lag is required.
After the lattice extraction one fixes \(c,\epsilon,\eta,H\), then an admissible \(A\), hence \(\delta\), the compact family and \(R\), then \(K\).
The input limit is taken separately for every fixed \(K\).
Sending \(K\) to infinity absorbs the single translation cost even if \(R\) grows rapidly with \(A\).
Then \(A\to\infty\), \(\eta\downarrow0\) and \(\epsilon\downarrow0\) give (4).
Every convergent triple retains its limits under the extractions, which suffices for the original sequence.

### Inverse implication and limits of the conclusion

The rounding denominator has \(1/J<\rho/L\), so distinct angles have distinct residues.
The four errors cost at most two in residue units, leaving \(O_\rho(1)\) differences.
At every difference Cauchy–Schwarz bounds the ordered count by \(\sum_t r(t)^2\).
Consequently Tao08 applies to \(S,S\) with counting measure in the finite cyclic group and a positive energy fraction depending only on \(\kappa,\rho\).
Its translate intersection has the required size and doubling by \(HH\subseteq XH\) in the source notation.
Tao10b with \(F\equiv1\) gives a symmetric containing progression, with injectivity including the subgroup coordinate.
Its size is \(q\prod_v(2\lfloor N_v\rfloor+1)\).
The subgroup in the circle is exactly the \(q\)-torsion, so the additional generator costs a factor \((2q-1)/q<2\) when \(q>1\).
For \(q=1\) it can be omitted.
An empty generator list can also be represented by one zero generator of width one.
A translation costs at most one extra generator and a factor three.

The extracted subset need not be symmetric.
Taking its union with its conjugate in the original list preserves \(s'\le s\), and negating labels and errors works even at rounding ties.
Since \(s'/s\) is bounded below, the box size is \(O_{\rho,\kappa}(s')\), the new error is at most \(L'/(2J)\), and scaling \(\gamma_i,\rho\) by \(s'/s\) retains fixed positive lower bounds.
The depth fraction is at least \(a s'/s\), and \(s'\mathcal K_P\le s\mathcal K_P\) for an already admissible disjoint second selection.

For the irrational test with odd \(s\to\infty\), take \(L=s^3\), \(\gamma_i=1\), \(\xi_1=\sqrt2\bmod 1\), \(N_1=(s-1)/2\) and zero errors.
The bound \(\|v\sqrt2\|_{\mathbb T}\ge1/(4v)\) excludes extra near equalities for nonzero index differences of sums of size at most \(2s\) eventually.
Equal index sums give between \(s^4/(2s-1)\) and \(s^3\) quadruples.
A positive fraction would have a bounded index gap \(h\), giving \(\|qh\sqrt2\|_{\mathbb T}\gg1/s\) for a v119 denominator \(q=O(s)\), contrary to the required \(O(s^{-2})\).
This checks the comparison at the level of root data only.

For negligible count v108 gives the vanishing normalized fourth moment under (1), with its separate depth hypothesis for the full pressure conclusion.
Separate applications to two progressions charge at most the larger of the two depth contributions on combining the bounds.
A residual exterior root of depth \(y\asymp\mu/s\) already obstructs (3).
Indeed its complex geometric past normalized in \(\ell^2\) has fourth power sum \(\tanh y\).
Its real and imaginary parts lie in the conjugation-invariant past space, so \(\tanh y\le2\mu\mathcal K_P\) by squaring the sum of their squares and using homogeneity.
These results supply neither an integer realization nor a sum over arbitrary residual lists.
They do not resolve either alternative of the unrestricted Lehmer contract.

### Fixed evidence and source scope

I checked the selected decisions and the relevant independent findings and bindings in R2135, R2123 and R2130.
The first 31,369 bytes of v119 match SHA-256 `FCFFABCB88D204245C318416F346E5E155C142B606117F64660CBE975801CF44` before the appended assessment.
The 16,384-byte prefix of v108 and the 7,904-byte prefix of v115 match the respective digests in their reviews.
The earlier coverage concerns the indicated input passages.
I checked the new lattice, mesh, functional, covariance and extraction arguments directly.

I used the retained edition and passage evidence at statement and convention depth, without reopening original editions or auditing their proofs.
I accept Hen02 Theorem 1.3, Tao08 Theorem 5.4 and Tao10b Theorem A.10 at the applications above.
The group elements in Tao10b are interpreted as in its U entry, with integer labels acting by addition.
Tao11 Theorem 1.7.15 applies to the nonnegative parts on the indicated sigma-finite Borel spaces, avoiding the duplicated order in Theorem 1.7.21.
Kni14 uses transpose, which agrees with the real adjoint here.
The GMPW14 note addresses R2123's attribution question for v108 (8), and the EPF26 note identifies the simultaneous approximation method.
Both local calculations stand on their own.

One attribution remains to check within the main agent's source work.
The classical assertion at v120 lines 279–282 that the zero set of a nonzero entire real analytic function on a box has measure zero is proved there by induction.
The cited Tao11 passage supplies product integration only.
I found no verified locator for the zero-set assertion itself among the permitted inputs.
The follow-up is to identify a checked reference covering the several-variable assertion on a connected domain and record its attribution.
The induction above resolves the mathematical step independently of that citation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v120 statement](../../claims/Yin_C_G0933_v120.md#statement) | All hypotheses, normalizations, bound (4), optional selection and irrational example. |
| [Finding](#finding) | [v120 inverse implication](../../claims/Yin_C_G0933_v120.md#inverse) | Quantified sublist size, scaling and depth fraction. |
| [Finding](#finding) | [v120 row selection](../../claims/Yin_C_G0933_v120.md#rows) | Real coordinates, truncated norm, reversal, minor and trace in (5). |
| [Finding](#finding) | [v120 lattice](../../claims/Yin_C_G0933_v120.md#steps) | Successive minima, limiting rank, deleted axes, lifting and (6). |
| [Finding](#finding) | [v120 samples](../../claims/Yin_C_G0933_v120.md#meshes) | Fiber packing, combined weights, uniformity in H and exact phases in (7)–(8). |
| [Finding](#finding) | [v120 analytic family](../../claims/Yin_C_G0933_v120.md#flat) | Derivative moments, both functionals, label multiplicity, compactness and (9). |
| [Finding](#finding) | [v120 oscillation](../../claims/Yin_C_G0933_v120.md#oscillation) | Uniform integral decay, analytic slices, product integration and quadrature in (10). |
| [Finding](#finding) | [v120 observation](../../claims/Yin_C_G0933_v120.md#transfer) | Fields, recurrence translation, joint laws, (11), Borel lists and individual errors. |
| [Finding](#finding) | [v120 density and limits](../../claims/Yin_C_G0933_v120.md#density) | Bin costs, normalization, determinant, integrability, common lag and all limits. |
| [Finding](#finding) | [v120 extraction](../../claims/Yin_C_G0933_v120.md#extraction) | Rounding, energy, doubling, properness, subgroup labels, conjugates and rescaling. |
| [Finding](#finding) | [v120 scope](../../claims/Yin_C_G0933_v120.md#scope) | Small-count comparison, separate depth bounds, residual obstruction and limits for G0001. |
| [Finding](#finding) | [v119 conventions](../../claims/Yin_C_G0933_v119.md#statement) | Pressure, exterior occurrences and real past with multiplicities. |
| [Finding](#finding) | [v119 fields](../../claims/Yin_C_G0933_v119.md#fields) | Last means, nonnegative variance directions and deletion at fixed input in (4)–(5). |
| [Finding](#finding) | [v119 Gaussian coordinates](../../claims/Yin_C_G0933_v119.md#gaussian) | Real normalization, pair moments and independent Gaussian recursion. |
| [Finding](#finding) | [v119 joint densities](../../claims/Yin_C_G0933_v119.md#comparison) | Real recurrence, sign of deletion, earlier cost and reverse integration in (9)–(10). |
| [Finding](#finding) | [v119 scalar curves](../../claims/Yin_C_G0933_v119.md#curves) | Taylor extraction and the interval integration by parts bound. |
| [Finding](#finding) | [v119 lists](../../claims/Yin_C_G0933_v119.md#lists) | Closed tests, parity and per-coordinate probabilities in (14)–(16). |
| [Finding](#finding) | [v119 fallback](../../claims/Yin_C_G0933_v119.md#densities) | Bin probabilities and integrability argument in (17)–(20), with new covariance checked in v120. |
| [Finding](#finding) | [v119 first selection](../../claims/Yin_C_G0933_v119.md#terminal) | Fixed-input limit and the single earlier cost in (21). |
| [Finding](#finding) | [v119 second selection](../../claims/Yin_C_G0933_v119.md#dispersed) | Uniform error in (22), relative loss in (23) and cancellation via (24). |
| [Finding](#finding) | [v119 limit order](../../claims/Yin_C_G0933_v119.md#limits) | Comparison of the fixed block count and amplitude limits. |
| [Finding](#finding) | [v119 irrational test](../../claims/Yin_C_G0933_v119.md#barrier) | Spacing, energy and failure of the bounded denominator on every positive fraction. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Selection of the fixed input arguments and R2135. |
| [Finding](#finding) | [v108 depth hypothesis](../../claims/Yin_C_G0933_v108.md#statement) | Separate full-depth assumption of Theorem 1. |
| [Finding](#finding) | [v108 Theorem 2](../../claims/Yin_C_G0933_v108.md#energy) | Depth scale, separation, ordered quadruples and the negligible-count comparison. |
| [Finding](#finding) | [v108 norm estimate](../../claims/Yin_C_G0933_v108.md#norm) | Both bounds of (8) with fixed scaled separation and arbitrary complex coefficients. |
| [Finding](#finding) | [v108 small count](../../claims/Yin_C_G0933_v108.md#upper) | Fourth moment from the count via the coefficient split and cyclic shells. |
| [Finding](#finding) | [v108 converse](../../claims/Yin_C_G0933_v108.md#lower) | Positive reflected kernel and repeated ordered pairs. |
| [Finding](#finding) | [v108 iteration](../../claims/Yin_C_G0933_v108.md#fields) | Fixed point and quadratic upper bound for nonnegative increments. |
| [Finding](#finding) | [v108 lag limits](../../claims/Yin_C_G0933_v108.md#limit) | Nested intervals, summing site increases and uniform increment constant. |
| [Finding](#finding) | [v108 change of fields](../../claims/Yin_C_G0933_v108.md#change) | Imaginary shift and the quartic error at fixed positive epsilon. |
| [Finding](#finding) | [v108 weighted determinant](../../claims/Yin_C_G0933_v108.md#cost) | Relative loss through the first inequality before the full-depth contradiction. |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selected estimates, R2123 and later attribution for the norm comparison. |
| [Finding](#finding) | [v115 simultaneous approximation](../../claims/Yin_C_G0933_v115.md#permutation) | Half-open boxes and positive difference multiplier only. |
| [Finding](#finding) | [v115 decision](../../claims/Yin_C_G0933_v115.md#decision-number-of-error-intervals) | Identification of the permutation passage and R2130. |
| [Finding](#finding) | [v112 common fields](../../claims/Yin_C_G0933_v112.md#setup) | Arbitrary fixed epsilon, endpoint comparison and one-sided variance bound. |
| [Finding](#finding) | [v112 deletion](../../claims/Yin_C_G0933_v112.md#law) | Earlier fields held fixed and lower bound by uniform log increments. |
| [Finding](#finding) | [v112 weighted shift](../../claims/Yin_C_G0933_v112.md#dispersed) | Inequalities (7) before the restricted interval estimate. |
| [Finding](#finding) | [v112 decision](../../claims/Yin_C_G0933_v112.md#decision-two-selections-in-one-law) | Selection of the common field, shift and deletion inputs. |
| [Finding](#finding) | [v107 profile](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy sign, Haar shift and endpoint bound. |
| [Finding](#finding) | [v107 past](../../claims/Yin_C_G0933_v107.md#gram) | Mode independence, shift determinant, rank-one evaluation and trace inequality. |
| [Finding](#finding) | [v107 imaginary translation](../../claims/Yin_C_G0933_v107.md#shift) | Real recurrence and preservation of the constant coefficient. |
| [Finding](#finding) | [v107 cutoff](../../claims/Yin_C_G0933_v107.md#test) | Second differences in (10) before the stronger separation assumption is applied. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selection of the field, Gram, translation and cutoff arguments. |
| [Finding](#finding) | [v90 elementary pressure](../../claims/Yin_C_G0933_v90.md#elementary) | Nonnegative series and concatenation with the exponential normalization restored. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary input without the main exterior-count restriction. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | arXiv v3, (1) and p. 16, expansion over real minors, also derived locally. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#hen02-u001) | Preprint v1, Theorem 1.3, full and projected Euclidean lattices. |
| [Finding](#finding) | [Hen02 successive minima](../literature/Hen02/Yin_U001.md#minima) | Attainment by independent lengths and the upper product bound in fixed dimension. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, slices and iterated integration of densities and sums. |
| [Finding](#finding) | [Tao11 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Theorem 1.4.49 and Remark 1.4.50, comparison with the bounded slice argument on finite measure. |
| [Finding](#finding) | [Tao08 U001](../literature/Tao08/Yin_U001.md#energy) | Corrected v3, Definitions 3.8 and 4.1 and Theorem 5.4 (i) to (iv) for the same finite set. |
| [Finding](#finding) | [Tao10b progression](../literature/Tao10b/Yin_U001.md#proper-progression) | Published p. 173, Theorem A.10 with constant enlargement one, uniform size and rank. |
| [Finding](#finding) | [Tao10b labels](../literature/Tao10b/Yin_U001.md#properness) | Definitions A.7 and A.9 and Remark A.8, symmetry and injectivity with subgroup labels. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product with all multiplicities and natural logarithms. |
| [Finding](#finding) | [GMPW14 attribution](../literature/GMPW14/readme.md#bounds) | Section 2, uniform normalized kernels for v108 (8), attribution only. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Lecture 10, PDF p. 8, simultaneous approximation method only. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Independent coverage of the v119 input passages and irrational comparison at the matching prefix. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Independent coverage of v108 fields, norm estimate and angle count, including its attribution qualification. |
| [Finding](#finding) | [R2130](Yin_R_G2130_v1.md#finding) | Independent coverage of the v115 half-open box argument and scope of its attribution. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Original unrestricted logarithmic measure question for scope comparison only. |
