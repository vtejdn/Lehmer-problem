---
author: Yin
---

# Rank and relation costs for binary sums in C933 v70

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T00:57 UTC I found the full [statement](../../claims/Yin_C_G0933_v70.md#statement) and argument of C933 v70 supported.
This covers the opening assertions, Theorems 1 and 2, the polynomial bound and its extra term, the joint return probabilities, (1)–(14) and the stated limits.
The cost in (3) is nonnegative and can vanish at rank zero.
The probability in (6) includes identical words and is unconditional.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development briefing or author defense.
I received the fixed path and digest, Task and allocation context, questions to check and notice of the historical v5 digest issue.
Before inspecting v70 I verified working-file SHA-256 `681F961297689F0D83771DF07878DF1B410A226B89385879A33EA69BE2BA352C` for the 20,518 bytes on lines 1–355, before any assessment append.
I read the applicable rules and Task materials, then the candidate, mathematical inputs and relevant source units.
I treated mentions of reviews in the assignment and fixed text as locators.
I formed my own first findings before opening prior project findings, then compared the applicable decisions, relationships, bindings and further source evidence.
I found no local `mathematics/erratum.md` or relevant pending objection.
This review makes no assessment or completion decision and claims no proof-assistant verification.

### Periods, pivots and dependence in prefix order

At rank zero all columns vanish and the empty or zero coefficient vector gives every \(s_i=0\).
Otherwise a nonsingular minor of \(B\) gives rational coordinates and \(B^{\mathsf T}\) has a real right inverse \(U\).
Translation by \(Ut\) preserves the torus integral for each fixed \(t\).
Each change \(t\mapsto t+q e_j\) adds the integer \(q(u_i)_j\) in turns, so the common period works for the absolute values and all their positive powers.
Write \(\vartheta\) for the pivot offsets in pivot order.
In the translated box put \(t=m+z-B^{\mathsf T}x-\vartheta\), with \(m\in\{0,\ldots,q-1\}^k\).
The pivot phases reduce to \(z_j\) modulo one and each other offset can be taken as \(\theta_i+u_i^{\mathsf T}(m-\vartheta)\).
The shift has unit Jacobian and the \(q^k\) cubes each carry weight \(q^{-k}\).
This verifies (8) even for a nonsaturated pivot lattice and arbitrary real offsets.

Integrating the tangent inequality and taking endpoint limits gives the centered cosine bound.
The change of variables \(\sqrt a\,W^{1/2}(z-c)\) normalizes the density, so the initial multiplier per pivot is \(\sqrt{\pi/a}=e^{-\beta}\) at \(a=9/2\).
Every earlier coordinate vector is supported on earlier pivot coordinates.
Consequently \(W\) is the Gram sum of the earlier columns on that block and the identity on the future block.
At a nonpivot with coordinate vector \(u\), both \(u\) and \(W^{-1}u\) vanish on the latter.
Thus the earlier coefficients \(u_j^{\mathsf T}W^{-1}u\) reproduce \(u\), are orthogonal to the kernel and have squared norm \(h=u^{\mathsf T}W^{-1}u\).
Injectivity of \(B\) preserves this minimization.
Processing all pivot factors first therefore leaves the chronological minimum in (1) unchanged.
A nonzero dependent column still updates the matrix.
For \(u\ne0\) we have \(b=W^{-1}u/(1+h)\), \(p=h/(1+h)\) and \(\det W/\det W'=1-p=e^{-2s_i}\) by the single nontrivial eigenvalue of the relative update.
For \(p=0\) the column vanishes, and dropping its bounded factor costs nothing.

In v66 (8) the Gaussian parameter \(r\), direction \(a\), shift \(s\) and integration variable \(x\) become \(a,b,x,z\) in v70 (10).
The Fourier power \(r\) of v70 is separate, and the scalar \(c\) in (5) is unrelated to the center vector in (10).
Expanding with \(W'b=u\) gives \(t^2-2xt+px^2\) with the displayed signs.
All shifts can be fixed from the old center, the offset and the branch before integration.
The half-open representative is Borel measurable.
Nonnegative sums of the densities on counting and Lebesgue spaces allow Tonelli at each finite step, with a common updated matrix and the accumulated mass bounded by the product of the step bounds.

### The three estimates

For (11) choose a nearest integer for the cosine majorant and then include every translate.
The shift \(x=-(\theta+l)\) cancels the linear term and leaves \(-a(1-p)(\theta+l)^2\).
In (11) and its proof \(A=a(1-p)>0\) denotes a scalar, distinct from the polynomial mask.
I rechecked the periodization directly.
Unfolding the coefficient at \(j\) gives the transform of \(e^{-At^2}\) at \(j\).
Integration by parts gives \(G'(w)=-2\pi^2 wG(w)/A\) and \(G(0)=\sqrt{\pi/A}\), so the coefficient is \(\sqrt{\pi/A}\,e^{-\pi^2j^2/A}\).
Gaussian decay gives uniform convergence on a cell and absolute convergence of the Fourier series.
This agrees with width \(\sqrt{\pi/A}\) and covolume one in C926 v5.
Positivity gives the maximum at zero.
After multiplication by \(\sqrt{1-p}\) the prefactor is \(\sqrt{\pi/a}\), so the maximum decreases with \(p\).

For \(p\ge1/16\) use the original sum at \(p=1/16\) and \(j^2\ge j\).
The degree-nine exponential sum at \(135/32\) exceeds \(67\), and \((15/16)(34/33)^2=1445/1452<(499/500)^2\).
Hence (12) gives mass below \(e^{-s_*}\).
For \(0<p\le1/16\) and \(1/6\le|\theta|\le1/2\), the first cosine is at most \(1/2\).
Here \(\pi<22/7\) gives \(\pi/A<704/945<0.87^2\), while \(\pi>3.1\) and the degree-seven exponential sum at \(961/450\) give \(e^{-\pi^2/A}<0.12\).
Bounding \(j^2\) by \(4+(j-2)\) from below for \(j\ge2\) gives \(16754547/17187500<1\) in (13) before the factor \(e^{-s_i}\).

In the remaining region \(|\theta|\le1/6\), the central interval of radius \(w=1/3\) stays within the centered half-period after the shift.
It contributes at most \(e^{-s_i}e^{-a(1-p)\theta^2}\).
On each signed outer interval with inner endpoint \(z_0=\pm jw\), the exponent divided by \(a\) has derivative \(2(|t|-jw/p)\le0\) in \(|t|\), since \(j+1\le 2j\) and \(p\le1/16\).
At that endpoint the exponent is \(-a j^2w^2(1-p)/p=-j^2 L(s_i)\).
The intervals cover both signs and all boundary points, and the sum of the global positive majorants works even at overlaps.
For \(L\ge15/2\), the logarithmic loss is at most \(2e^{-L}/(1-e^{-L})\le3e^{-L}\).
Since \(L'=-(4L^2+2L)\), the derivative of this last bound decreases as a function of \(L\) on this range.
Its maximum is \(720e^{-15/2}<1/2\), as the degree-eleven exponential sum at \(15/2\) exceeds \(1440\).
Also \(e^{2s_*}\le250/249<16/15\).
Thus the expression before clipping increases with slope at least \(1/2\) throughout the small-\(p\) range and tends to zero at zero.
For \(s_i>s_*\) in this range the cost is therefore at least \(F(s_*)\).
In the other two regions the costs \(s_*\) and \(s_i\), respectively, dominate \(f(s_i)\).
This proves (3), including both cutoffs.
Integer character orthogonality at zero offsets bounds every atom by the absolute integral, and the sum of squared atom masses is at most the maximum mass.
Permuting the independent bits preserves the law while the pivot list and individual costs may change.

### Actual powers and the exponent

In v66 \(k\) counts selected exponents.
In (4) it is their rank and \(n\) counts them.
Increasing exponent order makes the last monomial of each relation distinct and leading.
The vanishing remainder gives a real monic multiple \(P Q\), even for a sparse mask, with \(Q\) monic and possibly constant.
Orthogonality on the circle and the logarithmic mean inequality give
\[
  \left(1+\sum_{j<i}c_j^2\right)^{1/2}
      =\|P Q\|_2\ge M(P)M(Q)\ge e^\mu.
\]
Multiplicity is retained, circle logarithms are integrable and zero roots do not change the measure.
This is the residual inequality of C287 (13) applied directly, with no transfer of a full-interval determinant identity to a sparse mask.
It gives \(s_i\ge\mu\) and hence (4).
For \(\mu\le s_*\) integrating the slope bound from \(\mu\) to \(\min(s_i,s_*)\) gives exactly the extra term, also at \(\mu=0\).
The initial \(d\) powers form the power basis, so an interval starting at zero has rank \(\min(n,d)\).
For the full sequence \(X^d\bmod P\) reads all nonleading coefficients with sign reversed and has rank \(d/2\) on the reciprocal directions of C910 v16.
No coefficient recovery from a general restricted mask or from the scalar entropy is assumed.

For each fixed real \(r\ge1\) the supremum of \(a(1/2-\delta)^2/2\) over the displayed choices is \(r\pi^2/16\).
Thus the strict inequality on \(c\) permits one \(a,\delta\) for the entire iteration.
The pivot factor only decreases, and the original sum in (11) and the outer weights decrease with \(a\).
This preserves all three earlier estimates with \(|\cos|^r\) because \(a<r\pi^2/2\).
For small \(s=s_i>0\), \(p\le1/16\).
At \(|\theta|\ge1/6\) the cost is at least \(s\).
For \(\delta\le|\theta|\le1/6\), the central factor after removing \(e^{-s}\) is at most \(e^{-a\delta^2/2}<1\), so its fixed slack absorbs both tails uniformly.
For \(|\theta|\le\delta\), the new width \(w=1/2-\delta\) still gives the half-period bound.
Writing \(K=aw^2\), the new loss is bounded by \(3e^{-K/(e^{2s}-1)}\).
Its derivative tends to zero and \(sK/(e^{2s}-1)\to K/2>c\), which absorbs the factor three.
The resulting lower bound for the cost increases near zero.
Choose \(0<s_1<s_*\) so all these comparisons hold on \((0,s_1]\).
For \(\mu\le s\le s_1\) evaluating the increasing lower bound at \(\mu\) gives at least \(\mu-e^{-c/\mu}\).
Taking \(\mu_0\le\min(s_1,f(s_1),\beta)\) also covers every larger \(s\) and every pivot.
This proves (5) uniformly in the mask, degree, polynomial and offsets.
The mass and collision interpretations use zero offsets, with the squared modulus coming from the independent difference.

### Return probabilities and order of limits

Here \(v_i\) is a digit of the second word and \(s\) counts forced agreements.
Between zero times \(a_0<b_0\) the recurrence gives
\(\sum_{i=a_0}^{b_0-1}\delta_i\alpha^{i-a_0}=0\).
A distance at most \(d\) forces the zero polynomial by minimal degree.
Including \(N\) adds one zero to the \(Z\) counted times.
With \(l\) gaps and \(l+1\) runs there are \(s=Z-l\) within-run digit positions, and the gaps have total length \(N-s\).
Each gap length \(u>d\) is the distance between its endpoints.
The corresponding polynomial equality is a collision modulo the minimal polynomial on an initial interval of rank \(d\).
It has probability at most \(e^{-d\beta-(u-d)f(\mu)}\), while each digit inside a run must agree with probability \(1/2\).
After dropping the interior nonzero requirements, the constraints on disjoint digit intervals are independent, even when consecutive gaps share a zero endpoint.

With \(f=f(\mu)\), the cost for one list is at least
\[
 Nf+Z(\log2-f)+l\{d(\beta-f)-\log2+f\}.
\]
Indeed \(\beta>0.17\) follows from \(9/(2\pi)>63/44>e^{0.34}\), and \(\log2<0.7\).
With \(f\le1/500\) and \(d\ge12\) the coefficient of \(l\) exceeds \(d/10\).
Also \(\log2-f>0\), so \(Z\ge\lambda N\) gives the claimed cost.
The two ordered endpoint subsets determine a gap list and allow singleton runs.
The diagonal terms of the squared binomial sum give
\[
 \sum_l\binom{N+1}{l}^2 e^{-ld/10}
 \le (1+e^{-d/20})^{2(N+1)}\le e^{4Ne^{-d/20}} .
\]
This includes \(l=0\) and gives the lower bound on the negative log probability.

Agreement on \(m=\lceil\lambda N\rceil\) initial digits forces at least \(m\) counted zeros.
For \(t=N-m\ge1\) the remaining collision has probability at least \(1/|T_t|\) by Cauchy–Schwarz.
I checked C281 (1) directly for the nonzero algebraic integer here.
With half-open intervals of lengths \(1\) at real places and \(1/\sqrt2\) in both coordinates at complex places, two values in a cell differ by less than one in modulus at every place above infinity.
A nonzero difference would contradict the lower bound one for the absolute value of its integral norm.
At a conjugate of modulus \(\rho\), put \(B=t\max(1,\rho)^{t-1}\ge1\).
By centering each digit at \(1/2\) the radius is at most \(B/2\), so the centered real count is at most \(B+2\le4B\) and the complex count at most \((\sqrt2 B+2)^2\le(4B)^2\).
This gives \(|T_t|\le(4t)^d e^{(t-1)\mu}\) with complex places counted twice.
The empty tail costs zero, and ceiling rounding costs at most \(\log2\).
This proves the upper bound in (6), including \(N=1\) and \(\lambda=0,1\).
Identical words always give positive probability.

At fixed input the upper error tends to zero independently of \(\lambda\).
The limsup of the supremum in (7) is thus at most \(3e^{-L(\mu)}+4e^{-d/20}\).
Positive \(\mu\) excludes a root of unity, so Voutier's Corollary 2 gives \(\mu=d h(\alpha)>2/\log^3(3d)\).
Hence \(d>\exp((2/\mu)^{1/3})/3\), making the second error \(o(e^{-c/\mu})\) for every fixed \(c>0\).
Since \(\mu L(\mu)\to1/4\), the first error has the required order for \(0<c<1/4\).
This uses the length limit first and asserts no existence of inputs with \(\mu\to0^+\).

### Earlier evidence and source scope

The v59 and C910 v16 prefixes through lines 500 and 239 reproduce the respective R2000 and R1668 digests.
I used only the carry decomposition and observation convention, checking their applications here directly.
For v66 lines 1–472 I restored the earlier nonnegativity clause of line 171 in memory as identified in R2011.
The resulting 27,558 bytes have the SHA-256 recorded in R2008.
Its review at 2026-12-16T00:30 precedes the v66 decision at 00:36 and covers the mixture and replication calculations.
The current explicit Tonelli citation matches that check.
The replication argument absorbs a fixed initial loss there, whereas (3) charges pivots anew for each gap here.

C926 v5 lines 1–308 give SHA-256 `67FD4CEFA0D9338371ABCF748B56AC85C6600D816BF192BC793088C494A1169B`, agreeing with R1998 and differing from the input of R1584.
I used R1584 only at its earlier revision.
R1998 checks the width convention and centered maximum on the later text.
The direct Fourier calculation above checks the full shifted formula needed here.
For attribution, Nat26-U003 records DLMF 20.2.3 and 20.7.32 at \(a=A,\ x=-\theta\), giving exactly the same cosine series.

I found no unresolved source premise or attribution at the inspected scope.
I used the recorded edition and passage checks for the Gaussian and entropy conventions, the nonnegative product integral, the logarithmic mean and Voutier's height bound.
The height warning in Den09 and the repeated integration order in Tao11 Theorem 1.7.21 do not enter the proof.
I accepted the needed external statements at those scopes without a new inspection of the originals or an audit of their proofs.

For a fixed polynomial the pivot contribution per digit on one growing initial interval tends to zero.
The estimates do not establish a uniform positive lower bound on a limiting average of extra relation costs.
For an average \(D(P)\) on a specified class, the exact negation of a uniform positive lower bound is that for every \(\eta>0\) some admissible \(P\) has \(D(P)<\eta\).
A failure to prove the bound establishes no such negation, and small extra costs alone would still need an implication to arbitrarily small positive total logarithmic measures.
Neither alternative of G0001 is established.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered columns](../../claims/Yin_C_G0933_v70.md#statement) | All hypotheses, (1)–(3), both entropies, real offsets, degenerate rank and ordering. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v70.md#origin) | Opening claims, comparison with replication, basis blocks, prior zero runs and the Task scope. |
| [Finding](#finding) | [Polynomial residues](../../claims/Yin_C_G0933_v70.md#polynomials) | Monic domain, (4), extra cost, ordering and rank with zero and repeated roots. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v70.md#exponent) | Quantifiers in (5), power range, threshold, uniformity and probability applications. |
| [Finding](#finding) | [Zero times](../../claims/Yin_C_G0933_v70.md#zero) | Unit hypotheses, event, endpoints, (6) and iterated limit (7). |
| [Finding](#finding) | [Pivot reduction](../../claims/Yin_C_G0933_v70.md#proof) | Rank zero, right inverse, common period, cube weights, phases, (8) and initial density cost. |
| [Finding](#finding) | [Matrix update](../../claims/Yin_C_G0933_v70.md#matrix) | Prefix minimum, future pivots, (9)–(10), zero column, measurability and iteration. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0933_v70.md#comb) | Both sums, width, monotonicity, first harmonic, ranges and all constants in (11)–(13). |
| [Finding](#finding) | [Small phases](../../claims/Yin_C_G0933_v70.md#central) | Both signs, endpoints, (14), derivative, clipping, transition between bounds and entropy deductions. |
| [Finding](#finding) | [Monic relation](../../claims/Yin_C_G0933_v70.md#mask) | Real division, coefficient norm, geometric mean, singularities and extra term in (4). |
| [Finding](#finding) | [Fourier power](../../claims/Yin_C_G0933_v70.md#sharpen) | Fixed Gaussian parameter, all three phase ranges, exponent, threshold and collision identity. |
| [Finding](#finding) | [Counting returns](../../claims/Yin_C_G0933_v70.md#runs) | Chronology, rank and disjointness, endpoint sum, rounding, opposite bound and both limits. |
| [Finding](#finding) | [Scope and evidence](../../claims/Yin_C_G0933_v70.md#limits) | Provenance of the Gaussian steps, complete observation, vanishing pivot rate and open uniformity. |
| [Finding](#finding) | [C933 v66 masks](../../claims/Yin_C_G0933_v66.md#statement) | Earlier size convention, measure restriction and finite probability comparison only. |
| [Finding](#finding) | [C933 v66 Gaussian step](../../claims/Yin_C_G0933_v66.md#proof) | Normalization, ratio (8), original roles of the parameters, central shift and signed outer branches. |
| [Finding](#finding) | [C933 v66 mixtures](../../claims/Yin_C_G0933_v66.md#omissions) | Line 171 and nonnegative integration, without using the omitted-column update in v70. |
| [Finding](#finding) | [C933 v66 initial cost](../../claims/Yin_C_G0933_v66.md#iteration) | Fixed cutoff and remainder in (14) for the comparison with replication. |
| [Finding](#finding) | [C933 v66 replication](../../claims/Yin_C_G0933_v66.md#masks) | Fourier inversion, independent copies, disjoint repetitions and elimination of the initial loss. |
| [Finding](#finding) | [C933 v66 sources](../../claims/Yin_C_G0933_v66.md#inputs) | Gaussian density and entropy attribution, including Nay18 and Li26. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected proof, R2008 and the later explicit product-integral reference. |
| [Finding](#finding) | [C345 centered cosine](../../claims/Yin_C_G0345_v620.md#recurrence) | Line 78 only, independent of the hyperbolic setting. |
| [Finding](#finding) | [C926 v5 conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Scale, real span and dual for the integer lattice. |
| [Finding](#finding) | [C926 v5 Fourier series](../../claims/Yin_C_G0926_v5.md#duality) | Current shifted Gaussian identity, covolume, convergence and maximum at zero. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Adoption, clarifications and historical scope of R1584. |
| [Finding](#finding) | [C589 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Lines 192–202, Gaussian integral, differential equation and Fourier sign. |
| [Finding](#finding) | [C914 v26 periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Lines 157–163, unfolding a cell and identifying the Fourier series. |
| [Finding](#finding) | [C436 formula (13)](../../claims/Yin_C_G0436_v1.md#three-point-gaussian-maximum) | Full shifted theta identity for attribution only, excluding the truncation. |
| [Finding](#finding) | [C345 Gaussian sum](../../claims/Yin_C_G0345_v917.md#gaussian) | Cross-check of the scale and transform convention in (3) only. |
| [Finding](#finding) | [C287 domain](../../claims/Yin_C_G0287_v1.md#statement) | Original power interval and nonzero algebraic integer hypotheses. |
| [Finding](#finding) | [C287 argument](../../claims/Yin_C_G0287_v1.md#argument) | Location of the finite residual and basis-block calculations bound by R545. |
| [Finding](#finding) | [C287 residual](../../claims/Yin_C_G0287_v1.md#endpoint-gram-mahler-entropy) | Real monic multiplier and finite logarithmic mean in (13) only. |
| [Finding](#finding) | [C287 basis blocks](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Fourier collision identity and scope of the separate rank comparison. |
| [Finding](#finding) | [C287 decision](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Adopted finite proof and scope of R545. |
| [Finding](#finding) | [C214 monic multiplier](../../claims/Yin_C_G0214_v1.md#argument) | Lines 227–231, direction of the norm inequality only. |
| [Finding](#finding) | [C933 v59 setting](../../claims/Yin_C_G0933_v59.md#statement) | Earlier reciprocal domain only. |
| [Finding](#finding) | [C933 v59 carries](../../claims/Yin_C_G0933_v59.md#partitions) | Digit orientation, recurrence and return convention. |
| [Finding](#finding) | [C933 v59 zero runs](../../claims/Yin_C_G0933_v59.md#runs) | Short zero intervals, final zero, forced agreements and disjoint pieces only. |
| [Finding](#finding) | [C933 v59 decision](../../claims/Yin_C_G0933_v59.md#decision-norm-fibers-and-frequency-costs) | Selection and scope of R2000 for the earlier decomposition. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and all positive lengths. |
| [Finding](#finding) | [C281 evaluations](../../claims/Yin_C_G0281_v1.md#argument) | Number field and definition of the evaluation set. |
| [Finding](#finding) | [C281 support](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict cell separation, real and complex factors, total measure and (1). |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selected grid argument and self-review status of R535. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and perturbation domain for the rank comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, middle coefficient and all coordinates of a field value. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank limitation and selection of R1668 only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, normalized circle mean, Jensen formula, multiplicity and integrable zeros. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/readme.md#reading-map) | Section 1 on pp. 1–2 of arXiv:0905.0604v1. |
| [Finding](#finding) | [Den09 height warning](../literature/Den09/Yin_U001.md#height-normalization-finding) | Distinction between total measure and absolute height. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Equations (1)–(2), complex factors, total measure, multiplicativity and degree normalization. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15, pp. 200–201, nonnegative measurable sums and products on sigma-finite spaces. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary version and printed page correspondence. |
| [Finding](#finding) | [Voutier height conventions](../literature/Vou96/Yin_U001.md#vou96-u001) | Degree of the unit and conversion from height to total logarithmic measure. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound for nonzero nontorsion inputs of degree at least two, with total logarithmic measure. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript arXiv:1211.3110v1, normalization on p. 1 and corollary on p. 4. |
| [Finding](#finding) | [Li26 U001](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Page 1, orders two and infinity for finite laws in nats only. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identity of the version cited for the density in v66 and checked by R2008. |
| [Finding](#finding) | [Tao09 Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Section 3, Exercise 41, and sign convention for an even kernel. |
| [Finding](#finding) | [Nat26 U003](../literature/Nat26/Yin_U003.md#nat26-u003) | DLMF 20.2.3 and 20.7.32, exact shifted series for positive parameter and real shift. |
| [Finding](#finding) | [Nat26 edition](../literature/Nat26/Yin_U003.md#retained-original-check) | Recorded check of the formulas and notation in version 1.2.8. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities for Den09, Smy08, Tao09, Tao11, Vou96, Nay18, Li26, RS17 and Nat26. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Fixed v66 revision, independent arrangement, binding to the moving centers and replication. |
| [Finding](#finding) | [R2008 Gaussian calculation](Yin_R_G2008_v1.md#positive-gaussian-mixtures) | Density, shift signs, signed intervals, integrability and Tonelli at the earlier parameters. |
| [Finding](#finding) | [R2008 mask comparison](Yin_R_G2008_v1.md#masks-and-entropy) | Fixed initial losses and independent repetitions only. |
| [Finding](#finding) | [R2008 sources](Yin_R_G2008_v1.md#source-checks-and-comparison-limits) | Earlier checks on density, logarithms, entropy definitions and product integration. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent arrangement and v66 input bindings for the digest comparison only. |
| [Finding](#finding) | [R2011 wording](Yin_R_G2011_v1.md#dependency-evidence-and-source-qualifications) | Earlier line 171 for the in-memory comparison of v66 against R2008. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | Independent arrangement and actual bindings to the v5 Gaussian inputs. |
| [Finding](#finding) | [R1998 geometry](Yin_R_G1998_v1.md#geometry-and-the-two-contours) | Later direct check of scale, positive Fourier coefficients and centered maximum. |
| [Finding](#finding) | [R1998 digest limitation](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | Earlier and later v5 prefixes and the limit on historical reuse. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Independent v5 review at its own lines 1–308 and recorded digest only. |
| [Finding](#finding) | [R1584 Gaussian conventions](Yin_R_G1584_v1.md#gaussian-laws-and-inclusion) | Earlier transform, unfolding, width and convergence evidence. |
| [Finding](#finding) | [R2006](Yin_R_G2006_v1.md#finding) | Independent arrangement and direct binding to the periodization in C926 v5. |
| [Finding](#finding) | [R2006 normalization](Yin_R_G2006_v1.md#lifts-fourier-normalization-and-uniformity) | Independent comparison of the periodized Gaussian coefficients and scale. |
| [Finding](#finding) | [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Independent C589 transform and Gaussian normalization at the earlier scope. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Independent C914 v26 check of Gaussian unfolding and the one-dimensional transform. |
| [Finding](#finding) | [R653](Yin_R_G0653_v1.md#return-projection-isolated-whole) | Independent C436 check of the full theta series and Nat26 specialization only. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g288) | Independent C287 residual and basis-block checks in their original domains. |
| [Finding](#finding) | [R506](Yin_R_G0506_v1.md#current-structural-finding) | C214 self-review of the real monic residual inequality only. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | C281 self-review of strict cells and the support estimate. |
| [Finding](#finding) | [R2000](Yin_R_G2000_v1.md#finding) | Independent v59 finding at its fixed prefix and zero-run binding. |
| [Finding](#finding) | [R2000 run count](Yin_R_G2000_v1.md#positive-measure-and-strict-records) | Short gaps, number of matched positions and independence after discarding restrictions. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 finding and scope of its observation convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and scope of the unresolved objective. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both completion alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC research scope and observation requirement only. |
