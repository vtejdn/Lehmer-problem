---
author: Yin
---

# Full-grid height, real volume and the individual Gaussian test in C147 v224

<a id="finding"></a>
## Independent assessment of the complete argument

At 2026-12-15T21:48 UTC I found the full [v224 statement and argument](../../claims/Yin_C_G0147_v224.md#statement) mathematically supported, including the revised [equality assertions](../../claims/Yin_C_G0147_v224.md#sharp).
The volume estimates concern real parameters under the stated size and measure bounds.
The individual test gives an equivalence but establishes neither a uniform witness on the record class nor a resolution of the unrestricted gap.

I reviewed for Yin as a separate Codex agent with no role in the proof or its replacement and no dialogue with the developers.
Before inspection I verified the working file against SHA-256 `0FBD28516325ECF00F3A0A5791956B7090502527EB26C5AF61F7E25DD1E25FFC`, lines 1–677 before any decision append.
I read the assignment, rules, Task scope, fixed text, mathematical inputs and source evidence.
The fixed text itself names earlier dependency reviews and describes the old equality objection in its provenance section, so the review was not blind to that description.
I formed my own findings on all parts before opening R1983, the erratum or the dependency reviews.
I then compared the two fixed texts and checked the older findings against their bindings.
The changes are confined to the example and the provenance paragraph.
The entry in `mathematics/erratum.md` concerns the claim of equality in (3) in v223.
The new argument resolves that objection, and no subsequent deduction uses the disputed equality.
The LLBS13 note points to the separate periodization calculation.
I found no further affected mathematical use or outstanding objection to the inputs below.
This review makes no adoption or Task completion decision and involved no proof assistant.

### The two norms and the determinant

Suppose first that \(\deg P=D\) and put \(a=\operatorname{lc}P,\ k=n-2D,\ l=n-D\).
With the first \(D\) monomials followed by the \(D\) shifts of \(P\), the change of basis has determinant of modulus \(|a|^D\).
The residual block is multiplication by \(Q\) modulo \(P\), whose eigenvalue product for simple roots extends continuously to repeated roots at fixed \(a\ne0\).
The ordinary resultant contributes \(|a|^e\) times that product in modulus, accounting for the padding also at \(e=0\).
Swapping the inputs preserves the absolute determinant and conjugates \(B\) by the exchange matrix.

In the rectangular map a relation forces \(P\mid V\) and then \((U,V)=(-QT,PT)\) with \(T\in\mathcal P_k\).
Thus the rank is \(2l-k=n\).
The selector identity equates absolute complementary minors up to a single nonzero factor, including simultaneous vanishing.
Selecting the last \(k\) coordinates of \(V\) gives \(|a|^k\) on the kernel side and \(|a|^k R_D\) on the other.
Summing squares gives (5), with the empty minor equal to one for \(n=2D\).
The distances of the kernel shifts from the spans of their predecessors are weighted norms of monic residuals.
The mean log moduli of these monic polynomials are nonnegative by the root formula, with powers of \(z\) harmless and circle zeros integrable.
This gives (6) for the squared distances.

The full evaluation matrix is unitary on every rotation by the geometric sum.
The retained shifts have degree below \(n\), and coprimality gives \(W>0\) even at a grid zero of either polynomial.
Row normalization divides the retained Gram determinant by \(\prod_\Omega W\).
The retained rank implies \(I-U_1U_1^*>0\), hence \(\|U_1\|<1\).
Block elimination gives (7) with positive definite complement.
Its paired principal blocks are \(I_2-B\).
The positive semidefinite \(B\) has trace one, so both eigenvalues lie strictly between zero and one and \(\det(I_2-B)=\det B\le1/4\).
The block determinant bound therefore gives
\[
  \prod_\Omega W\ \ge\ R_D^2 e^{2kH_2}(\det B)^{-D}.
\]
Taking half the logarithm proves (2).
Passing to the maximum costs at most \(n\log2/2\) in the sum.
Subtracting the denominator sum instead costs at most \(nm(P)+d\log2\), by the root product against \(z^n-\lambda\).
This gives (3) and (4) with their different constants.
The comparison of the quotient costs includes \(Q=0\), while (4) retains its coprimality and nonzero hypotheses.

For \(P=z^D,\ Q=c\ne0\) the off-diagonal average vanishes since \(0<D<n\).
Writing \(w=1+|c|^2\) gives \(\det B=|c|^2/w^2\) and \(R_D=|c|^D\).
The middle expression of (2) is exactly \((k/2+D)\log w\).
The last comparison is equality precisely at \(|c|=1\) in this family, proving sharpness of the universal term.
There (3) compares zero with \(-k\log2/2\), giving equality exactly at \(k=0\).
For every admissible pair the integrand of \(H_2-h\) is strictly positive almost everywhere, so (3) is strict whenever \(k>0\).
In the pencil test the difference \(s^{-1}\) gives resultant modulus \(s^D s^{-D}=1\).
At fixed grid both norms have order \(s^{-1}\) at the \(D\) selected points and order \(s\) elsewhere.
Each integral lies between \(\log s\) and \(\log s+O(1)\) by the leading coefficient and the circle supremum.
The sum thus grows as \(k\log s+O(1)\), excluding any larger coefficient even at \(k=0\) with bounded additive adjustment.

### From real volume to costs

Frequency \((1,\ldots,1)\) in the determinant of the real parts has coefficient \(2^{-r}\det Z\), so phases with the required real determinant exist.
The integral of the product density over the image of \(S\) is at most one.
The Jacobian and concavity of the logarithm give (10) without any assumption of independent coordinates.
A nonzero real projection of the uniform law has an even log-concave density, including the uniform interval case in rank one.
The central bound \(b\) gives a negative log loss at most \(\int_0^\infty 2e^{-u}\,du=2\) after scaling by \(b\).
The half-line mass gives \(f(1/b)\le b/2\) when interior, and the remaining tail is bounded almost everywhere by \(b\,2^{-by}\), also when the support ends earlier.
Splitting at \(1/b\) gives \(b\mathbb E|Y|\le C_1\).
Thus the Laplace density contributes \(1+\log(2\mathbb E|Y|)\le\mathbb E\log|Y|+3+\log(2C_1)\).
Including the phases gives exactly \(C_0\) in (9).
A nonzero real component bounds the negative logarithmic part of a complex form, and compactness controls the positive part.

Independence of the remainder columns persists over \(\mathbb C\), and evaluation at the distinct roots is invertible on remainders.
Irreducibility prevents a zero row.
Off finitely many null subspaces the numerator remains coprime even after adding any scalar multiple of \(P\).
The conjugate product of a nonzero minor is fixed by the splitting group and belongs to the ring generated by the roots.
Monic reduction bounds the denominators of the coordinates of every power in a fixed rational basis, so this rational product is an integer.
Transitivity counts each root \(r|G|/d\) times in the sum of (9) over \(G\).
Division by \(r|G|\) gives (11) since the monic resultant is the product over all roots.
This argument needs no integrality at an individual real parameter.

In (12) the inverse of the selected integral submatrix has determinant of modulus at most one and produces distinct monic leading terms.
Subtracting lower degrees preserves these terms, so the weighted Gram determinant is at least \(e^{-2j\int v\,d\nu}\).
The two determinant expansions give \(j!\) copies on integrating, and continuity on the compact product gives the chosen points.
For (13) and (15) the evaluation terms cancel before the limit, so no convergence of these points is required.
For positive regularization the weights are continuous by boundedness of the parameter sets.
A uniform upper constant for each bounded set and the integrable lower bound \(\log|P|\) justify passage to zero in both averages.
Equation (8) follows with volume coefficient \(\tau+d/n=1-d/n\) and loss at most \(C_0\).
The factorial bound gives the claimed growth with fixed margin.
Volume greater than \(2^r\) makes the half-body overlap modulo the integer lattice, giving a nonzero difference in the body and an eligible numerator by independence.
This occurrence gives no bound on its cost.

For \(s>1\) the scaled density in (15) has normalization \(Z_s=2+2/(s-1)\) before scaling.
The integrated weight equals \(s\mathbb E\int\log\max(p,|F_Y|)\,d\nu-(s-1)\int\log p\,d\nu\), and the last integral is nonnegative.
The additional direction \(P\) is independent.
The thickened graph over the truncated parameter set has fibers of length two, and changing the scalar by at most one increases the pair norm by a factor at most two.
The unnormalized integrals of the nonnegative \(H_2\) increase on exhaustion, while the volumes converge to the positive total volume.
This proves the bound for arbitrary measurable representatives, allowing infinite mean.
At \(n=2d\) equations (4) and (11) alone suffice, avoiding multiplication of infinity by zero.
For either cost, continuity permits choosing the first eligible rational in an enumeration to obtain a measurable near-minimizer.

The restrictions on the minimum grid modulus and on the scalar give compact feasible sets with compact projections for each fixed size.
Their countable union is measurable, and a countable dense choice of angle and scalar with one unit of slack suffices on it.
For each root the selected real component has unconditional mean absolute value at least half the complex mean modulus.
Given an event of probability \(e^{-L}>0\), the central density bound and \(e^{m_\alpha}\le\mathbb E|Q_X(\alpha)|\) bound the conditional probability of \(m_\alpha-U_\alpha>u\) by \(\min(1,4C_1 e^{L-u})\).
The integral of this upper bound over \(u\ge0\) is \(L+\log(4C_1)+1\).
Averaging over the roots and using \(V\ge1\) in (11) gives \(\mathbb E_E Z_-\le C_2+L\).
In (4) the coefficient of the nonnegative height is at least \(\delta/(2+\delta)\), and only the negative part of the log resultant needs the upper bound on \(d/n\).
Thickening on \(E\) uses only boundedness, measurability and positive volume, with \(\log(2|E|)\ge-L\).
Putting \(j=r+1\), the resulting coefficient of \(L\) is \(1+\delta/(sj)\).
For the indicated \(s\) one has \(\log j/(s+\delta/j)\ge\log j-1-\delta\).
Using \(A_j\ge(\log j-1)/2\) and \(2Z_s=4(2+\log j)\) gives \(L\ge(\delta/2)\log j-\delta\log(1+\log j)-O_{M,B_0,\delta}(1)\), yielding (15a) after exponentiation.
Zero probability is immediate, and the larger cost has a smaller feasible set.
A uniformly diverging size ratio permits a fixed margin larger than twice any prescribed power eventually.
This is a statement about real volume throughout.

### The individual test and spatial truncation

For \(n>d\) inversion on the full grid recovers all coefficients.
A cost sublevel bounds each evaluation, so it contains only finitely many integer vectors.
The choice \(Q=1\) is eligible, and zero cost forces the excluded zero polynomial.
The positive exponential weights make (16) positive definite on real vectors.
Integrating the periodized Gaussian over a unit cube unfolds to the integral of \(g_T\) over the whole space, giving mass one relative to Haar probability.

For (18) the Gaussian integers admit division with remainder of smaller norm by coordinate rounding.
At each prime the minimum coefficient valuations of the two monic factors are nonpositive and add to zero by reduction of the scaled primitive factors.
Monic division therefore preserves Gaussian integrality after cancellation.
The removed factor has nonnegative measure, so \(m(P')\le M\).
Complete cancellation leaves a nonzero Gaussian integer constant.
Otherwise the reduced quotient is unchanged on the grid, and its maximum \(u\) is positive.
Scaling by \(1/u\) changes the determinant by \(u^{-D'}\), with original modulus at least one.
Equation (4) now compares \(n\log2/2\) with \(-(n-D')\log u-nM\) since \(m(R')\ge0\).
The ratio \(n/(n-D')\le2\) gives the stated separation.

For each box, ordered pairs of integer vectors give distinct Gaussian integer polynomials.
Separation of differences makes their ambient polydisks of radius \(\eta_M/2\) disjoint inside the product of disks of radii \(2e^{k_\zeta}+\eta_M/2\).
The volume comparison counts \(N(k)^2\), leaving exponent one on \(\sum k_\zeta\) after taking the square root, without a conjugation symmetry assumption.
The rounding costs at most one per coordinate, including zero values.
The geometric ratio \(e^{1-2\beta}\) gives (19) with the displayed constant.

At scale one the inverse covolume cancels the Gaussian prefactor and the squared dual norm contributes \(2\pi q^{\mathsf T}V_Tq\) before multiplication by \(-\pi\).
The one-dimensional transform and unfolding use absolutely convergent Gaussian series for each positive definite parameter.
At zero shift every summand is nonnegative, so expectation passes through the sum without a uniform bound on the inverses of \(V_T\).
Independence gives \(\prod_{\zeta\in\Omega}(1+|Q_q(\zeta)/P(\zeta)|^2)^{-1}\), summable over \(q\) by (19) with \(\beta<1\).
The degree restriction and monicity remove exactly \(jP\), including zero.
The minimizer gives the lower bound in (17), and the factor with exponent \(1-\beta\) is bounded by its value at the minimum.
In particular \(\mathcal D_\Omega(P)\ge e^{-Cn}\) implies \(b_*\le(C+\log C_{M,\beta})/(1-\beta)\).
Together with \(\ell_\Omega\le L_\Omega\le\ell_\Omega+\log2/2\) this verifies both directions uniformly.

In (20), \(V_T=n\Re H/(2\pi^2)\) and the eigenvalues of \(H^{-1/2}\overline H H^{-1/2}\) are positive with product one.
The scalar arithmetic-geometric mean comparison gives \(\det\Re H\ge\det H\).
The squared minors of the Fourier isometry sum to one, with inclusion weights \(p_0/n\) by the single-row determinant variation.
Thus the inverse square root costs the moment of order \(-p_0/(2n)\) of each exponential variable.
Here \(p_0\le n\), including equality at \(d=1,n=2\).
Splitting at one and using concavity gives the joint moment bound \(3^{p_0}\).
The denominator sum contributes at most \(e^{p_0 M}2^{p_0/2}\), yielding the stated \(C_M\).
The bound \(g_T(a)\le g_T(0)\) permits adaptive choices.
For bounded \(n/d\) the term \(-p_0\log n/2\) dominates every fixed linear exponent in \(n\) as \(d\to\infty\).
This rules out obtaining a positive lower bound after subtraction using those retained spatial terms alone, since the subtracted line already contributes at least one.

### Irreducible families and strict records

In condition 1 the resultant is a nonzero integer and \(1-2d/n\ge\delta/(2+\delta)\).
Equation (4) bounds the maximum height uniformly.
Positive measure excludes torsion and zero roots by irreducibility.
I checked the v199 implication from this height to a short presentation.
The common analytic denominator bounds the sum of the two coefficient energies by two.
Division scales the first nonzero integer coefficient of a relation candidate by \(e^{-h(P,Q)}\ge e^{-H}\).
The second and fourth moment bounds give a logarithmic entropy cost on the main shifts and a linear energy cost on the remaining band.
Choosing the digit bound before the band energy gives a strict entropy deficit.
The finite sumset construction bounds the number of shifts independently of degree, and the lower cutoff makes the restored error less than half the separation.
A rounded collision therefore gives an exact relation with both differences nonzero.

The primitive reduced numerator is \(P\).
For a common nontorsion zero of specialized residuals, geometric coprimality in codimension one follows by taking the conjugates of any common hypersurface.
BMZ07 applies to the component through the point with trivial twists.
The bounded relation permits a primitive lattice quotient preserving both original specializations and decreasing dimension with finite branching.
At termination the remaining common nonzero roots are torsion, so the normalized short numerator is \(CP\) up to sign with \(C\) a product of cyclotomic polynomials.
The signed determinant expansions in v126 allow repeated root parts.
Grouping a minimal rational relation by prime powers excludes a square divisor of its relative order, and the square-free case requires all residue classes for each prime.
This bounds the ratio patterns, whose consistent power equations give translated root groups.
The Euler derivative layers terminate by the Vandermonde bound and inclusion–exclusion counts every multiplicity.
Consequently \(\log|C|\) has bounded \(L^1\) norm by rotation and power invariance.
This bounds \(J(P)\), and DS17 applies to \(CP\) of uniformly bounded support and unchanged positive total measure.

On unrotated grids the denominator sum is nonnegative by the integer resultant.
For \(P+y\) the upper sampling bound uses \(|\alpha^n-1|\), with a grid zero allowed in the extended logarithm.
Subtracting from a common upper bound justifies interchanging the phase and circle integrals, giving \(J(P)\) by the root formula.
Thus \(L_\Omega(P,1)\le J(P)+(1+d/n)\log2\), proving condition 3 and the estimate for condition 4 even if \(\delta>2\).
Condition 3 permits a choice in condition 1.
At the prescribed power of two, (17) gives condition 4 from bounded cost and recovers bounded cost from condition 4.
The implication to condition 2 there uses margin two.

Under failure of the unrestricted gap, the coefficient bound \(2\binom{r}{j}\) in degree \(r\) below \(\log2\) ensures attainment through each relevant degree.
First attainment and additivity exclude zero roots and factorization.
Sign normalization gives monicity and the constant coefficient has absolute value one.
Smyth's strict threshold gives reciprocity and constant coefficient one eventually.
On any such shrinking record sequence, a bounded-above subsequence of \(-\log\mathcal D_\Omega(P)/n\) would give a uniform positive measure gap there.
Thus the quantity tends to \(+\infty\).
A bound on one infinite subsequence of every shrinking sequence would suffice for the unrestricted gap, even if the bound depended on the sequence.
The exact negation on all records is that for each finite \(C\ge0\) some record has \(\mathcal D_\Omega(P)<e^{-Cn}\) at its prescribed order.
It provides no assertion that these measures tend to zero.
The arithmetic inputs include the full convolution coefficients, all conjugate evaluations for (11) and the actual grid values before taking moduli in (16).
The latter values determine \(P\) by interpolation.
No recovery from the scalar cost or from the covariance is used.

### Source scope

I found no unresolved source premise or missing attribution for the uses reviewed here.
I checked the Syn26 convention and the indicated passages of Mil22, Nay18, Fuk19, BMZ07 and LLBS13 directly and used the recorded inspections below for the other interfaces.
I accept the external inputs at statement and applicability depth without a new full audit of their proofs.
The Gaussian integer extension, the weighted determinant calculations and the mixture are checked in the project arguments.
The citation to LLBS13 identifies the zero-shift identity only.
Eve99 identifies Mann's result secondarily, and the local rational relation proof supplies the order bound.
The earlier review evidence applies only at the versions and scopes listed below.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full grid](../../claims/Yin_C_G0147_v224.md#statement) | Complex coprime inputs, (1)–(3), both height conventions, single-polynomial zeros, sharp constants and ranges. |
| [Finding](#finding) | [Quotient costs](../../claims/Yin_C_G0147_v224.md#quotient) | Both costs including the zero numerator and the degree correction in (4) under its stronger hypotheses. |
| [Finding](#finding) | [Convolution minors](../../claims/Yin_C_G0147_v224.md#proof) | Actual degrees, repeated roots, kernel dimension, complementary minors and (5) at all sizes. |
| [Finding](#finding) | [Shift norms](../../claims/Yin_C_G0147_v224.md#kernel) | Weighted projections, normalized evaluation, (6)–(7), positivity and determinant loss. |
| [Finding](#finding) | [Equality and growth](../../claims/Yin_C_G0147_v224.md#sharp) | Both comparisons in (2), endpoint and strict cases of (3), and the fixed-resultant pencil in both norms. |
| [Finding](#finding) | [Real bodies](../../claims/Yin_C_G0147_v224.md#convex) | All ranks and volumes in (8), the fixed-margin consequence and the integer existence statement. |
| [Finding](#finding) | [Projected forms](../../claims/Yin_C_G0147_v224.md#linear) | Phase coefficient, (9)–(10), densities, logarithmic integrability and constants. |
| [Finding](#finding) | [Galois averaging](../../claims/Yin_C_G0147_v224.md#orbit) | Independence, exceptional parameters, conjugate product, multiplicities of visits and (11). |
| [Finding](#finding) | [Circle averaging](../../claims/Yin_C_G0147_v224.md#circle) | Coefficient pivots, (12), cancellation, domination in (13) and combination in (8). |
| [Finding](#finding) | [Representative choice](../../claims/Yin_C_G0147_v224.md#representatives) | Scaled densities, (14)–(15), truncation, infinite expectation, endpoint and both infima. |
| [Finding](#finding) | [Variable grids](../../claims/Yin_C_G0147_v224.md#variable) | Feasible sets, measurable choices, conditional loss, (15a) and the uniform growing-ratio consequence. |
| [Finding](#finding) | [Individual test](../../claims/Yin_C_G0147_v224.md#gaussian) | Full lattice, positive minimum, (16), Haar density, (17) and the family quantifiers. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v224.md#packing) | Partial and total cancellation, (18), ordered pairs, volume exponent and convergence in (19). |
| [Finding](#finding) | [Fourier sum](../../claims/Yin_C_G0147_v224.md#periodization) | Lattice and dual scales, expectation, exact excluded line and the two estimates in (17). |
| [Finding](#finding) | [Spatial sum](../../claims/Yin_C_G0147_v224.md#spatial) | Real determinant, minor marginals, negative moments of exponential variables, adaptive (20) and its asymptotic limitation. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0147_v224.md#records) | Equivalence of the four conditions, power-of-two choice, shrinking subsequences, exact negation and limits. |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0147_v224.md#origin) | Replacement comparison, dependency roles, source uses and full arithmetic observation. |
| [Finding](#finding) | [Original candidate](../../claims/Yin_C_G0147_v223.md#statement) | Scope of the text comparison with the fixed predecessor only. |
| [Finding](#finding) | [Old example](../../claims/Yin_C_G0147_v223.md#sharp) | The failed equality and its absence from subsequent arguments. |
| [Finding](#finding) | [Earlier objection](Yin_R_G1983_v1.md#finding) | Independent finding on v223 consulted after the fresh examination, with no transfer of its verdict. |
| [Finding](#finding) | [Maximum height](../../claims/Yin_C_G0147_v199.md#height) | The integral convention and the short integer presentation at bounded height. |
| [Finding](#finding) | [Separation in v199](../../claims/Yin_C_G0147_v199.md#separation) | Circle singularities, common disk majorant, coefficient energy and separation at the first surviving degree. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Digit moments, entropy bounds and the order of the parameter choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bounded growth, finite support cutoffs and low-energy band. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy deficit, uniform restoration error and bounded coefficient lengths. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | From bounded pair height to bounded positive-log mean and positive total measure gap. |
| [Finding](#finding) | [Reduced numerator](../../claims/Yin_C_G0147_v154.md#descent) | Removal of common nontorsion factors with preservation of a short cyclotomic multiple. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 for untwisted powers on an algebraic component, with ALS15 as methodological comparison. |
| [Finding](#finding) | [Lattice quotient](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, primitive restriction, finite choices and preservation of specialization. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Nonzero bordered minors, minimal blocks, cosets and every multiplicity layer, including small supports. |
| [Finding](#finding) | [Rational relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Relative order for signed rational terms including coincident roots. |
| [Finding](#finding) | [Rational cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Normalized ratios and exact intersections of translated root groups. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Euler derivatives, Vandermonde cutoff and \(L^1\) control by inclusion–exclusion. |
| [Finding](#finding) | [Sampling a pencil](../../claims/Yin_C_G0147_v202.md#grid) | Upper comparison by phase integration only, with the grid sign checked separately in v224. |
| [Finding](#finding) | [Weighted evaluations](../../claims/Yin_C_G0147_v205.md#evaluation) | Integral pivot, Gram determinant, determinant integration and phase selection in the polynomial adaptation. |
| [Finding](#finding) | [Density method](../../claims/Yin_C_G0147_v205.md#density) | The product-density inequality and cancellation for a measurable set. |
| [Finding](#finding) | [Convex marginals](../../claims/Yin_C_G0147_v205.md#convex) | Log-concavity, central and tail bounds and the Laplace comparison. |
| [Finding](#finding) | [Sublevel context](../../claims/Yin_C_G0147_v205.md#application) | Whole-body height restriction as comparison only. |
| [Finding](#finding) | [Gaussian convention](../../claims/Yin_C_G0926_v5.md#gaussians) | Real dual lattice and normalization of the exponential. |
| [Finding](#finding) | [Periodization identity](../../claims/Yin_C_G0926_v5.md#duality) | Scale one and zero shift for the full-rank transformed lattice. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional transform, sign and scale in lines 192–202. |
| [Finding](#finding) | [Unfolding](../../claims/Yin_C_G0914_v26.md#uniform) | Integration over a cell, covolume and convergence for the Gaussian. |
| [Finding](#finding) | [Fourier weights](../../claims/Yin_C_G0917_v198.md#compression) | General isometry identity (3), squared maximal minors and single-row inclusion weights. |
| [Finding](#finding) | [Record extraction](../../claims/Yin_C_G0917_v225.md#criterion) | Definition of \(\mathcal R\) and passage from a vanishing infimum to shrinking records only. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0901_v80.md#statement) | Minimization through the degree with first attainment there. |
| [Finding](#finding) | [Record sequence](../../claims/Yin_C_G0901_v80.md#records) | Bounded-degree finiteness and strict decreases only. |
| [Finding](#finding) | [Observation boundary](../../claims/Yin_C_G0910_v16.md#statement) | Domain of the rank obstruction for comparison. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational rank on reciprocal perturbations, with no converse for a scalar cost. |
| [Finding](#finding) | [Grid subsets](../../claims/Yin_C_G0147_v221.md#statement) | Reciprocal integer setting and arbitrary nonempty subsets for comparison only. |
| [Finding](#finding) | [Primitive values](../../claims/Yin_C_G0147_v221.md#primitive) | Separate primitive-orbit comparison only. |
| [Finding](#finding) | [Mean modulus setting](../../claims/Yin_C_G0147_v222.md#statement) | Mixed spectrum and numerator width for comparison only. |
| [Finding](#finding) | [Mean modulus quantity](../../claims/Yin_C_G0147_v222.md#wide) | The average in (3) distinguished from either logarithmic cost. |
| [Finding](#finding) | [Long grids](../../claims/Yin_C_G0147_v222.md#chosen) | Scope of the single-grid obstruction for the mean modulus only. |
| [Finding](#finding) | [Comparison with two filters](../../claims/Yin_C_G0932_v1.md#experiment) | The two noisy images of independent Haar coordinates, without invoking a prediction estimate. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Coverage of v199 through the irreducible criterion, including the reduction and support gap. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Monic primitive qualification, finite branching and bounded residual length in v154. |
| [Finding](#finding) | [R0562 v236](Yin_R_G0562_v236.md#finding) | Field, dimension and exact relation in the descent. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Bounded torsion patterns and multiplicities for v126. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the relative-order proof in C262 v2 only. |
| [Finding](#finding) | [R0562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | Independent check of rational blocks, products of root groups and multiplicity layers. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | The upper sampling argument for the original sign of the v202 grid. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Weighted determinant, density arguments, projections and attribution checks in v205. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Duality in C926 v5, including its transform, convergence and normalization. |
| [Finding](#finding) | [R0786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Gaussian transform within the complete C589 proof only. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Periodization within the lattice estimate of C914 v26. |
| [Finding](#finding) | [R1907](Yin_R_G1907_v1.md#finding) | Conjugation and row marginals in the weighted determinant. |
| [Finding](#finding) | [R1645 source passage](Yin_R_G1645_v1.md#source-completeness-and-prior-evidence) | Kni14 v3, p. 1, (1), with ordinary transpose. |
| [Finding](#finding) | [R1745 source passage](Yin_R_G1745_v1.md#source-completeness-and-earlier-findings) | Kni14 v3, p. 16, Theorem 7 at maximal size. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Reduction to strict records in C917 v225 and Smyth's strict threshold. |
| [Finding](#finding) | [R0562 v1139](Yin_R_G0562_v1139.md#finding) | First attainment and existence of a descending sequence if the infimum is zero. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, integrability, total logarithm, leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary zeros after separating any power of the variable. |
| [Finding](#finding) | [Syn26](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) | Ascending monomial order and columns of the two sets of shifts. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books pagination for the four cited passages. |
| [Finding](#finding) | [Mil22 p. 72](../../literature/pdf/Mil22.pdf#page=82) | Proposition 4.35(a)–(b) for interchange and the ordinary resultant product. |
| [Finding](#finding) | [Mil22 p. 47](../../literature/pdf/Mil22.pdf#page=57) | Theorem 3.17 for the fixed field of the full Galois group. |
| [Finding](#finding) | [Mil22 pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) | Proposition 4.5 on transitivity for separable irreducible polynomials. |
| [Finding](#finding) | [Mil22 pp. 7–8](../../literature/pdf/Mil22.pdf#page=17) | Propositions 1.13–1.14 over the integers and the argument adapted to Gaussian primes. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identification of arXiv:1704.05421v2. |
| [Finding](#finding) | [Nay18 p. 2](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | Theorem 1.1 on disjoint principal blocks of the positive definite complement. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Identification of the Spring 2019 notes. |
| [Finding](#finding) | [Fuk19 pp. 10–11](../../literature/pdf/Fuk19.pdf#page=14) | Theorems 1.3.1–1.3.2 at strict volume on the unit lattice. |
| [Finding](#finding) | [Kla22](../literature/Kla22/readme.md#edition) | Corollary 1, p. 1, uniform convex probability projected onto a line and rescaled. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Formula (1.7), preprint p. 2, for weighted evaluations and their conjugates. |
| [Finding](#finding) | [LLBS13 edition](../literature/LLBS13/readme.md#edition) | Preprint v3 and scope of the reference back to v224. |
| [Finding](#finding) | [LLBS13 p. 5](../../literature/pdf/LLBS13--arxiv-v3.pdf#page=5) | Equation (11) and step (b) of Proposition 2 at scalar variance \(1/(2\pi)\) on the transformed lattice. |
| [Finding](#finding) | [BMZ07 p. 2](../../literature/pdf/BMZ07.pdf#page=2) | Convention for the field of algebraic numbers. |
| [Finding](#finding) | [BMZ07 pp. 20–21](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on irreducible components of codimension at least two with all twists one. |
| [Finding](#finding) | [Eve99 p. 3](../../literature/pdf/Eve99.pdf#page=3) | Secondary identification of Man65 Theorem 1 for rational minimal relations. |
| [Finding](#finding) | [Eve99 comparison](../literature/Eve99/Yin_U001.md#eve99-u001) | Normalization and scope of the complex count, unused as a bound in this proof. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the actual nonzero integral multiple at uniformly bounded support. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 for a nonzero algebraic integer other than one below the strict threshold. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identity and registration checks for the cited works, including Kni14 and LLBS13. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and both unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the distinction between sufficiency and completion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement of 15 December 2026. |
| [Finding](#finding) | [Single grid](../../strategies/Yin_S_G0004.md#periodic-lifts) | Choice of numerator and logarithmic cost as motivation only. |
