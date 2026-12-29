---
author: Yin
---

# Independent review of the linear degree bound for nontorsion fibers

<a id="finding"></a>
## Finding on C147 v318

At 2026-12-29T06:52 UTC I found the full statement and argument of [C147 v318](../../claims/Yin_C_G0147_v318.md#statement) valid, including the test on either fiber and the separate bound (3) at its stated source scope.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I checked the unassessed text with SHA-256 `FA6D6BAD2D6DD8564BC5DB05346748D89DD7026571247560BB930A22C7CC8476`.
I formed and reported my initial findings from that text and the necessary mathematical passages in the cited Claims before consulting their assessments, earlier reviews or source records.
I received no earlier verdict on this proof and saw no draft, development discussion or author defense.

### One substitution for the whole list

The earlier bound in v312 uses the degree of the resulting pair to exclude a single additional factor.
Here the cost of excluding a factor comes from a width in a new variable.
The common shift to minimum exponent zero preserves coprimality after removal of Laurent units.
The simultaneous coefficient estimate and the box of v312 give \(H\ge0\), \(k\ge1\) and logarithmic lengths \(O(k^2+L)\) for both transformed entries and all the required forms.
The adapted integral basis is unimodular, and the same multiplier works for every row before any substitution is chosen.
Two independent coefficient columns bound the integral rows \(b\) for the resulting finite list, which includes the two coordinate rows.

Set \(B_0=2+k+L+1/\epsilon\).
In v308 the radius at precision \(B_0^{-s}\) has logarithm \(O(\log(2nRJ)+s\log B_0)\).
The second radius in v311 has logarithm \(O(\log(2nRJ/\epsilon))\) and includes the extra variable in the height comparison.
Since \(n\ll k\), \(\log(2R)\ll k\) and \(k\log B_0\ll Z\), using the larger radius gives (4) independently of the size of the list and of \(D\).
In the extended height maps every kernel vector has last coordinate zero.
Consequently (5) supplies all the relations needed for the rounded matrices, the integral products and the gcd correction in v311.
That comparison works for any vector with those relations, independently of its gap threshold.
The matrix \(ME^{-1}\) gives height \(H\le J\) on the original reduced pair.
Right multiplication by \(E^{-1}\) permutes the determinant-one matrices, so the comparison of unrestricted infima also transfers without assuming attainment.

The integral construction of v311 applies to any integer \(T\ge1\).
Changing one free coordinate by \(\Delta\) gives a homogeneous vector whose pivot coordinates are signed minors.
The row lengths bound its norm by \(\sqrt n R_*^n\).
The free coordinates of the constructed solution and \(w\) agree modulo \(\Delta\), so their difference is an integral combination of these vectors by uniqueness on the pivot coordinates.
The empty system gives the coordinate basis, and full rank gives \(w'=w\).
Since \(T\le 2JDZ^3/c\), the common support span is at most \(c^{-1}D\exp(O(sZ))\).
Neither division by a common factor nor an invertible constant change increases that degree.
Distinct support positions remain distinct, preserving independence and the coefficient lists even for combinations with cancellations.
The minimum of the two integer prime valuations gives the corresponding valuation of the gcd content.
Gauss's lemma after a monomial shift therefore gives equal contents of \(aY,aY'\), including for nonprimitive rows.

### Orders on both restrictions

All three maps have the same short kernel vectors since every short vector killed by \(w\) belongs to \(V\).
After removal of integer contents, the chosen representatives give primitive rows of diameter at most \(W\) with the same coefficients up to position and logarithmic length at most \(J\).
For a fixed \(b\), subtracting the minimum of the two coordinate orders gives the reduced order on each line.
The indicator that this difference is positive is a fixed weight on the classes of v308.
Thus each selected mass counts distinct factors once and is bounded by the measure of its row, at most \(J\).
The relative comparison includes the case of zero mass.

For \(\lambda(p)>\delta/D\) one has \(T\lambda(p)>J\).
At a gap \(v-u>T\) a nonzero partial value would give \(0\le J-(v-u)\lambda(p)\) by the product formula, including finite places for nonmonic \(p\).
Consecutive prefix differences therefore give vanishing on every block, with the single block case immediate.
On either line a consecutive difference within a block has original absolute value at most \(T\) by (5), and lies in \(V\) since its length is at most \(W\).
Every block has one common vector of new exponents.
Removing a monomial thus gives the same block in \(z\) in the lift and on the chosen line, so \(p(z)\) divides the lifted row.

Any irreducible \(p(z)\) of positive measure remains irreducible on adjoining the new variables by additivity of widths.
The two restrictions preserve this divisor and are nonzero on every factor of the row since the row stays nonzero.
They commute with the maps from the common quotient by (6).
Uniqueness in v308 then identifies the same parent on both lines, with the same entire order vector, including zeros.
This recovers arbitrary multiplicities from the single vanishing step and works in both directions even when the row gcd changes.

### Excluding all remaining factors

Assume (2) on either line.
The distinct selected factors in the lift that are univariate in \(z\) up to units contribute at least \(m_0-\delta\) to \(m_1\).
They include all selected factors above the cutoff on the chosen line, with unchanged measures.
The remaining mass is at most \((e^\eta-1)m_0+\delta\le2\eta J+\delta\).
Every other selected factor has positive width in some new coordinate \(y_j\), bounded by the width of its row and hence by \(W\|v_j\|_2\).
The one-coordinate estimate in v306 gives a cost at least \(c_3/(sZ)^3\) for each such factor regardless of the \(z\)-degree.
Since \(J,Z\ll B_0^2\) and \(B_0\ge5\), the quantity \(2\eta J(sZ)^3\ll s^3B_0^{8-s}\) is uniformly small for a sufficiently large absolute \(s\).
Choosing \(c\) afterwards as in v318 makes the remaining mass strictly smaller than the cost of even one such factor.
There is no new coordinate to consider in the full rank case.

For a selected factor on either line, all positive factors of its parent's image in the lift have the same selected order vector.
There are no integer prime factors in the primitive rows.
An irreducible of measure zero has support rank one by C955 v1 and is cyclotomic in a primitive monomial by the univariate height bound.
Upon restriction it becomes a cyclotomic polynomial evaluated at \(z^q\) up to a unit, with \(q\) possibly negative or zero.
The case \(q=0\) gives a nonzero constant because the whole row specializes nontrivially.
No such image supplies a nontorsion root.
Every selected factor on either line thus comes from a selected \(p(z)\) in the lift, and equality of the reduced orders gives equality of the normalized primitive parts.
The weak inequality in (2) includes equality at the cutoff and covers the empty set and \(L=0\).
The sum of degrees counts distinct points by separability, regardless of orders.

### Largest degree and prescribed denominator

Both unreduced integral forms have the box required by C944 v28 with radius \(\lceil R\rceil\) and coefficient length at most \(e^J\).
Each nonzero nontorsion root of a reduced form remains a root of its corresponding unreduced form.
Equation (2) there gives \(-\log m(p)\ll k^3+\log(2+L)\) when \(m(p)\le1\), independently of the new cutoff.
Increasing \(C_4\) therefore makes the cutoff \(\delta/D'\) strictly smaller than \(m(p)/D\) even at degree \(D\), also for \(m(p)>1\).
This empties the sum on whichever side has the required maximum degree.
The cost of \(D'/D\) is absorbed in (3) since \(\log(2+L)\le Z\).
The model for this variant may use a different vector from the one for (1).
For the prescribed irreducible denominator of degree \(d\), unit content gives \(m(P)=m(P_0)\), and its distinct degree sum is \(d\).
The coordinate row thus uses (1) directly, without C944 v28 or a bound on the cyclotomic factors.
The estimate retains its dependence on the original height and makes no assertion about the new torsion points.

### Sources and limits

I found the source evidence adequate for these uses.
I checked the selected decisions, independent findings and relevant bindings of [R2556](Yin_R_G2556_v1.md#finding), [R2552](Yin_R_G2552_v1.md#finding), [R2555](Yin_R_G2555_v1.md#finding), [R2549](Yin_R_G2549_v1.md#finding), [R2594](Yin_R_G2594_v1.md#finding), [R2441](Yin_R_G2441_v1.md#finding) and [R2532](Yin_R_G2532_v1.md#finding).
The mathematical texts of their seven respective Claims before the assessments, with a single final newline, match the recorded candidate digests.
I used those findings for unchanged inputs and checked their applicability here.
For (3) I used the recorded inspection of Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, Theorem 5.1 and Lemma 5.2.
The two Witt steps rely on the recorded mathematical transcription and reported external kernel checks.
The geometric inspection covers the cited applications and specified proofs, with limits on foundational proofs and bibliographic cross-checks recorded in the source unit.
I did not repeat the builds or kernel checks, reopen original publications, verify the upstream proofs in full or perform formal verification.
The strategy and Task references supply context only.
This finding concerns the intermediate Claim and does not assess development history, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v318.md#origin) | Earlier degree loss and comparison of the two specializations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v318.md#statement) | All parameters, simultaneous forms, both heights, contents, orders and both versions of the degree bound. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v318.md#presentation) | Common coefficients, radii, integer construction, (4)–(6), degree and reduction. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0147_v318.md#lift) | Three maps, selection, vanishing on either side, common parent and all orders. |
| [Finding](#finding) | [Widths](../../claims/Yin_C_G0147_v318.md#widths) | Distinct masses, (7), uniform constants and exclusion of all other nontorsion factors. |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_G0147_v318.md#maximum) | Individual degree test on either side, (3), source limits and the prescribed irreducible denominator. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0147_v312.md#statement) | Normalizations, old degree cost and restriction to the original side. |
| [Finding](#finding) | [Common presentation](../../claims/Yin_C_G0147_v312.md#presentation) | Box, common multiplier, unimodular basis and simultaneous logarithmic lengths. |
| [Finding](#finding) | [Earlier precision](../../claims/Yin_C_G0147_v312.md#precision) | Dependence on the degree when excluding a single additional factor. |
| [Finding](#finding) | [Generator count](../../claims/Yin_C_G0147_v310.md#rounding) | Improved box and support in (8) with the same integrality and coefficient conclusions. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity, real reduction and (5) for arbitrary integral combinations. |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity and (6) for the ordinary height. |
| [Finding](#finding) | [Simultaneity](../../claims/Yin_C_G0147_v293.md#recover) | Dependence on the measure of each combination. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Radius, arbitrary target ranks, order vectors, unique parents and nonnegative weights. |
| [Finding](#finding) | [Common lattice](../../claims/Yin_C_G0147_v308.md#greedy) | Same quotient for all three maps and preservation of coefficients. |
| [Finding](#finding) | [Relative comparison](../../claims/Yin_C_G0147_v308.md#relative) | Orders, survival and relative error in the common quotient. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0147_v311.md#statement) | List of forms and the height condition on either reduced pair. |
| [Finding](#finding) | [Matrix bound](../../claims/Yin_C_G0147_v311.md#matrices) | Norm bound for the rounding step. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0147_v311.md#comparison) | Free variable, rounded matrices, gcd correction and both height comparisons under the kernel condition alone. |
| [Finding](#finding) | [Integer vector](../../claims/Yin_C_G0147_v311.md#vector) | Arbitrary positive integer threshold, free coordinates modulo the determinant, size and rank endpoints. |
| [Finding](#finding) | [Gap step](../../claims/Yin_C_G0147_v311.md#gaps) | Product formula and single vanishing step at each strict cut. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v316.md#orders) | Identification of the common parent on restriction and extension to both monomial substitutions here. |
| [Finding](#finding) | [One width](../../claims/Yin_C_G0147_v306.md#lower) | Positivity in one variable and (6) in a single new coordinate. |
| [Finding](#finding) | [Height convention](../../claims/Yin_C_G0955_v1.md#height) | Integral nonnegativity and additivity on products. |
| [Finding](#finding) | [Higher rank](../../claims/Yin_C_G0955_v1.md#statement) | Strict positivity in support rank at least two by (2)–(3). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0955_v1.md#rates) | Directional estimate for rationally irreducible primitive polynomials. |
| [Finding](#finding) | [Individual estimate](../../claims/Yin_C_G0944_v28.md#statement) | Equation (2) with variable box, original coefficient bound and arbitrary nonzero nontorsion root. |
| [Finding](#finding) | [Coefficient length](../../claims/Yin_C_G0944_v28.md#conclusion) | Transfer to the given integral terms and absence of other degree conditions. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, multiplicativity of content over the integers. |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, local weights and cyclotomic products. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in degrees at least two including nonintegral numbers. |
| [Finding](#finding) | [Gap attribution](../literature/Len99a/readme.md#yins-inspected-author-copy) | Lenstra, author copy, printed pp. 269–270, Proposition 2.3. |
| [Finding](#finding) | [Arithmetic input](../literature/ND26/Yin_U001.md#conclusion) | Scope of acceptance of the asymmetric estimate using the two Witt steps. |
| [Finding](#finding) | [Formal evidence](../literature/Ser26/Yin_U001.md#verification) | Transcription, external checking and correspondence limits. |
| [Finding](#finding) | [Geometric input](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Recorded evidence for the geometric steps used in C944 v28. |
| [Finding](#finding) | [Geometric limits](../literature/ND26/Yin_U004.md#nd26-u004-other-inputs) | Scope of outstanding cross-references and material outside that inspection. |
