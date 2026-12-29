---
author: Yin
---

# Independent review of the minimum cost of completing the fibers of a rational map

<a id="finding"></a>
## The lower bound, exact costs and small-measure consequence

At 2026-12-29T12:09 UTC I found no mathematical gap in the full statement and proof of [C976 v8](../../claims/Yin_C_G0976_v8.md#statement).
I checked the 9,792-byte candidate before assessment with SHA-256 `DB9547B84351F5B52DF8712F0B0CD46A0F9FEECF57B0EC2AF163ED46D85B903C`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate context and took no part in the development or repair of the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessment histories, prior findings and source records.
I received no earlier verdict on the candidate, development discussion or author defense.
This review covers the intermediate result for every \(P\) satisfying its hypotheses, with no Task completion judgment.

### Input and reduction

The argument allows reducible \(P\).
Monicity and constant term one make every root a unit, and reciprocity makes inversion a permutation of the roots.
For the conditional application to shrinking strict records, a positive-measure proper factor of smaller degree would contradict strict improvement.
On the tail the endpoint bounds give a monic unit minimum after choosing the sign, and Smyth's strict inequality gives reciprocity.
Irreducibility in characteristic zero and positive measure give simple nontorsion roots.
Galois transitivity makes all classes of conjugates modulo roots of unity have the same size \(f\).
If \(f>1\), the products within the classes would give a monic integral polynomial of degree \(d/f\) with the same positive measure, since moduli are constant within each class.
This proves the required distinctness for all powers simultaneously.

An invertible target change preserves both the span and coprimality by the inverse linear combinations.
Nonconstancy makes the generators independent, so each nonzero linear factor of a homogeneous form gives a nonzero polynomial.
Factorization over \(\overline{\mathbb Q}\) describes the product condition with integrality and divisibility by \(P\) still required.
Each representation involves only finitely many algebraic coefficients, so a number field contains all of them.
Ordinary coprimality implies geometric Laurent coprimality here.

The absolute Mahler height of a one-variable line is the sum of its root heights with multiplicity.
For integral \(F\) this gives \(m(F)-\log\operatorname{cont}(F)\) by primitive factorization, with positive content.
Scalar changes, zero roots and a constant representing a fiber at infinity add no root height.
Thus C976 v7 with divisor one gives \(m(F)\ge cn\) outside its exceptional form for every \(n\ge N\), including arbitrary positive multiplicities.
For negative exponent one reverses the endpoints, exchanging the two monomials in the power case and inverting the nonzero parameter in the quadratic case.
The minimum exponent in the support union is invariant under a basis change and equals zero by coprimality at zero.
This removes the remaining common Laurent shift.
The resulting bases give precisely the two target types in v8.
Every direction has at most \(E\) finite zeros, so \(d\le nE\).
For \(E\le d/N\) this gives \(n\ge d/E\ge N\) and hence \(m(F)\ge cd/E\).
An empty admissible set satisfies the same lower bound.

### Attainment and the two involutions

For \(j\ge1\), every Galois automorphism permutes the factors of \(L_j\), whose coefficients are algebraic integers.
Nonzero roots and distinct \(j\)-th powers give \(jd\) simple roots, including all roots of \(P\).
The root formula gives \(m(L_j)=j\mu\) even for roots on the circle.
For the power map a root \(\alpha\) of an admissible polynomial forces all its rotations by \(b\)-th roots of unity.
Consequently \(L_b\) divides it by monic division, and \(L_b\) itself is a product of the lines \(z^b-\alpha^b\).

For \(T=z^b\), integrality of \(F(z)=G(T)\) implies integrality of \(G\) by coefficient comparison.
The line \(T\) contributes only zero in the affine \(T\)-plane.
Every other line has constant term one after scaling and has root product \(1/\xi\).
Thus \(J_\xi\) pairs its roots, with a fixed point occurring twice in its fiber.
Conversely each two-element orbit gives a quadratic line by scaling to constant term one.
The coefficient ratio after removing all initial powers of \(T\) is \(\xi^h\), independent of the overall scalar.
At least one quadratic is necessary because \(P\) has nonzero roots.
This proves emptiness when there is no rational power.

For \(\xi\) of order \(l\), conjugation preserves the roots of \(G\) and takes \(J_\xi\) to \(J_{\xi^{-1}}\).
The composition generates rotations by \(\xi^2\), and \(J_\xi(\alpha^{-b})=\xi^{-1}\alpha^b\) supplies the odd coset for even \(l\).
This works also for \(l=1,2\).
The forced set in \(T\) is the union of the roots of \(T^l-\alpha^{bl}\), with all entries distinct.
The set is stable under \(J_\xi\) and has no fixed point since \(T^2=1/\xi\) would make \(T\) torsion.
It therefore gives an admissible \(L_{bl}\) dividing every admissible polynomial in \(\mathbb Z[z]\).

### The least rational power and the integer divisor

For nontorsion \(\xi\) with least exponent \(s\), use a finite Galois extension of \(\mathbb Q\) containing \(\xi\), the roots of \(G\) and those of \(P\).
Conjugating the involution gives \(J_{\sigma\xi}\), and \(J_\xi J_{\sigma\xi}\) multiplies by \(\sigma(\xi)/\xi\).
The generated subgroup has order \(s'\) dividing \(s\), since each quotient has \(s\)-th power one.
Its elements have \(s'\)-th power one, so \(\xi^{s'}\) lies in the fixed field \(\mathbb Q\).
Minimality gives \(s'=s\), including the rational case \(s=1\).

Rotation of \(\alpha^b\) and of \(J_\xi(\alpha^{-b})\) forces the two specified lists.
Equality within either list forces equal \(bs\)-th powers and then identical entries with identical indices.
An intersection would make \(\xi\) a quotient of units, forcing the rational unit \(\xi^s\) to be \(\pm1\), contrary to nontorsion.
The involution interchanges the lists by inversion of both the root of unity and the root of \(P\).
Their disjoint union therefore pairs without fixed points.
Raising the second list to the \(s\)-th power gives \(B\alpha^r/A\), with \(r=bs\).
Substituting \(z^b\) preserves simplicity at every nonzero value, so \(F_0\) has exactly the forced simple roots and divides \(F\) over \(\mathbb Q\) by polynomial division.

Galois invariance and integrality give integer coefficients for \(\widetilde L_r\).
The coprime absolute endpoint coefficients \(|A|^d,B^d\) make it primitive, and the monic \(L_r\) leaves the product primitive by Gauss's lemma.
Writing a rational quotient as a reduced scalar times a primitive integer polynomial shows that the denominator divides every coefficient of a primitive product and hence equals one.
This proves integer divisibility even for nonmonic \(F_0\).
Conversely the pairing gives the required product, and \(P\mid L_r\) gives admissibility.
Each second-list factor contributes \(\log\max\{|A|,B|\alpha|^r\}\) by the root formula, valid also for \(A<0\).
Summation bounds this cost below by \(d\log|A|\) and by \(d\log B+r\log\prod|\alpha|=d\log B\).
The larger bound is at least \(d\log2\).
In every finite exceptional case the exhibited divisor minimizes measure by additivity and nonnegativity on nonzero integer quotients.
Subtracting \(\mu\) gives the cofactor infimum and leaves the empty case infinite.

### Strict cutoff and comparison

Under \(d\ge2N\) and \(0<2\mu<\min(cN,d\log2)\), either condition on degree or direction count excludes the nonexceptional case at cost below \(2\mu\).
The additional \(d\log2\) excludes a nontorsion parameter, while the strict cutoff forces \(b=1\) or \(bl=1\) in the respective remaining cases.
Cyclotomic and monomial padding up to sign has cost \(\mu\).
Without either restriction a single line of the polynomial map \(P\) gives \(P\) at cost \(\mu\), and degree \(d\ge2N>2\) excludes both surviving target types.
The conditional comparison in C976 v2 has cost \(4\mu\) from four eighth-root rotations.
Its unshifted product \(XY\) shares no root with \(P\) by distinct eighth powers, so the comparison concerns small costs on two lines only.
The one-line example supplies the obstruction for admissible multiples here.

### Evidence and limits

I checked the selected decisions and the relevant prior findings below at the stated interfaces.
For C976 v7 and v2, C972 v7 and v8, C975 v2 and the comparison in C345 v953, the texts preceding assessment history with LF endings and a single final LF match the candidate digests in their respective reviews.
For C901 v163 I checked the strict record argument directly against the cited passages and the scope of R562 v1223.
I accept the recorded source evidence for the total measure, absolute height with division by degree, strict reciprocity threshold, centered circle formula, finite Galois fixed field and primitive products.
The circle formula applies after removing any initial monomial and allows boundary zeros.
I found no unresolved attribution or applicability issue in this scope.
I did not reopen the original publications, repeat all proofs behind the accepted inputs, compute the absolute constants or establish the existence of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v8 statement](../../claims/Yin_C_G0976_v8.md#statement) | All input hypotheses, target changes, representations, directions, three alternatives, (1)–(2), emptiness, attainment and cofactors. |
| [Finding](#finding) | [C976 v8 reduction](../../claims/Yin_C_G0976_v8.md#reduction) | Height and content, absolute constants, signed exponents, degree count, integral orbit product, power map and quadratic pairing in both directions. |
| [Finding](#finding) | [C976 v8 torsion](../../claims/Yin_C_G0976_v8.md#torsion) | Both involutions, odd and even orders, disjoint rotations, absence of fixed points and attainment of (1). |
| [Finding](#finding) | [C976 v8 rational power](../../claims/Yin_C_G0976_v8.md#rational) | Coefficient ratio, least exponent, Galois action, both lists, primitivity, divisibility, exact cost and bound in (2). |
| [Finding](#finding) | [C976 v8 records](../../claims/Yin_C_G0976_v8.md#records) | Both sufficient conditions, strict cutoff, padding, single fiber and scope of the two-line comparison. |
| [Finding](#finding) | [C976 v7 classification](../../claims/Yin_C_G0976_v7.md#statement) | Absolute constants, geometric Laurent coprimality, arbitrary algebraic directions and the full exceptional form in one variable. |
| [Finding](#finding) | [C976 v7 complement](../../claims/Yin_C_G0976_v7.md#relative) | Divisor one and all positive multiplicities outside the exceptional pencils. |
| [Finding](#finding) | [C901 v163 records](../../claims/Yin_C_G0901_v163.md#rows) | Conditional tail of monic irreducible reciprocal units with distinct powers at every positive exponent. |
| [Finding](#finding) | [C972 v7 heights](../../claims/Yin_C_G0972_v7.md#inputs) | Primitive integer factors, conjugate lists with multiplicity and (2) over the rationals. |
| [Finding](#finding) | [C975 v2 lines](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), actual degree, scalar invariance, constants and zeros at infinity. |
| [Finding](#finding) | [C972 v8 completion](../../claims/Yin_C_G0972_v8.md#cost) | Monic integral orbit product, distinct powers, root formula and monic division only. |
| [Finding](#finding) | [C976 v2 comparison](../../claims/Yin_C_G0976_v2.md#records) | Conditional two-line example at four times the measure, without divisibility by the original record. |
| [Finding](#finding) | [C345 v953 rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Four rotations, their separation from the original roots and their total cost in the comparison. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, natural logarithm, probability Haar measure and one-variable root formula. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, centered (1.2) with boundary zeros. |
| [Finding](#finding) | [Mil22 splitting field](../literature/Mil22/readme.md#finite-splitting-field) | Kea Books edition, Propositions 2.7, 2.24, 3.2 and Theorem 3.10 for the finite Galois extension and its fixed field over the rationals. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers for the divisor and the primitive part of the rational quotient. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, §1, absolute height, primitive minimal polynomial, degree divisor and zero. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 for monic irreducible minima of positive measure strictly below the multiplicative threshold. |
| [Finding](#finding) | [R2654](Yin_R_G2654_v1.md#finding) | Independent coverage of the absolute classification and the multiplicity bound in C976 v7. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Strict improvements, conjugacy classes modulo torsion and preservation of degree in C901 v163. |
| [Finding](#finding) | [R2641](Yin_R_G2641_v1.md#finding) | Primitive integer height sum in C972 v7. |
| [Finding](#finding) | [R2644](Yin_R_G2644_v1.md#finding) | Actual degrees and line heights in C975 v2. |
| [Finding](#finding) | [R2642](Yin_R_G2642_v1.md#finding) | Integral completion and measure calculation in C972 v8. |
| [Finding](#finding) | [R2649](Yin_R_G2649_v1.md#finding) | Conditional two-line comparison in C976 v2. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | Four rotations and cost in C345 v953. |
