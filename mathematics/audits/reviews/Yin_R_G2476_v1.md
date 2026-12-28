---
author: Yin
---

# Independent review of the denominator bounds for unitary comparisons in C958 v8

<a id="finding"></a>
## Denominator growth under the stated costs

At 2026-12-28T09:33 UTC I found that the [full statement of C958 v8](../../claims/Yin_C_G0958_v8.md#statement), including the analytic test and both rank one applications, follows from the indicated inputs.
I reviewed the working file before assessment at SHA-256 23D0A05EBA678BBD96D159C719E0118AC6FE919A850503926EDA07D46013C98C.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a separate context and took no part in developing the proof.
I formed and reported my initial findings from the fixed text and necessary mathematical passages before consulting decisions, earlier findings, source records and the context of the comparison.
I received no development discussion, draft or author defense.

The implications hold along every sequence with the stated hypotheses at each index, allowing the dimension, comparison matrices, multiplicities and positive integer clearing denominator to vary.
In (2) the rank cost concerns \(A-V\).
In (3) the singular value cost requires the polar choice and determinant of modulus one.
The version using the total logarithmic Mahler measure requires the prescribed radial spectrum with multiplicities.
The proof gives qualitative divergence even with unrestricted extra factors.

### Transfer of the integer moment argument

All tests use only the first \(m\) coefficients of their analytic argument.
Dilation and uniform Taylor approximation at each fixed \(m\) therefore preserve the polynomial norm bound.
Integrating \(|1-B|^2\) on inner circles and taking radii to one gives \(G\le2(1-\operatorname{Re}B(0))\).
For a unit polynomial test the sum of absolute values of the first \(m\) coefficients of \((1-B)P\) is at most \(\sqrt{mG}\).
Thus for each fixed length the test norm is eventually at most \(S/(1-\sqrt{mG})\).
Unbounded coefficients give a finite first crossing \(N\) of \(R=20S+1\), and the fixed length estimate forces \(N\to\infty\).
The shifted test has factor \(1-1/N\), and dividing the zero-constant part of a bounded analytic function by \(z\) costs at most twice its original norm by the maximum principle.
Using (4) at \(P=1\) bounds \(|B(0)a_N|\) by \(S+2R\), then splitting a unit test gives \(\|T_N\|\le2S+6R\) once \(|B(0)|\ge1/2\).

I checked the argument of C917 v224 from its bound (5) through the endpoint estimates with this new prefix bound.
On the last half of each interval, integration of \(u^{-k/m}\) removes the Fejér weights at norm cost at most two by polynomial reversal.
Convex separation gives simultaneous moment approximation with variation at most \(2H\), where \(H=4S+6R\).
Reflection after weighting by \(z^m\) gives the index \(m-n\), and translation by \(z^y\) then gives the data \(a_{y+j}\).
The signed assertion of C147 v183 with budget \(\lceil2H\rceil\) fixes \(K\) before the error \(1/(2K)\) is chosen.
Its exact agreement on \([-L,L]\) suffices when the enlarged window lies in the last half.

The central description keeps the periods \(o(N)\) and loses only boundedly many points there.
If dyadic exception counts diverged, a local interval of diameter at most \(\lfloor D/(128K)\rfloor\) would retain a divergent count.
The group containing the least surviving period \(p\) has least common multiple \(Q=O(p)\) smaller in order than the interval length.
Every period \(q\) in a different surviving group has \(q/\gcd(q,Q)\to\infty\), since a bounded subsequence would put \(q\ge p\) in the same bounded-index group.
This yields a long progression on which the proportion of nonzero entries tends to one.
The margins \(D/4\) permit the local description at every step of its translation to the center.
On each chosen sequence of translates a limiting density is rational, by fixing bounded periods and discarding divergent periods and singletons in density.
Changing one progression point per step would instead force a limit \(1/\sqrt2\).
At the right end, thinning by a factor greater than \(8A\) makes the preceding selected frequency strictly smaller than the available spacing \(D/(4A)\).
The full half-open gap then kills every lower frequency added by the recursion, while the top frequencies pair to at least \(\sqrt{s}/2\) against a test of norm at most \(\sqrt{\mathrm e}\).
This bounds the total right count, and dyadic summation on the left gives both weighted bounds of (5) in v8.

The size groups are fixed before choosing \(C\to\infty\) with \(CG\to0\) and the other small ratios of C917 v224 (13).
For a group of minimum period \(p\), the noncoincident close pairs cost \(O(p/\sqrt C)\) by the root grid ratio count, and coincidences with a smaller group of size \(q\) cost \(O(q)\).
The deleted mass tends to zero since each atom costs \(O(1/p)\).
With \(m=4Cp\) the shifted peaks have coefficient bound \(O(1/C)\) and norm at most \(1+o(1)\).
The tail of the averaging kernel outside half the arc radius is \(O(C^{-1/2})\).
Hence (4) costs at most \(\tau(U_i)+o(1)\), which suffices for the stated \(2\tau(U_i)+o(1)\).
Smaller grids avoid \(U_i\), and dilation of \(B\) permits their convolution bound without boundary values.
For the other terms, estimate (18) of C917 v224 bounds the cost of removing \(B\) by \(O(\sqrt{CG})\).
The bounded weighted absolute sum then removes the errors and larger periods at cost \(O(1/C)\).
The symmetric frequencies about \(m/2\) yield exactly half the aligned mass at each retained center.
Disjointness gives (6), including the empty grid case.
At \(N\) the three terms cost \(S\), at most \(8S+o(1)\) and \(O(\sqrt G)\) uniformly over the unit ball.
This contradicts the crossing without requiring an inner multiplier.

### Determinants and cofactors

Eliminating either identity block in a matrix with off-diagonal blocks \(X\) and \(Y^*zV(I-zV)^{-1}\) gives the rectangular determinant exchange with the required minus sign.
The squared Frobenius costs of the two singular value factors equal \(\sigma\), so the row estimate and orthogonality of the spectral projections give \(\sum_\xi\|M_\xi\|_1\le\sigma\).
For rank one the determinant is linear, and the trace norm equals the operator norm.
Equality \(A=V\) is excluded by positive measure.
Thus \(r\ge1\) and the hypothesis in (2) forces \(\sigma\to0\).
It also gives \(\sigma(J+1)\to0\) for the dyadic cutoff, with \(2r\,2^{-J}\le\sigma\).
Polynomial growth of rank in \(1/\sigma\) satisfies this condition when \(\sigma\to0\).

For (8), independent left and right changes of basis preserve absolute determinants.
Compressing a singular value truncation bounds each singular value of the off-diagonal block by the corresponding one of \(H\).
In the expansion of a matching minor the perturbation has trace norm at most \(\sigma/2\), and complementary minors of the contraction have modulus at most one by their column lengths.
The two diagonal expansions therefore cost at most \(e^{\sigma/2}\prod_j(1+s_j(H))\).
Taking the largest compression of size \(r-1\) gives the adjugate norm, including by continuity at singular matrices and the empty minor for \(r=1\).
Accretivity makes the determinants in (9) zero-free in the disk, so analytic logarithms exist with the stated choices at zero.
The trace \(2\sigma\) at zero bounds the logarithmic cost of each weighted determinant by \(16\sigma\), giving \(D(0)\to1\).
On the regular arcs \(H\) is skew-Hermitian, so the determinant moduli have exactly the squared singular value factors used there.
For \(2^{-J}\le s<1\) the chosen index gives \(4\,2^{-j}\log 2\ge s\), and the remaining ranges follow from the constant term or \(j=0\).
Raising to \(2^J\) clears every fractional exponent.
The regular arc bounds exclude boundary poles of the rational scalar tests, so the maximum principle applies before taking the supremum over vectors.

For the polar factor \(I-S=J(C-iB)\) on regular arcs, with \(J\) now the sign matrix.
The Gram matrix has the stated commutator, whose trace against \(P^{-1}\) vanishes because \(B\) commutes with \(P^{-1}\).
The other terms cost at most \(\operatorname{tr}\Lambda+\operatorname{tr}(\Lambda^2)/4\le\sigma+\sigma^2/4\).
The exponential determinant inequality works also at a zero eigenvalue.
Adding the projection onto one least eigenvector raises that eigenvalue by one and costs at most one in the trace.
Taking square roots yields the bound \(\sqrt{\mathrm e}\) for the scaled adjugate even at repeated least eigenvalues.
The factor at zero tends to one since \(\log\det(I+\Lambda/2)\le\sigma/2\).
Unit determinant in modulus gives total absolute singular logarithm \(2E\) and \(\sigma\le2Ee^E\).
In the normal construction the two boundary moduli for \(D_j f_j\) are \(t_j\) and one, while the diagonal cofactor omitting \(f_j\) retains the factor \(D_j\) of modulus at most one.
The product at zero is \(e^{-2\mu}\).
Matching the eigenvalues in a basis of \(V\) preserves the characteristic polynomial and all comparison data needed for this version.

### The quotient and rank one comparisons

Reversing the characteristic polynomials gives the required integral numerator after multiplication by \(q\) and an integral denominator with constant term one.
An exterior eigenvalue yields an interior pole that survives every unitary numerator, forcing unbounded coefficients by the radius of convergence.
The four positive parts have combined mass at most two after division by \(b>0\).
The real part bound gives \(|H_l/(1+\sqrt\sigma H_l)|\le1/\sqrt\sigma\), hence \(|D_0t|\le3b/\sqrt\sigma\) for \(\sigma<1\).
For \(b=0\) one has \(t=0\) and can use \(D_0=1\) even if \(U\) and \(V\) are distinct.
Differentiation by columns gives \(f'=-\operatorname{tr}(\operatorname{adj}(I-S)S')\).
Multiplication by \((D_0Df)^2\) cancels the quotient denominator exactly in the germ, regardless of zero multiplicities.
The two multiplier norms in (10) follow using one factor \(D\) with the adjugate and one \(D_0\) with \(t\).
The coefficient of the differentiated kernel contributes \((1-k/m)\xi^{m-k}\) at index \(k<m\) of the test, giving the point \(\bar\xi\).
Trace pairing adds only the trace norm of the residue matrix.
One measure thus works at every length, with mass at most \(q(b+\sqrt{\mathrm e}(\sigma+3b\sqrt\sigma))\), bounded on any subsequence of bounded \(q(\sigma+b)\).
The polar and radial cost estimates reduce any failure of the respective divergences to such a subsequence.

The determinant ratio \(\xi\) in (11) is a real unit because both characteristic polynomials have real coefficients and both determinants have modulus one.
Multiplication by \(V^*\) subtracts the component \((\xi-1)v^*\) from \(w^*\).
The residual row is orthogonal to \(v\) and nonzero by positive measure, giving the squared norm identity and a shear on a plane.
Its two singular values have product one and sum of squares \(2+\sigma^2\), so \(\sigma=2\sinh E\).
Now \(r=1\) and \(\sigma+b\le\sqrt2\|A-U\|\) reduce (11) to (2).
For the negative sign \(b=2\) and the original norm tends to two, forcing \(q\to\infty\) as well.
For the two involutions the projection in \(H_0\)-orthonormal coordinates has cross term \(w_+w_-^\top/(1+h_+)\).
The squared vector and dual norms in \(K\) are \(h_+(1+h_+)\) and \(h_-(1+h_+)/(1+h)\).
Doubling the projection and multiplying by the isometry \(T_0\) gives the displacement in (12).
Either vanishing component would give \(A=U\).
Otherwise (10) of C933 v198 gives \(E\to0\) since the displacement is at most \(h\).
Thus (11) gives (12) and in turn \(qh\to\infty\).

### Sources and limits

I matched the mathematical bodies before assessment, with one final newline, to the digests in R1935 and R2472.
I checked their relevant bindings and those of R1445 against the selected decisions.
The signed finite assertion uses strict approximation, compactness in a first-order language and the discrete abelian group of indices bounded by standard multiples of the window length.
The four finite positive parts give positive definite standard parts there, and the coset and translate results yield internal traces.
Simultaneous difference closure on each enlarged window permits internal division by the least positive representative, giving congruences or singletons on the required window.
I used the existing source checks in R1935 for these representation, translate and compactness results and for the attribution of the finite gap argument.
The external proofs and the positive extension of the signed assertion were outside this review.

The source records support the total root formula, Fejér normalization and elementary matrix conventions used here.
Schur triangularization gives diagonalization for normal matrices by comparing row and column lengths successively, and applying it to the positive Gram matrix gives the singular value decomposition.
The diagonal Hadamard bound applies to the Gram matrix of a minor, with a positive scalar regularization tending to zero if singular.
The rank one determinant identity also follows by column expansion since terms using two proportional columns vanish.
I found no unresolved mathematical or source premise.
I did not recheck the separate long determinant estimates beyond their stated comparison scope, audit development history, search for priority or examine a Task completion argument.
The result gives neither a rate in (12) nor an upper bound on the denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0958_v8.md#origin) | First coefficient, costs of extra factors and the role of the common measure. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0958_v8.md#statement) | All quantifiers, (1) through (3), polynomial rank growth and the radial version. |
| [Finding](#finding) | [Analytic test](../../claims/Yin_C_G0958_v8.md#test) | Bounded analytic functions, first crossing, interval transfer, localization and (4) through (6). |
| [Finding](#finding) | [General multiplier](../../claims/Yin_C_G0958_v8.md#factor) | Residue cost, compression, all cofactors, dyadic cutoff and boundary argument in (7) through (9). |
| [Finding](#finding) | [Polar factor](../../claims/Yin_C_G0958_v8.md#polar) | Noncommuting Gram matrix, determinant comparison, least eigenvalue update and rank independence. |
| [Finding](#finding) | [Normal multiplier](../../claims/Yin_C_G0958_v8.md#normal) | Both radial directions, omitted coordinates, determinant, cofactors and trace cost. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0958_v8.md#quotient) | Integrality, poles, four positive parts, identity (10), simultaneous measure and contradiction. |
| [Finding](#finding) | [Rank one applications](../../claims/Yin_C_G0958_v8.md#rankone) | Both signs, orthogonal decomposition, singular values, two involutions, (11) and (12). |
| [Finding](#finding) | [C917 v224 proof](../../claims/Yin_C_G0917_v224.md#proof) | Order of choices and scope of the common measure argument. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0917_v224.md#kernel) | Triangular weights, convolution convention and test norm. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0917_v224.md#crossing) | Bounds through the crossing and signed window after (5). |
| [Finding](#finding) | [Sliding](../../claims/Yin_C_G0917_v224.md#sliding) | Central expression, dyadic counts and progression translation. |
| [Finding](#finding) | [Exceptions](../../claims/Yin_C_G0917_v224.md#exceptions) | Grid phases, half-open gaps, recursion and weighted bounds (8) through (11). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0917_v224.md#scales) | Period ratios, common scale, separated grids and deleted mass. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0917_v224.md#localization) | Estimates (14) through (18), aligned half mass and disjoint summation. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0917_v224.md#conclusion) | Uniform final split with the smaller bound from (4) in v8. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0917_v224.md#sources) | Signed window input and attribution of the gap estimate. |
| [Finding](#finding) | [C917 v224 decision](../../claims/Yin_C_G0917_v224.md#decision-finite-angle-moments) | Selected interval, endpoint and localization arguments. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Independent coverage of the transferred steps and underlying source checks. |
| [Finding](#finding) | [C147 v183](../../claims/Yin_C_G0147_v183.md#form) | Uniform signed assertion at fixed integral budget with strict error. |
| [Finding](#finding) | [Finite formulation](../../claims/Yin_C_G0147_v183.md#search) | Finite complex approximants and first-order compactness for the signed assertion. |
| [Finding](#finding) | [Integer data](../../claims/Yin_C_G0147_v183.md#integer) | Standard parts, internal traces and exact signed agreement. |
| [Finding](#finding) | [C147 v174](../../claims/Yin_C_G0147_v174.md#local-group) | Discrete group, coset recovery and translation interface. |
| [Finding](#finding) | [C147 v183 decision](../../claims/Yin_C_G0147_v183.md#decision-computable-moment-descriptions) | Selected signed proof and evidence. |
| [Finding](#finding) | [R1445](Yin_R_G1445_v1.md#finding) | Independent coverage of the signed formulation and internal closure. |
| [Finding](#finding) | [C933 v198 comparison](../../claims/Yin_C_G0933_v198.md#comparison) | Additional factor costs and restrictions in (8) and (9) for comparison only. |
| [Finding](#finding) | [Involution](../../claims/Yin_C_G0933_v198.md#involution) | Rational reflection, displacement, expansion, first coefficient and scope of (12) there. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v198.md#scope) | Dependence of the earlier estimate on extra factors. |
| [Finding](#finding) | [C933 v198 decision](../../claims/Yin_C_G0933_v198.md#decision-long-intervals) | Selection of the comparison and involution argument. |
| [Finding](#finding) | [R2472](Yin_R_G2472_v1.md#finding) | Independent coverage of the involution formulas and comparison limits. |
| [Finding](#finding) | [C958 v1](../../claims/Yin_C_G0958_v1.md#statement) | Two forms, integral data, involutions and cost convention. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic root formula with multiplicities in one variable. |
| [Finding](#finding) | [Sil12](../literature/Sil12/Yin_U001.md#sil12-u001) | Fejér normalization with parameter one less than the kernel length for lengths above one. |
| [Finding](#finding) | [Axl24](../literature/Axl24/readme.md#schur) | Complex finite-dimensional triangularization and multiplicities. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Theorem 1.1 with singleton blocks on a positive Gram matrix for Hadamard's inequality. |
| [Finding](#finding) | [KS20](../literature/KS20/readme.md#rank-one) | Rank one determinant lemma as attribution for the column expansion. |
| [Finding](#finding) | [S40](../../strategies/Yin_S_G0040.md#fixed-spectra) | Rational isometry question on 28 December 2026, for context only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Continuation reference in the origin only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and distinction from the unrestricted question. |
