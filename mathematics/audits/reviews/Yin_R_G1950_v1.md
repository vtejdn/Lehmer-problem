---
author: Yin
---

# Independent review of rotating grids for mixed irreducible polynomials in C934 v14

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:58 UTC I found the full [statement of C934 v14](../../claims/Yin_C_G0934_v14.md#statement), its proof, both examples and the two-term application supported at their stated scopes.
For mixed inputs of bounded total logarithmic measure, uniform boundedness of \(\Lambda(P,N)\) is equivalent to uniform bounds on both \(a(P,N)\) and \(\int_{\mathbb T}\log^+|P|\).
The single numerator \(1\) then works throughout the family.
On inputs preserving degree under every positive power the infimal cost tends to infinity as \(N\to\infty\), even with varying degrees and arbitrary admissible integer Laurent numerators.

I reviewed for Sheng Yin as a separate Codex agent outside proof development and repair.
I received the fixed input, Task scope and requested checks without collaborator dialogue, development notes, author defenses or prior verdicts on the candidate.
Before inspection I verified the working file by SHA-256 `6704CA936AAB33755C118A604754BC0363555252833D521189D1AC00B2623DBB`.
I read the rules and Task boundaries, the candidate and the necessary mathematical arguments and source evidence.
I formed first findings before consulting prior project verdicts, then checked the allocation details, selected dependency decisions, relevant findings and bindings, and supplementary source passages.
I found no project erratum file or relevant pending objection in maintenance.
This finding covers the specified 19,172 bytes before any decision append.

### Normalization and the arithmetic input

Irreducibility in characteristic zero gives simplicity, and a torsion root would force zero logarithmic measure.
A circle root is shared with the reversal by conjugation.
Double reversal forces the proportionality constant to be a sign, and the negative sign would give a root at one.
Thus \(P(0)=1\) and the mixed convention in C917 applies.
Each pole gives at worst an integrable logarithmic singularity in (1).
Pullback by \(t\mapsto t^N\) preserves probability and gives (3).
On the group \(\mu_N\) of \(N\)-th roots of unity the power \(e(P)\) has kernel of size \(\gcd(N,e(P))\), so the average for \(1/P\) reduces to \(a(P,N)\) equally weighted terms.
Bounding by the sum of their individual logarithms and using \(\int\log^-|P|=\int\log^+|P|-m(P)\) proves \(2\Rightarrow3\).
The numerator \(1\) is admissible, proving \(3\Rightarrow1\).

For the converse an additive error of one in the infimum suffices.
Concavity bounds the integral of \(\log(1+|W/P|)\) from above by the grid cost, so (4) bounds the pair height uniformly.
Shifting only \(W\) into the polynomial ring preserves that height and coprimality since \(P(0)\ne0\) and \(P\) is monic irreducible.
I checked the separation, rounding and collision argument of C147 v199.
The first surviving integer coefficient gives separation \(e^{-H}\) at height bound \(H\).
The size bound on the shift set depends only on the threshold, and the low-energy band controls the entropy outside the enlarged support.
The rounded collision and restored tail together cost less than the separation, independently of all exponent positions.
This uses the full integral coefficients of both polynomials before compression.
At reciprocal degree \(2g\) the input includes all \(g\) free coefficients in the terminology of C910 v16.

The descent in C147 v154 gives the simultaneous residual pair required in (5).
Both original forms survive restriction, their gcd specializes nontrivially, and clearing the residuals by one common scalar preserves the ratio.
A common geometric hypersurface of the residuals would give a rational common divisor by taking conjugates.
At a nontorsion common zero after specialization, BMZ07 therefore applies on a component of codimension at least two with all twists one.
The character gives an exact relation by infinite order.
The primitive quotient preserves specialization, has smaller rank and offers finitely many choices per node.
The terminal integral pairs have bounded length even after collisions, and undoing the initial monomial shift costs no length.

At every nonzero nontorsion \(z\), the order of the quotient is \(\operatorname{ord}_z W-\operatorname{ord}_z P\).
Since the residuals have no common zero there, \(B\) in (5) has precisely the roots of \(P\) there, each once, and \(A\) is nonzero at all of them.
All remaining nonzero roots of that denominator are torsion, closed under inversion with multiplicity by conjugation.
This proves the reversal assertion even for Laurent support.
After a monomial shift and removal of scalar content, the denominator in (5) is \(CP\) up to sign, with \(C\) its full cyclotomic divisor.
I checked the criterion's use of the torsion divisor bound.
Minimal signed blocks give boundedly many power-ratio patterns, and the Euler derivatives detect multiplicity up to the Vandermonde bound of support size minus one.
Inclusion–exclusion on these layers gives boundedly many signed binomial logarithms, each with the same finite \(L^1\) norm.
Together with the length bound for \(CP\) this bounds \(\int\log^+|P|\).

### The two limits and the singular integral

Unbounded effective periods allow a sequence tending to infinity.
The bounded integer lengths fix term counts and coefficient lists on a subsequence, without bounding degrees, shifts or \(N_i\).
The two Boolean tests can be stabilized together for each of countably many characters.
Only the exact relation subgroup \(L\) needs to be saturated.
The least-coordinate argument splits off one generator at a time by integral basis changes and division with remainder.
It gives finite generation for both subgroups and diagonal coordinates for \(L'/L\) in the free quotient by \(L\).
Thus \(H\) is connected and \(K\subseteq H\) has finite component group of order \(a_0\).
Finite generating sets give both exact inclusions in (7) for the same tail.

For a character \(x^b\) the outer integral tests \(b\cdot u_i=0\), while the translated grid average is \(x^b\) times the indicator of \(N_i\mid b\cdot u_i\).
The last coordinate alone need not detect all the latter relations.
This distinction persists when the parametrizations have kernels.
For each finite Fourier sum the equalities in (8) are eventually exact, uniformly in the translate for the second average.
Product Fejér approximation in fixed dimension and the norm-one averaging bounds extend both conclusions to continuous functions.
The reversal character in (9) is fixed by the two endpoint coordinates, even as their exponents change.
The first limit applied to the squared discrepancy gives (9) everywhere by full support, and (7) excludes \(B\) vanishing identically on \(H\).

For fixed \(m\), the inner averages of \(f_m\) converge uniformly, also after \(\log(1+\cdot)\), which is 1-Lipschitz on the nonnegative axis.
Replacing that average even at the moving points \(\pi_i(t)\) therefore costs \(o(1)\).
The remaining function is fixed and continuous, so the first limit applies.
Comparison away from the finite exceptional sets gives the displayed liminf bound.
Monotone convergence first on \(K\) and then on \(H\) gives a finite integral of the outer logarithm, hence (10).
At a simultaneous zero the chosen limit is zero.
The argument requires neither convergence of the untruncated averages nor integrability of the unlogged quotient over \(H\).

### Regular points and all conjugates

For a smooth local unit square root \(q^2=\epsilon x^v\), equation (9) gives \(\overline{qB}=qB\).
If a derivative of \(qB\) in a free coordinate of \(K^\circ\) were nonzero at a regular point, continuity would give the stated box with opposite face signs, bounded slope and \(|A|\) bounded away from zero.
On each crossing segment \(f_\infty\) dominates a positive multiple of \(1/|s-s_0|\) near the zero \(s_0\) of the denominator.
For every base point of the interior, its connected coset contains such segments over a positive-measure set of the remaining free coordinates, with the point measure in dimension zero.
Tonelli and component mass \(1/a_0\) contradict (10) on an open set.
Thus every connected grid direction is tangent at every regular zero.

Along the local zero graph the transverse derivative stays positive and \(A\ne0\), so the tangency applies at every point of the graph.
The two mean-value differences give the derivative of the continuous graph as zero.
For an integral direction the resulting interval of zeros extends to the circle by Laurent polynomial uniqueness.
Every torsion point of the free torus lies on such a circle by taking a common denominator of its angles.
Density gives (11), including the immediate case of trivial \(K^\circ\).

For each sufficiently large \(i\) and each circle root \(\alpha\) of \(P_i\), the derivative of \(B(\pi_i(\alpha e^{\mathrm i t}))\) at zero is \(\mathrm i\alpha B_i'(\alpha)\ne0\).
Multiplication by the phase preserves nonvanishing there because \(B_i(\alpha)=0\).
Thus the point itself is regular on \(H\), with no lower bound on derivatives or assertion about a limiting root.
The kernel of the component map is \(\mu_{b_i}\) of index at most \(a_0\) in \(\mu_{N_i}\).
Equation (11) gives zeros at \(\alpha\mu_{b_i}\), all nontorsion, so the exact denominator description puts all of them in the root set of \(P_i\).

For any root \(\beta\), the identification of the two root fields extends to an automorphism of the splitting field of \(P_i(t)(t^{b_i}-1)\) over \(\mathbb Q\).
It permutes \(\mu_{b_i}\) as a set, giving the whole coset \(\beta\mu_{b_i}\) even off the circle.
No individual root of unity needs to be fixed.
Simplicity gives proportional polynomials after each rotation, and the nonzero constant term fixes the scalar.
Hence \(b_i\) divides every occupied exponent and \(a(P_i,N_i)\le N_i/b_i\le a_0\), a contradiction.
This subsequence argument proves uniform boundedness without a quantitative rate.
A nontrivial common exponent would collapse distinct conjugates under powering, so degree preservation gives \(e(P)=1\).
Any bounded subsequence of infima with \(N\to\infty\) would now contradict the equivalence.

### Examples and application

For \(P_0\) I checked the degree-ten row and used the reviewed irreducibility, mixed signature and record property only through degree ten.
If \(l<p\), taking the norm gives \(u^p=\alpha^l\) and \(\gcd(l,p)=1\), also for \(p=2\).
The resulting \(p\)-th root \(\eta\) in \(\mathbb Q(\alpha)\) is integral as a root of the monic \(P_0(t^p)\).
Since \(\eta^p=\alpha\), the fields coincide, and absolute height gives \(m(\eta)=m(P_0)/p>0\), contradicting that record.
Thus the degree is \(10p\), proving irreducibility.
Power substitution preserves the measure and circle roots, \(e(P_p)=p\), and every point above \(x\) gives the same denominator \(P_0(x)\).
The separate quadratic has roots \((3\pm\sqrt5)/2\) off the circle, so its reciprocal function is bounded despite effective period \(N\).

In the application the derivative at a new root has modulus \(N\) for the grid factor, and at an original root the numerator reduces to \(H(\alpha)\ne0\).
These two residue calculations exclude collisions and concern only the specified nonzero nodes.
Substitution of \(t^N\) for \(x\) on the grid leaves a single integral Laurent representative congruent to \(H\) modulo \(P\).
For fixed \(P\), growing gaps in a convergent subsequence of simultaneous neutral powers give the returns.
The contracting and expanding terms are uniformly \(O_\alpha(|\alpha|^h)\) and \(O_\alpha(|\alpha|^{-2h-1})\), respectively.
Rotation puts each neutral singularity at one before domination by \(\log(1+C/|1-x|)\).
The finite sum of individual logarithms bounds the joint logarithm, proving (12) along those returns.
For varying degree-preserving mixed inputs under the measure ceiling, (2) instead applies to the grid for every \(h\to\infty\).

This excludes bounded logarithmic mean cost over rotations in that regime, including for the specified corrections.
The argument gives no bound at a prescribed rotation such as \(x=1\) or for independent choices of numerator at each angle.
Neither unrestricted Lehmer alternative follows.
I made no Claim or Task decision and performed no proof-assistant verification.

### Source coverage

I found the necessary mathematical inputs resolved.
For attribution, Hun74 II.1.6 contains the finite-rank subgroup diagonalization proved locally, and Tao10 gives the product Fejér kernel used for qualitative approximation.
I checked Hun74 V.3.8 and the transitivity argument on p. 263 for the splitting-field step and Tao11 Theorem 1.4.49 for the domination in (12).
These locators supplement the source references in the fixed text.
The nonnegative argument uses Tao11 Theorem 1.7.15 directly and avoids the repeated order of integration in the preliminary Theorem 1.7.21(iii).
I checked BMZ07 and MRW08 at statement and applicability depth and reused the recorded source evidence below.
The rational block bound has a local proof, with attribution to Man65 checked through Eve99 only.
I did not re-audit the general external proofs, rerun J194 or reproduce the published catalogue search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v14.md#statement) | Mixed hypotheses, (1), all three uniform bounds, positive powers and the sequence assertion (2). |
| [Finding](#finding) | [Immediate implications](../../claims/Yin_C_G0934_v14.md#easy) | Pullback, multiplicities, both easy implications, pair height and exact short presentation (3)–(5). |
| [Finding](#finding) | [Limiting groups](../../claims/Yin_C_G0934_v14.md#limits) | Both relations, diagonalization, simultaneous containments, translated convergence and reversal (6)–(9). |
| [Finding](#finding) | [Integrability](../../claims/Yin_C_G0934_v14.md#integrability) | Regularized limits, almost-everywhere conclusion (10), transversal divergence and connected invariance (11). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0934_v14.md#rotations) | Moving regular points, finite index, every conjugate, exponent divisibility and divergence. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0934_v14.md#examples) | Every prime, degree and height, constant cost and the hyperbolic exception. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0934_v14.md#application) | Both sets of residues, Laurent substitution, (12), varying inputs and limits of the exclusion. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_G0934_v14.md#origin) | Arithmetic information, dependence versus comparison and the limit of the conclusion. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, §1, probability Haar measure, natural logarithms and integrable Laurent singularities. |
| [Finding](#finding) | [Mixed spectrum](../../claims/Yin_C_G0917_v225.md#statement) | Unit constant, positive total logarithm, simplicity and neutral roots only. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | The maximum integral and (2) for unrestricted nonzero integer polynomials. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic denominator, square sum and first nonzero integer coefficient. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Variance and fourth moment, two entropy bounds and order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality despite unbounded positions, threshold recursion and intermediate band. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails below separation and exact bounded lengths. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0147_v199.md#criterion) | From the coprime pair to the full cyclotomic multiple and the positive logarithm bound. |
| [Finding](#finding) | [Pair decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the pair estimate, criterion and R1473 at these scopes. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Simultaneous bounded integral residuals, unchanged quotient and absence of common nontorsion zeros. |
| [Finding](#finding) | [Descent decision](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Selection of the descent, its bounded-character input and R1408. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | Untwisted points on geometric components and the bound depending only on the component. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, primitive quotient, preservation of specialization and finite branching. |
| [Finding](#finding) | [Character decision](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Selection of the bounded character and restriction reviewed in R562 v236. |
| [Finding](#finding) | [BMZ07](../../literature/pdf/BMZ07.pdf#page=20) | Published Theorem 4.1, pp. 20–21 and field convention on p. 2, checked directly. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Nonzero bordered minors, coset patterns and signed binomial count with full multiplicities. |
| [Finding](#finding) | [Rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Prime-power and squarefree grouping for minimal relations with repetitions and signs. |
| [Finding](#finding) | [Rational cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Exact solution of simultaneous power equations in the rational case. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0345_v330.md#multiplicity) | Euler derivatives, Vandermonde bound and inclusion–exclusion for the logarithmic integral. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Identification of the rational statement through the homogeneous formulation in Eve99. |
| [Finding](#finding) | [Eve99](../../literature/pdf/Eve99.pdf#page=3) | Author manuscript before Lemma 1, reporting Man65 Theorem 1 for rational coefficients. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0934_v7.md#energy) | Unit mass and concentration of the finite product kernel for uniform approximation only. |
| [Finding](#finding) | [Tao10](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Author notes of 28 March 2010, proof of Proposition 9, product kernel and convolution only. |
| [Finding](#finding) | [Lattice attribution](../../literature/pdf/Hun74.pdf#page=99) | Hun74 II.1.6, pp. 73–74, subgroup basis for the two finite-rank free ambient lattices. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Tao11 Theorem 1.4.44, p. 107, increasing measurable functions on the inner and outer groups. |
| [Finding](#finding) | [Product integral](../literature/Tao11/Yin_U001.md#fubini) | Nonnegative Borel sections on finite products and the distinction between the two displayed theorems. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Tao11 Theorem 1.7.15, pp. 200–201, both orders on the product of free coordinates. |
| [Finding](#finding) | [Extension](../../literature/pdf/Hun74.pdf#page=286) | Hun74 V.3.8, pp. 260–261, one common splitting field over the two isomorphic root fields. |
| [Finding](#finding) | [Transitivity](../../literature/pdf/Hun74.pdf#page=289) | Hun74 proof of V.3.11, p. 263, passage between any two roots of the irreducible polynomial. |
| [Finding](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0901_v377.md#statement) | Identification of the degree-ten polynomial denoted by \(g\). |
| [Finding](#finding) | [Degree-ten record](../../claims/Yin_C_G0901_v377.md#records) | Irreducibility, mixed signature and minimality through degree ten at the stated catalogue scope. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the finite record input and R562 v1494 only. |
| [Finding](#finding) | [Record calculation](../../computations/programs/Yin_J_G0194/readme.md#records) | Reviewed coefficient checks and signature at degree ten, reused without new execution. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | Scope of the reported primitive list below 1.3, restricted to degrees through ten. |
| [Finding](#finding) | [Coefficient row](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Line 154 and surrounding rows through degree ten, identification by coefficients. |
| [Finding](#finding) | [Record reduction](../../claims/Yin_C_G0901_v163.md#rows) | Factorization and unit endpoints at a strict subplastic improvement only. |
| [Finding](#finding) | [Smyth bound](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Smy71, p. 169, reciprocity below the plastic number in the catalogue reduction. |
| [Finding](#finding) | [Published minimum](../literature/MRW08/Yin_U001.md#mrw08-u001) | Degree exclusion below the endpoint and coverage of the record row. |
| [Finding](#finding) | [MRW08](../../literature/pdf/MRW08--author.pdf#page=3) | November 2007 manuscript, pp. 2–3, polynomial, Theorem 1 and Table 1 at degree ten. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 v2, total measure, Jensen formula and division by field degree for absolute height. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0917_v225.md#construction) | The two weight formulas in (9) at the unrotated grid as the starting convention only. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0917_v225.md#returns) | Two-term numerator, \(4h+1\), simultaneous neutral returns and the two off-circle regimes for fixed input. |
| [Finding](#finding) | [Return selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Scope of the selected return calculation and R1940. |
| [Finding](#finding) | [Domination](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Tao11 Theorem 1.4.49, p. 111, almost-everywhere convergence with one integrable majorant after rotation. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of C147 v199 through the irreducible criterion. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent check of simultaneous descent and integral terminal lengths in C147 v154. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Geometric field convention in BMZ07 and restriction reviewed for C345 v236. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Full torsion divisor and multiplicities of C147 v126. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the local rational block proof in C262 v2, separately checked here. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | Rational block orders and exact torsion cosets in C345 v330. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Product approximation in C934 v7 and the preliminary Tao11 display qualification. |
| [Finding](#finding) | [R1779](Yin_R_G1779_v1.md#source-completeness-and-scope) | Source locators for the extension and conjugacy facts, checked anew in Hun74. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent record and J194 checks used for the degree-ten example only. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Factorization and reciprocity portion of the record reduction in C901 v163. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Mixed convention and fixed-input simultaneous returns in C917 v225. |
| [Finding](#finding) | [Moment question](../../claims/Yin_C_G0934_v7.md#moments) | Motivation for the integrated logarithmic cost only. |
| [Finding](#finding) | [Eventual relations](../../claims/Yin_C_G0147_v197.md#limit) | Comparison with eventual equality of exponent combinations only. |
| [Finding](#finding) | [Earlier circle comparison](../../claims/Yin_C_G0934_v4.md#one-variable) | Comparison with the fixed term lists and exact relation subgroup only. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0910_v16.md#statement) | Boundary of the rational observation test, used only for comparison. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the full reciprocal coefficient input before compression. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Reviewed scope of the deficient-rank comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both unrestricted alternatives, for scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full coefficient requirement and scope of the two-term test only. |
