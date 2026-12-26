---
author: Yin
---

# Independent review of the absolute Mahler height gap for sparse projections

## Finding

At 2026-12-26T19:50 UTC I found **no mathematical gap** in the [full working version of C904 v285](../../claims/Yin_C_G0904_v285.md#statement).
This includes the gap after removing base content, the binomial alternative, the sharp two-row constant, the effective bounds (4)–(9) and the application with its stated limitation.
The bound is uniform for fixed projected support size.
The proof gives neither a degree-independent gap for total logarithmic Mahler measure on all nonzero integer polynomials nor a family attaining arbitrarily small positive total measures.
This review makes no Task decision.

Sheng Yin is the human author of this record.
I reviewed the proof as a separate Codex agent in an isolated context and took no part in its development or repair.
I checked the entire 20,010-byte candidate at SHA-256 `5B661DB421CE325CA85542A5A0083E25E57FEE05D9D61FC05B81E6ADB7467EB4`.
I received the fixed input, the questions to challenge, the human requirements and the main agent's startup facts.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories excluded.
Only then did I check the fixed input selections, source evidence and the earlier findings at the interfaces listed below.
I used no development dialogue or author defense.

### Places, content and the two-row case

All logarithms are natural and the torus measures are Haar probabilities.
At a prime above \(p\), summing the normalized logarithm \(-\operatorname{ord}_{\mathfrak p}(c)\log p/e\) with multiplicity \(ef\) gives the finite convention in (1).
The maximum uses the minimum order, even when that minimum is positive.
In an extension \(E/K\), each minimum scales by the relative ramification index and the log norm by the relative residue degree.
The sum of the relative products \(ef\) above each prime is \([E:K]\), also the number of extensions of each complex embedding.
Thus the single division by the field degree is correct, counting both embeddings of a complex pair.
The product formula cancels scalars, and Laurent monomials preserve the coefficient list and torus moduli.
When each factor is scaled to local maximum one, the reductions have nonzero product in a Laurent domain, proving multiplicativity of the finite maxima.

For each fixed nonzero polynomial the sublevel estimate after rescaling gives a null zero set and an integrable logarithm.
Thus integrating the logarithm of a product gives additivity at infinity.
Successive reversal of ordinary slices puts a leading coefficient at the center for Jensen's formula, away from null sets where that coefficient vanishes.
The resulting lower bound uses the same lexicographic coefficient at every embedding, so the finite maxima and the product formula give nonnegativity.
In a splitting field a one-variable polynomial is a Laurent unit times linear factors.
Each \(Y-y\) contributes \(\log^+|\sigma y|\) at infinity and \(\log^+|y|_{\mathfrak p}\) at finite primes.
Averaging and adding shows that **each** nonzero root contributes its full absolute height, with multiplicity, even if the original polynomial is nonmonic.

A common geometric base divisor after division by \(B\) would be defined over some finite normal extension.
The product of its conjugates there remains a nonunit and divides the corresponding power of every reduced row with invariant quotients.
Unique factorization over \(K\) then contradicts the gcd condition.
Conversely a base divisor of the polynomial divides every row by coefficient comparison.
Removing \(B\) preserves the projected support and every factor involving \(Y\), and subtracts precisely \(\mathfrak m(B)\).
Over the algebraic closure, splitting along the primitive exponent difference and completing it to a basis leaves only binomial factors of a binomial.
Every nonzero character has uniform circle distribution, even when nonprimitive.
Together with the finite maxima this proves (3), including repeated factors and the empty product for \(s=1\).
An exception restricted to torsion translates would fail already for \(Y-2^{1/n}\), of height \((\log 2)/n\).

For two rows, the nonzero difference \(a_2-a_1\) gives the circle integral \(\log\max(|B_1|,|B_2|)\) almost everywhere, and the finite maxima coincide.
A scalar monomial ratio of reduced rows forces both rows to be units.
This includes the case of no base variables.
Otherwise the reduced pair satisfies v282 (2).
In its proof the nonzero first difference gives \(0<|d_j|\le 1-(ae)^2\).
The product formula bounds the means of the negative logarithms of \(|d_j|\) and \(ae\) by \(2T\), since both \(f_0g_0\) and \(\Delta\) in v282 (8) are bounded at each prime by the squared coefficient maximum.
Convexity and decrease of \(q(t)=-\log(1-e^{-2t})\) give \(2T\ge q(2T)\) with crossing at \(\log\varphi\).
For the proposed example the two rows have constant combination \(1-\lambda^2=\lambda\), so linearity and primitivity give geometric irreducibility.
The unit \(\lambda\) has real images \(\varphi^{-1},-\varphi\).
The two rows have equal moduli on the circle at each image, the finite maxima are one, and the two means are \(0,\log\varphi\) with equal weights.
This attains the claimed \(\eta_2\).

### Transferring the height and reducing the dimension

For a sublevel set of measure \(\delta>0\), bad translates in v276 contribute at most \(\delta^2/4\) to a mean intersection of \(\delta^2\).
A remaining translate gives intersection at least \(\delta^2/2\) and deletes one term at cost \(8t/\delta\) while retaining the coefficient of modulus one.
The trivial bound for thresholds at least one permits the induction even when \(8t/\delta\ge1\).
It gives \(\delta^{2+\lambda}\le32\,8^\lambda t^\lambda\).
Since \(32\,8^\lambda\le16^{2+\lambda}\), the constant stays 16 and the recurrence from one gives \(\lambda_k=1/(2^k-1)\).
Fewer occupied terms improve the exponent for \(0<t<1\).

With \(z=|p|^2/k^2\), the small part at \(z\le j^{-1/2}\) costs at most \(16k^{\lambda_k}j^{-\beta}\).
On its complement \((1-z)^j\le e^{-\sqrt j}\le j^{-\beta}\).
The nonnegative series for \(-\log z\) therefore gives the tail \((16k+1)J^{-\beta}/(2\beta)\) in (5).
All frequencies through order \(J\) are sums of at most \(J\) exponent differences, of maximum norm at most \(2JL\).
Only a nonzero frequency mapping to zero could change the integral of the truncation.
The same upper approximation to the two integrals puts their difference in \([-E(J),E(J)]\).

An entire fiber can vanish even after removing the gcd, as for \((X_1-1)+(X_2-1)Y\) at \((1,1)\).
At each embedding such fibers lie in the zero set of a fixed nonzero row and are null.
On other fibers one may discard any zero rows.
The log of the normalizing maximum is bounded above by a constant and below by the integrable log modulus of any one fixed row almost everywhere.
This justifies integration and removal of the common normalization.
Distinct images preserve all coefficient entries at finite primes, and averaging the common error bound over the embeddings proves (6).

The factor implication uses only the forward map on Laurent products.
A factor cannot map to zero because \(F\ne0\).
A base factor stays in the base, and a binomial maps to a unit or a binomial whose irreducible factors are binomials.
Thus a nonbinomial geometric factor involving \(Y\) in the image forces one involving \(Z\) upstairs.
Arbitrarily many new binomial factors in the image are harmless.
For example \(1+Z_1+Z_2\) is geometrically irreducible, yet \(Z_1\mapsto Y,\ Z_2\mapsto Y^n\) gives \(1+Y+Y^n\) with \(n\) linear factors over the algebraic closure, counted with multiplicity, for \(n\ge2\).
Even the shortest nonzero kernel vector has maximum norm \(n\) here.
The proof never needs the reverse implication.

The chosen factor has positive width in some \(Z\)-coordinate.
The two extreme coefficients multiply without cancellation in a domain, so that coordinate in \(F_0\) has width in \([1,2L]\) and at most \(k\) occupied values.
With \(J(L)\) as given, \(E(J(L))\le c_k(2L)/2\).
A short relation stays in the kernel after division by its content because the target lattice is torsion-free.
In each two-coordinate operation, write \(a'=a/g,\ b'=b/g\).
Choosing \(0\le u<|b'|\) in \(ua'+wb'=1\) gives \(|w|\le a'\), including \(|b'|=1\).
The matrix has determinant one, the running gcd stays at most \(2JL\), and the sum of absolute entries in each row is at most \(4JL\).
Swaps and sign changes cost no norm increase, giving the asserted \(L(4JL)^k\) bound.

For the primitive relation \(v\), \(U^{-1}e_1=v\), so deletion changes each original preimage only by a multiple of \(v\) after applying \(U^{-1}\).
The images remain distinct.
A nonzero kernel in dimension one would identify every image, impossible for \(s\ge2\).
There are at most \(s\le k\) tests, and only the terminal comparison with \(F\) incurs error.
For positive integer widths \(c_k(R)=1/(64RS^2)\) is rational, positive, nonincreasing and at most one.
The minimum over the first \(k\) bounds is positive and computable using \(1/\beta=4(2^k-1)\) and the integer width arguments \(2L\).
For \(k=1\) the gap condition is vacuous.

### Avoidance and averaging over the base points

For fixed \(u\ne0\), \((x_m^u)^m=\prod_i p_i^{u_i}\) is positive rational and different from one.
Thus \(x_m^u\) is nontorsion and its height tends to zero.
Bounded absolute degree on a subsequence would leave only finitely many primitive minimal polynomials by the coefficient bounds from the root product.
A fixed nontorsion value cannot have height zero, by applying the same finiteness to its powers.
Hence the degrees grow even relative to any fixed number field.
After adjoining the finitely many coefficients of the polynomials to avoid, v271 (1) gives a dimension loss tending to zero on every fixed support of size at least two.
That loss is integral, and a single monomial never vanishes.
This proves eventual avoidance, including for any one further fixed polynomial obtained after subsequence extraction.

Write \(E_m=K(x_m)\) with \(K\) fixed.
Above a fixed embedding of \(K\), each image of \(x_m^u\) occurs \([E_m:K(x_m^u)]\) times among the embeddings of \(E_m\).
For \(u\ne0\), v271 (3) bounds the average squared phase mean by \(6h(x_m^u)+3\log(2d_m)/d_m\), where \(d_m=[K(x_m^u):K]\).
Each individual squared mean is bounded by \(D\) times this vanishing quantity.
This checks joint convergence of the phases by all characters without assuming independence of the radicals.
All conjugate moduli equal the prescribed radii tending to one.
For a fixed lower cap, the log modulus with that cap is continuous even at zeros on a compact product of annuli and the \(Y\)-circle.
Integrating in \(Y\) preserves continuity.
Weak convergence gives the capped limit, which bounds the uncapped limsup from above.
Decreasing the cap to \(-\infty\) in the limit integral is justified by logarithmic integrability.

One must clear negative base powers **before** bounding finite maxima.
The clearing monomial specializes to a nonzero scalar times a Laurent monomial, preserving the total height by the product formula.
For the shifted polynomial, all \(x_{m,i}\) are integral and ultrametricity bounds every specialized coefficient by the original local maximum in \(E_m\).
The relative \(ef\) count above gives precisely the original normalized finite upper bound.
Specializations are eventually nonzero by avoidance of the end coefficients.
This proves (7) with the needed sign, without any interchange of an uncapped singular limit and the embedding average.
In the absence of base variables (7) is equality, and a single Laurent variable has no nonbinomial geometric factor.

### The width estimate and the root of the chosen factor

There are \(2\le t\le k\) occupied rows of \(H\), and at least one base variable under the factor hypothesis.
At a nonzero complex fiber \(P\) with \(l\) surviving rows, AV19 gives \(|c_i|\le\binom{l-1}{i}M(P)\le2^{k-1}M(P)\) in increasing exponent order, starting at \(i=0\).
A shift handles negative exponents and for a single term \(M(P)=|c_0|\).
The input allows complex coefficients and arbitrary gaps.
Taking logarithms, integrating off the null exceptional fibers and adding the same finite maxima gives
\[
 T(\text{rows})\le\mathfrak m(H)+(k-1)\log 2\le k+1
\]
under the strict small-height assumption.
At \(H_{\rm bound}=k+1\) the integer \(d_0\) in v284 (3) is \(\lceil2e^{16(k+3)}\rceil\le D_0\).
Both subsequent size expressions increase with this integer, so \(N(k+1)\le N_0\).

The pair construction of v284 uses a common set of shifts for all embeddings.
Division by the analytic denominator acts triangularly on the successive rank-increasing rows, multiplying each maximal minor by \(e^{-pL_\sigma}\) for rank \(p\).
For full column rank at least \(p/4\) rows have mean squared norm at most \(\epsilon\), giving the mean log determinant per row at most \(\frac18\log\epsilon+\frac12\log2<-(H_{\rm bound}+1)\).
This contradicts the finite-place product-formula lower bound even with the specialization allowance.
The cofactor relation and the injective lift of one connected component give the pair over \(K\).
In the simultaneous construction each new row uses one factor from each of \(t-1\) pairs, so the count is at most \(tN(k+1)^{t-1}\le S\).
In particular \(C=D_1/F_1\) in the notation of v284 need only be rational in the base.
It is nonzero and preserves exactly the occupied \(Y\)-exponents.
No sparsity or coprimality assumption on the chosen geometric factor enters this count.

Fix the field containing the factorization \(H=Z\cdot H_1\) up to Laurent units, then fix \(Q\) before varying \(m\).
Avoid the end coefficients of \(H,Z\) and the numerator and denominator of \(C\).
The specialized \(Z\) still has positive width and nonzero ends, hence a nonzero algebraic root \(y_m\).
It is a root of both \(H(x_m,Y)\) and \(Q(x_m,Y)\).
This choice matters, since an arbitrary root of \((Y-1)(1+X+Y)\) could come from the factor \(Y-1\) alone.
No irreducibility of the specialized factor is assumed.
The sum-of-heights identity over a splitting field and (7) give (9) simultaneously for every permitted root.

Let \(q\) count the terms of \(Q\), so \(2\le q\le S\).
The monomial values give a dependence over the fixed \(K\), even if some monomial values coincide or a proper subsum vanishes.
Every difference \((u,j)\) of distinct exponents has \(|j|\le R\), and uniformly over this finite set
\[
 h(x_m^u y_m^j)
 \le m^{-1}\sum_i |u_i|\log p_i+R h(y_m)
 <\frac{1}{16S^2}\le \frac{1}{16q^2}
\]
eventually, since \(R h(y_m)<2R c_k(R)=1/(32 S^2)\) and the base term tends to zero.
If all relative degrees were at least \(64q^2\log(2q)\), v271 (1) would bound the loss by \((53/64)(1-1/q)<1\).
Thus the single-quotient conclusion applies, with upper bound \(64S^2\log(2S)\).
There is no need for the stronger assertion about minimal relations.

A fixed nonzero exponent difference recurs on an infinite subsequence.
The absolute degrees there are bounded by \(D\) times the relative bound, with \(D\) fixed for this \(H\).
Bounded height gives a further subsequence with a single value \(\xi\ne0\).
The case \(j=0\) contradicts degree growth for \(x_m^u\).
For \(j\ne0\), every geometric irreducible factor of \(X^uY^j-\xi\) is binomial, so none equals \(Z\).
Localization at nonzero base polynomials preserves coprimality by unique factorization.
Bézout in \(\overline{\mathbb Q}(X)[Y^{\pm1}]\) and clearing denominators give a combination equal to a fixed nonzero base polynomial.
It must vanish on the entire subsequence, contradicting avoidance.
Any new common factor on a fiber would require that base polynomial to vanish there.
It uses no bound on when avoidance starts, so all dependence on the field, widths in the base and coefficients disappears from (8).

### Application and source scope

At bounded degree the coefficient bounds for measure at most \(\log 2\) give finitely many integer polynomials, including the constant two.
Thus failure of the unrestricted gap would supply strict decreases to zero.
For a strict record below \(\log 2\), the leading and constant coefficients have modulus one, since a zero root is removable and either larger modulus costs at least \(\log 2\).
A proper factorization would yield a lower-degree positive competitor.
The \(d\) conjugates are therefore units of height \(\mu/d\).
With the same scalar representative in both sums, (2) and \(\mathfrak m(B)\ge0\) force the displayed finite contribution to be at least \(\eta_k-\mu\).
A coefficient one makes each finite summand nonnegative.
Vanishing finite contribution under the stated archimedean bound would contradict shrinkage for fixed \(k\) if the required geometric factor were present.
For the product of the \(d\) binomials each \(v_i\ne0\) gives height \(h(\alpha_i)\) by the character calculation, even in a divisible direction.
Their sum is \(\mu\), with no base divisor left except a unit.
The required new relation has not been constructed, and over the algebraic closure the original univariate input itself has only binomial factors up to units.

I found no unresolved source issue for these uses.
I accept the stated external inputs on the recorded primary-source inspections and checked their hypotheses and normalization here.
Smy08 supplies the primitive minimal polynomial convention and the local weights.
For Hay59 I used the centered formula (1.2) and its boundary-zero qualification, accounting for the defective electronic display of Theorem 1.
For AV19 I checked the statement recorded for the [29 October 2018 preprint](../literature/AV19/readme.md#edition), page 2, Theorem 1.1 and Corollary 1.1.
The recorded induction pairs the derivative of the shifted polynomial with that of its reversal, whose weights at position \(i\) sum to the full span.
Pascal's identity explains why the resulting binomial coefficient uses position alone.
I did not reopen the originals or independently audit the external proofs, including the derivative inequality cited in AV19.

The selected decisions for C904 v271, v276, v279, v281, v282, v284 and C933 v35 identify proved inputs at the relevant sections.
I compared the prior findings and bindings only at the scopes below.
Through their last prose newlines the mathematical bodies match the working digests in those reviews except for v276.
Omitting lines 337–338 from the byte comparison alone recovers the digest in R2209 and R2210.
The two sections used here precede those lines, and the attribution question in R2210 concerns a different specialization argument.
I checked the translation and content arguments directly.
The integer-coefficient results in C345 serve only as comparisons.
The opening Task and strategy references supply context and play no role in the deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v285 statement](../../claims/Yin_C_G0904_v285.md#statement) | All quantifiers, (1)–(3), base content, binomial factors and the sharp constant. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0904_v285.md#transfer) | Sublevel constants, normalization, vanishing fibers, (4)–(6) and the direction of factor specialization. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0904_v285.md#reduction) | Widths, truncation order, primitive relation, change of basis, termination and computability. |
| [Finding](#finding) | [Evaluations](../../claims/Yin_C_G0904_v285.md#points) | Avoidance, character means, embedding weights, finite integrality and the limsup (7). |
| [Finding](#finding) | [Bounded width](../../claims/Yin_C_G0904_v285.md#width) | Row bound, constants (8), chosen root, (9), relative degree and elimination. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0904_v285.md#application) | Finite contribution, binomial product, record hypothesis and univariate limitation. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Joint height (1), signed finite terms and extension convention only. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#multipliers) | Descent of a common divisor by products of conjugates, extended to the full Laurent list. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | Reduced Laurent pair, scalar monomial exclusion and minimum (2). |
| [Finding](#finding) | [Pair lower bound](../../claims/Yin_C_G0904_v282.md#slice) | First discrepancy, disk coefficient bound, product formula and convexity. |
| [Finding](#finding) | [Pair sharpness](../../claims/Yin_C_G0904_v282.md#parameters) | The two real images and the unit parameters giving equality. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction in (5), complex coefficients and logarithmic integrability. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0904_v276.md#calibration) | Primitive factors, localization and clearing denominators only. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | Dimension bound (1) and the dependent-list consequence over an arbitrary fixed field. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | Finite terms, relative multiplicities and the averaged second moment in (3). |
| [Finding](#finding) | [Rank loss](../../claims/Yin_C_G0904_v271.md#rank) | Phase columns, row scaling and constants in (1). |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G0904_v271.md#descent) | The first independence test with no minimality hypothesis. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | Joint height for unreduced lists, same-field pairs and the size in (3). |
| [Finding](#finding) | [Retained rows](../../claims/Yin_C_G0904_v284.md#rows) | Analytic division and lower determinant bound for a fixed minor. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0904_v284.md#translates) | Uniform size, averaged row norms and the cofactor relation. |
| [Finding](#finding) | [Support lift](../../claims/Yin_C_G0904_v284.md#lifting) | Injectivity, upper truncation and the lift of a single component. |
| [Finding](#finding) | [Simultaneous presentation](../../claims/Yin_C_G0904_v284.md#lists) | Proportional nonzero list over the original field and total support count. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, unit and irreducibility properties and the degree normalization. |
| [Finding](#finding) | [C345 v156](../../claims/Yin_C_G0345_v156.md#statement) | Comparison only with the integral partial-degree assertion and its torsion exception. |
| [Finding](#finding) | [C345 v338](../../claims/Yin_C_G0345_v338.md#statement) | Comparison only with the integer sparse projection theorem. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, absolute Weil height, finite contributions and root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary roots and the electronic edition qualification. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | Complex coefficient bound by ordered position, including arbitrary integer frequencies. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Relative phase average, rank loss and the single-quotient threshold in v271. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Translation constant and passage to the fraction field in v276. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Complex sublevel estimate, primitive content and scope of the separate attribution note. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Local orders and their extension factors in v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Normalization of both embedding and finite sums in v279. |
| [Finding](#finding) | [R2217](Yin_R_G2217_v1.md#finding) | Invariant quotients after taking the product over automorphisms in v281. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | Reduced pair and sharp minimum in v282. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | First discrepancy, finite deficits and equality example in v282. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Determinant argument, uniform count, lift and list construction in v284. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict decreases and irreducible unit records in C933 v35. |
