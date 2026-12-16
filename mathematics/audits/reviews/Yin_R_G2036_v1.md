---
author: Yin
---

# Independent review of integer lifts and adaptive resets in C933 v86

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T03:39 UTC I found [C933 v86](../../claims/Yin_C_G0933_v86.md#statement) mathematically supported through (30), including all three theorems, the two prime-period applications and the stated quantifiers of the record test.
For fixed \(P,k,B\) with \(0<\mu<(\log2)/2\), \(B\ge B_*\) and \(k\ge16\), (6)–(7) give a doubly exponentially small upper bound in \(k\) on \(\limsup_{n\to\infty}\mathcal S_B/n\).
At each period the list may have any finite positive length and any prior, provided all its lifts represent one pairing.
This upper bound leaves open the exact maximum, the estimate with actual normalizers and the full collision sum.
The exclusion alone supplies no unbounded set of eligible records and establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer defense or earlier verdict on this candidate.
I received the fixed path and digest, Task and allocation context, review questions and notice of two registered editions.
Before opening the candidate I verified working-file SHA-256 `5EEC8880529D6B358502FD64D9190C8310573AE635F4BCC092D6A0C2A0C6C2D4`.
This finding covers the 48,262 bytes on lines 1–803 before any decision append.
I read the rules and Task scope, the candidate and the necessary mathematical passages, treating embedded review references as pointers.
I formed first findings before consulting earlier project verdicts, then checked the applicable decisions, findings, relationships, bindings and source passages.
I found no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Inverse columns and the two images

Irreducibility and nontorsion exclude every common root with \(X^n-1\).
Since \(S^{\mathsf T}=S^{-1}\), reciprocity gives \(C=S^{-d}P(S)\) and \(C^{-1}C^{\mathsf T}=S^d\).
The inverse images of the integer lattice under \(C\) and \(C^{\mathsf T}\) agree, and the coefficient quotient uses \(C\) while its characters satisfy \(P(S)x=0\bmod1\).
The two integrality requirements in (1) place the images of both \(H\) and \(H^{\mathsf T}\) in that character group.
Changing either representative in \(e(x^{\mathsf T}Hy)\) changes the exponent by an integer.
Coordinate tests separate both images, so the two orders of summation give their common size \(N\), which may be smaller than \(|\det C|\).

The residual of the \(j\)-th inverse column belongs to \(\operatorname{span}(c_i:i\ge j)\), pairs to one with \(c_j\) and to zero with its successors.
This gives the reciprocal length in (8).
For \(j\ge d\), reversal takes \(c_j\) to \(X^{n-1-j}P\) and the successors to exactly the preceding shifts.
The Gram ratio in v66 is the squared residual, so the half logarithm runs over \(s_d,\ldots,s_{n-1}\) once each.
Monic division gives the two integral kernel bases, and reflection of exterior factors preserves the circle norm and gives leading modulus \(e^\mu\).
These steps give \(s_i\ge\mu\) without the measure cutoff used later in the Gaussian iteration.
The simple-root evaluation matrix is invertible and its row bounds give \(|\det T|^2D_n^{\rm rem}\le n^d e^{2n\mu}\).
Telescoping from \(D_d^{\rm rem}=1\) thus costs \(d\mu+(d/2)\log n-\log|\det T|\) above \((n-d)\mu\).
Each wrapped column costs at most \(\log\|P\|_1\), including all columns for \(n<d\).
This checks (9)–(10), also for \(n=d\).

For \(L=H\mathbb Z^n\), the kernel of reduction on \(L\) is \(M_H=L\cap\mathbb Z^n\).
The integer columns of \(HC^{\mathsf T}\) lie in \(M_H\), and \(C\) identifies the inclusion \(M_H\subseteq L\) with an inclusion of index \(N\) in \(CL\subseteq\mathbb Z^n\).
Factoring through its two rank-\(r\) bases puts the determinant of that inclusion into every order-\(r\) minor of \(CHC^{\mathsf T}\).
The lexicographically last nonzero entry of the matrix of these minors survives multiplication by \(\bigwedge^r R\) on the left and its transpose on the right, scaled by the two diagonal products.
Indeed only equal or later row and column sets can enter.
Both products satisfy (10), and the orthogonal factors preserve the Frobenius norm.
In singular bases the top exterior power has just one nonzero singular value, \(s(H)\).
Its term in the real all-minors expansion gives \(D_t(H)\ge \log s(H)+(r/2)\log t\) for every \(t>0\), proving (2).
For \(r=0\) the image is trivial and the empty minor and its norm are one.

### Bilinear averaging and the change of law

The step transform is \(3/4+\cos(2\pi s)/4\).
For \(v=\sin^2(\pi s)/2\) one has \(v\le-\log(1-v)\le2v\).
The bounds \(2\|s\|_{\mathbb T}\le|\sin(\pi s)|\le\pi|s|\) give both constants in (12).
For each integer word the transform product agrees for all lifts, so it dominates the maximum of their Gaussian weights before taking expectation.
Averaging the bits first gives the action on \(H^{\mathsf T}X\), with a zero factor at a half-integer.
The indicator of \(H^{\mathsf T}(X-x_0)=0\bmod1\) uses the average over \(G\) with phase \(e((X-x_0)^{\mathsf T}h)\).
Taking absolute values bounds each mass on \(G'\) by \(e^{\Psi_{n,k}}/N\).
This gives the first line of (5) with the stated transpose and sign.

For every label of positive prior mass the conditional law has the same finite word support as \(q\), and normalization within the label preserves \(\omega\).
The unnormalized log ratio in (14) averages to \(-\lambda\mathbb E_*\|H_JY\|^2-D_{\rm KL}(\bar q\Vert q)\).
Replacing the weight by the maximum before applying concavity under \(\bar q\) gives the second comparison.
When all \(b_H\) coincide, dividing the maximum by that common value gives \(\sum_y\max_j q_j(y)\) after integration against \(q\).

The central bound follows from \(V''=2\pi^2\sec^2(\pi s)\).
The integral of \(V\) over one period is bounded by the integral of \(-2\log(2|s|)\) on the centered unit interval, which is two.
The density estimate uses the maximum of \(v^3e^{-v^2/2}/\sqrt{2\pi}\) at \(\sqrt3\).
The two tails contribute at most \(4u^2(64+8)\), since the integral of \((x+1/4)^{-3}\) from zero to infinity is eight.
Consequently \(B_*\le2\pi^2+288\le324\), while the truncated second moment on \(|uZ|<1/2\) increases to one as \(u\downarrow0\), giving \(B_*\ge\pi^2\).

With frequency \(2\pi\), covariance \((k/2)I_n\) gives exactly \(\lambda=\pi^2 k\).
The tilt adds \(kBHH^{\mathsf T}\) to the quadratic coefficient \(I_n/k\) in the density.
The new covariance is \((k/2)(I_n+Bk^2HH^{\mathsf T})^{-1}\), and equality of the nonzero spectra of \(HH^{\mathsf T}\) and \(H^{\mathsf T}H\) gives the mass \(e^{-D_t(H)}\).
Undoing the tilt gives the positive quadratic term in (15).
Each nondegenerate marginal has finite expected action bounded by \(B\) times its variance, and a zero marginal has zero action.
The exponent is integrable and its exponential has finite expectation by the change of law.
Jensen therefore proves (15) without a coordinate independence hypothesis.
For one lift \(I_*=0\), and (2) gives the claimed cost of at least \(\log(\pi k/2)\) per rank up to \(2\epsilon_n\) in the indicated measure range.

### Return conditioning and arbitrary lists

Projection onto the last occupied coordinate of \(CL\) and subtraction of multiples of a generator give distinct positive pivots, allowing skipped indices.
After applying \(C^{-1}\), each successive orthogonal length is at least the pivot times \(g_{j_i}\) because the earlier vectors lie in the larger preceding column span.
This proves the volume estimate and bounds the Gaussian sum by successively maximizing each translated scalar sum at zero.
Periodization at parameter \(x/\pi\) gives \(\vartheta(x)=\sqrt{\pi/x}\,\vartheta(\pi^2/x)\), hence \(\vartheta(xe^{-2v})\le e^v\vartheta(x)\) for \(v\ge0\).
The distinct pivots charge at most one \(\epsilon_n\) in each inequality of (16), uniformly in the sublattice and the positive Gaussian parameter.
Rank zero gives unit covolume and mass.

Under \(q\) both the real and residue images are differences of independent identically distributed variables.
Their atom bounds are the Cauchy–Schwarz bounds on a mass function paired with its translate.
Zero has positive mass, and on return the largest real atom still occurs at zero, with probability \(\Pr_q(HY=0)/p_0\).
The prior integer-endpoint result in C419 gives the deletion argument only.
Here the character average over \(G'\) enforces the finite-group return.
The modulus of each tilted bit factor is \(\cos^2(\pi x_i)+\sinh^2(s_i/2)\).
Deleting any subset of the \(nk\) differences can raise the return probability by at most a factor of two per deletion, by forcing each deleted difference to zero in the original experiment.
Even for deletion of all differences the estimate holds.
The resulting factors \(1+2\sinh^2(s_i/2)=\cosh s_i\) occur \(k\) times per coordinate.
Symmetry gives zero conditional mean, so comparison at zero with \(e^{k\|s\|^2/2}\) in each direction gives (17) under the original return law.

On \(U=\operatorname{im}H\) of positive dimension, \(A=HH^{\mathsf T}|_U\) is invertible.
Taking the trace against \(A^{-1}\) in (17) after applying \(H\) gives the bound \(kr\).
The entropy on \(M_H=H\Gamma\) bounds the negative log of the largest conditional mass from above.
Writing \(Z\) for the sum of the unnormalized weights in (19), comparison with the weights divided by \(Z\) bounds that entropy by \(r/2+\log Z\).
The covolume of \(A^{-1/2}M_H\) is \(\operatorname{vol}M_H/s(H)\).
At parameter \(1/(2\pi k)\) periodization gives the factor \((2\pi k)^{r/2}\) and exponent \(-2\pi^2 k\|H^{\mathsf T}v\|^2\) for \(v\in M_H^*\).
Here \(H^{\mathsf T}\) is injective on \(U\), and pairing against \(HC^{\mathsf T}\mathbb Z^n\subseteq M_H\) gives \(CH^{\mathsf T}v\in\mathbb Z^n\).
Thus (16) applies both to \(H^{\mathsf T}M_H^*\) and to \(L\), with \(\operatorname{vol}M_H=N\operatorname{vol}L\).
Combining the two errors with the determinant bound gives (18), since
\[
 \tfrac12\log t-\tfrac12\log(2\pi\mathrm e k)-\mu-F_\mu(2\pi^2 k)=\delta .
\]
This holds for all \(B>0\) independently of (15), and the zero matrix gives \(b_H=p_0=N=1\).

In (21) the two word laws have a common residue map, since the lifts agree modulo integers.
Discarding conditional divergences and using the maximal original residue mass gives the lower bound \(-\mathsf H_*(Z_0)-\log p_0\).
The residue is also a function of \(R\).
Using the prior average of (18) in (14) cancels \(\log N\) in the certificate, and (21) cancels \(\log p_0\), leaving (22).
Within each label the tilted atom bound follows from the original real maximum at zero and \(b_{H_j}\ge\Pr_q(H_jY=0)\).
The exponential moment at \(\lambda/2\) thus uses the rank of the individual image in (16).
The unlabelled entropy uses the whole lattice \(\mathcal L\) at \(u\).
These give (23) with the prior mean rank, even for repeated lifts or different ranks.
Since \(u-\lambda\ge0\), the moment bound enters with the correct sign and the error coefficient is \(2+1+2(u-\lambda)/\lambda\).
This proves (6) uniformly over all finite nonempty lists of one pairing, with no bound on list lengths or integer entries.

For \(s/2\ge\log2\), \(e^{-2\mu}>1/2\) bounds the geometric ratio by \(e^{-s/2}\le1/2\).
Consequently \(F_\mu(s)\le4e^{-s/2}\) and \(0<f\le4e^{-\pi^2 k/4}\).
For \(B\ge\pi^2\) and \(k\ge16\) the margin over \((\log k)/4\) is at least \(\tfrac12\log(12/11)-4e^{-\pi^2 k}>0\).
When \(\delta>0\), \(u_*\) leaves \(\delta/2\) in (6).
In the range of (7), \(u_*/2\ge\pi^2 k\delta/(8f)\) yields exactly the stated lower estimate with denominator \(128\).
The error divided by \(n\) vanishes after fixing \(P,k,B,u\), including the resulting \(u_*\).
There is no need to exchange a growing power or a varying polynomial with the period limit.

### Resets, prime quotients and degree records

For \(n>d\), \(P_0=1\) and the orientation of \(C\) give the forward recursion off \(D\).
The residual keeps every wrap term on the initial rows.
The integral map \(I-CW_D\) takes values supported on \(D\) and fixes every vector supported there.
This proves both the real rank and the full integer image in (25), including \(D=I_n\).
Subtracting \(W_D\) preserves the two maps of \(C^{-1}\).
At fixed size there are \(\binom{n-d}{r-d}\) choices, and for arbitrary priors \(\bar r=\mathbb E_*|D|\).
Division by \(n\) in (6) gives (26) and the factor \(2/\delta\) on every subsequence of nonnegative certificates.

For the periodic quotient, the determinant of multiplication by \(\alpha^n-1\) is the same norm in the original and maximal orders.
Neutral conjugates have infinite order, so the recorded logarithmic-form bound costs \(O_P(\log(2n))\).
The other conjugates contribute \(n\mu+O_P(1)\) in total.
In the original order, a nonzero difference in an ideal of index \(B_0\) has absolute norm at least \(B_0\).
The half-open cells of v76 (11) have strict difference bounds whose product over the embeddings is \(B_0\), counting complex places twice.
This leaves only polynomially many distinct evaluations per period fiber for fixed \(P,k\).
Merging changes the collision probability by at most that factor.
Concatenation of independent block collisions gives the subadditive limit for the original negative log probabilities, and the \(k\) differences give the power \(2k\) in \(Z_n\).

I checked the reciprocal case of C899 v5 used in v76 (13).
Inversion gives relative degree two over the trace field, hence \(d=2g\) and the squared absolute trace resultant is the absolute norm of \(\Phi_p(\alpha)\).
Dividing the period norm by \(|P(1)|\) supplies the rate of the absolute norm.
The Chinese remainder theorem realizes the maximal local depths together.
Outside the finitely many bad characteristics, a unique largest valuation fixes the trace root under Frobenius and gives that depth by approximation in \(\mathbb Z_\ell\).
A tie costs at most twice the sum of pairwise minima, with the normalization in C899 (2) from the sum of the residue degrees.
The exceptional characteristics disappear for large \(p\) by the fixed orders of reduced units and \(p\nmid P(1)\).
Multiplicatively independent representatives have distinct pairs of powers of height \(p\mu/d\) in one fixed field, so the normalized finite-place contribution in CZ05 is \(o_P(p)\).
For dependent representatives of different inverse pairs the equal positive heights give a nontrivial torsion twist, with bounded nonzero norm of \(\zeta^p-1\) eventually.
These arguments include the empty pair sum at \(g=1\).
Thus \(2\log M_p=p\mu+o_P(p)\) along all primes, independently of the maximizing representative.

The quadratic quotient has basis \(1,z\), with \(P(z)=\Phi_p(z)=0\) and \(z^p=1\).
The rows of \(V_p\) are the transposed coefficient columns, starting with the two coordinate rows.
Hence \(V_p^{\mathsf T}\) is onto and both \(D_0\) and \(D_0^{\mathsf T}\) give the full two-coordinate image in (27), even for composite \(M\).
The resulting \(N=M^2\) is the divisibility factor for that pairing.
For the full pairing, projecting to the quadratic quotient only increases the collision probability.
The Fourier sums therefore satisfy \(Z_p(2k)\le (|R_p|/M^2)U_p(k)\), and the reverse comparison \(U_p(k)\le Z_p(2k)\) follows from the injection.
The log index is \(o_P(p)\), giving the common limit \(\mu-h_{k,2}(P)\) after division of both logarithmic sums by \(p\).
Subtracting the log index in the full group case changes \(\log N\) to \(2\log M\), which is already the group term in the other case.
This gives (28) for \(B\ge B_*\).
Within a list one may vary the lift while retaining its pairing.
For \(p>d\), \(Ce_0\) reads every coefficient without wrapping, of rank \(g\) on the reciprocal perturbations.
A distinct monic integral reciprocal competitor has a trace polynomial coprime to \(T_0\), so coincidence of the pairs on an unbounded sequence would force a fixed nonzero Bézout integer to be divisible by unbounded \(M_p\).

In the small-measure range v66 gives eventual leverage at most \(1/2\).
Its central and tail Gaussian bounds, the Lipschitz bound on \(L_s\) at fixed \(s\) and the Gram excess yield the integral error \(O_{P,s}(\log(2p))\).
The ellipsoids are disjoint by integrality and invertibility of the periodic recurrence.
Symmetric translation cancels the cross term, and division by the ellipsoid volume contributes the square root of the Gram determinant in the upper bound.
The first comparison of v66 (16) thus gives v76 (14) before passage to cosines.
Putting \(s=k/2\) produces \(4s=2k\) in \(\Psi_{p,k}\).
Since the left side of (28) divided by \(p\) converges and both \((\log N)/p\) and \(2(\log M)/p\) tend to \(\mu\), taking the upper limits of the lower bounds gives (29) for arbitrary sequences of lists.

At each bounded degree the coefficient bounds at \(M\le2\) and the competitor \(2\) ensure attainment among all integer polynomials.
A strict improvement below \(\log2\) requires unit content and both extreme coefficients of absolute value one, since a zero root is removable and the measure bounds the absolute values of both coefficients.
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict threshold gives reciprocity, and \(\theta_0<4/3<\sqrt2\).
Failure of the gap would therefore give shrinking eligible records.
For each record choose \(k=\lceil\log d\rceil\) first.
Extending the choices at unbounded successful periods arbitrarily to the other primes, (29) gives \(\Delta_k(P)\ge2d^{-A_0}-L_{k/2}(\mu)\).
For \(\mu\le1/100\), \(e^{2\mu}-1\le3\mu\) gives the denominators \(216\mu\) and \(54\mu\) for the geometric estimates at \(k/2\) and \(2k\), respectively.
Both bounds are \(o(d^{-A_0})\) along shrinking records, proving sufficiency.

For the exclusion, (6) bounds the supremum at each period with the same error for every list.
In the two families of (28), replacing \(\log N\) by \(p\mu\) costs \(o_P(p)\) uniformly over choices.
This replacement need not hold for smaller images of general pairings.
The magnitude of the exponent in (7) divided by \(\log d\) tends to infinity, so the upper limit is strictly below \(2d^{-A_0}\) at all sufficiently large eligible degrees.
Monotonicity of \(D_t\) and independence of (3) from \(B\) let one use \(B_*\) throughout this exclusion.
The period threshold may depend on the record and \(A_0\).
For the additional comparison only, Voutier gives \(e^{2\mu}-1>4/\log^3(3d)\).
The two terms with indices \(\pm1\) and \(\log(1+2x)\ge2x/3\) for \(0\le x\le1\) give the lower bound with exponent \(-k\log^3(3d)/288\), which dominates (7) at this power.

For fixed \(B\ge B_*\) and allowed families the exact negation requires, for every \(A_0>0\) and integer \(d_0\ge2\), an eligible record of degree at least \(d_0\) with strict failure at every sufficiently large prime for every allowed choice.
The exclusion proves eventual failure for each sufficiently large eligible record if present.
It cannot provide the existential quantifier when the eligible degrees are bounded.
Even unbounded record degrees would impose no zero limit by that quantifier alone.

### Source completeness and prior evidence

I found the source uses supported at the scopes bound below.
I checked the retained Den09, Vou96, Kni14, Fuk19, Li26, MT10, BV04 and IWK20 passages and the Tao09 formulae directly.
I used the recorded Smy08, Smy71, Wus02 and CZ05 inspections for the indicated normalizations and established statements.
I accept these external inputs at their checked scopes without a new full proof audit of the originals.
Den09's height sentence is excluded by the recorded correction \(m(P)=d h(\alpha)\).
With basis columns the inclusion in Fuk19 is \(A=BV\), as stated in the remark preceding Theorem 1.2.6 despite the reversed display in its proof.
The candidate independently counts the cosets with positive pivots.
Knill's formula uses an ordinary transpose, so the real specialization works and the complex version requires conjugating the first factor.
IWK20 supplies the equal-normalizer comparison only.
For the known identities proved locally, MT10 §IX immediately after (19) gives the relative entropy chain rule in (21) on the joint law of the word and its residue, before any product assumption.
BV04 Example 3.25 also identifies the finite-support entropy comparison in (19) and (23).
Tao09 Exercises 41 and 54 apply after an invertible linear change in the real span.

The reviewed prefixes for C933 v76 and v35, C345 v917 and C910 v16 match the corresponding review digests.
For v66 the earlier line 171 wording recorded in R2020 reproduces the R2008 digest in memory.
The present Tonelli attribution covers the same nonnegative mixtures.
The first 308 lines of C926 v5 have SHA-256 `67FD4CEFA0D9338371ABCF748B56AC85C6600D816BF192BC793088C494A1169B`, matching R1998 and differing from the input to R1584.
I checked the current Gaussian and probability conventions and first entropy paragraph directly, using R1584 only for comparison at its earlier revision.
The clarified spectral bound and optimizer do not enter this use.
R535 is a self-review of the original norm cells.
I checked the ideal adaptation and the finite-group extension of C419 directly.
The norm and polynomial-parameter comparisons in the opening supply no premise for (1)–(30).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Summary and origin](../../claims/Yin_C_G0933_v86.md#origin) | Opening claim, provenance as stated and comparison with earlier parametrizations. |
| [Finding](#finding) | [C933 v86 statement](../../claims/Yin_C_G0933_v86.md#statement) | Full domain, reciprocal convention, common images, ranks and Theorem 1 including (1)–(2). |
| [Finding](#finding) | [Word experiment](../../claims/Yin_C_G0933_v86.md#experiment) | Law, action, constants, (3)–(5), all priors, Theorem 2 and the single-lift consequence. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0933_v86.md#restriction) | Theorem 3, (6) for every \(B>0\), (7) with its separate hypotheses, uniformity and fixed-input errors. |
| [Finding](#finding) | [Ordered inverse columns](../../claims/Yin_C_G0933_v86.md#proof) | Complete argument for Theorem 1 from dual residuals through the exterior-power estimate. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0933_v86.md#pivots) | Dual bases, reversal, all short periods, Gram ratios and constants in (8)–(10). |
| [Finding](#finding) | [Index and minors](../../claims/Yin_C_G0933_v86.md#index) | Perfect pairing, two lattice inclusions, divisibility, lexicographic choice, (11) and rank zero. |
| [Finding](#finding) | [Bilinear average](../../claims/Yin_C_G0933_v86.md#bilinear) | Transforms in (12), invariant phase, pointwise maximum, (13) and mass bound on the transpose image. |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0933_v86.md#information) | Support, label marginal, mixture divergence, Jensen and equal-normalizer case of (14). |
| [Finding](#finding) | [Normalizers](../../claims/Yin_C_G0933_v86.md#normalizers) | Both bounds for the Gaussian constant, covariance, singularities, integrability and direction of (15). |
| [Finding](#finding) | [Sublattices](../../claims/Yin_C_G0933_v86.md#sublattices) | Arbitrary ranks, triangular basis, translated scalar sums, scaling and both bounds in (16). |
| [Finding](#finding) | [Return](../../claims/Yin_C_G0933_v86.md#return) | Common kernel, original real and modular atom maxima and conditioning at zero. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0933_v86.md#covariance) | Finite character average, every deletion, all copies and directional second derivatives in (17). |
| [Finding](#finding) | [Zero lift](../../claims/Yin_C_G0933_v86.md#zero) | Return lattice, real span and dual, normalizations, rank cases and both error terms in (18)–(20). |
| [Finding](#finding) | [Residual](../../claims/Yin_C_G0933_v86.md#residual) | Both residue maps, cancellation, conditional tilted moment, unconditional entropy and (21)–(23) leading to (6). |
| [Finding](#finding) | [Power dependence](../../claims/Yin_C_G0933_v86.md#constants) | Positivity, geometric estimates, margin at 16, optimized parameter and denominator 128 in (7). |
| [Finding](#finding) | [Resets](../../claims/Yin_C_G0933_v86.md#resets) | Wrap terms, integer image, rank, counting and arbitrary distributions in (24)–(26). |
| [Finding](#finding) | [Prime transfer](../../claims/Yin_C_G0933_v86.md#primes) | Both pairings, composite moduli, full arithmetic observation, index subtraction, powers and limits in (27)–(29). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v86.md#records) | Entire test (30), sufficiency, uniform obstruction, period limit before varying degree, Voutier comparison and exact negation. |
| [Finding](#finding) | [Project inputs](../../claims/Yin_C_G0933_v86.md#inputs) | Dependency selection, comparison roles, earlier review limits and local adaptations. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0933_v86.md#sources) | Edition and statement checks, height and transpose qualifications, attributions and proof limits. |
| [Finding](#finding) | [C933 v66 theorem](../../claims/Yin_C_G0933_v66.md#statement) | Definition (1), small-measure range, full-mask powers and limit (6). |
| [Finding](#finding) | [v66 update](../../claims/Yin_C_G0933_v66.md#proof) | Centered and tail bounds in (7)–(10) for the integral estimate. |
| [Finding](#finding) | [v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Nonnegative mixtures, coefficient mass and present Tonelli attribution. |
| [Finding](#finding) | [v66 Gram calculation](../../claims/Yin_C_G0933_v66.md#gram) | Remainder coordinates, shift bases, residual, monotonicity and reflection in (12) without a cutoff. |
| [Finding](#finding) | [v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | Simple-root specialization of (13), determinant and logarithmic error. |
| [Finding](#finding) | [v66 iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Eventual leverage, fixed-power regularity and (14)–(15) for the full mask. |
| [Finding](#finding) | [v66 periodic quotient](../../claims/Yin_C_G0933_v66.md#periodic) | Shift orientation, finite duality, recurrence and disjoint ellipsoids. |
| [Finding](#finding) | [v66 integration](../../claims/Yin_C_G0933_v66.md#integration) | First inequality in (16), symmetric shifts, volume, Gaussian sum and cosine comparison. |
| [Finding](#finding) | [v66 inputs](../../claims/Yin_C_G0933_v66.md#inputs) | Scope of kernel, reflection and matrix estimates. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected Gram and periodic reasoning with its later attribution. |
| [Finding](#finding) | [C933 v76 statement](../../claims/Yin_C_G0933_v76.md#statement) | Action, law in the original order, maximizing root, injection, comparison and both limits in (1)–(4). |
| [Finding](#finding) | [v76 measure range](../../claims/Yin_C_G0933_v76.md#entropy) | Power and measure domain for the masked Gaussian estimate. |
| [Finding](#finding) | [v76 collisions](../../claims/Yin_C_G0933_v76.md#proof) | Subadditivity, principal norm, ideal cells and Fourier power in (10)–(12). |
| [Finding](#finding) | [v76 trace root](../../claims/Yin_C_G0933_v76.md#modulus) | Trace degree, (13), quotient, injection, index and identification by unbounded pairs. |
| [Finding](#finding) | [v76 Gaussian sum](../../claims/Yin_C_G0933_v76.md#masked) | Estimate (14) at \(s=k/2\) and its dependence on the fixed input. |
| [Finding](#finding) | [v76 records](../../claims/Yin_C_G0933_v76.md#records) | Strict minima, measure range, (27)–(28) and choice of power before the period limit. |
| [Finding](#finding) | [v76 dependencies](../../claims/Yin_C_G0933_v76.md#inputs) | Actual norm, maximal modulus, record and Gaussian inputs to the reduction. |
| [Finding](#finding) | [v76 decision](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Selected collision, masked and record arguments and their external dependencies. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the rational reciprocal perturbation space only. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank convention and limit of the compression argument. |
| [Finding](#finding) | [C345 v917 Gaussian formula](../../claims/Yin_C_G0345_v917.md#gaussian) | Equation (3), sign, arbitrary positive width, covolume and maximum in the real span. |
| [Finding](#finding) | [C345 v917 decision](../../claims/Yin_C_G0345_v917.md#decision-loss-from-half-integral-coefficient) | Selected periodization proof only. |
| [Finding](#finding) | [C926 v1 covolume](../../claims/Yin_C_G0926_v1.md#statement) | Definition in the real span and the zero lattice. |
| [Finding](#finding) | [C926 v5 Gaussian laws](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual, translate, width conversion and zero rank. |
| [Finding](#finding) | [C926 v5 probabilities](../../claims/Yin_C_G0926_v5.md#probabilities) | Entropy, divergence, natural logs, supports and centered covariance. |
| [Finding](#finding) | [C926 v5 entropy](../../claims/Yin_C_G0926_v5.md#entropy-proof) | First paragraph applied to finite laws and positive summable comparison weights. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Selected entropy proof and stated clarifications to the earlier revision. |
| [Finding](#finding) | [C419 domain](../../claims/Yin_C_G0419_v1.md#statement) | Integer endpoints, original three-point law and conditional variance proxy. |
| [Finding](#finding) | [C419 deletion](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | Argument for (1)–(2) before the new finite-group specialization. |
| [Finding](#finding) | [C419 decision](../../claims/Yin_C_G0419_v1.md#decision-complete-isolated-whole-adoption) | Adoption of the integer-endpoint argument only. |
| [Finding](#finding) | [C345 v578 domain](../../claims/Yin_C_G0345_v578.md#statement) | Fixed unit, maximal-order quotient and normalization. |
| [Finding](#finding) | [C345 v578 norm](../../claims/Yin_C_G0345_v578.md#quotient) | Period growth at the three embedding types. |
| [Finding](#finding) | [C345 v578 decision](../../claims/Yin_C_G0345_v578.md#decision-conductor-density-reviewed) | Norm estimate and logarithmic-form input. |
| [Finding](#finding) | [C899 v5 modulus](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal case of (1) along all prime orders. |
| [Finding](#finding) | [Local construction](../../claims/Yin_C_G0899_v5.md#local) | Resultant, simultaneous exponents, unramified support and valuation loss. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent pairs and nontrivial torsion twists after inverse pairing. |
| [Finding](#finding) | [C899 v5 decision](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Adoption of the all-prime limit without the optional screening condition. |
| [Finding](#finding) | [Signed resultant](../../ledger/Yin_L_G0462_v42.md#substitution) | Fixed-base positive-sign instance of (2) also supplied by the period norm. |
| [Finding](#finding) | [C281 norm cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Original strict separation and complex side lengths before adaptation to ideals. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Earlier cell argument and self-review boundary. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all integer competitors, attainment, irreducibility and the strict reciprocal threshold. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record argument only, independently of the code bounds. |
| [Finding](#finding) | [C933 v77 comparison](../../claims/Yin_C_G0933_v77.md#tests) | Small difference growth and weighted parameter laws as context. |
| [Finding](#finding) | [C933 v80 comparison](../../claims/Yin_C_G0933_v80.md#gauss) | Word norm and primitive projection in (23) as context. |
| [Finding](#finding) | [C933 v81 comparison](../../claims/Yin_C_G0933_v81.md#application) | Polynomial parameters on a norm fiber as context. |
| [Finding](#finding) | [C933 v82 comparison](../../claims/Yin_C_G0933_v82.md#records) | Low-cost sets, covers and weighted laws as context. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 finding, prefix and bindings for the Gram and periodic calculations. |
| [Finding](#finding) | [R2008 Gram ratios](Yin_R_G2008_v1.md#full-polynomial-and-endpoint-leverage) | Residual identity and evaluation bound before the small-measure cutoff. |
| [Finding](#finding) | [R2008 integration](Yin_R_G2008_v1.md#periodic-characters-and-pressure) | Shift, ellipsoid argument and the Gaussian comparison in (16). |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent v76 finding at its reviewed prefix, dependencies and bindings. |
| [Finding](#finding) | [R2020 modulus](Yin_R_G2020_v1.md#collision-probability-and-the-maximal-modulus) | Fixed-base norms, collision comparison, simultaneous trace roots and two-coordinate limit. |
| [Finding](#finding) | [R2020 masks](Yin_R_G2020_v1.md#masked-sums-and-noisy-observation) | Gaussian estimate before comparison with cosines. |
| [Finding](#finding) | [R2020 limits](Yin_R_G2020_v1.md#degree-records-and-the-order-of-limits) | Record reduction and the growing-power bound. |
| [Finding](#finding) | [R2020 evidence](Yin_R_G2020_v1.md#evidence-and-source-limits) | Earlier v66 wording, external statement scope and entropy attribution. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the v16 observation convention at its own hypotheses. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | Independent v917 finding and bindings for (3). |
| [Finding](#finding) | [R1583 translates](Yin_R_G1583_v1.md#gaussian-translates-and-existence-of-pressure) | Lattice coordinates, Fourier normalization, dual and translated maximum. |
| [Finding](#finding) | [R1583 source check](Yin_R_G1583_v1.md#source-completeness-and-scope) | Tao09 attributions for the Gaussian and Poisson formulas. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Independent finding on the earlier v5 digest only, including its two qualifications. |
| [Finding](#finding) | [R1584 entropy](Yin_R_G1584_v1.md#entropy) | Earlier cross-entropy argument compared with the current first paragraph. |
| [Finding](#finding) | [R1998 digest](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | Later v5 prefix digest and the limit of historical coverage. |
| [Finding](#finding) | [R2014 digest](Yin_R_G2014_v1.md#earlier-evidence-and-source-scope) | Corroboration of the v66 and v5 revision distinctions. |
| [Finding](#finding) | [R2026 digest](Yin_R_G2026_v1.md#source-and-review-limits) | Current v5 width convention and earlier digest distinction. |
| [Finding](#finding) | [R2030 digest](Yin_R_G2030_v1.md#dependency-evidence-and-source-scope) | Corroboration of the later v5 digest and v66 attribution. |
| [Finding](#finding) | [R639](Yin_R_G0639_v1.md#isolated-conditional-gaussian-whole-finding) | Independent C419 integer-map moment argument before the finite-group extension. |
| [Finding](#finding) | [R562 v715](Yin_R_G0562_v715.md#finding) | Independent period-norm check including neutral embeddings. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent local-depth and pairwise-loss checks at fixed base. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the original strict norm cells only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 finding and bindings for the strict minima. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All integer competitors, even degree and strict reciprocity threshold. |
| [Finding](#finding) | [R2023](Yin_R_G2023_v1.md#finding) | Recorded coverage of the v77 parameter comparison only. |
| [Finding](#finding) | [R2028](Yin_R_G2028_v1.md#finding) | Recorded coverage of the v80 primitive norm comparison only. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Recorded coverage of the v81 prime application only. |
| [Finding](#finding) | [R2029](Yin_R_G2029_v1.md#finding) | Recorded coverage of the v82 record comparison, excluding the unrelated quantitative source estimate. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities and edition distinctions, including Kni14 and IWK20. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, root product and unit-circle zeros. |
| [Finding](#finding) | [Den09 correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | Degree factor in absolute logarithmic height. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf#page=1) | ArXiv 0905.0604v1, §1, pp. 1–2, logarithmic integral and height wording. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, additivity and absolute height. |
| [Finding](#finding) | [Vou96 unit](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion number of degree at least two. |
| [Finding](#finding) | [Vou96 edition](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | ArXiv 1211.3110v1, pp. 1 and 3, degree and height normalization. |
| [Finding](#finding) | [Vou96 inequality](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2, strict bound for total measure in the comparison after (30). |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | ArXiv 1306.0062v3 and transpose convention. |
| [Finding](#finding) | [Kni14 product](../../literature/pdf/Kni14--arxiv-v3.pdf#page=1) | Formula (1) on the selected row and column sets. |
| [Finding](#finding) | [Kni14 expansion](../../literature/pdf/Kni14--arxiv-v3.pdf#page=16) | Theorem 7 and Corollary 8 with both matrices equal to \(\sqrt t H\), including the empty minor. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Spring 2019 course identification only. |
| [Finding](#finding) | [Fuk19 bases](../../literature/pdf/Fuk19.pdf#page=10) | Printed pp. 6–8, Theorems 1.2.5–1.2.6, triangular bases and index within a common span. |
| [Finding](#finding) | [Fuk19 orientation](../../literature/pdf/Fuk19.pdf#page=11) | Printed p. 7, Remark 1.2.1 and the reversed display in the proof of Theorem 1.2.6. |
| [Finding](#finding) | [Tao09 attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Gaussian Fourier transform and evenness. |
| [Finding](#finding) | [Tao09 original](../../literature/pdf/Tao09/fourier-transform-20090406.html) | 6 April 2009, §3, Exercises 41 and 54, width, Fourier convention and Schwartz periodization. |
| [Finding](#finding) | [Li26 convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Natural logarithms and entropy endpoints only. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | ArXiv 2609.01529v2, §1.1, Shannon and maximum-atom formulas. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv 0901.0044v2. |
| [Finding](#finding) | [MT10 entropy](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV and entropy interpretation on pp. 4–5 for the finite chain rule. |
| [Finding](#finding) | [MT10 divergence](../../literature/pdf/MT10--arxiv-v2.pdf#page=11) | Section IX, (19) and the next display for the conditional divergence decomposition. |
| [Finding](#finding) | [BV04 Jensen](../../literature/pdf/BV04.pdf#page=91) | Seventh printing, printed p. 77, §3.1.8, (3.5) with integrability. |
| [Finding](#finding) | [BV04 divergence](../../literature/pdf/BV04.pdf#page=104) | Printed p. 90, Example 3.19, (3.17) and cancellation for probability vectors. |
| [Finding](#finding) | [BV04 conjugate](../../literature/pdf/BV04.pdf#page=107) | Printed p. 93, Example 3.25 on finite positive comparison weights. |
| [Finding](#finding) | [IWK20 edition](../literature/IWK20/readme.md#edition) | ArXiv 1807.07878v1 and finite alphabets. |
| [Finding](#finding) | [IWK20 formula](../../literature/pdf/IWK20--arxiv-v1.pdf#page=7) | Remark 1 and Theorem 1, nats and maximum over labels of positive mass. |
| [Finding](#finding) | [IWK20 comparison](../../literature/pdf/IWK20--arxiv-v1.pdf#page=9) | Lemma 2, first inequality, with word as output. |
| [Finding](#finding) | [Wus02 edition](../literature/Wus02/readme.md#cambridge-2002) | Published chapter and printed pp. 5–6. |
| [Finding](#finding) | [Wus02 theorem](../literature/Wus02/Yin_U001.md#wus02-u001) | Nonzero logarithmic form with fixed algebraic arguments. |
| [Finding](#finding) | [Wus02 specialization](../literature/Wus02/Yin_U001.md#unit-circle) | Polynomial lower bound at every neutral conjugate. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | ArXiv v2 and proposition numbering. |
| [Finding](#finding) | [CZ05 unit](../literature/CZ05/Yin_U001.md#cz05-u001) | Recorded statement and finite-place scope. |
| [Finding](#finding) | [CZ05 gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, (2.8), finite exceptions, normalization and fixed-field use. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Prior inspection of the original theorem and its endpoint qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on a monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 application](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant term and applicable theorem scope. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Positive definite row Gram matrix and the singleton-block bound in v66. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative Gaussian mixtures in v66. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive logarithmic gap. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives over all nonzero integer polynomials and the completion boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 directions on full input, repeated prime periods and collective mass, as context only. |
