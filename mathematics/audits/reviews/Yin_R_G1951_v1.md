---
author: Yin
---

# Independent review of the exterior gap and the two derivative tests

<a id="finding"></a>
## Finding on the full argument

At 2026-12-15T19:05 UTC I found [C934 v13](../../claims/Yin_C_G0934_v13.md#statement) mathematically supported throughout its stated scope.
The separation in (1) is uniform in degree and exterior root count at each fixed leading coefficient bound.
The polar bounds, the stopped factor test, the conditional transfer and the finite examples hold.
There is no effective value of the gap here.
The common arithmetic bound (19) remains open, and its failure would not by itself refute the unrestricted Lehmer gap.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer with no role in proof development or repair and no collaborator dialogue, development summary or proposer defense.
I verified SHA-256 `7DB9237C26CD47130EA3864A1F3ADFA6D75866C96C43B08ED689F199A8162F01` before reading the 45,827-byte working file, prior to any decision append.
I read the assignment, applicable local rules and Task scope, then the candidate, the relevant allocation, the mathematical inputs and source statements.
The supplied texts identify earlier reviews and their intended uses.
I formed my own first findings, including the exact example checks, before opening those reviews or consulting their verdicts and bindings.
I then compared the inspected passages, decisions and review evidence and checked the separate basis for calling the example a record.
No local erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### From bounded pair height to a short cyclotomic multiple

I checked (2) of C147 v199 through the exact relation for arbitrary nonzero integer pairs.
The maximum of the two boundary log moduli is even in the angle and integrable at common zeros.
Reflection of interior roots and the square-summable logarithm series at circle roots give the disk majorants, so division by the same zero-free analytic denominator gives real coefficient lists of combined squared norm at most two.
The first nonzero integer coefficient of a polynomial combination is divided by the denominator's constant term \(e^h\), giving separation \(c=e^{-H_0}\).

For weights of squared norm \(v\), the second and fourth moments of the digit sum are bounded by \(M^2v\) and \(3M^4v^2\).
Comparison of rounded masses with weights proportional to \(e^{-t j^2}\) at \(t=M^{-2}\) and \(t=\log(1+1/v)\) gives the two entropy bounds, using \(v\log(1+1/v)\le1\) for \(v>0\).
Zero weight costs nothing.
The digit bound precedes the tolerance choice, and polynomial growth of iterated sumsets bounds the shift count before the next cutoff is fixed.
One of the disjoint bands has energy at most the tolerance, so the total retained energy outside \(S+\Lambda\) is at most that tolerance times \(\#S\).
Subadditivity needs no independence of the output coordinates.
The strict entropy deficit gives a collision, and mesh \(c/4\) plus the restored tail cost below \(c/2\) forces the exact relation in every degree.
Both differences are nonzero, with bounded lengths independently of the exponent positions.

For (5), bounded integral length gives finitely many starting forms on the union of the supports.
At a node the nonzero specializations force both residuals and the removed gcd to specialize nontrivially.
A common geometric hypersurface would give a nonunit rational common factor by multiplying distinct normalized conjugates, since the quotients by the invariant product are themselves invariant.
Thus the finitely many components of the residual intersection over \(\overline{\mathbb Q}\) have codimension at least two.
BMZ07 applies there in rank at least two with all twists one, including points on contained cosets.
Its bound depends only on the component.
Infinite order gives the integer equality \(b\cdot u=0\) before division by the coordinate gcd.
The primitive quotient preserves the entire specialized pair because both forms before gcd removal pass through it.
Fixing a basis for each possible quotient gives finite branching and strictly decreasing rank.
Constants and the one-variable Laurent Bézout identity handle ranks zero and one, including zero or negative substitution exponents.

Joint clearing at each terminal node costs a fixed scalar.
Collecting powers cannot increase length, and shifting by minus the smaller vanishing order removes exactly the shared monomial, retaining any unmatched zero roots.
The remaining monic gcd is one common cyclotomic product with the minimum multiplicity at each shared root.
Coprimality over the field identifies the two residuals up to separate rational scalars with \(CD,CE\).
Gauss's lemma makes both products primitive, even with nonunit leading coefficients or a constant reduced side.
The scalars are therefore signed integer contents.
Removing them preserves the leading coefficients of the primitive reduced sides in their cyclotomic multiples.
No bound for division by a general univariate gcd is being assumed.

### The leading coefficient in the limit

For (6) the integral coefficient lists in increasing exponent order are finite in number, and a monomial has zero exterior sum.
The diagonal subsequence stabilizes the truth of each integer relation, without requiring the nonzero scalar products themselves to stabilize.
The subgroup of eventual relations is saturated because the scalar products are integers.
Quotienting by one primitive member preserves saturation of the image, so induction gives a free quotient and a finite basis of relations valid simultaneously on a tail.
Every difference of distinct coordinate vectors stays nonzero there by strict ordering.
Hence the quotient rank is positive and the Laurent polynomial is fixed, with distinct support.

Each nonzero quotient vector lifts outside the subgroup, so eventually it cannot annihilate \(u_j\).
Taking the maximum of the finitely many cutoffs in each bounded box gives precisely Lawton's hypothesis.
No primitivity, positivity of the coordinates of \(u_j\), or nonvanishing on the torus is required.
In rank one the nonzero power map preserves probability, also for negative powers.
All specialized polynomials remain nonzero.
The positive multiplicative measures converge to \(M(T)>0\), so their logarithms converge to \(m(T)=\log c\).

For every retained \(j\), the original strict order exposes the same single leading term, even if the lowest exponent is positive or some \(w_i=0\).
Every phase \(x\) preserves the degree and leading modulus \(c\).
Thus the root formula bounds each twisted mean below by \(\log c\).
The joint polynomial is nonzero and Laurent, so both parts of its log modulus are integrable.
Tonelli on the Borel probability product and translation by \(z^{u_j}\) make the average of the twisted means exactly \(\log c\).
At any phase with an exterior root, a small closed disk beyond \(1+\epsilon\) with root-free boundary gives a strict Rouché comparison for all sufficiently close phases.
This works for multiple roots too and raises the mean by at least \(\log(1+\epsilon)\) on a set of positive Haar measure.
The resulting contradiction applies in particular at the identity for any one retained \(j\).
No uniform neighborhood, interchange with the specialization limit, or assertion for a tied leading face is needed.

Multiplication by \(C\) leaves \(e\) unchanged, giving separation for each entire reduced side.
For irreducible \(D\) with nonzero constant term, a common factor with its reversal would imply proportionality in equal degree and hence reciprocity up to sign.
On the circle their moduli agree, so the pair height is \(\log c(D)+e(D)\) even though the ratio has zero modulus excess.
For \(0<e(D)\le1\) this height is bounded by \(\log K+1\).
Taking the minimum with one in the definition of \(\delta(K)\) covers larger values without requiring monotonicity of any length or gap constant.
The fixed-support gap for \(m\) alone would not justify (6) at \(c>1\).

### Polar derivative and prime divisors

An exterior root and its distinct inverse survive in \(S\).
The multiplicity drop by one gives the monic integral \(G,S\) with inversion signs multiplying to \(\varepsilon\).
Since \(zA+B=NH\), the monic gcd of \(A,B\) is \(G\).
Coprimality of \(A_0,B_0\) here means over \(\mathbb Q[z]\), hence also over \(\mathbb C[z]\).
They can share integer content, as pure repetition in (12) shows.
Reversal of the product with \(G\) leaves exactly grade \(s-1\) and sign \(\varepsilon_S\).
The equal boundary moduli and coprimality rule out circle zeros.
The coefficient \(N+t h_1\) is nonzero even at \(|h_1|=N\) for every \(|t|<1\).

If \(A_0\) had no exterior root, strict comparison with \(zA_0\) would count all \(s\) zeros of \(zA_0+vB_0\) inside for \(0\le v<1\).
The degree stays \(s\), and on a small circle isolating an exterior root of \(NS\), the error \((1-v)B_0\) tends uniformly to zero.
The two counts contradict each other.
Normalized differentiation gives (8) after subtracting the full \(m(G)\), including repeated exterior roots.
In (9) the scalar correction is exactly the log change of leading modulus.
Both logarithm series are controlled by \(\sum r^j/j\) on each closed subdisk of radius \(r<1\).
This gives a harmonic real part for complex \(t\), without tracking root branches.
Nonnegativity allows Harnack in dimension two after adding a positive constant.
Letting it decrease to zero gives the factors \(\kappa^{\pm1}\), with strict positivity from (8).
Adding \(e(G)\) costs at most \(\kappa e(G)\).

The reversal in (10) uses no complex conjugation, and the matrix is invertible for the stated directions since \(1-t^2\ne0\).
Even a cofactor vanishing at zero can be reversed at its full grade.
Thus a reciprocal exterior factor would divide both entries, which is impossible.
At rational \(t\), positivity supplies an exterior irreducible factor and none of these can have zero constant term.
Additivity and (1) give (4) without simplicity.

Monic division by \(G\) preserves the content of \(W\) by Gauss's lemma, and \(aN+b h_1>0\).
I obtained the coefficient \(a(N-i)h_i+b(i+1)h_{i+1}\) and all three valuations in (11), including zero coefficients and repeated factors.
A primitive factor has minimum coefficient valuation zero at each prime, so the least denominator after monic scaling is exactly \(c(D)\).
Elimination by reversal gives the bound involving \(a^2-b^2\).
The two signed sums recover \(2W\), explaining the odd-prime equality and the separate test at two.
Neither signed combination of \(A,B\) vanishes by coprimality after division and \(\deg A_0>0\).
At zero direction the coefficient test is precisely divisibility of every \((N-i)h_i\), giving the stated prime powers and the characteristic-\(p\) support criterion.
Under \(e(S)\le1/5\), a monic exterior factor would contradict Smyth since \(e^{1/5}<5/4<\theta_0\).
With this hypothesis and prime \(N\), the product of leading coefficients divides \(N\), forcing a unique exterior factor of multiplicity one, cost \(N\) and \(g_A=1\).

### Full observations and the stopped test

At \(M\le2\) each degree \(j\) gives finitely many integer coefficient lists by the bounds \(2\binom ji\), and the constant two ensures attainment.
For a strict improvement at \(m\le1/5\), nonunit content or a leading modulus above one would cost at least \(\log 2\).
Deleting a zero root or selecting a proper positive-measure factor would contradict the improvement.
The nonzero constant coefficient has modulus one, and Smyth gives reciprocity with positive sign.
There are no fixed roots of inversion, so \(d=2g\).
These facts use the full set of competitors.

For \(P^r C\), separability and disjointness give exactly (12), including the empty padding and both inversion signs.
Expanding the product of the exterior moduli bounds the total radial excess by \(e^\mu-1<1\).
Integrality bounds the trace of \(P\) in modulus by \(d\) before multiplication by \(r\), so \(|h_1|\le N\) regardless of \(r\mu\).
Subtracting \((r-1)\mu\) gives (13).
Pure repetition scales both reduced entries by \(r\), whereas general padding contributes the integral term \(PJC'/C\).

I checked (14) with \(\varepsilon_S=J(0)\).
The two elimination identities recover \(A_0,B_0\) up to the same scalar, and \(Z\) has nonzero leading coefficient \((a^2-b^2)N/u\).
Normalizing and removing the known \(J\) recovers \(P\).
For fixed \(d,r,C,a,b\), the map before removing content has the given rational linear left inverse on its image.
The formal divisor \(P^{r-1}C/J\) and fixed grade \(d+\deg J-1\) keep the identity valid even on perturbations with extra common factors or lost leading term.
This gives rank \(g\) on the reciprocal directions of C910 v16.
Full polynomial recovery permits all denominator tests.
There is no rank or recovery conclusion from the selected factor or its cost alone.

For the other test, \(R_{j-1}=R_j'/j\) preserves monicity and cannot increase measure.
The stopping degree exists since \(R_0=1\) and \(m(R_N)>0\), and a repeated exterior root would persist at the next derivative.
The positive excess in v8 follows by the same strict disk count after removing the gcd of the stopped pair, including \(n=1\).
It gives strict violation away from the finite exceptional sets.
Expanding the squared moduli gives the indicated sign of the sum of logarithmic derivatives.
A reciprocal factor contributes zero after centering, and a closed-disk root contributes \((1-|\alpha|^2)/(2|z-\alpha|^2)\ge0\).
A negative summand therefore selects a nonreciprocal exterior factor occurring once, with strict violation on an arc.

For that factor the symbol in (15) follows from \(j\binom lj/l=\binom{l-1}{j-1}\) for \(j>0\).
It has multiplicative measure one, and every phase leaves leading coefficient \(v\) after normalization.
The coefficient multiplier bound and the linear root formula averaged in the phase give \(h(Y_D,X_D)\le m(D)\).
The joint log modulus is integrable as in (7), with the exceptional fibers null.
Since \(X_D\) has leading coefficient \(c(D)\), (15) follows, including strict positivity from the arc.
For every qualifying factor, monic factorization gives \(e(D_i)\le m(R)\le m(H)\).
Smyth excludes \(c_i=1\), and (16) uses the exterior sum without a lower bound for the modulus excess in (15).

After removing the monic gcd, combining the entries recovers the primitive product of distinct factors divided by \(L\).
Thus the common denominator must be a multiple \(Lt\), and clearing the derivative then requires exactly \(n\mid t\operatorname{cont}V'\) by primitivity of the removed integral factors.
This proves the valuation difference (17), with one leading coefficient per distinct factor even when several have the same value.
The old least integral height remains valid since the minimal cleared pair has no joint content and any integer Laurent presentation adds the measure of an integral multiplier after shifting.

For fixed \(P\), padding by \(z^\ell-1\) leaves the first \(g\) lower coefficients fixed for \(\ell>d\).
Each factor \(\binom gi/\binom Ni\) tends to zero for \(1\le i\le g\), so the lower terms cannot balance the leading term at modulus at least one.
This gives \(n>g\) eventually with no uniform choice of padding.
For fixed degree and specified \(C,n\) with \(n\ge g\), the triangular recovery has nonzero diagonal \(\binom ni/\binom Ni\) through \(i=g\).
Both tests thus retain the full coefficient information before selection.

### Quantifiers and examples

The sets of costs are nonempty, including at \(\rho=0\), so their positive integer minima are attained.
Equations (4), (12) and (16) give (18) for the same input record, and \(c_i\mid q\) makes the old uniform bound sufficient.
For each fixed \(0\le\rho<1\) and each fixed \(K\), (18) eventually excludes costs at most \(K\) on a shrinking sequence.
This forces divergence of both minima in the combined test and of the more restrictive \(W_\rho\).
There is no uniform control as \(\rho\) tends to one.
Taking the least degree attaining the bounded-degree minimum supplies a strict record for every input with \(0<m(f)\le1/5\) since \(\mathfrak m_0=\log2\).
This gives (20) conditionally for the full domain and also justifies the bounded-subsequence alternative.
Negating (19) requires for each \(\rho,K\) a single record defeating every allowed polar witness and every eligible stopped witness simultaneously.
For \(W_\rho\) alone at fixed \(\rho\), the negation requires for every \(K\) a record defeating all polar witnesses with \(r=1\).
Neither negation yields a vanishing upper bound for those records' measures.

I checked the finite evidence by exact integer, rational and modular arithmetic in memory.
The trace expansion gives the displayed \(P\) and trace values \(-1,3/32,-1,3,-1\).
The four disjoint trace intervals give eight distinct circle roots.
The signs \(P(1)=-1\) and \(5^{10}P(6/5)=6762031\) give the remaining inverse pair, and \(P(-1)=1\).
Direct differentiation and removal of the indicated powers of \(z+1\) give the four stated leading and constant coefficients, values at one and primitivity tests.

I recomputed all three transformed coefficient lists and all used rational signs in v8.
The alternating roots exhaust the two degrees in each case.
The partial fraction coefficients \(-O_\ell(x_j)/E_\ell'(x_j)\) are positive by alternation, with polynomial parts \(0,5/87,0\).
Each \(s/(s^2+x_j)\) is the half sum of the two reciprocal terms at the imaginary poles, giving \(\operatorname{Re}(W_\ell(s)/E_\ell(-s^2))\ge1\) off the poles in the closed right half-plane.
The odd part excludes the poles and the nonzero top coefficients exclude \(-1\) in the transformed-back residuals.
The removed factors contribute only \(-1\), confirming \(n=9,10,16\).

I computed \(z^{p^j}\) by modular powering and reduced the products by polynomial division for all four polynomials.
The resulting vectors agree entry by entry with the table, and every displayed inverse gives the unit vector.
The shared row is valid since \(T_8-T_1=7P\).
A proper irreducible divisor of degree at most half would kill the product in its residue field, even for a repeated divisor.
The surviving leading coefficients and primitivity therefore certify rational irreducibility.
The three derivative contents of \(V\) are \(2,2,3\), giving \(b_0=1,2,1\).
I obtain first costs \(10,11,18\) at \(t=0\), stopped costs \(10,11,153\), denominators \(90,55,2448\) and ratios \(9,5,16\).

For the strict direction I obtained the stated Bézout value one, \(4a-5b=17270928\) and scaled evaluations \(b,-a\).
The two coefficients \(9b,9a\) restrict the content to a divisor of nine, and the degree-four and constant coefficients reduce to \(2,0\) modulo three.
Thus \(u=1\).
The factor \(6z-7\) has cost six and positive exterior sum.
The leading coefficient \(2983787766\) leaves \(497297961=3^4\cdot6139481\) after removing this factor, with \(6139481\) prime to six.
At \(\rho=4/5\) the comparison factor is nine.
There is no optimization claim.

The cost checks are independent of catalogue exhaustion.
For the separate record interpretation of (18), I checked the retained catalogue through degree ten against C901 v377.
I reflected the coefficient halves and squared the roots by reading \(f(z)f(-z)\) as a polynomial in \(z^2\).
For the resulting polynomial \(\sum a_i z^i\) of degree \(d\) after \(k\) squarings, I compared the lower bound \(\max_i |a_i|/\binom di\) and upper bound \(\sum_i|a_i|\) for its multiplicative measure with \((6/5)^{2^k}\).
Only line 154 lies below the cutoff among line 152 and lines 154–160.
Sign and power substitutions preserve measure, and a positive-measure integer product has a positive-measure irreducible factor of no larger measure or degree.
I use reported completeness only through degree ten for this identification.
I did not rerun the source enumeration or the J194 program.

### Source and review limits

I checked the cited passages in BMZ07, ALS15, Den09, Hun74 III.6, Tao11 and ABR01, together with the [polar derivative definition of Rather and Gulzar, arXiv:1303.0068v1, pp. 1–2](https://arxiv.org/pdf/1303.0068#page=2).
The last supplies terminology only, and \(tD_{1/t}H=F_t\) for \(t\ne0\).
The bibliography identifies that preprint as RG13.
I reused the other source inspections below at statement and applicability depth, including the precise Pri08 statements in L461 since the author's PDF was unavailable to my reader.
The total logarithm avoids the unrelated height normalization error in Den09.
I found no unresolved mathematical source dependency and did not re-audit the external proofs.

The pre-assessment prefixes of C910 v16, C933 v35 and C934 v8 match R1668, R1890 and R1945 respectively.
Restoring the former one-circle heading in memory reproduces the R1938 digest for v4.
The current full C147 v199 matches the digest recorded in R1938, while its pre-assessment text did not reproduce R1473's earlier digest.
I compared R1473 by mathematical passage and checked the current proof directly.
R1408 covers the earlier descent with its monic qualification.
None of these earlier findings supplies the new nonmonic normalization, leading-term argument or polar estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exterior sum and Theorem 1](../../claims/Yin_C_G0934_v13.md#statement) | Definitions, full degree-independent dichotomy (1), leading coefficient and entire primitive reduced sides. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0934_v13.md#polar) | Hypotheses, (2)–(4), complex, real and rational domains and the [Rather and Gulzar definition](https://arxiv.org/pdf/1303.0068#page=2) on pp. 1–2 of arXiv:1303.0068v1. |
| [Finding](#finding) | [Short multiples](../../claims/Yin_C_G0934_v13.md#proof) | All of (5), joint descent, geometric components, preserved specialization, zero roots, common multiplicities and nonmonic normalization. |
| [Finding](#finding) | [Leading term](../../claims/Yin_C_G0934_v13.md#face) | All of (6)–(7), saturated relations, all ranks, specialization, twists, both integrals and persistence. |
| [Finding](#finding) | [Irreducible case](../../claims/Yin_C_G0934_v13.md#gap) | Both reduced sides, reversal, height cutoff and uniform constant in (1). |
| [Finding](#finding) | [Polar proof](../../claims/Yin_C_G0934_v13.md#harmonicity) | Squarefree quotient, signs, degree, both disk counts, (8)–(10), Harnack and rational factors. |
| [Finding](#finding) | [Content and valuations](../../claims/Yin_C_G0934_v13.md#valuations) | All primes in (11), cancellation bounds, odd primes, ordinary differentiation, Smyth and prime degree. |
| [Finding](#finding) | [Records and repetitions](../../claims/Yin_C_G0934_v13.md#records) | Strict minima, threshold, arbitrary padding and repetitions, trace estimate and (12)–(13). |
| [Finding](#finding) | [Full recovery](../../claims/Yin_C_G0934_v13.md#recovery) | Inversion (14), known data, perturbations at fixed grade and rank before removing content. |
| [Finding](#finding) | [Stopped factor](../../claims/Yin_C_G0934_v13.md#stopped) | Positive arc, negative summand, multiplicity, multiplier, both averages and distinct scopes in (15)–(16). |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0934_v13.md#saving) | Exact formula (17), derivative content, distinct factors and original minimum height. |
| [Finding](#finding) | [Conditional transfer](../../claims/Yin_C_G0934_v13.md#transfer) | All four minima, recovery, (18)–(20), sequence quantifiers, both negations and unrestricted domain. |
| [Finding](#finding) | [Three paddings](../../claims/Yin_C_G0934_v13.md#calibration) | Trace identity, root counts, derivative formulas, endpoint values and primitivity. |
| [Finding](#finding) | [Finite certificates](../../claims/Yin_C_G0934_v13.md#irreducibility) | All four reductions, degrees, powering, products, inverse vectors and irreducibility argument. |
| [Finding](#finding) | [Factor costs](../../claims/Yin_C_G0934_v13.md#prices) | Both tests at the specified choices, unique exterior factors, all prime powers and denominator ratios. |
| [Finding](#finding) | [Strict direction](../../claims/Yin_C_G0934_v13.md#direction) | Bézout identity, evaluations, content, proper factor, cofactor cost and limits. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0934_v13.md#origin) | Dependency roles, attribution, reproducibility of the displayed arithmetic and conditional scope. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of the proof of (2) and R1473. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Height and (2) for arbitrary nonzero integer pairs, including common factors. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, energy bound and first surviving integer coefficient. |
| [Finding](#finding) | [Entropy estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Both moment and rounding estimates, zero variance and parameter order. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform sumset size, cutoffs and energy outside the enlarged shifts. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, restoration error, nonzero differences and uniform length. |
| [Finding](#finding) | [Descent selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Monic scope and adoption of R1408. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Through terminal integral residuals and common torsion zeros, before the new normalization. |
| [Finding](#finding) | [Geometric input selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Selected bounded-character argument and R562 v236 only. |
| [Finding](#finding) | [Character theorem](../../claims/Yin_C_G0345_v236.md#source) | Field, dimension, specialization and common-divisor method. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0345_v236.md#descent) | Galois product, components, primitive quotient, preservation and finite branching. |
| [Finding](#finding) | [Comparison selection](../../claims/Yin_C_G0934_v4.md#decision-integrated-positive-expansion) | Selected comparison, one-circle argument and R1938. |
| [Finding](#finding) | [Height and excess](../../claims/Yin_C_G0934_v4.md#comparison) | Integral definitions, null sets and the scope of the comparison. |
| [Finding](#finding) | [One-circle proof](../../claims/Yin_C_G0934_v4.md#one-variable) | Stabilization of integer relations and finite generation as used in (7). |
| [Finding](#finding) | [Earlier specialization](../../claims/Yin_C_G0934_v4.md#specialization) | Fixed polynomial and growing relation norm as a comparison only. |
| [Finding](#finding) | [Stopped selection](../../claims/Yin_C_G0934_v8.md#decision-last-exterior-derivative) | Adopted derivative argument, calibration and scope of R1945. |
| [Finding](#finding) | [Stopped pair](../../claims/Yin_C_G0934_v8.md#statement) | Definitions, normalization, excess and denominator conventions in (1)–(4). |
| [Finding](#finding) | [Stopping argument](../../claims/Yin_C_G0934_v8.md#proof) | Derivative descent, simplicity, disk comparison, positivity and multiplier bound. |
| [Finding](#finding) | [Minimum height](../../claims/Yin_C_G0934_v8.md#height) | Joint content and integral Laurent presentations of the old ratio. |
| [Finding](#finding) | [Least denominator](../../claims/Yin_C_G0934_v8.md#denominator) | Formula (4) after removing repeated factors, with the content of the derivative. |
| [Finding](#finding) | [Factor selection](../../claims/Yin_C_G0934_v8.md#nonmonic) | Logarithmic derivative signs, multiplicity and exclusion of monic factors. |
| [Finding](#finding) | [Derivative coefficients](../../claims/Yin_C_G0934_v8.md#leading) | Binomial coefficient identity (10) only. |
| [Finding](#finding) | [Old test](../../claims/Yin_C_G0934_v8.md#criterion) | Hypothesis (11), padding limit and recovery with degree, padding and stopping index specified. |
| [Finding](#finding) | [Old examples](../../claims/Yin_C_G0934_v8.md#calibration) | Polynomial, fixed paddings and (12), separating the catalogue qualification. |
| [Finding](#finding) | [Stopping degrees](../../claims/Yin_C_G0934_v8.md#location) | Divided derivatives, three transformed lists, signs, interlacing, poles and disk transform. |
| [Finding](#finding) | [Stopped denominators](../../claims/Yin_C_G0934_v8.md#arithmetic) | Three primitive products, gcds, derivative contents and denominators. |
| [Finding](#finding) | [Plane classification](../../claims/Yin_C_G0934_v9.md#classification) | Different determinant, comparison only. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of (9) and R1890 only. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment over all competitors, strict decreases, even reciprocal units and shrinking records. |
| [Finding](#finding) | [Observation selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation convention and R1668. |
| [Finding](#finding) | [Rank context](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses of the deficient-rank result for comparison only. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Affine perturbation space, dimension and full-rank recovery. |
| [Finding](#finding) | [Derivative inequality](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Division by actual degree including degree one and scalar normalization, with the Pri08 edition and accepted statements on lines 14–21 of this ledger. |
| [Finding](#finding) | [Szegő composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned binomial coefficient convention and measure-one bound. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, logarithmic integrability, monomials and circle zeros. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | The normalized Weil height statement is unused. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading scalar, multiplicity, constants, boundary zeros and total logarithm. |
| [Finding](#finding) | [Lawton input](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 including torus zeros and the supremum norm of relations. |
| [Finding](#finding) | [Den09 §1](../../literature/pdf/Den09.pdf#page=1) | Haar probability, existence of the log integral and positivity of multiplicative measure. |
| [Finding](#finding) | [Den09 Theorem 14](../../literature/pdf/Den09.pdf#page=12) | Direct check of the limit for integer vectors and a fixed complex Laurent polynomial. |
| [Finding](#finding) | [BMZ07](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on pp. 20–21, algebraic field, dimension, twists and uniform character bound. |
| [Finding](#finding) | [ALS15](../../literature/pdf/ALS15--author.pdf#page=15) | Algorithm 4.2 and Theorem 4.3 on pp. 15–16 as method attribution. |
| [Finding](#finding) | [Hun74 polynomial rings](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content, rational irreducibility and unique factorization. |
| [Finding](#finding) | [Hun74 field division](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 for division, gcd and the one-variable Bézout identity. |
| [Finding](#finding) | [Hun74 finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | V.5.6 on Frobenius in the degree-j residue field. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, factorization, integrality, irreducibility and primitive roots. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, isolation at total log measure zero for comparison only. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, both orders for each nonnegative Borel part. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict boundary comparison with multiplicities. |
| [Finding](#finding) | [Harnack](../../literature/pdf/ABR01.pdf#page=54) | Inequality 3.4 on p. 47 for positive harmonic functions on the open ball in dimension two. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained (1.1), Theorem 1.1 and Corollary 1.2 for complex polynomials. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Page 169, algebraic integers other than zero or one and the strict multiplicative threshold. |
| [Finding](#finding) | [Example selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Record identification and its selected review only. |
| [Finding](#finding) | [Example polynomial](../../claims/Yin_C_G0901_v377.md#statement) | Degree-ten polynomial and catalogue qualification only. |
| [Finding](#finding) | [Example as a record](../../claims/Yin_C_G0901_v377.md#records) | Identification through degree ten, sign substitution, power substitution and cutoff. |
| [Finding](#finding) | [Competitor reduction](../../claims/Yin_C_G0901_v163.md#rows) | Reduction to monic irreducible reciprocal units under the threshold only. |
| [Finding](#finding) | [Earlier finite check](../../computations/programs/Yin_J_G0194/readme.md#records) | Which catalogue rows and cutoff are used, with a separate comparison here. |
| [Finding](#finding) | [Catalogue scope](../literature/Mos26/readme.md#complete-small-cores) | Reported completeness used through degree ten only. |
| [Finding](#finding) | [Catalogue coefficients](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, degrees through ten, line 152 and lines 154–160. |
| [Finding](#finding) | [Published coverage](../literature/MRW08/Yin_U001.md#mrw08-u001) | Reported enumeration and primitivity convention through the required degrees. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent catalogue comparison and its exhaustion boundary only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent mathematical coverage through the short relation, subject to the digest distinction above. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent coverage through the terminal specialization and the older monic conclusion. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent geometric coprimality and lattice restriction checks. |
| [Finding](#finding) | [R562 source check](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Field of definition, codimension and untwisted characters. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent coverage of the v4 relation argument and the current v199 pair estimate. |
| [Finding](#finding) | [R1945](Yin_R_G1945_v1.md#finding) | Independent coverage of the v8 stopping, minimum height, denominator, recovery and three examples. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of (9) through the reduction to even reciprocal records. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rational affine observations and rank convention. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities, including the RG13 preprint and version for the polar convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, original competitors and distinction between a test and completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both unrestricted alternatives and their completion criteria for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 full coefficient requirement and derivative question as scope only. |
