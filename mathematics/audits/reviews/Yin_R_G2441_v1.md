---
author: Yin
---

# Independent review of the directional width bound and the cost of algebraic scalings

## Finding

At 2026-12-28T06:16 UTC I found no mathematical gap in the entire [C955 v1 argument](../../claims/Yin_C_G0955_v1.md#origin) for Sheng Yin.
The undecided file had SHA-256 `76ABA2E1094EA8F9C4D4028190463A22B5C0D36BBE5A0BAEA34DFC6E81462A6C`.
I was a separate Codex reviewer with no role in developing the proof.
I formed and reported my initial judgment from this text and the four cited Claim passages before consulting their assessments, earlier reviews or source records.
I received no development discussion or defense of the argument.
This finding covers (1)–(8), the example and the limits of the method.
The original one-variable question requires a gap independent of degree or a sequence of positive measures tending to zero.
Neither alternative follows here.

### Height and distinct translates

The single-polynomial height uses the local convention of C904 v279 (1) without invoking its theorem for coprime lists.
In an extension, each coefficient minimum is multiplied by the relative ramification index and the log norm by the relative residue degree.
Summing the products above one prime multiplies its term by the extension degree, as does extending each complex embedding.
This works for negative orders as well.
The product formula cancels scalar changes and the residue Laurent ring is a domain, giving additivity after dividing out local minima.
For a nonzero complex Laurent polynomial the positive part of the logarithm is bounded on the torus.
Iterating Jensen on the leading coefficients bounds the integral of the negative part, since the zero set of each nonzero leading coefficient is null by induction in one fewer variable.
The resulting vertex coefficient has local order at least the minimum at each prime, so the product formula gives nonnegativity.
Primitive integral coefficients give zero finite term.

The inclusion of the difference lattice can be nonsaturated.
Every nontrivial character on the new torus still pulls back to a nontrivial character, so the pushforward is Haar probability.
Distinct monomials remain distinct, which preserves nonunit factors under the inclusion.
After adjoining the roots of unity and the Laurent variable \(T\), the indicated change of variables carries each translated prime to a prime of positive \(T\)-width.
It misses the multiplicative set of nonzero base polynomials by width additivity, so localization preserves it and contraction recovers it.
Two equal localized primes would therefore give a scalar association of the original translates, because a shift preserving a finite nonempty support is zero.
The ratio of the two translating points would then annihilate all support differences and hence the whole lattice.
This proves distinctness for every prime, including \(2\).
Ties on either face leave distinct base monomials, and a nonprimitive direction causes no difficulty.
Clearing the minimal \(T\)-power leaves constant term nonzero, so the distinct factors stay irreducible in the polynomial ring over \(K(X)\).
Separability gives a nonzero discriminant.

### Two estimates for the discriminant

In the successive product basis, the matrix of multiplication modulo a degree \(j\) polynomial is triangular with diagonal entries given by evaluation of the multiplier at the roots, even for repeated roots.
The leading coefficient factor in the Sylvester determinant follows by eliminating the high monomials, as in C954 v1.
For the derivative resultant the first column has the leading coefficient as a common factor and homogeneity before division is \(2j-1\).
This proves integrality and degree \(2j-2\) of the discriminant expression, with value one at \(j=1\).
The root formula gives one squared resultant for each unordered pair of factors.

After local normalization, subtracting corresponding rows gives at least \(W\) factors of \(1-\zeta\) per resultant, hence at least \(2\binom q2 W\) factors in \(D\).
Restoring the common coefficient \(c\) multiplies the normalized product by \(c^q\) and its discriminant by \(c^{q(2N-2)}\).
The translated cyclotomic polynomial is Eisenstein at \(p\), so the normalized log norm of \(1-\zeta\) is \(\log p/(p-1)\) even in the enlarged field.
The minus sign in \(\nu\) turns this valuation lower bound into an upper bound on \(\nu(D)\), giving (4) from \(\mathcal H(D)\ge0\).

Squaring the Vandermonde row estimate gives \(j^j\) times the product of the root maxima to exponent \(2j-2\).
The leading coefficient has the same exponent, giving (5) by Jensen.
Zero roots can first be removed by a monomial and boundary roots contribute zero to the logarithmic root sum.
Repeated roots make the determinant zero.
At each embedding the leading coefficient of \(G\) and its discriminant vanish only on null sets of base points.
Logarithmic integrability for \(G\) and \(D\) justifies Fubini, and for fixed \(T\) every translated argument preserves Haar probability in \(X\).
The resulting bound on the mean of \(m(D^\sigma)\) is \(N\log N+(2N-2)q\langle m(H^\sigma)\rangle\).
Using (4) and dividing by \(N=qW\) gives exactly \(2(q-1/W)\) in (1).

### Rates, descent and example

For \(r\ge2\) and \(4p_0<p<8p_0\), the losses \(r\log p\) and \(\log W\) divided by \(p^{r-1}\log p\) are at most \(2/p\) and \(4^{1-r}\), respectively.
At least half of \(p^{r-1}\log p\) remains, so division by at most \(2p^r\) gives \(\mathcal H(H)\ge\log p/(4p)\ge\log p_0/(32p_0)\), also for \(W=1\).
For fixed \(r\), substituting \(y=(\log W/\log\log W)^{1/(r-1)}\) gives \(y^{r-1}\log y\sim\log W/(r-1)\).
Monotonicity and the prime interval above the ceiling of the real solution give the order in (6).
For varying rank, vanishing height forces \(p_0\) to escape every finite set.
For each fixed prime \(l\) one then has \(\log\log W>(r-1)\log l+\log\log l\) eventually, giving \(r=o(\log\log W)\) by taking the upper limit first and then letting \(l\) grow.
The least positive width exists by integrality and is allowed separately for each polynomial.

The normalized geometric factors form Galois orbits with equal multiplicity within an orbit.
One orbit product divides the rational polynomial over the rationals, forcing one orbit and multiplicity one by irreducibility.
Conjugation preserves support and height, and every extremal face product is nonzero.
Thus each factor has the full support dimension, width \(W_u(F)/s\) and height \(m(F)/s\).
The direction restricts integrally to its difference lattice, and multiplying \(F\) by a nonzero integer adds a nonnegative logarithm to \(m(F)\).

In the example, \((1,0),(2,1)\) already generate the lattice, while \((1,0),(3,j)\) force \(2D^2\ge j\) in every unimodular basis with maximum width \(D\).
The unit ends of the cubic exclude content and force a rational root to be a Laurent monomial.
Pairing its constant exponent with the three alternatives requires respectively \(j=1\), \(2a=1\), or \(j=3\).
No isolated exponent can cancel, so the cubic is absolutely irreducible for every integer \(j\ge4\).
The example separates widths without making a sharpness claim.

### One-variable scalings

In rank one the right side of (1) reduces to \(-\log W\).
For the separate statement take \(q\ge1\) distinct nonzero algebraic scalings and a monic integral \(P\) of degree \(W\ge1\) with unit constant term and squarefree product \(J\).
At a finite prime write \(v\) for the integer order.
The end coefficients give \(c_{\mathfrak p}(P_i)=W\min(0,v(b_i))\), so multiplication by \(y_i^W\) gives local minimum zero for primitive projective coordinates.
The determinant order is \(t=v(b_i-b_j)-\min(0,v(b_i))-\min(0,v(b_j))\ge0\).
For \(t>0\) a common unit coordinate exists by reduction and matching it by unit rescalings leaves the other coordinates congruent to order \(t\), including at infinity in the residue projective line.
Row subtraction for the homogeneous coefficients gives resultant valuation at least \(Wt\).
For \(t=0\) integrality suffices.
With primitive products still primitive, the squared cross terms give the ordered sum in (7).
Squarefreeness permits the product formula for every scalar discriminant, and (5) gives the upper bounds for \(J\) and the separate factors.

In the ordered distance sum the two denominator terms contribute \(2(q-1)\sum_i\nu(1+b_iT)\).
The squared Vandermonde on the scaling points supplies the archimedean part with cost \(q\log q\) and exponent \(2(q-1)\) per point.
Jensen at both ends and the exact local minimum give \(\mathcal H(P_i)\ge W h(b_i)\).
The logarithms combine as \(qW\log W+Wq\log q=N\log N\), and the height coefficients add to \(2W+2q-4\).
The saving against (7) is \(2(W-1)(q-1)\) per unit of height, zero also at either endpoint \(W=1\) or \(q=1\).
This proves (8) for the indicated finite terms only and leaves extra divisibility from mixed roots unrestricted.

### Sources and limits

I checked the cited conventions and arguments directly and then compared the corresponding passages and bindings of the earlier reviews listed below.
I used the recorded source inspections for the local weights, Jensen's centered formula with boundary zeros and Bertrand's postulate.
The latter applies at the integers \(4p_0\) and \(\lceil x\rceil\) for the real solution \(x>1\), with composite upper endpoints.
I inspected Mahler's [reprinted Theorem 1](../../literature/pdf/Mah64--reprint.pdf#page=6), original p. 261, together with the definition on p. 257 and the Vandermonde estimate on p. 258.
The theorem gives (5) for complex polynomials of degree at least two, and the local proof also handles degree one.
I found no unresolved source issue in the cited uses.
I did not re-audit the original proofs of the three results used through source units, the unrelated conclusions of the earlier Claims, historical development credits, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0955_v1.md#origin) | Contribution of the simultaneous congruences and scope of the one-variable limitation. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0955_v1.md#height) | All local weights, invariances, additivity, integrability and nonnegativity. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0955_v1.md#statement) | All primes, all positive integral widths on the difference lattice, ranks at least two and rational descent in (1)–(3). |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0955_v1.md#fibers) | Lattice change, tied faces, irreducibility, localization, distinct translates and separability. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0955_v1.md#finite) | Discriminant identity, local normalization, pair count, norm and (4). |
| [Finding](#finding) | [Infinite places](../../claims/Yin_C_G0955_v1.md#infinite) | Vandermonde bound (5), exceptional sets, Fubini, translation and (1). |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0955_v1.md#rates) | Prime choice, constants, (6), varying rank, least width and the geometric factors of (3). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0955_v1.md#example) | Both width assertions and absolute irreducibility for every integer index at least four. |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_G0955_v1.md#rank-one) | Hypotheses, all finite terms, (7)–(8) and the limitation on cross resultants. |
| [Finding](#finding) | [Scalings](../../claims/Yin_C_G0955_v1.md#scalings) | Local projective coordinates, ordered pairs, both height estimates and endpoints. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and original quantifiers for comparison only. |
| [Finding](#finding) | [Torus height](../../claims/Yin_C_G0904_v279.md#statement) | Convention in (1) only, without the list theorem. |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0904_v275.md#layers) | Embedding count and signed valuation normalization underlying (16). |
| [Finding](#finding) | [Iterated Jensen](../../claims/Yin_C_G0345_v156.md#grid) | Leading-coefficient induction and bounded positive part, including complex coefficients. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0954_v1.md#comparison) | Determinant factor and multiplication in the quotient over a field, including repeated roots. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, absolute norms and local weights. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, §1.2, centered formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [Mah64](../literature/Mah64/readme.md) | Theorem 1, original p. 261, 2019 reprint p. 636, and the normalization of multiplicative measure. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | Journal pp. 197–198, interval endpoints for the two prime choices. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | C904 v279 local normalization and signed orders only. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | C904 v279 coefficient minima and field extension only. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | C904 v275 local embedding multiplicities only. |
| [Finding](#finding) | [R562 v156](Yin_R_G0562_v156.md#monic-fiber-mahler-gap) | C345 v156 logarithmic integrability only. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | C954 v1 resultant determinant and successive product basis only. |
