---
author: Yin
---

# Independent review of the absolute Mahler height gap for sparse projections

## Finding

At 2026-12-26T19:49 UTC I found **no mathematical gap** in [C904 v285](../../claims/Yin_C_G0904_v285.md#statement), including (1)–(9), the sharp two-value constant and the application to strict records.
The gap is uniform in the number field, both dimensions, all exponents and the base coefficients.
It requires a geometric irreducible factor with at least three terms and positive width in some projected coordinate.
The conclusion concerns the height left after division by the base gcd.
This is an intermediate proof review with no Task verdict.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in proof development or repair.
I checked the entire 20,010-byte working file `mathematics/claims/Yin_C_G0904_v285.md` at SHA-256 `5B661DB421CE325CA85542A5A0083E25E57FEE05D9D61FC05B81E6ADB7467EB4`.
I received the fixed input, scope, human requirements and startup facts, with no development dialogue or defense.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the selected input decisions, source evidence and earlier findings at the interfaces below.

### Normalization, the gcd and the two-value endpoint

For a prime over \(p\), summing the log modulus with weight \(ef\) gives \(-\operatorname{ord}_{\mathfrak p}(c)f\log p\), including for fractional coefficients.
Taking the maximum amounts to taking the least order.
Under extension the least order scales by the relative ramification index and the log norm by the relative residue degree.
The sum of their products over a prime equals the extension degree, also the number of extensions of each complex embedding.
Thus the single division by \(D\) in (1) works for every field, counting both embeddings in a complex pair.
The product formula cancels a scalar, and a monomial preserves the torus modulus and translates the coefficient list.

Local division by a maximal coefficient gives a nonzero reduction for each factor.
Their product remains nonzero in the residue Laurent ring, proving multiplicativity of the finite maxima even when they are below one.
The sublevel estimate gives logarithmic integrability for each fixed polynomial, so the archimedean terms add as well.
After clearing negative powers, reverse each successive one-variable slice to put its leading coefficient at the center for Jensen.
The vanishing leading coefficients occur on null sets.
This bounds the integral below by the log modulus of the same iterated leading coefficient at each embedding, proving nonnegativity by the product formula.
Over a splitting field each linear factor \(Y-a\) with \(a\ne0\) contributes \(h(a)\), including its finite part.
This proves the root sum with multiplicities.

After dividing by \(B\), a common nonunit of the rows over the algebraic closure would be defined, together with the quotients, over a finite normal extension.
The product of its conjugates over the base field is still a nonunit.
This product divides a power of every row with invariant quotients, contradicting coprimality in the base Laurent unique factorization domain.
A base-only divisor must divide each row by comparison of the distinct projected exponents.
Conversely no factor of \(B\) can have positive projected width, since the extreme parts of a product in each direction are nonzero products.
Removing \(B\) therefore preserves every factor relevant to (2) and subtracts exactly \(\mathfrak m(B)\).

Writing an exponent difference as \(n\) times a primitive vector splits its binomial into linear factors in the primitive character over a finite extension.
A lattice basis containing that vector makes each such factor irreducible.
Any nonzero character, including a nonprimitive one, pushes Haar probability onto circle Haar probability.
Jensen and the finite maxima then give (3), including repeated factors and the empty product for \(s=1\).
For example \(Y-2^{1/m}\) has positive height \((\log 2)/m\), and \(1+Y+Y^2\) has three terms but only binomial geometric factors.
Neither satisfies the hypothesis of (2).

For two distinct projected values, circle averaging in the difference character gives the log maximum of the two row moduli and the finite maxima agree exactly.
A scalar monomial ratio of the reduced rows forces both rows to be Laurent units.
Otherwise there is at least one base variable, and the coprime pair satisfies v282 (2).
In that proof the first nonzero difference yields \(0<|d_j|\le1-(ae)^2\).
The two product formula bounds on the means of \(-\log(ae)\) and \(-\log|d_j|\) give \(2T\ge-\log(1-e^{-4T})\) by convexity and monotonicity.
The crossing is \(2T=\log\varphi\).
For \(1+\lambda X+Y(\lambda+X)\) with \(\lambda=\varphi^{-1}\), subtracting \(\lambda\) times the second row from the first gives \(1-\lambda^2=\lambda\ne0\).
Thus the polynomial is primitive and linear in \(Y\), hence geometrically irreducible even after Laurent localization.
Its finite maxima are one, and the two row moduli agree on the circle at each real embedding.
The means are \(0\) and \(\log\varphi\), proving attainment.

### Transfer and reduction of the lattice rank

The discarded translations in the v276 induction contribute at most \(\delta^2/4\) to a mean intersection of \(\delta^2\).
An admissible intersection of measure at least \(\delta^2/2\) retains the coefficient of modulus one and removes a term at cost \(8t/\delta\).
The induction bound remains valid for arguments at least one.
Thus \(\delta^{2+\lambda}\le32\cdot8^\lambda t^\lambda\), with \(32\cdot8^\lambda\le16^{2+\lambda}\).
Starting at exponent one, the recursion \(\lambda\mapsto\lambda/(2+\lambda)\) gives \(1/(2^k-1)\) after \(k-1\) steps.
For fewer terms the stronger exponent suffices on \(0<t<1\).

For \(z=|p|^2/k^2\), the part \(z\le j^{-1/2}\) costs at most \(16k^{\lambda_k}j^{-\beta}\).
On its complement \((1-z)^j\le e^{-\sqrt j}\le j^{-\beta}\).
Summing the nonnegative logarithm series and using \(\sum_{j>J}j^{-1-\beta}\le J^{-\beta}/\beta\) gives (5) with the factor \(1/2\).
At almost every base point the common scale is positive and its logarithm is integrable by comparison below with a single nonzero row and above with a constant.
Every frequency in \(L_J\) is a sum of at most \(J\) differences of the \(b_i\), hence has maximum norm at most \(2JL\).
The kernel test makes the constant terms agree.
Both truncation errors lie in \([0,E(J)]\), so their difference costs at most \(E(J)\).
Distinct images preserve all finite maxima, proving (6).

The exponent map induces a ring homomorphism taking \(F_0\) to the nonzero \(F\).
No factor can map to zero.
A binomial maps to a binomial or a unit, and a base-only factor stays base-only.
Unique factorization and binomial splitting therefore force a nonbinomial projected factor upstairs whenever one exists downstairs.
Choose a coordinate in which that factor has positive width.
Width additivity gives positive width at most \(2L\) in \(F_0\), and the number of occupied values is at most \(s\).
All other coordinates can serve as base variables.
This justifies applying the one-coordinate bound even if several rows merge in that coordinate.

Put \(M=2JL\).
Dividing a short kernel vector by its content preserves the kernel since the target is torsion-free.
After a signed permutation, write \(a'=a/g>0,\ b'=b/g\) at a nonzero elimination step.
For \(0\le u<|b'|\) with \(ua'\equiv1\bmod |b'|\), \(w=(1-ua')/b'\) satisfies \(|w|\le a'\), including \(u=0\) when \(|b'|=1\).
The two rows \((u,w),(-b',a')\) have determinant one and take \((a,b)\) to \((g,0)\).
The pivot never increases, untouched entries remain bounded by \(M\), and the operator norm for the maximum norm is at most \(2M\) per step.
At most \(m-1\le k\) steps give the stated \(L(4JL)^k\) bound.
Primitivity leaves pivot one.
Since \(AU^{-1}e_1=0\), deletion preserves each original image and thus distinctness.

The chosen \(J(L)\) gives \(E(J(L))\le c_k(2L)/2\).
Each deletion drops the dimension, and in dimension one a map with two distinct images is injective.
Only the terminal comparison with the original input costs any error.
The minimum over the first \(k\) bounds is positive and computable since \(1/\beta=4(2^k-1)\) and all width arguments are positive integers.
For \(k=1\) the gap assertion is vacuous.

### Small points and specialization of the absolute height

For fixed \(u\ne0\), \(x_m^u=A^{1/m}\) with \(A=\prod_i p_i^{u_i}\) a positive rational distinct from one.
The values are distinct and \(h(x_m^u)=h(A)/m\).
For degree \(d\) and height at most \(H_0\), the primitive integer minimal polynomial has coefficients bounded by \(2^d e^{dH_0}\) from the root formula.
Thus the absolute degree tends to infinity, and the relative degree over any fixed field \(K'\) is at least the absolute degree divided by \([K':\mathbb Q]\).
Taking \(K'\) to contain the coefficients of a fixed finite list, every summand of v271 (1) on each fixed support tends to zero.
The integral rank loss is eventually zero, so none of these polynomials vanishes, with singleton supports immediate.
Taking one nonzero defining equation gives eventual avoidance of each fixed proper closed subset of the base torus defined over \(\overline{\mathbb Q}\).

For v271 (3), each finite valuation satisfies \(v(u-w)\ge\min(0,v(u))+\min(0,v(w))\) for distinct conjugates of \(a\).
The product formula therefore bounds the mean log distance after normalization below by \(-2h(a)\).
Summing all ordered pairs avoids any transitivity assumption on pairs.
At relative degree \(n\ge2\), the reflected mean at \(t=1-1/n\) has mean square at most \(2h(a)+(2\log n+1)/n\).
Replacing reflected moduli by one costs at most \(2(h(a)+h(a^{-1}))=4h(a)\).
Thus the bound in v271 (3) tends to zero for each fixed nontrivial character of \(x_m\).
Each squared mean is bounded by \(D\) times the average, which suffices because the field is fixed in this limit.
Every relative embedding of the character extends to the tuple field with the same multiplicity.
Trigonometric approximation gives convergence to Haar separately above each embedding of \(K\), and all conjugate coordinate moduli are \(p_i^{1/m}\).

Clearing negative exponents before substitution changes the specialized polynomial only by a nonzero scalar and a monomial.
For the cleared polynomial integrality of each \(p_i^{1/m}\) gives the finite upper bound at every extended prime with the preceding extension weights.
At infinity \(\log\max(|H^\sigma|,e^{-J'})\) is continuous on a compact neighborhood of the product torus, even at zeros.
Integrating in \(Y\) preserves continuity, and uniform continuity handles the radii approaching one.
Taking the upper limit first and then decreasing the cap to the logarithm proves (7) by integrability.
There is no lower-limit assertion for these specialized heights.
The end coefficients survive by avoidance, and for zero base dimension (7) is equality.

### The width bound and every geometric factor covered by it

Fix \(H\) and a single indicated factor \(Z\), adjoining its coefficients and those of the cofactor before taking limits.
With no base variables such a factor cannot exist.
Otherwise there are \(2\le t\le k\) nonzero coefficient rows.
At almost every base point the ordered coefficient estimate gives a factor at most \(2^{t-1}\), independent of the gaps between occupied exponents.
After integrating and including the identical finite maxima, the row height is at most \(\mathfrak m(H)+(k-1)\log 2\).
Under the proposed strict violation of (8) this is below \(k+1\).

I checked the simultaneous presentation at this height without assuming coprime rows.
In v284 the common analytic divisor bounds the squared coefficient sums of both quotients by one each, also for complex coefficients and common boundary zeros.
The first rows increasing rank give a triangular transformation with diagonal \(e^{-L_\sigma}\) after division.
For \(p\) independent columns the mean log modulus of a transformed nonzero maximal minor on those rows is at least \(-pT\) by the finite maxima and the product formula.
The translates use one embedding-averaged mass of total at most two.
In v284 (3) put \(\epsilon=e^{-16(k+3)}\), \(d_0=\lceil2/\epsilon\rceil\), \(J=2d_0+2\) and \(N_*=N(k+1)\).
Each failed box captures disjoint mass greater than \(\epsilon\), so there are at most \(d_0\) enlargements by \(2J+1\).
The terminal box has at most \((4J(2J+1)^{d_0}+1)^{d_0}\) elements.
At full column rank at least a quarter of the retained rows would have mean squared norm at most \(\epsilon\).
The mean log modulus of the determinant per row would be at most \(\log(\epsilon)/8+(\log 2)/2<-(k+2)\), contradicting the lower bound even with the unit specialization allowance.
The minors therefore give a short relation over the same field.
The lift keeps one connected component of overlapping contributions, with path lengths below \(N_*\).
Injectivity on sums of \(N_*\) support differences and on their sums with one input exponent preserves distinct terms and the product identity.

Since \(2e^{16(k+3)}<D_0\) and \(D_0\) is integral, \(d_0\le D_0\), hence \(N_*\le N_0\) including the ceiling.
Multiplying the pair denominators as in v284 gives \(tN_*^{t-1}\le kN_0^{k-1}=S\) as a term bound.
The new rows are proportional to the originals by the same nonzero rational function \(C(X)\) of the base alone.
Thus \(Q\) retains the occupied \(Y\)-values, has width at most \(R\), and satisfies \(Q=C H\).
A fixed finite list suffices to avoid all denominators of this identity.
The bound \(1/(64RS^2)\) is rational and nonincreasing on integer widths as required in the reduction.
For a real width ceiling one can use its integer part.

The two surviving ends of \(Z(x_m,Y)\) give a nonzero algebraic root \(y_m\).
Every such root is a root of \(H(x_m,Y)\), so the root sum and (7) give (9) independently of the choice.
For any difference \((u,j)\) of two exponents of \(Q\),
\[
 h(x_m^u y_m^j)\le \sum_i |u_i|\frac{\log p_i}{m}+|j|h(y_m)
                 \le o(1)+2R c_k(R)=o(1)+\frac{1}{32S^2}.
\]
The support is fixed, so the error is simultaneous for all pairs even with unrestricted base exponents.
If \(q\) is the actual term count, \(2\le q\le S\), all quotient heights are eventually below \(1/(16q^2)\).
For large \(m\), \(Q(x_m,y_m)=C(x_m)H(x_m,y_m)=0\) supplies a nontrivial linear relation on these \(q\) values with coefficients in the fixed field \(K\).
In v271 the Gram error counts each unordered pair twice, and the scaled row error adds \(4h_{ij}\) to \(12h_{ij}\) in (1).
If all degrees were at least \(64q^2\log(2q)\), that bound would give rank loss at most \((53/64)(1-1/q)<1\).
Thus dependence forces one small degree, without any condition on proper subsums or on distinctness of the evaluated values.

One nonzero exponent difference \((u,j)\) recurs along a subsequence since the support of \(Q\) is finite.
The bounded relative degree now bounds absolute degree because \(K\) is fixed, and the height bound leaves only finitely many quotient values.
After extraction the value is a single \(\xi\ne0\).
The case \(j=0\) contradicts degree growth for \(u\ne0\).
For either sign of \(j\ne0\), all geometric factors of \(X^uY^j-\xi\) are binomials.
Geometric irreducibility and at least three terms exclude any common factor with \(Z\).
Localization to \(\overline{\mathbb Q}(X)[Y^{\pm1}]\) cannot introduce one.
Bézout there and clearing denominators give a nonzero base polynomial vanishing at every point of the subsequence, since all coordinates of \((x_m,y_m)\) are nonzero.
Although this polynomial depends on the extracted value, it is now fixed, so eventual avoidance applies to it too.
No index of avoidance or extraction needs to be uniform in the input.
This establishes (8) for the presence of any such factor, including in products with other factors or repeated factors.

### Application and source scope

Below \(\log 2\) the content and nonzero endpoint coefficients have modulus one by the root formula.
At a strict decrease, removing a zero root or retaining a positive-measure proper factor would give a lower-degree competitor as in C933 v35.
Hence each of the \(d\) conjugates is a unit of height \(\mu/d\).
For the same representative in both sums, (2) and \(\mathfrak m(B)\ge0\) force the normalized finite sum to be at least \(\eta_k-\mu\) when the archimedean mean is at most \(\mu\).
A coefficient one makes each finite summand nonnegative.
The proposed product of binomials has height \(d(\mu/d)=\mu\) by additivity even with collisions among product exponents.
It has no eligible factor.
To exclude a shrinking sequence this way, one would need polynomials \(F\) with an eligible factor and fixed \(k\) along the sequence, for example with archimedean mean at most \(\mu\) and vanishing finite sum.
The application supplies no such construction.
A univariate input splits geometrically into linear factors and Laurent units, so neither alternative for unrestricted total logarithmic Mahler measure follows.

I checked the selected proved decisions and the relevant finding scopes for C904 v271, v276, v279, v281, v282, v284 and C933 v35.
Through the final prose newline the bodies match the reviewed digests except for v276.
Omitting only its two specialization attribution lines 337–338 in the byte comparison recovers the digest in R2209 and R2210.
Their sublevel and content passages are unchanged.
The integer results in C345 v156 and v338 serve only as comparisons.
No torsion restriction from them enters (2).

I found no unresolved source issue at the uses checked.
I used the local source inspections for statements, conventions and applicability without reopening the original editions or independently auditing their proofs.
Smy08 supplies the primitive minimal polynomial and absolute height conversion, including the leading coefficient.
For Hay59 I used the centered corollary (1.2) with the real logarithm of the modulus and integrable boundary zeros, avoiding the defective electronic theorem display.
For AV19 I used the preprint's ordered coefficient index \(0\le j\le t-1\), giving \(\binom{t-1}{j}\) for \(t\) nonzero terms after a Laurent shift.
The polynomial Bézout identity used in the final elimination is over a one-variable polynomial ring over a field after removing powers of the variable.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v285 statement](../../claims/Yin_C_G0904_v285.md#statement) | Entire working hash above, (1)–(3), all fields and dimensions, base gcd, geometric factorization, one and two values and sharpness. |
| [Finding](#finding) | [Comparing exponents](../../claims/Yin_C_G0904_v285.md#transfer) | (4)–(6), sublevel constants, truncation, frequency bound, integration and direction of factor transfer. |
| [Finding](#finding) | [Lattice reduction](../../claims/Yin_C_G0904_v285.md#reduction) | Coordinate selection, primitive kernel, signed integer elimination, norm recurrence, termination and effective minimum. |
| [Finding](#finding) | [Small tuples](../../claims/Yin_C_G0904_v285.md#points) | Relative degree growth, finite lists, individual embeddings, finite maxima and the upper limit in (7). |
| [Finding](#finding) | [Width bound](../../claims/Yin_C_G0904_v285.md#width) | (8)–(9), integer bounds, simultaneous presentation, root choice, rank threshold, extraction and elimination. |
| [Finding](#finding) | [Conjugate application](../../claims/Yin_C_G0904_v285.md#application) | Unit heights, signed finite contribution, binomial products and scope for the original question. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Joint torus height (1), signed finite maxima and field normalization only. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#multipliers) | Descent of a common divisor by its conjugate product, applied to all Laurent rows. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | Reduced pair, excluded scalar monomials, minimum (2) and attaining form (3). |
| [Finding](#finding) | [C904 v282 slices](../../claims/Yin_C_G0904_v282.md#slice) | First difference, disk bound, product formula and convexity giving the minimum. |
| [Finding](#finding) | [C904 v282 parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Coprimality and the unit-parameter example at equality. |
| [Finding](#finding) | [C904 v276 sublevel estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction in (5) for complex coefficients and integrability of log maxima. |
| [Finding](#finding) | [C904 v276 content](../../claims/Yin_C_G0904_v276.md#calibration) | Primitive products, Laurent localization and clearing a univariate Bézout identity. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | (1) and the first dependence consequence at the actual support size. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | (3)–(4), relative conjugates, extension weights and phase convergence. |
| [Finding](#finding) | [C904 v271 rank](../../claims/Yin_C_G0904_v271.md#rank) | Relation space, Gram and row errors and constants of (1). |
| [Finding](#finding) | [C904 v271 threshold](../../claims/Yin_C_G0904_v271.md#descent) | Strict relative degree threshold before any subsum reduction. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | Unreduced joint height and the count (2)–(3) at height ceiling \(k+1\). |
| [Finding](#finding) | [C904 v284 independent rows](../../claims/Yin_C_G0904_v284.md#rows) | Analytic division, triangular change and determinant lower bound (5). |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | Common mass, support size, rank contradiction and coefficients over the original field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Specialization allowance, component paths and both injectivity sets. |
| [Finding](#finding) | [C904 v284 lists](../../claims/Yin_C_G0904_v284.md#lists) | Proportional rows with one rational multiplier and total term count without coprimality. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict records (9), unit endpoints, minimal degree and irreducibility. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv math/0701397v2, primitive minimal polynomial, finite part, absolute height and fixed-degree finiteness. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2), signs and boundary roots. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | arXiv 1810.12413v1, p. 2, Theorem 1.1 and Corollary 1.1, complex coefficients in increasing exponent order. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | Ideal extension and projective height formulas only. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | Local embedding multiplicity and (16) for the height convention. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Analytic majorant and coefficient square sums as used in v282 and v284. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | Box construction (2) and explicit size bound for the common translates. |
| [Finding](#finding) | [C904 v280](../../claims/Yin_C_G0904_v280.md#lift) | Component lifting argument used in v284, without the integer length bound. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, content over a unique factorization domain. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 for the polynomial ring in one variable over the fraction field. |
| [Finding](#finding) | [C345 v156](../../claims/Yin_C_G0345_v156.md#statement) | Comparison only with the integral partial-degree result and its torsion exception. |
| [Finding](#finding) | [C345 v338](../../claims/Yin_C_G0345_v338.md#statement) | Comparison only with the integral projection result and its cyclotomic equality case. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Relative phase and rank estimates and the dependence threshold for v271. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Sublevel induction, integrable tails and primitive descent in v276. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Complex coefficients, univariate elimination and the separate specialization attribution in v276. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Signed finite normalization for v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Extension weights for v279 and the scope of the v276 citation additions. |
| [Finding](#finding) | [R2217](Yin_R_G2217_v1.md#finding) | Common divisor over a normal extension in v281. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | Slice inequalities, finite terms and sharpness for v282. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | First coefficient, convexity and the equality example in v282. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Common shifts, determinant, lift and simultaneous presentation in v284. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict decrease and the unit and irreducibility argument in C933 v35. |
