---
author: Yin
---

# Independent review of the simultaneous valuation table in C931 v8

## Finding

At 2027-01-01T05:43 UTC I found the full statement of C931 v8 supported, including the simultaneous choices in (2)–(6) and both obstructions to a common realization.
I reviewed the working file `mathematics/claims/Yin_C_G0931_v8.md` with SHA-256 `14ED1C70BF0CEA1C230A55E264E136A82BAA13E7D1B93843C51E1DD46C1C2D36`.
Sheng Yin is the human record author.
I worked as a separate Codex agent in a fresh context and took no part in developing the proof.
I formed my first findings from the candidate and the mathematical passages of its inputs with assessment histories and prior findings withheld.
For C536 and C256 I isolated the cited proof sections following their histories.
I then compared the relevant fixed decisions, earlier findings and source evidence at the interfaces below.
This review concerns the intermediate claim at the stated hash and makes no Task decision.

### Normalization and scope

The integer determinant in (1) has absolute value \( |a|^N\prod_i|\alpha_i^N+1| \), so nonvanishing gives the lower inequality and the triangle inequality gives the upper one with the full leading coefficient.
Removing zero roots before applying Jensen leaves the circle mean unchanged, and roots on the circle add zero to the correction.
For \(N>d\), \(N\ge2\), the nonzero determinant on the negative grid is \(R\) of C931 v6 in absolute value.
Primitivity gives \(c=1\), so the content correction \(-\log c\) vanishes.
The supremum there allows varying height and discount and separate approximants at the places, under all the stated price laws including the one-place implication over the chosen field.
The valuation construction uses only the integer bound.

In C933 v35 a strict decrease below \(\log 2\) forces unit extreme coefficients and irreducibility by removal of zero roots and comparison with factors of positive measure.
Smyth's strict threshold gives reciprocity eventually.
If \(L=\mathbb Q(\alpha^b)\) is a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) give the same modulus on \(\alpha\).
Thus the unit \(\gamma=\mathrm N_{K/L}\alpha\) has \(m(\gamma)=m(P)/[L:\mathbb Q(\gamma)]>0\) in smaller degree, contradicting strict minimality.
With \(N/d\to\infty\), (1) therefore has vanishing upper bound on a shrinking sequence.
The evenness of \(g\) is a hypothesis of this construction only.

### Residue orders and first lifts

The exponent of a finite multiplicative subgroup is attained by multiplying elements of its maximal prime power orders.
The root count for the polynomial of that exponent bounds the group size by the exponent, proving cyclicity.
In the field of size \(p^{2h}\), the order \(p^h+1\) divides \(p^{2h}-1\) and exceeds the size of every proper subfield's multiplicative group.
Inversion is the \(h\)-th Frobenius iterate, so the full orbit gives a separable reciprocal factor with constant term one.
The assigned inverse pair has distinct entries in the prime field and is disjoint from this orbit.
For odd unassigned primes \(g\) is even, and at assigned primes \(p\equiv1\bmod4\).
The large orders are consequently \(2\bmod4\) and greater than two at odd primes, and odd and greater than one at two.
Multiplying by powers of the residue characteristic preserves an odd divisor greater than one.

In the free complete lift ring a nonzero element is \(p^j\) times a unit by its minimum coordinate valuation and the convergent inverse series.
Freeness keeps all powers of \(p\) nonzero, giving a valuation domain with complete fraction field by clearing a bounded denominator in each Cauchy sequence.
For each simple residue root the lift has unit derivative and satisfies the strict Hensel inequality at any representative.
Applying this also to \(G\) lifts Frobenius to an endomorphism whose matrix is invertible modulo \(p\), hence over \(\mathbb Z_p\).
This explains simultaneous control of an entire orbit, and inversion of a unit preserves the two valuation tests.

The difference of the two lifted roots lies in \(p\mathcal O\), so the linear term in the root equation modulo \(p^2\) gives the first line of (9).
Multiplication by \(r a^{r-1}\) gives the second line, with nonzero coefficient of \(H(a+a^{-1})\) because \(p\nmid r\).
At odd primes the two possible orbits up to inversion forbid at most two constant residues in total.
At two the trace lies in the degree \(g\) subfield and generates it since \(a\) has degree \(2g\) and is quadratic over its trace field.
The affine map in (9) then takes \(2^g>2\) values.
Writing \(\beta^r=1+2u\), the residues to exclude are exactly zero for \(u\) and zero for \(u+1\), so both factors of the first difference of squares have depth one.
Changing coefficients by multiples of \(p^2\) leaves the lifted roots unchanged modulo \(p^2\) by the unit derivative.

The first squaring at two gives depth two, after which the sum with one has depth one at each squaring.
For odd \(p\) and positive integral depth \(j\), the linear term has depth \(1+j\), below both \(1+2j\) and \(pj\).
A cofactor prime to \(p\) preserves the depth by the geometric sum.
Thus (10) holds also at the initial exponent.
Counting divisors of \(m\) of the form \(rp^i\) gives zero for \(r\nmid m\) and \(1+v_p(m/r)\) otherwise.
The divisor sums determine the individual cyclotomic valuations by induction, including orders divisible by \(p\).
Each lifted root occurs once in the resultant product, so the orbit size already counts the residue degree.

### Simultaneous realizations

The reciprocal coefficients give \(g\) independent integer CRT problems with pairwise coprime moduli.
The prescription at two is imposed once, using its refinement when requested and adding the original condition if the list omits two or is empty.
The reduction there is irreducible, and Gauss's lemma would preserve both positive degrees in any monic factorization.
For any \(R>2\), taking \(|t|M(R^{d-1}-R)>\max_{|z|=R}|F(z)|\) gives exactly \(d-1\) interior roots by Rouché and excludes boundary roots.
The remaining root is uniquely largest in modulus.
For every positive exponent its power has just one preimage in the conjugate set, and transitivity transports this fact to every fiber.
This proves the full degree assertion and excludes torsion.
Each \(P_p\) can be fixed using just its own prescription and that at two.
The later simultaneous lift preserves all first depths, so (2) needs no precision growing with the cyclotomic order.

### Uniform prime supply and the long congruence list

I checked Theorem 1.1 and (1.2), (1.4), (1.7) directly in TZ24, arXiv v2, pp. 1–2.
For \(h=x/2\ge4\), \(\varepsilon=1/50\) is admissible in both cases.
Even for the adverse character value at an exceptional zero the cited bounds give \(\Lambda\gg q^{-1/2}\) with an absolute constant.
Using \(\varphi(q)\le q\) gives \(\Lambda h/\varphi(q)\gg x^{1-3\eta/2}\) for \(q\le x^\eta\).
For \(\eta\le1/100\) the exponent is at least \(197/200>32/37+1/50>7/12+1/50\).
The interval term involving \(\log^+\log(x/h)\) vanishes, and \((\log x)^{2/5}(\log\log x)^{1/5}=o(\log x)\) uniformly in \(q\).
One can first fix \(\eta>0\) so that the relative error bound with denominator \(2\eta\log x\) is below one half, then take \(x_0\) large enough for that denominator to dominate the actual one.
Dividing the resulting weighted lower bound by \(\log x\) gives at least \(x^{9/10}\) primes after a further absolute enlargement of \(x_0\).

For (12), multiplying the prime power factors of \(\varphi(n)^2/n\) gives at least \(1/2\).
Consequently \((n^{1/3}+\log n)/(\lambda\varphi(n))\ll n^{-1/6}\log n+n^{-1/2}(\log n)^2\) uniformly for \(n\ge d\).
The \(n^3\) initial representatives are distinct modulo \(4n^5\) since their parameters are distinct modulo \(n^4\).
They exceed \(4n^4\), are below the modulus and are one modulo every prime divisor of the modulus.
I checked the uniform exponent \(5.18\) in Xyl11, Theorem 1.1, printed p. 66.
Thus each least prime is at least its representative and has doubled logarithm at most \(51.8\log n+O(1)\), with absolute implied constant.
All permanently unassigned primes so far are at most \(n\).
Earlier assignments remove fewer than \(n^2\) candidates by induction, leaving more than enough to cross \(T_n\le n\).
The first omitted cost bounds the deficit even if the target is hit exactly.
Each cost exceeds two, so the initial segment and one possible correction use at most \(n\) primes.
This closes the induction and gives an absolute \(C_3\).

For dyadic \(n=2N\) the primes up to \(Y\) have been fixed because \(Y<n\).
At an odd such prime an earlier pair has a different order and every large orbit has an odd divisor greater than one in its order.
All roots of \(X^N+1\) there have order \(n\), since \(X^{2N}-1\) is separable and the divisors of \(2N\) are powers of two.
At two the only possible common root is one, which is absent.
For odd \(\ell\), pairing inverse roots cancels the powers \(z^g\) and gives squared trace values.
The product of one trace value per pair is Frobenius invariant and nonzero, and the resultant swap has sign \((-1)^{dN}=1\).
Thus the required square root lies in \(\mathbb F_\ell^\times\) even if the individual roots lie in an extension.
All primes in \(v\) exceed \(Y\), and \(4n\) is a power of two.
The separate residues therefore give a reduced class for every length of the list, with the congruence at two automatic.

For \(Y>1\), let \(B\) be the least dyadic integer at least \(Y\).
Summing the central binomial estimates over intervals ending at \(2,4,\ldots,B\) gives at most \(2(B-1)\log 2\le4Y\log 2\).
This also bounds the sum over the odd primes alone, with an empty sum for \(Y\le1\).
Writing \(\delta=T_n-w_n\) gives exactly \(\log x_n=(\lambda N-n^{1/3})/8+\delta/2\).
The uniform error estimate above gives (14), so \(x_n/2>4n^4\) and \(x_n\ge x_0\) for all these orders once \(d\) is large.
In particular
\[
 \frac{\log q}{\lambda N}\le \frac{\log(4n)}{\lambda N}+\frac{4\eta\log 2}{100}<\frac{\eta}{10}
 \le \frac{\eta\log x_n}{\lambda N}.
\]
Here the first term tends uniformly to zero after fixing \(\eta\).
Doubling \(N\) increases the lower bound for \(\log x_{2n}\) over the upper bound for \(\log x_n\) by \(\lambda N/30\), eventually exceeding \(\log 2\).

Since \(p\mapsto(vp)^2\) is injective on positive primes, even a constant or vanishing determinant excludes at most one candidate for each \(H_i\).
The count \(x_n^{9/10}\ge\exp(9\lambda N/100)\) dominates \(n^2+2n\) uniformly.
The surviving prime has the required class, and its doubled logarithm differs from \(L_n-w_n\) by a quantity in \((-2\log 2,0]\).
These choices never revise a previously fixed polynomial, and processing all integers eventually fixes every prime.

### All orders, powers and failure of global realization

Each earlier pair can recur only at \(mp^j\) for its own prime and \(j>0\), so each prime dividing \(n\) costs at most \(2\log p\) there.
For the remaining orbits \(n=(p^h+1)p^j\) forces \(p\le n^{1/(g-1)}\) and \(n>2^{g-1}\).
This proves finite support and leaves \(n<d\) empty for large \(d\).
Above that exponential threshold the ratio of the large orbit bound to \(n^{1/3}\) is at most \(2g(g-1)\log 2\cdot 2^{-(g-1)/6}\) for large \(g\), by the stated monotonicity.
The earlier pairs add at most \(2\log n=o(n^{1/3})\) uniformly.
Hence all extra terms fit in the reserved weight, and (12) and (15) give (3) with \(C=\max(C_3,2)\) and the uniform ratio.
At dyadic orders both extra terms vanish because the earlier pairs recur with an odd prime factor and the large orbits always retain one.
This proves the exact square, the two simple contributions per selected prime and the simultaneous residues in (4).
The correction prime ensures nonemptiness, and the exclusions give disjointness and (6) for each fixed \(H_i\) once \(2N\ge\max(d,i)\).

The powered companion matrix gives integral coefficients and evaluation at the original roots retains every multiplicity.
The second identity in the powering section has sign \((-1)^d=1\) before trace factors are removed.
Factoring the two signed binomials yields exactly the divisor sets in (5), each of total degree \(bN\).
Finite support allows rearrangement, and (2) applies to every factor at once for any fixed \(S\).
One may include all tested primes for any finite list of grids, since resultants respect coefficient reduction.

For the separate splitting obstruction, a torsion factor would force a zero resultant, and the positive entry at \(2^g+1\) over two forces a factor \(F\) of degree at least \(2g\).
Indeed \(X^{2^g+1}-1\) is separable over \(\mathbb F_2\), so a root of its cyclotomic factor of index \(2^g+1\) has this exact order and degree \(2g\).
The chosen monic irreducible factor of \(H\) has constant term a unit and is nontorsion.
In C938 v2 distinct embeddings of the splitting field are separated by an integral linear combination of roots after finitely many parameter exclusions.
Its minimal polynomial has infinitely many prime divisors of nonzero values by the substitution giving \(1+L_0tW(t)\).
After excluding two, the common denominator and discriminants, specialization of the monic divisibility identity gives distinct nonzero roots of \(F\) in \(\mathbb F_p\).
Thus multiplication by \(X^{p-1}-1\) modulo \(F\) has every entry divisible by \(p\), so the nonzero determinant for \(H\) has valuation at least \(\deg F\) by multiplicativity.
The table gives at most two at the same exponent since \(p\nmid p-1\) and \(p^h+1>p-1\).
This contradiction works independently of diagonal exclusion.

### Evidence and limits

I accept the external statements at the indicated versions and hypotheses, using the cited local source inspections and the direct prime theorem readings above.
I did not re-audit the external proofs.
The cited Dus10, Mil22 and Wal05 passages supply the attributions for the elementary estimates and splitting steps raised in R2361 and R2258.
I found no unresolved source issue affecting this argument.
The earlier findings were checked only at their applicable interfaces, including the conditional scope of the precision interpretation.
Existence of a price satisfying all those laws lies outside this finding.

The denominator comparison uses the common scale \(q^{bJ}\) at unit arguments, which cancels in relative precision.
The cited padding orders have at least two distinct odd prime divisors, giving unit resultants with dyadic orders, including order one.
Here the finite realizations can have arbitrarily large house, hence arbitrarily large total logarithmic measure.
The upper bound \(\lambda\) for the normalized dyadic weight therefore supplies no shrinking sequence of actual positive measures and leaves the common coefficient and record requirements open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v8 statement](../../claims/Yin_C_G0931_v8.md#statement) | I checked the degree range, simultaneous family, quantifiers in (2)–(6), absolute constants and nonrealizability. |
| [Finding](#finding) | [Signed grid](../../claims/Yin_C_G0931_v8.md#origin) | I checked (1), the primitive conditional interpretation and the strict record comparison. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0931_v8.md#blocks) | I checked both residual factorizations, the exact degrees, inversion and the dyadic exclusions. |
| [Finding](#finding) | [Local depths](../../claims/Yin_C_G0931_v8.md#lifts) | I checked the lift ring, Frobenius, perturbations, the two tests at two and (8)–(11) for every order. |
| [Finding](#finding) | [Finite realization](../../claims/Yin_C_G0931_v8.md#realization) | I checked arbitrary refinements, irreducibility, unbounded exterior modulus and all power degrees. |
| [Finding](#finding) | [Interval estimate](../../claims/Yin_C_G0931_v8.md#primes) | I checked both zero cases and the uniform choice of the exponent and threshold. |
| [Finding](#finding) | [Initial choice](../../claims/Yin_C_G0931_v8.md#selection) | I checked the distinct reduced classes, prime sizes, induction and the deficit in (12). |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0931_v8.md#correction) | I checked the square roots, permanence of choices, modulus, interval and exclusions in (13)–(15). |
| [Finding](#finding) | [Total weights](../../claims/Yin_C_G0931_v8.md#bounds) | I checked finite support, both extra contributions, the uniform reserve and the dyadic identities. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0931_v8.md#powers) | I checked the sign, multiplicities, divisor products and simultaneous finite realizations. |
| [Finding](#finding) | [Splitting obstruction](../../claims/Yin_C_G0931_v8.md#splitting) | I checked the detected factor, splitting hypothesis and incompatible valuations at exponent p minus one. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0931_v8.md#limits) | I checked the normalized bound and its scope for a common polynomial. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the integral normalization and the deduction of the root sum with the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary qualification used in the deduction. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant order, leading power and root multiplicities. |
| [Finding](#finding) | [C931 v6](../../claims/Yin_C_G0931_v6.md#statement) | I checked the negative sign, nonvanishing, degree, content and conditional supremum in (3)–(4). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, the reciprocity threshold and the lower degree norm contradiction. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for the irreducible monic record. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection boundary and the inapplicable constant endpoint. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic definition, degree, integrality and divisor factorization used before reduction. |
| [Finding](#finding) | [C536 v1](../../claims/Yin_C_G0536_v1.md#fixed-prime-invisibility-proof) | I checked the finite subgroup argument, inverse orbit and coefficient construction used here. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked field existence, separability and the arithmetic Frobenius convention. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | I checked Theorem 9.1 for the complete field and simple roots of both lifted polynomials. |
| [Finding](#finding) | [C256 v1](../../claims/Yin_C_G0256_v1.md#fixed-prime-actual-growth) | I compared the depth recursion and checked the extra initial cancellation condition at two directly. |
| [Finding](#finding) | [Hun74 III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product step used on clearing denominators of monic factors. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk comparison and counting with multiplicity in Corollary 7.44. |
| [Finding](#finding) | [C147 v12](../../claims/Yin_C_G0147_v12.md#salem) | I checked the singleton fiber argument using only strict maximality and irreducibility. |
| [Finding](#finding) | [TZ24 v2 p. 1](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | I checked Theorem 1.1, the character dependence, both thresholds and uniform relative error. |
| [Finding](#finding) | [TZ24 v2 p. 2](../../literature/pdf/TZ24--arxiv-v2.pdf#page=2) | I checked (1.2), (1.4) and (1.7) for the exceptional zero and the error denominator. |
| [Finding](#finding) | [Xyl11 U001](../literature/Xyl11/Yin_U001.md#xyl11-u001) | I checked the definition of the least prime and uniformity over reduced classes. |
| [Finding](#finding) | [Xyl11 p. 66](../../literature/pdf/Xyl11.pdf#page=2) | I checked Theorem 1.1 in the publisher edition for the modulus four times the fifth power of the order. |
| [Finding](#finding) | [C901 v618](../../claims/Yin_C_G0901_v618.md#sum) | I checked only the factorial differences and their dyadic summation for the primorial bound. |
| [Finding](#finding) | [Dus10 p. 4](../literature/Dus10/readme.md#prime-powers) | I checked the attribution for the linear Chebyshev bound proved locally. |
| [Finding](#finding) | [C933 v11](../../claims/Yin_C_G0933_v11.md#norm) | I checked the full polynomial identity preceding the trace sign in (9). |
| [Finding](#finding) | [C938 v2](../../claims/Yin_C_G0938_v2.md#universality) | I checked the complete splitting argument for a monic irreducible unit polynomial and the finite prime exclusions. |
| [Finding](#finding) | [Mil22 pp. 77–78](../literature/Mil22/readme.md#simple-extension) | I checked the primitive element attribution and the additional integral choice made locally. |
| [Finding](#finding) | [Wal05 §4](../literature/Wal05/readme.md#splitting) | I checked the attribution for prime divisors and distinct complete splitting in Propositions 1–2. |
| [Finding](#finding) | [C931 v1 denominator](../../claims/Yin_C_G0931_v1.md#denominator) | I checked the common valuation scale at unit arguments under the strict coefficient condition. |
| [Finding](#finding) | [C931 v1 padding](../../claims/Yin_C_G0931_v1.md#padding) | I checked the two odd prime factors and the unit conclusion for every dyadic order. |
| [Finding](#finding) | [Lou97 U001](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the unequal order unit case, the value at one and the scope of the counting correction. |
| [Finding](#finding) | [R3172](Yin_R_G3172_v1.md#finding) | I compared the conditional precision hypotheses and the sum over finite places in the earlier finding. |
| [Finding](#finding) | [R3173](Yin_R_G3173_v1.md#finding) | I checked the content correction, the empty list and the distinction between height ranges. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the record argument and embedding multiplicities in the earlier finding. |
| [Finding](#finding) | [R737](Yin_R_G0737_v1.md#current-g414-complete-self-finding) | I compared the self-review of the finite field and coefficient steps in C536. |
| [Finding](#finding) | [R527](Yin_R_G0527_v1.md#current-cyclic-table-finding) | I checked the self-review boundary for possible initial cancellation in C256. |
| [Finding](#finding) | [R1264](Yin_R_G1264_v1.md#finding) | I compared the strict maximality test in the power map. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I checked the factorial calculation and the earlier attribution question for the prime sum. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | I compared the sign in the relative norm identity at (9). |
| [Finding](#finding) | [R2258](Yin_R_G2258_v1.md#finding) | I checked the scope of the splitting proof and the earlier request for exact attributions. |
| [Finding](#finding) | [R1797](Yin_R_G1797_v1.md#finding) | I compared the unit and denominator conclusions at the cited sections of C931 v1. |
