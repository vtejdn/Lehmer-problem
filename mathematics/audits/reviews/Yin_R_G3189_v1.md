---
author: Yin
---

# Independent review of reconstruction on dyadic grids in C931 v10

## Finding

At 2027-01-01T05:47 UTC I found no mathematical gap in the full intermediate statement and proof of [C931 v10](../../claims/Yin_C_G0931_v10.md#statement).
I reviewed the working file `mathematics/claims/Yin_C_G0931_v10.md` with SHA-256 `9F55DA62830AB64EBE42F7ED204A3FC17F8ABA57D96F25A8DE11B0A50F1FDC4E`.
The fixed shift may depend on the data, the formula holds on the interior interval, and the limit concerns the maximum there.
The two-label examples exclude every fixed nonzero integer polynomial at the original lengths in the stated resultant sense.
This finding gives no Task verdict or uniform lower bound for positive Mahler measure.

I worked for Sheng Yin as a separate Codex reviewer in a fresh context and took no part in developing the proof.
I received the fixed candidate, the mathematical objective, the requested checks and access to the scoped local inputs.
I formed my first findings from the candidate and the cited mathematical bodies with assessment histories and prior findings withheld.
I then checked the relevant decisions, the retained calculation in C265 following its history, the local source evidence and the applicable passages of [R3181](Yin_R_G3181_v1.md#finding) and [R3182](Yin_R_G3182_v1.md#finding) on v9.
I checked the arguments used here directly.
I received no development dialogue or author defense.

### Finite windows and the common sequence

First choose \(r\) with \(r(\sigma-\beta)>D\sigma\), then take \(H\) large enough for (1) and \(H\ge4r\).
All unions of exceptional sets within one grid involve a fixed number of multipliers, so their logarithmic cost is \(o(N)\).
The trivial extension in the Chebotarev count recorded in KW22 gives \(\pi(x)\sim x/\log x\), and restricting the lower estimate to primes above \(x^{1-\varepsilon}\) and letting \(\varepsilon\) decrease to zero gives the stated prime sum.
For each start \(a\), the largest index is \(a+5r+1+r-1=a+6r\le4H\).
At each common prime through \(\sigma Na\), a subset with product \(z\) contributes entries \(z^{Na}z^{Ni}z^{Nj}\) of rank one over the algebraic closure.
Field extension preserves the rank, so the reduced rank is at most \(D\).
In any square minor of size \(r\), subtracting lifts of combinations of a basis of reduced rows leaves at least \(r-D\) rows divisible by the prime.
The resulting lower bound for a nonzero minor exceeds its permutation bound since \(((r-D)\sigma-r\beta)a-6r^2\beta\) is positive at \(H\) and increasing.
There are only finitely many starts and minors, so all these minors vanish on one common tail.

A relation supported from \(u\) through \(v\) has \(u<v\) because no column is zero.
After trimming, the recurrence starts at the consecutive positions \(a+u\) through \(a+5r+1+u\) and its final translate ends at \(a+5r+1+v\).
These are exactly all its translates in the claimed interval.
The two nonzero end coefficients allow unique extension in both directions from \(v-u\) consecutive values.
Even when the untrimmed ends vanish, the extension agrees on \([a+r,a+5r]\).
These intervals cover \(I\) and successive ones share \(4r\) entries.
The product of two annihilators has order at most \(2r\) and nonzero ends, so that many successive zeros of the difference force global agreement.

For the two representations of \(2Nj\), the logarithmic sum over common primes is at least \(2\sigma Nj-o(N)\).
A nonzero difference would be divisible by their product and have log modulus at most \(2\beta Nj+o(N)\).
Thus the readings coincide for \(j,2j\in I\).
The number of such consecutive indices is \(H-r-\lceil r/2\rceil+1\ge2r\).
Squaring the invertible state matrix gives an annihilator of degree at most \(r\) with nonzero ends by its characteristic polynomial.
The same propagation proves (6) on all of \(\mathbb Z\), so a single fixed rational sequence \(E\) suffices for all levels starting at \(N_0\).

### Reduction, split primes and the earlier scale

Outside a fixed finite set, the state, matrix and inverse are integral locally, and every power of the matrix remains invertible on reduction.
The adjugate identity supplies the characteristic recurrence, and triangularization puts all eigenvalues of each power in the original splitting field.
The agreement on \(\#I=3H-2r+1\ge r+D\) entries propagates modulo each eligible prime through \(\sigma HN\) to every positive index.
For \(e\) distinct local subset products \(z\), applying the powered annihilator \(f_k\) gives a Vandermonde system on \(e\) successive indices with coefficients equal to the multiplicities times \(z f_k(z)\) when starting at one.
Each \(z\) is nonzero and the multiplicities lie in \([1,D]\) with \(p>D\).
Hence all the \(z\) are roots, even if some eigenvalues coalesce.
At a completely split prime this puts every \(x_{p,i}^N\) in \(\mathbb F_p^\times\), proving (5).

For \(X=\sigma HN\), subtraction of the KW22 counts at \(X\) and \(X/2\) gives \((\delta/2+o(1))X/\log X\) for each fixed class of density \(\delta>0\).
The identity class gives complete splitting in the fixed field over \(\mathbb Q\) with density the reciprocal of its degree.
Removing the exceptional \(o(N/\log N)\) primes and the fixed exclusions leaves the required count at every large level.
In the two cases of the v8 prescription an order is at least \(p^{g-1}+1\), which exceeds \(N(p-1)=O(p^2)\) for \(g\ge4\) on this interval.
Only that prescription enters the contradiction.
The broader existence and valuation assertions of v8 are outside this reliance.

For the separate choice of primes in (7), the translate of \(X^4+1\) is monic Eisenstein at two and the odd powers give the four automorphisms.
At odd primes the fourth power of the reduced primitive root is \(-1\), so arithmetic Frobenius with exponent three detects \(p\equiv3\bmod 8\).
Its class has density \(1/4\) in this cyclotomic extension.
No intersection with the preceding splitting condition is required.
For such \(p\), \(v_2(p^a-1)\) is one for odd \(a\) and \(2+v_2(a)\) for even \(a\), by successive squaring.
The factors of the ordered-basis count for \(\operatorname{GL}_l\) use \(a=1,\ldots,l\), and Frobenius raised to \(d!\) fixes every label.
The two periods thus divide \(\#\operatorname{GL}_l(\mathbb F_p)\) and \(p^{d!}-1\), respectively.
One \(t\) bounds the two-adic valuations of both periods for all these primes.
For \(k\ge t\), take \(c>0\) inverse to \(2^{k-t}\) modulo the odd part of the least common multiple of the two bounds.
Then \(2^kc\equiv2^t\) modulo both bounds, also after multiplication by \(N_0\) on the label side.
Propagation permits substitution of \(cj\) for every \(j\ge1\).
The intervals escape to infinity, giving infinitely many distinct primes for the same earlier sequence.

### Lifting and integrality

For \(A(j)=E(2^tj)\), the identity \(A(2^{k-t}j)=B_{N_0 2^k,j}\) for \(k\ge t\) and \(j\in I\) shows that \(A\) is nonzero.
Any tail relation propagates back because its output satisfies the original invertible recurrence.
This permits removal of initial zero coefficients and ensures that a singular first Hankel square of minimal order \(a\) would give a shorter relation from \(a\) successive zero outputs.
Away from finitely many denominator, constant coefficient and determinant primes, the square has rank \(a\), so \(e\ge a\) in (7).
The preceding Vandermonde argument gives \(e\le a\), proving equality and simple nonzero roots modulo those primes.
Lying over applies to \(\mathbb Z\subset\mathcal O_K\) in the splitting field of this minimal recurrence, with denominators inverted away from the chosen primes.
The reduced roots match the products bijectively after equal products are grouped.
Finitely many assignments of indexed subsets and inverse permutations allow one common infinite choice.
For each fixed identity, clearing denominators gives an algebraic integer whose minimal polynomial would have a nonzero constant term divisible by infinitely many primes if the identity failed.
This proves the subset and inversion identities and (8) for every fixed \(j\) before any global integrality assertion.

A single further dyadic power makes every torsion entry and every torsion ratio of subset products have odd order.
After regrouping, no distinct bases merge at a later dyadic power and the positive multiplicities still sum to \(D\).
With \(M\) enlarged by the same factor, (6) gives (9) for \(q=N/M\) on the observed interval.

At a finite place use the integer valuation \(w=\operatorname{ord}_{\mathfrak p}\) with \(w(p)=e_{\mathfrak p}\).
This is \(e_{\mathfrak p}\) times the normalized valuation in C265.
If the maximal norm \(R>1\), dividing by \(\xi_*^{qj}\) bounds the normalized reading by \(R^{-qj}\) and every term of smaller norm by a fixed ratio less than one raised to \(qj\).
The ultrametric inequality gives (10) uniformly on \(I\).
For a ratio \(z\) of distinct maximal bases, \(z^{2^h}-1\) never vanishes.
Its valuation is zero unless the residue order divides the dyadic exponent.
Once the valuation is positive, the other factor in the difference of squares is a unit in odd residue characteristic.
At two, writing \(b=z^{2^h}-1\), the increment is \(w(2+b)\ge1\) and equals \(w(2)\) once \(w(b)>w(2)\).
A possible larger jump at equality is finite and occurs at most once for this fixed ratio.
Thus the bound \(O(1+h)\) holds for local units without assuming the desired global conclusion.

On \(\#U\le D\) consecutive indices the determinant is a unit times the product of the pairwise differences of \(z_u^q\).
Its valuation is \(O(1+\log q)\), including the empty product for a single maximal term.
The cofactors are integral locally, so the inverse matrix applied to (10) forces every fixed nonzero multiplicity to tend to zero in this norm.
This contradiction proves all finite bounds.
In a Galois field conjugation permutes the places over each prime, so the rational coefficients of each monic minimal polynomial are integral at every prime.
The singleton products are algebraic integers and their inverses occur in the same list, so each singleton is a unit.

### Recovery and the maximum

The powered product is rational for all positive indices by (8) and has no vanishing factor.
For any conjugate list, consecutive powers identify the multiset of subset products by Vandermonde inversion.
In the group algebra the v9 grading exists by avoiding finitely many hyperplanes in the rational quotient by torsion.
Each odd-order binomial has inverse given by half the alternating sum.
Orienting negative degrees therefore leaves an invertible lowest component, including the extracted monomial.
After its removal the least positive component counts the entries of that degree.
Each corresponding binomial preserves the lowest term of any nonzero finite sum upon multiplication, which justifies cancellation even in the presence of zero divisors.
Inversion symmetry doubles each oriented multiplicity, so the original non-torsion sublist is Galois stable.
Its monic polynomial has integral coefficients and each inverse pair contributes constant term one, including the empty product convention \(P=1\).

Dividing by the non-torsion product leaves a rational torsion product.
For \(z\ne1\) of odd order \(b\), \((1+z)\sum_{i=0}^{(b-1)/2}z^{2i}=1\).
These factors together form a positive rational unit by inverse pairing, and the remaining factors equal two.
Since \(q\) is dyadic, an odd order divides \(qj\) exactly when it divides \(j\), giving the count in (3) with multiplicity.

In the complex norm the greatest subset modulus \(R\) is the product of the moduli exceeding one.
The one-variable formula gives \(\log R=m(P)\).
The upper error in (4) is at most \(\log D/(N\min I)\).
A fixed deficit \(\epsilon>0\) in the maximum would give \(|B_{N,j}|/R^{qj}\le\exp(-\epsilon Nj)\) simultaneously for all \(j\in I\) on a subsequence.
Compactness gives simultaneous limits of the maximal phases, and smaller terms tend to zero.
Grouping equal limits adds positive multiplicities, so the resulting sum on at most \(D\) distinct nonzero bases cannot vanish on \(D\) successive indices.
This proves (4) also when \(R=1\).

### The two-label family and every original polynomial

For \(n=2^{k-s}j\), the trace \(\alpha^n+\alpha^{-n}\) has initial values \(2,3\) and recurrence with polynomial \(X^2-3X+1\).
The quotient of (11) by \(\alpha^n\) is \((1+\alpha^{-n})^2\), giving the required uniform growth and positive limit \(\lambda\to0\) as \(s\to\infty\).
Frobenius fixes or inverts a reduced root \(a\), including the repeated root at five.
Projection to its odd part and inversion of the \(2^s\)-power map there commute with both actions.
At two the root order is odd.
Failure of \(a_2^{2^{k-s}}=1\) requires \(2^{k-s+1}\) to divide \(p-1\) or \(p+1\).
Up to \(4H\sigma2^k\) the two classes contain at most \(2(1+4H\sigma2^k/2^{k-s+1})\) integers, uniformly in \(k\) for each fixed example.
For every remaining prime, \(x^{2^k}=a_o^{2^{k-s}}=a^{2^{k-s}}\) gives the desired reduction for every multiplier simultaneously.

For a fixed \(j\in I\) put \(m=2^k j\).
The absolute resultant has leading factor \(|\operatorname{lc}(F)|^m\) and one factor \(|1+u^m|\) per root with multiplicity.
Constant polynomials, zero roots and roots off the circle give their terms in (12) directly.
Torsion powers eventually range over a finite set of odd-order values avoiding \(-1\).
For a nontorsion algebraic \(u\) on the circle, the Wus02 form with arguments \(u,-1\) and coefficients \(2m,-2b\), where \(b\) is nearest to \(2m\arg(u)/(2\pi)\), is nonzero since its exponential is \(u^{2m}\ne1\).
The arguments have fixed modified heights and the coefficient height is \(O_u(\log(2m))\).
The distance estimate and \(|u^m-1|\le2\) give \(-O_u(\log(2m))\le\log|1+u^m|\le\log2\).
This proves (12) for each fixed nonzero integer polynomial of arbitrary degree.
A positive periodic factor on integer indices has bounded logarithm and leaves this limit unchanged.

The product of all outside roots is real, and the sign making the product positive and the absolute leading coefficient are rational.
Every conjugate of \(\exp m(F)\) comes from an automorphism of the splitting field.
The image multiset has the same size, with multiplicities bounded by those in \(F\).
Replacing even one outside occurrence by an occurrence of modulus at most one strictly lowers the modulus.
Equality therefore fixes the whole outside multiset and the value.
For \(\varphi\), norm \(-1\) excludes a square in \(\mathbb Q(\sqrt5)\).
For every \(s\ge2\) the field generated by \(\varphi^{1/2^{s-1}}\) contains \(\sqrt\varphi\) and \(\mathbb Q(\sqrt5)\).
Extending the embedding that negates \(\sqrt\varphi\) gives a distinct image of equal modulus, also for \(s=2\).
This excludes \(m(F)=\lambda\), and replacing \(s\) by \(s-u\) excludes \(M=2^u\) for \(0\le u\le s-2\).
Thus the shift is unbounded even at fixed \(d=2,\beta,\sigma,r,H\).

### Source scope

I checked the selected proofs at the relevant sections of [C931 v9](../../claims/Yin_C_G0931_v9.md#decision-consecutive-congruence-reconstruction), [C931 v1](../../claims/Yin_C_G0931_v1.md#decision-dyadic-units-and-bridge), [C933 v5](../../claims/Yin_C_G0933_v5.md#decision-weighted-frobenius-powers) and [C265 v1](../../claims/Yin_C_G0265_v1.md#decision-complete-retained-proof-adoption).
I found the cited local source evidence sufficient for the uses below.
I accepted the recorded external statements at their checked editions and hypotheses, including the fixed-field counting asymptotic and the complex logarithmic form.
I checked the specializations, the argument for the factors with positive signs and the extension of the conjugate comparison to arbitrary integer polynomials.
I did not re-audit the original external proofs or certify the full valuation construction, a test with no missed primes or a solution of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v10 statement](../../claims/Yin_C_G0931_v10.md#statement) | I checked (1) through (5), the fixed data, the two intervals, the quantifiers and the counterexamples. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0931_v10.md#origin) | I checked the comparison between individual dyadic grids, finitely many multipliers and all consecutive lengths. |
| [Finding](#finding) | [Short recurrences](../../claims/Yin_C_G0931_v10.md#local) | I checked the minor bounds, both trimmed ends, propagation and the exact union of windows. |
| [Finding](#finding) | [Level compatibility](../../claims/Yin_C_G0931_v10.md#overlap) | I checked the common prime sum, overlap count and the two-sided identity (6). |
| [Finding](#finding) | [Completely split primes](../../claims/Yin_C_G0931_v10.md#splitting) | I checked the powered recurrence, local multiplicities, field, prime interval and order obstruction. |
| [Finding](#finding) | [Common earlier power](../../claims/Yin_C_G0931_v10.md#shift) | I checked the separate Frobenius class, the two periods and the simultaneous congruence giving (7). |
| [Finding](#finding) | [Rational recurrence](../../claims/Yin_C_G0931_v10.md#rational) | I checked minimality, rank after reduction, the common assignment and the further powering in (8) and (9). |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0931_v10.md#integral) | I checked (10), the exceptional valuation jump, the determinant estimate and global units. |
| [Finding](#finding) | [Descent and growth](../../claims/Yin_C_G0931_v10.md#recovery) | I checked recovery with torsion, the count in (3) and the phase argument for the maximum in (4). |
| [Finding](#finding) | [Two local labels](../../claims/Yin_C_G0931_v10.md#delay) | I checked the trace, local root choices and uniform exceptional count in (11). |
| [Finding](#finding) | [Original lengths](../../claims/Yin_C_G0931_v10.md#original) | I checked (12), all degrees and leading coefficients, periodic factors and the exclusions for smaller shifts. |
| [Finding](#finding) | [C931 v8 statement](../../claims/Yin_C_G0931_v8.md#statement) | I compared the single-grid congruences in (4) and the scope of the additional valuation conditions. |
| [Finding](#finding) | [C931 v8 orders](../../claims/Yin_C_G0931_v8.md#blocks) | I checked the orders for assigned and unassigned primes used in the contradiction to (5). |
| [Finding](#finding) | [C931 v9 statement](../../claims/Yin_C_G0931_v9.md#statement) | I checked the consecutive-length hypotheses and the scale of its reconstruction for comparison. |
| [Finding](#finding) | [C931 v9 determinants](../../claims/Yin_C_G0931_v9.md#rank) | I checked the subset rank expansion, row divisibility and conversion of the prime count to a logarithmic sum. |
| [Finding](#finding) | [C931 v9 lifting](../../claims/Yin_C_G0931_v9.md#lifting) | I checked propagation, exact rank, Vandermonde inversion and lifting after excluding denominator primes. |
| [Finding](#finding) | [C931 v9 positive binomials](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked the grading, odd-order units, injective cancellation and inverse multiplicities. |
| [Finding](#finding) | [C931 v9 torsion and measure](../../claims/Yin_C_G0931_v9.md#growth) | I checked the positive rational unit and the maximal subset modulus in (10). |
| [Finding](#finding) | [C931 v9 application](../../claims/Yin_C_G0931_v9.md#application) | I checked the concluding comparison with reconstruction at consecutive lengths and its growth scale. |
| [Finding](#finding) | [C931 v1 coordinates](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the translated cyclotomic polynomial at order eight. |
| [Finding](#finding) | [C933 v5 orbits](../../claims/Yin_C_G0933_v5.md#orbits) | I checked the arithmetic Frobenius convention for the residue action. |
| [Finding](#finding) | [C265 v1 increments](../../claims/Yin_C_G0265_v1.md#old-layer-exception-threshold) | I checked the local doubling calculation in (4) after rescaling to integer valuations. |
| [Finding](#finding) | [KW22 U001](../literature/KW22/Yin_U001.md#kw22-u001) | I checked the count recorded from Section 1 for the trivial field, complete splitting and the class acting by cubing. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the decomposition group action and finite residue field hypotheses in Tags 09EC and 09ED. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked the injective integral inclusion required by Tag 00GQ for reduction in the splitting field. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorem 4.1 at two. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked the finite-field Frobenius action for the orders and the local labels. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime-ideal valuation and its conversion to the normalization at the rational prime. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient exponent and root multiplicities in the absolute resultant. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and circle roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen (1.2) and the integrable boundary terms used in the root formula. |
| [Finding](#finding) | [Wus02 U001 logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked Section 5 as recorded for two algebraic arguments and the modified coefficient height. |
| [Finding](#finding) | [Wus02 U001 distance estimate](../literature/Wus02/Yin_U001.md#unit-circle) | I checked the distance specialization at twice the original length and its nonvanishing hypothesis. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-perron-mahler-value) | I checked the Section 10 comparison for algebraic integers and the scope of the local extension to all integer polynomials. |
| [Finding](#finding) | [Hillar and Levine](../literature/HL04/readme.md#recurrence) | I checked the attribution for the signed subset expansion in (4.1) and the direct change to positive signs. |
| [Finding](#finding) | [Hillar](../literature/Hil05/readme.md#factors) | I checked the scope of the grading method in Lemmas 2.6 through 2.8 as attribution in v9. |
