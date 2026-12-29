---
author: Yin
---

# Independent review of excess multiplicities with torus parameters

<a id="finding"></a>
## Finding on C147 v306

At 2026-12-29T01:50 UTC I concluded that the full argument of [C147 v306](../../claims/Yin_C_G0147_v306.md#statement) establishes (1)–(9) under the stated hypotheses.
The unassessed text had SHA-256 `9316E21C8E6C7A6E6789DE1BE3A693E2627FAA1DA14FE637892CC23935929150`.
I reviewed the text for Sheng Yin as an isolated Codex agent with no role in developing the proof.
I formed and reported my initial judgment from this text and the relevant mathematical passages in the cited Claims before consulting their assessments, earlier findings, source records or the question in S48.
I received no development discussion or defense of the argument.

### What survives division by the common factor

The projection holds for any finite tuple of parameters, including the empty tuple, every integer \(a\), every integer \(b\ge1\) and any subcollection with \(k_P>b\).
It requires \(M\ge1\), \(\gcd(g,a)=1\), \(g>0\) and \(f^*\ne0\).
A contributing exponent at least \(b\) alone supplies \(b\) copies after truncation, and in its absence the truncated count is \(k_P\).
If all \(u_P\) vanish, both inequalities in (1) follow directly.
For \(b=1\) the count takes one copy of each original factor before substitution, so a repeated parent alone contributes no excess at a simple image root.

The monomial shifts exclude coordinate factors.
Gauss's lemma over Laurent and polynomial coefficient domains preserves distinct primitive factors on passage to the fraction field and gives the stated test at each nonzero root of \(P\).
A repeated or shared geometric component would contradict a Bézout identity in a variable on which that component depends, by separability or relative primality over the other variable's function field.
Thus each component above \(Q\) has multiplicity \(e_Q\), proving the equivalence used in (2) over the generic field.
With that restriction the truncated count before subtraction is \(k_P\), and (2) relaxes the first bound of (1) by the factor \(2M\) inside the logarithm.

If \(Q\mid\Delta Q\), even when \(\Delta Q=0\), the common weight and \(f^*\ne0\) imply that \(Q^*\) has zero \(t\)-width.
Otherwise the only terms losing \(j\le e_Q\) copies of \(Q\) differentiate \(j\) distinct copies once each.
The resulting falling factorial is nonzero and the distinct powers of \(U\) retain the lowest order, also when \(b>e_Q\) by using \(j=e_Q\).
Coprimality with \(\Delta Q\) survives scalar extension by the same two function field tests.
This calculation determines the full gcd including the content and the vertical factors.
Subtracting \(\sum_Q\min(e_Q,b)h_{Q,P}\) from \(k_P\) gives the order of \(B^*\) in (3).
In the example \(G=(X-2Z_1)(2X(Y-2Z_1)+Y(X-2Z_1))\), leaving one common vertical factor and \(u_P=1\).

### The minor and the norm

Over \(F(X)\) the relation multiplier has degree below \(h\) because \(f_0\) has degree \(M-h\) in \(Y\).
Hence \(C\) has full row rank \(q=2M-h\).
Multiplication by \(B\) is injective and its image on the target of \(C\) lies in the saturation of the original image, even when \(B\) has a factor of positive degree in \(X\) alone.
The weighted derivatives lose at most \(b\) orders at each nonzero root, so division by \(B^*\) leaves at least \(u_P\) for both entries.

On each fiber only the roots with \(u_P>0\) occur.
Reduction by \(t^g-x\) leaves one evaluation per such root since \(x\ne0\) and the characteristic is zero.
Their \(a\)-th powers are distinct, including for negative \(a\) and for \(a=0\) when \(g=1\).
If both reduced polynomials vanished identically, \(X-x\) would divide both quotients.
The nonzero one bounds the fiber size by \(M-h\), so interpolation suffices and \(h=M\) precludes a nonempty fiber.
Every nonzero remaining quotient would have a nonzero reduction at an eigenvalue since the characteristic polynomial of \(X\) on \(\mathcal A\) splits over \(F\).
This gives surjectivity with all powers retained.
Euclidean diagonalization identifies the monic product of the diagonal entries with the characteristic polynomial on the cokernel.
It divides all maximal minors, and the triangular action of \(t^g\) on each local summand adds the exponents at coincident powered roots in (4).
The intermediate dimension \(q\) makes each original minor of this size a product, transferring the divisibility.

Each root contributes \((-1)^{g+1}(X-\beta^g)\) to the norm apart from the leading scalar.
Multiplication modulo \(t^g-X\) gives an integral determinant with nonzero constant term and \(X\)-degree \(d_P\).
Modulo each prime element of \(R\), distinct exponent classes embed the quotient over \(\kappa(X)\) in \(\kappa(t)\).
Primitivity of \(P\) then gives a nonzero determinant even when the residue characteristic divides \(g\).
Consequently coefficientwise division in \(U\) followed by Gauss's lemma retains the whole norm, including \(p_d^g\).
Haar invariance and logarithmic integrability give (5).
The product of column sums bounds the determinant length since it counts every permutation term and possibly further nonnegative terms.
Each derivative multiplier lies in \([0,D]\) at one application.
The fixed sum of row indices minus column shifts makes the total \(Y\)-weight constant in each minor, so \(g\operatorname{wd}_X A\le qD\).
These estimates and \(q\le2M\) give both bounds of (1) directly from the original entries.

### From one width to every row

In rank one the primitive direction has nonzero \(t\)-coordinate, so the irreducible univariate polynomial has degree at most \(d_P\) and the same measure.
The constant term after shifting is nonzero, and a torsion root would force zero measure by irreducibility and primitivity.
Degree one gives at least \(\log 2\).
In higher degrees Voutier's Corollary 2 gives the bound on total logarithmic measure even for a nonmonic polynomial, and \(\log(3D)\le2x\).

In higher rank a positive-width irreducible integral factor is primitive over the integers and irreducible over the rationals.
In C955 v1 its conjugate components have equal supports up to translation and equal heights, so \(W=d_P/s\) is a positive integer and the applicable height is \(m(P)/s\).
The prime above \(\lceil2x\rceil\) supplied by Bertrand is at most \(6x\) and satisfies \(p^{r-1}\log p>\log D\).
Thus the least eligible prime is at most \(6x\), giving (6) since \(300\log 2>192\) and \(x>1\).
No bound on any parameter degree enters.

For every single row, product of two distinct rows and divisor thereof, \(Y\)-width below \(g\) rules out equal weights on distinct exponent pairs.
This preserves the coefficient minima for every irreducible of \(R\), including integer primes, and covers \(D=0\).
At positive \(t\)-width the tests of zero \(Y\)-width use separable disjoint root sets pulled back under the power map on nonzero roots.
Otherwise a failure of (9) gives \(u_P\ge1\) with \(b=1\).
The row whose specialization contains \(P\) gives \(d_P\le D\), even when the test uses two rows.
By (1) the cost is at most \(4M(2H+\log(1+2D))\le8M(1+H)x\), forcing \(g\le2400M(1+H)x^4\) by (6).
This contradicts (7).
One row fixes the unique parent and its simple image, and each pair with that row forces the same parent wherever \(P\) occurs.
The resulting vector includes the zero entries and uses no bound on list size.
A parent of rank at least two has positive measure by C955 v1.
At rank one noncollision preserves a nonconstant character and hence the measure, while an irreducible integer has positive measure directly.

### Evidence and limits

I checked the cited mathematical passages and the relevant prior review bindings.
For each of the five Claims cited in v306, I retained the text before its assessment history with one final newline and verified its SHA-256 against the corresponding independent review.
I used C955 v1 for integrability, the vertex bound and the directional estimate, including its rational descent.
The earlier projection, determinant and two-row arguments identify the steps adapted here, which I checked with the new parameters and divisibility requirements.
I found no unresolved source issue in these uses.
I relied on the recorded source inspections and did not re-audit the original external proofs or unrelated parts of the earlier Claims.
I did not verify development credits or review Task completion.
The argument gives neither a conclusion on every complex specialization of \(Z\) nor existence of a positive-measure image factor for every parent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v306.md#origin) | Multiplicities before and after substitution and comparison with the earlier projection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v306.md#statement) | All stated parameters, arbitrary selections, both bounds of (1), the restriction in (2) and the count for one derivative. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0147_v306.md#geometric) | Primitive factors, geometric multiplicities, derivatives, full gcd, (3) and the vertical example. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0147_v306.md#minor) | Rank, quotient, exceptional fibers, interpolation and the powers retained in (4). |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0147_v306.md#norm) | Sign, primitive descent, (5), column lengths and directional width. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v306.md#lower) | Both rank cases, degrees, prime choice and constant in (6). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v306.md#orders) | Every finite nonempty list, all zero-width cases, (7)–(9), parent positivity and limits of existence. |
| [Finding](#finding) | [Earlier projection](../../claims/Yin_C_G0963_v5.md#projection) | Comparison of multiplicity assumptions, shifted operator and earlier estimate (2). |
| [Finding](#finding) | [Earlier minor](../../claims/Yin_C_G0963_v5.md#minor) | Saturation, interpolation and characteristic polynomials for a singular matrix. |
| [Finding](#finding) | [Integral measure](../../claims/Yin_C_G0955_v1.md#height) | Iterated Jensen, integrability, products and vertex lower bound. |
| [Finding](#finding) | [Directional estimate](../../claims/Yin_C_G0955_v1.md#statement) | Equations (2) and (3) for primitive rationally irreducible inputs of rank at least two. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0955_v1.md#rates) | Prime threshold and equal widths and heights of geometric factors. |
| [Finding](#finding) | [Quotient determinant](../../claims/Yin_C_G0954_v1.md#comparison) | Multiplication determinant for the monic modulus used here. |
| [Finding](#finding) | [Strip](../../claims/Yin_C_G0147_v301.md#strip) | Fixed sum of second indices in determinant terms. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0147_v303.md#contact) | Passage from a single row and its pairwise products to all orders. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, applied to primitive products and descent over unique factorization domains. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version arXiv:1211.3110v1, pp. 1 and 4, normalization and Corollary 2 in degrees at least two. |
| [Finding](#finding) | [Bertrand](../literature/Erd32/Yin_U001.md#erd32-u001) | Erdős, journal pp. 197–198, interval at the integer ceiling of twice the logarithm. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros for the measure convention. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v156.md#grid) | Leading coefficient induction underlying C955 v1. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Prior coverage of the height, directional bound and rational descent in C955 v1. |
| [Finding](#finding) | [R2540](Yin_R_G2540_v1.md#finding) | Corrected C963 v5 text and the two projection passages. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | Final C954 v1 text and multiplication modulo a polynomial. |
| [Finding](#finding) | [R2542](Yin_R_G2542_v1.md#finding) | C147 v301 determinant width calculation. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | C147 v303 pairwise test for a common parent. |
| [Finding](#finding) | [Substitution question](../../strategies/Yin_S_G0048.md#transfer) | Identification of the question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited decision only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison with the unrestricted question. |
