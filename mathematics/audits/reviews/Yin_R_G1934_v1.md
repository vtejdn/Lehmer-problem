---
author: Yin
---

# Independent review of the two Mahler measure bounds in C934 v3

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T17:41 UTC I found [both assertions of C934 v3](../../claims/Yin_C_G0934_v3.md#statement) supported at their stated scope, including the nonreal bound, the characteristic polynomial application and the limitations on transfer.
Under (2) the second assertion gives \(m(P)\ge\tfrac12\log\varphi\) when a regular fibre has a root off the unit circle.
In the other case the full measure equals the measure of the leading coefficient, which can still be unrestricted.

Yin is the human author of this record.
I reviewed as a separate Codex agent outside proof development and repair, with no collaborator dialogue, development summary or author defense.
Before inspection I verified SHA-256 `61438B8455477BDCDDD4B25AA021E00EE10475156AC3FBECCB85E6FE48807CDC` on the 26,221-byte working file.
This finding covers that text before any decision append.
I read the assignment, applicable rules, contracts and allocation, then v3, the mathematical inputs including the scalar proof in v1, and the relevant source statements.
I formed first findings before consulting prior project verdicts and selection evidence, then compared the applicable bindings and checked further source passages.
The input texts themselves identify earlier source checks and credit the single-rate precedent.
I checked the scalar lemma directly before reading R1932.
There was no local mathematics erratum file.

### The scalar input

I checked the trace identity (4) for all positive indices and the scalar lemma (5) of v1 for every prime \(p\ge5\), including unreduced \(f=U/V=f^*\).
A nonzero last-variable coefficient excludes identically zero fibres off a null set by induction from the point torus.
On each remaining fibre the finite zero set is null, and Jensen bounds the log integral below by the log modulus of the leading coefficient after a monomial shift.
The bounded positive part minus this lower bound controls the fibre integral of the negative part.
Tonelli and induction give absolute integrability, and starting with nonzero integers gives nonnegativity of the total log measure.
Subtraction treats rational functions, so \(a(f)\le\log^+|f|\) gives finite cost for \(f\ne0\).

The recurrence gives integral polynomials with \(C_j(w+w^{-1})=w^j+w^{-j}\), including \(C_0=2\).
The larger modulus of the two reciprocal roots raised to power \(j\) gives (4), also for negative traces and at both repeated endpoints.
In characteristic \(p\) the highest Laurent term detects every nonzero polynomial under this substitution, so \(C_p(Y)\equiv Y^p\).
The cleared difference reduces to \(U^p V(X^p)-V^p U(X^p)=0\) modulo \(p\), even if \(V\) reduces to zero.
If the cleared difference is nonzero, its quotient by \(p\) is integral and its own log measure is at least \(\log p\).
The uncleared difference has modulus at most \(4\exp(p a(f(x))+a(f(x^p)))\) almost everywhere.
Powering preserves Haar probability, so the upper bound after clearing is \(\log4+(p+1)(m(V)+h(f))<\log p\).
The resulting identity forces \(p h(f)=h(f)\).

For nonzero \(f\) reduce to \(U_0/V_0\).
At every prime of \(V_0\) the numerator cleared by \(V_0^p\) reduces to \(U_0^p\), so cross multiplication forces \(V_0^p\mid V_0(X^p)\).
The coordinate minima and maxima add under multiplication and agree for the two polynomials, forcing a constant integer quotient.
For two lowest distinct support weights \(a<b\) in a separating order, the term of weight \((p-1)a+b\) survives with multiplicity \(p\) in the power and is absent after substitution.
Thus the denominator is a monomial times an integer, necessarily a unit since \(m(V_0)\le m(V)<\log 2\).
This covers constant denominators as well.
Continuity turns zero cost into the everywhere bound, which also holds for \(f=0\).
In v3 only \(V=1,\ p=11\) is needed, with strict threshold \(\gamma\).

### The reciprocal determinant

For each fixed base point the characteristic roots with multiplicities give the quadratic factorization even without diagonalizability there.
The two roots of each quadratic have product one, giving exactly one contribution \(g\) in (4), possibly zero.
On small disjoint circles about the distinct roots the positive minimum of the original modulus dominates a sufficiently small coefficient perturbation.
The disk counts exhaust the fixed degree, proving multiset continuity for the eigenvalues, the quadratic lifts and the regular fibres of \(P\).
In particular \(G\) is bounded and continuous.

On the full-measure open set of positivity and regularity the similarity by \(H^{1/2}\) takes the metric adjoint to the ordinary adjoint.
Normality makes the Hermitian parts commute, so each eigenspace of the first reduces the second.
Their simultaneous diagonalization gives the trace formula for \(S\).
Independently, each paired product \(\lambda_j\overline{\lambda_j}\) occurs in \(A\otimes A^*\) there.
Using a separate tensor factor per occurrence gives their sum as an eigenvalue of the integral Laurent matrix in the proof, even with repetitions.
Its monic equation holds for the rational trace in the fraction field because a nonzero cleared numerator cannot vanish almost everywhere.
Unique factorization survives inversion of the variables, so a reduced denominator prime would divide the numerator.
This proves integrality without a rational square root or a consistent labelling of eigenvalues.

The defect therefore extends as a Laurent polynomial with values \(4\sum_j(\Im\lambda_j)^2\) by continuity, including points where the metric fails.
Any nonreal eigenvalue anywhere makes it nonzero.
For \(\lambda=w+w^{-1}\) with \(w=e^{g+i\theta}\), the imaginary part is \(2\sinh(g)\sin\theta\), giving \(D\le16\sinh^2G\) by superadditivity of \(\sinh\) on nonnegative arguments.
For nonzero \(D\) the integrable lower bound from \(\log D\) and the upper bound from compactness justify integration of \(\log\sinh G\).
Since \((\log\sinh t)''=-1/\sinh^2t\), its tangent at the positive mean majorizes the function, giving (5) and hence \(\sinh m(F)\ge1/4\) by \(m(D)\ge0\).
The inverse hyperbolic sine bound exceeds \(c\) since \(1/\sqrt{17}>1/12>c\).

Assume \(0<m(F)<c\).
The real spectrum now makes \(B\) Hermitian wherever constructed.
Diagonal similarity preserves the diagonal of every polynomial, so the real convex combinations defining \(f_i\) give self-adjoint Laurent polynomials and \(h(f_i)\le2k\,m(F)<\gamma\).
The scalar bound gives \(|f_i|\le2\).
In (6) the two diagonal similarity ratios cancel exactly.
The resulting Laurent products are nonnegative by density, and each nonzero one integrates to a positive integer.
The identity \(C_k^2=2+C_{2k}\) thus permits at most four nonzero products per row.
On the regular set this bounds the row support of \(Q\) by four and its Euclidean norm per row by two.
The absolute row sum is at most four, giving the same eigenvalue bound by a maximal coordinate.
The uniform upper bound \(\operatorname{arcosh}(2)/k<b\) extends by continuity of the maximum, regardless of the condition number.
In the given \(2\times2\) example \(HA=A^*H\) and \(H>0\) for every positive integer \(q\).

### Averaged moments

The projection formula is Borel on each of finitely many eigenvalue multiplicity patterns.
The weights sum to one per coordinate, and summing the exterior weights over coordinates counts all exterior multiplicities.
Positive \(m(F)\) therefore gives a fixed coordinate with positive integrated exterior mass.
The rates lie in \((0,g_0]\) with \(g_0=2\operatorname{arcosh}(2)/k<2b\).
They may accumulate at zero.
Even powers remove both exterior signs, and the neutral lifts count twice also at \(0,\pm2\).
Consequently \(0<W\le1\) and \(V=2(1-W)\).
At every fixed integral \(\ell\ge0\) the integrands are bounded, and diagonal similarity gives the integer constant coefficient of \((C_{2\ell}(A))_{ii}\), including two at \(\ell=0\).

I checked (1) of C917 v221 on the actual measure domain.
In the small range \(g\le1/16,\ Wg\le1/32\) bounded rates justify differentiation on compact intervals.
Some interval bounded away from zero has positive mass by countable exhaustion, so the second derivative crosses \(g/16\) from an initial value at most that large.
Rounding up and taking \(\lfloor1/g\rfloor\) increments costs at most \(e^{1+2g}<4\) in curvature.
Unit second differences thus give spacing at least \(g/16\) and total span at most \(1/4\) for any twist.
With \(\epsilon=\sqrt g/4\), the enlarged interval meets at most one integer, so at most \(1+32\epsilon/g\) increments lie within \(\epsilon\) of an integer.
On each remaining block the reciprocal difference multiplier has constant real part, monotone imaginary part and modulus at most \(1/(4\epsilon)\).
Endpoints and variation cost at most \(1/\epsilon\) per block.
Even charging three blocks gives a normalized bound \(\sqrt g(20+\sqrt g)/(1-g)<32\sqrt g\).
The convolution exponential converges in variation with norm at most \(e^{2\pi V}\), and its moments cancel the exponential phase by integrality.
The average is one, forcing \(g\ge2^{-10}e^{-4\pi V}\).
Outside the small range one of the first two bounds in the minimum already holds.
For the averaged measures every entry of the minimum is at least \(2^{-10}e^{-8\pi}=2b\), contradicting the strict upper bound on \(g_0\).
No discrete spectral support or lower bound on an individual weight is needed.

### Regular fibres and rationality

The monomial shift costs zero, and width zero leaves precisely the base coefficient.
At positive width the continuous difference \(VS_P-U\) vanishes everywhere on the open regular set by full support, even where \(V=0\).
This step is essential before sampling.
All-unit fibres annihilate both tests (8).
If both tests vanish identically, then away from \(V=0\) the squared moduli have sum \(d\) and product one.
Equality of the means forces all of them to equal one, and density gives the conclusion at every regular point.
Jensen and absolute integrability then give \(m(P)=m(a_d)\).

With one off-circle witness, the chosen nonzero test makes \(E=a_0a_dVJ\) a nonzero integral Laurent polynomial.
Its nonvanishing retains only degree \(d\) fibres with nonzero roots and at least one off-circle occurrence per fibre.
Rational coefficients preserve this selection under every cyclotomic automorphism, without requiring the modulus test itself to be invariant.
For fixed \(t\) the continuous majorant of the discarded indicator has the rectangular Riemann sum limit.
It is bounded by one and tends to zero almost everywhere as \(t\) increases.
Thus the discarded proportion tends to zero.
For a continuous test the difference of the retained and full means is bounded by twice its supremum norm times that proportion.
For \(r=0\) the nonzero \(E\) retains the single point at every order.

Negative powers at torsion points still belong to \(\mathbb Z[\zeta_N]\).
Evaluation on the cycle matrix proves integrality there, and permutation of complete fibres fixes the coefficients of \(P_N\), hence makes them rational integers.
The same permutation fixes the sum of the well-defined values \(U/V\), proving (9) in the cyclotomic field without moving conjugation through an automorphism.
No inclusion of that field in the splitting field of \(P_N\) is needed.

In the latter field each of the two permuted root lists in the squared-distance calculation has squared norm \(s\).
The cross term before taking real parts is \(\sigma(\sum_j\beta_j\iota\beta_j)=\sigma(s)\).
Rationality makes every summand of the nonnegative distance zero, so the two compositions agree on generators.
The converse follows by invariance of the sum under permutations with multiplicities.
All embeddings of the splitting field have the same image.
For an embedding of \(K^+\), adjoining the roots of the same rational polynomial to its image again gives a splitting field, so the embedding extends to an automorphism of \(K\).
Centrality then fixes each image point of \(K^+\) under conjugation.
Trivial conjugation gives a totally real field.
Otherwise \(K\) has no real embedding and the fixed and anti-fixed decomposition with \(t\ne0\) gives degree two over \(K^+\).
These arguments use separability of the distinct irreducible factors and allow repetitions in the lists.

### Nonintegral roots and the limiting inequality

Every off-circle occurrence is nonzero and \(z-\beta\) fails conjugate reciprocity since \(1-\overline\beta z\) does not vanish at \(\beta\).
Its content is \(\mathfrak b^{-1}\) for \((\beta)=\mathfrak a/\mathfrak b\) in lowest terms, as seen by taking the smaller of zero and each ideal valuation.
The corrected first case of Schinzel gives the archimedean factors \((\mathrm N\mathfrak b)^{-(1-b_0)}(\mathrm N\mathfrak a)^{b_0}\) times \(\varphi^{[K:\mathbb Q]/2}\).
Multiplication by \(\mathrm N\mathfrak b\) gives positive exponent \(b_0\) on both norms and the full absolute height bound, including roots strictly inside the circle.
No lower bound beyond nonnegativity is used for unit-circle occurrences.

The product \(P_N\) has degree \(dL_N\) and retains all leading coefficients.
A primitive factor \(p_\nu\) contributes \(e_\nu\deg p_\nu\) occurrences of height \(m(p_\nu)/\deg p_\nu\).
Thus the sum of the fibre measures equals the sum of these heights plus \(\log|c_N|\ge0\), with the latter term accounting for integer content.
The leading coefficients in the primitive factors include the finite places even if a single specialized polynomial has nonintegral roots.
There is no assertion of a height lower bound on each individual fibre measure.
Counting at least \(L_N\) off-circle occurrences, including coincidences across fibres, gives (10) after summing and costs no factor of \(d\) in the mean per fibre.

For fixed \(T\) the continuous truncation on the full product gives a continuous base majorant, including at identically zero fibres.
The retained means therefore give an upper bound on the untruncated limsup by its integral.
Subtracting the truncated logs from the stated constant gives nonnegative functions increasing to the constant minus the log modulus.
Monotone convergence and the earlier integrability check give (3) in the stated order of limits.
No convergence of singular grid means or uniformity in a varying polynomial is assumed.

### Consequences and limits

For the ordinary characteristic polynomial, normality in any almost everywhere positive definite rational Hermitian metric gives \(S_P=\operatorname{tr}(AA^\dagger)\) by the same similarity and simultaneous diagonalization.
The square root is needed only pointwise.
Clearing the rational trace gives one pair \(U,V\) over the integral Laurent ring, and deleting a common power of \(z\) removes only zero summands.
The monic residual polynomial has leading coefficient one, including the constant case.
The reciprocal proof uses diagonal similarity also for the individual diagonals and opposite entries, so its hypothesis remains in force.

For the quartic the trace equation is \(y^2-y-3=0\).
The larger solution exceeds two and the smaller lies strictly between the endpoints, giving total squared modulus \(y_+^2-2+2=(7+\sqrt{13})/2\).
Cyclotomic padding adds an integer, leaving (2) impossible on the point torus.
This obstruction concerns the roots themselves and does not exclude a representation of their traces.
In C228 the sharp bound uses ordinary normality and unimodularity, while the rational metric obstruction restricts to a single mixed irreducible factor with coprime complement.

The determinant argument keeps the full determinant and uses one coordinate only after proving visibility.
The grid argument keeps the entire integer product.
Scaling by an integer of modulus greater than one changes the measure without changing \(S_P\), and \((z-1)a_d(X)\) leaves \(m(a_d)\) arbitrary.
The comparison in C910 v16 concerns rational affine observations of deficient rank, with no inference of arithmetic recovery from \(S_P\).
A transfer along a subsequence of a given shrinking sequence requires that for every cutoff and every \(\delta>0\) some later term admit an eligible image of total measure in \((0,\delta)\).
Its negation is a cutoff and a positive threshold excluding all such images on that tail.
The proved constants exclude them at every index for (1) and the off-circle case of (3).
The all-unit case still needs control of the leading coefficient.
Neither the obstruction nor failure of such a transfer decides either unrestricted alternative.

### Source and review scope

I found the source support adequate for the mathematical uses below.
I checked the [self-adjoint resolution in Tro22](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) in the Caltech PDF text, the cited Hungerford statements on rendered pages, the measure-theory statements in Tao11, and Schinzel's printed theorem and corrected exponents on the journal scans.
For product integration the unsigned Tonelli statement applies to each Borel part separately.
I used the recorded disk, Jensen, Chebyshev and absolute height conventions at the indicated scopes.
The height application uses Smy08's primitive normalization and avoids the height issue recorded in Den09.
These checks accept external statements and check their applications without independently auditing the original proofs.

After the v1 decision append I confirmed that its first 18,666 bytes still matched the SHA-256 in R1932.
The first 12,982 bytes of v221 likewise matched the digest in R1927.
R1932 corroborates the scalar check only at its own version.
R1927 covers the arbitrary positive rate estimate, while R1453 covers its single-rate precedent.
The earlier grid review concerns one orbit.
I checked the new averaging, union of orbits and field argument here.
The review establishes no priority claim, proof-assistant verification, adoption decision or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v3.md#statement) | Both sufficient conditions, independent variables, full Haar normalization, multiplicities and the point torus. |
| [Finding](#finding) | [Reciprocal determinant](../../claims/Yin_C_G0934_v3.md#matrix) | Diagonal metric, exact constants in (1), any nonreal witness and the nonsymmetric example. |
| [Finding](#finding) | [Laurent polynomial](../../claims/Yin_C_G0934_v3.md#roots) | Nonzero end coefficients, monomial shift, nonmonic fibres and width zero. |
| [Finding](#finding) | [Root sum](../../claims/Yin_C_G0934_v3.md#root-sum) | Regular points, one rational expression in (2), (3), the leading coefficient alternative and determinant scope. |
| [Finding](#finding) | [Matrix proof](../../claims/Yin_C_G0934_v3.md#proof) | Integrability, reciprocal factors, (4), root continuity at collisions and exceptional points. |
| [Finding](#finding) | [Nonreal spectrum](../../claims/Yin_C_G0934_v3.md#defect) | Similarity, rational trace, tensor eigenvalue, Laurent integrality, continuity, logarithms and (5). |
| [Finding](#finding) | [Opposite entries](../../claims/Yin_C_G0934_v3.md#opposite) | Scalar threshold, diagonal preservation, (6), row support, eigenvalue bound and strict rounding in (7). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0934_v3.md#moments) | Measurable weights, visibility, all integral moments, both signs, doubled lifts, masses and contradiction. |
| [Finding](#finding) | [Polynomial proof](../../claims/Yin_C_G0934_v3.md#polynomial-proof) | Whole product over a union of orbits and the complete argument through the limit. |
| [Finding](#finding) | [Regular set](../../claims/Yin_C_G0934_v3.md#regular) | Extension of (2), both tests (8), exceptional set, Galois stability, density and retained means. |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_G0934_v3.md#conjugation) | Integer product, rationality (9), both directions of centrality, embeddings and field alternatives. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0934_v3.md#heights) | Corrected linear case, nonintegral roots, content, primitive factors, multiplicities and (10). |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0934_v3.md#limit) | Continuous majorants, order of limits, singular fibres and direction of the limsup inequality. |
| [Finding](#finding) | [Characteristic polynomial](../../claims/Yin_C_G0934_v3.md#characteristic) | Normality in a general rational metric, removal of zero roots, monicity and constant residual. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0934_v3.md#obstruction) | Quartic computation, cyclotomic padding, comparisons, full arithmetic input and residual measure. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0934_v3.md#origin) | Roles of the scalar, moment and grid arguments and external statements, without a priority determination. |
| [Finding](#finding) | [Hermitian setting](../../claims/Yin_C_G0934_v1.md#statement) | Involution, variables and normalization for the extension. |
| [Finding](#finding) | [Earlier determinant](../../claims/Yin_C_G0934_v1.md#pencil) | Comparison only with the integral Hermitian case at unit leading coefficient. |
| [Finding](#finding) | [Scalar lemma](../../claims/Yin_C_G0934_v1.md#scalar) | Direct check of integrability, recurrence, (4), all hypotheses of (5), clearing and strict bound. |
| [Finding](#finding) | [Scalar identity](../../claims/Yin_C_G0934_v1.md#identity) | Direct check of the zero case, divisibility, support and denominator arguments and everywhere conclusion. |
| [Finding](#finding) | [Second constant](../../claims/Yin_C_G0934_v1.md#alternative) | Values of the rate, integer cutoff and threshold only. |
| [Finding](#finding) | [v1 selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Appended selection of unchanged scalar proof and R1932. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent scalar and identity coverage consulted after direct inspection, with the original constant as comparison. |
| [Finding](#finding) | [Positive rates](../../claims/Yin_C_G0917_v221.md#statement) | Exact minimum in (1), arbitrary positive rates and every nonnegative moment. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v221.md#curvature) | Crossing, interval length, all twists, convolution and constants for general measures. |
| [Finding](#finding) | [Spectral construction](../../claims/Yin_C_G0917_v221.md#spectral) | Even trace powers, positive weights and coincident lifts only. |
| [Finding](#finding) | [Moment selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | Positive distribution estimate and its review only. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent coverage of (1), (4) and the spectral weights, including GK91 method attribution. |
| [Finding](#finding) | [Single rate](../../claims/Yin_C_G0147_v186.md#gap) | Increment, variation and convolution precedent only. |
| [Finding](#finding) | [Single-rate selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Selection of the earlier estimate and review. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent single-rate coverage only. |
| [Finding](#finding) | [Earlier grid](../../claims/Yin_C_G0345_v156.md#grid) | Single-orbit heights and upper truncation as precedent only. |
| [Finding](#finding) | [Grid selection](../../claims/Yin_C_G0345_v156.md#decision-monic-fiber-mahler-gap-reviewed) | Selection of the grid comparison and review. |
| [Finding](#finding) | [R562 v156](Yin_R_G0562_v156.md#monic-fiber-mahler-gap) | Independent single-orbit and truncation checks at the earlier scope. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, Haar probability, monomials and the one-variable root formula. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | The disputed degree normalization is excluded. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with monomials removed and zeros on the circle. |
| [Finding](#finding) | [Disk counts](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict boundary comparison with multiplicities. |
| [Finding](#finding) | [First-kind convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1 under \(C_j(Y)=2T_j(Y/2)\), attribution only. |
| [Finding](#finding) | [Tro22](../../literature/references.bib) | [Caltech ACM 204, Notation, PDF p. 12](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=12) for Hermitian spectral resolution and positive square roots. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative Borel functions on finite product spaces. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, decay of the integral of the exceptional-set majorants. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44, p. 107, increasing differences from the uniform upper bound. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and primitive irreducibles over the fraction field. |
| [Finding](#finding) | [Polynomial rings](../../literature/pdf/Hun74.pdf#page=190) | III.6.14, unique factorization before Laurent localization. |
| [Finding](#finding) | [Root action](../../literature/pdf/Hun74.pdf#page=270) | V.2.2, p. 244, automorphisms preserving roots. |
| [Finding](#finding) | [Fixed field](../../literature/pdf/Hun74.pdf#page=271) | V.2.4, p. 245, fixed field of the full Galois group. |
| [Finding](#finding) | [Extension](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, pp. 260–261, extending the identification with the image of the fixed subfield. |
| [Finding](#finding) | [Splitting fields](../../literature/pdf/Hun74.pdf#page=288) | V.3.11, pp. 262–263, separable irreducible factors for both full groups. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | Prior Hun74 primitive factorization check only. |
| [Finding](#finding) | [R1661](Yin_R_G1661_v1.md#sources-prior-coverage-and-decision-scope) | Prior Hun74 checks on roots of unity and fixed fields. |
| [Finding](#finding) | [R1779](Yin_R_G1779_v1.md#source-completeness-and-scope) | Prior Hun74 extension check only. |
| [Finding](#finding) | [Field convention](../literature/Sch75/Yin_U001.md#sch75-self-inversive) | CM fields and coefficientwise conjugate reciprocity. |
| [Finding](#finding) | [Corrected theorem](../literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, first case, all embeddings and both ideal exponents. |
| [Finding](#finding) | [Linear height](../literature/Sch73/Yin_U001.md#linear-height) | Exact degree-one specialization, denominator ideal and field-normalized inequality. |
| [Finding](#finding) | [Sch73 hypothesis](../../literature/pdf/Sch73.pdf#page=1) | Printed p. 385, field, conjugation, leading coefficient and nonzero constant. |
| [Finding](#finding) | [Sch73 bound](../../literature/pdf/Sch73.pdf#page=2) | Printed p. 386, equation (2), first row with corrections below. |
| [Finding](#finding) | [Sch75 correction](../../literature/pdf/Sch75--published.pdf#page=2) | Corrigenda, p. 331, exponents \(1/2\pm1/(2\sqrt5)\). |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, extension invariance, finite places and degree normalization. |
| [Finding](#finding) | [Normal comparison](../../claims/Yin_C_G0228_v1.md#normal-integral-gap) | Sharp ordinary unimodular bound only. |
| [Finding](#finding) | [Mixed roots](../../claims/Yin_C_G0228_v1.md#mixed-conjugate-normal-obstruction) | Single mixed factor and coprime complement for a rational metric, comparison only. |
| [Finding](#finding) | [Normal selection](../../claims/Yin_C_G0228_v1.md#decision-complete-retained-proof-adoption) | Scope and relationship of the comparison. |
| [Finding](#finding) | [R514](Yin_R_G0514_v1.md#current-normal-obstruction-finding) | Self-review of the two comparison statements only. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal input and degree-preserving hypotheses only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational affine rank and denominator limitation only. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Comparison scope and selection of R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the deficient-rank comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and scope of this intermediate review. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the unrestricted alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC independent variables, complete arithmetic input and transfer question. |
