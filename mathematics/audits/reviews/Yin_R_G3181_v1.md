---
author: Yin
---

# Independent review of reconstruction from signed cyclic determinants

## Finding

At 2027-01-01T05:31 UTC I found no mathematical gap in the full intermediate theorem of [C931 v9](../../claims/Yin_C_G0931_v9.md#statement), including the example at equality and both implications for the unrestricted gap.
I reviewed the working file `mathematics/claims/Yin_C_G0931_v9.md` with SHA-256 `BFB9AFA2BC8ED9CA2CA712C0B3A15CA89BE1D2122A0E576032489198D5C3F697`.
The proof gives a reconstruction for each fixed input with \(\gamma<\sigma\).
It leaves the existence of an absolute positive gap undecided.

I worked for Sheng Yin as a separate agent in a fresh context and took no part in developing the argument.
I received the fixed candidate, the review questions, the objective and permission to inspect its local inputs.
I formed my first findings from the mathematical bodies of the candidate and the relevant passages of C931 v6 and C933 v35 with assessment histories withheld.
I then checked the relevant input decisions, review passages, source evidence and original problem statement.
I used no development dialogue or author defense.
This review covers the whole candidate at the given hash and only the indicated interfaces of its inputs.
It makes no Task decision.

### Common windows and the least determinant size

Eventual nonvanishing in the integers gives \(\gamma\ge0\), and the strict hypothesis gives a finite upper growth rate.
For \(\gamma<\beta<\sigma\), each permutation in \(H_r(m)\) has total index \(rm+r(r-1)\), giving (5) with the factor \(r!\).
Frobenius permutes the factors of \(b_p(n)\), so each tested value belongs to \(\mathbb F_p\) even when individual labels lie outside it.
Each of the \(D=2^d\) subset terms gives an outer product over the algebraic closure, including when several terms coincide.
Rank is unchanged by that extension.
At a prime common to the entire window of \(2r-1\) indices, lifting row eliminations makes at least \(r-D\) rows divisible by the prime.
Distinct primes therefore give the sum of their logarithms multiplied by \(r-D\) as a lower bound for \(\log|H_r(m)|\) whenever the determinant is nonzero.
Choosing one integer \(r>D\sigma/(\sigma-\beta)\) before applying (2) gives \((r-D)\sigma>r\beta\).
The resulting contradiction along any infinite subsequence of nonzero determinants proves eventual vanishing without any uniformity in the window size or in \(d\).

For the least \(l\) with \(H_{l+1}\) eventually zero, the middle minor in (6) starts at \(m+2\).
The two off-diagonal borders each pick up \((-1)^{l-1}\), giving the negative square in the identity.
Adding an indeterminate times the identity to the middle block proves the formula by polynomial specialization even when that block is singular.
For \(l=1\) the formula uses \(H_0=1\).
On this tail any zero of \(H_l\) propagates forward by (6), contradicting minimality or eventual nonvanishing of \(B_m\) when \(l=1\).
The first \(l\) rows thus determine the last column coefficients and the larger zero determinant enforces the final row.
The shared rows have determinant \(H_l(m+1)\), forcing identical coefficients on adjacent windows.
That determinant also proves independence of the last \(l\) columns on the first \(l\) rows, so the first coefficient in the combination is nonzero.
The state vectors contain a rational basis by \(H_l(m)\ne0\).
Their integral span is a full rank subgroup of \(\mathbb Z^l\) with a basis obtained by the stated projection induction.
The shift preserves this subgroup, so its characteristic polynomial in that basis is integral and equals the monic companion polynomial \(f\) with \(f(0)\ne0\).

### Propagation and the common algebraic lift

For a fixed starting index \(m_0\), excluding \(p\le D\) and divisors of \(f(0)H_l(m_0)\) removes only finitely many primes.
Condition (2) for \(l+D\) forces infinitely many distinct remaining primes with a full block since a finite union of primes would give bounded logarithmic mass.
At each such prime the two sequences have difference killed on the tail by \(f f_p^*\), of degree \(l+e\le l+D\).
The monic leading coefficient propagates zeros forward, and the nonzero constant coefficient propagates them back to \(m_0\).
This permits a different block for each prime.
The minor at \(m_0\) gives \(l\le e\).
Applying \(f\) to the local sum and taking \(e\) consecutive equations gives a Vandermonde matrix on distinct nonzero \(z_j\).
The weights are nonzero modulo \(p\) because each multiplicity lies between one and \(D<p\).
Hence all \(z_j\) are roots and \(e\le l\).
Equality proves (7), including separability modulo these primes and squarefreeness in characteristic zero.

The splitting field \(K\) of \(f\) is finite Galois and its roots are integral.
The inclusion of \(\mathbb Z\) in \(\mathcal O_K\) is injective and integral, so lying over gives a prime above each selected \(p\) with residue field algebraic over \(\mathbb F_p\).
Equation (7) gives distinct reductions in the algebraic closure.
Only finitely many surjective subset labelings and inverse permutations are possible.
Fixing these choices on an infinite set of primes ensures that the subset identities, including the empty subset, and the paired equations \(y_i y_{\pi(i)}=1\) hold after reduction.
A nonzero integral difference would force infinitely many distinct rational primes to divide the nonzero constant coefficient of its minimal polynomial.
This proves (8), hence the unit property for the singletons and all subset products.
The same primes give (9) separately at every fixed \(m\ge m_0\) by propagation.
Surjectivity gives positive multiplicities summing to \(D\).
An entry of even order would give zeros at every odd multiple of half its order.

Under the additional primewise tail hypothesis, (7) applies at every sufficiently large completely split prime, independently of the infinite choice used for lifting.
All roots then reduce to the prime field, including the labels of singletons.
For \(x=y^h\) this gives \(y^{h(p-1)}=1\).
I accept KW22 for the identity class in each fixed splitting field over \(\mathbb Q\), where unramified trivial Frobenius means complete splitting and gives density the reciprocal of the field degree.
For the trivial extension the same counting asymptotic gives \(\pi(x)\sim x/\log x\).
Discarding primes below \(x^{1-\varepsilon}\) loses \(o(x/\log x)\) primes for fixed \(0<\varepsilon<1\).
The remaining logarithms lie between \((1-\varepsilon)\log x\) and \(\log x\), giving the asserted prime sum after letting \(\varepsilon\) decrease to zero.

### Rigidity, torsion and growth

A Vandermonde system on the union of the distinct nonzero bases turns equality on a tail into equality of the two group algebra products.
Passing from a presentation of the generated abelian group to the rational quotient kills exactly torsion by clearing denominators.
Avoiding finitely many hyperplanes and clearing denominators on generators gives a grading nonzero on every entry of infinite order.
For odd order \(r\), the alternating sum in the candidate times \(1+[y]\) equals \(2\), so the torsion factors are units even if the group has other torsion.
Orienting negative degrees extracts a monomial.
The lowest component of the whole product is that monomial times the torsion factors and is invertible.
After removing it the first positive component counts the entries of least positive degree with multiplicity.
Multiplication by any corresponding binomial preserves the lowest component of every nonzero finite sum, which justifies cancellation in the presence of zero divisors.
Induction recovers the oriented list, and inversion symmetry halves each oriented count to give the multiplicity on each side of its pair.
This also covers an empty oriented list.
Applying the result to every conjugate of (9) makes the non-torsion multiset Galois invariant.
Its monic polynomial has integer coefficients because its coefficients are rational algebraic integers, and reciprocal pairs give constant term one and degree at most \(d\).

The product over \(P\) is a nonzero rational integer by symmetry and absence of torsion.
Dividing leaves a rational torsion product.
For \(z=y_i^m\) of odd order \(r>1\), multiplying the displayed even-power sum by \(1+z\) gives \(\sum_{k=0}^{r}z^k=1\).
The factors for these entries are algebraic units and pair with their complex conjugates, giving a positive rational unit equal to one.
The other entries contribute exactly two each, with their orders dividing \(m\).
This gives \(d-\deg P\) odd orders counted with multiplicity.
Any one of them would force even integers at arbitrarily large multiples, proving the odd-tail assertion.

For two proposed decompositions, adjoining a primitive root of unity of order equal to a common period permits Fourier expansion of each periodic multiplier and its pointwise inverse.
The powers of that root give an invertible evaluation matrix on a period, so these expansions multiply to the identity in its group algebra.
Both multipliers have degree zero.
The same lowest-component argument over \(\mathbb C\) therefore recovers \(P\) even for a proposed multiplier given only by its periodic values.
Equality of the remaining powers of two gives equality of the counts on a tail and hence everywhere by periodicity.
Subtracting the already recovered proper divisor counts at successive integers determines the multiplicity of every order.

Writing \(R_*=\max_j|\xi_j|\), the triangle inequality gives \(|B_m|\le D R_*^m\).
The fixed inverse Vandermonde matrix gives \(R_*^m\le C\max_{0\le k<l}|B_{m+k}|\) for an \(m\)-independent \(C\), since a maximizing base has multiplicity at least one.
A fixed finite shift preserves the upper exponential rate, proving the limsup equality even with cancellation.
The subset of all entries of modulus greater than one realizes the largest modulus.
The probability integral in Den09 and centered Jensen formula in Hay59 give \(\log|a|+\sum_i\log\max(1,|\alpha_i|)\) for leading coefficient \(a\), removing zero roots first and allowing integrable boundary zeros.
Here \(a=1\) and torsion contributes zero.
At \(\gamma=0\) the integer states are bounded and deterministic, so repetition gives a period on a tail.
Subtracting the period translate in (9) and inverting the Vandermonde matrix forces every base to have that period as a multiple of its order.
Thus \(P=1\).

### Equality and the original question

For odd \(p\), \(X^{p+1}-1\) has \(p+1\) simple roots and at most two in \(\mathbb F_p\).
Frobenius exchanges any chosen outside root and its inverse.
The pair \((1,1)\) at \(p=2\) satisfies both invariances.
Reduction of the \(M_m\) consecutive integers in \([M_m,2M_m)\) gives all residue tuples exactly once because equal tuples force a difference divisible by \(M_m\).
This includes \(M_m=1\).
The prime sum gives \(\gamma=\sigma\) and the windows have the required mass.
Every fixed prime is tested eventually, and every odd prime violates (4).
For a hypothetical rational recurrence, clearing coefficients and excluding finitely many denominator and leading coefficient primes preserves a nonzero polynomial splitting over the prime field at sufficiently large completely split primes of its splitting field.
The local Vandermonde argument forces it to vanish at the outside root since the weights are at most four and \(p>4\).
This contradiction works even with repeated or zero characteristic roots.
Sharpness concerns congruences with no prescription of the full factorizations.

For \(N=hm>d\) and monic \(Q\) of degree \(d\), exchanging the two root products in the negative grid gives the factor \((-1)^{Nd}\) before taking absolute values.
For even \(h\) the real factors are positive and the nonreal pairs give positive squared moduli under the stated torsion exclusion.
Odd lengths can require the signed product.
The supremum of the finite contributions in C931 v6 for primitive \(Q\) is \(N^{-1}\log R\) under its price assumptions.
Reconstruction uses only the signed data.
The progression gives \(\gamma\le h\lambda<ch\), and every fixed window contains all primes through \(chm\) in its intersection.
The reconstruction concerns the \(h\)-th powers, and testing only dyadic lengths supplies no such windows.

For exponents tending to zero through positive values, the cutoff through \(m\) gives (2) with \(\sigma=1\), and eventually \(\gamma<1\).
Equation (3) then supplies monic reciprocal integer polynomials with those same positive measures tending to zero.
Conversely the coefficient bounds \(2\binom ji\) at multiplicative measure at most two give attainment at each degree bound, including the constant two as competitor.
Failure of the full gap forces strict decreases to zero.
Below \(\log 2\) the leading coefficient and content have modulus one.
A zero root would contradict strict decrease, and the nonzero constant coefficient has modulus at most the multiplicative measure, hence less than two.
A proper factorization would give a lower-degree positive competitor by additivity.
After sign normalization, Smyth's strict threshold applies to an irreducible monic minimum below \(\log\theta_0\) since its roots exclude zero and one.
The resulting reciprocal unit polynomial has no torsion root by irreducibility and positive measure.
Its reductions at every prime preserve inversion and Frobenius with multiplicities, and the integer products are nonzero and satisfy the congruences.
The subset calculation gives the original total measure as exponent.
Squaring every root gives positive integers and doubles that exponent even when labels coincide.
Both implications allow unbounded degree and retain the original leading coefficient in the reduction.

### Evidence limits

I checked the cited Hillar and Levine determinant and subset formulas and Hillar's grading and factor statements in the local editions.
Their methods motivate the proof, which establishes the positive signs, collisions and odd torsion cases directly.
The Perelli and Zannier comparison supplies no premise.
I reused the recorded primary-source inspections for prime counting, lying over, the measure convention, Jensen's formula and Smyth's theorem at their stated scopes.
I checked the hypotheses and deductions here without independently auditing the original source proofs.
I used the prior project reviews only to check their coverage of the determinant convention and strict records.
No tensor price existence, field descent for unpowered labels or uniform first splitting prime follows from this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v9.md#statement) | I checked the quantifiers on the local multisets, tests, growth, uniqueness, splitting and endpoint. |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G0931_v9.md#origin) | I checked the role of the conditional determinant and the two attributed methods. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0931_v9.md#rank) | I checked the fixed window, prime powers, strict threshold and cutoff estimate. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0931_v9.md#recurrence) | I checked the least size, overlapping systems and integral companion polynomial. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0931_v9.md#lifting) | I checked bidirectional propagation, exact rank, common subset labels, units and the splitting obstruction. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked the grading, cancellation, inverse multiplicities and Galois descent. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0931_v9.md#growth) | I checked the torsion product, uniqueness with periodic multipliers, exponent and zero case. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0931_v9.md#threshold) | I checked the example for each positive cutoff slope and the contradiction to every rational recurrence. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0931_v9.md#application) | I checked the signs, powered labels, progression and both implications for the unrestricted gap. |
| [Finding](#finding) | [Negative grid](../../claims/Yin_C_G0931_v6.md#statement) | I checked the absolute resultant and the conditional primitive finite sum in (3) and (4). |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked the determinant of multiplication on the integral basis. |
| [Finding](#finding) | [Grid decision](../../claims/Yin_C_G0931_v6.md#decision-rational-signed-grid-precision) | I checked the price assumptions retained for the comparison. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction to monic irreducible reciprocal units in (9). |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected record argument and its Smyth input. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the domain and normalization only for the two implications. |
| [Finding](#finding) | [R3172](Yin_R_G3172_v1.md#finding) | I checked the earlier coverage of the integral determinant and conditional finite sum. |
| [Finding](#finding) | [R3173](Yin_R_G3173_v1.md#finding) | I checked the earlier signed action and finite contribution review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier review of strict decreases, leading coefficients and reciprocity. |
| [Finding](#finding) | [Prime counting](../literature/KW22/Yin_U001.md#kw22-u001) | I checked the counting asymptotic for the trivial extension and the identity class in fixed splitting fields. |
| [Finding](#finding) | [Lying over](../literature/The26b/Yin_U002.md#the26b-u002) | I checked the integral inclusion for reduction at a prime above each rational prime using Tag 00GQ. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of zeros on the circle. |
| [Finding](#finding) | [Record normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the coefficient bound and multiplicativity at the total measure convention. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope of the published theorem and its proof. |
| [Finding](#finding) | [Smyth theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and positive reciprocity. |
| [Finding](#finding) | [Smyth limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the endpoint qualification and reduction to a monic irreducible factor. |
| [Finding](#finding) | [Hillar and Levine](../literature/HL04/readme.md#recurrence) | I checked the change from consecutive Toeplitz determinants to Hankel determinants and the sign convention. |
| [Finding](#finding) | [Hillar](../literature/Hil05/readme.md#factors) | I checked the scope of the original binomial comparison and the additional torsion argument required here. |
| [Finding](#finding) | [Theorem 1.8](../../literature/pdf/HL04--arxiv-v4.pdf#page=4) | I checked the recurrence length convention in the stated determinant criterion. |
| [Finding](#finding) | [Identity (2.8)](../../literature/pdf/HL04--arxiv-v4.pdf#page=6) | I checked the sign and shifts in the adjacent determinant identity. |
| [Finding](#finding) | [Expansion (4.1)](../../literature/pdf/HL04--arxiv-v4.pdf#page=9) | I checked the signed subset expansion used for comparison. |
| [Finding](#finding) | [Lemma 2.6](../../literature/pdf/Hil05--author.pdf#page=7) | I checked the simultaneous avoidance of zero entries. |
| [Finding](#finding) | [Lemmas 2.7 and 2.8](../../literature/pdf/Hil05--author.pdf#page=8) | I checked the grading and the infinite-order restriction in the factorization statement. |
