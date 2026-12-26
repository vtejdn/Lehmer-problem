---
author: Yin
---

# Independent review of recovery from past samples in C933 v132

## Finding

At 2026-12-26T09:59 UTC I found no mathematical gap in the [gain estimate (3)](../../claims/Yin_C_G0933_v132.md#gain) under the recurrence assumptions and the two score conditions in (2).
I checked the entire working candidate, lines 1–242, 15,597 bytes, SHA-256 `A999A5C00775FDFCB743ABACC341761DC3604D30F8DB9D9DA751BC7E89B2949C`.
The estimate holds for every fixed positive integer \(H\), every sufficiently large fixed \(R\) chosen for that \(H\), and sufficiently late inputs after these choices.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed candidate, review instructions, objective, startup facts and notice of an administrative heading change in v130.
I formed my initial findings from v132 and the relevant mathematical passages of its inputs before consulting their decisions, source evidence or prior findings.
I used no development dialogue, author defenses or other routes.
This is an intermediate proof review without a Claim decision or a Task verdict.

### Times and repeated samples

For integer starts \(1-rM\le j\le M\), the two meshes have the same integer labels up to a time translation since \(h_1N_1=L\) and \(H\) is integral.
In particular \(0\le t(x)\le rM\) and
\[
  1-(2r+2)M\le j+t(x^-)=j+t(x)-(r+2)M\le -M<0 .
\]
This covers both endpoints and every repeated occurrence.
Only the values with \(1\le j+t(x)\le M\) enter the future row estimates.
The test never queries the true reference value or the future rows used to assess the list.
The restriction to past times concerns the signal in (2) and the sampled phases in the scores.
The abstract observation \(O\) may contain any information allowed by its stated dependence on \((U,V)\).

For equal times with all coordinate differences at most one in modulus, the integers \(N_v(x_v-x'_v)\) lie in the injectivity box and have the same image as zero.
Thus distinct points in one fiber have distance greater than one.
In its affine hyperplane, disjoint balls of radius \(1/2\) lie in a ball of radius \(\sqrt r H+1/2\) about any one point of the fiber.
The count is at most \((2\sqrt r H+1)^{r-1}\), with at most one point for \(r=1\).
Dividing by \(\prod_v(HN_v+1)\ge c_1H^r/\mu\) gives the weight bound on both boxes with \(C_2\) independent of \(H\).
Also \(c_1/\mu\le\prod_v(2N_v+1)\le 2rL+1\), so \(\mu L\ge c_1/(2r+1)\).

### One extension and the uniform choices

In v130 the reflected grid removes each angle with probability at most \(\zeta/2\), giving expected loss at most \(\zeta\mu/2\) and remaining gaps at least \(\zeta/(4L)\).
The depth bound on every arc of length \(1/L\) in v130 (2) suffices for that preparation.
In v132 the separated arcs are already supplied and \(\sigma\) counts the given multiset.
The comparison in v128 applies with length constant \(1\), gap constant \(\rho\) and depth constant \(C\).
Its lower norm bound controls inverse synthesis into the external sum, uniformly in the multiplicities.
Indeed, in that proof the off-diagonal compressions vanish by \(A_jK_j\subset B_iH^2\) for \(j\ne i\).
The diagonal contractions have determinant modulus at least \(\exp(-2C^2/\rho^2)\) by the cross-arc product and the two directional gap sums, so each least singular value has the same lower bound.
The upper synthesis bound passes through the isometric conjugations, giving the required inverse bound by v128 (17).

The shift calculation in v128 gives \(\|e(c_i)S_i-I\|\le(\pi+(1+\sqrt2)C)/L\), so the logarithm series applies for late inputs.
For \(n=j+t(x)\) integral, \(\exp(nG_i/L)=e(-nc_i)S_i^{-n}\) for either sign of \(n\).
Moving a node to its midpoint costs at most \(h_v/L\le1/N_v\) in the \(v\)-th phase.
Where \(N_vx_v\) are integers, \(\sum_v\xi_{iv}x_v\equiv t(x)c_i\pmod1\).
Thus \(e(jc_i+\sum_v\xi_{iv}x_v)e(-nc_i)=1\) separately on each arc, including at the shifted mesh.
The sum recovers \(Y_n(u)\) by the real whole past and the intertwining of the shifts.
Off the mesh, taking the real part preserves an everywhere convergent real Taylor expansion.

At \(x_j=-(j/L)\mathbf e_1\) every operator exponential is the identity.
This point lies in the prescribed compact segment even for the earliest start.
The complex row there has squared norm at most \(2\sigma/\mu\) on the external sum before composing with inverse synthesis.
In a real orthonormal basis of \(E\), also a complex orthonormal basis of its complexification, the second moment of the composed complex row equals its squared norm.
Taking the real part can only decrease this moment.
No independence of the arc components is needed.
At zero each derivative in coordinate \(v\) inserts \(2\pi\mathrm i\xi_{iv}I+(h_vN_v/L)G_i\).
These factors commute on their summand and have norms at most \(2\pi(C+1)+C_4\), while \(|j|/L\le rH\).
This gives (4), with constants independent of the dimension.

The two exceptional probabilities are bounded by \(2C_4^2/C_6^2\) and \(C_5 e^{C_5H}(4/3)^r/C_H^2\), respectively.
Each can be made at most \(\alpha/4\), with \(C_6\) independent of \(H\).
Diagonal extraction of coefficients and the factorial denominators give compactness including all fixed derivatives on compact sets.
Thus the family is fixed before \(R\), and only the reference bound enters the number of intervals.

### Separation, oscillation and the two scores

The witness of a difference of modulus at most \(\delta/4\) lies in a fixed compact segment, so it persists along a convergent subsequence of separated pairs.
Constancy on the interior of \(\mathcal R^-\) would imply constancy along every line through an interior point by the entire Taylor series.
The witness and the separation by \(\delta/2\) on \(\mathcal R\) exclude this even for a limit pair.
This argument needs no quantitative lower bound on variation in the past that is uniform as \(H\) grows.

For fixed \(H\), a failure of uniform integral decay would give \(R_n\to\infty\) and translated differences converging with two derivatives on \([0,H]^r\) to a nonconstant analytic difference.
Some partial derivative of the limit is nonzero as a function.
On almost every parallel line it has only finitely many zeros in the closed interval, by the zero-set argument of v120 and analyticity past the endpoints.
In one dimension this follows directly by isolation of zeros.
Outside neighborhoods of arbitrarily small total length, the first derivative has modulus at least \(d>0\) along the tail and the second derivative has modulus at most \(D_1\).
Integration by parts costs at most \(2/(R_n d)+HD_1/(R_n d^2)\) on each remaining interval.
The normalized slice averages have modulus at most one, so integration in the transverse variables gives the contradiction.
An empty set of pairs imposes no constraint.
Once the integral bound is \(c^2/16\), fix any such sufficiently large \(R\).
Matching all \(HN_v+1\) samples to equal length intervals on axis \(v\) moves points by at most \(1/N_v\).
The uniform first derivative bound for these fixed parameters gives quadrature error \(O_{H,R}(\sum_v 1/N_v)=o(1)\), proving (5) with every mesh point retained.
The input threshold may depend on \(R\).
The multiplier \(H\) in \(M=HL\) is fixed before \(R\), even though \(L\) varies with the input.

Write \(S_j(d,f)=\sum_x p_x d_x\exp(-\mathrm iR f(x^-))\).
The first score in (2) is \(|S_j(b,\Phi_j(U,\cdot))|\), and the second controls \(|S_j(z,f)-S_j(b,f)|\) simultaneously for the compact family.
A countable dense subset suffices for measurability of the supremum.
On the joint event in (2) and outside the two exceptional events, the true curve belongs to at least one of the compact interval subfamilies, also at a shared endpoint.
The net on the union of the boxes gives a member of that same subfamily whose ideal score loses at most \(R\cdot c/(8R)=c/8\) by \(|b_{jx}|\le1\).
Hence its observed score is at least \(7c/8-c/8=3c/4\).
The net comparison never uses a bound on \(z\).

Conversely, on (2) every retained phase vector has absolute pairing at least \(5c/8\) with the same ideal vector of weighted norm at most one.
Within an interval, the common reference condition at \(x_j\) and the greedy separation give (5) for each pair.
Rotating the unit vectors to align their pairings preserves all absolute mutual pairings.
Comparing the squared norm of the sum with its projection on the ideal vector gives
\[
     (d'c/2)^2\le d'+d'(d'-1)c^2/8,
\]
hence \(d'\le8/c^2\).
Consequently the cap \(l\) never removes a successful list on (2), and is independent of \(H,R\).
The passing net member is kept or within \(\delta/2\) of a kept member on the future box.
The total future error is at most \(3\delta/4\) with probability at least \(1-\alpha/2-\alpha/4-\alpha/4=1-\alpha\) per start.
The nets and their order can be fixed for the input and start before seeing \(O\).
Finite score comparisons, separation and the cap are Borel functions of the supplied vectors alone.

### Covering, side information and normalization

Deletion of the first lag gives \(\|Su\|^2=\|u\|^2-|au|^2\).
Telescoping at \(S^{-s}u\), \(1\le s\le M\), yields \(A^*A=(D^{-1})^*D^{-1}-I=H_0^{-1}-I\).
The complexified shift is triangular at each distinct \(\beta\) with diagonal \(\beta^{-1}\) repeated according to multiplicity.
The terms for one node are linearly independent of those for the others by applying the annihilating factors for all other nodes, which are invertible on that block.
Thus \(-\log|\det D|=M\sigma\) on the real space, counting both members of each nonreal conjugate pair with their given multiplicities.
Both calculations apply to the supplied multiset independently of any polynomial.
The row weights \(b_s\) from the matrix logarithm are nonnegative and sum to \(-\tfrac12\log\det H_0=M\sigma\) by the nonzero singular values of \(A\).

For every row \(s\) and every distinct mesh time \(t\), the start \(s-t\) is admissible.
Distinct times give distinct starts and there are at least \(H/(C_2\mu)\) of them.
Among \((r+1)M\) equally likely starts the hitting probability is therefore at least \(H/[C_2\mu(r+1)M]\).
Independent sampling with replacement misses a row with probability at most \(\alpha\) for the stated \(m\).
Averaging with the fixed row weights gives a deterministic choice missing weight at most \(\alpha M\sigma\).
The ceiling contributes at most \(1/(M\mu)\), so in \(m/(M\mu)\le C_7/H\) one can take
\[
  C_7=C_2(r+1)\log(1/\alpha)+(2r+1)/c_1 .
\]

Assigning each row to its first covering start and first preimage gives disjoint pieces even with repeated starts or times.
The list includes all choices, including omission of every piece, before any selection using \((U,V)\).
Each assigned row is lost with probability at most \(\alpha\), giving at most another \(\alpha M\sigma\) in expected missed weight without conditioning on any other success.
The values on retained rows must be multiplied by \(\sqrt\mu\) since \(AU=\sqrt\mu\,(Y_s(U))_{s=1}^M\).
The squared error is therefore at most \(M\mu\delta^2\).
The fixed assignment gives at most \(2^m\) possible retained sets globally and \((l+1)^m\) entries in each observed list.

Put \(Q_F=Q|_F,\ H_F=H_0|_F,\ A_F=A|_F\) and write \(P_F\) for orthogonal projection.
The identity for \(A^*A\) gives \(\ker A=\ker Q\), hence \(A_FA_F^*=AA^*\), \((I_F+A_F^*A_F)^{-1}=H_F\) and \(\det H_F=\det H_0\).
The residual \(W-QU\) has covariance \(QH_0\) and zero cross covariance with \(U\).
Joint Gaussianity gives independence from \(U\), and independence of \(V\) from the initial pair gives independence of the residual from \((U,V)\) jointly.
On \(F\) both \(Q_F,H_F\) are positive definite, and
\[
    Q_F^{-1/2}W=Q_F^{1/2}P_FU+H_F^{1/2}G
\]
with \(G\) standard independent of \((U,V)\).
Thus v125 applies with state \(P_FU\), side information \((P_{F^\perp}U,V)\), observation \(O\) and map \(A_F\).
The selector sees the state and side information only in the proof of the bound.
The density uses the observed list, and no conditional Gaussian law given \(O\) alone is assumed.

In v125 the map \(A_FQ_F^{-1/2}H_F^{1/2}\) sends a right singular direction of singular value \(s>0\) to its left direction with multiplier \(s(1+s^2)^{-1/2}/\sqrt{s^2/(1+s^2)}=1\).
The independent Gaussian on the orthogonal complement of the image completes the conditional row noise to identity covariance.
For each fixed entry the marginal density on its selected rows cancels the denominator of its likelihood ratio, giving integral one.
The integrand is positive and Borel, with log bounded above for fixed parameters by a constant plus a multiple of the norm of the auxiliary Gaussian, so the resulting density is finite.
Compression and scalar concavity of the logarithm give at least the retained row weight in the determinant term.
For each fixed set the centered deficit \(T_S\) in v125 has \(\log\mathbb E e^{tT_S}\le 2M\sigma t^2\) for \(t>0\), since the squared eigenvalues in that calculation sum to at most \(2M\sigma\).
Taking the maximum over the fixed family before averaging therefore costs at most \(\sqrt{2M\sigma m\log 2}\) for the half deficit.
This accounts for selection after seeing the state.

Transport to \(W\) multiplies the test and prior densities by the same factor \((\det Q_F)^{-1/2}\).
The all-omitted term bounds the mixture ratio below by \((l+1)^{-m}\).
For the conditional density \(h_U\) of \(W\) given \(U,V\), integration against \(h_U\) bounds the conditional expectation of \(\log^+(q/h_U)\) by one.
The log ratio of \(h_U\) to \(\varphi_Q\) is an integrable Gaussian quadratic plus a constant.
This proves positivity, normalization and log integrability, including for singular \(Q\) on \(E\).

The remaining losses after division by \(M\mu\), apart from \(2\alpha\sigma/\mu\) and \(\delta^2/2\), satisfy
\[
 \frac{\sqrt{2M\sigma m\log 2}+m\log(l+1)}{M\mu}
 \le \frac{\sqrt{2C_7\log 2}}{\sqrt H}
       +\frac{C_7\log(l+1)}{H}.
\]
Here \(\sigma\le\mu\) and \(H\ge1\), giving (3) with the required uniform \(C_3\).

### Evidence and limits

I matched the mathematical prefixes of v119, v120, v122, v125, v126 and v128 before their assessments to the corresponding review digests below.
For v130 I checked the documented heading correction by restoring the former heading “Scope” in memory only.
The resulting 23,712-byte preassessment text matches the SHA-256 recorded in R2146.
I checked the cited interfaces and the relevant prior bindings without re-auditing the earlier pressure theorems.

For source completeness I used the local inspection records listed below at their stated editions and scopes.
I accept Tao11, preliminary edition, Theorem 1.7.15 for the product integrations on sigma-finite spaces and Theorem 1.4.49 for bounded convergence of the normalized slice integrals under probability measure.
Splitting integrable expressions into nonnegative parts avoids the duplicated order in Theorem 1.7.21(iii).
Mit20 covers the nonzero analytic derivative on a connected open domain, and v120 also proves the null-set assertion used here.
The conditional Gaussian formula applies on \(F\oplus E\) since its residual covariance is positive definite on \(F\).
The local norm comparison supplies its own constants.
I found no missing source support for these uses.
I did not reopen the originals or independently review their proofs.

The compensation in v122 is an example of a possible correction subject to its own hypotheses.
The present theorem assumes that the joint event in (2) has probability at least \(1-\alpha/2\) at each start.
An application to several recurrences must still produce those scores from one common translation with compatible parameters.
The estimate alone gives no pressure bound or resolution of the original Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Recurrence assumptions](../../claims/Yin_C_G0933_v132.md#statement) | Exterior multiset, total depth, (1), separated arcs, whole real past, innovation support and joint independence. |
| [Finding](#finding) | [Boxes and scores](../../claims/Yin_C_G0933_v132.md#samples) | Integer starts, strictly negative sampled times, repeated weights, measurable vectors and the per-start joint event (2). |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v132.md#gain) | All quantifiers of (3), positive density, integrable log ratio, parameter order and uniformity of the loss. |
| [Finding](#finding) | [Analytic extension](../../claims/Yin_C_G0933_v132.md#curves) | Phase signs, exact values on both meshes, reference segment, bounds (4), compact family and failure probabilities. |
| [Finding](#finding) | [Separation and scores](../../claims/Yin_C_G0933_v132.md#continuation) | Persistence of the reference witness, uniform decay and (5), two-box nets, score thresholds, cap, Borel lists and future accuracy. |
| [Finding](#finding) | [Innovation test](../../claims/Yin_C_G0933_v132.md#density) | Repeated starts, weighted covering, rescaling, adaptive sets, independent noise, Jacobian, log integrability and division by the total scale. |
| [Finding](#finding) | [Joint observations](../../claims/Yin_C_G0933_v132.md#scope) | Dependence across starts and the outstanding joint score assumptions for several recurrences. |
| [Finding](#finding) | [v130 hypotheses](../../claims/Yin_C_G0933_v130.md#statement) | Conditions (1)–(2) at center zero and the local depth bound for the preparation remark. |
| [Finding](#finding) | [v130 arcs](../../claims/Yin_C_G0933_v130.md#groups) | Reflected cuts, discarded depth, gaps and passage to the retained past. |
| [Finding](#finding) | [v130 times](../../claims/Yin_C_G0933_v130.md#mesh) | Injectivity count and affine fiber packing in (4) only. No successive minima are used in v132. |
| [Finding](#finding) | [v130 reference point](../../claims/Yin_C_G0933_v130.md#compact) | Variance and derivative estimates (7)–(8) and the two different cutoffs. |
| [Finding](#finding) | [v130 covering](../../claims/Yin_C_G0933_v130.md#coverage) | Row weights, fixed preimages, ceiling in (11), omission and accuracy in (12). |
| [Finding](#finding) | [v130 normalization](../../claims/Yin_C_G0933_v130.md#observation) | Restriction to the innovation support, side information, transport and (14) only. |
| [Finding](#finding) | [v128 comparison](../../claims/Yin_C_G0933_v128.md#statement) | Hypotheses (1) with arbitrary multiplicities and the inverse bound in (2). |
| [Finding](#finding) | [v128 modulated shift](../../claims/Yin_C_G0933_v128.md#shift) | Defect, diagonal multiplicities and the dimension-independent bound (4). |
| [Finding](#finding) | [v128 centers](../../claims/Yin_C_G0933_v128.md#sieve) | Smooth majorant and separated row sums for (6). |
| [Finding](#finding) | [v128 synthesis](../../claims/Yin_C_G0933_v128.md#upper) | Freezing on disjoint intervals and the upper bound (8). |
| [Finding](#finding) | [v128 coefficient space](../../claims/Yin_C_G0933_v128.md#model) | First-linear convention, disk nodes and isometric multipliers. |
| [Finding](#finding) | [v128 derivative kernels](../../claims/Yin_C_G0933_v128.md#kernels) | Repeated-node evaluations and finite rational representation (9)–(10). |
| [Finding](#finding) | [v128 conjugation](../../claims/Yin_C_G0933_v128.md#reversal) | Complementary ranges, orthogonality and the norm transfer (12). |
| [Finding](#finding) | [v128 determinant](../../claims/Yin_C_G0933_v128.md#compression) | Triangular adjoint and cross-arc multiplicity factors in (13)–(14). |
| [Finding](#finding) | [v128 arc distances](../../claims/Yin_C_G0933_v128.md#packing) | Summation from both ends of the complementary interval and the uniform least singular value. |
| [Finding](#finding) | [v128 decomposition](../../claims/Yin_C_G0933_v128.md#duality) | Diagonal product of adjoint and synthesis, giving the inverse bound (17). |
| [Finding](#finding) | [v128 real form](../../claims/Yin_C_G0933_v128.md#real) | Complexification of the real space and norms for reflected components. |
| [Finding](#finding) | [v128 signal bounds](../../claims/Yin_C_G0933_v128.md#signals) | Evaluation, logarithm series and the orientation of (19)–(20) for both time directions. |
| [Finding](#finding) | [v126 real past](../../claims/Yin_C_G0933_v126.md#recurrence) | Definition and Lemma 2, especially the multiplicities, determinant and telescoping in (8) for one multiset. |
| [Finding](#finding) | [v126 density](../../claims/Yin_C_G0933_v126.md#innovation) | Real orthonormal coordinates and positive covariance on the actual support. |
| [Finding](#finding) | [v126 residual](../../claims/Yin_C_G0933_v126.md#conditioning) | Cross covariance, joint independence, restriction of the determinant and (6)–(7). |
| [Finding](#finding) | [v125 finite estimate](../../claims/Yin_C_G0933_v125.md#statement) | Substitution in (1), permitted observation and selector, global family of sets, empty entry and partition counts. |
| [Finding](#finding) | [v125 mixture](../../claims/Yin_C_G0933_v125.md#design) | Independent complement, normalization of each entry, Gaussian conditional moments, measurability and integrability. |
| [Finding](#finding) | [v125 row weights](../../claims/Yin_C_G0933_v125.md#weights) | Nonnegative diagonal weights and compression inequality (5). |
| [Finding](#finding) | [v125 adaptive loss](../../claims/Yin_C_G0933_v125.md#selection) | Fixed-set exponential moment and the maximum over possible sets with the factor one half. |
| [Finding](#finding) | [v122 compensation](../../claims/Yin_C_G0933_v122.md#compensation) | Interpretation of the example (8)–(9) for weighted samples and a compact test family only. |
| [Finding](#finding) | [v120 integral and mesh](../../claims/Yin_C_G0933_v120.md#oscillation) | Analytic derivative slices, product integration and uniform quadrature after fixing the amplitude. |
| [Finding](#finding) | [v119 scalar integrals](../../claims/Yin_C_G0933_v119.md#curves) | Integration by parts outside the zeros of the limiting derivative in (11). |
| [Finding](#finding) | [v119 packing](../../claims/Yin_C_G0933_v119.md#lists) | Squared norm argument in (15) applied to rotated vectors with probability weights. |
| [Finding](#finding) | [v119 real Gaussian](../../claims/Yin_C_G0933_v119.md#gaussian) | Covariance convention and density in real orthonormal coordinates. |
| [Finding](#finding) | [v66 density](../../claims/Yin_C_G0933_v66.md#proof) | Lines 109–114, Gaussian change of variables with exponent coefficient one half and inverse covariance. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, measurable sections and nonnegative product integration for slices and densities. |
| [Finding](#finding) | [Tao11 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary edition, Theorem 1.4.49 and Remark 1.4.50, pp. 111–112, bound one on a finite probability space. |
| [Finding](#finding) | [Mit20](../literature/Mit20/readme.md#zero) | Proposition 0, arXiv v1, p. 1, null sets of nonzero real analytic functions, including the derivative used in v120. |
| [Finding](#finding) | [RW06](../literature/RW06/readme.md#conditional) | Appendix A, p. 200, (A.4)–(A.6), conditional Gaussian on the support in v126. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#hardy-spaces) | Lemmas 2.3 and 6.3, pp. 15 and 57, coefficient norm and deletion as adjoint of multiplication in v128. |
| [Finding](#finding) | [CRW08 U001](../literature/CRW08/Yin_U001.md#retained-original-check) | Published pp. 357–358, (1.2), rational form in v128, without a quantitative comparison claim. |
| [Finding](#finding) | [GR13b](../literature/GR13b/readme.md#conjugation) | Author copy, p. 5, (2.8), conjugation for finite Blaschke products with repeated zeros. |
| [Finding](#finding) | [Axl24](../literature/Axl24/readme.md#schur) | Fourth edition, Theorem 6.38 and 8.31, complex triangularization and diagonal multiplicities in v128. |
| [Finding](#finding) | [v130 heading correction](../../claims/Yin_C_G0933_v130.md#assessment-history) | Documented administrative change after R2146, checked against its digest. |
| [Finding](#finding) | [v130 decision](../../claims/Yin_C_G0933_v130.md#decision-recovery-on-a-bohr-neighborhood) | Selected argument and evidence for the cited passages of v130 in R2146. |
| [Finding](#finding) | [v128 decision](../../claims/Yin_C_G0933_v128.md#decision-norms-of-angular-clusters) | Selected argument and evidence for the cited passages of v128 in R2144. |
| [Finding](#finding) | [v126 decision](../../claims/Yin_C_G0933_v126.md#decision-whole-past-innovations) | Selected argument and evidence for the cited passages of v126 in R2142. |
| [Finding](#finding) | [v125 decision](../../claims/Yin_C_G0933_v125.md#decision-adaptive-row-lists) | Selected argument and evidence for the cited passages of v125 in R2141. |
| [Finding](#finding) | [v122 decision](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) | Selected argument and evidence for the cited passages of v122 in R2138. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Selected argument and evidence for the cited passages of v120 in R2136. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Selected argument and evidence for the cited passages of v119 in R2135. |
| [Finding](#finding) | [R2146](Yin_R_G2146_v1.md#finding) | Checked the v130 digest, relationship and bindings for arc preparation, packing, reference variance, row assignment and innovation normalization. |
| [Finding](#finding) | [R2144](Yin_R_G2144_v1.md#finding) | Checked the v128 digest, relationship and bindings for uniform inverse synthesis, real form, modulated shifts and evaluation. |
| [Finding](#finding) | [R2142](Yin_R_G2142_v1.md#finding) | Checked the v126 digest, relationship and bindings for support of the innovation, Gaussian residual and Lemma 2. |
| [Finding](#finding) | [R2141](Yin_R_G2141_v1.md#finding) | Checked the v125 digest, relationship and bindings for adaptive selection, mixture, logarithmic row weights and probability normalization. |
| [Finding](#finding) | [R2138](Yin_R_G2138_v1.md#finding) | Checked the v122 digest, relationship and bindings for conditional compensation example only, with its own hypotheses. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | Checked the v120 digest, relationship and bindings for uniform oscillation on a mesh and the analytic zero-set attribution. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Checked the v119 digest, relationship and bindings for real Gaussian normalization, scalar oscillation and the list packing bound. |
