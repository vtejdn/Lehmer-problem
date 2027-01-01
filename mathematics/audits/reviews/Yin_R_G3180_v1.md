---
author: Yin
---

# Simultaneous local valuations and residues on dyadic grids in C931 v8

## Finding

At 2027-01-01T05:34 UTC I independently reviewed the entire working version of [C931 v8](../../claims/Yin_C_G0931_v8.md#statement) for Sheng Yin.
The SHA-256 of the reviewed file was `14ED1C70BF0CEA1C230A55E264E136A82BAA13E7D1B93843C51E1DD46C1C2D36`.
I found the argument complete for all sufficiently large \(d=2g\) with \(g\) even, including the simultaneous choices in (2)–(6).
This finding concerns the intermediate claim only.

I was a separate Codex reviewer in a fresh context and took no part in developing the proof.
I received the fixed candidate locator and hash, the review scope and the human requirements.
I formed my initial findings from the candidate and the cited mathematical arguments before consulting selected decisions, source inspection records or earlier review findings.
For C536 and C256 I isolated the cited proof sections following their assessment tables.
I then compared the relevant fixed decisions and findings with the interfaces used here.
The earlier findings served to check scope and attribution.
I used no development dialogue or author defense.

### Normalization and scope

The product defining \(D_N\) gives \(|a|^N\prod_i|\alpha_i^N+1|\), with all multiplicities.
When nonzero it is a positive integer, and bounding each factor by \(2\max(1,|\alpha_i|)^N\) proves (1) with the full leading coefficient.
The centered Jensen formula after removal of zero roots gives the same normalization, including boundary zeros.
In C931 v6 take the negative grid, \(Q=P\), content one, \(N>d\) and nonzero determinant.
Its finite sum is a supremum over finite lists with separate approximants under the specified price laws, including the one-place implication on the chosen extension.
The arithmetic estimate uses only the product.

For strict records below \(\log 2\), the leading and nonzero constant coefficients have absolute value one, and removal of a zero root or passage to a proper factor of positive measure would contradict strict decrease.
Smyth's threshold gives reciprocity eventually.
If \(L=\mathbb Q(\alpha^b)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give \(\alpha\) the same modulus.
Thus \(\gamma=\mathrm N_{K/L}\alpha\) has total measure \(m(P)/[L:\mathbb Q(\gamma)]>0\) at smaller degree, again impossible.
Those records have no torsion roots, so a uniform positive lower bound for \(\log D_N/N\) along grids with \(N/d\to\infty\) would contradict (1) on a shrinking sequence.
The argument imposes even \(g\) only in the construction.

### Residual orders and exact depths

The exponent of a finite field's multiplicative group is attained by multiplying elements of maximal prime-power orders.
The root count for the exponent polynomial then gives cyclicity.
In \(\mathbb F_{p^{2h}}\) the order \(p^h+1\) divides \(p^{2h}-1\) and exceeds the group size in every proper subfield.
The \(2h\) conjugates occur in inverse pairs by the \(h\)-th Frobenius power.
This gives a separable reciprocal block of constant term one for \(h=g\) or \(g-1\).
At an assigned prime the extra pair has order \(n>2\) dividing \(p-1\).
Its order and \(p^{g-1}+1\) are different and prime to \(p\), so their sequences in (11) cannot meet.
For odd unassigned primes \(g\) is even, and for assigned primes \(p\equiv1\bmod 4\).
At odd primes the large orders are congruent to two modulo four and exceed two.
At two the order \(2^g+1\) is odd and exceeds one.
Multiplying by powers of the residue characteristic preserves an odd divisor greater than one.

In the free complete lift ring a nonzero element is \(p^k\) times a unit by extracting the minimum coordinate valuation and lifting a residue inverse.
Freeness prevents any \(p\)-torsion, so valuations add and the fraction field is complete by clearing a common denominator of a Cauchy sequence.
Each simple residual root satisfies the strict Hensel inequality with derivative of valuation zero.
Lifting Frobenius on the generator gives a linear map with invertible reduction, hence a ring automorphism preserving the valuation.
It permutes the unique lifts, and inversion of a unit preserves the two depths in (8).

The reciprocal perturbation changes only interior coefficients.
Taylor expansion at \(\beta_0\) gives the displacement divided by \(p\) as \(-a^gH(a+a^{-1})/\bar F'(a)\) modulo \(p\).
Multiplying by \(ra^{r-1}\) gives (9) with nonzero slope.
At odd primes there are at most two forbidden constant residues, one per block up to inversion, so a permissible constant exists.
At two the trace is fixed by the \(g\)-th Frobenius power and generates a field of degree at least \(g\) because \(a\) is quadratic over that field.
Thus the affine expression in (9) takes \(2^g>2\) values.
Avoiding zero and one makes both \((\beta^r-1)/2\) and \((\beta^r+1)/2\) units.
Uniqueness modulo \(p^2\) for the simple-root lift preserves these tests through every refinement.

A prime-to-\(p\) power preserves positive depth by the geometric sum.
For odd \(p\) and depth \(s\ge1\), the linear term in the \(p\)-th power has depth \(1+s<\min(1+2s,ps)\).
At two the first square has depth two by the two unit tests, and each later square adds one.
At exponent \(m\) the resulting depth is zero off multiples of \(r\), and \(1+v_p(m/r)\) on them.
This counts exactly the divisors of \(m\) of the form \(rp^i\), so divisor subtraction determines (11) even in bad characteristic.
Counting each of the \(d\) lifted roots once already includes all residue multiplicities.

### Simultaneous lifts

Coefficientwise Chinese remaindering respects the \(g\) free coefficients, including the middle one.
If the set omits two, including when it is empty, the fixed prescription modulo four is added.
If it contains two, the requested refinement already respects that prescription.
Gauss's lemma and monicity would preserve the degrees of both factors in any proper factorization reduced at two, contradicting irreducibility.
On \(|z|=R>2\) the lower bound \(|t|M(R^{d-1}-R)\) eventually exceeds \(\max |F(z)|\) on that circle.
Rouché's theorem counts \(d-1\) roots inside and leaves one strictly outside.
The unique largest modulus gives a singleton fiber for each positive power, and transitivity carries it to every fiber.
This proves full degree for all powers and excludes torsion.
Each \(P_p\) can be fixed using just two and \(p\).
The subsequent simultaneous lift realizes every valuation at the requested primes by (11), with arbitrarily large maximum root modulus.

### Choosing primes and matching units

For \(n\ge d\), the prime-power product for \(\varphi(n)^2/n\) has at most one factor below one, namely \(1/2\).
Consequently \((n^{1/3}+\log n)/(\lambda\varphi(n))\) is bounded by \(\sqrt 2\log n\,(n^{-1/6}+n^{-1/2}\log n)\), uniformly small on this tail.
The \(n^3\) choices of \(t\) are distinct modulo \(n^4\), and \(1+4nt\) lies strictly between \(4n^4\) and \(4n^5\) and is prime to \(4n^5\).
Xyl11 therefore gives distinct primes above \(4n^4\) of cost \(2\log p=O(\log n)\).
Earlier unassigned primes are too small to occur and fewer than \(n^2\) primes have been assigned.
The remaining total cost exceeds \(T_n\le n\).
The first omitted cost bounds the shortfall even at exact equality, and each cost exceeds two, leaving room for the extra prime within the inductive count \(n\).

At \(n=2N\) dyadic, all primes up to \(Y=c_0\lambda N<n\) have permanent polynomials before the correction.
At odd \(\ell\le Y\), the roots of \(X^N+1\) have exact order \(n\).
The large block cannot meet them, and any earlier linear pair has strictly smaller order.
At two the only residual grid root is one, also absent.
This proves the required unit assertion.
For odd \(\ell\), inverse pairing cancels the monomial factors in \(X^gQ_\ell(X+X^{-1})\).
Frobenius permutes the pairs, so \(t_\ell=\prod_{\{z,z^{-1}\}}Q_\ell(z+z^{-1})\) lies in \(\mathbb F_\ell^\times\).
Its square is the actual resultant modulo \(\ell\), since the interchange sign is \((-1)^{dN}=1\).
Every factor of \(v=\prod_{p\in V_n}p\) exceeds \(4n^4\), so \(t_\ell v^{-1}\) is defined and nonzero.
The conditions \(p_n\equiv t_\ell v^{-1}\bmod\ell\) combine with \(p_n\equiv1\bmod 4n\) into one reduced class modulo \(q=4n\prod_{2<\ell\le Y,\ \ell\ {\rm prime}}\ell\).
Thus \((vp_n)^2\) gives the prescribed residues at the odd primes and is one modulo two.
The square-root calculation is essential because valuation zero alone leaves the odd-prime residue undetermined.

I checked TZ24, arXiv v2, Theorem 1.1 and (1.2), (1.4), (1.7) directly.
For \(h=x/2\ge4\), the exceptional-zero factor is bounded below by a positive absolute multiple of \(q^{-1/2}\) in either character sign, and it equals one without a zero.
For \(q\le x^\eta\) and \(\eta\le1/100\) the weighted main term is therefore \(\gg x^{197/200}\).
This exceeds both thresholds with \(\varepsilon=1/50\).
The term involving \(\log^+\log(x/h)\) vanishes, and \((\log x)^{2/5}(\log\log x)^{1/5}=o(\log x)\) uniformly in \(q\).
Choosing \(\eta\) small first and then \(x_0\) large bounds the relative error by \(1/2\).
Division by \(\log x\) leaves at least \(x^{9/10}\) primes for large \(x\).

Write \(\delta=3L_n/4-w_n\) on the dyadic steps.
Then \(0\le\delta\le C_3\log n\) and \(\log x_n=(\lambda N-n^{1/3})/8+\delta/2\), giving the two bounds in (14) uniformly.
Summing the central binomial estimate to the first dyadic endpoint at least \(Y\) costs at most \(4Y\log 2\).
Since \(c_0=\eta/100\) and \(\log(4n)=o(\lambda N)\), this gives \(\log q\le\eta\lambda N/10\le\eta\log x_n\) for the full growing cutoff.
The lower interval endpoint exceeds \(4n^4\), and the gap in log scale to the next interval is at least \((2/10-1/6)\lambda N-\log 2>0\).
The available count dominates \(n^2+2n\) uniformly.
Each equality \((vp)^2=D_N(H_i)\) removes at most one positive prime and removes none when the fixed value is zero.
An admissible prime remains after all exclusions, and its interval gives (15) with strict lower endpoint.
All choices persist since every undecided prime is settled by the time the index reaches it.

### Total weight, powers and nonrealization

At a fixed order \(n\), earlier pairs can coincide in their contributions from different primes.
Each such prime divides \(n\) and has just one earlier pair, so the total cost is at most \(2\sum_{p\mid n}\log p\le2\log n\).
A contributing large block forces \(n\ge2^{g-1}+1\) and \(p\le n^{1/(g-1)}\).
Counting every integer up to this bound gives cost at most \(d n^{1/(g-1)}\log n\).
Dividing by \(n^{1/3}\) gives at most \(2g(g-1)\log 2/2^{(g-1)/6}\) for large \(g\) by monotonicity on this range.
Together these costs fit inside the reserved \(n^{1/3}\), including any coincidences with new pairs.
There is no contribution below \(d\) since \(2^{g-1}+1>d\) for large \(g\) and every assigned order is at least \(d\).
The finite counts give finite support.
The primary cost falls short of \(L_n\) by at most \(C_3\log n\) off the dyadic sequence and by less than \(2\log 2\) on it.
Together with the reserve and the totient estimate this gives both sides of (3) and its uniform ratio.
On dyadic orders both extra sources vanish because repeated linear contributions require an odd prime divisor and every large block already has one.
Thus \(A_{2N}=(vp_n)^2\) with the stated nonempty disjoint support and exactly two simple contributions per selected prime.
For each fixed \(H_i\) the exclusion applies at every dyadic \(2N\ge\max(d,i)\), proving (6) even for constants and polynomials with torsion roots.

The companion matrix gives integral powered polynomials, and multiplying over the original roots gives the signed resultant identities.
The two-sign product has sign \((-1)^d=1\) before trace monomials are removed.
Factoring at \(bN\) and taking the complementary divisors at \(2bN\) gives total degree \(bN\) for each sign, hence (5) and the all-power valuation assertion from (2).
For finitely many tested grids, the union of the cutoff primes is finite, and coefficient congruence preserves the determinant residues on that list.
No equality of the complete integer determinants of the finite lift is required.

Independently of (6), a common monic unit-constant realization \(H\) would have no torsion roots.
At two, positive valuation at \(r=2^g+1\) forces an irreducible factor \(F\) with a residual root of exact order \(r\), since \(X^r-1\) is separable there.
The residual root has degree \(2g\) by the proper-subfield test, so \(\deg F\ge d\).
The factor is monic with unit constant term and is the minimal polynomial of a nontorsion algebraic unit.
In C938 v2 the distinct embeddings separate under an integral linear combination of the generating roots outside finitely many parameter values.
For the generator's minimal polynomial \(f\), a supposed exhaustive finite list of prime divisors of nonzero values with product \(L\) fails because \(f(a+f(a)Lt)/f(a)\) is integral, nonconstant and one modulo every listed prime for \(f(a)\ne0\).
A new divisor outside any fixed exceptional set therefore yields a root of \(f\) modulo an odd prime avoiding the common denominator and discriminants.
Specializing the cleared factorization splits \(F\) into distinct nonzero linear factors there.
Multiplication by \(X^{p-1}-1\) modulo \(F\) then has every entry divisible by \(p\), so its determinant has valuation at least \(\deg F\).
Evaluation at the distinct complex roots identifies the determinant with the resultant for \(F\), which divides the nonzero resultant for \(H\).
Since \(p^h+1>p-1\) and \(p\nmid p-1\), only the possible linear pair contributes and each of its roots has depth one by (10).
Thus the prescribed sum over \(n\mid p-1\) is at most two, contradicting \(d>2\).

### Source evidence and limits

I accept the external statements at the indicated scopes after checking their hypotheses here.
I read the cited TZ24 and Xyl11 theorem pages directly and used the local source inspections for the other statements.
I did not re-audit the original external proofs.
The conditional finite sum agrees with the scopes of [R3172](Yin_R_G3172_v1.md#finding) and [R3173](Yin_R_G3173_v1.md#finding).
I checked the record comparison against [R1890](Yin_R_G1890_v1.md#finding) and the two earlier controls against [R1797](Yin_R_G1797_v1.md#finding).
The findings for [C536](Yin_R_G0737_v1.md#current-g414-complete-self-finding) and [C256](Yin_R_G0527_v1.md#current-cyclic-table-finding) are self-reviews.
I verified the particular orders and initial depths directly above.
I also compared the singleton fiber in [R1264](Yin_R_G1264_v1.md#finding) and the trace sign in [R1855](Yin_R_G1855_v1.md#finding).
The current Dus10, Mil22 and Wal05 passages supply the relevant attributions flagged in [R2361](Yin_R_G2361_v1.md#finding) and [R2258](Yin_R_G2258_v1.md#finding).
The binomial and splitting arguments are also proved locally.
I found no outstanding source issue affecting this use.

The common denominator scale in the rational control cancels in relative precision, and the specified padding has unit dyadic resultants since its orders have two distinct odd prime factors.
Here the finite realizations can have arbitrarily large measure.
The small normalized weight on the dyadic tower belongs to a family with differing polynomials across primes.
The argument leaves the unrestricted Mahler measure question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v8 statement](../../claims/Yin_C_G0931_v8.md#statement) | I checked the quantifiers in (2)–(6), including a single permanent family and arbitrary finite refinements. |
| [Finding](#finding) | [Grid estimate](../../claims/Yin_C_G0931_v8.md#origin) | I checked (1), the primitive specialization, and the shrinking-record implication. |
| [Finding](#finding) | [Residual blocks](../../claims/Yin_C_G0931_v8.md#blocks) | I checked both degrees, inverse orbits, squarefreeness and the exclusion of dyadic orders. |
| [Finding](#finding) | [Root lifting](../../claims/Yin_C_G0931_v8.md#lifts) | I checked the complete field, (8)–(11), refinement stability and the count per lifted root. |
| [Finding](#finding) | [Finite realization](../../claims/Yin_C_G0931_v8.md#realization) | I checked simultaneous reciprocal lifts, irreducibility, unbounded exterior modulus and all power degrees. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0931_v8.md#primes) | I checked the exceptional-zero factor, uniform relative error and interval count. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0931_v8.md#selection) | I checked the induction, the two budgets, the uniform totient estimate and (12). |
| [Finding](#finding) | [Residue correction](../../claims/Yin_C_G0931_v8.md#correction) | I checked the unit squares, growing modulus, (13)–(15) and exclusions. |
| [Finding](#finding) | [All orders](../../claims/Yin_C_G0931_v8.md#bounds) | I checked support, coincident orders, the reserved weight and the eventual exclusions for each polynomial. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0931_v8.md#powers) | I checked signs, multiplicities, degree sums and the common lift for finite lists. |
| [Finding](#finding) | [Splitting obstruction](../../claims/Yin_C_G0931_v8.md#splitting) | I checked the degree forced at two and the contradictory valuation at an odd splitting prime. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0931_v8.md#limits) | I checked the normalization, rational and padding comparisons and the common-coefficient limitation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the probability integral normalization and the deduction of the root sum. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary zeros used in the Den09 deduction. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient and multiplicities in the product formula. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#statement) | I checked (3)–(4) for a primitive polynomial on the negative grid under the price hypotheses. |
| [Finding](#finding) | [C931 v6 sums](../../claims/Yin_C_G0931_v6.md#controls) | I checked the finite sum and omission of zero rates. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict degree descent, reciprocity and the norm argument for every power. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the record comparison. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked integrality, degrees and the divisor factorization used for (11) and both signs. |
| [Finding](#finding) | [C536 v1](../../claims/Yin_C_G0536_v1.md#fixed-prime-invisibility-proof) | I checked multiplicative cyclicity, full residual degree and the reciprocal coefficient construction. |
| [Finding](#finding) | [Hun74 finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked finite-field existence, separability and the Frobenius convention. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | I checked the complete-field and simple-root hypotheses of Theorem 9.1 for both lifts. |
| [Finding](#finding) | [C256 v1](../../claims/Yin_C_G0256_v1.md#fixed-prime-actual-growth) | I compared the depth recurrence and its initial cancellation allowance with the explicit tests at two. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the use of Gauss’s lemma over the integers for monic factors. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary domination and the open disk count with multiplicity. |
| [Finding](#finding) | [C147 v12](../../claims/Yin_C_G0147_v12.md#salem) | I checked the singleton fiber argument using only strict maximality and conjugacy. |
| [Finding](#finding) | [TZ24 v2 theorem](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | I checked Theorem 1.1 with the two thresholds, coprimality and half-length interval. |
| [Finding](#finding) | [TZ24 v2 estimates](../../literature/pdf/TZ24--arxiv-v2.pdf#page=2) | I checked (1.2), (1.4) and (1.7) including the dependence on the possible real zero. |
| [Finding](#finding) | [Xyl11 inspection](../literature/Xyl11/Yin_U001.md#xyl11-u001) | I checked the least-prime convention and the uniform reduced-class hypothesis. |
| [Finding](#finding) | [Xyl11 theorem](../../literature/pdf/Xyl11.pdf#page=2) | I checked Theorem 1.1 on printed page 66 with modulus four times the fifth power of the order. |
| [Finding](#finding) | [C901 v618](../../claims/Yin_C_G0901_v618.md#sum) | I checked the binomial bound on each dyadic interval including its right endpoint. |
| [Finding](#finding) | [Dus10](../literature/Dus10/readme.md#prime-powers) | I checked the attribution for the Chebyshev bound used in the modulus estimate. |
| [Finding](#finding) | [C933 v11](../../claims/Yin_C_G0933_v11.md#norm) | I compared the unscaled two-sign identity with the trace sign in (9). |
| [Finding](#finding) | [C938 v2](../../claims/Yin_C_G0938_v2.md#universality) | I checked the integral generator, infinitude of prime divisors and simultaneous specialization outside the exclusions. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#simple-extension) | I checked the attribution for the separable generator and the extra integral choice in C938. |
| [Finding](#finding) | [Wal05](../literature/Wal05/readme.md#splitting) | I checked the two attributions for prime divisors and distinct complete splitting. |
| [Finding](#finding) | [C931 v1 scale](../../claims/Yin_C_G0931_v1.md#denominator) | I checked the common finite scale of the powered rational control on unit arguments. |
| [Finding](#finding) | [C931 v1 padding](../../claims/Yin_C_G0931_v1.md#padding) | I checked the two-odd-prime condition at every dyadic order. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the unit case in the padding comparison, including order one. |
