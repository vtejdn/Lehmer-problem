---
author: Yin
---

# Full-grid resultant bounds and the equality claim in C147 v223

<a id="finding"></a>
## Independent finding on the complete candidate

At 2026-12-15T21:41 UTC I found **one blocking error** in the [equality assertion](../../claims/Yin_C_G0147_v223.md#sharp) at line 175.
I support the inequalities (2)–(4), sharpness as stated for (2), the higher-rank estimates, the Gaussian test and the conditional record conclusions.
The whole text as written cannot be accepted.

Take \(D=1,\ n=3,\ \lambda=1,\ P=z,\ Q=1\).
These coprime inputs satisfy all the hypotheses and give \(W=2,\ B=I_2/2,\ R_D=1,\ h=0\).
Both inequalities in (2) are equalities, whereas (3) reads \(0\ge-\tfrac12\log 2\).
In fact the two sides of (3) for the asserted example \(P=z^D,\ |c|=1,\ Q=c\) are \(0\) and \(-\tfrac12(n-2D)\log 2\).
They agree only at \(n=2D\).
The comparison \(H_2\ge h\) used in deriving (3) is strict because both polynomials are nonzero almost everywhere.
This loss matters for positive \(n-2D\).
No later argument needs that equality.

I reviewed for Yin as a separate Codex agent outside proof development and repair, with no collaborator dialogue or proposer defense.
I verified the working [v223 text](../../claims/Yin_C_G0147_v223.md#statement), lines 1–669 before any decision append, against SHA-256 `569209E9FC18CD994D88F3BE656BE8B727DCB54F7E3E461C3D51EC581AC1EE85` before reading it.
The assignment described v221 separately and the candidate itself identified earlier dependency findings.
A source search also exposed the index label for the local C262 self-review after I had checked its order argument.
I read the governing rules and Task scope, the candidate, mathematical inputs and source evidence, then formed my first findings before opening project reviews to compare their reasoning and bindings.
No prior verdict on v223 was provided.
I found no project erratum file or downstream use of the failed equality.
This is a mathematical review of that revision, without a Claim decision, Task completion judgment or proof-assistant verification.

### Grid and quotient

With the degree-\(D\) polynomial first, the output basis change contributes \(|a|^D\), while multiplication modulo \(P\) contributes the absolute product of the values of \(Q\), with multiplicities by continuity.
The ordinary resultant has \(|a|^e\) instead, giving the stated padding even for a constant second polynomial.
Coprimality forces each relation to have \(V=PT,\ U=-QT\) with \(\deg T<k\) for \(T\ne0\).
The resulting nullity \(k=n-2D\) gives full row rank.
The selector identity makes the ratio of the absolute values of complementary minors constant wherever the kernel minor is nonzero and gives simultaneous vanishing elsewhere.
For the high \(V\) coordinates both sides contain the same factor \(|a|^k\), leaving \(R_D\).
The squared-minor sum gives (5), also for \(k=0\).

Projection onto earlier shifts leaves a monic residual, so the probability-circle mean of its log modulus is nonnegative, including at boundary zeros.
This gives (6) by multiplication of squared distances.
On any rotation the normalized evaluation matrix is unitary.
The retained columns require no reduction modulo \(z^n-\lambda\), and \(W>0\) even at a zero of a single input.
Full row rank makes the discarded block a strict contraction.
Eliminating the identity blocks gives (7), with the factor \(\prod_\Omega W\) in the denominator.
Each paired principal block is \(I_2-B>0\), so positive semidefiniteness and unit trace of \(B\) force both eigenvalues into \((0,1)\).
The block determinant bound gives \((\det B)^D\le4^{-D}\), yielding the two constants in (2).

The constant-modulus example with \(|c|=1\) attains the universal term in (2).
For the pencil in lines 176–185 the \(D\) copies of the difference \(s^{-1}\) cancel the leading factor \(s^D\) in the resultant product.
The \(D\) small and \(n-D\) large evaluations give coefficient \(n-2D\) of \(\log s\) in either sum, against coefficient one in either integral by the leading coefficient and supremum bounds.
The quotient comparison allows zero numerator.
For (4) the root product on the chosen grid bounds the finite sum of the denominator logarithms by \(nm(P)+d\log2\).
Subtracting it from (2) gives the term \((D-d)\log2\) independently of (3).

### Averages and adaptive choices

The phase coefficient costs at most \(r\log2\) in log determinant.
The product-density change of variables in (10) needs no independence of the coordinates.
For each nonzero real projection, symmetry and log-concavity give the stated bound at \(1/b\) or zero tail beyond the support.
Integration of the small interval and density bounds gives \(\mathbb E\log|Y|\ge-\log b-2\) and \(b\mathbb E|Y|\le C_1\).
The Laplace comparison thus gives (9) with the stated \(C_0\), including rank one.
A nonzero real component controls the negative log part for a complex form.

The rational remainder columns retain rank \(r\) under complexification and evaluation at the distinct roots.
Irreducibility excludes a zero row, so the exceptional set for coprimality is a finite union of null subspaces.
The product of conjugates of an invertible minor is a nonzero rational algebraic integer by the common-denominator argument.
Each selected row visits each root equally often.
Dividing the averaged sum by \(r\) gives the factor \(1/d\) in (11) without requiring an integral resultant at a real parameter.
Every added multiple of \(P\) preserves the root values.

The selected coefficient minor has modulus at least one.
Its inverse produces distinct monic leading terms preserved by increasing-degree orthogonalization.
The conjugate determinant expansion supplies \(j!\) with all weights inside the integral.
After the sample terms cancel, an upper constant and the integrable lower bound \(\log|P|\) justify passage to zero regularization in (13) and (15).
No convergence of selected points is needed.
In (8) the volume coefficient is \(\tau+d/n=1-d/n\), and the factorial term gives the asserted growth with a fixed positive margin.
The strict half-body argument ensures an integer point without bounding its cost.

For (15) the density normalizer is \(2+2/(s-1)\) before scaling and \(\int\log p\ge0\) gives the required direction.
The thickened graph has fibers of length two and changing the scalar by at most one costs at most \(\log2\) in \(H_2\).
Exhaustion passes to the limit by nonnegativity before division by the increasing volumes, even for infinite mean.
At \(n=2d\) only (11) is needed in (4), avoiding a zero times infinity.
Continuous dependence on the scalar makes rational near-minimizers sufficient for both infima.

The compact projections in the definition of \(E\) and the countable choice with one unit of slack justify conditioning and measurable selection.
For positive probability \(e^{-L}\) the one-root lower tail is bounded conditionally by \(\min(1,4C_1e^{L-u})\).
Averaging the integrated losses over the roots and using (11) with \(V\ge1\) gives \(\mathbb E_E Z_-\le C_2+L\).
The varying coefficients in (4) therefore cost only one such loss after multiplication by \(2+\delta\).
The thickened conditional set contributes at worst \(-L/(r+1)\) inside (15).
Combining gives the displayed factor \(1+\delta/(s(r+1))\) on \(L\).
The chosen \(s\) loses a bounded amount in the leading logarithm and at most \(\delta\log(1+\log(r+1))+O_\delta(1)\) from the normalizer.
Thus \(L\ge(\delta/2)\log(r+1)-\delta\log(1+\log(r+1))-O_{M,B_0,\delta}(1)\), proving (15a) for positive probability.
The null case satisfies the volume bound directly.
A uniformly diverging size ratio permits each fixed margin eventually, giving every fixed power saving in real volume only.

### The lattice sum and Haar density

Since \(n>d\), the evaluations determine every coefficient, so bounded sublevels contain finitely many integer vectors.
The admissible set contains the constant one and excludes the only zero-cost vector.
Positive weights make (16) positive definite on the real coefficient space, including \(d=1,\ n=2\).
Periodizing the normalized Gaussian on the unit cube gives density relative to Haar probability.
The lattice \((2\pi V_T)^{-1/2}\mathbb Z^{p_0}\) has covolume equal to the prefactor of \(g_T\), and the dual exponent at scale one is \(-2\pi^2 q^{\mathsf T}V_Tq\).

The Gaussian integer separation survives splitting over \(\mathbb Q(i)\).
Additivity of the minimum valuation follows by reduction of primitive factors over the residue field.
Both monic factors have nonpositive minima summing to zero, and division by the monic gcd preserves integrality of \(R'\).
Complete cancellation leaves a nonzero Gaussian integer constant.
Otherwise the scaled determinant loses exactly \(D'\log u\) in its logarithm.
With \(m(P')\le M\) and \(H_2(P',R'/u)\ge-\log u\), (4) gives the stated bound on \((n-D')(-\log u)\), hence (18).

Ordered pairs inject into Gaussian polynomials and their images are separated in supremum norm on the actual rotation.
Ambient polydisk volumes bound \(N(k)^2\) even if the image lies in a proper subspace.
Taking square roots leaves exponent one on \(\sum k_\zeta\).
The rounded boxes then give geometric ratio \(e^{1-2\beta}<1\) in each coordinate of (19).
Nonnegativity permits integration of the dual series before subtraction.
Independence gives precisely \(\prod_\zeta(1+|Q_q(\zeta)/P(\zeta)|^2)^{-1}\), with finite sum by (19).
Monicity and the degree cutoff exclude exactly the line \(jP\), including zero.
The minimizing term and the split into \(\beta\) and \(1-\beta\) prove (17) and the equivalence with a uniform individual cost.

For (20) the eigenvalues of \(H^{-1/2}\overline H H^{-1/2}\) are positive with product one, giving \(\det\Re H\ge\det H\).
The Fourier minor weights sum to one with inclusion marginal \(p_0/n\).
The resulting geometric mean bound costs the negative moment of order \(p_0/(2n)\le1/2\) of each exponential variable.
Independence raises the bound \(3^{p_0/n}\) to the \(n\)-th power.
The sampled denominator estimate thus gives \(C_M=3\sqrt{2\pi}e^M\).
The pointwise maximum of \(g_T\) at zero permits adaptive selection.
For bounded \(n/d\) and \(d\to\infty\), the term \(-p_0\log n/2\) dominates every fixed linear exponent in \(n\).
This concerns direct spatial truncation alone.

### Record implications and sources

For an eligible integer numerator, irreducibility gives coprimality and the monic resultant has modulus at least one.
Equation (4) controls \(h\) with the positive margin in condition 1.
In v199 the first surviving integer coefficient gives separation, and the low-energy band makes the rounded entropy strictly smaller than the digit entropy with restoration error below separation.
The resulting short presentation can have common nontorsion factors.
The bounded character on each codimension-two component allows rank reduction preserving both specializations.
At termination the short residual, after removal of content and a monomial, is \(P\) times a cyclotomic product up to sign.
The signed binomial description uses all torsion multiplicities, so the logarithm of the modulus of the entire correcting divisor has uniformly bounded \(L^1(\nu)\) norm.
This gives condition 2, and DS17 applies to the bounded support of the multiple with unchanged positive total measure.

On unrotated grids the resultant of \(P\) with \(z^n-1\) is a nonzero integer.
The phase average for \(P+y\) gives the claimed upper bound for \(L_\Omega(P,1)\) by subtracting from a common upper bound before interchanging integrations.
The bound applies directly at the prescribed power of two even when \(\delta>2\).
In reverse, (17) at that order gives a bounded cost and the argument from condition 1 applies with margin two.

Bounded-degree coefficient finiteness and the least attaining degree give monic irreducible units along a hypothetical shrinking sequence.
Smyth's strict threshold gives reciprocity eventually.
A subsequence with \(-n^{-1}\log\mathcal D_\Omega(P)\) bounded above would then contradict the uniform gap on that subsequence.
The negation on all records requires, for each finite \(C\ge0\), some \(P\in\mathcal R\) with \(\mathcal D_\Omega(P)<e^{-Cn}\) at its prescribed order.
It supplies no convergence of the measures to zero and does not refute G0001.
The proof uses the full evaluations before taking moduli and claims no recovery of \(P\) from a cost or covariance.

I found no unresolved source premise at the uses below.
I checked the cited Mil22 passages, Syn26 column order, the indicated Nay18 and Fuk19 statements, BMZ07 Theorem 4.1 and the zero-shift identity in the proof of LLBS13 Proposition 2 directly.
I used the recorded source inspections for the other stated interfaces, including the normalization of the one-dimensional projection in Kla22.
The local rational relation argument supplies the order bound independently of the Man65 attribution in Eve99.
I accepted established source results at statement and applicability depth without a new full review of their proofs.
The earlier reviews cover only their own inputs.
In particular v221 supplies neither the general complex inequality nor the asserted equality in (3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full-grid bounds](../../claims/Yin_C_G0147_v223.md#statement) | All hypotheses and normalizations of (1)–(3), positivity, the two norms and possible individual grid zeros. |
| [Finding](#finding) | [Quotient costs](../../claims/Yin_C_G0147_v223.md#quotient) | Comparison including zero numerator and (4) for coprime inputs with nonvanishing denominator. |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0147_v223.md#proof) | Padded resultant, repeated roots, kernel, complementary minors and (5) including the empty determinant. |
| [Finding](#finding) | [Gram bounds](../../claims/Yin_C_G0147_v223.md#kernel) | Monic projections, unitary evaluation, (6)–(7), strict positivity and the two-column blocks in (2). |
| [Finding](#finding) | [Equality tests](../../claims/Yin_C_G0147_v223.md#sharp) | Valid equality test in (2) and limiting coefficient test, but false equality in (3) at line 175 for \(n>2D\). |
| [Finding](#finding) | [Real bodies](../../claims/Yin_C_G0147_v223.md#convex) | All ranks in (8), the fixed margin, the strict volume criterion and the distinction from a lattice count. |
| [Finding](#finding) | [Linear forms](../../claims/Yin_C_G0147_v223.md#linear) | Phase selection, (9)–(10), projection densities, logarithmic integrability and absolute constants. |
| [Finding](#finding) | [Resultant average](../../claims/Yin_C_G0147_v223.md#orbit) | Full column rank, the exceptional null set, conjugate minors, the rational norm and (11). |
| [Finding](#finding) | [Circle average](../../claims/Yin_C_G0147_v223.md#circle) | Integer pivot minor, weighted Gram determinant, (12), cancellation, regularization and (13). |
| [Finding](#finding) | [Measurable representatives](../../claims/Yin_C_G0147_v223.md#representatives) | Both costs, arbitrary scalar choices, (14)–(15), truncation and the endpoint \(n=2d\). |
| [Finding](#finding) | [Moving grids](../../claims/Yin_C_G0147_v223.md#variable) | Measurability, conditional loss, (15a), uniformity in the allowable choices and the growing-ratio limit. |
| [Finding](#finding) | [Individual lattice test](../../claims/Yin_C_G0147_v223.md#gaussian) | Minimum, covariance, Haar normalization, (16)–(17) and the uniform equivalence. |
| [Finding](#finding) | [Gaussian integers](../../claims/Yin_C_G0147_v223.md#packing) | Common factors, separation (18), ordered pairs on arbitrary rotations and convergence in (19). |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0147_v223.md#periodization) | Lattice scaling, expectation, subtraction of all multiples and both bounds in (17). |
| [Finding](#finding) | [Spatial truncation](../../claims/Yin_C_G0147_v223.md#spatial) | Real determinant, weights, negative moments, (20) for adaptive translates and the bounded-ratio limit. |
| [Finding](#finding) | [Record criterion](../../claims/Yin_C_G0147_v223.md#records) | All four conditions, both directions, the shrinking subsequence assertion and exact negation. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v223.md#origin) | Full coefficient input, attribution and the distinction between comparisons and proof dependencies. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Maximum norm for integral pairs and the degree-independent short presentation. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk majorants, square summability and the first nonzero coefficient. |
| [Finding](#finding) | [Rounded coefficients](../../claims/Yin_C_G0147_v199.md#entropy) | Moment bounds, entropy comparisons and order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform finite sumset size and the low-energy band. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Truncation error, entropy deficit and bounded lengths. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Bounded pair height with an eligible integer numerator implies bounded \(J(P)\) and a uniform gap. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Uniform length after removing common nontorsion factors for a primitive monic reduced member. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | Untwisted BMZ07 input on the geometric common-zero components. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0345_v236.md#descent) | The primitive quotient preserves the specialization and has finite branching. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Signed binomials for every multiplicity layer of the full torsion divisor. |
| [Finding](#finding) | [Rational relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Prime-power and square-free grouping with signs and repeated roots. |
| [Finding](#finding) | [Pencil average](../../claims/Yin_C_G0147_v202.md#grid) | Upper comparison method only, with the grid sign changed in v223. |
| [Finding](#finding) | [Evaluation determinant](../../claims/Yin_C_G0147_v205.md#evaluation) | Integer minor, weighted determinant integral and real phases as adapted to polynomials. |
| [Finding](#finding) | [Product densities](../../claims/Yin_C_G0147_v205.md#density) | The change of variables and cancellation underlying (10) and (15). |
| [Finding](#finding) | [Convex projections](../../claims/Yin_C_G0147_v205.md#convex) | Even log-concave marginals and the two tail estimates. |
| [Finding](#finding) | [Earlier volume bound](../../claims/Yin_C_G0147_v205.md#application) | Scope of the whole-body comparison only. |
| [Finding](#finding) | [Gaussian convention](../../claims/Yin_C_G0926_v5.md#gaussians) | Scale, Euclidean dual and exponent of the lattice sum. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization at unit scale and zero shift only. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral and Fourier convention in the proof of (6). |
| [Finding](#finding) | [Unfolding](../../claims/Yin_C_G0914_v26.md#uniform) | Fundamental cell calculation and convergence of the periodized Gaussian. |
| [Finding](#finding) | [Fourier minors](../../claims/Yin_C_G0917_v198.md#compression) | Identity (3) and row marginals for any isometry. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0917_v225.md#criterion) | Record definition and extraction from failure of the unrestricted gap only. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0901_v80.md#statement) | Least degree attaining the through-degree minimum. |
| [Finding](#finding) | [Observation scope](../../claims/Yin_C_G0910_v16.md#statement) | Domain of the rank obstruction, for comparison only. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on the reciprocal perturbation space, for comparison only. |
| [Finding](#finding) | [Subset bounds](../../claims/Yin_C_G0147_v221.md#statement) | Reciprocal integer case and both directions, for comparison only. |
| [Finding](#finding) | [Primitive orbit](../../claims/Yin_C_G0147_v221.md#primitive) | Separate height comparison only. |
| [Finding](#finding) | [Mean modulus setting](../../claims/Yin_C_G0147_v222.md#statement) | Mixed denominator and numerator width, for comparison only. |
| [Finding](#finding) | [Long grids](../../claims/Yin_C_G0147_v222.md#chosen) | Single-grid mean modulus comparison only. |
| [Finding](#finding) | [Two filters](../../claims/Yin_C_G0932_v1.md#experiment) | Haar input and independent Gaussian noises, for comparison only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Short presentations, common factors, complete torsion divisor and the irreducible criterion of v199. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Uniform specialization and the primitive monic conclusion of v154. |
| [Finding](#finding) | [R0562 v236](Yin_R_G0562_v236.md#finding) | Field of definition and scope of BMZ07 in the rank reduction. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Torsion cosets, rational blocks and multiplicities in v126. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the local relative-order proof in C262 v2. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Phase integration and the upper sampling argument for the grid in v202. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Weighted determinant, densities and the source checks for the earlier whole-body argument. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Gaussian normalization and Fourier expansion in C926 v5. |
| [Finding](#finding) | [R0786](Yin_R_G0786_v1.md#primitive-model-current-independent) | One-dimensional transform within the complete C589 argument. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Gaussian unfolding in the simultaneous cap estimate. |
| [Finding](#finding) | [R1907](Yin_R_G1907_v1.md#finding) | Weighted maximal minors and marginals in C917 v198. |
| [Finding](#finding) | [R1645](Yin_R_G1645_v1.md#source-completeness-and-prior-evidence) | Kni14 v3, (1), p. 1, transpose convention. |
| [Finding](#finding) | [R1745](Yin_R_G1745_v1.md#source-completeness-and-earlier-findings) | Kni14 v3, Theorem 7, p. 16, maximal-size coefficient. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Extraction of strict records and the exact Smyth threshold only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure, leading coefficient, integrability and the root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros after separating any power of the variable. |
| [Finding](#finding) | [Syn26](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) | Ascending monomial coordinates and ordering of the two sets of columns. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books pagination and the ten-page offset. |
| [Finding](#finding) | [Mil22, p. 72](../../literature/pdf/Mil22.pdf#page=82) | Proposition 4.35(a)–(b) for the ordinary resultant with actual degrees. |
| [Finding](#finding) | [Mil22, p. 47](../../literature/pdf/Mil22.pdf#page=57) | Theorem 3.17 for the fixed field of the finite splitting group. |
| [Finding](#finding) | [Mil22, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) | Proposition 4.5 on transitivity for separable irreducible polynomials. |
| [Finding](#finding) | [Mil22, pp. 7–8](../../literature/pdf/Mil22.pdf#page=17) | Propositions 1.13–1.14 over the integers and the scope of the Gaussian integer adaptation. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | The intended paper is arXiv:1704.05421v2. |
| [Finding](#finding) | [Nay18, p. 2](../../literature/pdf/Nay18--1704.05421v2.pdf#page=2) | Theorem 1.1 for disjoint principal blocks of the positive definite complement. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Spring 2019 notes and strict volume scope. |
| [Finding](#finding) | [Fuk19, pp. 10–11](../../literature/pdf/Fuk19.pdf#page=14) | Theorems 1.3.1–1.3.2 on the unit lattice. |
| [Finding](#finding) | [Kla22](../literature/Kla22/readme.md#edition) | Corollary 1, p. 1, probability normalization and projection onto a line. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Formula (1.7), preprint p. 2, for weighted functions and their conjugates. |
| [Finding](#finding) | [LLBS13 edition](../literature/LLBS13/readme.md#edition) | Version 3 and the zero-shift attribution. |
| [Finding](#finding) | [LLBS13, p. 5](../../literature/pdf/LLBS13--arxiv-v3.pdf#page=5) | Equation (11) and step (b) in the proof of Proposition 2 for scalar variance. |
| [Finding](#finding) | [BMZ07, pp. 20–21](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on a component of codimension at least two with trivial twists. |
| [Finding](#finding) | [Eve99, p. 3](../../literature/pdf/Eve99.pdf#page=3) | Secondary identification of Man65, Theorem 1, before Lemma 1. |
| [Finding](#finding) | [Eve99 normalization](../literature/Eve99/Yin_U001.md#eve99-u001) | The homogeneous equation and scope of the complex comparison only. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 at fixed support for the nonzero integral cyclotomic multiple. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses and strict reciprocal threshold. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities and editions of the cited works, including Kni14 and LLBS13. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active scope of the assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and the unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full domain, quantifiers and distinction from a sufficient condition. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of the complete arithmetic observation requirement. |
| [Finding](#finding) | [Single grid](../../strategies/Yin_S_G0004.md#periodic-lifts) | Chosen numerator on one complete grid as motivation only. |
