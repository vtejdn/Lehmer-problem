---
author: Yin
---

# Independent review of full-rank divisibility and the metric bound in C934 v5

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:14 UTC I found both assertions of [C934 v5](../../claims/Yin_C_G0934_v5.md#statement) supported in full, including the minimum with repeated roots, the restrictions on transfer and the constants in (5).
For a normalized input with \(m(P)>0\) and a fixed substitution (1), divisibility is possible exactly for monic \(P\) with unit constant term, \(u=0\) and real \(\alpha^{|a|}\) for each off-circle root \(\alpha\).
The gap is uniform in the size, number of variables and exponents at fixed \(K\).
Neither assertion resolves the unrestricted alternatives in G0001.

Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or an author defense.
Before inspection I verified SHA-256 `1FD8C29A9BCA96BAC4E7C2A2B2E9631F6D470EE98532409D32A726DCB8364AD9` on the 37,401-byte working file.
This finding covers that text before any decision append.
I read the assignment, applicable rules, Task and allocation, then the candidate and the mathematical passages it uses.
The candidate itself points to earlier checks.
I formed my first findings before opening prior verdicts, then checked the selections, review bindings and source evidence below.
I found no local mathematics erratum file.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Spectral and measure identities

At regular points of positivity the stated similarity is Hermitian.
Small disjoint circles about the distinct characteristic roots have a positive minimum modulus of the characteristic polynomial on their union.
Nearby monic polynomials satisfy the strict disk comparison there, preserving all counts with multiplicity.
Density therefore gives real spectrum everywhere and continuity of both \(G\) and \(S\), even at a collision or a pole of the metric.
Factoring the characteristic polynomial and substituting \(z+z^{-1}\) gives the reciprocal quadratics in \(F\) with algebraic multiplicities and needs no eigenbasis at the exceptional points.
For \(|\lambda|\le2\) both roots lie on the circle, including the double roots at the endpoints.
Otherwise the exterior modulus is \(e^{g(\lambda)}\), and the imaginary part of \(z+z^{-1}\) forces any off-circle root to be real.

I checked the induction in v1 from the point torus.
A nonzero leading Laurent coefficient vanishes only on a null set by induction, leaving finitely many zeros per remaining fibre after a monomial shift.
The bounded positive log part and Jensen's lower bound by the log modulus of that coefficient control the integral of the negative part by Tonelli.
This gives integrability and additivity, together with nonnegativity for integral coefficients, and justifies the order in (6) with no degree normalization.
The trace recurrence gives both the unit-circle cosine and the exterior hyperbolic cosine with the appropriate sign for negative traces.

### Divisibility, repetitions and the minimum

The substituted exponent of an original column \(v\) is \(M^{\mathsf T}v\), so pairing with \(M^{-1}e_0\) recovers the first exponent.
The two extreme terms come from \(1,z^{2n}\).
In the Laurent domain the extreme forms of the factors multiply without annihilating one another.
Each must be a unit, excluding nonunit content, positive-measure constants and \(w_0=0\).
Since the weight on \(t\) is nonzero, the two end coefficients of \(P\) have modulus one.
The cofactor formula \(w_0=\det D/\det M\) makes \(D\) invertible.

An exterior root exists by the root formula.
At this nonzero root the prescribed \(Y\) realizes every base phase, and the Schur complement gives modulus \(|\alpha|^{\det M/\det D}\ne1\).
A nonconstant linear phase cannot stay on the real axis for all real \(\theta\).
Thus \(u=0\), and evaluation at every off-circle root gives the stated reality test for either sign of \(a\).
For \(r=0\) there is no phase to eliminate and the same test applies.

Every monic irreducible factor of the normalized \(P\) is integral with unit constant term.
For each factor the two bases in (7) count the same eigenvalues of multiplication by \(\alpha^q\).
The integral unimodular matrix gives an integral minimal polynomial with unit constant term by primitive factorization.
The extension degree counts coincident powers in the characteristic polynomial.
For divisibility, however, the tests at distinct preimages are simultaneous lower bounds on a single multiplicity, so their maximum is required.
The monic least common multiple with the reciprocal factors implements that maximum, also across different irreducibles.

In the coefficient test \(D^{\mathsf T}\) separates the exponents and each \(t^{b^{\mathsf T}\ell}\) is a unit.
Reduction modulo \(P\) works even with repeated factors because Laurent monomials in \(Y\) are a free basis over the quotient ring.
The derivative \(a\alpha^{a-1}\) is nonzero and the symmetry of each \(f_\ell\) identifies inverse multiplicities away from zero.
Over \(\mathcal K\) the trace map doubles the orders at the two fixed points.
Monic division passes the resulting powers to every coefficient, forcing precisely the upward even rounding in (2).
Conversely, pulling \(R_q\) back retains every required order, and clearing a monomial and using monic division gives integral divisibility.

The inverse pairs and even fixed orders make \(R_q\) reciprocal of even degree with constant term one.
The trace recurrence gives monic integral \(Q_q\), and lifting each trace root to a nonzero reciprocal pair shows that all trace roots are real.
For each irreducible block, evaluation at its distinct real roots is invertible, the trace matrix is its Gram matrix and multiplication is self-adjoint in that pairing.
Integral powers give integer traces.
Separate copies for repeated factors realize \(R_q\) exactly without a degenerate trace form.
The integral quotients \(F/R_q\) and \(R_q(t^q)/P(t)\) have nonnegative log measures.
Invariance of the circle mean under powering therefore gives \(m(F)\ge m(R_q)\ge m(P)\).

For each off-circle root, \(\alpha^q\) is real exactly when \((\alpha/\bar\alpha)^q=1\).
Thus an infinite order excludes every \(q\), and otherwise the possible powers are exactly the multiples of \(q_0\) when the substitution may vary.
Under a further power \(j\), a nonfixed pair can merge or reach a fixed point without losing its required order.
The images of \(1,-1\) remain fixed by inversion, and rounding the maximum up to an even integer is monotone even when both map to \(1\).
Thus \(R_{q_0}(t)\mid R_{jq_0}(t^j)\) and the minimum occurs at \(q_0\).
For irreducible reciprocal \(P\), the powered orbit already contains its inverses and cannot meet a fixed point at positive measure.
Equation (7) then gives \(e_p m(R_q)=q m(P)\) with \(e_p\le q\).

### Limits of the representation

When every positive power preserves degree, a nonreal off-circle root and its complex conjugate cannot have the same power by (7).
For irreducible reciprocal inputs with collisions I checked the general part of C345 v61.
Transitivity gives equal class sizes \(f\), and raising each class product to a common exponent \(N\) killing the within-class quotients gives \(\xi^{fN}\) for any representative \(\xi\).
Equal products therefore identify the same class, and the exterior products use each exterior modulus once.
Consequently conjugation fixes each off-circle class exactly when its product is real, which is equivalent to the common-power test.

In the quartic example division by \(t^2\) gives \(y^2-y+1\), excluding both real and circle roots.
Reciprocity supplies an exterior root.
The trace and norm of \(y\) give \(R+B=1\) and \(RB=-5\), with nonsquare discriminant \(21\).
A real power would force \(C_q(B)=2\) and hence \(C_q(R)=2\), impossible since \(R>2\).
This disproves universal divisibility under (1).
The substitution in v2 identifies \(z=t^N\) and the base variable with \(t\), so it has deficient rank and falls outside (1).

In the indicated trace lattice a nonzero integral vector has nonzero integral multiplication determinant.
The product of its squared evaluations is therefore at least one, so their sum is at least the block degree.
The vector \(1\) attains it and has all evaluation coordinates nonzero.
A proper factorization of \(Q_q\) would lift to one of \(R_q\), giving a single block in the irreducible reciprocal case, with an expanding coordinate by positive measure.
The resulting minimum \(s\) concerns this integral trace lattice, and rescaling changes lengths without changing the condition number.

### The finite integer matrix estimate

For a real matrix the real part of a Hermitian symmetrizer preserves the identity and the two quadratic form bounds on real vectors.
The resulting real diagonalization has \(\|V\|_2\|V^{-1}\|_2\le K\).
Grouping the basis coordinates by eigenvalue and applying Cauchy–Schwarz gives (10) even for repeated eigenvalues and signed entries.
At \(h=2g_*\) the even trace powers give (11) exactly, including \(m=0\) and \(\lambda=\pm2\).
The bounded part has operator norm at most \(2K=W\), and splitting each cosine into two frequencies also gives entrywise absolute coefficient sum at most \(W\).

Here \(T\ge10^4\), \(L=10^4T^3\le T^4\), \(4\pi K\le T/500\) and \(20\log T\le T/50\) by the endpoint and derivative comparison.
For \(f\) and \(f''\) the nonconstant exponential coefficients have total absolute value at most \(W\), including both signs of the exponent.
The constant in \(f\) is retained exactly and \(0\le2\cosh(a_\lambda s)-2\le2e^T\).
The differentiated Taylor tail starts at degree \(D_0\), and the value tail starts one degree later.
Both errors are bounded by \(W e^T(e/10)^{10T}<1\).
Cosine orthogonality and the sine ratio bound give \(4D_0^3\|p\|_\infty/T\) for the polynomial derivative, including endpoints by continuity.
Adding the errors proves (13) with the actual supremum of each function, despite cancellations.

At \(m_0h\ge T-h\) the fastest eigenvalue gives spectral radius at least \(e^{T-1}\).
A largest eigenvector coordinate selects a row whose absolute sum is at least this large.
Integrality gives (14).
For that row, \(hD_1\le 2T^5e^{-2T}<1/8\).
For each \(j\in\mathcal J\), let \(b_j\) be the first time \(|B_{ij}|\) reaches \(1/2\) and \(a_j\) the last time it equals \(1/4\) before \(b_j\).
The derivative bound gives \(b_j-a_j\ge1/(4D_1)\) with \([a_j,b_j]\subset[0,m_0h]\).
The number of actual samples is
\[
 \lfloor b_j/h\rfloor-\lceil a_j/h\rceil+1
 \ \ge\ (b_j-a_j)/h-1\ \ge\ 1/(8hD_1).
\]
On every such pair \((m,j)\) the real entry has distance at least \(1/4\) from the integers, so \(|(N_m)_{ij}|^2\ge1/16\).
Different coordinates may use different or overlapping intervals.
At each sample the squared norm of row \(i\) of \(N_m\) is at most \(W^2\), giving
\[
 \#\mathcal J\le128hD_1(m_0+1)W^2\le256TD_1W^2 .
\]
Off this set, a nonzero terminal integer has modulus at most twice the corresponding remainder modulus.
On the set its square is at most \(2M_0^2+2|(N_{m_0})_{ij}|^2\).
Together these bounds give (15) with coefficient \(512\).
If \(M_0\le e^{T/4}\) the right side is at most \(T^{20}e^{3T/4}<e^{T-1}\).

For a maximizing entry the two zero initial data give \(U_2\ge2M_0/T^2>1\).
The bound on \(f'''\) permits a one-sided interval of length \(1/(4L)\) with constant curvature sign and magnitude between \(U_2/2\) and \(U_2\).
It contains \(R\ge1/(8Lh)\) samples as \(hL\le hD_1\).
The upper bound \(U_2\le We^T\) gives \(\epsilon=h\sqrt{U_2}<1/4\) and \(ThU_2<1/4\).
The double integral for consecutive increments stays inside the interval and cancels every linear twist.
Spacing is between \(\epsilon^2/2\) and \(\epsilon^2\), with total span at most \(ThU_2\).
Enlarging by \(\epsilon\) at both ends meets at most one integer, costing at most \(1+4/\epsilon\) increments.
No step can jump the deleted band, leaving at most two monotone blocks between integers.
On each block the reciprocal denominator costs at most \(1/(4\epsilon)\) at each endpoint and its variation at most \(1/(2\epsilon)\) by the monotone cotangent.
Including the final index gives \(2+6/\epsilon\le8/\epsilon\), hence \(8/(R\epsilon)\le64L/\sqrt{U_2}\) in (17).

The exponential series of the bounded entry has total absolute coefficient sum at most \(e^{2\pi W}\), including the zeroth term.
Absolute convergence permits the finite average term by term.
Integrality makes that average of the product one, while (17) bounds its modulus by
\(64LT\exp(2\pi W-T/8)\le\exp(T/50+T/500-T/8)<1\) since \(64LT\le T^{20}\).
This also excludes equality in the assumed \(0<2g_*\le e^{-3T}\).

### From the integral to the full finite grid

I checked (18) at exactly the polynomial scope of C345 v617.
There are no poles to clear, and \(\log^+(|p|/C)\) is continuous even at zeros.
The real part of the analytic integral in that argument tends uniformly to this boundary function, giving the bounded factors by the maximum principle on concentric disks.
The denominator has constant coefficient \(e^{-\delta}\) for \(\delta=\int\log^+(|p|/C)\).
Orthogonality on inner circles and passage to radius one give contractive multiplication and the coefficient norm bound for the numerator.
The triangular compression to the first \(l\) occupied positions has determinant \(e^{-l\delta}\), so all singular values being at most one forces the smallest to be at least \(e^{-l\delta}\).
No omitted coefficient can enter the selected product coordinates.
This gives the exponent \(2l\) after squaring.

For fixed support each exponent difference gives a nonzero polynomial in \(N\), so the specialization eventually preserves all coefficients up to order and a common shift.
For fixed \(r\ge1\) the first \(r\) base-\(N\) digits select one of \(N^r\) angular boxes, each with preimage of length \(N^{-r}\) up to endpoints.
Uniform continuity bounds the integration error by the maximum box oscillation.
Only the continuous positive logarithm is passed to the limit.
Thus the strict hypothesis in (19) gives \(\delta<\log 2/(4J)\) for all sufficiently large \(N\).
Taking \(l\) equal to the smaller of \(2J\) and the number of terms gives \(C^2e^{2l\delta}<2C^2\le2J\), excluding \(2J\) occupied positions by integrality.
The zero polynomial is immediate and a nonzero constant on the point torus uses \(l=1\).
This proves (19) without any uniform choice of \(N\) across polynomials.

The similarity costs at most \(K\) in operator norm, so the squared column norm satisfies \(\log^+(Q_i/(4K^2))\le2kG\) almost everywhere.
Equation (6) gives the strict threshold in (20) for \(J=\lceil16K^4\rceil\).
The constant coefficient of \(Q_i\) is the sum of all squared integer coefficients in that column and is less than \(\sqrt{2J}\) by (19).
It dominates the absolute column sum everywhere.
The induced \(1\)-norm and the exterior trace formula give \(G\le\log(2J)/(2k)<e^{-3T}/2\) because \(k>e^{3T}\log(2J)\).

Normalizing by the least metric eigenvalue puts all regular metrics satisfying the bound in the compact interval \([I,K^2I]\).
A subsequential limit from this dense set solves the identity at each exceptional point by continuity of \(A\).
Positive integral of \(S\) gives an open set with \(G>0\), meeting a common torsion grid.
For grid order \(m\), all \(m^r\) normalized characters occur with \(n\) coordinates each, and translation by \(+v\) on the argument gives multiplier \(x^v\).
Coincident shifts add integer entries in the point basis.
The unitary transport of the block metrics has the same two bounds and the maximum grid rate is positive, contradicting (8) by (21).
This includes \(r=0,m=1\) and requires no regularity of the limiting metric choices.

When \(K=\operatorname*{ess\,sup}\sqrt{\kappa(H)}\) is finite, the hypothesis holds at that value.
Then \(J\le17K^4\), \(k\le4Je^{3T}\) and \(8kJ/\log2\le64\cdot17^2K^8e^{3T}\).
Since \(\log(64\cdot17^2)<15\), \(\log K\le K-1\) and \(3T\le30000K+3\), the logarithm is bounded by \(30008K+10\le30020K\).
Equation (5) gives \(\log(1/m(F))\le30020K\) for \(0<m(F)<1\), hence the stated necessary divergence.
The infinite case is immediate.

### Scope and source completeness

For a fixed hypothetical shrinking sequence and fixed \(K\), a transfer along a subsequence with the stated metric bound is equivalent to finding an eligible image with \(0<m(F)<\delta\) beyond every cutoff for every \(\delta>0\).
Choosing successive indices with \(\delta=1/j\) gives the reverse implication.
The negation is one cutoff and one positive threshold excluding all such images on that tail.
Equation (5) supplies such a threshold at every index for each fixed \(K\).
The estimate \(m(P)\le m(F)\) alone cannot pass a lower bound back to \(P\).
The proof uses the entire input for divisibility and all integer entries before selecting a row or coordinate.
It infers no integrality from deficient observations and gives neither unrestricted alternative.

I found the source identifications adequate at the stated uses.
I reused the recorded primary inspections below at statement and applicability depth, without a new audit of external proofs.
The height issue in Den09 and the defective general display in Hay59 do not enter the centered total-measure calculation.
The classical polynomial and exponential sum estimates identify methods only.
The signed projection argument, constants and specializations were checked here.
I matched the pre-assessment texts of C934 v1–v3, C910 v16 and C917 v18 and v221 to the digests in their respective reviews.
I used the trace-form and Chebyshev records at their declared self-review scope and checked the needed calculations directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common hypotheses](../../claims/Yin_C_G0934_v5.md#statement) | Integral Laurent matrix, rational Hermitian metric positive almost everywhere, point torus and total independent measure. |
| [Finding](#finding) | [Full-rank substitution](../../claims/Yin_C_G0934_v5.md#transfer) | Fixed map (1), normalization, all three conditions, repeated roots, (2)–(4), attainment and allowed powers. |
| [Finding](#finding) | [Metric bound](../../claims/Yin_C_G0934_v5.md#gap) | All finite \(K\ge1\), rounding, (5), essential supremum and necessary divergence. |
| [Finding](#finding) | [Shared identities](../../claims/Yin_C_G0934_v5.md#proof) | Reality through collisions and singularities, Haar integration, (6), quadratic roots and all trace powers. |
| [Finding](#finding) | [Extreme terms](../../claims/Yin_C_G0934_v5.md#ends) | Weight, Laurent units, scalar content, cofactor and invertibility of the base block. |
| [Finding](#finding) | [Trace monomial](../../claims/Yin_C_G0934_v5.md#pure) | Phase variation for an exterior root, every off-circle root, both exponent signs and empty base. |
| [Finding](#finding) | [Reciprocal multiplicities](../../claims/Yin_C_G0934_v5.md#closure) | Equation (7), integral least common multiple, coefficient separation, fixed points and both divisibility directions. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0934_v5.md#realization) | Trace polynomial, repeated blocks, complementary factors, powers of the least exponent and field degree. |
| [Finding](#finding) | [Representation limits](../../claims/Yin_C_G0934_v5.md#limits-transfer) | Degree preservation, torsion classes, quartic obstruction, minimum squared length and scaling. |
| [Finding](#finding) | [Finite matrix](../../claims/Yin_C_G0934_v5.md#finite) | Hermitian to real metric with unchanged bounds and strict conclusion (8). |
| [Finding](#finding) | [Projected entries](../../claims/Yin_C_G0934_v5.md#decomposition) | Constants (9), grouped projections, signs, even indices, operator and frequency bounds (10)–(12). |
| [Finding](#finding) | [Actual entry sizes](../../claims/Yin_C_G0934_v5.md#derivatives) | Both Taylor tails, cosine coefficients, endpoints and (13) for the entry and its second derivative. |
| [Finding](#finding) | [Sample count](../../claims/Yin_C_G0934_v5.md#row) | Real crossing intervals, sampled pairs, row energy, terminal split and (14)–(15) uniformly in dimension. |
| [Finding](#finding) | [Twisted sums](../../claims/Yin_C_G0934_v5.md#curvature) | Both curvature signs, sample endpoints, second differences, bad increments, variation and (16)–(17). |
| [Finding](#finding) | [Integer constraint](../../claims/Yin_C_G0934_v5.md#integer) | Absolute coefficient sum, finite averaging, contradiction and strict endpoint in (8). |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0934_v5.md#compression) | Polynomial input (18), exponent separation, digit boxes, continuous limit, zero cases and strict (19). |
| [Finding](#finding) | [Every fibre](../../claims/Yin_C_G0934_v5.md#columns) | Squared column norms, constant coefficients, integrality, induced norm and strict cutoff in (20)–(21). |
| [Finding](#finding) | [Finite grid](../../claims/Yin_C_G0934_v5.md#tori) | Exceptional metrics, positive rate, full grid decomposition, integer matrix, (5) and the constant 30020. |
| [Finding](#finding) | [Unrestricted question](../../claims/Yin_C_G0934_v5.md#scope) | Whole arithmetic input, rank restriction, fixed condition bound, exact failure of transfer and remaining alternatives. |
| [Finding](#finding) | [Provenance and sources](../../claims/Yin_C_G0934_v5.md#sources) | Actual uses of previous arguments, independent evidence, methods and comparisons at the listed scopes. |
| [Finding](#finding) | [C934 v1 conventions](../../claims/Yin_C_G0934_v1.md#statement) | Involution and total Haar normalization. |
| [Finding](#finding) | [Hermitian pencil](../../claims/Yin_C_G0934_v1.md#pencil) | Comparison with the Hermitian setting at unit leading coefficient. |
| [Finding](#finding) | [Laurent integrability](../../claims/Yin_C_G0934_v1.md#scalar) | Null sets, positive and negative parts, integral nonnegativity and trace recurrence only. |
| [Finding](#finding) | [Laurent units](../../claims/Yin_C_G0934_v1.md#identity) | Factorization and units after inverting variables. |
| [Finding](#finding) | [Hermitian columns](../../claims/Yin_C_G0934_v1.md#columns) | Earlier squared-column argument in the original metric as comparison. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0934_v1.md#radius) | Product group and Fourier blocks only, with the metric checked separately here. |
| [Finding](#finding) | [C934 v2 variables](../../claims/Yin_C_G0934_v2.md#statement) | Independent symbol and delay in the comparison. |
| [Finding](#finding) | [Polynomial specialization](../../claims/Yin_C_G0934_v2.md#polynomial) | Two variables identified on one circle, outside (1). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0934_v2.md#proof) | The monomial factor under the deficient-rank map only. |
| [Finding](#finding) | [C934 v3 conventions](../../claims/Yin_C_G0934_v3.md#statement) | Laurent involution, multiplicity and independent variables. |
| [Finding](#finding) | [Reciprocal determinant](../../claims/Yin_C_G0934_v3.md#matrix) | Definition and distinction from diagonal metric normality. |
| [Finding](#finding) | [Root continuity](../../claims/Yin_C_G0934_v3.md#proof) | Strict comparison on disjoint circles and preservation of counts. |
| [Finding](#finding) | [Opposite products](../../claims/Yin_C_G0934_v3.md#opposite) | Cancellation under diagonal similarity as comparison only. |
| [Finding](#finding) | [C227 v1 hypotheses](../../claims/Yin_C_G0227_v1.md#statement) | Squarefree totally real integral monic input for each separate block. |
| [Finding](#finding) | [Trace pairing](../../claims/Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) | Power basis, integral Gram matrix, positivity and transpose identity only. |
| [Finding](#finding) | [C910 v16 inputs](../../claims/Yin_C_G0910_v16.md#statement) | Irreducible monic reciprocal polynomial with degree preserved by all positive powers. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational affine rank below half the degree and the denominator limitation. |
| [Finding](#finding) | [Derived observations](../../claims/Yin_C_G0910_v16.md#filters) | Scope for subsequent functions of the same observations, for comparison only. |
| [Finding](#finding) | [C345 v61 scope](../../claims/Yin_C_G0345_v61.md#statement) | General positive exterior count in the collision assertion. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v61.md#fibers) | Common size, distinguishing products, conjugation, inversion and exact measure. |
| [Finding](#finding) | [C345 v617 estimate](../../claims/Yin_C_G0345_v617.md#statement) | Equation (1) for a nonzero integral polynomial and real \(C\ge1\). |
| [Finding](#finding) | [Occupied positions](../../claims/Yin_C_G0345_v617.md#compression) | Bounded analytic factors, triangular contraction, determinant and coefficient energy. |
| [Finding](#finding) | [C345 v156 comparison](../../claims/Yin_C_G0345_v156.md#statement) | Dependence of the monic bound on width, here twice the matrix size. |
| [Finding](#finding) | [C917 v18 method](../../claims/Yin_C_G0917_v18.md#curvature) | Taylor truncation, cosine derivative estimate and twisted second differences only. |
| [Finding](#finding) | [C917 v221 method](../../claims/Yin_C_G0917_v221.md#curvature) | Monotone blocks and exponential series only, without invoking positivity for signed entries. |
| [Finding](#finding) | [C43 v2 attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Recorded primary DLMF 18.5.1 normalization only. |
| [Finding](#finding) | [C345 v608 multiplier](../../claims/Yin_C_G0345_v608.md#compression) | Continuous boundary majorant, maximum principle and norm bound on inner circles. |
| [Finding](#finding) | [C345 v613 limit](../../claims/Yin_C_G0345_v613.md#boundary) | Scope of radial domination in the rational argument, unnecessary for a polynomial. |
| [Finding](#finding) | [C934 v1 decision](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Scalar, identity, column and translation passages selected with R1932. |
| [Finding](#finding) | [C934 v2 decision](../../claims/Yin_C_G0934_v2.md#decision-separation-cost) | Specialization comparison selected with R1933. |
| [Finding](#finding) | [C934 v3 decision](../../claims/Yin_C_G0934_v3.md#decision-diagonal-and-root-sum) | Determinant, disk argument and diagonal comparison selected with R1934. |
| [Finding](#finding) | [C227 v1 decision](../../claims/Yin_C_G0227_v1.md#decision-complete-retained-proof-adoption) | Trace form within the argument selected with the self-review in R512. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Power hypothesis and scope of the comparison selected with R1668. |
| [Finding](#finding) | [C345 v61 decision](../../claims/Yin_C_G0345_v61.md#decision-four-exterior-radii-reviewed) | General class descent selected with R562 v61. |
| [Finding](#finding) | [C345 v617 decision](../../claims/Yin_C_G0345_v617.md#decision-occupied-coefficients-reviewed) | Selection of the occupied coefficient bound and R562 v754. |
| [Finding](#finding) | [C345 v156 decision](../../claims/Yin_C_G0345_v156.md#decision-monic-fiber-mahler-gap-reviewed) | Monic width comparison selected with R562 v156. |
| [Finding](#finding) | [C917 v18 decision](../../claims/Yin_C_G0917_v18.md#decision-exterior-curvature) | Method precedent selected with R1501. |
| [Finding](#finding) | [C917 v221 decision](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | Twists and exponential series selected with R1927. |
| [Finding](#finding) | [C43 v2 decision](../../claims/Yin_C_G0043_v2.md#decision-organized-reviewed) | Preserved normalization attribution and declared self-review. |
| [Finding](#finding) | [C345 v608 decision](../../claims/Yin_C_G0345_v608.md#decision-positive-loss-reviewed) | Analytic multiplier step selected with R562 v745. |
| [Finding](#finding) | [C345 v613 decision](../../claims/Yin_C_G0345_v613.md#decision-denominator-obstruction-reviewed) | Boundary-pole scope selected with R562 v750. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent v1 evidence for integrability, units, columns and finite translations. |
| [Finding](#finding) | [R1933](Yin_R_G1933_v1.md#finding) | Independent v2 evidence for the specialization and its scope. |
| [Finding](#finding) | [R1934](Yin_R_G1934_v1.md#finding) | Independent v3 disk argument and primary Tro22, Hun74 and Tao11 inspections. |
| [Finding](#finding) | [R512](Yin_R_G0512_v1.md#current-matrix-realization-finding) | Self-review of the trace pairing in the complete construction. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the deficient-rank comparison and its limits. |
| [Finding](#finding) | [R562 v61](Yin_R_G0562_v61.md#four-exterior-radii) | Independent descent check for any positive exterior count. |
| [Finding](#finding) | [R562 v754](Yin_R_G0562_v754.md#finding) | Independent analytic factorization, sparse compression and squared coefficient estimate. |
| [Finding](#finding) | [R562 v156](Yin_R_G0562_v156.md#monic-fiber-mahler-gap) | Independent evidence for the earlier width-dependent comparison only. |
| [Finding](#finding) | [R1501](Yin_R_G1501_v1.md#finding) | Independent evidence for the v18 method and recorded Sha04 and GK91 checks. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent evidence for the v221 twist and convolution arguments and GK91 attribution. |
| [Finding](#finding) | [R240 source check](Yin_R_G0240_v1.md#chebyshev-damping-whole-finding) | Self-reviewed first-kind cosine identity only. |
| [Finding](#finding) | [R240 v2 finding](Yin_R_G0240_v1.md#c43-v2-corrected-extraction-finding) | Retention of the same DLMF scope under the declared self-review. |
| [Finding](#finding) | [R562 v745](Yin_R_G0562_v745.md#finding) | Independent coverage of the continuous majorant in v608. |
| [Finding](#finding) | [R562 v750](Yin_R_G0562_v750.md#finding) | Independent coverage of the extra radial limit for poles in v613. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, Haar probability, monomials, total root formula and circle zeros. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | The disputed degree normalization has no role here. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered Jensen after removing zero roots, including integrable boundary zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict disk comparison with multiplicity. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, pp. 1, 3–4, finite real orthonormal diagonalization and quadratic form bounds. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, disk kernel, positivity and mass for the continuous majorant. |
| [Finding](#finding) | [R1884](Yin_R_G1884_v1.md#finding) | Recorded check of the maximum principle on connected disks only. |
| [Finding](#finding) | [Disk maximum principle](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52, pp. 88–89, holomorphic factors on smaller disks, constants immediate. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, primitive factorization, monic factors over the rationals and integral coefficients. |
| [Finding](#finding) | [Polynomial rings](../../literature/pdf/Hun74.pdf#page=190) | III.6.14, unique factorization before Laurent localization. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative Borel parts on finite product spaces. |
| [Finding](#finding) | [Tro22](../../literature/references.bib) | [Notation, PDF p. 12](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12), Hermitian spectral resolution, projections and positive square roots. |
| [Finding](#finding) | [Nat26](../../literature/references.bib) | [DLMF 18.5.1](https://dlmf.nist.gov/18.5.E1), first-kind identity \(C_j(y)=2T_j(y/2)\) following (6). |
| [Finding](#finding) | [Sha04](../../literature/references.bib) | [Section 1.1, pp. 1–2](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf#page=1), sharper polynomial derivative comparison only. |
| [Finding](#finding) | [GK91](../../literature/references.bib) | [Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8), second derivative comparison at ratio two for every linear twist. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and authority for this intermediate review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, leading coefficient, multiplicities and both alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, independent variables, full arithmetic observation and transfer scope. |
