---
author: Yin
---

# Independent review of the uniform gap for Hermitian Laurent determinants

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T17:33 UTC I found [C934 v1](../../claims/Yin_C_G0934_v1.md#statement) supported in full at its stated scope.
Both constants work uniformly in the size, number of variables and exponents.
For a rational matrix the two integrality hypotheses in (1) are separate.
Below the threshold all the measure comes from \(D\), so the gap for positive measure in (3) uses the stated restriction on content.
The specialization identity holds and gives no unrestricted transfer.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I verified the working file's SHA-256 `A6A3E603606F1F647519536FB8932162526B335F92948804E655F369183B82FF` before inspecting it.
This review covers those 18,666 bytes before any assessment append.
I read the assignment, current rules, contracts and allocation, then the candidate, mathematical inputs and source evidence.
I formed my first findings before consulting prior project verdicts, selections and review bindings.
The mathematical text of C917 v221 itself credits an earlier review of the single-rate case.
No local mathematics erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Scalar estimate and reduced denominator

Off the null set where a chosen nonzero coefficient vanishes, a Laurent polynomial has only finitely many zeros in the last circle variable.
This proves the null-set assertion inductively.
After a monomial shift the fiber mean is at least the log modulus of the leading coefficient by Jensen, including boundary zeros.
Subtracting this lower bound from a uniform bound on the positive part bounds the fiber integral of the negative part by an integrable function.
Tonelli applies to both nonnegative parts on finite product spaces.
The induction starts at the one-point torus and gives nonnegativity for integral coefficients.
Subtraction gives integrability of the log modulus of each nonzero rational function, and \(a(y)\le\log^+|y|\) controls \(h\), with zero handled separately.

The two roots at a real trace have unit modulus for \(|y|\le2\), including the repeated endpoints, and otherwise have moduli \(e^{\pm a(y)}\).
Raising them to the \(j\)-th power verifies (4) for either sign.
The highest Laurent term makes substitution injective modulo \(p\), so the binomial identity at \(w+w^{-1}\) gives \(C_p(Y)\equiv Y^p\).
Reduction of the cleared expression gives \(U(X)^pV(X^p)-V(X)^pU(X^p)=0\) modulo \(p\) without dividing by \(V\) in characteristic \(p\).
If nonzero, \(G/p\) is integral and \(m(G)\ge\log p\).
The difference before clearing is bounded by \(4\exp(p a(f(x))+a(f(x^p)))\) almost everywhere.
Coordinatewise powering preserves Haar probability, so \(m(G)\le\log 4+(p+1)(m(V)+h(f))<\log p\) under (5).
Thus the rational identity holds and \(p h(f)=h(f)\).

Localization of the polynomial unique factorization domain at the variables retains every other prime, including integer primes.
For nonzero \(f\), at every prime of \(V_0\) the cleared numerator of \(C_p(f)\) reduces to \(U_0^p\), nonzero modulo that prime.
Cross multiplication therefore forces the full divisibility \(V_0^p\mid V_0(X^p)\), irrespective of cancellation on the right.
Additivity of the coordinate minima and maxima forces the quotient to be a nonzero integer.
For a linear functional separating the finite support, let \(a<b\) be the two lowest weights if there are at least two terms.
Only one copy of the second monomial and \(p-1\) copies of the first give weight \((p-1)a+b\), with multiplicity \(p\).
Its coefficient survives over the integers whereas the substituted polynomial skips this weight.
The remaining monomial has coefficient of absolute value one since \(m(V_0)\le m(V)<\log(p/4)/(p+1)<\log 2\) by \(p<4\cdot2^{p+1}\).
This also covers constant denominators.
Continuity and full support now turn \(h(f)=0\) into the everywhere bound.

### Reciprocity and individual entries

After shifting a univariate factor to nonzero constant term, both extreme coefficients have modulus at most its measure, hence equal one in modulus below \(\theta_0\).
All nonconstant irreducibles are monic up to sign and each has measure below \(\theta_0\).
Smyth applies after excluding zero and treating the root one separately by \(Y-1\).
For a fixed multivariate factor, each bounded set of nonzero integer relations is eventually avoided because each pairing is a nonzero polynomial in \(L\).
This also separates the support.
Lawton's limit passes to logarithms since the limiting measure is positive.
Strict smallness gives reciprocity eventually, and finitely many signed pairings permit one fixed pairing infinitely often.
Differences of paired exponent sums then have pairing zero for infinitely many \(L\), hence vanish coefficientwise.
The signs and coefficients lift as well.
Constants satisfy reciprocity directly.

By (7) and additivity each prime factor \(B\) of \(D\) satisfies \(m(B)\le m(D)\le m(F)<c<\log(5/4)<\log\theta_0\).
Indeed \((5/4)^5>11/4\) and the cubic is negative at \(5/4\) and increasing thereafter.
For nonzero \(u\) with \(Du\) integral, a pole prime must divide \(D\).
Its association to its involute makes the order of \(uu^*\) equal to \(2\operatorname{ord}_B(u)<0\) at that prime \(B\), proving (6) by contradiction.
Reciprocity of the product alone would not justify that conclusion.

On \(D(x)\ne0\) unitary diagonalization and integration in the independent variable give (7) with every multiplicity and the leading term \(m(D)\).
The ordered eigenvalues are measurable there and the nonnegative sum is integrable by the preceding logarithm argument.
The weights in each diagonal entry are nonnegative and sum to one.
Thus \(a(f_{i,s})\le2s\max_l a(y_l)\), and \(DA\) integral clears every term with \(D^{2s}\).
This gives (8) with no factor of \(n\).
For \(s=1,17\), \(2s\,m(F)<\gamma\), the strict threshold at \(p=11\).
The Hermitian square \(C_s(A)^*C_s(A)=C_{2s}(A)+2I\) gives (9).
At \(s=1\) it bounds each entry \(u\) separately, so \(uu^*-2\) has zero cost \(h\) and denominator \(DD^*\) of log measure \(2m(D)<\gamma\).
Applying (5) again gives integrality of \(uu^*\), and (6) gives integrality of \(u\).
Zero entries require no valuation.
The regular set is dense, so (9) extends everywhere after this cancellation.

### Finite translation matrices and the constants

Integrating (9) gives a sum of squares at most four over all exponents and rows of each column of \(C_s(A)\).
For integer coefficients this bounds their absolute sum by four.
Hermitian symmetry gives the row bound at each point, so a largest coordinate of an eigenvector yields \(|C_s(y_l)|\le4\).
Equation (4) gives \(a(y_l)\le\operatorname{arcosh}(2)/s\).

A strict excess of the norm over two persists on an open set and therefore on some common torsion grid.
For \(H=(\mathbb Z/M\mathbb Z)^r\), the operator \(\sum_b T_b\otimes A_b\) with \(T_b e_j=e_{j+b}\) is integral symmetric since \(T_b^{\mathsf T}=T_{-b}\) and \(A_b^{\mathsf T}=A_{-b}\).
These identities persist when exponents coincide modulo \(M\).
The vectors \(\sum_{j\in H}x^{-j}e_j\) have translation eigenvalues \(x^b\) for \(x_i^M=1\).
Geometric summation gives \(|H|\) orthogonal nonzero vectors, so every block \(A(x)\) occurs and the whole spectrum obeys the preceding bound.
This includes \(M=1\) and \(r=0\).

A minimal principal block with norm greater than two has at most one eigenvalue beyond each end by interlacing, trivially also in order one.
MS12, Corollary 2, applies to its full reciprocal polynomial.
One contribution is therefore at least \(\log(\lambda_0)/2\).
Interlacing gives at least the same maximum logarithmic radius for the ambient matrix.
I matched MS12 (1.1) to the degree-ten polynomial in C917 v197.
Its centered trace takes values \(-1,3/32,-1,3,-1\) at the five listed arguments, and exact substitution in the degree-ten polynomial at \(1.176,1.177\) gives signs minus and plus.
This accounts for all five trace roots and identifies the exterior root.
Direct integer comparison gives \(117^{17}>14\cdot100^{17}\), while \(7+4\sqrt3<14\).
Consequently \(\log(\lambda_0)/2>\operatorname{arcosh}(2)/17\), contradicting (10).

For the second constant I checked the moment proof with a coordinate projecting nontrivially onto an exterior eigenspace.
All moments are integers, including the zeroth moment \(B=1\).
Even trace powers give positive exterior weights of mass \(0<W\le1\), maximum visible rate \(g=2a(v)\), and a circle measure of mass \(V=2(1-W)\), counting coincident lifts twice.
In the small range \(g\le1/16,\ Wg\le1/32\), bounded rates justify differentiation on compact intervals and positive mass away from zero forces the curvature crossing.
Rounding and the interval length cost at most \(e^{9/8}<4\), giving increment spacing at least \(g/16\) and span at most \(1/4\).
With \(\epsilon=\sqrt g/4\) the discarded count is at most \(1+32\epsilon/g\).
On each remaining block the reciprocal difference has constant real part, monotone imaginary part and modulus at most \(1/(4\epsilon)\), giving endpoints plus variation at most \(1/\epsilon\).
Even three blocks cost in total at most \((1+20/\sqrt g)/\lfloor1/g\rfloor\le32\sqrt g\) after normalization and inclusion of the discarded terms.
The convolution exponential converges in variation with norm at most \(e^{2\pi V}\).
Integrality gives \(1\le32\sqrt g\,e^{2\pi V}\), so \(g\ge2^{-10}e^{-8\pi}\), also immediate outside the small range.
Thus the largest logarithmic radius is at least \(b\) whenever positive.
Since \(s_0>17\) and \(s_0>\operatorname{arcosh}(2)/b\), the smaller threshold gives (9) for \(s=1,s_0\) and the contradictory strict upper bound.
This uses the individual radius estimate in (2) of v221, independently of MS12.

### Content and specialization

In either proof (7) now gives \(m(F)=m(D)\) and \(m(F_0)=0\).
The integral monic quotient has positive \(z\)-width \(2n\).
A common nonunit factor of the coefficients would violate primitivity and would also give a genuine factorization even after inverting \(z\).
Consequently primitivity forces \(D\) to be a unit of measure one, proving the stated gap including the threshold endpoint.

For \(z=X^N\) both diagonal terms vanish exactly and the off-diagonal product enters with a minus sign.
The nonzero Laurent result has log measure \(2m(P)\) by inversion invariance and additivity, including for constants and monomials.
All coefficients of \(P\) enter the matrix and the proof uses the entire determinant.
The coordinate argument needs only one visible exterior eigenvalue after integrality has been established.
It makes no inference about denominators from a deficient projection.
The symbol changes with \(N\), so the fixed-polynomial limit does not give the requisite estimate.

For a given hypothetical shrinking sequence, a transfer along a subsequence requires that for every \(\delta>0\) and every cutoff some later term admit a primitive image satisfying (1) with \(0<m(F)<\delta\).
Conversely these quantifiers allow successive choices with \(\delta=1/j\).
The negation is one positive threshold and one cutoff excluding all such images on that tail.
Here \(c\) excludes them at every index.
This rules out arbitrarily small positive independent-variable measures for the primitive determinants and decides neither unrestricted alternative.

### Sources and previous evidence

I found the attributions adequate at the scopes below.
I used the recorded BM05 and first-kind polynomial readings and checked the Jensen convention against Hay59 and Smy08.
Den09 reports Lawton's theorem for fixed Laurent polynomials including those with zeros.
I checked that statement directly, the published Smy71 theorem, the Hun74 factorization passages, the Tonelli and Hermitian statements and the MS12 definitions, gap, radius paragraph and interlacing.
I accept those inputs at statement and applicability level without a new audit of the original proofs or the graph classification.
The proofs of the scalar, multivariate and matrix deductions are local.

The pre-assessment body of v221 matches the digest in R1927.
For v197 I recovered the digest in R1904 by substituting the old `#proof` for the corrected `#cayley` in a byte comparison of the pre-assessment text.
The degree-ten sign check is unchanged and needs no catalogue exhaustion.
The earlier one-variable Fourier calculation and single-rate estimate supply comparisons at their recorded scopes.
The present check includes the product group and the multiple positive rates needed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v1.md#statement) | Laurent ring, fraction field, involution, every dimension including zero and total Haar normalization. |
| [Finding](#finding) | [Pencil](../../claims/Yin_C_G0934_v1.md#pencil) | Both integrality assumptions, independent variable, leading and constant terms, both implications (2)–(3), primitivity and Laurent irreducibility. |
| [Finding](#finding) | [Scalar bound](../../claims/Yin_C_G0934_v1.md#scalar) | Integrability, powering, (4)–(5), strict threshold for every prime at least five and unreduced clearing modulo the prime. |
| [Finding](#finding) | [Identity](../../claims/Yin_C_G0934_v1.md#identity) | Zero case, reduced numerator, divisibility, exponent extremes, second support weight, content and continuity. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0934_v1.md#reciprocity) | Every Laurent factor, specialization limit, signed support reversal and prime orders in (6). |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0934_v1.md#columns) | All multiplicities, leading factor in (7), convex combinations in (8), column norms in (9) and entrywise cancellation. |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0934_v1.md#radius) | Integer coefficient sums, (10), finite translations, principal blocks, exact constant and zero-measure quotient. |
| [Finding](#finding) | [Moment alternative](../../claims/Yin_C_G0934_v1.md#alternative) | Strict rounded cutoff, coordinate visibility, integrality at every power and the classification-free constant. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0934_v1.md#scope) | Exact determinant, full logarithmic cost, provenance of comparisons and quantifiers of the proposed transfer. |
| [Finding](#finding) | [Normalization](../literature/BM05/Yin_U001.md#bm05-u001) | Journal (1–1), normalized Haar integral and logarithmic convention. |
| [Finding](#finding) | [Quadratic fibers](../literature/BM05/Yin_U001.md#source-quadratic-families) | Journal pp. 406–407, (3–1)–(3–2), real reciprocal quadratic contribution with leading coefficient retained. |
| [Finding](#finding) | [BM05 edition](../literature/BM05/readme.md#yin-source-edition) | Recorded author-uploaded journal text and pagination only. |
| [Finding](#finding) | [Jensen](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable Laurent convention, leading coefficient and boundary singularities. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, §1.2, centered (1.2) with zeros at the center removed by monomials. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Multiplicity, leading scalar, constants and full logarithm only. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Author preliminary version, Theorem 1.7.15, pp. 200–201, measurable nonnegative parts on finite product spaces. |
| [Finding](#finding) | [Trace convention](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, first-kind identity rescaled to twice the value at half the trace. |
| [Finding](#finding) | [Chebyshev source check](Yin_R_G0240_v1.md#chebyshev-damping-whole-finding) | Self-reviewed first-kind attribution only. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6, printed pp. 162–164, Lemmas 6.11–13 and Theorem 6.14, checked on PDF pp. 188–190. |
| [Finding](#finding) | [Polynomial domain](../../literature/pdf/Hun74.pdf#page=190) | Theorem 6.14 for the polynomial ring over the integers before localization. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic hypothesis on each monic irreducible, with zero and one excluded. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Published p. 169, exact reciprocal conclusion and cubic threshold. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14, fixed Laurent polynomial, sup norm of integer relations and allowance of zeros. |
| [Finding](#finding) | [Lawton statement](../../literature/pdf/Den09.pdf#page=12) | Deninger, arXiv:0905.0604v1, p. 12, multiplicative convergence as the shortest relation tends to infinity. |
| [Finding](#finding) | [Spectral decomposition](../literature/Bin22/Yin_U001.md#bin22-u001) | Finite real symmetric case used in the moment bound. |
| [Finding](#finding) | [Hermitian decomposition](../../literature/pdf/Bin22.pdf#page=1) | Lecture of 27 October 2022, §1, p. 1, unitary diagonalization with real eigenvalues. |
| [Finding](#finding) | [Symmetric matrix gap](../literature/MS12/Yin_U001.md#ms12-u001) | Corollary 2 for the entire reciprocal polynomial of any symmetric integer matrix. |
| [Finding](#finding) | [Radius consequence](../literature/MS12/Yin_U001.md#spectral-radius) | Paragraph after Corollary 2 and minimal principal submatrix argument. |
| [Finding](#finding) | [MS12 definitions](../../literature/pdf/MS12.pdf#page=1) | arXiv:0907.0371v1, reciprocal polynomial, multiplicative measure and degree-ten equation (1.1). |
| [Finding](#finding) | [MS12 gap](../../literature/pdf/MS12.pdf#page=3) | Corollary 2 and following radius bound, without the equality classification. |
| [Finding](#finding) | [MS12 interlacing](../../literature/pdf/MS12.pdf#page=6) | Principal deletion, block decomposition and Lemma 5. |
| [Finding](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0917_v197.md#example) | The polynomial denoted by g only. |
| [Finding](#finding) | [Exterior interval](../../claims/Yin_C_G0917_v197.md#records) | Centered quintic, endpoint signs, root count and lower bound on Lehmer’s number. |
| [Finding](#finding) | [Sign check selection](../../claims/Yin_C_G0917_v197.md#decision-bounded-interval-transfer) | Selection of the fixed degree-ten calculation and R1904 only. |
| [Finding](#finding) | [R1904](Yin_R_G1904_v1.md#finding) | Independent check of the unchanged signs and root count, including the scope of the catalogue link correction. |
| [Finding](#finding) | [Positive rates](../../claims/Yin_C_G0917_v221.md#statement) | The minimum in (1) for the finite positive distribution from the coordinate. |
| [Finding](#finding) | [One vector](../../claims/Yin_C_G0917_v221.md#operator) | All diagonal moments, visible exterior maximum and (2)–(3) with squared length one. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v221.md#curvature) | Crossing, difference interval, twisted sum and convolution exponential giving (1). |
| [Finding](#finding) | [Spectral weights](../../claims/Yin_C_G0917_v221.md#spectral) | Even trace powers, both exterior signs, coincident neutral lifts, factor two and single-coordinate proof of (3). |
| [Finding](#finding) | [Moment selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | Selected operator and moment arguments with R1927, excluding the path and code applications. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent coverage of (1)–(4) at the rate and coordinate interfaces, including the GK91 method attribution. |
| [Finding](#finding) | [Single rate](../../claims/Yin_C_G0147_v186.md#gap) | Precedent for the curvature interval and convolution calculation. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent evidence for the single-rate precedent only. |
| [Finding](#finding) | [Trace recurrence](../../claims/Yin_C_G0917_v209.md#moments) | Initial values and integral recurrence used in the even moments only. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | First-kind normalization in the argument for (13) only. |
| [Finding](#finding) | [Fixed symbol](../../claims/Yin_C_G0888_v1.md#statement) | One cyclic variable and fixed symbol, including the scope of its nonuniform bound. |
| [Finding](#finding) | [Finite Fourier decomposition](../../claims/Yin_C_G0888_v1.md#finite-fourier-factorization) | Shift direction, orthogonality, negative powers and full direct sum in one variable. |
| [Finding](#finding) | [Fourier selection](../../claims/Yin_C_G0888_v1.md#decision-fixed-periodic-symbol-growth) | Selection of the fixed-symbol argument and its review. |
| [Finding](#finding) | [Fourier review](Yin_R_G1107_v38.md#periodic-symbol-and-alternating-review) | Independent one-variable decomposition only, with the product group checked here. |
| [Finding](#finding) | [Principal blocks](../../claims/Yin_C_G0147_v127.md#deletion) | Comparison with two-sided interlacing in a symmetric integer matrix. |
| [Finding](#finding) | [R1380](Yin_R_G1380_v1.md#finding) | Earlier deletion comparison only, without invoking the ten-index bound. |
| [Finding](#finding) | [Code comparison](../../claims/Yin_C_G0917_v220.md#gap) | Motivation from integral compression and the MS12 gap only. |
| [Finding](#finding) | [R1929](Yin_R_G1929_v1.md#finding) | Scope of MS12 in that comparison only. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | BM05, Den09, Hun74, Smy71, MS12, Nat26, Bin22, Hay59, Tao11 and GK91 at the stated scopes. |
| [Finding](#finding) | [Observation hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Domain of the rank obstruction for reciprocal input polynomials only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rank-deficient rational affine observations as a scope check only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rank test, without applying a perturbation result to a matrix. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, multiplicities and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, independent variables and complete arithmetic observation. |
