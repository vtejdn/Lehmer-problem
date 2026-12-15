---
author: Yin
---

# Independent review of the positive spectral moment gap in C934 v4

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:00 UTC I found the full [theorem](../../claims/Yin_C_G0934_v4.md#statement), [matrix consequences](../../claims/Yin_C_G0934_v4.md#matrix) and [comparison lemma](../../claims/Yin_C_G0934_v4.md#comparison) supported under their stated hypotheses.
The moment and matrix gaps are uniform in the number of variables, exponents, matrix size and distribution of positive weights at fixed mean budget.
The comparison threshold in (5) depends only on the height bound.
The proof gives no numerical value for the gap.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
Before inspecting v4 I verified SHA-256 `97A00314F151BEF78E687EB958FA65ED3A9C59E8780F749670A3AF43214E02A1` on the 19,365-byte working file.
This finding covers those bytes before any assessment append.
I read the assignment, applicable rules, contracts and allocation, then the candidate, mathematical inputs and source statements.
The candidate itself points to R1473 and R1445.
I formed my first findings before reading the earlier project verdicts, selections and review bindings, then compared their scopes and checked further source passages.
No local mathematics erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

The explicit anchor on line 106 and the heading on line 107 of the fixed input both generate `#one-variable` for the repository checker.
They identify the same proof, so the binding uses the unique enclosing `#comparison` and specifies the entire subsection by its anchor and lines 106–144.

### Uniform comparison

In v1 the induction on the number of variables starts with a nonzero constant.
Outside a null set a nonvanishing leading coefficient leaves only finitely many zeros in the last circle.
After a monomial shift, Jensen bounds the fibre mean below by the log modulus of that coefficient, including for boundary roots.
The bounded positive part minus this lower bound controls the fibre integral of the negative part.
Tonelli and induction give absolute integrability, nonnegative mean for integral polynomials and integrable log modulus for nonzero rational functions by subtraction.
Thus both the pair identity and division off the null set in (5) are legitimate, including for common zeros.

I checked the current proof of C147 v199 (2) through the exact relation.
The exponential of the analytic Poisson integral has positive constant term \(e^h\) and real coefficients by evenness.
Reflection of interior roots and the \(L^2\) logarithm series for circle roots give the two disk bounds, hence combined coefficient energy at most two by circle orthogonality.
At the first surviving order the nonzero integer coefficient of the numerator is divided by the constant term of the analytic denominator, giving modulus at least \(c=e^{-H}\), regardless of the initial order.
For rounding mesh \(q=c/4\), the variance and fourth moment bounds give the two entropy estimates using \(J^2\le4Z^2/q^2\) and \(J^2\le16Z^4/q^4\), respectively.
In the latter estimate \(v^2\log(1+1/v)\le v\) for \(v>0\), and zero variance costs nothing.
The digit bound precedes the small energy tolerance.
Polynomial growth of the repeated sumsets gives a shift set of bounded cardinality before each smaller cutoff is chosen.
The disjoint bands then give total energy at most \(\epsilon\) in one band.
Outside \(S+\Lambda\) the rounded entropy costs at most \(C_{q,M}\epsilon |S|\), and inside it costs at most \(3|S|(\log M+C_q)/2\).
Their sum is strictly below the input entropy.
Restoring both tails after a collision costs at most \(4M|S|t_{j+1}<c/2\) per coefficient in addition to the rounding error at most \(q\).
Separation forces the exact relation, and neither difference can vanish alone.
This gives a presentation of bounded integer length with no bound on its exponents or need to cancel common factors.

The current complete v199 has SHA-256 `560FADFB4EB326DFCCCF87FC25F4312BFC6F3F95BCBB0CB4D25E9C06F3B6495A`, as in R1553.
Its pre-assessment text did not reproduce R1473's candidate digest.
I compared the mathematics with R1473, R1553 through tail restoration only, and the direct checks in R1801 and R1806.
My conclusion for (2) of v199 rests on the present argument through the nonzero pair, without assuming historical byte identity.

For (6), away from the denominator zeros the positive difference is \(|A_j|(1-1/t)\) when \(t=|U_j/V_j|>1\).
Here \(|A_j|\le L\), and the open violation set survives deletion of the finite exceptional sets.
A common monomial preserves the height and quotient.
Bounded integer length fixes the two coefficient lists on a subsequence.
The diagonal selection stabilizes each relation, and finite generation makes every sufficiently late image annihilate the entire eventual relation subgroup.
One can therefore fix a single point \(y\) with \(f(y)>0\) on one such image before choosing \(M\).
Every surviving frequency of the fixed kernel then has phase one on all sufficiently late integrations.
The constant coefficient is at least \((2M+1)^{-s}\) by the central binomial bound in each coordinate.
The kernel peaks only at \(y\), so the exponential bound off its neighborhood leaves at least half that polynomial lower bound for the neighborhood's preimage for fixed large \(M\).
This contradicts (6) even for unbounded presentation exponents, including repeated exponents between the lists and constant maps.

The negation of (5) would require a fixed height cutoff and strictly violating pairs with excess tending to zero, possibly in varying dimensions.
The one-variable threshold at \(H_0+1\) is chosen once.
For each fixed pair in each fixed finite dimension, the nonzero exponent differences give nonzero polynomials in \(k\), ensuring eventual separation.
For any fixed relation bound there are only finitely many vectors to exclude in that dimension.
For large \(k\), a nonzero integer multiple of \(l(k)>k^{r+1}\) cannot cancel a combination of the powers \(k^i\), \(0\le i<r\), with coefficients under that bound.
With last coordinate zero the same polynomial test applies.
Jensen in the independent variable gives \(m(U+YV)=h(U,V)\).
First hold \(k\) fixed for the specialization \((1,l)\) to choose the error below \(1/k\), then apply Lawton to the fixed original pencil along the chosen diagonal.
All relevant limiting multiplicative measures are positive, so taking logarithms is continuous.
Together with the denominator limit this gives both the eventual height bound and the strict excess bound.
Zero excess passes to the limit, and a strict violation anywhere would persist on an open set of positive measure off the null denominator set.
The point torus uses constants and the one-variable denominator is unchanged.
No specialization rate uniform in dimension or in the pair is used.

### The first crossing and the common measure

Intersecting countably many full-measure sets gives all identities (1) simultaneously.
Setwise measurability suffices by simple approximation for bounded moments and monotone approximation for the positive exponential integrands.
For disjoint Borel sets the partial sums for \(\rho_x\) are dominated by \(W(x)\), so dominated convergence gives countable additivity after averaging.
Summing absolute values over finite partitions gives variation at most \(B\).
The averaged positive measure has mass at most \(B\).
The bound \(F_n\le |q_n|+W\) gives finiteness at each integer, and monotonicity gives finiteness between them.
Convexity follows by integrating the pointwise inequality.
Positive mass on \((0,\infty)\) implies positive mass on some \([1/m,\infty)\) for that input and forces \(\mu>0\).
Thus \(F\) diverges and \(1\le N<\infty\), even if both the mass and the witnessing cutoff tend to zero across inputs.

At the preceding index \(N-1\) the complex neutral error has modulus at most \(W\).
Adding \(2W+1\) gives the claimed two bounds on \(|V|\), in particular a lower bound of one and \(\int |V|\le R+3B+1\).
At \(J=N+D_0\), \(F(J)>R>B\) excludes \(U=0\).
The two ratios of exponential terms from index \(N-1\) to \(J\) are \(e^{\pm(D_0+1)u}\), both at most \(e^{(D_0+1)g}\).
Only the logarithm of this majorant is integrated.
Consequently \(E\le\sqrt\mu+\mu\) and eventually \(h\le\log(R+3B+1)+1\).
This applies (5) to two integral Laurent polynomials from the same input without any estimate on \(N\mu\) or on the overshoot.
Integrating \(F_J\le |V|+W\) now gives \(F(J)\le R+4B+1=C\).

Haar integration extracts the integer constant coefficient, so (8) holds by monotonicity and the neutral variation bound.
For each \(u>0\) the geometric expansions give a probability with moments \(e^{-|k|u}\).
The density is Borel in both variables, and its possible concentration as \(u\downarrow0\) does not change its mass.
The added kernel has variation at most \(1+e^{Ju}\), integrable against the averaged positive measure with integral at most \(F(0)/2+F(J)\).
This justifies integration on Borel sets and of all the required moments without uniform convergence of the series in \(u\).
The shifted term contributes \(e^{Ju-|n-J|u}=e^{nu}\) throughout \(0\le n\le J\), including both endpoints.
Adding the averaged neutral measure gives a single measure of variation at most \(2C+B\).

### Signed intervals and the limit

I checked the signed implication of C147 v183 and its use of v174.
Strict error on a finite window permits atomic approximation in each of four positive parts.
The two-sorted first-order schemes admit the compactness argument with an extra constant above all standard numerals if no numeral works.
On the external cut every finite tuple and its differences lie in one standard multiple of the offending length.
Bounded integer entries are standard, and standard parts of the four Gram forms preserve positivity, first for rational complex coefficients and then by density.
Bochner's theorem applies on this discrete abelian group without a countability restriction.
The four measures give a Fourier–Stieltjes norm at most four times the integer budget.
San20 gives a finite integral coset expression, since integer coefficients of finite absolute sum have finite support.
The translate lemma recovers generating cosets by finite Boolean operations on translates of level sets, preserving internal representatives on the cut.
For a nonzero subgroup the least positive representative at most a given positive witness lies in the cut.
Simultaneous difference closure on every fixed enlarged window permits internal division by that representative and repeated addition there, giving precisely its multiples.
The zero subgroup contributes a singleton.
The standard finite expression therefore gives the required simultaneous shorter-window agreement, contradicting the countermodel.
Only existence of a uniform signed bound is needed here.

Multiplication by \(z^y\) preserves variation and gives \(a_{y+j}\) on the full bilateral window, with error zero strictly below \(1/K\).
Translation preserves the form of both kinds of indicators.
For the fixed budget \(\lceil2C+B\rceil\), \(K\) is fixed before \(L\) grows.
Each class count differs from \((2L+1)/p\) by at most one, and a singleton contributes at most once.
This gives the first bound of (9) independently of the descriptions at other centers.
Only the two endpoint entries change in the sum at each step, giving the second bound.

Since \(2KL\le D_0\) eventually, every long window from center \(KL\) through \(N+KL\) fits.
The early chord error is at most \(C(K+1)L/J=o(1)\) since \(J\ge D_0\).
The last short window begins at \(N+(K-1)L\).
Thus the real averages start below \(4B\) and finish above \(6B\) eventually.
A finite product of the compact countable reciprocal set including zero and finite coefficient sets is compact and countable, as is its image \(\mathcal D_K\).
At the first crossing of a fixed omitted value in \((4B,6B)\), its distance to \(\mathcal D_K\) is at most \((K^2+2(C+B))/(2L+1)\), contradicting positive distance.
This proves (2) with no comparison between \(N\) and \(L\).

### Matrix and determinant

On the torus the rational involution evaluates to conjugate transpose away from the null pole sets.
For \(H=S^*S>0\), the identity \(A^*H=HA\) gives \((SAS^{-1})^*=SAS^{-1}\).
The distinct eigenspaces are orthogonal in the original metric and \(w_\lambda=\|E_\lambda v\|_H^2\).
Disjoint small disks about distinct characteristic roots retain their counts under coefficient perturbation by the strict boundary inequality in v3.
Since the roots are real, ordering is continuous there even at collisions.
On each equality pattern the displayed polynomial in \(A\) acts as one on the selected eigenspace and zero on each other one.
It is Borel there, including the empty product for a single eigenvalue.
The quadratic lifts can be chosen by the real quadratic formula with imaginary square root inside \([-2,2]\), so the finite atomic families are setwise measurable.
A largest coordinate of an eigenvector bounds its eigenvalue modulus by the sum of absolute entries.
With \(\log^+0=0\), the positive part of the logarithm of that sum is bounded by \(2\log d\) plus the sum of the entrywise positive logarithms, with zero entries contributing zero.
Since \(a(t)\le\log^+|t|\), this gives \(G\in L^1\) before choosing any \(D\).

The trace recurrence gives integral polynomials and \(C_j(w+w^{-1})=w^j+w^{-j}\) by induction.
Condition (3) thus gives the entire Laurent polynomial at every even index, including \(q_0=2v^*Hv\).
For either sign of an exterior eigenvalue the squares of the two reciprocal roots are \(e^{\pm 2a(\lambda)}\).
The neutral squares contribute twice even when coincident at \(0,\pm2\).
The masses are bounded by \(v^*Hv\) and \(2v^*Hv\), respectively.
Continuity extends nonnegativity of the Laurent polynomial \(W=2v^*Hv\) everywhere.
Its mean is at most \(2B_0\), and the squared norm of the expanding projection is exactly the positive mass.
The hypothesis makes its integral strictly positive, giving the factor \(1/2\) for \(g=2G\).

The leading and constant coefficients in \(z\) are both \(D\), so \(P\ne0\).
Absolute log integrability permits taking the independent \(z\) integral first.
Each quadratic contributes \(a(\lambda)\) once per eigenvalue multiplicity, and the common scalar contributes \(m(D)\) once.
The nonnegative sum dominates the maximum with no division by matrix size.
On the full-measure spanning set any nonzero expanding subspace sees some spanning vector.
A finite union then gives one fixed vector on a positive-measure subset whenever expansion has positive measure.
Otherwise the entire excess vanishes.
For integral \(A,H\) the coordinate moments are integral and their order-zero means are precisely the diagonal means.

### Source scope and the original question

I accept the external statements at the indicated scopes without a new audit of the original proofs.
Bin22's local unit states the real symmetric case.
I checked the complex Hermitian decomposition directly in the lecture, §1, p. 1.
The initial 18,666 bytes of v1 and 26,221 bytes of v3 match the respective digests in R1932 and R1934.
I used Den09's Haar normalization and Theorem 14, including polynomials with zeros, excluding its disputed normalized-height sentence.
In [IL13, published p. 759](https://dms.umontreal.ca/~mlalin/Boyd-Lawton-gen-fv.pdf#page=1) the abstract describes the maximum extension and Theorem 1.1 states the ordinary specialization limit.
The comparison is accurate at that introductory scope.
The argument uses the ordinary theorem as recorded in Den09, without invoking the generalized theorem or auditing Lawton’s original proof.

For the trace form in C227 the constant basis vector already has squared length equal to the degree.
Scaling a metric can destroy integrality even in order zero.
The rank test of C910 v16 concerns deficient rational affine observations at its specified reciprocal inputs.
In v4 the full Laurent integrality of \(W,q_{N-1},q_J\) is essential for the comparison argument.
Constant coefficients alone would not justify that use or establish recovery of an original polynomial.

A failure of (2) would require a fixed budget and visible systems with mean upper rates tending to zero.
The proof excludes exactly this possibility.
To use the result against a hypothetical shrinking polynomial sequence one still needs a transfer retaining the full arithmetic input, positive visibility, a common budget and vanishing mean upper rates.
Failure of such a transfer would not produce integer polynomials with positive total log measures tending to zero.
Neither alternative of the unrestricted contract is settled here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v4.md#statement) | All hypotheses in (1), positive averaged mass, conclusion (2), and uniformity for arbitrary finite dimension including zero. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0934_v4.md#matrix) | The rational metric, all moments in (3), visibility, the rate bound, (4), spanning families and coordinate vectors. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0934_v4.md#comparison) | Pair height, integrability, both implications concerning zero excess and precisely the uniform threshold in (5). |
| [Finding](#finding) | [One-variable proof of (5)](../../claims/Yin_C_G0934_v4.md#comparison) | The entire [one-variable subsection](../../claims/Yin_C_G0934_v4.md#one-variable) on lines 106–144 of the hashed input, including common shifts, (6), fixed coefficient lists, eventual relations, phases and the lower bound for the neighborhood mass. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0934_v4.md#specialization) | Nonzero specializations, both Lawton limits, the independent variable, the diagonal choice, strict threshold and every dimension. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0934_v4.md#crossing) | Finiteness, divergence, index choice, both inequalities for the denominator, uniform height, small excess and (7). |
| [Finding](#finding) | [Integer interval](../../claims/Yin_C_G0934_v4.md#interval) | Constant coefficients, (8), countable additivity, the Poisson moments, total variation and the exact translated signed window. |
| [Finding](#finding) | [Moving averages](../../claims/Yin_C_G0934_v4.md#averages) | Compact countable set, both estimates in (9), all centers, floors, endpoint bounds and contradiction at the first omitted value crossed. |
| [Finding](#finding) | [Spectral argument](../../claims/Yin_C_G0934_v4.md#spectral) | Similarity, measurable projections and measures, integrability, doubled rates, weights, determinant multiplicities and spanning alternative. |
| [Finding](#finding) | [Inputs and transfer](../../claims/Yin_C_G0934_v4.md#scope) | Provenance, prior review limits, the published IL13 comparison on p. 759, trace metric, arithmetic observation and remaining transfer. |
| [Finding](#finding) | [C147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | The identity and (2) for arbitrary nonzero integral pairs with bounded height, including unreduced presentations. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization, real coefficients, energy two and first surviving integer coefficient. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | The variance and fourth moment bounds, zero variance and the parameter order in (4)–(5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform size in (6), cutoff recursion (7) and the band of small energy. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy deficit, restored tails, both nonzero differences and the length bound independent of exponent locations. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the proof of (2) and R1473 only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent check through the short presentation, compared at the mathematical passages without assuming identical historical bytes. |
| [Finding](#finding) | [R1553](Yin_R_G1553_v1.md#finding) | Current full v199 digest and independent check of lines 47–119 ending before separation. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Direct check of v199 through the exact relation and the earlier digest limitation. |
| [Finding](#finding) | [R1806](Yin_R_G1806_v1.md#finding) | Independent comparison of the present pair estimate and argument through the restored relation. |
| [Finding](#finding) | [C147 v183 signed statement](../../claims/Yin_C_G0147_v183.md#form) | One uniform integer bound at each integer variation budget, strict tolerance and the number, coefficients and agreement of terms. |
| [Finding](#finding) | [Finite formulation](../../claims/Yin_C_G0147_v183.md#search) | Atomic lists for the four positive parts, first-order schemes, existence of a uniform signed numeral and ordinary interpretation. |
| [Finding](#finding) | [Integer data](../../claims/Yin_C_G0147_v183.md#integer) | Gram limits, external group, internal cosets, induction on windows, size and simultaneous agreement in the signed case. |
| [Finding](#finding) | [Signed selection](../../claims/Yin_C_G0147_v183.md#decision-computable-moment-descriptions) | The signed finite assertion and its selected review, excluding the positive extension and rational applications. |
| [Finding](#finding) | [C147 v174 local group](../../claims/Yin_C_G0147_v174.md#local-group) | Integer transforms, recovery by translates, trace of intersections and divisibility in bounded windows. |
| [Finding](#finding) | [Local group selection](../../claims/Yin_C_G0147_v174.md#decision-bounded-norm-pisot-gap) | Selection of the group argument and the two earlier findings only. |
| [Finding](#finding) | [R1445](Yin_R_G1445_v1.md#finding) | Independent coverage of the signed part of v183 and the group interface with v174. |
| [Finding](#finding) | [R1428](Yin_R_G1428_v1.md#finding) | Independent v174 check of the discrete group, translate algebra and simultaneous closure. |
| [Finding](#finding) | [R1429](Yin_R_G1429_v1.md#finding) | Second independent v174 check of coset recovery and arithmetic on each bounded window. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Independent check of the signed v183 input, source scopes and comparison with the interval method in C917 v224. |
| [Finding](#finding) | [C934 v1 scalar proof](../../claims/Yin_C_G0934_v1.md#scalar) | Null sets, logarithmic integrability, nonnegative integral-polynomial measure, trace recurrence and reciprocal quadratic formula only. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Selection of the scalar passage and R1932. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent coverage of the unchanged scalar passage and the cited Jensen, Lawton and Hermitian statements. |
| [Finding](#finding) | [C934 v3 root continuity](../../claims/Yin_C_G0934_v3.md#proof) | Disjoint disks, strict boundary comparison and preservation of the multiset with multiplicities for fixed degree. |
| [Finding](#finding) | [Earlier averaged moments](../../claims/Yin_C_G0934_v3.md#moments) | Borel strata, projection weights and averaging as a precedent only. |
| [Finding](#finding) | [Continuity selection](../../claims/Yin_C_G0934_v3.md#decision-diagonal-and-root-sum) | Selection of the root continuity argument and R1934. |
| [Finding](#finding) | [R1934](Yin_R_G1934_v1.md#finding) | Independent coverage of the unchanged root argument and the limited comparison with diagonal weights. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms, monomial invariance and one-variable root formula, including boundary zeros. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | The normalized Weil height sentence is excluded from all calculations. |
| [Finding](#finding) | [Den09 introduction](../../literature/pdf/Den09.pdf#page=1) | Direct reading of arXiv:0905.0604v1, §1, p. 1, for the integral and exponential conventions. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with zeros at the center removed by monomials. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading factor, multiplicities and unnormalized total logarithm. |
| [Finding](#finding) | [Lawton statement](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials including zeros and the supremum norm of integral relations. |
| [Finding](#finding) | [Den09 inspection limits](../literature/Den09/Yin_U002.md#den09-u002) | Reported theorem and preprint scope only, with the separate determinant objections excluded. |
| [Finding](#finding) | [Lawton in Den09](../../literature/pdf/Den09.pdf#page=12) | Direct check of arXiv:0905.0604v1, §3, p. 12, Theorem 14 and its multiplicative limit. |
| [Finding](#finding) | [Real spectral statement](../literature/Bin22/Yin_U001.md#bin22-u001) | The recorded symmetric case and the source locator for the complex case. |
| [Finding](#finding) | [Hermitian spectral theorem](../../literature/pdf/Bin22.pdf#page=1) | Direct check of the lecture dated 27 October 2022, §1, p. 1, unitary diagonalization and real eigenvalues. |
| [Finding](#finding) | [Disk counts](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, pp. 83–84, strict boundary comparison counting all multiplicities. |
| [Finding](#finding) | [Trace convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, the first-kind normalization only. |
| [Finding](#finding) | [Poisson attribution](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk probability and harmonic polynomial reproduction on pp. 12–15 for comparison with the local geometric calculation. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Author preliminary version, Theorem 1.4.44, p. 107, approximation of the positive moment integrands. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, complex measures averaged under integrable bounds. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative parts on finite Borel product spaces. |
| [Finding](#finding) | [Fubini](../../literature/pdf/Tao11--author-preliminary.pdf#page=220) | Theorem 1.7.21, pp. 204–205, absolutely integrable logarithms on completed probability spaces. |
| [Finding](#finding) | [First-order logic](../literature/Mar10/Yin_U001.md#logic) | Theorems 2.2 and 2.4, pp. 16–17, completeness and compactness with an added constant. |
| [Finding](#finding) | [Positive definite representation](../literature/Tao09/readme.md#positive-definite-attribution) | Section 4, Theorem 57, checked against the retained HTML for all locally compact abelian groups. |
| [Finding](#finding) | [Integer transforms](../literature/San20/Yin_U001.md#fourier-stieltjes) | Published §12, (12.2) and Corollary 12.4, finite integral coset expression on a discrete abelian group. |
| [Finding](#finding) | [San20 edition](../literature/San20/readme.md#arxiv-v5) | Preprint and publication identity for the same representation. |
| [Finding](#finding) | [San20 preprint](../../literature/pdf/San20--arxiv-v5.pdf#page=50) | Direct comparison of §12, pp. 50–52, Fourier–Stieltjes norm, (12.2) and Corollary 12.4. |
| [Finding](#finding) | [Translate lemma](../literature/Sch70/Yin_U001.md#translate-algebra) | Lemma 1.2, p. 805, generating cosets belonging to the Boolean algebra of translates. |
| [Finding](#finding) | [Group formulation](../literature/Daw22/Yin_U001.md#internal-subgroups) | Definition 3.1 and Theorem 3.2, p. 4, two-sided translates in the abelian specialization. |
| [Finding](#finding) | [C917 v221](../../claims/Yin_C_G0917_v221.md#spectral) | Spectral weights and even trace powers as precedent only. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Earlier review of the squared weights and coincident lifts, used for comparison only. |
| [Finding](#finding) | [C917 v224 Poisson calculation](../../claims/Yin_C_G0917_v224.md#kernel) | Probability kernel and Borel averaging as a comparison only. |
| [Finding](#finding) | [C917 v224 interval comparison](../../claims/Yin_C_G0917_v224.md#sliding) | Translation and local residue descriptions as motivation only. |
| [Finding](#finding) | [C227 trace metric](../../claims/Yin_C_G0227_v1.md#neutral-rational-symmetric-realization) | Trace form of multiplication in the power basis and its positivity for squarefree totally real polynomials. |
| [Finding](#finding) | [R512](Yin_R_G0512_v1.md#current-matrix-realization-finding) | Self-review of the trace form and transpose identity only. |
| [Finding](#finding) | [C910 v16 rank test](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses and scope of the denominator example for deficient observations of reciprocal inputs. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | The joint rational rank on the reciprocal perturbation space, for comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the rank threshold at the specified centers only. |
| [Finding](#finding) | [Bibliography and IL13](../../literature/references.bib) | Source keys and IL13 publication identity for the linked p. 759 abstract and Theorem 1.1 in the comparison above. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Full positive logarithmic gap or arbitrarily small positive measures and the restriction on partial conclusions. |
| [Finding](#finding) | [Selected decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | The actual individual selection of the unrestricted question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unbounded degree and coefficients, leading factor, multiplicities and completion boundary only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 15 December 2026 matrix question and full arithmetic observation requirement as context only. |
