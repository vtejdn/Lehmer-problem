---
author: Yin
---

# Independent review of the specialization gap for Hermitian Laurent determinants

<a id="finding"></a>
## Whole-proof finding on C934 v6

At 2026-12-15T18:22 UTC I found [the theorem](../../claims/Yin_C_G0934_v6.md#statement) and its full argument supported, with one source locator qualification below.
For each finite \(B\ge0\), the positive threshold (18) applies uniformly to every nonzero complete monomial specialization in (1), with unrestricted dimensions, exponents and integral relations.
I found no unresolved mathematical dependency.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or defenses.
Before inspection I verified SHA-256 `FFB48B8BA489E48C5D3692AF2ED34CE2FA3643BC1B78920CBC6419F7411A4C11` for the 30,323-byte working file, before any assessment append.
I read the assignment, rules, selected Task, joint contract and allocation, then the candidate with its own source notes, the mathematical inputs and the relevant source evidence.
I formed my first findings before reading previous project verdicts, decision histories and review bindings for the dependencies.
I then compared the applicable findings and checked the additional source locators below.
There was no local mathematics erratum file.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Spectral comparison, rows and deletion

The determinant of each nonempty principal block is monic in \(z\) with constant term one, even at a singular matrix value.
For a nonzero Laurent polynomial the exceptional base where a chosen extreme coefficient vanishes is null by induction.
Elsewhere the last circle has finitely many zeros and Jensen bounds its mean logarithm below by the logarithm of that coefficient's modulus.
Subtracting the lower bound from a uniform bound on the positive part controls the negative integral by induction and Tonelli.
The point torus starts the induction and gives nonnegativity for integral inputs.
For a real eigenvalue the two roots of the quadratic have moduli \(e^{\pm g(\lambda)}\), including the repeated roots at \(\lambda=\pm2\).
This gives (2) with multiplicity and with zero sum for the empty block.

Any subspace on which the compression of \(A(x)-uI\) is positive definite is also such a subspace for the ambient form.
For \(u>2\) this compares the upper tails rank by rank, and the same comparison for \(-A(x)\) controls the lower tails.
Thus \(b_M\le b_A\) pointwise even when the norm comes from a negative eigenvalue.
For a row with \(q>0\) nonzero polynomial entries the geometric mean of their squared moduli is bounded by the arithmetic mean.
The row norm is at most \(2e^{b_A}\), and each entry counted has nonnegative mean logarithm.
Integration gives \(q\le4e^{2B}\).
An identically zero row already satisfies the bound, and the zeros of the counted entries lie in a finite union of null sets.

Strict norm excess persists at a torsion point, also for the one-point base.
The shifts on the finite group have eigenvalues \(x^v\) on the characters \(x^y\).
Coincident shifts modulo \(N\) add their integer coefficients and preserve transpose symmetry.
The least principal witness in the resulting symmetric integer matrix meets the MS12 minimality condition.
Its at most ten pairs project to at most ten distinct original labels.
Compression to all translates of those labels contains the witness, so some Fourier block of that compression still has norm greater than two.
The new point can differ from the original point.
Continuity gives a positive integral in (2), and C934 v1 (3) with \(D=1\) gives the full \(c_0\) for this block in the independent variables.
No grid density enters that estimate.

Deleting all remaining polynomial neighbors makes the selected blocks mutually uncoupled in the original matrix.
Their union is a single principal compression, so the sum of their independent measures is at most \(B\), even when their positive sets differ.
This proves \(l\le\lfloor B/c_0\rfloor\) and (4) by counting at most \(10(1+\Delta_B)\) deleted labels per step.
The terminal \(C\) has norm at most two everywhere and \(m(F_C)=0\).
This includes no deletions when \(B<c_0\), and \(F_C=1\) if every label is deleted.

### A uniform height bound across singular fibres

The diagonal cofactor gives (6) away from finitely many circle points for each fixed \(x\).
The squared moduli of the coordinates of \(e_i\) in an orthonormal eigenbasis sum to one even at repeated eigenvalues.
For each reciprocal pair the two kernels minus one have numerator \(1-z^2\) over the quadratic denominator, including coincident nodes at either endpoint.
Their weighted sum with the constant term has total variation at most three.

On an allowed radius the exterior kernels contribute their constants and reflected interior kernels with reversed signs.
The constant has modulus at most three and each of the two measures has variation at most three.
For a positive piece of mass \(b\) the real part of each kernel is strictly positive on the closed disk.
The principal square root is analytic past that disk and its mean real part is \(\sqrt b\).
The sector bound gives the half-power mean at most \(\sqrt{2b}\).
Adding the constant and at most eight pieces gives the bound \((1+8\sqrt2)\sqrt3\), hence (8) by concavity of the logarithm.
Only the transform estimate in C147 v201 is used.

For each fixed fibre only finitely many radii are forbidden.
Fatou applies to the nonnegative integrands along a sequence tending to one, with convergence off finitely many poles.
The factor \(1-z^2\) has mean logarithm zero, so division costs at most \(\log 2\) in the positive logarithm.
Setting the integrands to zero on the denominator zero sets makes them Borel on the full product.
Tonelli now integrates the uniform bound without selecting eigenvectors or radii measurably in \(x\).
The \(k\) ratios telescope off a finite union of null sets.
Their positive logarithms bound that of \(F_C/F_A\), the orientation required by (5), giving (9) also for \(k=0\).

### Height specialization and exponent collisions

Jensen in \(W\) gives the pair height even at modulus ties, with common zeros confined to a null set.
For each fixed sufficiently large \(N\) the two projected polynomials are nonzero.
Lawton for this fixed pair permits both the error \(1/N\) and \(j(N)>N^{d+1}\).
In any fixed box of relations, a nonzero coefficient of \(j(N)\) eventually makes this term dominate the combined first \(d\) terms.
With last coefficient zero only finitely many nonzero polynomial tests in \(N\) remain.
Lawton for the single original \(U+WV\) therefore gives the asserted height limit after taking logarithms of positive limits.
This order works for \(d=1\) too.

The arclength height is eventually at most \(H+1\), so the constant in C147 v203 (1) gives (10) with \(2+H\).
Clearing a common Laurent power preserves the pair height and the quotient.
Integrality makes this a term count bound fixed before any particular short presentation is chosen.
Thus one can exclude all nonzero sums of at most \(2L\) support differences when choosing the projection, independently of the unknown exponents in (11).

There are no loops since the projection separates \(S\).
With the indicated orientation, (12) telescopes on a cycle.
Every tree path closed by one further edge has at most \(2L\) edges, including a parallel pair, so its label sum vanishes in the original lattice.
Tree potentials consequently satisfy every edge equation.
Within a component equality of two potentials forces equality of the original univariate exponents, impossible for distinct terms on the same side.
Across components only finitely many translations are forbidden and \(d\ge1\).
Thus the two lengths are preserved.
Every original group of equal product exponents stays together since its pairs are joined, and a union of several such groups still has coefficient sum zero.
This proves the exact identity without requiring injectivity on all product exponents.

### Resonant substitutions and the gap

A single separating \(w\) works for the four finite supports.
Multiplication by a common power of \(1+\xi\) clears negative powers without changing the order in \(\xi\).
The resulting distinct powers of \(1+\xi\) are independent over \(\mathbb Q(t)\) within each expansion, even for \(a=0\).
The first nonzero coefficient therefore exists in every case.
Integral binomial coefficients for negative powers introduce no new \(t\)-exponents.
Cancellations can reduce support and the coefficients can grow, so (13) controls the number of terms only.
The coefficient ring is a domain and the nonzero specialization of \(U\) has order zero.
Orders and initial coefficients of the products give both equalities in (14) even if \(V,P,Q\) all vanish at order zero.

Boyd's characterization applies to the integral \(V\) of multiplicative measure one after clearing a monomial.
For \(h\ne0\) the order of the \(h\)-th power of a primitive \(j\)-th root is \(j/\gcd(j,|h|)\).
The power map is unramified at every such root, and inversion costs only a Laurent unit.
For \(h=0\) the factors of order greater than one contribute nonzero integers.
A collapsed \(\Phi_1\) contributes \(w\cdot v\ne0\) at order one, since a zero pairing would annihilate the entire perturbed \(V\).
Repeated factors therefore give exactly (16), including the scalar \(c\), which need not be a unit.
No division by a zero specialization is used.

If \(0<\mu<\delta(B)\), Jensen in both orientations forces the extreme nonzero integer coefficients of \(G\) to have modulus one.
A signed monomial is then impossible and the normalized \(G_0\) has a root outside the unit circle.
For C147 v204 (2) the input is \((G_0,1)\), the corrections are \((1,D)\), and the sum of input measures remains \(\mu\).
The sign normalizing \(D(0)\), the nonzero scalar in (17) and independent monomial shifts of the two short polynomials are permitted.
Their common factors need no cancellation.
Equation (18) gives \(c_*\sqrt{\log(1/\mu)}>c_*+\log L_B\), contradicting (13).
A nonzero integer constant has measure zero or at least \(\log 2\), covering \(s=0\) as well.
For each fixed \(G\) in \(s\ge2\) variables the final projections eventually separate its support, and their relation minima tend to infinity.
The composite monomials have coefficient one.
The closed set in (1) contains the limit since its threshold depends only on \(B\).
No application of Lawton requires a uniform convergence rate.

### Dependency checks and limits of reliance

I matched the mathematical prefixes of C934 v1 and v2 to R1932 and R1933.
For the integral case of v1, (7) and the convex combination in (8) bound the scalar cost at \(s=17\) by \(34m(F)<\log(11/4)/12\) under the proposed strict cutoff.
If the cleared Chebyshev difference at \(p=11\) were nonzero, divisibility by 11 would force its logarithmic measure to be at least \(\log 11\), in contradiction to the strict upper estimate in v1.
The resulting identity forces zero scalar cost by powering.
Integrating (9) in v1 at \(s=17\) bounds the sum of squares of all integer coefficients in each column of \(C_{17}(A)\) by four, hence also their absolute sum.
The centered quintic for the degree-ten polynomial has signs \(-,+,-,+,-\) at \(-2,-3/2,-1,0,1\), and substitution of \(z+z^{-1}\) gives opposite signs at \(z=1.176,1.177\).
Thus the bound \(\operatorname{arcosh}(2)/17\) on the logarithmic radius is strictly below \((\log\lambda_0)/2\) by \(1.17^{17}>14>(2+\sqrt3)^2\).
The MS12 radius bound on the translation matrix gives the required contradiction.
No rational denominator argument or alternative moment constant is needed here.

Removing the added BR10 attribution line from the pre-assessment body of C147 v201 recovers the digest in R1477.
Its denominator attribution issue is outside the transform estimate.
The current mathematical prefixes of C147 v203 and v204 did not reproduce the working digests in R1480 and R1481.
I checked the current proofs at the scopes used here and compared the matching arguments and bindings, without assuming historical byte identity.
I also compared the relevant checks in R1938 and R1939 for the analytic and rounding steps and in R1838 and R1847 for the support argument.

In v203 the common analytic denominator has value \(e^h\) at zero and the two divided coefficient lists have combined squared norm at most two.
The first surviving integer coefficient gives separation \(e^{-h}\).
Each failed translate test adds disjoint mass greater than \(\epsilon\), so the box enlargement terminates with the stated bound on \(\log\#S\).
With \(q=e^{-h}/4\), the second and fourth digit moments give the two entropy estimates, including zero variance.
Outside \(T\) the cost is at most \(2C_2(M/q)^4\sqrt\epsilon\,\#S\le\#S\).
The remaining cost on at most \(3\#S/2\) indices leaves a strict deficit for the stated exponential choice of \(M\).
The rounded lists have finite joint support by square summability and finiteness of the input set.
A collision forces the exact nontrivial relation, with both polynomials nonzero and lengths at most \(2M\#S\), of the required double exponential size.

For v204 the maximal common substitution leaves a discrepancy for each selected prime, carried inside the disk because the inverse of a nontorsion root is an algebraic integer with a conjugate outside the disk.
Conjugation of the averaging operators by \(I-V_p/p\) removes the common powers at bounded total cost while retaining integral binomial corrections.
The measurable-set bound gives centered logarithmic norm \(O(N)\) for a presentation with at most \(N\) terms per side, independently of scalars.
In that proof's notation the assumed \(N\le Y^{(\log 2)/64}\) gives \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\).
The prime blocks therefore preserve the exponent partitions, and Meshulam applies to the first possible Taylor coefficient since the least prime divisor exceeds \(N\).
The union bound supplies the simultaneous rotations, including for common zeros.
On the maximal discrepant circle the first power survives the mixed difference.
For each proper divisor \(k\) a missing prime kills every higher powered contribution by invariance at the larger preimage radius.
Integral binomial expansion makes the first coprime logarithmic coefficient integral, so the Frobenius congruences and coprimality give modulus at least \(k\).
The unreduced rotated pair has equal degrees and total measure sum below \(\log 2\).
The first-coefficient estimate applies with common circle zeros and yields the row lower bound \(1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\), so the joint squared norm costs at most \(e^{2s/Y}\) times the squared input norm.
The \(2^s-1\) proper divisors force \(N\gg 2^{s/2}\), contradicting that assumed support size.
This checks (2) independently of the later logarithmic and sampling conclusions.

### Source completeness and scope

The citation in v6 line 460 needs a distinction.
Den09-U001 records the one-variable formula, but §1, pp. 1–2 of Deninger's preprint gives the convention and mentions Jensen without stating the boundary-root formula explicitly.
I checked that formula in Smy08, p. 322, (1)–(2) and the following display, and the boundary case in Hay59, p. 4, (1.2) after removing any power at zero.
This resolves the source input.
The normalized-height sentence flagged in Den09-U001 plays no role.

I checked Den09 Theorem 14 as Deninger's statement of Lawton for fixed Laurent polynomials including zeros, the MS12 statements and catalogue sizes, Boy81 §5 and both Tao11 statements in the editions below.
I used the recorded Tro22 passage checks in R1630 and R1934 since I could not open those PDF pages directly, and checked finite Hermitian diagonalization in Bin22.
The compression argument is given directly in v6.
I accept these external results at statement and applicability depth without re-auditing the source proofs or the matrix enumeration.

A shrinking positive sequence of complete specializations would force the independent measures to tend to infinity, since any bounded subsequence contradicts (1).
The exact identity retains all coefficients of \(G\) through \(GQ^\circ=V^\circ P^\circ\) with \(Q^\circ\ne0\).
The auxiliary projections therefore require no recovery from deficient linear observations of the original polynomial.
A signed monomial times a cyclotomic product times \(P_i^{h_i}\) has cost \(h_i m(P_i)\), whereas mere divisibility leaves the other factors uncontrolled.
The v2 example has specialized measure \(2\log 2\) and unbounded independent measure.
This excludes the proposed mechanism with bounded independent measure for a shrinking sequence and leaves both unrestricted Lehmer alternatives unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0934_v6.md#statement) | All quantifiers of (1), normalization, integral Hermitian symmetry, complete nonzero specializations and zero-dimensional tori. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0934_v6.md#proof) | Equation (2), logarithmic integrability, monicity and two-sided rank comparison. |
| [Finding](#finding) | [Row counts](../../claims/Yin_C_G0934_v6.md#rows) | Number of polynomial entries, zero rows, exceptional values and the floor in the bound. |
| [Finding](#finding) | [Witness](../../claims/Yin_C_G0934_v6.md#witness) | Finite translation matrix, minimal order, projection to original labels and the independent gap (3). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0934_v6.md#deletion) | Uncoupled principal blocks, summation, neighbor count, codimension (4) and terminal spectrum. |
| [Finding](#finding) | [Minor ratios](../../claims/Yin_C_G0934_v6.md#height) | Equations (5)–(9), cofactor weights, repeated nodes, reflection, radial limits, measurability and telescoping. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0934_v6.md#presentation) | Full dimension-free assertion (10) with integer lengths in the original lattice. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0934_v6.md#projection) | Two fixed-input limits, finite exclusions before (11), common monomial shift and constants. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0934_v6.md#collisions) | Equation (12), parallel edges, integral potentials, component translations, term counts and all cancellations. |
| [Finding](#finding) | [Resonance](../../claims/Yin_C_G0934_v6.md#resonance) | Equations (13)–(17), arbitrary signed exponents, simultaneous vanishing, cyclotomic multiplicities and nonunit scalars. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0934_v6.md#gap) | Equation (18), endpoint coefficients, nontorsion zero, corrected quotient, strict inequalities and every output dimension. |
| [Finding](#finding) | [Transfer limits](../../claims/Yin_C_G0934_v6.md#scope) | Bounded subsequences, full powers, arithmetic information, divisibility and the excluded matrix classes. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0934_v6.md#sources) | Roles and limits of project proofs, comparisons and external statements, including the Jensen locator. |
| [Finding](#finding) | [Base convention](../../claims/Yin_C_G0934_v1.md#statement) | Laurent involution, full Haar logarithm and point torus. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0934_v1.md#pencil) | Independent variable, clearing factor one and (3) with the first constant. |
| [Finding](#finding) | [Scalar bound](../../claims/Yin_C_G0934_v1.md#scalar) | Null sets and integrability, quadratic roots and (4)–(5) for integral entries. |
| [Finding](#finding) | [Power identity](../../claims/Yin_C_G0934_v1.md#identity) | Vanishing scalar cost from the power identity for denominator one. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0934_v1.md#columns) | Spectral integral (7), convex combinations and (9) at index 17 for integral matrices. |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0934_v1.md#radius) | Integer column sums, finite Fourier blocks and the MS12 contradiction. |
| [Finding](#finding) | [Pencil selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Inspected the selected proof and R1932 at the integral independent-variable scope. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0917_v197.md#example) | Polynomial g whose exterior root is used in the radius test. |
| [Finding](#finding) | [Lehmer number](../../claims/Yin_C_G0917_v197.md#records) | Centered degree-ten polynomial and signs furnishing the strict lower endpoint used in v1. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) with ordinary circle arclength normalized to mass one. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficients, energy two and first surviving integer coefficient. |
| [Finding](#finding) | [Digit bounds](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and second and fourth moments for the rounding step. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected height and analytic argument only. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v201.md#transform) | The radial logarithmic estimate after (4) for finite variation three, without integral Taylor coefficients. |
| [Finding](#finding) | [Transform selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selected analytic passage and its review only. |
| [Finding](#finding) | [Integer length](../../claims/Yin_C_G0147_v203.md#estimate) | Presentation part of (1) on normalized arclength for every nonzero integral pair. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass and shift count in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy estimates, mesh, finite output, exact collision and length. |
| [Finding](#finding) | [Length selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Current arclength qualification and scope of R1480. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0147_v204.md#separation) | Equation (2) for arbitrary complex presentations up to scalars and powers, with the full denominator correction. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Interior discrepancy and bounded removal of common powers with integral binomial corrections. |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Centered norm, prime losses and partitions on all nonempty unions. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0147_v204.md#rotations) | Character estimate on prime powers, mixed difference and maximal radius. |
| [Finding](#finding) | [Powered orders](../../claims/Yin_C_G0147_v204.md#powers) | Missing-prime cancellation, first power, integral coefficient and congruence. |
| [Finding](#finding) | [Frequency rows](../../claims/Yin_C_G0147_v204.md#rows) | Equal-degree pair, small total cost, disjoint inputs and contradiction proving (2). |
| [Finding](#finding) | [Support selection](../../claims/Yin_C_G0147_v204.md#decision-quantitative-separation) | Selected evidence through (2) only. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) for complex pairs, including common boundary roots. |
| [Finding](#finding) | [Mixed coefficients](../../claims/Yin_C_G0909_v4.md#mixed) | Congruence and rotation calculations only, with noncancellation supplied in v204. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0909_v4.md#operators) | Fourier projections and the divisor sum of operator bounds. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0934_v4.md#comparison) | Multivariable definition and the order of the two arguments. |
| [Finding](#finding) | [Height convergence](../../claims/Yin_C_G0934_v4.md#specialization) | Diagonal Lawton argument only, independently checked in v6. |
| [Finding](#finding) | [Height selection](../../claims/Yin_C_G0934_v4.md#decision-integrated-positive-expansion) | Earlier review of the specialization argument only. |
| [Finding](#finding) | [Shifted matrix](../../claims/Yin_C_G0934_v2.md#statement) | Conventions for the illustrative determinant only. |
| [Finding](#finding) | [Polynomial example](../../claims/Yin_C_G0934_v2.md#polynomial) | Equations (3)–(4) as a comparison of the two measures. |
| [Finding](#finding) | [Polynomial data](../../claims/Yin_C_G0934_v2.md#arithmetic) | Two-by-two identity, multiplicities and reciprocal recovery. |
| [Finding](#finding) | [Unbounded cost](../../claims/Yin_C_G0934_v2.md#loss) | Arc lower bound and constant positive specialization. |
| [Finding](#finding) | [Example selection](../../claims/Yin_C_G0934_v2.md#decision-separation-cost) | R1933 at the comparison scope. |
| [Finding](#finding) | [Observation limit](../../claims/Yin_C_G0910_v16.md#statement) | Fixed-degree reciprocal hypotheses for the comparison. |
| [Finding](#finding) | [Rank threshold](../../claims/Yin_C_G0910_v16.md#observations) | Rank below half the degree and the limitation on postprocessing. |
| [Finding](#finding) | [Constant matrices](../../claims/Yin_C_G0147_v127.md#deletion) | Comparison of vertex deletion with deletion of entire orbits. |
| [Finding](#finding) | [Earlier quotient](../../claims/Yin_C_G0147_v127.md#parent) | Comparison only with the constant-matrix Schur complement. |
| [Finding](#finding) | [Earlier lifting](../../claims/Yin_C_G0345_v338.md#lifting) | Comparison only with persistent equalities on a subsequence. |
| [Finding](#finding) | [Measure one](../../claims/Yin_C_G0917_v36.md#half-plane) | Earlier use of Boy81 after clearing Laurent powers only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar convention and recorded Laurent root formula. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | The degree-normalized height assertion is unused. |
| [Finding](#finding) | [Den09 §1](../../literature/pdf/Den09.pdf#page=1) | Preprint v1, pp. 1–2, normalization and actual extent of the Jensen reference. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Full coefficient, multiplicities and boundary zeros. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, pp. 322–323, (1)–(2) and the linear factor identity, distinct from (5). |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula and boundary convention. |
| [Finding](#finding) | [Hay59](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Printed p. 4, indentation at a circle zero and (1.2) with nonzero center value. |
| [Finding](#finding) | [BM05](../literature/BM05/Yin_U001.md#bm05-u001) | Total logarithm and normalized torus convention. |
| [Finding](#finding) | [Quadratic Jensen calculation](../literature/BM05/Yin_U001.md#source-quadratic-families) | Real reciprocal quadratic contribution in the spectral integral. |
| [Finding](#finding) | [Lawton source scope](../literature/Den09/Yin_U002.md#den09-u002) | Edition and recorded inspection of Theorem 14. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Sup norm of shortest relations and allowance of zeros. |
| [Finding](#finding) | [Den09 Theorem 14](../../literature/pdf/Den09.pdf#page=12) | Multiplicative convergence for each fixed Laurent polynomial along the stated integer vectors. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Preliminary edition, Theorem 1.7.15, pp. 200–201, nonnegative Borel parts on finite product spaces. |
| [Finding](#finding) | [Fatou](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Corollary 1.4.47, p. 110, nonnegative functions along fixed-fibre radial sequences. |
| [Finding](#finding) | [Tro22](../../literature/references.bib) | Caltech ACM 204, Winter 2022, [Notation, PDF p. 12](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) and [Project 2, Theorem 2.2, p. 218](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=231) via the two source checks below. |
| [Finding](#finding) | [Bin22](../../literature/pdf/Bin22.pdf#page=1) | 27 October 2022, §1, real eigenvalues and complete unitary diagonalization. |
| [Finding](#finding) | [Minimal order](../literature/MS12/Yin_U002.md#ms12-u002) | Theorem 1 and §6 for arbitrary symmetric integer matrices. |
| [Finding](#finding) | [MS12 classification](../../literature/pdf/MS12.pdf#page=2) | Preprint v1, Theorem 1 and the principal deletion convention on p. 6. |
| [Finding](#finding) | [Catalogue](../../literature/pdf/MS12.pdf#page=16) | Families on p. 16 and the final ten-vertex group on pp. 21–22. |
| [Finding](#finding) | [Matrix gap](../literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2 for the whole reciprocal polynomial in v1. |
| [Finding](#finding) | [Spectral radius](../literature/MS12/Yin_U001.md#spectral-radius) | Minimal principal block and the radius bound used by v1. |
| [Finding](#finding) | [MS12 radius statement](../../literature/pdf/MS12.pdf#page=3) | Corollary 2 and its following paragraph for the independent gap. |
| [Finding](#finding) | [Boy81](../../literature/pdf/Boy81--published.pdf#page=7) | Published §5, p. 459, integral measure-one factorization, up to sign and monomials. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one in v204. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-u001) | Version 1.0, scope of Section 3 only. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 for the nontorsion inverse conjugate in v204. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for normalized complex sums with imaginary frequencies in v204. |
| [Finding](#finding) | [Meshulam](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 below the least prime divisor, including nonsquarefree orders. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent checks of the integral pencil, its first gap and source statements. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent transform coverage and limits of the separate attribution issue. |
| [Finding](#finding) | [R1477 transform](Yin_R_G1477_v1.md#the-moment-function-and-its-range-of-application) | Reflection and positive-real-part estimate only. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Arclength qualification, analytic separation and quantitative length argument. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Support bound through (2), its complex presentation hypotheses and checked sources. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Current analytic denominator, digit moments and height convergence only. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Current translate, rounding and reflection checks and earlier digest differences only. |
| [Finding](#finding) | [R1838](Yin_R_G1838_v1.md#finding) | Current v204 argument through the contradiction to sparsity and historical digest qualification. |
| [Finding](#finding) | [R1847](Yin_R_G1847_v1.md#finding) | Corroboration of the current v204 support argument within the earlier application. |
| [Finding](#finding) | [R1933](Yin_R_G1933_v1.md#finding) | Independent checks of the two-by-two comparison and example only. |
| [Finding](#finding) | [R1630](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22 principal compression locator and ordering convention only. |
| [Finding](#finding) | [R1934](Yin_R_G1934_v1.md#source-and-review-scope) | Tro22 self-adjoint spectral resolution locator only. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#source-completeness-and-inspection-limits) | Boyd statement, implicit sign and separate Jensen references. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active task and original polynomial scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total measure and insufficiency of a restricted gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives, degree and coefficient scope, without a completion review. |
| [Finding](#finding) | [Route context](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC allocation for the independent-variable test and full arithmetic observation only. |
