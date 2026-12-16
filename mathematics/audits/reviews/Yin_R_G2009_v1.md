---
author: Yin
---

# Independent review of the action charged for localized packets

<a id="finding"></a>
## The growth estimate fails for several expanding modes

I cannot support the whole of [C798 v3](../../claims/Yin_C_G0798_v3.md#statement).
The lower ratio in (11) fails as an inference from the weighted shift, and the proof uses it essentially in (13) and (22).
This leaves (4) for general exterior count, its full extension to \(C_N\), the corresponding assertions for bounded or growing \(m>1\), and the unrestricted (27) and root-count conclusion unproved here.
I support (2)–(3) for all the stated inputs, the one-mode case of (4), the quantitative Salem assertion (5), the separate Salem divergence argument and (24)–(26) at the stated scope of the placement calculation.
The gap gives no counterexample to (4) or (27).

At 2026-12-16T00:32 UTC I made this review as a separate agent for Yin, the human record author, outside all development of the proofs.
I verified the working file's SHA-256 before inspection as C9DA0DE0EB00F2995B2DA2234EEED4C550F273EBF3195E1A819FC3FCDF781D7B.
I read the assignment, rules and Task scope, the entire pre-decision v3 and the necessary mathematical texts, including the v2 statement and argument, without collaborator dialogue or a prior verdict on v3.
I formed the growth objection and my first findings on the surviving cases before consulting the dependency decisions and earlier review findings.
I then checked their bindings and applicability at the scopes below.
No local erratum was present at initial inspection.
At final verification I checked a newly added erratum reporting this finding, which identified no additional affected dependency.
This is an analytic proof review of that revision, with no substantive repair, assessment decision or Task completion review.

### The unsupported inference

For \(a=\mu/m\), the extreme singular values allowed by (8) lie in \([e^{-2\mu},1]\).
Since \(U_{i-1}=e^a T U_i\), the resulting bounds are
\[
 e^{-a}\le \frac{A_k(i)}{A_k(i-1)}\le e^{2\mu-a}.
\]
The last identity of (11) itself gives the lower endpoint \(e^{-a}\) whenever \(F^{(k)}_i=0\).
For \(m>1\) the real space of expanding solutions has dimension \(m\), counting conjugate pairs twice.
Evaluation at a single time has a nonzero kernel there, and differencing to any stated order is invertible on that space since every \(1-\beta^{-q}\ne0\).
Thus the nonvanishing of the past vector gives no such lower bound on its current coordinate.

There is a further obstruction even for the arithmetically constrained solutions if expanding moduli differ.
Under (4)'s hypotheses \(Y\) is bounded and \(Z\ne0\).
Since \(Y-Z\) vanishes before \(j_*\ge d\), its generating function over nonnegative indices satisfies
\[
 \sum_{i\ge0}(Y_i-Z_i)z^i
   =\frac{z^d\sum_{j\ge0}\kappa_j z^j}{z^dP(1/z)}.
\]
The identity follows coefficientwise from the recurrence.
Inside the unit disk the poles are precisely the reciprocals of the active expanding roots, since the series for \(Y\) is analytic there and (7) gives simple fractions for \(Z\).
The integer numerator cannot cancel just some of the roots of the irreducible reversed polynomial.
Hence every expanding root occurs, also after differencing.
If \(\lambda=\min_{\beta\in\mathcal B}\log|\beta|<a\), independence of the fixed past eigenvectors gives \(A_k(i)\ge c_{P,Z,k,q}e^{\lambda i}\) with a positive constant, by taking a coordinate at a slowest root.
Iteration of (11) backwards would give \(A_k(i)\le A_k(0)e^{ai}\) for \(i<0\), a contradiction as \(i\to-\infty\).
This conditional test leaves open whether inputs with arbitrarily small positive measure exist.

The bands are disjoint as sets by the level spacing and \(2\rho Q^{-1/8}<Q^{-1/4}\).
The claimed monotone traversal and \(\#B\le 2m/\mu\) do not follow.
The telescoping in (13) treats \(I\) as one interval, and (22) explicitly uses \(e^{a(t-i)}\le A_k(t)/A_k(i)\) to remove the exponential weights.
The latter comparison and the control of \(w\sqrt{\#B}\) in (23) are missing for the general small-difference case.
The pointwise estimate (21) cannot on its own control accumulated error on such sets.
Thus merely changing the sign in the lower ratio does not validate the argument.

### Forcing, the common shift and the Salem estimate

The two unit end coefficients determine the homogeneous continuation in both directions.
Before \(j_*\) it agrees with \(Y\), and the first nonzero integer discrepancy propagates integrally using the full coefficient row.
The row retains every free reciprocal coefficient, of rank \(d/2\) at even reciprocal degree.
This checks the observation used in (6) without inferring an estimate from rank alone.
Vandermonde inversion on consecutive samples and decay at negative infinity eliminate all nonexpanding modes.
The first discrepancy gives \(|Z_{j_*}|\ge1/2\) in (2) and a nonzero value under the error bound in (4).
The loss of the first coordinate in the shift has rank one, so the determinant in (8) gives (9).
At \(a=0\) subtracting the present coordinate leaves at least \(|Z_{j_*}|^2/(e^{2\mu}-1)\) in the past.
The lower curvature \(2\pi^2\) gives \(V(x)\ge\pi^2 x^2\).
Only \(\ell\le i<j_*\) need Taylor corrections, at most \(d\) sites, with second-order coefficient at most \(\pi^2\csc^2(\pi\eta)\) on the margin-\(\eta\) segment.
This proves (3) for \(N\ge d\), including infinite nonnegative costs and the specified convention at \(u=0\).

The polar approximation costs \(1-e^{-2\mu}\le2\mu\) in operator norm.
The half-open cubes give \(q\le Q^m\) and \(\mu q\le Q^{-1}\) even for varying \(m\).
Telescoping costs \(2\mu q\), while \(e^{aq}-1\le 2/Q\) and the phase error is at most \(2\pi/Q\), within \(12/Q\).
For \(m=1\) each difference is a single nonzero mode and its norm ratio is exactly \(e^\mu=e^a\).
Thus the intervals and their length bound hold in this case.
The endpoint difference in squared norms in (13) is at least \(v^2\) for small \(\mu\), since its limiting coefficient is \(3/2\).
With \(2\mu\le p\le4\mu\) this gives the stated mass.
The shift over at most \(Q^{1/2}\) steps changes the logarithm by at most \(3/\sqrt Q\), as required in (14).

I checked (15) uniformly for \(1\le k\le K\).
The translated mean loses at most \(2D_0W/J\), doubling for the squared moduli, and Cauchy–Schwarz leaves diagonal weight \(1/D_0\) and total off-diagonal weight below one.
After \(k-1\) differences the factorial normalization gives slope magnitude \(|\lambda|W^{k-1}\prod (u'-u)\).
It is at least \(Q^{-3/(8k)}\), and the logarithmic upper bound in v3 tends uniformly to minus infinity since \(k^2=o(\log Q)\).
This includes \(k=1\) with the empty product.
The geometric sum bound \(1/(2Jb_1)\le Q^{-1/(8k)}\) and \(D_0W/J\le4Q^{-7/(64k)}\) absorb rounding.
The error \(20Q^{-1/(64k^2)}\) suffices because \(1/D_0\le2Q^{-1/(64k^2)}\), and \((\log Q)/(k^2 2^k)\to\infty\) uniformly.
Hence the iterated square roots still give cancellation.
I checked [Tao08b, Lemma 1, (3) and its proof](https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/) directly for the consecutive-shift method.
The growing stride and all constants in (16) are justified locally.

In (17) the leading factorial coefficient has the required size on \(I_+\), and \(J^{k+1}\le Q\) leaves a remainder \(O(v)=o(1)\).
Integer discrepancies preserve the phase exactly.
The sine-square loss is at most \(\pi/8\), leaving more than \(1/16\) in the limit.
Mass \(v^2/(8\mu)\) with \(|f_i|\le2v\) needs at least \(1/(32\mu)\) sites, each translated site having multiplicity at most \(J\).
This gives \(1/(512\pi^2\mu)\) in (19).
In the one-mode case (9) is equality in modulus, so \(I_+=I\).
The numbers of levels and orders are at least \((\log Q)/(8\log4)\) and \((\log\log Q)/(4\log2)\) for large \(Q\).
Their product and \(\log Q\sim X\) give the one-mode bound with absolute constants.

For completeness, in the other branch the quantity rounded to \(h\) is at least \(Q^{3/(16k)}\), so the relative loss to power \(k\) tends uniformly to zero.
The factorization with \(M_h\) gives \(\epsilon_h=O(kh/Q)\) with \(kh\le Q^{1/2}\), proving (20)–(21).
Conditional on the missing comparisons, the norm error in (22) would be \(o(h^kv/\sqrt\mu)\), and \(1/(2\sqrt8)>1/8\) leaves the claimed margin.
The integer coefficients and the strict half-integer cutoff justify the distance in (23).
The factor \(2^k\le\sqrt{\log Q}\) would leave \(Q^{1/16}/(8\sqrt{\log Q})-\sqrt2 Q^{1/32}\to\infty\).
These numerical checks do not supply the missing comparisons.

### Wave costs, limits and the prescription in ST2–ST3

For Salem inputs \(m=1\) and \(X=\tfrac12\log(1/\mu)\).
The packet has the required past and forcing, and Cauchy–Schwarz bounds \(w\) by \(\sqrt{s}\Delta\).
In ST2, \(16s^{3/2}\Delta\le u_N<\eta<1/4\) gives \(\sqrt{s}\Delta<1/(64s)\).
The one-mode estimate therefore gives (5) uniformly in every remaining packet parameter and in \(s\).
For the separate divergence proof, \(M\mu\to1\) makes the normalized integral comparison cost \(O(A\mu+1/A)\) at \(l=1\).
For fixed \(l>1\) the new amplitude divided by \(A\mu\) tends to the positive shift difference.
This transfers both limits to \(l-1\) before \(D_0\) increases.
The bounds \(\mu^{-1/4}\) and \(\mu^{1/4}\) give uniformity over the block starts, independently of the nonzero amplitude and its sign.
Each disjoint range has \(\log(1/\mu)/(2\mu)+O(1)\) sites and loses fewer than \(M\) sites.
The cost of at least \(M/16\) per full block gives \(\liminf\mu E/\log(1/\mu)\ge L_0/32\) for each fixed \(L_0\), sufficient for divergence.

I checked v2 MP1, MP2, MP4 and MP5 against the fixed-input prescription and the independent R1019 finding.
The difference law has masses \(1/4,1/2,1/4\), giving the factor \(\cos^2(\pi t)\).
The first \(d\) character vectors form a basis, so division by the monic minimum and normalized Haar integration select exactly the zero differences.
Concatenation gives supermultiplicativity and identical words give \(p_n\ge2^{-n}\).
Thus Fekete's lemma applies to the finite-valued nonnegative subadditive sequence \(-\log p_n\), giving \(h_2=\log R\) in natural units.
The steering averages use both products and distinct ratios of frequencies, with errors below \(1/(16s)\) per frequency.
The resulting second moment for \(z\ne0\) is at least \(7\|z\|^2/16\), exceeding the \(\|z\|^2/8\) bound under failure to find the required negative projection.
The convex endpoint bound with \(K=16s^{3/2}\) permits a separate choice for each state in each length-\(L\) block.
The emitted prefix costs \(K\Delta\), the two geometric tails cost \(e_N\), and the quadratic remainder on \(n<2NM\) sites costs at most \(2\pi^2\csc^2(\pi\eta)MNu_N^2\).
These bounds give total action at most \(MC_N\).

Gaps exceeding \(\ell\) separate the observed forcing supports, giving distinct words and at least \(b_N^{M-1}/(MN)\) boxes at a common length.
The homogeneous perturbations stay canonical, preserve these words and cost at most \(1/4\) in action.
Their volumes are \(|\det V_P|(2\rho_{\rm box})^d\beta^{-(n-1)}n^{-d}\) with \(\rho_{\rm box}=\eta/(16d)\).
Thus the logarithmic losses in ST2 include \((d+1)\log(MN)+d\log2+\log b_N\), with the fixed positive prefactor retained.
Only for positive \(\Theta_N\) and eventually positive numerator does dividing by \(2NM\) give the ST3 lower bound, with \(n\ge(M-1)N+\ell+d\to\infty\).
The input, packet and \(N\) are fixed in this limit.
Neither seed existence nor an ST4 sequence is required.

For (26) the derivative on the positive part changes sign at \(e^{1+A}/B_0\).
Using \(b_N\le N\) gives (24) from (3) and (25) from \(C_N\ge E\) and (5), even after optimizing the packet and spacing at each input.
An empty collection or a failed positivity test contributes zero by convention.
For fixed \(r>0\) the charge \(rE/2\) dominates both the stated \(\log B_0\) and any fixed \(c_0/\mu\) asymptotically.
The squared Fourier modulus for \(k\) independent convolutions uses \(r=2k\), and the example pays \(k(E+C)\) with a nonnegative error allowance.
This excludes a certificate of size \(e^{-c_0/\mu}\) from the specified Salem calculation eventually along any such sequence.
It gives no upper estimate on the actual deficit or the contribution of other orbits and settles neither alternative of Lehmer's problem.

### General charges and source scope

The large-error branch is valid independently of the gap.
Failure of either error test gives \(w^2\ge1/(64m)\), so \(C_N\ge d/(64m)\).
I accept Vou96, Corollary 2, at the retained statement scope.
The unit is nonzero and nontorsion of degree \(d\ge2\), with total measure \(\mu=d\,h\) in logarithmic units.
Thus \(d>\exp((2/\mu)^{1/3})/3\), sufficient since \(m,X\le\log(1/\mu)\) when \(X>1\).
The same degree estimate gives \(X\to0\) for a shrinking hyperbolic reciprocal record since inversion pairs the roots and \(m=d/2\).
For bounded \(X\) the convexity bound on \(e^{2\mu}-1\) in (3) suffices for (27) on each fixed bounded range.
If the large-\(X\) estimate held generally, bounded \(m\) would give \(X\gg\log(1/\mu)\) and \(m=o(\log(1/\mu))\) would give \(X\to\infty\).
Likewise (26) and (27) would give the claimed necessary condition after dropping the favorable term \(-\mu\log(2e)\) from the upper bound on \(\tau c_3(1+X\log(1+X))\).
The unverified small-error branch for several modes prevents these general conclusions.

I reused the identified source inspections for normalization, the degree theorem, the subadditive limit, the record comparison and the stated method attributions.
I found no missing bibliographic identification for those uses.
I did not re-audit the original source proofs.
The rank-one defect, simultaneous approximation and averaging comparisons supply no lower growth estimate for the weighted past.
The quartic packet antecedent, periodic maximum and hyperbolic quotient estimates supply no general replacement for (11).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0798_v3.md#origin) | Fixed-input comparison and the question about uniform placement gains. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0798_v3.md#statement) | All hypotheses and (1)–(4), including varying exterior count, error tests and the charged extension. |
| [Finding](#finding) | [Salem and other limits](../../claims/Yin_C_G0798_v3.md#salem) | Uniform (5), admissibility, bounded and growing counts and the distinction between the cases. |
| [Finding](#finding) | [First forcing](../../claims/Yin_C_G0798_v3.md#proof) | Integer continuation, full arithmetic observation, mode elimination, (6)–(9) and the two first-forcing constants. |
| [Finding](#finding) | [Time intervals](../../claims/Yin_C_G0798_v3.md#intervals) | Polar factor, simultaneous shift, (10)–(14), failed ratio, disjointness and band lengths. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_G0798_v3.md#oscillation) | Growing-order uniformity, shifted means, polynomial truncation, phase comparison and counting in (15)–(19). |
| [Finding](#finding) | [Small differences](../../claims/Yin_C_G0798_v3.md#small) | Rounding, factorization, half-integer cutoff and missing norm and cardinality controls in (20)–(23). |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0798_v3.md#summation) | Orders, levels, degree cost of large errors and substitution of the Salem wave bound. |
| [Finding](#finding) | [Direct proof](../../claims/Yin_C_G0798_v3.md#direct) | All fixed-order limits, signs, uniform block estimates, discarded sites and divergence. |
| [Finding](#finding) | [Placement](../../claims/Yin_C_G0798_v3.md#placement) | Original digit law, ST2–ST3 prescription, (24)–(26), supremum and other charged weights. |
| [Finding](#finding) | [Expanding roots](../../claims/Yin_C_G0798_v3.md#many-modes) | Bounded and large \(X\) in (27) and conditional necessity of the root count. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0798_v3.md#limits) | Source roles, record comparison and exact limits of the certificate. |
| [Finding](#finding) | [V2 statement](../../claims/Yin_C_G0798_v2.md#statement) | Fixed Salem hypotheses, law, rate, steering quantifiers and costs. |
| [Finding](#finding) | [V2 packet](../../claims/Yin_C_G0798_v2.md#multiple-neutral-packet-definition) | Forcing, tails, margin, wave amplitude, exact ST2 hypotheses, ST3 and ST4 boundary. |
| [Finding](#finding) | [V2 proof](../../claims/Yin_C_G0798_v2.md#complete-argument) | The packet argument as used in v3, with MP3 and MP6 read for scope only. |
| [Finding](#finding) | [V2 argument](../../claims/Yin_C_G0798_v2.md#multiple-neutral-packet-argument) | MP1–MP5 as used for the law, steering, placement and rate, independently of seed construction. |
| [Finding](#finding) | [MP1](../../claims/Yin_C_G0798_v2.md#mp1-the-exact-torus-formula-and-original-radius) | Character basis, Haar formula, exact digit differences and full entropy limit. |
| [Finding](#finding) | [MP2](../../claims/Yin_C_G0798_v2.md#mp2-a-simultaneous-steering-lemma-with-its-full-cost) | All frequencies, moments, state-dependent choices and constants. |
| [Finding](#finding) | [MP4](../../claims/Yin_C_G0798_v2.md#mp4-many-genuine-placements-with-bounded-combined-neutral-waves) | Wave phases, tail costs, assignment, Taylor bound, forcing words and common length. |
| [Finding](#finding) | [MP5](../../claims/Yin_C_G0798_v2.md#mp5-the-full-d-dimensional-box-and-logarithmic-comparison) | Full volume, margin, logarithmic losses, positive numerator and fixed-input limit. |
| [Finding](#finding) | [V2 decision](../../claims/Yin_C_G0798_v2.md#decision-whole-reviewed-2026-10-26) | Exact selected statement, argument and applicable v2 review. |
| [Finding](#finding) | [R1019](Yin_R_G1019_v1.md#whole-v2-multiple-neutral-packet-finding) | Independent v2 coverage of the packet, original law and conditional amplification only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1, one-variable total logarithmic measure with monic leading coefficient. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound on degree times height, for large errors and the record comparison. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author v1, normalization on p. 1 and corollary on p. 4. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#retained-dependencies-and-unchecked-scope) | Published Lemma 2.2, nonnegative subadditive limit for the negative log collision probability. |
| [Finding](#finding) | [CFMZ26](../literature/CFMZ26/Yin_U002.md#cfmz26-u002) | HTML v1, Definition 3.2 and Proposition 3.4 as quartic antecedents only. |
| [Finding](#finding) | [CFMZ26 packet](../literature/CFMZ26/Yin_U002.md#positive-torus-and-localized-packet) | Single neutral wave, localized tails and margin. |
| [Finding](#finding) | [CFMZ26 amplification](../literature/CFMZ26/Yin_U002.md#positive-torus-formula-and-amplification) | Original character law and quartic placement charge as comparison. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | ArXiv v4, pp. 15–16, cyclic quadratic form and defect calculation only. |
| [Finding](#finding) | [C345 v570](../../claims/Yin_C_G0345_v570.md#matrix) | Contracting realization and rank-one loss as method attribution. |
| [Finding](#finding) | [R562 v707](Yin_R_G0562_v707.md#finding) | Earlier independent coverage of that singular-value calculation. |
| [Finding](#finding) | [C933 v62](../../claims/Yin_C_G0933_v62.md#application) | Input-vector realization of the defect, for comparison only. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Independent coverage of the normalization and the scope of the BV20 and Vou96 checks. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation space and rational rank of the full row. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the perturbation coordinates and rank convention. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | PDF p. 8, simultaneous approximation denominator and errors as attribution. |
| [Finding](#finding) | [C927 v4](../../claims/Yin_C_G0927_v4.md#differences) | Shifted-average argument with a stride, without the torsion conclusions. |
| [Finding](#finding) | [R1519](Yin_R_G1519_v1.md#finding) | Independent coverage of the earlier boundary and diagonal terms and the Tao08b attribution. |
| [Finding](#finding) | [Source registry](../../literature/references.bib) | Identifications for the cited works, including the Tao08b article of 14 June 2008, Lemma 1, (3) and proof linked above. |
| [Finding](#finding) | [C345 v677 statement](../../claims/Yin_C_G0345_v677.md#statement) | Fixed convolution power and the packet hypotheses of the comparison. |
| [Finding](#finding) | [C345 v677 spacing](../../claims/Yin_C_G0345_v677.md#spacing) | Inverse-square spacing, margin and the nonnegative allowance in the charge. |
| [Finding](#finding) | [C345 v677 integration](../../claims/Yin_C_G0345_v677.md#collision) | The charge \(k(E+C)\), number of choices and fixed-packet order of limits. |
| [Finding](#finding) | [R562 v814](Yin_R_G0562_v814.md#finding) | Independent coverage of that charge and integration, excluding the separate frequency construction here. |
| [Finding](#finding) | [C345 v581](../../claims/Yin_C_G0345_v581.md#integral) | Haar identity with exponent \(2k\) and existence of the entropy rate. |
| [Finding](#finding) | [R562 v718](Yin_R_G0562_v718.md#finding) | Independent review of the convolution law and rate at this interface. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict degree minima, unit reduction and reciprocity of small records only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, strict threshold for nonzero algebraic integers other than one. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record and reciprocity reduction. |
| [Finding](#finding) | [C345 v620](../../claims/Yin_C_G0345_v620.md#statement) | Hyperbolic quotient hypotheses for comparison only. |
| [Finding](#finding) | [C345 v638](../../claims/Yin_C_G0345_v638.md#statement) | Arbitrary numerator width with no unit-circle pole, for comparison only. |
| [Finding](#finding) | [C345 v663](../../claims/Yin_C_G0345_v663.md#statement) | Angular bounds under hyperbolicity, for comparison only. |
| [Finding](#finding) | [C345 v579](../../claims/Yin_C_G0345_v579.md#statement) | Fixed-input maximum of individual periodic Fourier amplitudes, for comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and the unrestricted alternatives as scope checks. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure on all nonzero integer polynomials and the limits of this obstruction. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 observation requirement as context only. |
