---
author: Yin
---

# Independent review of Gaussian innovations and cluster pressure in C933 v126

## Finding

At 2026-12-26T09:25 UTC I found the full [cluster theorem](../../claims/Yin_C_G0933_v126.md#statement) and its proof mathematically supported.
This includes Lemmas 1–3, the separate component estimates, the uniform error at each fixed \(C\) and the repeated-root example.
I found no mathematical gap.
The attribution questions below concern steps proved in the candidate.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in the development or repair of this proof.
I received the fixed input, scope, original objective, startup facts and review address.
I checked the entire working file, lines 1–704, 38,754 bytes, SHA-256 `386C902BD3B99AA7EE2C86315332AA58361724BDCDB87975EF841D8FF93D532C`.
I first formed findings from the candidate and the cited mathematical arguments.
Only then did I inspect the source records, the selected decisions of the fixed inputs and the relevant earlier findings and bindings.
I used no development discussions, defenses, drafts or other routes.
The earlier reviews apply only to their own inputs.
This is a mathematical review of an intermediate result, with no formal verification, adoption decision or Task verdict.

### Innovation on the support

Write \(H=DD^*\) and \(Q=I-H\).
Since \(D\) is invertible and contractive, the eigenvalues \(h\) of \(H\) lie in \((0,1]\).
The space \(F\) is the sum of the eigenspaces with \(h<1\), where both \(1-h\) and \(h(1-h)\) are positive.
The omitted directions contribute factors one to \(\det H\).
Thus the log ratio of the Gaussian normalizing constants is \(-\tfrac12\log\det_E H=b_D\), including \(F=0\) with unit mass on the zero space.

The covariance of \(U=W+DG\) is \(I\) and \(\operatorname{Cov}(W,U)=Q\).
Consequently \(V=W-QU\) has covariance \(Q-Q^2=QH\) and zero cross covariance with \(U\).
For the standard Gaussian coordinates in \(F\oplus E\), the matrices producing \(V\) and \(U\) therefore have orthogonal row spaces.
An adapted orthonormal basis gives independence of \(V\) and \(U\), and independence of the original pair from \(Z\) then gives independence of \(V\) from \((U,Z,O)\).
The displayed conditional density is valid given \(U,Z\) or \(U,O\).
No such identification given \(O\) alone is needed.

In an \(h<1\) direction the squared mean error has coefficient \((1-h)^2/[h(1-h)]=h^{-1}-1\).
An \(h=1\) direction contributes zero to both quadratic forms.
This gives \(H^{-1}-I=(D^{-1})^*D^{-1}-I\) in (6) even for a nonnormal \(D\).
At fixed \(U,Z\), the two expected squared norms in the log ratio are \(\dim F+L_D(U-v)\) and \(\dim F-\operatorname{tr}Q+\langle QU,U\rangle\), respectively.
Their difference with the factor \(-1/2\) gives (7).
With \(v=U\) the loss vanishes and the centered fluctuation averages to zero, leaving gain \(b_D\).
Integrating \(-\log x\ge1-x\) against the conditional density bounds every admissible gain by \(b_D\), attained with \(O=U\).

For (3) the mixture is normalized by nonnegative summation and its log ratio is bounded above by \(b_D+\|Q^{-1/2}W\|^2/2\).
At each fixed \(U,Z\) there is a positive weight, and each individual log ratio has finite conditional moments.
For a finite subset of positive weights, concavity with weights proportional to \(\pi_i\exp(\mathbb E_V\log\Lambda_i)\) gives the log of their sum of weighted geometric means as a lower bound.
Increasing the subsets exhausts the indices pointwise before integrating over \(U,Z\).
The resulting lower bound has positive part at most \(b_D+|T(U)|\).
This permits infinite negative expectation, while \(\pi_0\) bounded away from zero supplies a common finite lower bound.
For (5) the fallback costs at most \(\log 2\) and a successful entry costs at most another \(\log L+e_0/2\) on the success event.
The true state is used only to bound the already fixed test in (4), after averaging over the residual.
Centering the event indicator costs at most \(\sqrt{p(1-p)\operatorname{tr}(Q^2)/2}\) since each standard normal square has variance two.
Summing \((1-h)^2\le-\log h\) verifies \(\operatorname{tr}(Q^2)/2\le b_D\).
At \(p=0\) or \(p=1\) the centered indicator vanishes almost surely.

### Recurrence, observation and earlier sites

On the past, the shift has diagonal \(\beta^{-1}\) on the polynomial terms at \(\beta\).
The factors for every other reciprocal root annihilate those other terms and act invertibly on this one.
A polynomial vanishing at every nonnegative integer is zero.
Complexification therefore gives exactly \(s_i\) real dimensions after conjugate pairing and \(|\det S_i|=e^{-\sigma_i}\).
The deleted coordinate gives \(S_i^*S_i=I-a_i^*a_i\), whose determinant is \(1-\|a_i\|^2\).
Applying this norm loss to \(S_i^{-j}u\) telescopes to (8) with indices \(1,\ldots,M\).
The values \(A_\beta(-j)\beta^j\) have the forward characteristic root \(\beta\).
Each forward difference with that root lowers the polynomial degree, so the multiplicity in \(P\) suffices even for a partial selection.

The direct sum is external even if two selections use different occurrences of the same root.
Norm losses and log determinants add without any assertion of orthogonality of scalar sequences.
The first \(d\) translated coordinates give the phase increments in turns after division by \(2\pi\), and the monic integral recurrence propagates the congruence in radians.
Here the last earlier index is \(j_0=n-N-1\).
At \(j_0+kM+j\), subtracting the known \(V_k\) contribution leaves \(B_{kM+j}(D^kU_k)=B_j(U_k)\) because \(S_i^{-kM-j}S_i^{kM}=S_i^{-j}\).
Thus (11) starts at \(j_0+1\) and ends at \(n-1\), in the same orientation as the loss.

Descending induction uses \(Q+DD^*=I\) and the fresh independent summands to give a standard \(U_k\).
The whole observation is measurable in \(U_k,X_0,W_{<k}\).
The pair \((X_0,W_{<k})\) is independent of \((W_k,U_{k+1})\).
For a component one can also expose all other components of \(U_k\) by the product law before observation.
The conditional calculation therefore works for every component with the same observation.
Orthogonal projection onto the range of the future map cannot increase the distance to the true vector, and inversion on the orthogonal complement of the kernel is linear even when \(s_i>M\).
Undoing division by \(\sqrt{\nu_i}\) multiplies squared error by \(\nu_i\).
Equation (12a) uses the individual unscaled errors and their marginal success probabilities.
It supplies no recovery from an estimate of the aggregate phase alone, including when some \(r_i=0\).

For fixed Gaussian coordinates, Haar translation gives exactly \(f_n(y-\tau(u_0))\) in the actual density.
The comparison uses \(f^-(y)\).
A product over the \(F_i\) is normalized at each fixed \(y,w_{<k}\), and integrating backwards in \(w_{K-1},\ldots,w_0\) normalizes the entire replacement.
This requires no conditional independence given \(Y\).
The reference log ratio is bounded at fixed \(P,n\).
If a list gain is \(-\infty\), all the other positive parts remain integrable.
Otherwise the logs in (13) are integrable and direct comparison with the replacement gives (13) with sign \(-J\).
C297 states a bounded variational test, and the direct density argument here covers the integrable logs actually used.

At earlier lag \(\ell\ge0\), symmetry and independence from \(X_0\) leave \(m_j^n\mathbb E(1-\cos B_{-\ell}(U_0))\), bounded above by \(\mathbb E|B_{-\ell}(U_0)|^2/2\).
Centering and independence across summands remove all cross terms.
For each summand the nonnegative sum of the coordinate second moments over \(\ell\ge0\) is \(\mathbb E\|U_{0,i}\|^2=s_i\).
This includes lag zero and costs at most \(h_*\sum_i r_i^2s_i/2\) once for the single translation.

### Fields and terminal deletion

Absolute Fourier expansion gives nonnegative means at nonnegative fields.
On two independent copies the product of the two observable differences averages to twice the covariance.
The onto map \((x,y)\mapsto(x+y,x-y)\) preserves Haar probability and each difference becomes a product of two sines times \(-2\).
Expansion of the transformed density then gives nonnegative multiples of squares of real integrals.
Differentiation under the finite integral proves coordinatewise monotonicity.
The transpose of multiplication by \(X\) preserves Haar probability since \(P(0)\ne0\) makes it surjective on the torus.
This suffices for left extension even without unimodularity.

Integrating the last mean in its field gives nondecreasing uniform increments in \([0,t]\), whose averages have the same limit \(p_P(t)\).
The integral in v90 has the extra factor \(e^{-nt}\).
The uniform prefix mean at site \(j\) dominates the corresponding increment divided by \(\mu\), which tends to \(p_P(\mu)/\mu\).
For fixed \(P,N\) this gives \(3c/4\) on all last \(N\) sites eventually under the larger fields.
Holding the earlier fields fixed on deletion, the derivative of \(J\) in an earlier field is a nonnegative difference of means.
Its derivative in a terminal field is the full mean.
Reducing all fields to \(\mu\) gives the last bound of (14), whose right side tends to \(Np_P(\mu)\).

The field iteration decreases from ones, and for \(x\ge m^n\) one has \(m^n\le\mathcal T^k(x)\le\mathcal T^{k-1}(\mathbf1)\) for \(k\ge1\).
Convexity gives the tangent increment \(\mu\epsilon\langle\mathcal T(x),\mathcal T(x)-x\rangle\) before the quadratic penalty.
After subtraction the lower bound is \(\mu\epsilon\|\mathcal T(x)-x\|^2/2\).
Taking the limit and substituting \(x=m^n+u/(\mu\epsilon)\) gives the stated upper bound for \(u\ge0\).
The linear terms match, so the second derivative on each nonnegative ray gives precisely the variance bound needed for block averages.

### Uniformity in the number and multiplicities of roots

In the orthonormal complex triangular form, subtracting the squared diagonal norm from \(\operatorname{tr}S^*S=s-1+e^{-2\sigma}\) gives
\[
  \|T\|_{\mathrm{HS}}^2
  =e^{-2\sigma}-1+\sum_\beta(1-|\beta|^{-2})
  \le e^{-2\sigma}-1+2\sigma\le2\sigma^2.
\]
Every occurrence contributes, so the \(s\) terms cancel before bounding the norm.
The diagonal discrepancy is at most \(C\mu\) and \(\sigma\le\mu\).
Once \((C+\sqrt2)\mu\le1/2\), the logarithm series gives (15) with real coefficients and \(e^{-\mu A}=S\).
Hence \(e^{\mu j A}=S^{-j}\), proving the normalization in (16) and (17).
The second moment of the \(q\)-th derivative is the squared norm of the single row \(aA^q\) divided by \(\mu\).
Using \(\|a\|^2=1-e^{-2\sigma}\le2\mu\) gives \(2C_0^{2q}\) as a bound without a dimension factor.

The countable coefficient conditions are measurable and the sum of their failure bounds is at most \(\eta\).
Diagonal subsequence extraction and the factorial denominators give compactness with every fixed derivative on bounded disks.
In particular differences in \(\mathcal H\) form a compact family.
A constant difference would have both modulus at most \(\delta/2\) at zero and sup norm at least \(\delta\), which is impossible.
Thus the original family can contain constants and the proof needs no negative half-line integral bound from v119.

For any putative failure of (18), pass to a subsequence converging in \(C^2[0,B]\).
The limiting derivative has finitely many zeros including endpoints by analyticity on a neighborhood.
Outside neighborhoods of arbitrarily small total length the derivatives are eventually bounded away from zero and second derivatives are uniformly bounded.
Integration by parts gives the stated \(2/(Rd_0)+Bd_1/(Rd_0^2)\) bound on each remaining interval.
For fixed \(R\) and a nonempty family, the error in replacing the normalized integral by the right endpoint average is at most
\[
  \mu\sup_{h\in\mathcal H}\|(e^{\mathrm i R h})'\|_\infty+2(B-B')/B.
\]
This tends uniformly to zero and proves (19), with the empty case vacuous.

### A measurable list and the limits

At fixed input the realized subset of the compact family is totally bounded.
Choosing one realized center per intersecting covering ball of radius \(\alpha/2\) gives the finite net even without closedness of that subset.
Ordering the witnesses before observation makes the cosine comparisons Borel and the subsequent distance tests deterministic for each pair.
Within each bin the retained centers have pairwise sup distance greater than \(\delta\) and initial discrepancy at most \(\delta/2\).
Their unit vectors have absolute cross pairings at most \(c^2/8\) by (19).
The real pairing of their sum with the data is at least \(\ell c/2\), so \(\ell^2c^2/4\le\ell+\ell(\ell-1)c^2/8\).
This gives (21) without any contribution from the size of the preliminary net.

For the \(M\) averaging weights \(1/M\), (14) gives variance at most \(1/(\epsilon B')\).
The gap \(3c/4-5c/8=c/8\) gives the second failure term in (22).
The joint success event is measurable in \(U_k,X_0\) as required for (5).
On it the approximating center scores at least \(5c/8-c/16>c/2\).
If discarded, this center is within \(\delta\) of a retained one, so the loss is at most \(B'(5\delta/4)^2\le25/16\), sufficient for (23).
Neither the decoder nor its weights use knowledge of that event.

A fixed positive violation of (2) forces a nonempty selection and a fixed positive pressure fraction since \(0\le\sigma\le\mu\) and \(0\le p_P(\mu)\le\mu\).
An empty selection already satisfies the bound.
Since \(M\sigma\le B'\), (22) loses at most \(\eta M\sigma+64/(\epsilon c^2)\) in the determinant term.
The remaining losses are at most \(2+\log(2L)+\sqrt B\), giving (24) separately for each block.
The earlier cost is at most \((1+\epsilon)R^2s/2\), and the terminal field sum is at most \((1+\epsilon)KB'\).
Use the lower bound for \(J\) and take \(n\to\infty\) for each fixed input and \(K\).
Division by \(KB'\) gives (25) without taking a limit of the actual gains or of \(J\).
Now \(K\to\infty\) removes \(R^2s/(KB')\) for that input.
At fixed \(C,c,\epsilon,\eta,B,R\) one may then take \(\mu\to0\), so \(B'\to B\).
Since \(\log L=O_{c,\eta}(1+\log B)\), increasing \(B\) removes the remaining fraction.
This bounds the violation by \(\epsilon+\eta\) for arbitrary positive \(\epsilon,\eta<1\).
The contradiction applies to every sequence at fixed \(C\), and nonnegativity of pressure gives the full-depth consequence.

For the repeated real root, \(I-D^*D\) is a sum of \(M\) operators of rank at most one.
Conjugation by \(D\) gives \(Q\), allowing at least \(s-M\) zero eigenvalues when \(s>M\) while retaining \(b_D=M\sigma\).
Also \(|e^{-h-\mathrm i\theta}-1|\le h+|\theta|\) verifies the stated angular examples in radians.
These examples impose no assertion of integral realization.
The comparison for several selections requires recovery in the common observation.
No argument here furnishes such recovery for all angular regions.
For v111 the quotient requires a nontorsion unit without circle conjugates and a nondivisible Laurent numerator.
For v113 the divergence uses irreducibility, \(d\log(2n)=o(n\mu)\) and \(\log|H_x|\ge(1-o(1))n\mu\) along the sequence with small pressure.
Neither comparison furnishes a bounded scaled cost for an admissible class.
The unrestricted alternative of a positive absolute gap or arbitrarily small positive total logarithmic Mahler measures for nonzero integer polynomials remains outside this result.

### Source evidence and attribution

I used the recorded statements in Smy08 (arXiv:math/0701397v2, §1) and Tao11 (preliminary edition, Theorem 1.7.15, printed pp. 200–201).
Monicity removes the leading coefficient term with no division by degree.
The Haar and probability laws, finite-dimensional Lebesgue measures and counting measures are sigma-finite.
Repeated nonnegative integration and separate treatment of signs therefore suffice, including for the measurable product with the law of \(Z\).
The repeated order in the display of Tao11 Theorem 1.7.21 plays no role.
I did not reopen the originals or independently audit the source proofs.

The local references identify the Gaussian normalization, entropy comparison, two-copy argument and earlier oscillation and packing methods.
I found three established results whose external attributions are not documented at the indicated passages of the permitted inputs.
They are the conditional normal formula and associated Gaussian log-determinant information identity in (6)–(7) with \(v=U\), the Ginibre correlation inequality for real parts of characters in the covariance step of (14), and complex Schur triangularization in the proof of (15).
For the first, the joint law has positive definite residual covariance on \(F\), so the ordinary formula applies there.
For the second, the characters are on a compact torus and their real parts have nonnegative field coefficients.
For the third, only finite-dimensional unitary triangularization is used.
The respective orthogonal decomposition, square expansion and eigenvector induction prove the needed facts directly.
These are mathematical identifications only.
The remaining source work is to verify exact references and their scope, keeping the list estimates and cluster conclusion distinct from these standard steps.
I found no unsupported external premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v126 cluster theorem](../../claims/Yin_C_G0933_v126.md#statement) | Full hypotheses, natural total logarithm, (1)–(2), uniformity, empty selection and full-depth consequence. |
| [Finding](#finding) | [v126 mathematical context](../../claims/Yin_C_G0933_v126.md#origin) | Past shift and summands, comparison of separation assumptions only. No assessment of project history or strategy. |
| [Finding](#finding) | [v126 innovation inequality](../../claims/Yin_C_G0933_v126.md#innovation) | Invertible contractions, singular support, arbitrary observation, sharp gain, measurable weights and (3)–(4). |
| [Finding](#finding) | [v126 finite lists](../../claims/Yin_C_G0933_v126.md#finite-list) | Success event, equal shares, empty list, fallback and constants in (5). |
| [Finding](#finding) | [v126 conditional law](../../claims/Yin_C_G0933_v126.md#conditioning) | Residual independence, (6)–(7), log integrability, countable mixture bound and fluctuation variance. |
| [Finding](#finding) | [v126 recurrence](../../claims/Yin_C_G0933_v126.md#recurrence) | Real dimensions, determinants, bilateral recurrence, orientation, multiplicities and (8)–(9). |
| [Finding](#finding) | [v126 common observation](../../claims/Yin_C_G0933_v126.md#comparison) | Law of the recursion, time indices, phase subtraction, direct sums and (10)–(12). |
| [Finding](#finding) | [v126 component lists](../../claims/Yin_C_G0933_v126.md#separate-lists) | Marginal successes, unscaled tolerances, projection, normalization and (12a). |
| [Finding](#finding) | [v126 additional conditioning](../../claims/Yin_C_G0933_v126.md#given-observation) | Joint and component applications of Lemma 1 with all observed coordinates. |
| [Finding](#finding) | [v126 earlier sites](../../claims/Yin_C_G0933_v126.md#prehistory) | Support measures, reverse integration, entropy sign in (13) and single cost including lag zero. |
| [Finding](#finding) | [v126 terminal fields](../../claims/Yin_C_G0933_v126.md#fields) | Haar substitution, covariance sign, increment limit, iteration, variance and deletion in (14). |
| [Finding](#finding) | [v126 uniform analytic bounds](../../claims/Yin_C_G0933_v126.md#analytic) | Off-diagonal norm, operator logarithm, derivative moments, compactness and (15)–(16). |
| [Finding](#finding) | [v126 future observations](../../claims/Yin_C_G0933_v126.md#lists) | Block length, scale, sampling identity (17) and order of choices. |
| [Finding](#finding) | [v126 oscillation](../../claims/Yin_C_G0933_v126.md#oscillation) | Initial bins, nonconstant limits, integration by parts and the uniform mesh in (18)–(19). |
| [Finding](#finding) | [v126 list construction](../../claims/Yin_C_G0933_v126.md#packing) | Borel selection, packing, failure probability and future loss in (20)–(23). |
| [Finding](#finding) | [v126 cluster estimate](../../claims/Yin_C_G0933_v126.md#limits) | All errors in (24)–(25), order of limits and uniformity at fixed \(C\). |
| [Finding](#finding) | [v126 repeated root and scope](../../claims/Yin_C_G0933_v126.md#jordan) | Defect rank, determinant, angular range, common observation and the remaining arithmetic requirements. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Monic root product, multiplicities and total natural logarithm. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15 for sigma-finite products, nonnegative sums and integration of both signs. |
| [Finding](#finding) | [v66 Gaussian density](../../claims/Yin_C_G0933_v66.md#proof) | Precision matrix equal to inverse covariance and exponent coefficient one half on the support. |
| [Finding](#finding) | [v85 past](../../claims/Yin_C_G0933_v85.md#past) | Zero weight, reciprocal spectrum and coordinate defect on the selected subspace. |
| [Finding](#finding) | [v85 translation](../../claims/Yin_C_G0933_v85.md#torus) | First coordinates and forward monic recurrence with the shifted time origin. |
| [Finding](#finding) | [v90 convention](../../claims/Yin_C_G0933_v90.md#statement) | Normalized negative logarithm and the separate bounded exterior count hypothesis. |
| [Finding](#finding) | [v90 pressure bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Limit and sign conversion at arbitrary exterior count. |
| [Finding](#finding) | [v90 one-variable argument](../../claims/Yin_C_G0933_v90.md#oscillation) | Integration off small neighborhoods of zeros of the limiting derivative. |
| [Finding](#finding) | [v107 real past](../../claims/Yin_C_G0933_v107.md#distribution) | Polynomial coefficients, conjugate pairing and counting norm only. |
| [Finding](#finding) | [v107 past determinant](../../claims/Yin_C_G0933_v107.md#gram) | Independence, multiplicities, reciprocal determinant and evaluation norm. |
| [Finding](#finding) | [v107 cosine means](../../claims/Yin_C_G0933_v107.md#profile) | Two copies, Haar shift and order of means for arbitrary nonnegative fields. |
| [Finding](#finding) | [v108 iteration](../../claims/Yin_C_G0933_v108.md#fields) | Maximal fixed point, tangent increment and positive perturbations in (4). |
| [Finding](#finding) | [v119 pressure](../../claims/Yin_C_G0933_v119.md#statement) | Ascending columns, radians, Haar probability and fixed-input length limit. |
| [Finding](#finding) | [v119 deletion](../../claims/Yin_C_G0933_v119.md#fields) | Terminal means, variance for nonnegative weights and unchanged earlier fields in (4)–(5). |
| [Finding](#finding) | [v119 summands](../../claims/Yin_C_G0933_v119.md#gaussian) | Independent innovations and backward recursion. The positive definite covariance bound there is unnecessary here. |
| [Finding](#finding) | [v119 densities](../../claims/Yin_C_G0933_v119.md#comparison) | Translation, two laws and normalized tests in (9)–(10), with support and earlier cost checked anew. |
| [Finding](#finding) | [v119 curves](../../claims/Yin_C_G0933_v119.md#curves) | Half-line condition in the earlier compact family and the role of nonconstant differences. |
| [Finding](#finding) | [v119 list bound](../../claims/Yin_C_G0933_v119.md#lists) | Subtraction and normalized vector pairing in (13)–(16). The selection rule in v126 is checked separately. |
| [Finding](#finding) | [C297 v1 comparison](../../claims/Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) | Bounded variational test as antecedent of the direct relative entropy calculation. |
| [Finding](#finding) | [v120 scale](../../claims/Yin_C_G0933_v120.md#statement) | Separation and reference length in (1) for the comparison only. |
| [Finding](#finding) | [v120 rows](../../claims/Yin_C_G0933_v120.md#rows) | Use of the separated norm bounds in selecting coordinates, for comparison only. |
| [Finding](#finding) | [v122 selections](../../claims/Yin_C_G0933_v122.md#statement) | Reference size of the first selection in the comparison. |
| [Finding](#finding) | [v122 dispersed scale](../../claims/Yin_C_G0933_v122.md#dispersed) | The reference size in (3) may differ from the second count. |
| [Finding](#finding) | [v122 covariance](../../claims/Yin_C_G0933_v122.md#rows) | Separation used in (5) and the covariance row bounds, for comparison only. |
| [Finding](#finding) | [v124 separated selection](../../claims/Yin_C_G0933_v124.md#statement) | Earlier separated hypotheses and conclusion for context only. |
| [Finding](#finding) | [v111 quotient](../../claims/Yin_C_G0933_v111.md#statement) | Hyperbolic unit, nondivisible numerator and direction of (2)–(3) only. |
| [Finding](#finding) | [v113 subgroup](../../claims/Yin_C_G0933_v113.md#statement) | Irreducibility, period size and subgroup hypothesis for the consequence of (1) only. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Gaussian argument and R2008. |
| [Finding](#finding) | [v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Past and translation arguments and selection of R2032. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Scope of the bounded-count theorem versus its elementary steps and R2039. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Past and field arguments and selection of R2122. |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Positive perturbation argument and selection of R2123. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Field, observation and list arguments and selection of R2135. |
| [Finding](#finding) | [C297 v1 decision](../../claims/Yin_C_G0297_v1.md#decision-isolated-whole-review-adoption) | C297 v1 selection of the bounded comparison within the argument and its two reviews. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Identification of the earlier coordinate argument only. |
| [Finding](#finding) | [v122 decision](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) | Scope of the earlier covariance estimates only. |
| [Finding](#finding) | [v124 decision](../../claims/Yin_C_G0933_v124.md#decision-arbitrary-separated-angles) | Scope of the synthesis for separated roots only. |
| [Finding](#finding) | [v111 decision](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selection of the conditional quotient conclusion and R2127. |
| [Finding](#finding) | [v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selection of the subgroup implication and R2128. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Gaussian normalization on positive definite spaces in v66. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Restricted past and forward recurrence translation in v85. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Elementary pressure limit and nonconstant oscillation argument in v90. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Cosine covariances, interval extension and real past determinant in v107. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Iteration from above and one-sided field bound in v108. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | v119 fields, normalized tests, compactness and packing within its original hypotheses. |
| [Finding](#finding) | [R0541](Yin_R_G0541_v1.md#current-fourier-deficit-finding) | C297 v1 self-review of the bounded entropy test. |
| [Finding](#finding) | [R0548](Yin_R_G0548_v1.md#f-g298) | C297 v1 independent finding on the same bounded test. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | v111 quotient divergence at the stated pressure, for the closing comparison. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | v113 size hypotheses and divergence, for the closing comparison. |
