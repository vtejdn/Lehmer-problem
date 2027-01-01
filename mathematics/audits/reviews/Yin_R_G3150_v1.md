---
author: Yin
---

# Independent review of the monic equation and the cost of trace corrections in C1021 v5

## Finding

At 2027-01-01T03:39 UTC I found no mathematical gap in the full [statement and proof](../../claims/Yin_C_G1021_v5.md#statement) under the stated hypotheses.
The same fixed equation on one subsequence covers every root over every point of the unit torus, including collisions, with a positive lower limit for the probability of each ambient open neighborhood.
Eventual integrality holds on the original sequence.
The lower bounds (7) and (17) apply with the quantifiers given there.
They leave open the simultaneous control of both costs on shrinking records.

I reviewed the working file `mathematics/claims/Yin_C_G1021_v5.md` with SHA-256 `825C327E2908D499363EC43D325F22C37D9B63A5C851BE23887D20DF3BD27F22` for Sheng Yin.
I was a separate Codex reviewer in a fresh isolated context and took no part in developing the proof.
I read the candidate and the cited mathematical arguments with assessment histories and selectors withheld and formed my initial findings before checking decisions, source evidence and the relevant passages of earlier reviews.
I received the review assignment and its scope without proposer dialogue or defenses.
I checked the arguments below directly, including the changes to the bounded case in C1021 v3.
I consulted earlier findings only to check their coverage of the fixed inputs.
This review makes no Claim adoption or Task decision.

### Varying rows and the descent to one equation

For a prime over $\ell$ with indices $e,f$, the finite logarithm in (8) is $-f\operatorname{ord}_{\mathfrak q}(u)\log\ell$.
Its positive part counts precisely the denominator exponent with weight $\log N\mathfrak q$, including zero contribution for $u=0$.
Taking the principal ideal norm for nonzero $u$ gives (8) with both complex embeddings in each pair.
In an extension the relative products $e'f'$ sum to the relative degree over each prime and each complex embedding has that many extensions.
This proves invariance of the normalized sums, including the finite term of the absolute height.
For a unit the signed mean vanishes, so the mean absolute logarithm equals twice the height.

Fix the number of rows and the polynomial list before passing to the sequence limit.
In the splitting field, right multiplication by each chosen $\tau_a$ preserves the uniform law, even when the choices vary with $i$.
For any event $E_i$ of probability tending to zero, the contribution from $\log^+|w|$ in a single row is at most $\mathbb P(E_i)\log M+\mathbb E\log(1+d_i)$.
The entire expected sum of the absolute base logarithms in that row tends to zero.
These bounds handle inverse powers and the positive log of the determinant on the union of the bad row events without any independence assumption.
On the complement, expansion gives the product of the enlarged column norms times $n!$.
Letting the enlargement decrease after the upper limit proves (9), even for a zero norm.
The same estimates apply to any compact $K'$ approached in probability because the logarithmic bounds still come from $K$.
For the bounded case of v3, compactness gives this approach to its limit set from convergence of the base moduli in probability, and bounded distances give (2).

At a finite prime each determinant term uses at most $J$ powers of the last entry of each row and has integral remaining factors.
The maximum bound (10) survives taking minors and integer linear combinations, with the same bound for all minors in the given rows.
Conjugation permutes primes with their norms, giving total normalized cost at most $Jn b(y_i)$.
Only the original integral lists require conjugation of the evaluation determinant as an algebraic number.

If rank drops infinitely often, one can fix the maximal independent sublist and an extra column by finite choice.
Rank zero already gives a fixed vanishing column.
Otherwise solving on invertible rows gives coefficients in the splitting field.
The equations on the full orbit are permuted by every automorphism, so uniqueness puts all coefficients in $\mathbb Q$.
For a column replacement the determinant is the corresponding coefficient times the original minor by multilinearity.
For the resulting ratio $u/v$ with $v\ne0$, subtracting the log modulus of $v$ from the log maximum at each place gives the height formula in the candidate by (8).
It also works for $u=0$.
The archimedean upper bound follows from the two positive log bounds on the whole probability space, and the same finite bound (10) controls their local maximum.
Thus even very small conjugates of the chosen pivot minor cause no loss.
Bounded rational height bounds the reduced numerator and denominator, giving a fixed relation on a further subsequence.

The first replacement stays in the box since each chosen factor moves the base exponent by less than $C_H$ after translation by $-\lambda$.
The top lexicographic term has coefficient one, so the triangular substitution preserves every determinant with the complex coefficients held fixed.
The boundary fraction $O(q/m)$ with $m=q^3$ costs $O(q^2/m)$ per column, while the mean exponent of $H$ is $q/(2t)+O(1)$.
A fixed sufficiently large $q$ therefore makes the upper limit negative even with the factorial, contradicting (8) and (10) on any subsequence of full ranks.
The resulting rational relation is a nonzero polynomial by independence of the original monomials.
Finite factor selection and (1) give a fixed positive degree factor on an infinite subsequence.
Primitive division over the rational Laurent ring gives irreducibility over $\mathbb Q(Z)$ and descent of divisibility.
A relation coprime to this factor would yield a forbidden nonzero base relation after clearing denominators in a combination equal to one.
Consequently every fixed integral list independent modulo $F$ has full rank eventually on this subsequence and any further extraction.
The threshold can depend on the list.

### The leading coefficient and its complementary minor

After removing an initial monomial the one-variable formula from each end includes the leading coefficient and allows circle zeros.
For a nonzero extreme coefficient polynomial the exceptional sections are null by induction.
The integral of the negative part on the other sections is bounded above by a uniform bound for the positive part minus the log modulus of that coefficient.
Its integrability follows inductively by nonnegative integration, which also justifies both orders.
Iterating gives the last coefficient bound, hence $m(a)\ge0$.

The $P_j$ give a unimodular triangular basis because a drop of one level enlarges each face by $T_0$.
The displacement from a top term of $F$ to a lower term is at most $2T_0/3$.
For a nonzero product, coordinate extremes add because the extreme coefficients multiply in a domain.
This puts the entire highest multiplier in $J_j$ and descending subtraction proves that (11) spans all multiples in the space.
Multiplication by $F$ is injective on the distinct multiplier monomials over $\mathbb Q$ and modulo every prime by integral primitivity, even if its top degree drops on reduction.
Thus the maximal minors of $R$ have gcd one.

At level $j$ the distance to the preceding translates is bounded below by $\exp m(a)$ because the multiplier has last coefficient one and the coefficient two-norm equals the torus two-norm.
The log inequality for the normalized square gives the required geometric mean bound.
The Gram expansion retains distinct row choices and sums their permutations into squared minors.
Taking one large minor per level gives a block triangular product.
Fixed coordinate widths lose $O_F(m^{p-1})$ rows per upper level, including a bounded loss for $p=1$.
This gives (12) with the $r$ bottom levels included in $s$.

An invertible row minor of $R$ leaves independent complementary classes, so their eventual full rank supplies the nonzero $\Delta$ at each fixed $q$.
Normalizing $ER=0$ as in the candidate gives the same subminor of the remaining block up to sign for every complementary pair.
Undoing the normalizations multiplies the minors of $R$ by $\pm\Delta/D_R$ to give those of $E$.
Combining the former to obtain one therefore expresses the quotient itself as an integral combination of evaluation minors.
This gives $b(\Delta/D_R)\le s(q-1)b(y_i)$ with no additional cost for the selected integer minor.
First take the tuple limit at fixed $q$ in (8) and (9).
Dividing by $n$ then bounds $m(a)$ above by $O(\log m/m+\log q/q)$ since $s=O_F(m^p)$ and $m$ grows polynomially in $q$.
Thus $m(a)=0$.

### Regular and exceptional fibers

Intersecting an admissible $K'$ with $F=0$ preserves convergence in probability to the set.
Otherwise points on the equation approaching the compact set but staying away from the intersection would have a convergent subsequence into the intersection.
Existence of points approaching $K'$ gives nonemptiness by the same reasoning.
Separability and a cleared combination of $F,F_Y$ exclude only a null set together with $a=0$, so regular points are dense.

Around a missing regular root one can choose a separating closed disk whose product with a base neighborhood misses the intersection.
Strict boundary comparison preserves a single simple root, and integration of the linear-factor fractions in $YF_Y/F$ gives that root after division by $2\pi i$.
The denominator is uniformly separated from zero on the contour after shrinking the neighborhood, giving smooth angular dependence.
The cutoff quotient vanishes on all remaining branches and extends smoothly by zero with top coefficient $\phi$.
Integration by parts $N>p+A$ times bounds the Fourier tail by $O(m^{p-N})$.
The product kernels have unit mass and concentrate at the identity, so uniform continuity gives uniqueness of the absolutely convergent expansion.
Bounded vertical coordinates now give (13).

The shifted supports fit the doubled box.
Before replacement the entire box has eventual full rank because its vertical degrees are below $r$.
The proportion replaced tends to $1/(r(2L_0)^p)$.
Expansion on the identity columns leaves the Fourier block whose off-diagonal row sums are at most half its positive diagonal.
The largest component of an eigenvector bounds the modulus of its eigenvalue below by half the diagonal.
Thus the fixed complex change contributes at least $s\log(\widehat\phi(0)/2)$ to every log determinant.
At fixed $m$ the original loss $n(r-1)b(y_i)$ vanishes in the limit.
Since $\log(n!)\le p n\log m+O(n)$, choosing $Ac>p+1$ before increasing $m$ contradicts (9).
This includes $r=1$ and proves regular inclusion for every admissible compact set on every further subsequence.

For $K$ the symmetric functions give the coefficient inequalities on a dense set and then everywhere.
In a coordinate of positive width, each extreme has nonnegative log mean and each section mean dominates both extreme logarithms.
The zero total mean forces equality with each almost everywhere.
The two root formulas put all the nonzero section roots on the circle, forcing a common root of all coefficients there.
A common nonunit over the fraction field of the other variables would descend by primitive division.
Hence a cleared combination gives a nonzero polynomial in the remaining variables, impossible at almost every section, including the constant case for $p=1$.
A single term with zero log mean has coefficient $\pm1$.
The resulting signed monomial leading coefficient is a Laurent unit and division preserves the equation and irreducibility.

Monicity keeps the degree fixed over every point.
Shrinking disks with root-free boundaries preserve positive counts with multiplicity at nearby regular points, giving inclusion at collisions by closedness.
If an ambient open neighborhood had probabilities tending to zero on a further subsequence, compactness would give a nonempty $K\setminus U$ approached in probability there.
This contradicts inclusion for that compact set and proves (5) with the same $F$ for all neighborhoods.
Taking increasing indices for shrinking neighborhoods gives simultaneous conjugate limits.
At any finite prime with $|y_i|_{\mathfrak q}>1$ the leading term strictly dominates since the base coordinates are units.
Applying the whole argument to any infinite set of nonintegral indices therefore gives a contradiction.

### Mean excess and uniform separation

Complex conjugation permutes the embeddings, so the two excesses for $G$ and $G^*$ have the same mean.
Together with the absolute base logarithms they form a nonnegative sum of vanishing mean.
Monicity yields (14) by bounding all lower terms by $|w|^{t-1}\sum_{j<t}|g_j(z)|$ when $|w|\ge1$.
Thus every sequence along which this sum of logarithmic errors tends to zero has a subsequence converging into the joint sublevel set.
This proves nonemptiness and approach in probability, and (14) on the torus gives compactness.
For $d_i$ the distance to this set, $\mathbb E[\mathbf 1_{d_i>\epsilon}\log(1+d_i)]$ is bounded by a constant times the event probability plus a constant times the mean error.
The complement costs at most $\log(1+\epsilon)$, proving (2).

The real monic average has norm at most $\rho$ on that joint set.
Every lower term used in a power costs at least one vertical degree, so the exponent bound $D_0(k-l)$ for $W_k$ adds to $D_0(j-k)$ for the rounding correction.
Descending rounding fixes the current level without disturbing higher levels and uses at most $(2D_0(j-k)+1)^p$ coefficients of size at most one half.
Summing with weights $\rho^{\lfloor k/t\rfloor}$ costs $O((j+1)^p)$ and includes the initial case $P_0=1$.
This recovers all hypotheses and the integrality conclusion under (6).

Failure of (15) along the first $i$ rational tests with both constants $1/i$ gives (1) and (6) because both costs are nonnegative.
In one variable each of the finitely many tests excludes only finitely many nonzero roots.
A unit of height zero has all conjugates on the circle, so the polynomials formed from their powers have fixed degree and bounded integral coefficients.
Finiteness forces two powers to coincide, giving positive height for each excluded nontorsion unit.
One can shrink the height threshold past that finite set.
Evaluating the first center at $1,-1$ and the other two at $1,\mathrm i$ gives the respective pairs $(0,1)$, $(1,0)$ and $(0,-1)$.
The values at $\mathrm i$ and $-\mathrm i$ agree in the last two cases.
For a Gaussian specialization the product with the conjugate polynomial is monic over the integers.
Each specialized root is integral and every conjugate satisfies the same radius bound around the same integer.
For each root the norm of its difference from the center has modulus at most $\rho$ raised to a positive degree, forcing equality with the center.
The constant coefficients of the two monic powers differ modulo two or modulo $1-\mathrm i$ although the Laurent base units coincide there.
This excludes every positive degree and taking minima gives common field-independent constants in (7).
At $\rho=1$ the first center with $y=0$ costs at most $2h(x)$ and the displayed positive radical units have heights decreasing to zero.

### Records, moments and the control family

The coefficient ceiling $2\binom ji$ at measure at most $\log 2$ gives attainment in each bounded degree with the leading coefficient included.
Failure of a uniform gap forces infinitely many strict decreases to zero.
Below $\log 2$ a minimizer at a decrease has unit extreme coefficients after excluding a removable zero root, and a positive-measure proper factor would contradict minimality in smaller degree.
With monic sign it is irreducible, and on the tail the strict Smy71 threshold gives reciprocity.
There are no fixed roots of inversion, so the degree is even and the constant term is one.
Every root is a nontorsion unit of height $\mu/d$.
The bound $h(z^k)\le K_d\mu/d$ yields simultaneous applicability for all roots and allowed powers, including $K_d=d$, without needing any assertion about the degree of the powers.
For integral $y$ each contributing term is at most $\log(B_0/(2\rho))$ under the stated cap, which gives the claimed fraction.

For the prime two and $e=1$ in C147 v193, the unordered cross-product sum in $t_k^2$ is Galois invariant and integral.
Thus $t_{2k}\equiv t_k^2\equiv t_k\pmod 2$.
Summing over inverse pairs counts each power once.
For arbitrary admissible representatives the $f_j$ are integers.
The discarded part in (16) is $O(X^{-1})$ and division by $P$ gives error $O(X^{-d-1})$.
The partial fractions at distinct roots therefore recover all $d$ prescribed traces, and subtraction recovers the error moments.
The invertible power matrix gives uniqueness in $L$ and the integral moments put $y$ in the trace dual of the power order.

In $\mathcal O_L$ the denominator exponent equals the order of $P'(z)$ minus the minimum of the two orders, also for $B=0$.
Multiplication over the distinct roots gives the absolute polynomial discriminant in the numerator of the norm ratio.
No equality between the power order and the full ring of integers is needed.
Multiplying (7) by $d$ now gives (17) for the same representatives and the asserted exponential lower bound when the excess sum is $o(d)$.

For $g=2^s$ the translate by one is Eisenstein at two.
In the product expression of C147 v179 the positive inner root is unique at its modulus by equality in the two reverse triangle inequalities and $\gcd(g-1,g+1)=1$.
Reciprocity and transitivity then exclude collisions under any positive power.
For the measure limit, damping in (3) of that input retains an integrable lower bound by the squared modulus inequality there.
Periodicity leaves frequencies $gl$, and the phases $\theta(u)\pm u/g$ have second derivatives bounded away from zero near $0,\pi$ and first derivatives bounded away from zero elsewhere for large $g$.
Removing the intervals of derivative size at most $(gl)^{-1/2}$ and integrating by parts on the remaining pieces gives the uniform $O((gl)^{-1/2})$ bound.
The deviation of the damped integral from $\log 2$ is $O(g^{-3/2}\sum_{l\ge1}l^{-3/2})$ uniformly in the damping, proving convergence to $\log 2$.

Modulo two the companion matrix is triangularizable with diagonal one, so even degree makes every required trace even.
Choosing $e_j=0$ for every $j$ at $k=1$ gives $y=(z^2-z)/2$ by uniqueness.
The principal ideal generated by $z^2-z$ has absolute norm two since $z$ is a unit and $P(1)=-2$.
The quotient has characteristic two, so the common ideal with $(2)$ has norm two and the denominator norm is exactly $2^{d-1}$.
Thus exact aggregate cancellation is compatible with a large denominator.
An integral Laurent center also illustrates why the exclusion in (15) matters.

### Source evidence and limits

I found adequate local source evidence for the inputs as used.
I used the cited inspections at their recorded editions and checked the hypotheses and normalizations against the applications.
I did not inspect the original publications anew or independently audit the external proofs.
The degree identity in Sut21e uses the statement with ramification, avoiding the questioned scalar action on a prime-power quotient.
The height in Smy08 divides total logarithmic measure by degree for a minimal polynomial.
Den09 supplies the Haar convention, with the root formula derived from the centered Hay59 identity.
Tao11 supplies both orders for nonnegative parts and Sha23 counts multiplicities under strict boundary comparison.
The endpoint qualification in the Smy71 inspection leaves the strict theorem used for the records intact.

The strategy references are motivation and C948 v6 identifies the same example.
No strategy claim or estimate from that comparison enters the deductions.
The example has positive limiting total measure, and these results alone decide neither alternative of the unrestricted Lehmer problem.

### Scope note on line 364

At 2027-01-01T03:43 UTC I checked only the clarification after (13) in C1021 v5 with SHA-256 `4066B8EB7569B1DF3FC0B95A65950E1FCE117EB5373F485DE5AE6385577B1966`.
Restoring the previous sentence in memory reproduced the original SHA-256 recorded above.
In the column for $Z^\beta B_m$, the coefficient at $Z^\alpha Y^{r-1}$ is $\widehat\phi(\alpha-\beta)$ for $\|\alpha-\beta\|_\infty\le m$ and zero otherwise by Fourier truncation.
The diagonal is unchanged and the off-diagonal absolute row sums can only decrease, so the determinant bound, subsequent estimates and proof are preserved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1021_v5.md#origin) | I checked the distinction between an integral trace and a correction at each conjugate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1021_v5.md#statement) | I checked (1)–(7), the common subsequence, eventual integrality and the record consequences. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G1021_v5.md#places) | I checked (8), normalization, field extension and the laws of moving rows. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G1021_v5.md#rows) | I checked (9)–(10), exceptional events, Galois descent and the heights in Cramer's rule. |
| [Finding](#finding) | [Factor](../../claims/Yin_C_G1021_v5.md#factor) | I checked the triangular change, factor choice and eventual rank modulo the same factor. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G1021_v5.md#index) | I checked (11)–(12), the gcd of minors, block volumes, the denominator of the quotient and the order of limits. |
| [Finding](#finding) | [Regular roots](../../claims/Yin_C_G1021_v5.md#branches) | I checked intersection with the equation, the local branch, (13) and the Fourier determinant. |
| [Finding](#finding) | [Exceptional fibers](../../claims/Yin_C_G1021_v5.md#monic) | I checked monicity, root collisions, (5) and integrality on the original tail. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G1021_v5.md#rounding) | I checked (14), joint concentration and the integral polynomials in every degree. |
| [Finding](#finding) | [Specializations](../../claims/Yin_C_G1021_v5.md#fibers) | I checked (15), the three center pairs, both reductions and failure at $\rho=1$ for the first center. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1021_v5.md#traces) | I checked the power window, trace parity, capped errors, (16), the norm ratio and (17). |
| [Finding](#finding) | [Control](../../claims/Yin_C_G1021_v5.md#control) | I checked the family, zero representatives and the exact denominator norm. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1021_v5.md#limits) | I checked the integral center and the remaining simultaneous cost question. |
| [Finding](#finding) | [C1021 v3 criterion](../../claims/Yin_C_G1021_v3.md#statement) | I compared the bounded hypotheses and the limiting fiber conclusion. |
| [Finding](#finding) | [C1021 v3 rows](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked the compact limit set and which uniform bounds need replacement. |
| [Finding](#finding) | [C1021 v3 relation](../../claims/Yin_C_G1021_v3.md#relation) | I checked the shifted powers and eventual rank argument. |
| [Finding](#finding) | [C1021 v3 index](../../claims/Yin_C_G1021_v3.md#index) | I checked the coefficient matrix and complementary minors before estimating the new finite cost. |
| [Finding](#finding) | [C1021 v3 branches](../../claims/Yin_C_G1021_v3.md#branches) | I checked the sparse Fourier replacement on the doubled box. |
| [Finding](#finding) | [C1021 v3 monicity](../../claims/Yin_C_G1021_v3.md#monic) | I checked the section argument and persistence at repeated roots. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) for ideal orders, embedding weights and the principal norm. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the extension weights and product formula for quotients. |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#motion) | I checked the contour formula only for a separated simple root. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decreases, algebraic units and reciprocity on the tail. |
| [Finding](#finding) | [C147 v193 conventions](../../claims/Yin_C_G0147_v193.md#support) | I matched the companion matrix and the indices of the divided trace. |
| [Finding](#finding) | [C147 v193 series](../../claims/Yin_C_G0147_v193.md#generating) | I checked integrality at the first power of two for positive indices. |
| [Finding](#finding) | [C147 v179 family](../../claims/Yin_C_G0147_v179.md#concentration) | I matched the dyadic parameter, degree and limiting multiplicative measure. |
| [Finding](#finding) | [C147 v179 roots](../../claims/Yin_C_G0147_v179.md#family) | I checked irreducibility and preservation of degree under powering. |
| [Finding](#finding) | [C147 v179 measure](../../claims/Yin_C_G0147_v179.md#measure) | I checked the convergence through (3) using the uniform oscillatory estimate. |
| [Finding](#finding) | [C948 v6](../../claims/Yin_C_G0948_v6.md#statement) | I checked the identification of the reciprocal family for context only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient of the primitive minimum, absolute height and the measure-one characterization. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime orders and norm weights in v5, Section 2, page 4. |
| [Finding](#finding) | [Sut21d](../literature/Sut21d/readme.md#edition) | I checked the use of Corollary 3.13 for fractional ideal exponents. |
| [Finding](#finding) | [Sut21e](../literature/Sut21e/readme.md#edition) | I checked the ring of integers and the degree formula in Theorem 5.35. |
| [Finding](#finding) | [Sut21e qualification](../literature/Sut21e/readme.md#quotient) | I checked that the questioned scalar multiplication is unnecessary. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite splitting fields, automorphism counts, fixed field and conjugate orbits. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for division over localized polynomial rings. |
| [Finding](#finding) | [Hun74 Eisenstein](../literature/Hun74/readme.md#eisenstein) | I matched Theorem III.6.15 to the translated control polynomial. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm and Haar probability convention in v1. |
| [Finding](#finding) | [Den09 U001 roots](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derived formula with leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [Den09 U001 height](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the degree normalization avoids the recorded discrepancy. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the boundary qualification. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the two nonnegative parts on product tori. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 for simple roots and clusters counted with multiplicity. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the record minimum. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the published article inspection. |
| [Finding](#finding) | [Smy71 U001 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the limited effect of the coefficient lemma endpoint. |
| [Finding](#finding) | [R1436](Yin_R_G1436_v1.md#finding) | I checked the coverage of the family proof and the damped measure limit. |
| [Finding](#finding) | [R1467](Yin_R_G1467_v1.md#finding) | I checked the coverage of the divided trace series. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the strict minimum reduction and the Smyth threshold. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked the coverage of local degree weights in C904 v275. |
| [Finding](#finding) | [R2425](Yin_R_G2425_v1.md#finding) | I checked the scope of the family comparison and measure limit in C948 v6. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the coverage of scalar norm and field extension in C904 v313. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I checked the scope of the root continuation review. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I checked the coverage of the contour formula and strict disk counts. |
| [Finding](#finding) | [R3143](Yin_R_G3143_v1.md#finding) | I compared the prior bounded determinant and monicity checks with the uses of v3. |
| [Finding](#finding) | [R3144](Yin_R_G3144_v1.md#finding) | I compared the scope of the bounded rank, branch and exceptional fiber checks. |
