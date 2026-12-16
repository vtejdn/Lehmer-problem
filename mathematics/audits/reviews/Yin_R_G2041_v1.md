---
author: Yin
---

# Independent review of simultaneous integral rounding in C147 v227

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T03:55 UTC I found [C147 v227](../../claims/Yin_C_G0147_v227.md#statement) supported through (1)–(19) and the conditional transfer.
The two optimality statements concern separate terms of the specified expansion with fixed data.
The existence of a uniform bound or a uniform supply of cofactors remains open.

I reviewed the draft for Yin as a separate agent outside proof development, with no collaborator dialogue or role in a repair.
Before inspection I verified the working file's SHA-256 as `25C27E457922C8515E541C5896D54703A61203593DE0D6F126001E6BA83643DF`.
This finding covers that text before any decision append.
I read the assignment, rules and Task scope, then the draft and the necessary mathematical passages and source statements.
The draft itself cites R2033 for the descent.
I formed my first findings before opening earlier project reviews or consulting the dependency assessments.
I then compared the relevant decisions, findings and bindings below.
The mathematical text of v225 before its assessment history matches the digest recorded in R2033.
I found no project erratum file.

### The pair and the finite tests

Probability arclength gives the stated total logarithmic measure, including the leading coefficient.
For a nonzero root the linear factor has nonzero center value and Jensen's formula includes the integrable boundary case.
A zero root contributes zero.
The maximum in (2) is integrable and its integral is Lipschitz in the offsets.
The constant row offsets are feasible.
Each coordinate is bounded below on a sublevel by integrating its own affine term, hence bounded above by the fixed sum in its row.
This proves attainment even with conjugation constraints.

Splitting each logarithm at \(\rho_i\) gives (6) by summing only the positive remainders.
A disk of radius \(v\le1/2\) cuts out at most a semicircle, with chord at most \(2v\).
The probability is at most \(\arcsin(v)/\pi\le v/3\), including empty and tangent intersections.
Integrating at \(v=e^{-s}/d\) charges at most \(1/(3d)\) per root before multiplication by \(a_i\), giving \(L/3\) without disjointness.
Deleting the leading-coefficient contribution in (5) weakens the bound.
All row coefficients in (1) are nonnegative, so unused rows impose no restriction in the linear program.
The degree and slack terms bound its closed objective sublevels.
On fixed support rational approximation preserves the infimum, since the common shift in each row restores its sum and the finitely many root logarithms are in \(L^1\).
This also verifies the convex optimization assertion for (2) without requiring attainment over open supports.

### The lattice and the corrections

At \(h=n\) the real determinant is \(2^{-v}\sqrt\Delta/q^{n-1}\), since each conjugate pair contributes two real coordinates.
For \(h\ge n\) the relation \(z^{h-n}Q\) kills \(q\) times the new generator in \(\Lambda_{h+1}/\Lambda_h\).
Conversely any integral relation at degree \(h\) is divisible by the primitive \(Q\) integrally, by the reduction modulo primes in the draft.
Its leading coefficient is divisible by \(q\).
Thus the index is exactly \(q\) at every step, including \(q=1\), and (7) holds also in degree one.

For \(h'=\max(n,h-n+1)\) the covolume increases by at most \(q^{n-1}\).
The volume of the product body is
\[
 (6q)^{n-2v}(9\pi q^2)^v\prod_\gamma w_\gamma > 2^n\operatorname{covol}\Lambda_{h'} .
\]
The mean count for the half-body therefore exceeds one.
The lattice difference lies in the body by convexity and symmetry.
A nonzero evaluation has every component nonzero by irreducibility.
Its \(n\) multiples by the indicated powers of \(qz\) lie in \(\Lambda_h\) by the degree bound or stability of \(\Lambda_n\) under \(qz\).
Their Vandermonde determinant is nonzero.
A real basis inside the lattice suffices for arbitrary translates.
Each coordinate error costs at most \(n/2\) times the largest corresponding basis entry in modulus, and adding the first vector in the exact case fits (8).
This guarantees a nonzero error list for every target.

The orders at each pole are triangular in (9), with nonzero leading term, including exponent zero at the root zero.
The growth at infinity leaves precisely the polynomial of degree \(<e\), zero for \(e=0\).
Adding \((U/G)A\) preserves the strict degree bound and changes the quotient by \(A/G\).
It fixes all previously settled orders and changes the selected coefficients by (11), since \(G/(z-\gamma)^{r_i}\) evaluates to the derivative power times the other factors.
Conjugation preserves this calculation and the target.

The derivative product is \(\Delta_i q_i^{2-n_i}\) and each other factor gives \(R_{i\ell}q_i^{-n_\ell}\).
The combined exponent of \(q_i\) in the denominator product is \(2r_i-N\) before the exterior contribution.
Using the full lattice at \(N+e\) leaves \(1-e-2r_i\) in the quotient.
The exterior power gives \(\exp(\tau(r_i+e-1)b_i)\) in the denominator, hence the residual \(\exp(\tau b_i)\) in (12).
These checks retain the nonmonic and linear factors.

The successive maximal ratios never increase.
The last decrement of any other row took place at ratio at least the present \(s\), so its current count is at least \(sa_\ell-1\), also for an exhausted row.
An untouched row satisfies this directly.
Maximality supplies the upper bound even at ties.
With \(e\ge s\eta\) the loss is at most \(\log R_{i\ell}\) per other row in (13).
The product of the proposed widths is \((C_i')^{n_i}\prod_\gamma |D_\gamma|\exp(-sn_iS_i(a,\eta))\), sufficient by (12)–(13) for either \(\tau\).
Dividing the nonzero error list by the corresponding \(D_\gamma\) gives (14).
A full pole survives in every row, forcing a nonzero final numerator coprime to \(U\).
Only distinct roots enter the Vandermonde and derivative calculations, so coincident radii, circle roots and the factor \(z\) cause no loss.

### Height and optimality

Subtracting the rounded real polynomial times \(U\) preserves the pole terms and leaves a polynomial bounded by \(e/2\) on the circle.
There the numerator power in (9) has modulus one.
For each term its own \(s=r/a_i\le k\) gives the bound \(K\exp(kp_u)\), using the zero in the maximum also for negative exponents.
Summing \(N_0\) terms bounds \(\log^+|V/U|\) almost everywhere by \(kp_u+\log(1+e+KN_0)\).
Integration gives (3) since \(m(U)=kM\).
The degree cost is at most \(2L+\eta/d\).
With the list and parameters fixed, the logarithmic error divided by \(k\) tends to zero through the permitted multiples.
This proves (4) and the stated eventual bound at \(\eta=0\).
Neither a uniform onset nor a volume estimate for the set of all good numerators is required.

For every admissible coprime \(V\), the nonzero integral resultant gives \(\prod_\gamma |V(\gamma)|\ge q_i^{-\deg V}\ge q_i^{1-N_0-e}\).
At full order (11) thus leaves exactly the prefactor \(q_i\exp(\tau b_i)\ge1\) in (16).
The negative logarithms divided by \(k\) satisfy the upper row-sum constraints, so increasing them to equality can only lower the maximum of the highest terms.
This gives the lower side of (15).
The construction bounds the maximum directly, with error \(\log K/k\).
Multiplying the top coefficient bounds forces \(B\ge a_i\log d-S_i(a,\eta)\) for each row in the limit.
Conversely (14) with constant offsets gives \(d^r|c_{\gamma,r}|\le K\exp(kB_\tau)\) simultaneously.
Thus \(B_\tau\) is the least nonnegative exponent achievable with a common sublinear error over the terms.
Neither comparison lower-bounds the logarithm of the sum after cancellation.
Under the weaker condition \(F\nmid V\), cancelling a common primitive product preserves the full \(F^k\) and the allowance \(e\), subtracting its measure from the height and twice its degree from the degree sum.
One must use the surviving support and multiplicities for the comparison.

### Conductor and cofactor

The two orders have the same field and contain the respective inverse units.
The \(S\)-span of the indicated negative powers is \(O\), so the membership conditions on \(\alpha^{-r}y\) characterize the conductor.
Degree preservation selects one conjugate over each powered conjugate.
The geometric sum vanishes at the other lifts, and monic division by the simple-root polynomial \(D\) gives integral \(A\).
Differentiating \(PD=F(X^l)\) yields \(H(\alpha)/l=\alpha^{l-1}cA(\alpha)\).
Conversely Fourier averaging of \(DA\) on the fiber recovers the common value for every residue, including residue zero.
As \(\alpha^{l-1}\) is a unit the range is \(cO\).
This includes \(l=1\) and requires no hyperbolicity.

The power-basis determinant has absolute value \(I\), so the absolute discriminant ratio and \(|\mathrm N c|\) both equal \(I^2\).
The determinant on \(O\) gives index \(2^{sd}I^2\) there and division by \([O:S]=I\) gives \(2^{sd}I\) in \(S\).
Nonzero membership gives (18) by the norm, with no leading factor lost since \(F\) is monic.
It also excludes \(Q=F\).
The ceiling gives \(W\ge\delta_F\), and the cross-resultant contributes at least \(W\) and \(dW/n\) to the respective rows.
Thus (19) gives \(B_0\le C\), \(L\le1+C\) and \(M\le m(F)+C\), yielding the displayed \(T(F)\) bound.
The coefficient bound follows from the elementary symmetric sums with the leading coefficient included.
For \(s>0\), \(2^scO\subset 2^sS\), so uniqueness in the power basis of \(S\) forces divisibility of every remainder coefficient.
A primitive polynomial of degree \(<d\) cannot qualify.
The index alone supplies no cofactor satisfying the size conditions.

### Conditional transfer and sources

For \(d=2g\) the coefficients in degrees \(2g-1\) through \(g\) are the \(g\) independent reciprocal coordinates.
The construction uses full integral polynomials and actual conjugate evaluations.
There is no inference of injectivity for the optimized value or of conductor membership from the power congruence.

I checked the tower inequality for the constructed triple with \(D=(\deg U+\deg V)/(kd)\) and \(H=h(U,V)/k\) as in v225.
Degree preservation gives distinct minimal polynomials of positive measures \(2^i m(P)\).
The coefficient contraction for full lists gives the adjacent modulus \(2^{i+1}\) and telescoping preserves it to every later level.
Norms supply all \(d\) factors of the modulus.
The signed order differences after cancellation in v225 give the two multiplicity sums at least \(k\) and \(k(j+1-D)_+\).
All omitted resultants are nonzero integers.
The coprime row estimate applies even for a constant second row, by the positive boundary factor, truncated Sylvester determinant and vanishing logarithmic error.
The quotient rows have total degree at most \(3kdD\) and height at most \(2kH\).
This gives \(D(6H+\log 2)\ge(j+1)\log 2\), including \(j=0\).
Substituting the upper costs before taking the fixed-data limit proves the product bound.
Under the common upper bound \(A\) in (4), the arithmetic-geometric mean bound in v225 gives \(j+1\le(A+c_2)^2/(4c_2)\) with \(c_2=\log(2)/6\).
A uniform cofactor constant would allow \(A=(7/3)(1+C)+2+2C\).

Below \(\log\theta<\log 2\) a positive-measure input has trivial content and, after discarding zero roots, unit endpoints.
A positive-measure irreducible factor supplies a unit.
In the norm descent the equal moduli in each embedding fiber give \(m(\alpha)=f\,m(\gamma)\) in the notation of C231.
Every replacement preserves a unit of positive measure and strictly decreases its degree, so the descent terminates.
Smyth's strict threshold gives reciprocity at the endpoint, and the inverse pairs remain distinct under every power.
The first qualifying \(j\) gives \(1\le2^jm(P)<2\).
Hence \(m(P)\ge2^{-j}\ge 2^{1-(A+c_2)^2/(4c_2)}\), proving the claimed conditional minimum after including the branch at or above \(\log\theta\).
Failure of the two-factor hypothesis means that for every finite \(C\ge0\) some eligible tower lacks such a \(Q\).
This leaves the other tests open and supplies no sequence with unbounded \(j\).
Actual towers with \(j\to\infty\) would give \(0<m(P)<2^{1-j}\).
This review makes no Claim or Task decision.

I found no unresolved source issue affecting these uses.
I accepted the recorded Den09, Hay59 and Smy71 statements at the indicated editions and checked their applicability, including the centered formula and the limits of the Smy71 coefficient lemma.
I reused the recorded attributions for the locally proved volume, congruence and scalar factor arguments.
I checked the power-basis and norm calculations directly as the adopted C231 finding is a self-review.
The earlier hyperbolic argument supplies provenance only for the extension to circle roots.
I did not re-audit the original external proofs or the unrelated applications in the dependency files.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v227.md#origin) | Task scope and the two motivating constructions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v227.md#statement) | All hypotheses, offsets, attainment, (1)–(4), degree, coprimality and the limit in k. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0147_v227.md#tests) | Both radii estimates (5)–(6), the eventual bound and optimization over supports and rational parameters. |
| [Finding](#finding) | [Evaluation lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Exact index and covolume (7), strict volume, real basis, arbitrary translates and nonzero error (8). |
| [Finding](#finding) | [Pole corrections](../../claims/Yin_C_G0147_v227.md#proof) | Expansion and uniqueness (9)–(10), integrality, order preservation and the change (11). |
| [Finding](#finding) | [Row determinant](../../claims/Yin_C_G0147_v227.md#rounding) | All powers and constants in (12)–(14), maximal ratios, ties, equal radii and surviving poles. |
| [Finding](#finding) | [Circle sum](../../claims/Yin_C_G0147_v227.md#boundary) | Polynomial rounding, the degree allowance, term count, height estimate and comparison with volume tests. |
| [Finding](#finding) | [Optimality](../../claims/Yin_C_G0147_v227.md#order) | Both sides of (15), full-order resultant (16), sharp nonnegative exponent and cancellation limits. |
| [Finding](#finding) | [Conductor](../../claims/Yin_C_G0147_v227.md#conductor) | Both inclusions, derivative and Fourier inversion, norm and indices in (17). |
| [Finding](#finding) | [Two factors](../../claims/Yin_C_G0147_v227.md#one-cofactor) | Membership, (18)–(19), row costs, finiteness and the low-degree exclusion. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0147_v227.md#limits) | Full observations, both bounds at two, descent, conditional gap, exact negation and sequence implication. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive total measure. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for comparison, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Original-input requirement and route limits on 2026-12-16 UTC. |
| [Finding](#finding) | [C147 v225](../../claims/Yin_C_G0147_v225.md#statement) | Total measure, boundary convention and pair height. |
| [Finding](#finding) | [Admissible cost](../../claims/Yin_C_G0147_v225.md#cost) | Definition (1), divisibility, degree and height denominators, and infimum. |
| [Finding](#finding) | [Tower theorem](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1, (2)–(3) specialized to the degree-preserving dyadic tower. |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Congruences, cancellation of signed orders, lower and upper resultant estimates, and constants. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Ordered root product and nonmonic integral discriminant, including degree one. |
| [Finding](#finding) | [Interval argument](../../claims/Yin_C_G0147_v225.md#criterion) | Unit reduction, norm descent, reciprocity, first crossing and return to all positive measures. |
| [Finding](#finding) | [v225 adoption](../../claims/Yin_C_G0147_v225.md#decision-one-exceptional-factor) | Selected arguments and R2033 for the preceding uses only. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Definition (1) for the integral pair, allowing common zeros. |
| [Finding](#finding) | [C147 v205](../../claims/Yin_C_G0147_v205.md#application) | Strict half-body difference and scope of the whole-sublevel obstruction. |
| [Finding](#finding) | [C147 v224](../../claims/Yin_C_G0147_v224.md#variable) | Real parameter proportions with a fixed grid margin, for comparison only. |
| [Finding](#finding) | [C345 v670](../../claims/Yin_C_G0345_v670.md#lattice) | Weighted embedding lattice in the hyperbolic setting, for motivation only. |
| [Finding](#finding) | [C345 v623](../../claims/Yin_C_G0345_v623.md#tails) | Rounding a finite interval while preserving tails, for motivation only. |
| [Finding](#finding) | [C345 v666](../../claims/Yin_C_G0345_v666.md#statement) | Hyperbolicity and the two orders in the earlier setting. |
| [Finding](#finding) | [Earlier lift](../../claims/Yin_C_G0345_v666.md#compatibility) | Fiber compatibility, derivative and conductor calculation, excluding the energy assertions. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Parts A and D for the order index and existence descent. |
| [Finding](#finding) | [Retained argument](../../claims/Yin_C_G0231_v1.md#argument) | Selected argument containing the two calculations below. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equations (1)–(3) for equal degree and the square of the index. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), positive measure, degree, unit and termination. |
| [Finding](#finding) | [C231 adoption](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected proof and self-review for parts A and D only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and injectivity of the full reciprocal coordinate list. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3), the norm and initial unit reduction, without a cofactor conclusion. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction for full lists, including repeated residues at two. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion specialization of MP10, Theorem 1.1(ii), p. 184. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | Resultant inequality (1) for a coprime complex pair of positive total degree. |
| [Finding](#finding) | [Scalar factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, exterior root pairs and analytic root. |
| [Finding](#finding) | [Sylvester bound](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated columns, determinant, vanishing error and constant-row case. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, pp. 1–2, total one-variable measure and logarithmic singularities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, (1.2) with nonzero center and boundary zeros. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Spring 2019, §1.3, Theorems 1.3.1–1.3.2, pp. 10–11, attribution for strict volume and lattice difference. |
| [Finding](#finding) | [Primitive division](../literature/DGB16/Yin_U003.md#dgb16-length-function) | Comparison with the primitive principal ideal contraction in the height-one case only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Normalization and Kronecker criterion for irreducible nonzero unit inputs. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Survey §5.1, (15) and the sign convention in the older descent. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the nonzero unit other than one. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope of the primary inspection and unused constant endpoint. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey p. 2, scalar factor attribution only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the cost, Theorem 1, discriminant normalization and descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 power-coordinate determinant and norm descent. |
| [Finding](#finding) | [R562 v803](Yin_R_G0562_v803.md#finding) | Independent check of the earlier hyperbolic conductor lift only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of C911 powering, unit reduction and descent. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction with multiplicities. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Matrix congruence and prior MP10 passage check. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent check of the scalar factor and determinant bound through (1). |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rank and distinction between inputs and scalar output. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Pair-height convention with common circle zeros. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Strict volume argument, previous Fuk19 and Hay59 passage checks and limits of the obstruction. |
| [Finding](#finding) | [R1984](Yin_R_G1984_v1.md#finding) | Variable-grid proportion in the corrected v224 for comparison. |
| [Finding](#finding) | [R562 v807](Yin_R_G0562_v807.md#finding) | Scope of the earlier hyperbolic weighted lattice. |
| [Finding](#finding) | [R562 v760](Yin_R_G0562_v760.md#finding) | Scope of the earlier finite interval rounding. |
