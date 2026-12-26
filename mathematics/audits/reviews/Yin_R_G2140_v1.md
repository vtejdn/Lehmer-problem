---
author: Yin
---

# Independent review of critical pressure for separated exterior angles in C933 v124

## Finding

At 2026-12-26T09:11 UTC I found the full [C933 v124 argument](../../claims/Yin_C_G0933_v124.md#statement) mathematically supported.
For every sequence and conjugation-invariant selection in (1), the proof gives
\[
   \limsup_{\mu\to0}\left(\frac{p_P(\mu)}{\mu}+\lambda_P\right)\le 1.
\]
I found no gap in (2), its full-depth consequence or the applications subject to their stated hypotheses.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no part in proof development or repair.
I received the fixed candidate, review instructions, allocated address, startup facts and original objective.
I verified the entire working file, lines 1–414, 25,321 bytes, SHA-256 `9942C6FCFA9F547CE4863253BFD028C19790A943B8EDE380B2B3B0B0ED844B9F`.
I formed my initial findings from the candidate and the relevant mathematical arguments of its inputs before comparing selected decisions, earlier findings, their bindings and source inspection evidence.
I used no development dialogue, drafts, defenses or other routes.
This intermediate review makes no Claim or Task decision and supplies no formal verification.

### Pressure, decomposition and depth

The integral of v90 at intensity \(\mu\) equals \(e^{-n\mu}Z_n\) here.
Its nonnegative Fourier weights select vanishing residues, which concatenate since the second residue is multiplied by \(X^n\).
The integral is supermultiplicative and lies between \(e^{-n\mu}\) and one by the zero draws and total probability.
Division into fixed blocks with a bounded remainder gives the length limit at fixed \(P\) and \(0\le p_P(\mu)\le\mu\) for any exterior count.
The total natural logarithmic measure counts occurrences, so \(0\le\lambda_P\le1\) and the case \(p_*=0\) follows.
Separation forces distinct selected angles, even if an unselected occurrence repeats a selected root.

On a subsequence with \(p_*>c>0\), the rounding of v121 is injective since \(1/J<\rho/L\), with conjugate ties paired and real angles on the even grid.
For fixed \(\zeta\), Theorem 2 gives the finite partition after extraction, including the discard bound and the divergent mixed sumset ratios required by Theorem 1.
In particular the diagonal extraction discards a tail of total relative size below \(\zeta\) with room for a vanishing remainder.
For a retained \(B\), the scale \(|B|/\mu\) is comparable to \(L\), so a near equality of pair sums there gives a bounded number of possible rounded differences.
By Cauchy–Schwarz each difference contributes at most the zero-difference count \(E(B)=o(s^3)=o(|B|^3)\) from the extraction.
Thus v108 Theorem 2 supplies precisely \(\mathcal K(B)=o(1)\) with the original \(\mu\) in the denominator, as required in v122.
No factor \(s\) multiplies this hypothesis.

The filters of v121 satisfy all three tests for the same tuple of shifts at each target under the original tilt.
The integer controlling the small arc in v121 (10) can be fixed using \(p,c,\eta\) alone, so the resulting \(\kappa\) precedes every choice of \(\tau\).
The bound \(\sum_v|f_{iv}|\le 2^{p-1}\) and \(|\beta|^{\tau L}\le e^b\) give the uniform multiplier bound in (3).
For \(p=1\) the filter is one.
Real coefficients ensure that \(G_i\) is conjugation-invariant.
Each omitted occurrence costs at most \(b/(L\mu)=b/s\) in relative depth, and at most \(\zeta s+\eta\sum_i|A_i|\) are omitted.
This proves (4) without multiplying the loss by the number of groups.

### One law for the original and added fields

Each added phase has integer column \(\sum_v f_{iv}v_{j+v}\).
The constant Fourier coefficient gives nonnegative means at nonnegative fields.
On two independent copies the substitution \((x,y)\mapsto(x+y,x-y)\) preserves Haar probability and turns a cosine difference into the product of two sines times \(-2\).
Expanding the transformed field exponential in identical cosine products in both variables gives a sum of squares with nonnegative weights for the covariance numerator.
This argument includes signed character columns, repetitions, coincidences and zero fields.

Write \(T(x)=\nabla D(h^0+tx)\) and \(J_0(x)=D(h^0+tx)-t\|x\|^2/2\).
For \(x\ge m\) one has \(m\le T^q(x)\le T^{q-1}(\mathbf1)\) for \(q\ge1\).
Convexity gives \(J_0(Tx)-J_0(x)\ge t\|Tx-x\|^2/2\), so \(J_0(x)\le J_0(m)\).
The gradient at \(m\) vanishes.
The Hessian \(t^2\operatorname{Cov}(C)-tI\) is therefore nonpositive on nonnegative directions, including at the boundary.
Replacing a vector by its absolute values increases the covariance form weakly, giving (5) on the whole space.

The transpose of multiplication by \(X\) preserves Haar probability because its determinant is nonzero.
Extending on the left makes the original-field means nondecreasing at fixed lag, and extending on the right increases the lag of a fixed observable without decreasing its mean.
Integrating the final field bounds each log increment by \(\mu M_1(0)\).
The increments increase by left extension and converge to their Cesàro limit \(p_P(\mu)\).
At fixed input and \(N\) the finitely many required lags for \(F_i\) are at least \(\lfloor\tau L\rfloor\).
Comparison with \(h^0\), using \(M_1(0)\ge c\) and (3), gives the eventual lower bounds \(3c/4\) and \(3c_0/4\) respectively.
Deletion holds with earlier fields unchanged, since all means are nonnegative and the gain from the original terminal fields increases in the earlier fields by the cross covariances.
This proves (7) with a lower limit for \(J\).
There are at most \((p+1)N\) deleted entries, hence their total field is at most \(N\mu+(p+1)Nt\).

Inversion gives joint sign symmetry.
Varying offsets only on original entries leaves all additional exponentials with nonnegative Fourier coefficients.
The log integral is maximal at zero offsets, so for the diagonal matrix \(D_h\) of original fields its Hessian inequality gives
\[
  D_h\operatorname{Cov}(\sin\psi)D_h
     \preceq \operatorname{diag}(h_j\mathbb E_\nu\cos\psi_j).
\]
Conjugation and restriction give (6), even for duplicate columns.
Thus v122 (10) holds with mean bound \(3c/4\) and covariance constant \((p+1)/\epsilon\) for this same law.

### Rows and meshes after filtering

For \(m_i\) selected coordinates the norm comparison v108 (8) uses the same \(L,a,b,\rho\).
Its upper bound uses the summable cutoff from v107 (10) with bounded shell counts.
Its lower bound uses the uniform separation product at \(\beta^{-1}\), since the logarithmic loss on each side is \(O(\sum_{q\ge1}(q\rho)^{-2})\).
The full-depth hypothesis of v108 Theorem 1 is absent here.
With row normalization \(m_i^{-1/2}\), truncation at \(\lfloor T_0L\rfloor\) and reversal give a lower Gram bound of order \(L/m_i\).
There are at most \((\mathrm e(T_0+1)L/m_i)^{m_i}\) maximal minors, so the real sum of their squares yields one determinant of modulus at least \(\exp(-O(m_i))\).
Multiplication on the right by \(\sqrt{m_i/s}F_i(\beta)\) preserves the paired space.
The singular values of this multiplier lie between \(\sqrt{m_i/s}\kappa\) and \(C_F=2^{p-1}e^b\), with \(m_i/s\) bounded below after the partition and loss choice.
This gives (8) with squared row norms at most \(C_F^2e^{2bT_0}\).
Neither the row indices nor the subsets must stabilize as the filter changes.

The lattices use the full boxes of the \(A_i\), with bounded ranks and covolumes \(\prod_v N_v/L=O(\mu)\).
For each box, v120 gives \(k_i\ge1\) vanishing minima with product \(O(\mu)\) and independent limiting directions.
In particular the normalized determinant stays bounded below by the ratio of covolume to the product of all minima.
If only fixed-width axes survived, deleting them would still give a lattice of covolume \(O(\mu)\).
The lifting and pigeonhole step in v120 would then give a bounded vector below the next minimum with projected length bounded away from zero, impossible in that limiting span.
Thus one limiting direction has positive time component or a nonzero component at a divergent width.
All these extractions can be made for the finitely many groups before the tests.

Writing \(\ell_h\) for the small minima, the mesh has at least \(H^{k_i}/\prod_{h\le k_i}\ell_h\) points.
Equal times give distinct lattice points in a \((k_i-1)\)-dimensional affine space with spacing at least one, since a nonzero time-zero difference has an angular coordinate of modulus at least one.
Packing gives \(O(H^{k_i-1})\) preimages, proving (9) with \(C_2\) independent of \(H\) and the filters.
At the mesh points integer labels give the exact powers of \(\beta\).
Conjugation makes the values real there even if the labels of a conjugate pair are unrelated off the mesh.

With the paired standard Gaussian, \(\mathbb E|\sum_\beta z_\beta U_\beta|^2=\sum_\beta|z_\beta|^2\) for complex coefficients, since the nonreal pairs use \((g_1\pm\mathrm i g_2)/\sqrt2\).
Taking real parts only decreases this bound.
For a Taylor derivative or the functional used in v120, let \(z_\beta\) be its coefficient on the individual exponential term including \(\beta^j\), before scaling or filtering.
The new second moment is bounded by \(s^{-1}\sum_{\beta\in G_i}|F_i(\beta)z_\beta|^2\le (C_F^2/s)\sum_{\beta\in A_i}|z_\beta|^2\).
The multiplier is inside the coefficients, so derivatives in the mesh variable cost no factor of the filter degree.
The Taylor exceptional probabilities are summable by \(\sum_m4^{-|m|}=(4/3)^{k_i}\), and coefficient extraction with factorial denominators gives compactness with derivatives.

For a positive limiting time component, evaluation at a sufficiently negative point on that axis has exponentially small second moment.
Otherwise, fixing the other labels leaves \(O(1+uN_v)\) integer choices in the frequency strip of half-width \(u\) at a divergent width \(N_v\).
Each complete label occurs \(O(1)\) times by separation and the \(O(1/L)\) error.
The full box bound gives \(O(s(u+1/N_v))\) terms, also an upper bound for any retained subset.
Outside the strip the average of the exponential along the axis has modulus at most \(1/(\pi Tu)+o(1)\) at fixed length \(T\), since the time component tends to zero.
One can choose \(u\) small and then \(T\) large independently of the attenuation \(\tau\).
The functional second moment below \(\alpha\delta^2/128\) costs at most \(\alpha/8\) at threshold \(\delta/4\), leaving \(\alpha/8\) for the Taylor bounds.
Since the functional preserves constants, the compact family excludes constant differences of magnitude at least \(\delta\).

For separated pairs some partial derivative of each limiting difference is analytic and not identically zero.
On almost every line parallel to that axis the derivative has only finitely many zeros on the interval.
Removing small neighborhoods and integrating by parts on the complement gives decay along every convergent subsequence of differences as the frequency grows.
Bounded convergence of the normalized slices gives uniform integral decay by compactness.
For each sufficiently large fixed \(R\) the mesh error tends to zero by the common first derivative bound.
This permits one \(R\) for all groups and gives \(c_0^2/128\) in (10) from the parameter \(c_0/4\).

### Translation and admissible row tests

The singular values of \(D_i\) are \(e^{-\gamma_\beta A'}\in[\delta,1/\sqrt2]\).
Each nonreal pair contributes two real dimensions and each real root one, so \(-\log|\det D_i|=M\mu\lambda_{i,P}\).
The fresh \(W_{i,r}\) is independent of \(U_{i,r+1}\) and \(Q_i+D_iD_i^*=I\), proving standard marginals by backward induction.
The phases in (11) solve the full recurrence even at negative translated indices since all selected roots are nonzero.
The first \(\deg P\) shifts in turns therefore give the asserted changes in radians at every observation.
For a fixed Gaussian tuple the actual joint density is \(f(y-\text{shift})\Phi\).
The terminal terms and log normalizer contribute at most \((1+\epsilon)N\mu-J\).
Independence gives earlier standard deviations at most \(Re^{-al/L}\) because \(\sum_i m_i+|B|\le s\) and \(R\ge1\).
The remaining cost is at most \(2\mu R/(e^{a/L}-1)\le2Rs/a\) for the entire observation.

Subtracting all earlier summands leaves \(D_h^rU_{h,r}\) in group \(h\), exactly canceling the power \(\beta^{rM}\) in that block.
For late inputs
\[
 j_\nu+t_i(x)+\lfloor\tau L\rfloor
 \le (T_0+kH+1)L\le (A-1)L\le M-1 .
\]
This covers the last block and also places the base in the range of the added fields.
The integer filter acts on the circle and gives (13) with \(F_i\) on every group.
Since \(G_h\subseteq A_h\), the off-target sum of squared multipliers is at most \(\tau^2s\).
The expected weighted absolute interference is at most \(R e^{b(T_0+kH)}\tau\).
In particular \(\tau\le\alpha c_0/(64R e^{b(T_0+kH)})\) suffices for the stated Markov bound.

At the true variables the phases \(\Omega_x-B_x\) are fixed modulo \(2\pi\) by conditioning on \(X^\circ\) and the group Gaussians, independently of \(g_B\).
The score itself uses only \(y,w_{<r}\) and deterministic parameters.
For each of at most \(2^{p-1}\) common shifts, aggregation at equal bases still gives maximum mass \(C_2\mu/H\).
Thus the fourth-power row sum \(O_{T_+}(\mathcal K(B)/\mu)\) in v122 yields \(o_{T_+}(1)\) for the weighted fourth powers of the filtered covariance \(U_{xz}=\mathbb E B_xB_z\).
The compensated exponential minus one is centered with conjugate covariance \(e^{U_{xz}}-1\).
Bounded covariance at fixed \(T_+\) and Hölder give vanishing second moment for each fixed candidate.
The restrictions of the compact phase family have uniform finite nets, giving (14) by the deterministic Lipschitz bound at this fixed duration.
The supremum is measurable by continuity on that family.

The untruncated bin test projects a closed condition across a compact space.
Only finitely many bins meet the range at zero, so truncation is Borel.
On (14) the common unit vector for the list has real pairing at least \(3c_0/16\) with every witness.
Bins of the same parity have separation at least \(\delta\) even at endpoints.
Using the weaker pairing \(c_0/8\) and (10) gives \(d'\le128/c_0^2\) per parity, so truncation loses nothing there.
For the true curve, the combined weights have sum of squares at most \(C_2\mu/H\).
Equation (5) gives variance at most \(C_2(p+1)/(\epsilon H)\), so \(H\ge64C_2(p+1)/(\epsilon\alpha c_0^2)\) suffices for the lower-tail estimate.
The lower tail, the true curve falling outside the family, interference and compensation each cost at most \(\alpha/4\) eventually.
On their common complement the score is at least \(c_0/2-2c_0/16=3c_0/8\).
This gives unconditional coverage of the actual floor bin for each row, with no union bound over the coordinates.

### Density gains and order of integration

A listed true bin costs at most \(\log(4\lceil128/c_0^2\rceil)\) in negative log mass.
For an unlisted true bin \(z\), the fallback sum is at most \(\delta+\pi\), so the cost is at most
\[
  \log(2(1+\pi))+\log(1/\delta)+\log(1+(z\delta)^2).
\]
The last term has unconditional expectation at most \(2C_F^2e^{2bT_0}+2\).
Only \(\log(1/\delta)=b(A+1)\) needs the miss probability factor.
The product weights sum to one whatever the joint law of the actual bins, and \(|\det\Gamma_i|\) is the correct real Jacobian.
Selecting the actual bin vector in the lower bound is legitimate pointwise.

In that summand the discrepancy is the rounding error minus \(\Gamma_iD_iU_{i,r+1}\).
The two summands in \(\Sigma_i\) bound the transformed norms respectively by \(\sqrt{m_i}\) and \(\|U_{i,r+1}\|\), so the expected squared norm is at most \(4m_i\).
The squared singular values of \(\Gamma_iD_i\) give the determinant identity used to prove (15).
Since \(\delta^2(D_iD_i^*)^{-1}\preceq I\), the trace after factoring out \(|\det D_i|^2\) is at most \((C_1+1)m_i\).
The arithmetic-geometric mean, \(\log\det Q_i\ge-m_i\log2\) and (8) thus give (15).
In addition to the fixed bin costs, one may charge \(C_1+\tfrac12\log(C_1+1)+\tfrac12\log2+2\) per dimension.
In particular \(C_3\) may depend on the partition and \(\kappa\), independently of \(\alpha,H,A,R,\tau,K\).
The Gaussian peak bounds the other side of the log ratio by a fixed constant plus \(\|Q_i^{-1/2}W_{i,r}\|^2/2\), giving integrability.

With all group variables supplied to the last test, \(y'\) is fixed as its argument \(g_B\) varies.
At the actual data \(Y'=X+Fg_B\) modulo \(2\pi\), where \(F\) denotes the row matrix of v122 and \(X\) is independent of \(g_B\).
For \(V=FF^*\) each reversed row extends to the real past of \(B\) with squared norm \(O_{T_+}(1/\mu)\) by the upper norm estimate and \(L/s=1/\mu\).
Multiplying the square of this bound by \(\mu\mathcal K(B)\) gives the fourth-power estimate used above.
The tail cutoff for \(T=N/L\ge T_0\) gives
\[
  \tfrac12\log\det(\mu F^*F)\ge (N-1)\mu\sigma_P+\tfrac{|B|}{2}\log(c_1/2)
     \ge N\mu\sigma_P-O(s)
\]
with \(c_1\) from the lower norm bound, independently of \(T_+\).

For the compensated sine vector in v122 (11), its cross moment with \(g_B\) is \(D_mF\), where \(D_m\) contains the original cosine means.
The two cross terms and the square of the linear response remove exactly \(D_mVD_m\) once.
The remaining covariance is \(S+E\) of v122 (13).
The entrywise fourth powers of \(V\) sum to \(o_{T_+}(s/\mu^2)\), and those of the cosine covariance sum to at most \((p+1)N/(\epsilon\mu)\) by its trace and (5).
Cauchy–Schwarz on the mixed term gives \(\|E\|_{\mathrm F}=o_{T_+}(\sqrt{s}/\mu)\).
The orthogonal projection onto the range of \(F\), conjugated by \(D_m^{-1}\), has rank \(|B|\) and norm at most \((3c/4)^{-2}\).
After multiplication by \(\mu\), the trace against \(S\) costs at most \((3c/4)^{-2}|B|\) by (6), and that against \(E\) costs \(o_{T_+}(s)\).
This yields (16) with precision \(\mu F^*F\), finite expected quadratic terms and \(C_4\) independent of \(T_+\), uniformly in sufficiently large \(n\).

The comparison density integrates to one by removing \(q_B\) first, then all block factors in reverse order, then the standard terminal Gaussians and \(f^-\).
Within a block each test depends on \(y,w_{<r}\) alone as parameters.
The integration requires no conditional independence of the true variables given \(Y\).
For the actual density \(\rho\) and this comparison \(\widetilde\rho\),
\[
 \mathcal I-\mathbb E\log\frac{\widetilde\rho}{f^-\Phi}
   =\mathbb E\log\frac{\rho}{\widetilde\rho}\ge0 .
\]
All factors are positive and the log ratios integrable, since the torus log densities are bounded at fixed input and length.
This verifies the sign and adds (15) over groups and blocks and (16) once.

### Limits and scope

The group gain summed over \(K\) blocks is \(N\mu\sum_i\lambda_{i,P}\) before costs.
Combining with the dispersed gain, (4), (7) and (12), take \(n\to\infty\) at each fixed input.
Division by \(N\mu=KA's\) bounds the group costs by \(C_3/A+2b\alpha\) since \(\sum_i m_i\le s\) and \((A+1)/A'\le2\).
The earlier sites and the fixed dispersed cost together contribute at most \((2R/a+C_4)/(KA)\).
For fixed \(K,A\) the input limit removes the error at \(T_+=K(A+1)\), leaving
\[
 p_*+\lambda\le 1+b(\zeta+\eta)+\epsilon+C_3/A+2b\alpha+(2R/a+C_4)/(KA).
\]
No convergence of the separate filtered depth fractions is required.

The partition and full-box extractions precede the tests.
After the choices of \(\eta,\epsilon,\alpha\), one can fix \(H\), then any sufficiently large \(A\), then \(R\), then \(\tau\), all before \(K\).
Letting \(K\) grow first absorbs even an arbitrarily large fixed amplitude.
Letting \(A\) grow next removes \(C_3/A\) before the loss parameters tend to zero.
Both initial subsequential limits survive each extraction for fixed \(\zeta\), so the final discard loss can also tend to zero.
An empty \(B\) has zero shift and unit test density.
For \(p=0\) only the original fields and the dispersed estimate remain, with \(R=1\).
The proof covers bounded and growing \(s\) and uses no spacing hypothesis on the other roots.

If \(\lambda_P\to1\), nonnegative pressure gives \(p_P(\mu)=o(\mu)\).
The quotient consequence of v111 still requires a nontorsion algebraic unit with no conjugate on the unit circle.
The general periodic consequence of v113 requires irreducibility, \(d\log(2n)=o(n\mu)\) and \(\log|H_x|\ge(1-o(1))n\mu\).
I read the opening discussion of linear recovery as motivation for the fourth-moment test.
The argument establishes neither impossibility of every linear method nor existence of shrinking integer inputs.
It leaves open the availability of sufficient separated depth at one scale and the upper cost of a nonzero integral class.

### Fixed evidence and source scope

I compared the earlier findings and bindings below with the selected decisions in [v85](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost), [v90](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale), [v107](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means), [v108](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count), [v111](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral),
[v113](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure), [v119](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon), [v120](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression), [v121](../../claims/Yin_C_G0933_v121.md#decision-separation-by-differences) and [v122](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) at the indicated uses.
The prefixes of v85, v90, v107, v108, v111, v113, v119, v120, v121 and v122 match the respective reviewed SHA-256 digests at 25,902, 27,933, 21,886, 16,384, 13,078, 12,705, 31,369, 28,373, 18,281 and 32,720 bytes.
The earlier coverage applies to those inputs.
I checked the changes for filtered subsets, the enlarged field vector and the simultaneous observation directly.

I found the retained source evidence sufficient at statement and convention depth.
I accept Tao11 Theorem 1.7.15 in the preliminary edition, printed pp. 200–201, for nonnegative Borel functions on the sigma-finite products of Haar, Lebesgue and counting measures, splitting integrable functions into their two signs.
The repeated order in the display of Theorem 1.7.21 is unused.
For the input arguments I accept Hen02 Theorem 1.3 for the full-rank Euclidean lattices, Tao08 Theorem 5.4 with both inputs the same finite remainder, and Tao10b Theorem A.10 at enlargement one in the finite cyclic group.
The last use counts the subgroup independently and uses integer coefficients on group elements.
The Fejér calculation uses only the kernel, with no Lipschitz approximation rate.
The additional attribution records below concern steps also proved locally.
I did not reopen the original editions or audit their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v124 statement](../../claims/Yin_C_G0933_v124.md#statement) | Exact quantifiers, Haar normalization, (1), (2) and the full-depth consequence. |
| [Finding](#finding) | [C933 v124 partition](../../claims/Yin_C_G0933_v124.md#partition) | Subsequences, groups, filters, (3) and the total discard in (4). |
| [Finding](#finding) | [C933 v124 fields](../../claims/Yin_C_G0933_v124.md#fields) | Augmented iteration, both covariance bounds, terminal means and deletion in (5)–(7). |
| [Finding](#finding) | [C933 v124 meshes](../../claims/Yin_C_G0933_v124.md#meshes) | Filtered minors, full boxes, analytic family, uniformity and oscillation in (8)–(10). |
| [Finding](#finding) | [C933 v124 translation](../../claims/Yin_C_G0933_v124.md#translation) | Parameter choices, paired recursion, radians and one earlier-site cost in (11)–(12). |
| [Finding](#finding) | [C933 v124 tests](../../claims/Yin_C_G0933_v124.md#tests) | Block indices, residual signals, compensation, Borel lists and individual recovery in (13)–(14). |
| [Finding](#finding) | [C933 v124 density](../../claims/Yin_C_G0933_v124.md#density) | True-bin estimate, covariance, dispersed test, integration and relative entropy in (15)–(16). |
| [Finding](#finding) | [C933 v124 limits](../../claims/Yin_C_G0933_v124.md#limits) | Normalization, dependence of constants, all extractions and successive limits. |
| [Finding](#finding) | [C933 v124 scope](../../claims/Yin_C_G0933_v124.md#scope) | Conditional applications and the remaining arithmetic requirements. |
| [Finding](#finding) | [C933 v90 statement](../../claims/Yin_C_G0933_v90.md#statement) | Definition of the integral with the negative exponent only. |
| [Finding](#finding) | [C933 v90 elementary](../../claims/Yin_C_G0933_v90.md#elementary) | Nonnegative character weights and fixed-input limit without an exterior-count restriction. |
| [Finding](#finding) | [C933 v121 statement](../../claims/Yin_C_G0933_v121.md#statement) | Common rounding and lag convention, mixed sumsets, Theorem 1 and the order of its constants. |
| [Finding](#finding) | [C933 v121 decomposition](../../claims/Yin_C_G0933_v121.md#decomposition) | Theorem 2 with arbitrary starting subsequence, boxes, remainder and discard. |
| [Finding](#finding) | [C933 v121 partition](../../claims/Yin_C_G0933_v121.md#partition) | Diagonal truncation, transfer to the remainder scale and merging. |
| [Finding](#finding) | [C933 v121 means](../../claims/Yin_C_G0933_v121.md#means) | Arbitrary integral characters, monotonicity, endpoint and difference means. |
| [Finding](#finding) | [C933 v121 separate](../../claims/Yin_C_G0933_v121.md#separate) | Short shifts, attenuation and the small-arc bound for the target. |
| [Finding](#finding) | [C933 v121 choice](../../claims/Yin_C_G0933_v121.md#choice) | One tuple per target, positive shifts and threshold fixed before attenuation. |
| [Finding](#finding) | [C933 v108 fields](../../claims/Yin_C_G0933_v108.md#fields) | Maximal fixed point, comparison from above and the convexity inequality. |
| [Finding](#finding) | [C933 v107 profile](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy identity, translation of the finite field law and last-field integration. |
| [Finding](#finding) | [C933 v119 fields](../../claims/Yin_C_G0933_v119.md#fields) | Terminal deletion at unchanged earlier fields and limiting log increments in (5). |
| [Finding](#finding) | [C933 v122 fields](../../claims/Yin_C_G0933_v122.md#fields) | Phase Hessian with the additional filtered entries held fixed. |
| [Finding](#finding) | [C933 v119 gaussian](../../claims/Yin_C_G0933_v119.md#gaussian) | Paired orthonormal coordinates, determinant multiplicities and independent summands. |
| [Finding](#finding) | [C933 v108 statement](../../claims/Yin_C_G0933_v108.md#statement) | Real past sequences and the original normalization of the fourth moment in (1). |
| [Finding](#finding) | [C933 v108 energy](../../claims/Yin_C_G0933_v108.md#energy) | Theorem 2 at the remainder scale without the full-depth premise. |
| [Finding](#finding) | [C933 v108 upper](../../claims/Yin_C_G0933_v108.md#upper) | Sufficient direction from ordered near-equalities to vanishing fourth moment. |
| [Finding](#finding) | [C933 v107 test](../../claims/Yin_C_G0933_v107.md#test) | Smooth weight and second differences in (10) alone. |
| [Finding](#finding) | [C933 v108 norm](../../claims/Yin_C_G0933_v108.md#norm) | Uniform two-sided estimate (8) at fixed scaled separation. |
| [Finding](#finding) | [C933 v120 statement](../../claims/Yin_C_G0933_v120.md#statement) | Only the box parameters, bounded errors and possible label collisions in (2). |
| [Finding](#finding) | [C933 v120 rows](../../claims/Yin_C_G0933_v120.md#rows) | Truncated Gram bound, reversal and real minors before applying the multiplier. |
| [Finding](#finding) | [C933 v120 steps](../../claims/Yin_C_G0933_v120.md#steps) | Successive minima, projection, independent limits and a surviving coordinate. |
| [Finding](#finding) | [C933 v120 meshes](../../claims/Yin_C_G0933_v120.md#meshes) | Time multiplicity, uniform weights and exact interpolation on the full mesh. |
| [Finding](#finding) | [C933 v120 flat](../../claims/Yin_C_G0933_v120.md#flat) | Derivative bounds, multiplicity in a strip and both ways to exclude constant differences. |
| [Finding](#finding) | [C933 v120 oscillation](../../claims/Yin_C_G0933_v120.md#oscillation) | Analytic slices, compactness and quadrature for each sufficiently large fixed frequency. |
| [Finding](#finding) | [C933 v85 torus](../../claims/Yin_C_G0933_v85.md#torus) | Propagation of the first coordinates by the full monic recurrence. |
| [Finding](#finding) | [C933 v119 comparison](../../claims/Yin_C_G0933_v119.md#comparison) | Translated density, earlier-site bound and comparison by expected log ratios. |
| [Finding](#finding) | [C933 v119 lists](../../claims/Yin_C_G0933_v119.md#lists) | Compact witnesses, parity and the common-vector estimate in (15). |
| [Finding](#finding) | [C933 v120 density](../../claims/Yin_C_G0933_v120.md#density) | Countable Gaussian mixture, rounding covariance and determinant with no inverse norm loss. |
| [Finding](#finding) | [C933 v122 dispersed](../../claims/Yin_C_G0933_v122.md#dispersed) | Reference integer, paired Gaussian and (3)–(4) including the empty set. |
| [Finding](#finding) | [C933 v122 rows](../../claims/Yin_C_G0933_v122.md#rows) | Reversed rows, fourth-power sum (A) and the duration-independent loss in (6). |
| [Finding](#finding) | [C933 v122 compensation](../../claims/Yin_C_G0933_v122.md#compensation) | Common shifts on repeated bases, conditioning, nets and uniform per-test probability in (9). |
| [Finding](#finding) | [C933 v122 density](../../claims/Yin_C_G0933_v122.md#density) | General sign-symmetric background and the density and gain in (10)–(12). |
| [Finding](#finding) | [C933 v122 covariance](../../claims/Yin_C_G0933_v122.md#covariance) | Linear response, Frobenius error and projection estimate in (13)–(14) and (B). |
| [Finding](#finding) | [C933 v122 addition](../../claims/Yin_C_G0933_v122.md#addition) | Subtraction using supplied variables, integration order and addition of the two gains. |
| [Finding](#finding) | [C933 v111 statement](../../claims/Yin_C_G0933_v111.md#statement) | Scope only, pressure premise for the hyperbolic quotient consequence (3). |
| [Finding](#finding) | [C933 v113 statement](../../claims/Yin_C_G0933_v113.md#statement) | Scope only, pressure premise and other hypotheses for the general periodic implication after (1). |
| [Finding](#finding) | [Tao11 fubini](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the mixtures, product densities and slice integrals. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#hen02-u001) | Theorem 1.3, upper product bound for the v120 lattices. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | Successive Euclidean lengths and the volume convention. |
| [Finding](#finding) | [Tao08 energy](../literature/Tao08/Yin_U001.md#energy) | Corrected v3, Theorem 5.4 from (i) to (iv) for v121's positive-energy subsets. |
| [Finding](#finding) | [Tao10b proper progression](../literature/Tao10b/Yin_U001.md#proper-progression) | Theorem A.10, published p. 173, uniform rank and size at enlargement one. |
| [Finding](#finding) | [Tao10b properness](../literature/Tao10b/Yin_U001.md#properness) | Definitions A.7–A.9, subgroup label and group generator convention. |
| [Finding](#finding) | [Tao10 Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Proposition 9 kernel formula only, scaled by the reciprocal order in v121. |
| [Finding](#finding) | [Tao08 triangle](../literature/Tao08/readme.md#triangle) | Attribution of the finite sumset injection to Lemma 3.2. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | Cauchy–Binet with transpose on real coordinates in v120. |
| [Finding](#finding) | [Mit20 zero](../literature/Mit20/readme.md#zero) | Proposition 0 attribution for the analytic derivative zero set raised in R2136. |
| [Finding](#finding) | [GMPW14 bounds](../literature/GMPW14/readme.md#bounds) | Section 2 attribution of the uniform normalized kernel comparison raised in R2123. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | v85 evidence and bindings for full recurrence and translation. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 evidence and bindings for fixed-input limit and its distinction from the bounded-count theorem. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | v107 evidence and bindings for entrywise positivity and the smooth cutoff. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | v108 evidence and bindings for field iteration, separated norms and sufficiency of the count. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | v111 evidence and bindings for scope of the quotient implication. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | v113 evidence and bindings for pressure, subgroup and error conditions for the periodic implication. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | v119 evidence and bindings for deletion, Gaussian conventions, comparison law and list argument. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | v120 evidence and bindings for minor, full lattice, repeated times, functional, oscillation and determinant. |
| [Finding](#finding) | [R2137](Yin_R_G2137_v1.md#finding) | v121 evidence and bindings for both theorems, retained fractions, mean and filter quantifiers. |
| [Finding](#finding) | [R2138](Yin_R_G2138_v1.md#finding) | v122 evidence and bindings for row bounds, compensation, general background, duration dependence and joint comparison. |
