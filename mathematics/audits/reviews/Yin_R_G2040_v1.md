---
author: Yin
---

# Annular resultants and short multiples in C147 v226

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T03:55 UTC I found the full [comparison theorem](../../claims/Yin_C_G0147_v226.md#statement), (3)–(14), the conditional implication from (15) and the stated limitations supported.
In particular \(T(F)/4\le R_\infty(F)\le R(F)\le T(F)\).
Both suprema use the strict annulus, and only \(R_\infty\) imposes (1) and takes the limit over degree tails.
The existence of a short cofactor avoiding \(F\) at the required budgets remains open.
This finding makes no Claim assessment or Task decision.

I reviewed the draft for Sheng Yin as a separate agent outside proof development, with no collaborator dialogue, author defense or role in a repair.
Before inspecting it I verified the working-file SHA-256 as `5A3EC67DBB9889D0EFD9CAE5268B03DF317B9ACA11A9D4D2932B9750AC10DBFE`.
The scope ends with the supplied text before any decision append.
I read the assignment, rules, Task and route limits, then the statement and argument, the required mathematical inputs and the primary OS23 passages.
I formed my first findings before consulting the project review conclusions.
I then compared the dependency decisions and findings at the scopes bound below and checked the primary Henk statements.

### The two rows and the upper bound

The interval and reciprocity give a nonconstant \(F\) with inverse pairs and no root fixed by inversion.
A polynomial \(Q\) in the stated annulus therefore cannot share a root with \(F\), by monicity and irreducibility.
For such \(Q\), \(b=\sum_\gamma\log|\gamma|\) gives \(1<db/n<2\).
Both \(Q\) and its reversal have measure \(b\), the latter through its leading coefficient.
Their reflected lists agree by conjugation symmetry, while their actual roots are disjoint.

The root expansion integrates against each Poisson kernel at a strict interior point.
The bound \(|1-rz|^2\ge r|1-z|^2\) on the circle gives the integrable logarithmic majorant needed for the radial \(L^1\) limit at boundary roots.
A zero root contributes zero to the expansion.
Across the circle the reflected factor equals the normalized distance, and on one side the difference of squared moduli is \((1-|u_\beta|^2)(1-|u_\gamma|^2)\).
Summing with both leading coefficients included subtracts \(nm(A)+pb\) from the log resultant.
The constant \(m(A)\) cancels, giving (3), also with right side \(-\infty\) for a shared root.
For (4) the choice of \(Q\) or \(Q^*\) is made separately on each primitive irreducible factor.
At least one resultant is a nonzero integer for that factor, even if the whole cofactor is divisible by both polynomials.
Positive multiplicities and the nonnegative log modulus of the content preserve the bound.

The positive Fourier moments are \(n^{-1}\sum_\gamma\gamma^{-h}\).
Absolute convergence and conjugation symmetry allow summation over all ordered pairs, including the diagonal.
Factoring \(|\gamma\eta|\) out of every \(|1-\gamma\eta|\) produces \(2nb\), while the product before factoring is \(|\operatorname{Res}(Q,Q^*)|\ge1\).
This gives (5) with no factor of two from negative frequencies.

The primitive gcd cannot contain \(F\).
Division preserves both integral constraints, decreases the degree sum weakly and subtracts the gcd's nonnegative measure from \(h\).
The remaining rows are coprime over \(\mathbb C\), and their homogenizations to \(M\ge kd\) have no common zero at infinity, even for a constant second row.
I checked the normalization \(2Mh=\log B+\mathcal D(G)\) in C345 v379 with the binary resultant \(B\ge1\).
At most one phase lowers the pencil degree, and the maximum of the two moduli is positive in both charts, permitting the stated energy pairing.
The relevant decision in v380 concerns that identity in v379.

In logarithmic polar coordinates each nonzero angular coefficient vanishes at both ends by continuity in the two charts.
Integration of \(2|l|\,|v_l'||v_l|\le |v_l'|^2+l^2|v_l|^2\) on each half-line bounds \(|l||v_l(0)|^2\) there.
Both frequency signs and both halves give \(4\sum_{l>0}l|\widehat\Phi(l)|^2\le2Mh\).
Consequently the excess over the mean in the pairing with \(\rho_Q\) is at most \(\sqrt{2MhE(\rho_Q)}\le2\sqrt{Mhb/n}\).
Applying (3) to the \(k\) copies of \(F\) and (4) to the residual cofactor costs exactly \(\deg(U)b/n\) in the lower estimate.
Using \(M\le kdD\) and \(t=db/n\) gives \(L(F,Q)\le H+2\sqrt{DHt}+Dt\).
Subtracting this last expression from \((1+t)(D+H)\) leaves \((\sqrt D-\sqrt{Ht})^2\).
This holds for every admissible triple before taking the infimum, with no need for attainment.

### The measure and the open annulus

C147 v225 gives the attained even weight, both asymmetric integer tests and the energy estimate in (6).
In particular \(1-w\) is tested only away from multiples of \(F\).
The constant weight one is feasible, so \(I_w(F)=T(F)-1\ge m(F)\ge1\) forces \(a>0\).
For a root of modulus different from \(e^x\), the signed kernel in the radial derivative has integral against \(w\) at least \(-1\) because \(0\le w\le1\).
The kernel has coefficient \(1/2\), and the remaining constant term integrates to \(a/2\).
At a crossing the extracted radial constant is continuous and the logarithmic remainder converges in \(L^1\) from both sides.
This justifies integration up to a crossing, including at the endpoints, and gives (7).

With \(c=(3-a)/2\), the combined radial contribution per root is at least \((c+(a-1)/2)s=s\).
The extra leading term \(c\log|\operatorname{lc}A|\) is nonnegative for each nonzero integer polynomial, including constants.
Thus the numerator of the normalized integral is at least \(p(t-1)/d\) for every test and at least \(T(F)-1+t\) for \(F\).
The pushforward is a conjugation-invariant probability on \(r\mathbb T\) of radius \(r=e^{t/d}>1\).

I checked Orloski and Sardari, arXiv:2302.02872v2, printed and PDF pp. 1–3.
The circle has transfinite diameter \(r\), and condition (3) holds for every nonzero univariate integer polynomial.
I accept Theorem 1.2 in the direction from these tests to Definition 1.1 at statement and applicability depth.
The conclusion includes eventual containment of **every** conjugate in each fixed neighborhood of the circle.
Weak convergence alone would be insufficient for this step.
The distinct measures and eventual boundedness of the roots force \(n_i\to\infty\) by finiteness of the possible integer coefficients at bounded degree.

For each fixed \(F\), finitely many forbidden radii can be avoided with \(1<t<2\) arbitrarily close to one.
A closed band about \(r\) then misses all zeros of \(F\) and lies strictly between \(e^{1/d}\) and \(e^{2/d}\).
The source gives eventual containment in its interior, without any requirement of exact equality of the root moduli.
Bounded continuous cutoffs on a slightly wider band justify both logarithmic tests in (9).
Monicity of \(Q_i\) identifies the first average with \(L(F,Q_i)\), and exteriority identifies the other with \(m(Q_i)/n_i\) before multiplication by \(d\).

### Simultaneous tests and the order of the limits

Kernel continuity on the compact band times the unit circle gives uniform convergence by a finite net.
The limiting convolution has bounds \(c/(a+c)\ge1/2\) and \((1+c)/(a+c)\le5/3\).
Its nonconstant modes acquire the factors \(r^{-|h|}/(a+c)\) relative to \(w\).
Since \((3+a)^2-16a=(1-a)(9-a)\ge0\), this gives \(dE(\rho)\le r^{-2}/2<1/2\).
Parseval bounds the energy of the difference by its squared \(L^2\) norm.
The strict margins therefore suffice at fixed \(d,t\).

The change of each root logarithm under Poisson smoothing has mean zero and lower bound \(-s/2\), so its positive part has integral at most \(s/2\).
Pairing with \(w\) costs at most this amount, and the constant part of the weight has zero change.
For any integral competitor the pointwise upper bound and the mean give \(\|g_A\|_1\le m(A)+2p\log2\).
This controls the error by two coefficients independent of \(A\), including for unbounded degrees and heights.
Their limits are \((1+c)/(a+c)\le5/3\) and \(t+(1+t/2)/(a+c)\).
At \(t=1\) the second is \(1+3/(3+a)<2\).
For admissible \(t\) close enough to one, both stay below two eventually, giving one tail for every \(A\) avoiding \(F\).
Shared roots give the allowed \(-\infty\).

Every degree tail is now nonempty, and its supremum decreases weakly with the cutoff and is bounded above by \(R(F)\le T(F)<\infty\).
At fixed \(t\), (8)–(9) give the lower bound \((T(F)-1+t)/((a+c)(1+t))\) for the limit of these suprema.
Only then does \(t\downarrow1\), giving \(T(F)/(2(a+c))\ge T(F)/4\).
This requires neither all large degrees nor a threshold uniform in \(F\).
Both constants in the comparison with \(\mathcal B\) follow from v225 (8), using the lower side for \(R_\infty\) and the upper side for \(R\).

### Length, dimension and multiplicity

For (10) the integral nonzero resultant of \(F,C\) has modulus at least one.
Multiplication of the evaluation bounds at the \(d\) roots of the monic \(F\) uses \(\deg(QC)<2n\), giving the stated \(2m(F)\) after division by \(n\).

The \(n\) shifts of \(Q\) are independent and include all coefficients in \(2n\) positions.
For \(O=Q/Q(0)\), the constant term is one and all zeros are strictly exterior.
In the finite proof the first \(n\) columns of the unit triangular convolution of size \(2n\) contain all shifts of \(O\).
The complementary minor of the inverse Gram matrix uses the last \(n\) rows of the inverse convolution.
Completing their sums adds positive semidefinite terms and gives the inverse-weight Gram determinant with nodes \(1/\bar\gamma\).
In the geometric kernel basis the squared Vandermonde cancels the squared change of basis, leaving determinant \(\exp S_Q\) by (5).
This portion of the polynomial argument needs no reciprocal pair hypothesis.
Restoring the scale gives \(\log\det G\le2nb+S_Q\) for each actual \(Q\).

I checked Henk, arXiv:math/0204158v1, Definition 1.1 and Theorem 1.3, pp. 1–2.
The Euclidean ball in the real span is symmetric and full dimensional there, with volume at least \((2/\sqrt n)^n\).
The lattice covolume is \(\sqrt{\det G}\), giving (13).
Each log minimum is at least \(b\) by the geometric mean inequality and \(m(C)\ge0\).
Averaging and using \(\ell(QC)\le\sqrt{2n}\|QC\|_2\) gives (11), including the factor \(\sqrt2\,n\).
Multiplication by \(Q\) is injective, and real and rational ranks agree on these integral vectors.
The number of minima no larger than \(e^{sn/d}/\sqrt{2n}\) cannot exceed \(r_s\).
The last \(n-r_s\) summands in (13) therefore each dominate \((sn/d-b-\log(2n)/2)_+\).
Multiplication by \(d/n^2\) gives (12), also for zero or full rank.

Under forced divisibility at \(K>s\) and \(r_s>0\), the minimum multiplicity satisfies \(1\le h\) and \(dh<n\).
All lower-budget cofactors lie in a space of dimension \(n-dh\).
For an exact minimizer the integral divided derivative of the cofactor alone is nonzero at every root of \(F\) by separability.
The coefficient sum in absolute value of its product with \(Q\) must strictly exceed \(e^{Kn/d}\).
In the series for \(Q(z)/Q(z+y)\), all \(|z-\gamma|>e^{1/d}-1>1/d\) on the unit circle.
At \(u=h/(2nd)\), \(du<1/2\) and \(2nu+2ndu=h/d+h\le2h\).
Thus the absolute coefficient estimate costs \((2\mathrm e^2nd/h)^h\) before the factor \(\sqrt{2n}\) from Parseval.
Taking logarithms and using \(x=dh/n\) gives the strict inequality in (14) with \(d^2/x=nd/h\).

At fixed \(F\) and \(K>s>3\), (1) makes the normalized first bound in (11) at most \(2+1/4+o(1)\).
Hence \(r_s>0\) eventually, and (12) gives \(\limsup x\le1/(4(s-2))\).
A subsequence with \(x\to0\) would force \(K-s\le0\) in (14) at fixed \(d\).
The resulting positive lower bound for \(h/n\) need not be uniform in the records.

### Records and the remaining hypothesis

At bounded degree the coefficient bounds at \(M\le2\) give attainment, so failure of the unrestricted gap gives strict decreases to zero.
On late records, the endpoint coefficients, content, removal of zero roots and additivity give an irreducible unit minimum.
Smyth's strict threshold gives reciprocity.
For a degree drop to \(L=\mathbb Q(\alpha^q)\), all extensions of an embedding of \(L\) give equal moduli on \(\alpha\).
Thus the relative norm \(\gamma\) has \(m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0\) in lower degree, contradicting strict decrease even at equality.
The first dyadic crossing therefore gives \(1\le 2^j\mu<2\), with degree \(d\), inverse pairing and all further power degrees preserved.
The full coefficients of this \(F\) include the \(d/2\) independent coordinates through the middle coefficient on the reciprocal perturbations.
This rank concerns the input to the arithmetic tests and implies no reconstruction from a scalar optimized value.

For every shrinking record sequence the hypothesis asks for an infinite subsequence and budgets \(K\ge5\) varying by record with \(K/\sqrt j\to0\).
For each selected record, the threshold in \(n\) precedes the choice of \(Q\), and the cofactor may depend on \(Q\).
Thus (10) gives \(R_\infty(F)\le K+2m(F)<K+4\), even when some degrees are absent.
The larger family \(\mathcal Q_d\) would suffice by inclusion.
The tower estimate of v225 uses the original unit and prime two, giving
\[
 R_\infty(F)\ge \big(2\sqrt{c_2(j+1)}-c_2\big)/4,\qquad c_2=(\log2)/6 .
\]
Since \(j\to\infty\), these bounds contradict each other along that subsequence.
Conversely, when this lower bound exceeds \(K+4\), every degree tail contains a qualifying \(Q\) with normalized value above \(K+4\).
Equation (10) then forces divisibility at \(K\), so the fixed-record rank and multiplicity conclusions apply.

Failure of the subsequence hypothesis would require a shrinking sequence for which every such subsequence and budget assignment has a selected record admitting \(Q\in\mathcal Q_d(F)\) of arbitrarily large degrees with no cofactor as in (15).
An isolated failure of avoidance supplies neither this quantifier pattern nor a large resultant.
By (2) and v225 (8), the exact negation of the separate uniform bound on \(\mathcal B\) is that for every \(B>0\) some \(F,Q\) satisfy \(\log|\operatorname{Res}(F,Q)|>B(n+db)\).
Equivalently, for each \(B\) one may fix an \(F\) and require arbitrarily large degrees in (1), by choosing \(R_\infty(F)>B\) for the forward implication and using \(R(F)\) for the reverse.
Such unboundedness on the fixed interval supplies no shrinking ancestors here and does not settle G0001.

### Source and review scope

I found no unresolved source issue affecting this argument.
I accepted the stated external results at their checked hypotheses and reused the recorded inspections for Jensen's formula, the Poisson kernel, separation and Smyth's theorem.
In v225 the finite separation normal has positive objective coordinate by feasibility of the constant half-weight, and the moment limit preserves the logarithmic tests by uniform truncation error against bounded weights.
In its direct energy proof the smoothed diagonal contributes \(O(s\log(2s))\) for \(s=N+1\), and the lattice difference uses the unrestricted lower test even for a multiple of \(F\).
The resulting \(J=-E(w)/a^2\) and \(-1/(ad)\le J/2\) give the required energy bound.
The smoothing loss at \(F\) is at most five before division by eight, and the discriminant estimate keeps the leading coefficient in extending the finite tests.
For the tower, the gain of one congruence digit at each squaring and the surviving signed multiplicities give the lower determinant bound after cancellation.
The coprime row estimate then gives \(D(H+c_2)\ge c_2(j+1)\), with the original \(k\) in both normalizations.
I also checked the finite Toeplitz argument directly.
The earlier OS23 multivariate comparison in v225 supplies no realization assertion for v226.
I did not re-audit the external proofs, extend the dependency findings to their unrelated applications or perform proof-assistant verification.
No local erratum was present.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v226 context](../../claims/Yin_C_G0147_v226.md#origin) | The stated question, provenance and open avoidance condition. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v226.md#statement) | Full domain, measures, exterior polynomials, simultaneous tests (1), every comparison in (2), unbounded degrees and equivalence of boundedness. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0147_v226.md#proof) | Poisson identity, both lists, coefficient contributions, common roots, factorwise integrality, ordered pairs and (3)–(5). |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v226.md#rows) | Primitive cancellation, homogeneous resultant, both half-lines and frequency signs, square and infimum. |
| [Finding](#finding) | [Radial movement](../../claims/Yin_C_G0147_v226.md#realization) | Maximizing weight, all integer tests, radial singularities, mass and (6)–(8). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0147_v226.md#source) | OS23 v2 application, distinct orbits, unbounded degree, strict band and both limits in (9). |
| [Finding](#finding) | [Competitors](../../claims/Yin_C_G0147_v226.md#competitors) | Uniform convergence, energy, one tail for every competitor, order of limits and lower constant. |
| [Finding](#finding) | [Short products](../../claims/Yin_C_G0147_v226.md#toeplitz) | Avoidance in (10), finite determinant, lattice volume, length and rational rank in (11)–(13). |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0147_v226.md#multiplicity) | Dimension, exact derivative, analytic radius, strict cost in (14) and both fixed-input limits. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v226.md#records) | Strict record reduction, full coefficient rank, all quantifiers of (15), conditional gap, forced divisibility and exact negation of uniform boundedness. |
| [Finding](#finding) | [Task decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual assignment only. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and scope of the objective. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, for scope comparison. |
| [Finding](#finding) | [Route limits](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic input requirement and bounds of the assigned review. |
| [Finding](#finding) | [C147 v225 decision](../../claims/Yin_C_G0147_v225.md#decision-one-exceptional-factor) | Selection of the fixed theorems and their supporting argument. |
| [Finding](#finding) | [C147 v225 conventions](../../claims/Yin_C_G0147_v225.md#statement) | Logarithms, Fourier sign, multiplicity and maximum of the two rows. |
| [Finding](#finding) | [C147 v225 class](../../claims/Yin_C_G0147_v225.md#criterion) | Reciprocal units with \(1\le m(F)<2\), preservation of degrees and retained coefficients. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0147_v225.md#cost) | Integral triples, unrestricted cofactors, degree normalization and finite positive cost. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at prime two and the first dyadic crossing. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0147_v225.md#weights) | Theorem 2 with attainment, the exceptional second test and the energy bound. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v225.md#finite) | Theorem 3, feasible class and both constants in (8). |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Power congruences, signed orders, surviving pairs and degree and height bounds. |
| [Finding](#finding) | [Dual lists](../../claims/Yin_C_G0147_v225.md#dual) | Independent multiplicities and rational approximation on finite support. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0147_v225.md#compact) | Moment compactness for integrable logarithms. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v225.md#separation) | Finite incompatibility, sign of the normal and positive first coordinate. |
| [Finding](#finding) | [Radial limits](../../claims/Yin_C_G0147_v225.md#energy) | Integrable majorant, uniform potentials and energy normalization in (14). |
| [Finding](#finding) | [Source distinction](../../claims/Yin_C_G0147_v225.md#arithmetic-measure) | Scope of the optional two-circle calculation only. |
| [Finding](#finding) | [Energy proof](../../claims/Yin_C_G0147_v225.md#direct-energy) | Smoothed diagonal, normalized determinant, real rows, lattice difference and resulting bound in (5). |
| [Finding](#finding) | [Root expansion](../../claims/Yin_C_G0147_v225.md#smoothing) | Poisson convolution, (17) at every root type, smoothing loss and upper comparison. |
| [Finding](#finding) | [Finite cutoff](../../claims/Yin_C_G0147_v225.md#cutoff) | Compact feasible set and large-measure competitors. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Nonmonic leading coefficient, large degrees and extension to all competitors. |
| [Finding](#finding) | [Lower comparison](../../claims/Yin_C_G0147_v225.md#converse) | Choice of sign and restoration of all copies of the exceptional factor. |
| [Finding](#finding) | [Limit distinction](../../claims/Yin_C_G0147_v225.md#limits) | Failure of uniform boundedness versus existence of small ancestors. |
| [Finding](#finding) | [Pair convention](../../claims/Yin_C_G0147_v199.md#height) | Joint logarithmic height at common circle zeros. |
| [Finding](#finding) | [Reversal precedent](../../claims/Yin_C_G0147_v199.md#returns) | Coprimality and equality of boundary moduli only. |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0926_v18.md#distances) | Undamped scalar comparison on both sides of the circle. |
| [Finding](#finding) | [Row identity](../../claims/Yin_C_G0345_v379.md#identity) | Equation (1) with either degree order, pencil integration and behavior at infinity. |
| [Finding](#finding) | [Identity decision](../../claims/Yin_C_G0345_v380.md#decision-row-dirichlet-reviewed) | Exact assessment and review of the identity in v379. |
| [Finding](#finding) | [Polynomial maximum](../../claims/Yin_C_G0345_v194.md#test) | Two charts and the sign and normalization in the energy pairing. |
| [Finding](#finding) | [Finite bound](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Determinant bound within the proof of (8), before conversion to volume. |
| [Finding](#finding) | [Polynomial argument](../../claims/Yin_C_G0147_v84.md#section) | Complementary minor and positive completion for a normalized zero-free polynomial. |
| [Finding](#finding) | [Covariance notation](../../claims/Yin_C_G0147_v74.md#determinant) | Interior parameters and normalization of the outer polynomial. |
| [Finding](#finding) | [Inverse weight](../../claims/Yin_C_G0147_v74.md#covariance) | Geometric kernel Gram determinant and Vandermonde cancellation. |
| [Finding](#finding) | [Derivative argument](../../claims/Yin_C_G0901_v16.md#derivative) | Multiplicity extraction at a simple root only, with the new cofactor bound checked in v226. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all same-degree competitors, existence, reciprocity and relative norm descent. |
| [Finding](#finding) | [Reciprocal domain](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and all-power hypothesis for the perturbations. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal coefficient space. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) and integral norm on the tower in v225. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient map and gain of a digit at two. |
| [Finding](#finding) | [Sylvester estimate](../../claims/Yin_C_G0345_v366.md#statement) | Equation (1) for the coprime product rows in v225. |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Exterior factor and analytic root for the row bound. |
| [Finding](#finding) | [Truncated columns](../../claims/Yin_C_G0345_v366.md#sylvester) | Determinant scaling, column norms and the vanishing error. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable root formula, total logarithm and singularities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), with boundary zeros after removing monomials. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, mass and harmonic reproduction on continuous data. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U001.md#bv04-u001) | Example 2.20 on strict finite-dimensional point separation in v225. |
| [Finding](#finding) | [OS23 edition](../literature/OS23/readme.md#edition) | Identification of the 5 April 2024 preprint and distinction from Theorem 1.8. |
| [Finding](#finding) | [OS23 realization](../literature/OS23/readme.md#realization) | Exact scope of the neighborhood conclusion in the retained edition. |
| [Finding](#finding) | [OS23 p. 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Version, transfinite diameter and the circle example. |
| [Finding](#finding) | [OS23 p. 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Section 1.2.1 and Definition 1.1 on complete conjugate sets in neighborhoods. |
| [Finding](#finding) | [OS23 p. 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3), symmetry and Theorem 1.2 for the circle of radius greater than one. |
| [Finding](#finding) | [Hen02 edition](../literature/Hen02/readme.md#edition) | Preprint v1 and page numbering. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | Upper product bound in the Euclidean span and the inscribed cube. |
| [Finding](#finding) | [Hen02 p. 1](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Definition 1.1 for independent lattice points in a symmetric convex body. |
| [Finding](#finding) | [Hen02 p. 2](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Theorem 1.3, dimension, covolume and coefficient in the product inequality. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the primary pp. 169–175 inspection for the record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 and positive reciprocity. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma endpoint does not affect the invoked theorem. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 Theorems 1–3, their arguments and scope. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Pair height and the reversal comparison only. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Reflected distances before damping and ordered pairs. |
| [Finding](#finding) | [R562 v400](Yin_R_G0562_v400.md#energy-review) | Binary resultant, pencil integrals and two-chart energy identity. |
| [Finding](#finding) | [R562 v194](Yin_R_G0562_v194.md#moving-block-allocations) | Integration by parts for the polynomial maximum. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Finite determinant for a varying symbol and the scope of the polynomial argument. |
| [Finding](#finding) | [R1337](Yin_R_G1337_v1.md#finding) | Complementary minor, completion and determinant normalization. |
| [Finding](#finding) | [R1327](Yin_R_G1327_v1.md#finding) | Inverse-weight covariance and cancellation of the change of basis. |
| [Finding](#finding) | [R562 v1072](Yin_R_G0562_v1072.md#finding) | Prior divided derivative calculation at exact cyclotomic multiplicity only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict minima through each degree and the all-power argument only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Input coordinates and the rank convention. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Power congruence and iteration in the tower. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Integral coefficient contraction including repeated residues. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Coprime row estimate including a constant row. |
