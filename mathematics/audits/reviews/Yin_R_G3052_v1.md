---
author: Yin
---

# Independent review of the fiber integral and the restrictions on geometric nodes

## Finding

At 2026-12-31T05:49 UTC I completed an isolated independent review for Sheng Yin as a Codex agent with no role in developing the proof.
I found no mathematical gap in the full statement and argument of [C1012 v1](../../claims/Yin_C_G1012_v1.md#statement) at working-file SHA-256 `54743C8C9583AE1F33674E5A16F8436520CADEEC3D791433AE7AE9C53335F858`.
The hash identifies the entire supplied file before assessment.
I formed my initial findings from the candidate and the relevant mathematical inputs with assessment histories withheld.
I then checked the cited decisions, earlier findings, source evidence and the comparison passage following the history in C265 v1.
I received the assignment and its scope without proof-development dialogue or defenses.
This finding covers the intermediate claim only.

### The equation and its degree

Distinctness of the signed nodes persists under every embedding, including for negative powers of the nonzero base.
The orders at the positive nodes are the scalar products of the character exponent with the spanning vectors, so every nonzero character gives a nonconstant rational function.
The opposite orders at the paired points and value one at infinity give the degree by counting poles.
For a reduced nonconstant quotient \(U/V\), any factor of \(U(T)-ZV(T)\) independent of \(Z\) divides both coefficients.
Linearity in \(Z\) and Gauss's lemma thus give the claimed field degree even when the two degrees agree.

Primitivity over \(K[X]\) descends divisibility from \(K(X)[Y]\).
For any finite monomial support the cleared substitution equations are linear over the embedded field, so extending scalars preserves their solution space by base change.
This identifies the complex substitution kernel with the principal ideal of \(H^\sigma\), which is prime because the image is a domain.
Consequently \(e=\sum_i |a_i|/\deg_Y H\) for every embedding.
Fixing the first coefficient removes associates, so equality of two normalized equations is exactly agreement on the coefficient field \(E\).
Separability gives \(h\) extensions per embedding of \(E\), and transitivity on the images of \(\beta\) gives one orbit of \(s\) distinct factors.
Their product descends to \(\mathbb Q\), and a rational factor must select a union of orbits.
This proves rational irreducibility, including when several parametrizations yield the same component.
The first coefficient of the product is one, so clearing the least common denominator gives a primitive equation with scalar \(c\) and monic component leading coefficients in \(X\).

### The full fiber

A basis of \(\mathbb C(t)\) over \(\mathbb C(f^\sigma,g^\sigma)\) multiplied by the power basis of \(g^\sigma\) gives \(e\) companion blocks for the monic polynomial \(H^\tau/A_H^\tau\).
Over a splitting field of \(U-XV\) the same multiplication operator is diagonal by interpolation at the distinct roots.
The leading coefficient and discriminant are nonzero polynomials in \(X\) by the degree computation and separability.
Removing their zeros, the zeros of \(A\), the value at infinity and the finite images of the zeros and poles of \(g^\sigma\) for every embedding leaves only finitely many excluded phases.
On the retained fibers the denominators of the specialized multiplication matrices stay invertible.
Thus each root of \(H^\tau(x,Y)\) of multiplicity \(b\) occurs \(eb\) times among the values for each extension \(\sigma\), including coincidences of values at distinct points.

Logarithmic integrability of \(F\) and \(A\) permits slicing and subtraction of the leading term.
Removing roots at zero before applying centered Jensen gives the logarithm of the absolute leading coefficient plus the exterior root corrections, with zero correction at boundary roots.
Local continuity off the finite exclusions gives measurability and the integrated identity gives finiteness of the nonnegative sums.
The \(h\) repetitions give the divisor \(eh\) in the positive-part formula.
Complex conjugation of the embedding together with \(t\mapsto-\bar t\) fixes each phase and reverses the logarithm on the combined fiber.
Pairing the two positive parts gives the absolute value and the factor \(1/(2eh)\), also at fixed points where the logarithm vanishes.
The remaining term is \(\log c+\sum_\tau m(A_H^\tau)\ge0\).
For the two-node example direct substitution gives \(g=(3x-1)/(3-x)\), so the entire cost is \(\log 3\).

### Width and endpoint conditions

For primitive \(u\) the two exponent vectors in the coordinate change have determinant \(-1\), and their scalar products with \(u\) are zero and one.
The degree of the first character is \(\sum_i|\det(u,w_i)|\) by the paired orders.
The transformed equation has positive width in the second coordinate since the first character is transcendental.
Additivity of width excludes divisibility of a polynomial in the first coordinate alone by this equation.
Localization preserves irreducibility, and shifting the least exponent to zero removes any possible monomial factor in the second coordinate.
The resulting degree is the intermediate field degree, giving the factor \(1/e\) by the tower law and \(s/e\) after summing equal component widths.
Homogeneity and continuity suffice to pass to real directions.

Spanning gives positive width in every nonzero direction.
At an edge normal the maximum has a positive slope jump along the edge, and convexity of the negative minimum precludes cancellation.
Formula (7) permits these jumps on only \(N\) lines, hence at most \(2N\) oriented edge normals.
The full integral rationally irreducible equation has dimension two, so C954 v1 (15) applies with no projected variables discarded and a shorter path of at most \(N\) edges.
This yields \(1/[32(3+N)]\) even for a product of several complex components.

At a vertex the face inequality bounds the logarithm of the absolute integer coefficient by \(m(F)\).
Below \(\log 2\) both endpoints of every edge consequently have coefficients of absolute value one.
At \(r_i\) the terms of least order must cancel, exposing a proper edge since \(w_i\ne0\).
The primitive edge direction \((-b_i,a_i)/c_i\) cancels the entire \(i\)-th factor and gives integral exponents \(D_{ij}/c_i\) at the others, also when a coordinate is zero.
After division by the initial monomial all off-edge terms vanish there.
The edge polynomial and its reversal give monic equations up to sign for \(\xi_i\) and its inverse.
Thus \(\xi_i\) is a unit in \(K\), giving \(\pm1\) over \(\mathbb Q\) and exactly (2) after taking absolute values and raising to \(c_i\).
Prime valuations characterize these positive rational identities simultaneously for the same two columns.

### Rational and algebraic spacings

For \(m=2k\ge4\), coprimality excludes primes dividing either base integer from the homogeneous cyclotomic factor.
At residue order \(o\), only multiples of \(o\) enter divisor inversion.
For odd \(p\) the binomial linear term has strictly least valuation even for \(p=3\) and initial valuation one.
When \(l=m/o>1\), the constant cancels and the contribution from \(p^j\mid d\) in (9) is one exactly for \(l=p^j\).
At two, odd powers preserve the valuation and each squaring after the first adds one.
An odd divisor prime of \(m\) cancels the sum in pairs, and for powers of two starting at four the difference is one.
Thus the only possible old prime is the largest prime divisor of \(m\), to exponent one.

The paired factors are minimized at \((2,1)\), strictly for every other pair.
The product estimate \(9/32>1/4\) and \(P_m\le\varphi(m)+1\) suffice from \(\varphi(m)=6\) onward since the exponential lower bound doubles at each increment.
The even indices with smaller totient are \(4,6,8,10,12\), with values \(5,3,17,11,13\) at \((2,1)\).
The sole exception at \((2,1)\) and \(m=6\) is covered by the prime seven in \(7/9\), absent from both \(1/3\) and \(3/5\).
For \(k=1\) a nontrivial valuation follows from \(0<q_1<1\).
For the remaining indices a prime of order \(2k\) divides the denominator alone and neither sign for any smaller index.
Taking the largest active index proves independence, and the distinct positive gaps at the first node would force all vectors onto its line.
Negative starting exponents cancel in the ratios, and a common positive rational scaling is absorbed by rescaling the parameter.

For a real algebraic integer \(\beta>1\), Stewart's nonzero pair \((\beta,1)\) has coprime ideals and nontorsion ratio of degree \(d\le D\).
The theorem applies even to nonunits because the second ideal is the unit ideal.
The threshold is increasing in degree and the strict inequality \(2k>B_D\) supplies a prime ideal of exact residue order \(2k\) for \(\beta\).
Its residue characteristic is odd because the \(k\)-th power has order two.
Only \(1+\beta^k\) vanishes among the two signs at \(k\) and all smaller positive gaps.
Choosing the largest gap with nonzero determinant makes the valuation in (8) nonzero for either sign of its exponent, contradicting the unit condition.
Larger gaps with zero determinant contribute nothing.
There are at most \(\lfloor B_D/2\rfloor\) remaining distinct gaps off the first line, giving (4) by (1), with the case \(m(F)\ge\log 2\) immediate.

### Source scope and remaining limits

I found adequate source evidence for the stated uses.
I checked Milne's printed page 154, Stewart's scanned page 79 and Deninger's v1 page 12 directly and used the cited records at the scopes below.
I accepted the stated field, integrability, Jensen, primitive ideal and specialization inputs at their indicated interfaces.
The rational prime calculation is local, with Stewart's historical report serving as secondary attribution.
The comparison with C265 imports no algebraic-unit hypothesis into that calculation.
The recorded Stewart corrections retain the factor \(d\) in the error and place \((200 C d^4)^{5/4}\) below \(\exp(452)d^{67}\) with the source audit's \(C\).
The general theorem on page 79 supplies the application to nonunits directly.
I used the reviewed path inequality at its fixed scope and rechecked the face inequality by Jensen in an exposing lattice coordinate.
I did not re-audit the full earlier proofs, Stewart's analytic estimates or Lawton's original proof.

For each fixed equation the shortest relation on \((1,L)\) has sup norm \(L\) since all relations are multiples of \((-L,1)\).
The positive multiplicative limit permits taking logarithms even with torus zeros.
Choosing \(L>\deg_X F\) separates monomials, and a separate error below \(m(F)/2\) for each equation preserves positivity and convergence to zero in the proposed conditional sequence.
The argument leaves existence of such a sequence unresolved and gives no uniform estimate for individual specialized factors or unrestricted integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1012_v1.md#statement) | I checked (1)–(4) with the specified normalization, span, integer exponents and degree bound. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1012_v1.md#origin) | I checked the modulus-one observation and the distinction between one branch and the full equation. |
| [Finding](#finding) | [Equation](../../claims/Yin_C_G1012_v1.md#equation) | I checked the kernel, degree, conjugate orbit, scalar and leading coefficient in (5). |
| [Finding](#finding) | [Fiber cost](../../claims/Yin_C_G1012_v1.md#cost) | I checked specialization, multiplicities, integrability, conjugation, (6) and the example. |
| [Finding](#finding) | [Polygon](../../claims/Yin_C_G1012_v1.md#polygon) | I checked the degree and width identity (7), the count of edges and the path bound. |
| [Finding](#finding) | [Faces](../../claims/Yin_C_G1012_v1.md#faces) | I checked both endpoint coefficients, the primitive direction and the unit and rational consequences of (8). |
| [Finding](#finding) | [Primes](../../claims/Yin_C_G1012_v1.md#primes) | I checked (9), the odd and dyadic valuations, the totient estimate and every exceptional index. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G1012_v1.md#spacing) | I checked the independent rational ratios and the largest active gap over the number field. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1012_v1.md#limits) | I checked the simultaneous valuation equations and the conditional diagonal choice of specializations. |
| [Finding](#finding) | [C977 v1](../../claims/Yin_C_G0977_v1.md#parameter) | I checked the reduced quotient degree argument used for each character. |
| [Finding](#finding) | [R2657](Yin_R_G2657_v1.md#finding) | I verified independent coverage of the degree formula in C977 v1. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | I checked the identification of Lemma 9.24 in the Kea Books edition. |
| [Finding](#finding) | [Mil22 p. 154](../../literature/pdf/Mil22.pdf#page=164) | I checked 9.20–9.24 for content, divisibility over the coefficient ring and the rational function degree. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for the polynomial coefficient rings over fields. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the separability, fixed field and conjugacy statements on pp. 37, 42 and 44–46 used for the normalized product. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and logarithmic integrability of nonzero polynomials. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local conversion of centered Jensen to the leading coefficient formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification on pp. 3–4. |
| [Finding](#finding) | [C954 v1](../../claims/Yin_C_G0954_v1.md#width) | I checked (15) for the integral irreducible two-dimensional polygon with at most twice as many edges as node lines. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I verified independent coverage of the factor hypothesis and the path estimate (14)–(15). |
| [Finding](#finding) | [C901 v78](../../claims/Yin_C_G0901_v78.md#faces) | I used only the inequality for the measure of a face, applied to vertices. |
| [Finding](#finding) | [R562 v1136](Yin_R_G0562_v1136.md#finding) | I verified independent coverage of the exposing-coordinate argument for vertices. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization and integrality on pp. 3 and 6–7 used after homogenization. |
| [Finding](#finding) | [C265 v1](../../claims/Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | I compared the residue-order cancellation in divisor inversion only. |
| [Finding](#finding) | [R531](Yin_R_G0531_v1.md#current-primitive-escape-finding) | I verified the cited self-review scope for the comparison with C265 v1. |
| [Finding](#finding) | [Ste77 p. 79](../../literature/pdf/Ste77.pdf#page=1) | I checked the definition, Theorem 1 and the secondary historical attribution immediately following it. |
| [Finding](#finding) | [Ste77 U001](../literature/Ste77/Yin_U001.md#ste77-u001) | I checked the 1977 edition and the limits of the recorded inspection. |
| [Finding](#finding) | [Ste77 Theorem 1](../literature/Ste77/Yin_U001.md#ste77-theorem-one) | I checked the exact strict threshold, degree of the ratio and prime ideal conclusion. |
| [Finding](#finding) | [Ste77 Lemma 4](../literature/Ste77/Yin_U001.md#ste77-imprimitive-bound) | I checked the stated imprimitive bound on p. 86 as a comparison only. |
| [Finding](#finding) | [Ste77 corrections](../literature/Ste77/Yin_U001.md#ste77-height-predicate) | I checked the recorded error factor and the direction of the final comparison at their stated scope. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the full Lawton statement, the relation parameter and the proof limitation. |
| [Finding](#finding) | [Den09 v1 p. 12](../../literature/pdf/Den09.pdf#page=12) | I verified that Theorem 14 gives multiplicative convergence for each fixed Laurent polynomial including torus zeros. |
