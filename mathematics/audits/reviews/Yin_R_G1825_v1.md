---
author: Yin
---

# Independent review of the four ranks and the Salem comparison in C926 v30

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T08:06 UTC I found the [statement and proof](../../claims/Yin_C_G0926_v30.md#statement) mathematically supported at their stated scope.
The uniform estimate gives a separate splitting for each translate and sign.
The Salem family disproves the inference from the rank bound and integral congruences alone to small graph displacements.
The proposed exclusion for simultaneously short lifts and shrinking measure remains open here, as does G0001.

I reviewed for Yin as a separate agent outside proof development and repair, with no collaborator dialogue or proposer defense.
Before inspection I verified working-file SHA-256 `1AC6737E6911110D6420FAB90FE2FFF547452BF366EDCC61A2348666077D5405` for v30.
This finding covers lines 1–344 through the provenance section, before any decision append.
I read the assignment, rules, contracts and allocation, then the candidate and the mathematical inputs for its estimates and comparisons.
The candidate named earlier reviews and the source correction, and the cubic seed file displayed its own assessment when I located the calculation.
I formed my own findings before opening the earlier project reviews, then compared the selected decisions, review bindings and source evidence at the scopes below.
I found no project erratum file.
This review makes no assessment or completion decision.

### Lattice volumes in the two metrics

The constant coefficient gives an integral inverse to \(A\), so signed powers act on the full order and its full binary quotient.
The congruences imply both \(TC\equiv B\) and \(CT\equiv B\), making both half sums and differences integral even for repeated residue roots.
Odd determinant gives rational invertibility of each lift, with no bound on its inverse.
In the complexification, normality gives orthogonal eigenlines for the distinct conjugates of \(\alpha\).
Conjugate lines have equal rescalings and count twice per nonreal pair in the real determinant.
The signed log moduli sum to zero, so either sign of \(h\) gives \(\log\det R=|h|\mu\), including zero.
The source and target means shift by \(u\) and \(-u\), respectively.
Both new metrics keep the original \(A\) normal, and \(R^{-1}\), \(R^{-1}T\) and \(TR^{-1}\) contract.

I checked the slope estimate in v1 for \(A\) itself, even when \(A^h\) has smaller minimal polynomial degree.
Bounded exterior vectors and saturation give primitive minima, and orthogonal projection followed by saturation gives the submodular inequality for log covolume.
Minimizing after subtracting a slope times rank gives unique vertex planes between successive slopes.
Comparison with the sum and intersection at two increasing slopes nests those planes.
Subtracting the initial vertex ordinate gives semistability of each graded quotient.
The first slope bounds subgroup slopes below, and subtracting a primitive kernel ordinate bounds quotient slopes above by the last slope.

For the simultaneous bound, complements in the intersections of the flag with its inverse image give the two adapted rational bases.
Each positive permutation increase counts exactly the jumps crossed, with the crossing rank as multiplicity at each cut.
In exterior degree equal to the number of positive increases, only their full selection attains the maximum sum.
The triangular factors can only lower weights, and equality preserves each block.
Thus the maximal component has rank one with decomposable factors and survives the change to orthogonal lifts.
Its entries in integral lifts are minors, so after removing primitive tensor generators the scalar is a nonzero integer.
Saturation gives the primal wedge bound and duality with the quotient by the annihilator gives the dual bound.
The compressed norm is therefore at least the exponential of the sum of positive increases, while the full exterior norm is at most \(e^\mu\).
Irreducibility forces each proper cut to contribute, giving spread at most \(\mu\) in each metric, including the trivial single-segment case.

For an integral map of rank \(p>0\), the image is torsion-free and the kernel primitive.
The image slope is at least \(\lambda-u-\mu\) even without saturation, and the quotient slope at most \(\lambda+u+\mu\).
Under the source and target isometries the matrix is \(R^{-1}DR^{-1}\).
The restriction to the orthogonal complement of its kernel realizes the quotient and carries a quotient basis to an image basis.
The log of its positive singular product is thus at least \(-2p(\mu+u)\), as in (6), with empty product one at rank zero.

### Truncation and splitting

In (7) the signs cancel the cross terms separately on the left and right.
The two positive sums are bounded by \(e^{2\epsilon}I\) using only forward norms.
Normality and the unit identity give total positive logarithmic expansion \(m_i\) for either sign of \(i\).
Each discarded singular value exceeds \(2\), so \(k\log 2\le m_i\).
The chord bound on \([0,\log 2]\) includes equality at the cutoff and gives the stated \(d+3m_i/\log 2\) bound for the squared Hilbert–Schmidt norm.

Apply (6) to the integral product before truncating.
Doubling the log bound and adding \(p\) gives the coefficient \(1-4\mu-4u\) in (9).
For \(\ell=\min(k,p)\), the exterior norm bounds the first \(\ell\) log singular values in sum by \(2\epsilon\ell+m_i\), also for \(\ell=0\).
For \(p>k\), the right singular tail of \(Z_0\) beginning at \(j\) meets the perturbation kernel in dimension at least \(d-j+1-k\).
This space meets the leading \(j+k\) right singular directions of \(Z\) nontrivially, giving (10).
Thus \(1+2\log x\le x^2\) charges the remaining positive singular values to \(\|Z_0\|_{\rm HS}^2\).
For \(p\le k\) this tail is empty, including when \(k=d\).

Cyclicity puts the two positive sums on opposite sides of \(Q_i\) in the squared norm sum.
Trace positivity bounds their combined contribution by \(e^{4\epsilon}\|Q_i\|_{\rm HS}^2\) once for all four pairs.
Only the other costs repeat four times, giving \(4(1+4\epsilon)k+8m_i\).
The untruncated products sum to the invertible \(BA^iB\).
These facts give both inequalities of (1), even when the second gives no upper bound.
For \(\mu+u\le1/8\) the coefficient is at least \(1/2\).
Subtracting that coefficient times \(d\) from the upper estimate and using \(m_i\le8d\mu\) and \(e^{4\epsilon}-1=O(\epsilon)\) near zero gives (2) with an absolute constant, uniformly including \(i=0,\pm8d\).

The two kernels intersect trivially and the two images span \(K\), by the two decompositions of \(B\).
On \(A^iV_t\) the nullspace of \(X_s\) is the intersection with \(W_{-s}\).
Rank-nullity gives (11), whose first term is \(\dim(V_+\cap V_-)\) and whose other terms are codimensions of direct sums.
This proves (3) even for a zero image.
The error is measured against \(d\), with no common subspace asserted across \(i\) or lower bound for either individual intersection.

### The Salem family and the graph

For \(N=60n+2\) the cubic has no rational root, discriminant \(-23\), real root \(1<\theta<4/3\) and conjugate pair of modulus \(\theta^{-1/2}\).
On the unit circle \(X^N f\) strictly dominates \(tF\) for \(0<t<1\), so the perturbed numerator has \(N+2\) interior zeros counted with multiplicity.
Continuity at fixed monic degree leaves at most one exterior zero at \(t=1\).
The derivative \(7-N<0\) at one and positivity at \(\theta\) force a simple exterior root, and anti-reciprocity supplies the unique interior root.
Every monic rational factor has integral coefficients and constant term of modulus one.
The product of its root moduli is one, so the exterior root and its inverse lie in the same irreducible factor and every remaining factor is cyclotomic.
The next numerator is negative at the current exterior root.
The roots therefore increase, and the identity \(f(\beta)=\beta^{-N}F(\beta)\) with \(\beta\) uniformly above one gives the limit \(\theta\).

I checked the primitive substitutions in C345 v131 for odd order, order divisible by four and twice odd order.
For order \(2m\) with \(m\) odd, the exponent \(m+2\) is prime to \(2m\).
Exact integer coefficient expansion reproduced the three eliminants and reduction of \(X^j f-F\) gave the sole classes \(1,2,4,6\) for orders \(3,5,12,30\), respectively.
Only orders one and five survive at \(N\).
The geometric quotient in C345 v286 takes values \(1-12n\) and \(1+12n(3\pm\sqrt5)/2\) there, all nonzero.
Division by \(X^5-1\) thus leaves exactly the monic irreducible reciprocal degree-\(d\) factor.
For any \(j\ge1\) every root of \(X^j-\alpha^j\) has modulus \(\beta_n>1\), so the common minimal factor over \(\mathbb Q(\alpha^j)\) is linear by uniqueness and simplicity.
This gives degree preservation for every positive power.

The integral coordinate involution reduces to the identity.
For any \(h\), the factors \(T\Pi_s,\Pi_t T\) give the specified kernels and images, and the invertible outer powers drop out of each rank.
Each translated half interval lies in \([0,9d-1]\) and meets at most two consecutive half blocks, even at \(i=8d\).
In a piece of length \(\ell\) and block quotient \(0\le q\le8\), multiplication by \(G^q\) costs at most \(5q\) positions.
Equation (12) replaces it after translation by \(F^q\), of degree \(3q\), in the corresponding reduced half.
Neither evaluation vanishes, and injectivity below degree \(d\) gives dimension \(\max(0,\ell-5q)\) for the chosen space.
Within each translated half the reduced supports are disjoint since its length is less than \(d\).
At most four losses of at most \(40\) prove (4) by (11), with \(160/d\to0\).

At \(a=d/2<8d\), \(A^aH_+=H_-\) and \(A^a S-SA^a\) restricts to \(2A^a\) on \(H_+\).
Parametrizing the translated graph gives precisely this commutator's rank as the intersection deficit.
Also \(S-M_z\) is injective on a half where \(s-z\ne0\).
The graph deficit is at least \(d/2\), violating the fixed-plane hypothesis of v2 for every allowed threshold below \(d/8\).
The multiplier rank error is at least \(d/2\) for every \(z\), ruling out \(o(d)\).
This checks failure of the proposed inference, leaving the finite interval lemma intact.

### Scope of the comparison

The first 361 lines of v28 reproduce R1823's reviewed digest.
I checked the [selected decision](../../claims/Yin_C_G0926_v28.md#decision-two-normal-metrics) of 2026-12-15T07:58 UTC against those lines.
Its two-sided rescaling controls both \(T\) and \(T^{-1}\), changing each mean by magnitude \(2u\).
The one-sided entries also occur in its larger-modulus comparison.
Here they suffice at both ends because only \(T\) occurs, and (6) follows directly from v1.
No separation or density theorem of v28 is needed for (1).

In v28 the uniform window has \(H=\lfloor d/(10\mu)\rfloor\) and \(\mu,\epsilon\le1/100\).
Any sequence witnessing the negation in v30 eventually lies in this window since \(\mu,\epsilon,u\to0\) and \(|h|\) is integral.
The binary rows distinguish two-sided short automorphisms, opposite forward lifts, and the isometry of the reciprocal involution.
The \(48d\epsilon\) row for forward pairs uses that isometry, the normalized short vector and preservation of degree by all positive powers.
The single-lift bound \(24d\eta\) needs no such isometry, but producing the lift of the difference by \(BJCJ\) at cost \(2\epsilon\) uses it.
For arbitrary forward lifts the hypotheses give neither the isometry nor bounds on integral inverses.
Thus the proposed exclusion in v30 goes beyond the cases covered by that decision.

The companion column in the power basis records all integral coefficients below the leading one.
Odd degree would force the excluded root \(-1\), and the column has rank \(d/2\) on the reciprocal perturbations of C910 v16.
This concerns the original integral action, with no reconstruction claim for the four ranks or the binary reduction alone.

Here the example has \(\mu=\log\beta_n\to\log\theta>0\), and for nonzero \(h\) its norm \(\|B\|=\beta_n^{|h|}\ge\beta_1>1\).
For \(h=0\) the strict lower endpoint already fails.
For either class fixed in v30, negating the exclusion and taking \(\delta=\kappa=1/j\) gives actual pairs with \(0<\mu<1/j\), \(0\le\epsilon<1/j\), \(u<1/j\) and \(48d\epsilon<|h|\).
Conversely, for a sequence satisfying the strict lower endpoint, convergence of \(\mu,\epsilon,u\) to zero with \(\mu>0\) eventually puts the pairs inside every fixed prohibited window.
Such a sequence would realize the small-positive-measure alternative of the joint contract.
Failure of the rank argument alone supplies no such sequence and gives no uniform gap.

### Source completeness and limits

I found the necessary source identifications and applicability supported at the scopes used.
I reused the recorded primary passage checks without a fresh audit of the external proofs.
Gra84 §1 and the corrected reading of Lemma 1.15 concern the polygon and finite fibres, and Tay92, Theorem 5.2, identifies the common basis step after refining the rational flags.
The quantitative spread is proved in v1.
R1764 identifies Tro22, Proposition 2.36, for products at distinct indices and KT18 v2, Lemma 6.3, for the sum inequality at indices \(j,k+1\) when \(j+k\le d\).
Both steps are justified locally in v30, independently of any Hankel estimate.

I accept the recorded disk form of Rouché with multiplicities, integrality of monic factors, the primitive cyclotomic orbit and Kronecker for nonzero monic irreducible factors with all roots on the circle at the indicated statement and application scopes.
The finite polynomial calculations above check identities and residue classes only.
The earlier coverage concerns the specific interfaces below, including the corrected source attribution for v1.
No local precision estimate, squarefreeness, unrelated density result or later revision is certified by this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v30 statement](../../claims/Yin_C_G0926_v30.md#statement) | All hypotheses, signed powers, ranks, (1)–(5), uniformity, examples and limitations. |
| [Finding](#finding) | [v30 argument](../../claims/Yin_C_G0926_v30.md#argument) | Whole proof of (1)–(3) from the two metrics through the dimension identity. |
| [Finding](#finding) | [v30 metrics](../../claims/Yin_C_G0926_v30.md#metrics) | Normality, determinant, mean shifts, both volume bounds, positive singular product and rank zero in (6). |
| [Finding](#finding) | [v30 products](../../claims/Yin_C_G0926_v30.md#products) | Both sign sums, cutoff, exterior norms, index shift, trace, lower rank and uniform limit through (10). |
| [Finding](#finding) | [v30 splitting](../../claims/Yin_C_G0926_v30.md#splitting) | The two kernels and images, (11), nonnegative deficits and the separate subspaces in (3). |
| [Finding](#finding) | [v30 Salem family](../../claims/Yin_C_G0926_v30.md#salem) | Degree preservation, congruences, (12), all interval pieces, loss 160, graph and multiplier bounds. |
| [Finding](#finding) | [v30 scope](../../claims/Yin_C_G0926_v30.md#scope) | Finite interval comparison, integral observation, both classes, exact negation and Task boundary. |
| [Finding](#finding) | [v30 provenance](../../claims/Yin_C_G0926_v30.md#provenance) | Mathematical input roles and source identifications through line 344. |
| [Finding](#finding) | [v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | Normal expansion, real multiplicities, simultaneous estimate and irreducible spread (2). |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, slopes of subgroups and quotients, primal and dual wedge bounds. |
| [Finding](#finding) | [v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Rational flags, maximal weight, integral scalar, orthogonal lifts and simultaneous norm estimate. |
| [Finding](#finding) | [v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected slope proof and both findings at this interface. |
| [Finding](#finding) | [v27 statement](../../claims/Yin_C_G0926_v27.md#statement) | Companion, common normal metric, signed powers, full quotient, order and forward lift definition. |
| [Finding](#finding) | [v27 decision](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Selected setting and applicable review only. |
| [Finding](#finding) | [v28 statement](../../claims/Yin_C_G0926_v28.md#statement) | Uniform window, five rows and hypotheses distinguishing the binary cases. |
| [Finding](#finding) | [v28 metrics](../../claims/Yin_C_G0926_v28.md#metrics) | Two slope comparisons, primitive quotient, target image and two-sided rescaling in (5)–(6). |
| [Finding](#finding) | [v28 binary argument](../../claims/Yin_C_G0926_v28.md#binary) | Role of the inverse and both signed powers in the binary defects. |
| [Finding](#finding) | [v28 larger moduli](../../claims/Yin_C_G0926_v28.md#larger) | One-sided rescaling on the target and strict threshold for direct comparison. |
| [Finding](#finding) | [v28 pairs](../../claims/Yin_C_G0926_v28.md#pairs) | Automorphisms, opposite lifts and the isometry hypothesis for the binary pair estimates. |
| [Finding](#finding) | [v28 vectors](../../claims/Yin_C_G0926_v28.md#vectors) | Single-lift hypotheses and passage from (7) to the last row for pairs. |
| [Finding](#finding) | [v28 counting](../../claims/Yin_C_G0926_v28.md#count) | Interval and density conclusions for the listed sets only. |
| [Finding](#finding) | [v28 scope](../../claims/Yin_C_G0926_v28.md#scope) | Integral column and outstanding forward-only question in a general normal metric. |
| [Finding](#finding) | [v28 decision](../../claims/Yin_C_G0926_v28.md#decision-two-normal-metrics) | Actual selected argument, conditions and R1823 coverage before comparison with v30. |
| [Finding](#finding) | [v2 statement](../../claims/Yin_C_G0926_v2.md#statement) | Identification of its operator with multiplication by the original root. |
| [Finding](#finding) | [v2 interval](../../claims/Yin_C_G0926_v2.md#window) | Fixed plane, strict displacement threshold and half-open interval in (6). |
| [Finding](#finding) | [v2 graphs](../../claims/Yin_C_G0926_v2.md#graphs) | Diagonal action, rank identity (8) and approximation by multiplication in (9). |
| [Finding](#finding) | [v2 Salem example](../../claims/Yin_C_G0926_v2.md#salem) | Family locator and positive limiting measure only. |
| [Finding](#finding) | [v2 decision](../../claims/Yin_C_G0926_v2.md#decision-precision-cost) | Selected interval and graph arguments and family reference only. |
| [Finding](#finding) | [C345 v286 statement](../../claims/Yin_C_G0345_v286.md#statement) | Formula (1), degree, integral Salem minimum and monotone limit. |
| [Finding](#finding) | [C345 v286 argument](../../claims/Yin_C_G0345_v286.md#salem) | Delay, simple cyclotomic factors, division and irreducible reciprocal quotient. |
| [Finding](#finding) | [C345 v286 decision](../../claims/Yin_C_G0345_v286.md#decision-salem-local-zero-valuations-reviewed) | Selected family, earlier root and torsion inputs and their review. |
| [Finding](#finding) | [C345 v131 roots](../../claims/Yin_C_G0345_v131.md#minus) | Disk count, reciprocal pair, monic factors, strict increase and convergence. |
| [Finding](#finding) | [C345 v131 torsion](../../claims/Yin_C_G0345_v131.md#torsion) | Primitive substitutions, all three eliminants and the four residue classes for even delay. |
| [Finding](#finding) | [C345 v131 decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of both negative-completion inputs only. |
| [Finding](#finding) | [C222 cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Discriminant, conjugate moduli and real root bounds only. |
| [Finding](#finding) | [C222 argument](../../claims/Yin_C_G0222_v1.md#argument) | Location of the seed calculation under the original review binding. |
| [Finding](#finding) | [C222 decision](../../claims/Yin_C_G0222_v1.md#decision-complete-retained-proof-adoption) | Selected cubic calculation and self-review only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocity and even degree, without using the perturbation theorem. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and affine rank of the integral coefficient observation. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected setting and rank convention only. |
| [Finding](#finding) | [C917 v168 argument](../../claims/Yin_C_G0917_v168.md#count) | Comparison with its singular subspace intersection and KT18 attribution only. |
| [Finding](#finding) | [C917 v168 decision](../../claims/Yin_C_G0917_v168.md#decision-two-hankel-tails) | Status of the attribution added after the earlier dimension proof review. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Section 1, pp. 605–610, log covolume slope, lower polygon and orthogonal quotient. |
| [Finding](#finding) | [Gra84 finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 on p. 608, saturation and index of a subgroup. |
| [Finding](#finding) | [Gra84 edition](../literature/Gra84/readme.md#edition) | Journal scan and page correspondence for the correction. |
| [Finding](#finding) | [Tay92 edition](../literature/Tay92/readme.md#yins-source-edition) | April 2021 edition and page coordinates for the common basis attribution in R1491. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, p. 83, strict domination for polynomials and multiplicities. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1, pp. 2–3, integrality of monic rational factors of the numerator. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, primitive roots and cyclotomic minimal polynomials over the rationals. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and statement scope for Kronecker used by C345 v131. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322, total measure and nonzero irreducible measure-one factors. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Recorded Section 3 argument for Kronecker on monic inputs without zero roots. |
| [Finding](#finding) | [Smy08 house](../literature/Smy08/Yin_U001.md#smy08-house) | Recorded Dim19 statement for the scope of v28 (8) only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Edition and identity checks for the cited lattice, singular value, Salem and house references. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 filtration and simultaneous crossing checks and Tay92, Chapter 5, Theorem 5.2. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | The independent recheck supersedes the earlier caveat about injectivity in Gra84. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent v27 companion, norms, full quotient and integral observation checks. |
| [Finding](#finding) | [R1823](Yin_R_G1823_v1.md#finding) | Independent review of the matching v28 proof at the metric and binary comparison interfaces. |
| [Finding](#finding) | [R1492](Yin_R_G1492_v1.md#finding) | Independent interval and graph checks and the Salem input in v2. |
| [Finding](#finding) | [R562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | Independent check of the actual minimal polynomial, cofactor, degree and limit. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent root and even-delay torsion checks only. |
| [Finding](#finding) | [R510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic seed only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the reciprocal observation space. |
| [Finding](#finding) | [R1764](Yin_R_G1764_v1.md#finding) | Independent dimension argument for a rank perturbation in C917 v168 only. |
| [Finding](#finding) | [R1764 sources](Yin_R_G1764_v1.md#source-completeness-earlier-reviews-and-limits) | Recorded statement checks of Tro22, §2.5, Proposition 2.36, p. 18, and KT18 v2, §6.1, Lemma 6.3, p. 30. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective for comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization, full polynomial question and alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, unrestricted domain and exact completion alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 scope and full arithmetic observation requirement. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Context for short forward lifts only. |
