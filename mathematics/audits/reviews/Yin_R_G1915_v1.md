---
author: Yin
---

# Simultaneous interior root limits under convolution and circular heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:21 UTC I found the full mathematical argument of [C917 v207](../../claims/Yin_C_G0917_v207.md#statement) supported for fixed \(P\), even \(N\to\infty\) and finite limiting scaled time \(t\ge0\).
This includes the [three equivalent assertions](../../claims/Yin_C_G0917_v207.md#test) for arbitrary neutral padding and for the prescribed padding, and the [necessary multiplicity bound](../../claims/Yin_C_G0917_v207.md#cost).
The formulation with (5) retains the conjugation-compatible choice of interior roots in assertion 3.
I found two attribution omissions, identified below, with no unresolved mathematical premise.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the task context, fixed locator, digest and requested checks.
Before inspecting the claim I verified the working file's SHA-256 `8A809047E6419D2E93703CFB7697FD2C6A15931441A8BADEBEAC4E68E176C3CD`.
The review covers all 333 lines (20,348 bytes) before any decision append.
I read the applicable rules and Task materials, including the allocation's caution about bounded degrees in v202.
I examined v207, the necessary mathematical arguments and source evidence and formed my first findings before consulting the dependency decisions and review findings.
I then compared the earlier findings and bindings with the uses here and completed the source checks.
The first 595, 404, 286 and 279 lines of v193, v195, v203 and v206 match the reviewed digests in R1897, R1901, R1912 and R1911 respectively.
I found no local `mathematics/erratum.md` or relevant pending source objection.

### Uniform estimates for deletions

Each circle root \(u\) gives the entry \(-\bar u\), since the constant terms are one.
The unsigned multiplier for the second input is \(e_l(\mathbf b)/\binom Nl\).
For \(V_N\) the complex de Bruijn–Springer inequality and the unit end coefficients force all roots onto the circle.
For the larger polydisk each scaled factor has measure one, and scaling both vectors back costs \(r^{2l}\) at order \(l\).
Since \(r^2R<1\), an interior zero of the scaled composition would force its measure above its constant term in modulus.
Approximation by nonzero entries preserves the exclusion by strict Rouché comparison around any putative zero, as the limit still has constant term one.

With \(\delta=(r-1)/2\), the logarithmic derivative on the polydisk of radius \(1+\delta\) is bounded by \(1/\delta\) by the affine slice, including the constant case.
The aligned direction in the \(b\)-variables gives \(\sum_k|\partial_{b_k} L_i|\le\delta^{-2}\) on the unit polydisk.
Writing \(f=A+b_k B\) leaves numerator \(A B_{a_i}-A_{a_i} B\), independent of \(b_k\) and at most quadratic in \(b_j\).
After the swap, restoring \(b_k\) and comparing squared denominators costs at most \(((r+1)/(r-1))^4\) per interpolation term.
The three quadratic basis polynomials at \(-1,0,1\) have modulus at most two on the unit disk.
For each interpolation node the vector in the derivative sum differs from the original only at \(j\), independently of \(k\).
This controls \(N-1\) copies of the mixed derivative in modulus, and the same-vector argument of v203 controls \(N-2\) copies when the differentiated slot must also be omitted.
Segment integration therefore works uniformly at repeated and zero entries.

For \(x\ne0\), scaling just one vector excludes zeros in the open slot disk of radius \(1/|x|\) with the other entries of modulus at most one.
The two derivative ratios thus have modulus at most \(|x|\), and both vanish at zero directly.
Permuting zero slots and changing at most \(d+1\) other entries gives the stated errors, also when the first deletion precedes the second.
Conjugating the omitted kernel entry costs one such change after permutation.
Inverting the affine factors is uniform since their moduli are at least \(1-R\).
These facts give (7) and real symmetry in the limit.

### Coupling and convergence

The degree-\(l\) term survives \(N-l\) deletions in either vector when counted monomial by monomial.
The root logarithmic derivative gives the same average in (8).
The extra \(d\) entries have weight \(d/N\).
Along a common subsequence the Taylor coefficient bound one gives locally uniform convergence of the two maps, and weak convergence gives convergence of each moment.
Geometric tail bounds on compact subdisks then justify evaluation of the transforms at the moving maps.
The binomial ratio is \(1-l/N\) in (9), and conditioning on one image leaves a uniform permutation of the other \(N-1\) slots.

Put \(H_N=(1+G_{\sigma_N})/2\) and let \(q_{ij}\) be the double deletion ratio.
The coefficient of degree \(l\) in \(q_{ij}=H_Nr_{ij}-Dr_{ij}/N\) equals
\[
 (1-l/N)[x^l]r_{ij}
 +\sum_{s=1}^l [x^s]H_N\, [x^{l-s}]r_{ij}.
\]
For fixed \(l\) the diagonal factor is at least \(1/2\) eventually.
Cauchy's estimate in (7) and induction from constant term one give (10) uniformly in both indices, since the candidate coefficients stay bounded and \(\Re(1+G_\sigma)>1\).
The zero diagonal at \(l=N\) is never used.
Only fixed orders enter the averaged derivative identity, so the varying entries require just finitely many convergent moments at each order.

Cancelling \(1+a_i\omega\) leaves the ratio of integrals in the claim with denominator \((1+G_\nu(\widetilde\omega))/2\).
At argument zero the ratio is \(S_\nu(0)=-\int\bar u\,d\nu(u)\), also when this moment vanishes.
The other equation follows with the vectors reversed.
The Cayley numerator divided by \(1+G_\lambda\) vanishes at zero and has modulus below one, giving \(|S_\lambda|\le1\) by the stated circle argument.
On \(|y|=r'>|x|\) inside the disk the composed right side has modulus at most \(|x|\).
Rouché gives exactly one fixed point, since all solutions lie in \(|y|\le |x|\).
The second map is then determined, and the transform determines the measure by the inverse moments and their conjugates.
The subsequence argument thus gives full convergence.
If both first moments vanish, the zero pair solves (2) and \(G_\sigma=1\).
For Haar \(\mu\), \(\widetilde\omega=0\) and \(\omega(x)=xS_\nu(0)\).
For Haar \(\nu\), \(\omega=0\) and the limiting ratio is one.

### Moving the ratio by heat

The vertex interpolation in v203 extends the fixed \(d\) replacements to the complex factors of \(P\) with bounded cost depending on \(P\).
The all-ones comparison has approximating denominator \((1+\omega_N)^d\) of modulus at least \((1-R)^d\), so the \(O_{d,R}(1/N)\) error permits division for all sufficiently large \(N\).
Thus the initial ratio estimate is uniform over the allowed kernels.
In v193 exterior interactions cancel in pairs and the smaller radii contribute with the decreasing sign.
The discriminant in \(e^{-s}\) is nonzero at zero, where the polynomial is \(z^N+1\).
Continuity across the finitely many collisions prevents growth from zero measure, including an initial multiple root.
This applies to both \(V_N\) and \(K_N\).

Moving heat to the kernel preserves the uniform ratio bound at every scaled time, hence the spatial derivative bounds on smaller disks.
For the ratio \(R_N\) and the heated denominator \(B\), the product rule with generator \(D^2/N-D\) gives
\[
 \partial_u R_N+H D R_N=N^{-1}D^2R_N,\qquad
 H=1-2DB/(NB).
\]
Here \(H\) is the evolving circle transform.
In v195 the radial error vanishes and diagonal removal gives \(N(N-l)a_l\) in the angular pair sum, hence the same transport and viscosity for \(H\).
On \(Z'=ZH\), positivity keeps the backward path inside the terminal radius and gives the constant path at zero.
Integrating the bound \(2\rho'/[N(1-\rho)^2]\), with \(\rho=|Z|\), costs at most \(2/[N(1-R)]\) for the change in \(H\), including intervening collisions.
The ratio changes by \(O_{P,R}(t_N/N)\).

The neutral argument of v206 uses degree \(N\) here and duration \(t_N\).
Along a further weakly convergent subsequence of final probabilities, the final transforms converge locally uniformly to \(H_*\).
Integration gives initial point \(z\exp(-t_N H(t_N,z)+O_R(t_N/N))\), tending to \(w=z\exp(-tH_*)\).
The estimate along the path and compact containment give \(H_*=G_\sigma(w)\).
The exponential perturbation has modulus at most \(|z|\) on every comparison circle of radius between \(|z|\) and one.
This gives uniqueness by Rouché and removes the remaining subsequence choice.
The holomorphic left inverse \(W\mapsto W\exp(tG_\sigma(W))\) gives injectivity and \(w'\ne0\), with \(w(z)=z\) at zero time.
Evaluation of the initial estimate at these moving points proves (3).
No divisibility assumption in v203 enters these steps.

### Simultaneous interpolation, multiplicities and prescribed padding

The Hardy space contraction in v203 applies to both Schur functions, by integration on smaller circles and increasing limits of the weighted coefficient sums.
Its adjoint multiplies each evaluation kernel by the conjugate value.
Conversely \(1+y_i\overline{y_j}M_{ij}=c_i\overline{c_j}+M_{ij}\) makes the correspondence of Gram vectors well defined even with linear relations.
The two spans have identical dimension, so extending the isometry to a unitary is valid even for singular data.
The lower block gives \(g_i=(I-y_iD_0)^{-1}c\), and norm preservation gives the claimed modulus bound.
A unimodular target forces a zero diagonal and hence a zero row, so all values there must agree with the same unimodular constant.
This includes rank zero and, under conjugation symmetry, the constants \(1,-1\).
Consistent duplicates can be collapsed separately in each list.
Reflection averaging preserves the values, including at real nodes.

The radial densities have mass one and the stated inverse moments by orthogonality.
Weak compactness gives the representing probability, and real symmetry gives conjugation invariance.
With \(m\) available pairs, rounding the masses of \(\lfloor\sqrt N\rfloor\) arcs changes their summed absolute errors by at most \(2\lfloor\sqrt N\rfloor/m\).
This tends to zero for both degrees, and the vanishing mesh gives weak convergence after reflection, including atoms at either endpoint.

For necessity take a single subsequence for both input distributions and all targets.
The ratio has an interior holomorphic limit equal to one at zero, and its denominator before taking limits has no interior zeros.
Disjoint isolating circles give a strict Rouché comparison for all sufficiently large indices.
Each limiting order is at least the simultaneous incoming count \(n_i\).
Injectivity and \(w(0)=0\) make the \(u_i\) distinct and nonzero.
In (3) the limiting numerator vanishes at the targets, so \(p_i=\omega(u_i)\) is a root of \(P\), necessarily nonzero since \(P(0)=1\).
Real symmetry gives compatible assignments.
If \(P\) has no interior roots or \(\omega=0\), the required nonempty list cannot occur.
For any attained target \(\omega\) is nonconstant because it fixes zero and takes the nonzero value \(p_i\).
Since \(w'(z_i)\ne0\) and \(1+p_i\ne0\), the order is exactly \(m_{p_i}\operatorname{ord}_{u_i}(\omega-p_i)\).
For a common image \(p\), division of \((\omega-p)/(1-\bar p\omega)\) by the indicated disk factors is holomorphic.
Their moduli tend uniformly to one on circles approaching the boundary, so evaluation of the bounded quotient at zero gives
\[
 |p|\le\prod_{p_i=p}|u_i|^{\lceil n_i/m_p\rceil}.
\]
Negative logarithms give the required direction in (6), and the real part of each kernel at \(p_i\) is at least \((1-|p_i|)/(1+|p_i|)\).

With \(h_i=G_\sigma(u_i)=G_\mu(p_i)\), equations (1)–(2) give \(A_i=S_\mu(p_i)\), \(v_i=\widetilde\omega(u_i)\) and \(B_i=S_\nu(v_i)\).
Thus equal \(p_i\) require equal \(A_i\), and equal \(v_i\) require equal \(B_i\).
In particular \(v_i=0\) means \(A_i=0\) and \(h_i=1\), and still requires \(S_\nu(0)=p_i/u_i\).
Conversely the \(p_i\) are interior by hypothesis and \(|v_i|\le |u_i|\le |z_i|<1\), so both interpolations are at interior nodes.
Their values give \(p_i=u_i S_\nu(u_i S_\mu(p_i))\), so uniqueness gives \(\omega(u_i)=p_i\).
Hence \(G_\sigma(u_i)=(1-p_iA_i)/(1+p_iA_i)=h_i\), and uniqueness in the implicit equation for \(w\) gives \(w(z_i)=u_i\).
The same approximating polynomials work with \(t_N=t\) for the full tail of even degrees.
Rouché on arbitrarily small disjoint disks then gives simultaneous convergence, which implies assertion 1.
No sufficiency for prescribed higher multiplicities follows.

For the prescribed padding, \(\mu=\delta_{-1}\) gives \(S_\mu=1\), which can be chosen exactly when all \(A_i=1\).
Then \(h_i=(1-p_i)/(1+p_i)\), the first matrix is zero and \(v_i=u_i\).
Congruence by \(\operatorname{diag}(1+p_i)\) converts (5) to the normalized Pick matrix with zeroth row and column all ones.
Eliminating the positive pivot one gives the second matrix of (4) conjugated by the invertible diagonal of the nonzero \(u_i\).
This proves both positivity assertions, and the remaining diagonal inequalities already imply \(|B_i|\le1\).
The assignment of \(p_i\) still respects conjugation under this reformulation.

### Sources and limits

I accepted Pri08 at statement scope from L461, the source notes and R1897's complex-coefficient check.
I used the recorded Smy08 product convention and checked the stated compactness and disk estimates at the locators below.
I did not re-audit the original source proofs.
McC03 gives the transpose convention and phrases the problem for disk-valued maps.
The local Gram proof covers the closed range, including constant unimodular values, without relying on an open-disk assertion at those endpoints.
For BBH23 the conjugation symmetry gives \(G=1+2\psi\) and \(S=-\eta/x\), so evaluation at \(-x\) gives precisely the interior equations.
No boundary continuation or free convolution theorem is a premise.

Two established results proved locally in v207 need attribution in the claim.
I checked [Simon, Sim05, pp. 433–434, (2.2)–(2.8)](../../literature/pdf/Sim05.pdf#page=3) for the Herglotz representation, moment recovery and Schur correspondence, with \(F=G_\lambda\) and \(f=-S_\lambda\).
I also checked [Kabluchko, Kab25, preprint v3, Proposition 2.17, p. 13](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) for weak convergence of the neutral convolution measures.
By [its signed formula (1.7)](../../literature/pdf/Kab25--arxiv-v3.pdf#page=3) the source convolution of \((1+z)^dC_N\) and \(K_N\) equals \(V_N(-z)\) for even \(N\).
Both inputs have degree \(N\) and circle roots, with limiting probabilities \(\mu,\nu\), since the extra mass is \(d/N\).
Thus the source limit is reflected through the origin for the present convention.
This comparison concerns the neutral measures alone and supplies no fixed-factor ratio estimate.
Both works are registered, and the omissions concern citation only.

For each specified padding, multiplication by \(C_N\) uses the entire input and is injective by cancellation, also on the reciprocal perturbations of C910 v16.
The subsequent kernel can discard coefficients, as \(K_N=1+z^N\) retains only the two end coefficients.
No arithmetic recovery from the limit, uniform estimate for varying \(P\), exact neutral root equations or integral factor follows.
Infeasibility of (4) or (5) for every admissible assignment excludes the specified simultaneous approximation in the corresponding padding class.
Negating either version of v193 (C) requires one nonterminal record of degree \(d\) with \(0<m(P)\le1/4\) for which every even \(N\), integer \(d<e\le N\), permitted padding, kernel and time \(Ns\ge m(P)^{1/3}\log(e/d)/20\) exclude every monic integral divisor of degree \(e\) and positive log measure.
The prescribed version fixes the padding, while the other ranges over all admissible paddings.
Even that negation would settle neither alternative of the unrestricted Task.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v207](../../claims/Yin_C_G0917_v207.md) | Entire working revision at the stated digest, including the opening description. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v207.md#statement) | All input hypotheses, (1)–(3), symmetry, uniqueness, weak and locally uniform convergence, zero moments and finite times. |
| [Finding](#finding) | [Finite criterion](../../claims/Yin_C_G0917_v207.md#test) | All three assertions, conjugation, repetitions, zero nodes, singular data and both padding choices in (4)–(5). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0917_v207.md#cost) | Both bounds in (6), repeated assignments, the multiplicity refinement and its one-way scope. |
| [Finding](#finding) | [Deletions](../../claims/Yin_C_G0917_v207.md#deletions) | Scaling, complex zero exclusion, both derivative estimates, slot comparisons, reflection and both ratios in (7). |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0917_v207.md#identities) | Compactness, identities (8)–(9), fixed-order uniformity in (10), both equations, uniqueness, measure recovery and heat limit. |
| [Finding](#finding) | [Representation](../../claims/Yin_C_G0917_v207.md#representation) | Necessity, Gram construction, boundary values, symmetry, radial probabilities and approximation in every large even degree. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0917_v207.md#equivalence) | Simultaneous zero counts, assignments, disk factors, logarithms, both fixed points and the full sequence at constant time. |
| [Finding](#finding) | [Prescribed padding](../../claims/Yin_C_G0917_v207.md#prescribed) | Point mass, exact padding, normalized matrix, Schur complement and both positivity equivalences. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v207.md#scope) | Provenance, source comparisons, full finite input and limits on arithmetic implications. |
| [Finding](#finding) | [v193 setting](../../claims/Yin_C_G0917_v193.md#statement) | Total measure and the definition of a nonterminal record only. |
| [Finding](#finding) | [v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | Unsigned convolution, reciprocity, heat multiplier, scaled time and neutral preservation. |
| [Finding](#finding) | [v193 heat](../../claims/Yin_C_G0917_v193.md#heat) | Simple-root motion, sign, continuity at collisions and persistence at zero measure. |
| [Finding](#finding) | [v193 transfer](../../claims/Yin_C_G0917_v193.md#transfer) | Complex coefficient multiplier, end coefficients, reciprocity and the neutral case. |
| [Finding](#finding) | [v193 condition](../../claims/Yin_C_G0917_v193.md#condition) | Exact quantifiers and sufficiency of the two proposed mechanisms for scope comparison. |
| [Finding](#finding) | [v195 setting](../../claims/Yin_C_G0917_v195.md#statement) | Real reciprocal evolution at even degree. |
| [Finding](#finding) | [v195 motion](../../claims/Yin_C_G0917_v195.md#dissipation) | Time scaling and zero radial error on the circle. |
| [Finding](#finding) | [v195 angular moments](../../claims/Yin_C_G0917_v195.md#angular) | Conjugated phases, pair sum, diagonal terms and (6)–(7) for neutral data. |
| [Finding](#finding) | [v195 characteristics](../../claims/Yin_C_G0917_v195.md#characteristics) | Backward path, disk control and (8) on terminal subintervals for a neutral input. |
| [Finding](#finding) | [v203 statement](../../claims/Yin_C_G0917_v203.md#statement) | Normalization and map properties in (2), distinguishing divisibility (1) from the ratio argument. |
| [Finding](#finding) | [v203 tests](../../claims/Yin_C_G0917_v203.md#tests) | Necessary tests and zero orders for exact factors as comparison only. |
| [Finding](#finding) | [v203 polarization](../../claims/Yin_C_G0917_v203.md#polarization) | Complex zero slots, affine bounds, directions, swap and interpolation for (5). |
| [Finding](#finding) | [v203 limit](../../claims/Yin_C_G0917_v203.md#limit) | Derivative at zero slots, (6), fixed complex replacements, (7) and Taylor compactness. |
| [Finding](#finding) | [v203 transport](../../claims/Yin_C_G0917_v203.md#transport) | Heated kernel, spatial bounds, ratio equation (8), moving points and uniqueness independently of exact divisibility. |
| [Finding](#finding) | [v203 matrices](../../claims/Yin_C_G0917_v203.md#matrices) | Hardy space contraction, adjoint convention and order calculation with the vanishing premise checked anew. |
| [Finding](#finding) | [v203 budget](../../claims/Yin_C_G0917_v203.md#budget) | Finite disk factors at distinct preimages, multiplicities and evaluation at zero. |
| [Finding](#finding) | [v203 sources](../../claims/Yin_C_G0917_v203.md#scope) | Complex composition, quadratic interpolation, disk estimates and Pick convention. |
| [Finding](#finding) | [v205 setting](../../claims/Yin_C_G0917_v205.md#statement) | Fixed simple interior roots and the identity kernel as motivation only. |
| [Finding](#finding) | [v205 strict test](../../claims/Yin_C_G0917_v205.md#pick-data) | Strict matrix and exact factor conclusion for comparison only. |
| [Finding](#finding) | [v206 setting](../../claims/Yin_C_G0917_v206.md#statement) | Circle transform convention and degrees tending to infinity. |
| [Finding](#finding) | [v206 neutral evolution](../../claims/Yin_C_G0917_v206.md#neutral) | Root formula and (5) with degree \(N\) and duration \(t_N\), including the inverse identity. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Complex root product, multiplicities, leading scalar and total logarithm. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1) and Theorem 1.1 for complex polynomials. |
| [Finding](#finding) | [L461 sources](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition, original reading and statement-level acceptance. |
| [Finding](#finding) | [L461](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned coefficient multiplier and multiplicative inequality before the signed conversion. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for a quadratic at three distinct nodes. |
| [Finding](#finding) | [Wal18 unit](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness for probabilities on the compact circle. |
| [Finding](#finding) | [Wal18](../../literature/pdf/Wal18.pdf#page=65) | Proposition 7.2.4, printed pp. 64–65, diagonal sequence and representation at statement scope. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison counting zeros with multiplicity. |
| [Finding](#finding) | [Sha23 comparison](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 for zero exclusion, fixed points and isolating circles. |
| [Finding](#finding) | [Sha23 derivatives](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 for aligned directions, Taylor coefficients and spatial derivatives. |
| [Finding](#finding) | [Sha23 maximum](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on smaller disks for (1) and the disk-factor quotient. |
| [Finding](#finding) | [McC03](../../literature/pdf/McC03.pdf#page=1) | Theorem 1 and (2), printed p. 36, transposed matrix and the open-range qualification. |
| [Finding](#finding) | [BBH23 definitions](../../literature/pdf/BBH23--arxiv-v1.pdf#page=2) | Preprint v1, Section 2, moments and the signs of the transforms. |
| [Finding](#finding) | [BBH23 equations](../../literature/pdf/BBH23--arxiv-v1.pdf#page=3) | Theorem 2.2, parts (2)–(3), interior comparison at \(-x\) only. |
| [Finding](#finding) | [Sim05 edition](../literature/Sim05/readme.md#edition) | Published copy and the Herglotz normalization. |
| [Finding](#finding) | [Sim05 transforms](../../literature/pdf/Sim05.pdf#page=3) | Printed p. 433, (2.2)–(2.5), sign conversion and constant Schur functions. |
| [Finding](#finding) | [Sim05 recovery](../../literature/pdf/Sim05.pdf#page=4) | Printed p. 434, (2.6)–(2.8), weak recovery, inverse moments and both correspondences. |
| [Finding](#finding) | [Kab25 convention](../../literature/pdf/Kab25--arxiv-v3.pdf#page=3) | Preprint v3, (1.7), sign reflection at even degree. |
| [Finding](#finding) | [Kab25 heat](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Section 2.5.2, (2.17)–(2.19) on pp. 12–13, time and scalar normalization in v193. |
| [Finding](#finding) | [Kab25 neutral limit](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | Proposition 2.17 for two circle inputs and weak convergence, attribution only. |
| [Finding](#finding) | [v193 decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected operators, heat, composition and review scope. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of neutral preservation, complex Pri08, normalization and the scope of (C). |
| [Finding](#finding) | [v195 decision](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Selected motion, angular equation and characteristic estimate. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent coverage of scaled motion and characteristic comparison restricted here to the circle. |
| [Finding](#finding) | [v203 decision](../../claims/Yin_C_G0917_v203.md#decision-common-map) | Actual support and dependencies of the earlier ratio, matrix and order arguments. |
| [Finding](#finding) | [R1912](Yin_R_G1912_v1.md#finding) | Independent coverage of the v203 estimates, transport, positivity and disk factors at their earlier scope. |
| [Finding](#finding) | [v206 decision](../../claims/Yin_C_G0917_v206.md#decision-limit-and-threshold) | Selection of the neutral evolution in increasing degree. |
| [Finding](#finding) | [R1911](Yin_R_G1911_v1.md#finding) | Independent coverage of v206 (5), characteristic integration, uniqueness and inverse. |
| [Finding](#finding) | [v205 decision](../../claims/Yin_C_G0917_v205.md#decision-strict-interpolation) | Earlier strict interpolation setting only. |
| [Finding](#finding) | [R1914](Yin_R_G1914_v1.md#finding) | Scope of the independent result on strict interpolation for comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Integral center and original degree for the arithmetic comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on reciprocal perturbations and the dimension \(d/2\). |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Information lost after projection and limits of the comparison. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected observation convention and limits only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and the restriction to data determined by the same measurements. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and research scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm and unrestricted degree and coefficients. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives and limits of a fixed-input criterion. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation, increasing degree and simultaneous targets only. |
