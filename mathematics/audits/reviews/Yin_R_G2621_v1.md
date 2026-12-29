---
author: Yin
---

# Three-term identities for Salem polynomials

<a id="finding"></a>
## Independent review of the construction and obstructions

At 2026-12-29T09:03 UTC I found the full statement and argument of [C968 v1](../../claims/Yin_C_G0968_v1.md#powers) supported at SHA-256 `2CA692A7EDB871AC2CE310C9BE22E82C1172C52CA462E86FD45CC67863A2FFEE`, before assessment.
I reviewed the mathematics as a separate agent for Sheng Yin and took no part in developing the proof.
I received the fixed text and assignment without development discussion or author defenses.
I examined the arguments and necessary mathematical inputs, recomputed the finite example and reported my initial findings before consulting prior assessments or reviews.
I then checked the selected decisions, the applicable scopes of their findings and the source evidence.
I verified that the only change from the first inspection was the more precise locator for the Pisot lower bound.

### The two generators

For a primitive identity the three entries \(A,-B,RH\) are coprime in the sense required by the triple gap.
Their total logarithmic measure is \(m(A)+m(B)+m(H)+m(R)>0\).
Thus the proposed vanishing auxiliary cost would exclude a shrinking Salem sequence.
The examples address the stronger demand for identities with cyclotomic products and monomials at every Salem number.

Expanding the product subtracted from \(1+z^{N+3}\) gives \(z^2+z^3+z^N+z^{N+1}\).
I checked the Salem factorization used from C248, whose selected finding is a self-review.
In the perturbation of \(z^N f+f^*\) with \(f=z^3-z-1\), the strict boundary dominance of \((1+\epsilon)z^Nf\) leaves at most one exterior root in the limit.
The signs at the positive root \(\rho\) of \(f\) and at \(4/3\) are opposite for \(N\ge16\), since \(4^{16}-85\cdot3^{16}=635996011>0\).
Reciprocity and the unit constant put the inverse in the same irreducible factor, whose trace in degree two would lie strictly between two and three.
The other factors are cyclotomic.
The exterior roots are distinct since two different exponents at the same root would force \(f=f^*=0\) there.
They converge to \(\rho\) since \(f(\gamma_N)=-\gamma_N^{-N}f^*(\gamma_N)\to0\).
Their degrees tend to infinity by finiteness of monic integral polynomials of bounded degree with roots bounded by \(4/3\).
Every common divisor on the right is cyclotomic up to sign and so divides the cyclotomic complement.
Cancellation therefore gives the required primitive identity.

For fixed \(\kappa>0\) the uniform relative estimate in C933 v2 makes \(S_{qJ}(\gamma)>0\) once \(q\ge q_0(\kappa)\) and \(q\ge d^{1+\kappa}\), simultaneously for all \(J\ge1\).
I checked the order and field quantifiers against [R1812](Yin_R_G1812_v1.md#finding), including the external equal-field inequality for unit triples with a field-independent constant.
In the original field the order modulo the chosen prime ideal drops from \(qJ\) to \(J\) on taking the \(q\)-th power, even when \(q,J\) share primes.
No \(1\le j<J\) has \(\alpha^j=1\) in the residue field, so the factorization of \(z^J-1\) singles out \(\Phi_J\), also for \(J=1\).
The sign of \(e_J\) is immaterial.
The valuation of \(a/b\) must cancel a nonzero valuation, giving \(p\mid ab\) and \(p^d\ge p^f\ge qJ+1\).
With scalar \(\pm1\) this is impossible, and with empty support nontorsion permits only the identical signed monomials after cancellation.

The unique exterior embedding is the only one over the positive value of any fixed positive power.
Separability gives relative degree one and preserves the Salem conjugate pattern.
In the displayed family the powers have logarithmic measure \(q\log\gamma_N\), so this obstruction leaves the shrinking case open.
The separate order bound uses a reciprocal minimum of bounded positive measure and nonempty support.
The aligned-product lower estimates concern the entire difference and give no such lower estimate for a chosen factor by additivity alone.

### The index 630 calculation

I matched the exponents and signs to Bailey and Broadhurst (1)–(2) and worked over \(\mathbb Z[z]\).
Binary powering modulo \(R\) and, separately, expansion of both products followed by monic long division gave the same ten zero remainder coefficients.
The degrees of \(A,B\) are \(821,889\), with constants \(0,1\).
For each order \(d\), counting the indices divisible by \(d\) with repetitions in each list and taking the lesser count gives the exponent of \(\Phi_d\) in the gcd \(G\).
I obtained \(\deg G=581\), \(G(0)=1\) and exact division giving \((A-B)/(GR)\) of degree \(298\), leading and constant coefficients both \(-1\).

At \(-9/10\) exact rational evaluation gives
\[
  \lfloor10^{10} A\rfloor=111019662,\qquad
  \lfloor10^{10} B\rfloor=87776692 .
\]
This proves the stated intervals and the sign change for \(A-B\).
I expanded the displayed identity for \(R(-x)\) and checked \(x^3(1-x)\le x(1-x)\le1/4\) on \((0,1)\).
Neither \(R\) nor \(G\) removes the real zero of modulus strictly below \(9/10\).
The constant-term form of Jensen's formula gives the strict lower bound \(\log(10/9)\) for the quotient.

### Uniformity over the rational directions

The gap for types I–III applies to every monic representation in Theorem 7.3.
In type IV the strict order \(\tau<r_P<r_Q\) separates the three exterior roots.
The signs at zero give \(P(0)=L(0)=F(0)=1\).
The complete monic polynomial in the disk and logarithm estimates is \((z-1)F\), whose sole exterior root is simple.
Removing \(z-1\) leaves the stated cyclotomic multiple of \(R\) and adds only a fixed square-integrable logarithm to the centered comparison.
The measures of \(P,L\) diverge separately by the escape of both input radii.

In the notation of C914 v8 the quotient \(P/F\) equals \((1-z)U\).
Eventually on \(|z|\le1/2\) the factor \((1-z)O_P/((1-z/r)I_\tau)\) is uniformly bounded and equals one at zero.
Multiplying by \(1-rz\) and applying Cauchy's estimates on the smaller disk gives the asserted remainder and \(c=[z]E=-r+O(1)\).
In particular \(E\ne0\) eventually.

If \(r/g\) were bounded on a subsequence, the centered \(L^2\) estimate and the upper bound on \(\log(r/g)-\log\tau\) would bound the integral of \(\log^+|P/(gF)|\).
Since \(g\ge1\), we have \(|E_0/F|\le1+|P/(gF)|\) almost everywhere, giving bounded \(h(F,E_0)\) even in the presence of common circle zeros.
The height theorem allows arbitrary nonzero integral pairs.
I checked the descent through the same intermediate step as [R1474](Yin_R_G1474_v1.md#finding).
Its bounded-length integral residuals have the original ratio and no common nonzero nontorsion zero.
No assumption of monicity on the denominator is needed for this step.
Any common nontorsion factor of \(F,E_0\) would divide \(P\) and would have to contain \(\tau\), which is impossible.
The residual multiplicity difference thus leaves exactly the roots of \(R\) on the numerator side away from zero and torsion.
After removing a monomial that numerator is an integer leading coefficient times \(R\) times a monic cyclotomic product.
Dividing by the coefficient preserves integrality and cannot increase length.
Bounded length bounds support, contradicting the fixed-support gap at positive measure \(\log\tau\to0\).
This gives \(r/g\to\infty\).

Since \(E(0)=0\), the constant term fixes \(a\in\mathbb Z\) and the primitive coefficients of \(E_0\) force \(b\in\mathbb Z\).
For \(a=0\) remove the simple root at zero before applying Jensen's formula to the constant term \(bc/g\), whose absolute value tends to infinity for every choice of nonzero integral \(b\).
For \(ab\ne0\), bounded measure would bound \(|a|\), and at \(x=-2ag/(bc)\) one has
\[
 |x|=O\left(\frac{|a|g}{|b|r}\right)=o(1),\qquad
 \frac{|b|r}{g}|x|^2=O(|a|\,|x|)=o(|a|).
\]
Thus the opposite signs persist uniformly even for unbounded \(|b|\).
The only zero of \(F\) inside the disk is \(1/\tau\to1\), so the real zero between \(0\) and \(x\) belongs to the integral polynomial.
The logarithmic measure of that polynomial is at least \(\log|a|+\log(1/|x|)\), a contradiction.
For each fixed pair the degree is bounded, and every integer coefficient is bounded in modulus by the multiplicative measure times a binomial coefficient.
Thus each bounded range of measures contains only finitely many representatives for the pair, so the stated minimum exists.
Removing monomials and cyclotomic factors preserves the measure.

### Sources and limits

I found the source identifications and applicability sufficient.
I checked McKee and Smyth, arXiv:1008.0731v2, Theorems 7.1, 7.3 and 9.2 on pp. 16–18.
The reciprocal and monomial operations preserve the cost of the Pisot minimum, at least \(\log\rho\) by Smyth's bound and the elementary integer and reciprocal cases.
The coverage theorem allows expanding inputs, and the smallest-number theorem assumes existence.
For arXiv:0907.0371v1 I checked the measure convention, Corollary 2, Theorem 4, the excluded measure and block decomposition on pp. 1 and 3–6.
Two noncyclotomic blocks already exceed \(1.3\) in multiplicative measure since \(R(8/7)=-184436951/282475249<0\) for the degree-ten polynomial and \((8/7)^2>1.3\).
The exclusion for a single block therefore suffices.

In the 12 October 1999 Bailey–Broadhurst manuscript I checked pp. 2–4 and 10.
Equations (10)–(12) give the pointwise relation and norm test, while (37)–(38) clear to \(z^{7+m}f-f^*\).
Neither these passages nor the count for products of many powers settles coverage for one prescribed factor.
I checked Dobrowolski and Smyth, Theorem 2 on p. 2, for the full bounded-support multiple.
I used the remaining identified external statements at their recorded scopes.
I did not reprove the prior project results in full, audit the original classifications or numerical searches, or replay the external formal verification behind the primitive ideal estimate.
This finding concerns the intermediate Claim only and makes no Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Power tests](../../claims/Yin_C_G0968_v1.md#powers) | Opening question, triple implication, every N at least 16, uniform scalar obstruction and preservation of degree. |
| [Finding](#finding) | [Index 630](../../claims/Yin_C_G0968_v1.md#example) | Clearing, both exact divisibility checks, rational signs, common factors and the strict measure bound. |
| [Finding](#finding) | [Rational directions](../../claims/Yin_C_G0968_v1.md#interlacing) | Every chosen representation and all varying rational directions, including content, descent, minimum and removals. |
| [Finding](#finding) | [Coverage](../../claims/Yin_C_G0968_v1.md#sources) | All three source comparisons, the single-factor limitation and the stated search boundary. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure on the probability circle. |
| [Finding](#finding) | [Triple gap](../../claims/Yin_C_G0345_v1031.md#statement) | Integral coprimality, three nonzero entries and the positive alternative. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0248_v1.md#statement) | Complete polynomial, Salem factor, unbounded degree and limiting root. |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0248_v1.md#argument) | Perturbation, reciprocal factor and rational interval only. |
| [Finding](#finding) | [Kronecker criterion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure one for signed products with all monomial and cyclotomic multiplicities. |
| [Finding](#finding) | [Binomial factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Monicity, integrality, irreducibility and the full divisor factorization. |
| [Finding](#finding) | [Primitive ideals](../../claims/Yin_C_G0933_v2.md#statement) | Uniform positive simple weight for the original unit at order qJ. |
| [Finding](#finding) | [Order calculation](../../claims/Yin_C_G0933_v2.md#simple) | Valuations away from the index and exact residue order. |
| [Finding](#finding) | [Equal-field theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Triple specialization with arbitrary base field and no exceptional polynomial. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Unit triples with one normalized contribution per ideal. |
| [Finding](#finding) | [External acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Scope and verification limits of the input to C933 v2. |
| [Finding](#finding) | [Primitive ideal review](Yin_R_G1812_v1.md#finding) | Uniformity, order and scope of external verification used in C933 v2. |
| [Finding](#finding) | [Largest order](../../claims/Yin_C_G0933_v3.md#maximal) | Exclusion of smaller indices, including arbitrary exponent signs. |
| [Finding](#finding) | [Distinct orders](../../claims/Yin_C_G0933_v222.md#statement) | Bounded positive measure, reciprocal minimum and nonempty support with arbitrary rational scalar. |
| [Finding](#finding) | [Aligned products](../../claims/Yin_C_G0345_v901.md#statement) | Estimates for the full polynomial with its stated alignment and signs. |
| [Finding](#finding) | [Bailey and Broadhurst](../literature/BB99/readme.md#edition) | Author manuscript, equations (1)–(2), (10)–(12) and (37)–(38), including the reciprocal sign. |
| [Finding](#finding) | [Lehmer polynomial](../../claims/Yin_C_G0933_v16.md#arithmetic) | Degree-ten minimum and unique positive exterior root. |
| [Finding](#finding) | [Interlacing theorem](../literature/MS12b/Yin_U002.md#ms12b-u002) | Theorems 7.3 and 9.2, monicity, type 2 SS conditions and smallest-number hypothesis. |
| [Finding](#finding) | [Type restriction](../../claims/Yin_C_G0901_v575.md#statement) | Uniform exclusion of types I–III for every sufficiently small output. |
| [Finding](#finding) | [Orientation](../../claims/Yin_C_G0904_v189.md#statement) | Reciprocity signs and strict order of the exterior roots. |
| [Finding](#finding) | [Pisot bound](../../claims/Yin_C_G0904_v189.md#pisot) | Nonreciprocal, reciprocal and integer cases of the plastic-number lower bound. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Multiplicative threshold for a nonreciprocal Pisot minimum. |
| [Finding](#finding) | [Complete factorization](../../claims/Yin_C_G0914_v4.md#core-moments) | Sole simple exterior root of the cleared polynomial and its cyclotomic remainder. |
| [Finding](#finding) | [Escaping radii](../../claims/Yin_C_G0147_v200.md#radii) | Both monic input radii diverge on every such sequence. |
| [Finding](#finding) | [Disk factors](../../claims/Yin_C_G0914_v8.md#outer) | Normalization, sign, bounded outer factor and inverse on compact subdisks. |
| [Finding](#finding) | [Centered logarithms](../../claims/Yin_C_G0914_v7.md#input-tail) | Absolute square-integrable comparison for complete polynomials before the crossing tests. |
| [Finding](#finding) | [Removal hypothesis](../../claims/Yin_C_G0147_v200.md#removal) | Monicity of both nontorsion parts in the stated conclusion. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Bounded integral presentations for arbitrary nonzero integral pairs of bounded height. |
| [Finding](#finding) | [Common-factor descent](../../claims/Yin_C_G0147_v154.md#descent) | Through the bounded integral residuals without common nonzero nontorsion roots. |
| [Finding](#finding) | [Removal and radius review](Yin_R_G1474_v1.md#finding) | Intermediate descent, full-factor comparison and escape of the input radii. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for the nonzero integral multiple with uniformly bounded support. |
| [Finding](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Center nonzero after monomial removal, including boundary zeros and multiplicity. |
| [Finding](#finding) | [Pisot representation](../literature/MS12b/Yin_U001.md#ms12b-u001) | Both signs in Theorem 7.1, the Pisot polynomial convention and reciprocal. |
| [Finding](#finding) | [Matrix measures](../literature/MS12/Yin_U001.md#ms12-u001) | Entire reciprocal polynomial, exact excluded measure and block multiplicativity. |
| [Finding](#finding) | [Count for products](../../claims/Yin_C_G0147_v321.md#records) | Quantifiers for many choices of powers and limitation for one prescribed factor. |
