---
author: Yin
---

# Independent review of opposite pairs with two distinct products

## Finding

At 2026-12-31T07:22 UTC I completed this review for Sheng Yin as a delegated Codex agent in a fresh isolated context.
I had no role in developing the proof.
I found no mathematical gap in the full statement and argument of [C1012 v3](../../claims/Yin_C_G1012_v3.md#statement) at working-file SHA-256 `DDF155CDA36E3C500770B4DEA890DA5F1789130F1B03C10B40E46C6C04D06F8F`.
The digest identifies the entire supplied file.
The assignment included the scope and the main agent's status report on earlier work.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, before consulting the input decisions, review findings and source records.
I used no development dialogue or author defense.

### Row products and collisions

At $x_i$ the two nodes of pair $j$ have exponents $d_{ij}$ and $-d_{ij}$, and at $y_i$ both signs reverse.
The partner of the tested node has determinant zero.
Thus inverting the original row at $y_i$ gives (1), and multiplying the two displayed rows implements division of the original rows.
For $x_i y_i=A$ the numerator and denominator of $h_{x_i}(t)h_{y_i}(t)$ become $z_t-s_i$ and $z_t+s_i$ after division by $t$.
The equation $z_t=s_i$ has precisely the two prescribed roots.
This excludes every node of $J$ from that fiber and makes all factors in (6) finite and positive.
Symmetry of $q$ gives the quotient of the two projected factors, which is one for every other pair of product $A$.

For distinct nodes the difference of projections is $(t-t')(1-A/(tt'))$.
Consequently a collision identifies exactly two incidences and occurs only across different pairs of $J$.
Following a product-$B$ edge and switching incidences at its end sends the starting node $t$ to $(A/B)t$.
Closing a cycle requires returning to the same incidence after the final switch, even for two parallel edges.
This would give $(A/B)^k=1$ for some positive $k$, impossible here.
Every component is a finite path with an edge, so an endpoint has a single signed nonzero determinant for each fixed $i$.
No cancellation at internal vertices can annihilate the whole vector of exponents.

### Divisibility and the excluded family

For each $i$ choose one maximizing $z$ before taking any valuations.
The triangle inequality in the valuation relation and division by $|c_z|>0$ give (7), with the same $z$ at every prime.
In (8) the difference and the denominator have respective numerators $2s(z-w)$ and $2s(z+w)$ over a common denominator.
Both are nonzero.
For two positive valuations the denominator in (8) is a unit.
Inverting both fractions preserves the quotient and gives the same positive lower bound for two negative valuations.
For valuations $a,-b$ with $a,b>0$ the quotient valuation is at most $-b-\min(0,a-b)=-\min(a,b)$, including possible extra denominator cancellation at $a=b$.
The zero case is immediate and no step excludes the prime two.
If a summand of (7) reaches $|\alpha_z|$, its truncation alone suffices, and otherwise the sum is unchanged.
The prime exponent of $L$ is the absolute valuation of its argument, which proves (2) simultaneously at all primes.

Each prime power $p^e$ in $P_z$ can contribute to at most one member of a coprime ordered pair, giving $1+2e$ choices.
Only $(1,1)$ is fixed by interchange.
Solving $|s-z|=(a/b)(s+z)$ gives $z(b+a)/(b-a)$ and its image $z(b-a)/(b+a)$ under $s\mapsto z^2/s$.
They lie on opposite sides of $z$, restoring the factor two after ordering.
Repeated sums across lists only decrease the count, and a sum and product fix the unordered pair.
This proves (3), including the empty product convention, and the proof is symmetric in the two classes.

Every base in (6) lies strictly between zero and one.
The nontrivial relation therefore has both signs, and the common positive product after separation is a rational strictly below one.
A denominator prime of that product must occur with negative valuation in at least one base on each side.
The two indices are distinct, and the reciprocal case of (8) gives a strictly positive valuation of $q(z,w)$.
This contradicts reduced numerator one for all such ratios.

In the proposed family $1<k<r$ gives four distinct nodes in the order $r<rk<r^2<r^2k$ and both products equal $r^3k$.
The shared projection $z_1$ comes from $r$ and $rk$.
The differences $z_0-z_1$, $z_2-z_1$ and $z_0-z_2$ factor as $(r-1)(rk-1)$, $(r-1)(r-k)$ and $(r^2-1)(k-1)$, respectively.
Dividing by the corresponding sums gives $3/(2n^2+1)$, $1/(2n^2-1)$ and $1/(n^2+1)$.
For every allowed $n$, including $2$, the first denominator is divisible by three.
The exclusion needs just one tested pair of product $A$, and $B/A=1+2/(n-1)$ is strictly decreasing.
Its scope fixes the displayed class $J$ for each ratio.

### Finiteness and both directions of the test

The lists are effective by integer factorization and rational square tests.
For each retained sum the quadratic has positive sum and product and a nonzero rational square discriminant, giving two distinct positive rational roots.
Avoiding $Z$ excludes shared nodes with $J$, and sharing a node between two new pairs would force the same partner and sum.
Ordering a new pair and negating its vector on interchange preserves the vector at each node.

Positive rational bases make prime valuations equivalent to (1) for integer vectors.
The basis change sending the two independent prescribed vectors to the coordinate vectors multiplies all determinants by one nonzero scalar.
This preserves (10) over the rationals, and common denominator clearing rescales all determinants by the square of the multiplier.
Only the existence test uses this normalization.

Within a prescribed pair the projected values differ.
Equality of the two absolute fractions defining $R_j(s)=1$ therefore requires opposite signed fractions, equivalent to $s^2=z_{x_j}z_{y_j}$.
The product equals $B+A^2/B+(A/B)((x_j+y_j)^2-2B)$, strictly increasing with the positive sum.
Two prescribed pairs with the same product and sum would repeat nodes, so the two ratios cannot both equal one, even with a shared projection.
The row coefficients in the order $(a_i,b_i)$ are $(v_p(R_2),-v_p(R_1))$.
Their matrix has rank one or two.
Rank two leaves only zero, and rank one leaves exactly one line, disallowed if axial.

Every solution thus occurs among the subsets of at least two sums with distinct surviving lines.
Factoring $\lambda_i\lambda_j$ from each determinant and dividing by the nonzero row scalar leaves (12), including both rows for each prescribed pair with its scalar fixed to one.
The primes from all the individual quotients suffice because every other coefficient vanishes.
On a nonempty rational affine solution space, the required coordinates can be simultaneously nonzero exactly when none vanishes identically.
Their product is a nonzero polynomial in free parameters, and successive specialization over the infinite field $\mathbb Q$ preserves a nonzero coefficient at each step.
For a point the product is already a nonzero constant.
This supplies reversible divisions and integral vectors after scaling, with no bound assumed on the exponents or on the number of new pairs.

The example has products $28,28,6,6$, eight distinct nodes and four distinct lines.
I obtain determinants $(1,1,2)$ for row three against pairs one, two and four.
The triples of quotients are $(4/5,5/13,13/33)$ at $6$ and $(13/5,5/4,33/13)$ at $1$.
The first two column products are $52/25$ and $25/52$, and the last is one.
The individual row values are $52/1089$ and $1089/52$.
Thus the combined test for this one pair loses information.

### Degree without the row equations

Spanning and distinct signed nodes give a nonzero order for each of $f,g$ somewhere.
For these two nonconstant generators over $\mathbb C$, the cross differences in C977 v1 have no factor in one variable alone by coprimality.
Interchanging variables preserves their gcd up to a scalar.
Its roots over $\mathbb C(t)$ parametrize precisely the embeddings fixing both generators, with no poles and no repeated roots by separability.
Making it monic gives the minimal polynomial of $t$ over the intermediate field.
The equal degrees in the two variables bound the rational degree of a nonconstant coefficient by the extension index.
The reduced quotient degree formula and the tower law force equality and give the claimed generator $H$.

Local orders multiply by the positive local degree, including at a pole by using reciprocal coordinates.
Every point over the image of a marked point therefore has a nonzero vector on the same ray.
Exactly $x_i,-y_i$ carry $u_i$ and exactly $y_i,-x_i$ carry $-u_i$, with no further points on either ray.
Infinity has both values one.
Each of the $2N$ disjoint sets of size two is consequently a union of full fibers.

Homogenizing to degree $e$ introduces no common zero, so a union of $l$ fibers in one such set contributes $le-2$ to the sum of local degrees minus one per point.
At finite regular points differentiation of $U/V$ gives order $m_t-1$ for $U'V-UV'$.
At finite poles differentiation of $V/U$ gives the same order since $U$ is a unit there.
The polynomial is nonzero in characteristic zero and its degree is at most $2e-2$ by leading term cancellation when both degrees equal $e$.
The marked points alone thus force $2N(e-2)\le 2e-2$, impossible for $N\ge4$ and $e\ge3$.

At degree two a split set consumes two zeros, so at most one set splits.
Each class has an index with both sets intact.
The antisymmetric cross difference divided by $T-S$ is a linear combination of $TS,T+S,1$, by expanding the three pairs of distinct powers among $1,T,T^2$.
Cross multiplication remains valid at poles, and in both substitutions for a chosen index the divisor $T-S$ equals $x_i+y_i>0$.
Subtracting the tests gives $2\beta(x_i-y_i)=0$, hence $\beta=0$.
Then $\gamma=\alpha A=\alpha B$ forces all coefficients to vanish, contradicting nonconstancy.
This leaves $e=1$ independently of (1).

### Measure and scope of the inputs

The $2N$ positive rational nodes with vectors $u_i,-u_i$ span the plane and give exactly $N$ unoriented lines.
The primitive equation of C1012 v1 has neither variable as a factor because both functions are nonzero and the equation is irreducible.
It agrees up to sign with the primitive polynomial in C1012 v2.
Below $\log 2$ the face inequality makes the absolute integer vertex coefficients one.
The primitive character along the minimizing edge at each node has a rational value that is a unit by the edge polynomial and its reversal.
Taking absolute values and restoring the gcd of the two vector entries gives the original node row.
The initial sign check therefore proves $m(F)\ge\log 2$ on failure of (1), including the excluded family.

Under (1) the full simultaneous hypothesis of C1012 v2 holds.
Its valuation argument places each nonzero valuation vector on a represented line, so a separating specialization off those lines excludes a prime divisor of a vertex coefficient by primitivity.
Lifting an edge root in monomial coordinates gives a marked parameter and a rational value of modulus one by the node row.
Thus vertex signs and edge roots of modulus one cover both possibilities for the highest $Y$-face of the two-dimensional polygon.
Removing its $Y$-monomial gives $m(\operatorname{lc}_Y F)=0$.

For rational nodes there is one component and one embedding in C1012 v1.
Off the finite exceptional set the characteristic polynomial of multiplication by $g$ counts each root of the equation in $Y$ with its multiplicity times $e$.
Excluding the leading coefficient zeros, the exceptional values of $f$ including its value at infinity, and the images of zeros and poles of $g$ permits the stated specialization.
Logarithmic integrability gives the finite integral after subtracting the leading term.
The involution $t\mapsto-\bar t$ fixes the phase and negates $\log|g(t)|$, giving the factor $1/(2e)=1/2$ for the absolute logarithm over the entire fiber.
The imaginary axis contributes zero termwise.
Consequently any sequence here with measure tending to zero must have the remaining integral tending to zero.

The width formula of C1012 v1 allows edge normals on just the $N$ lines, hence at most $2N$ edges.
The shorter boundary path between opposite extrema has at most $N$ edges.
The primitive integral equation is rationally irreducible and two-dimensional, so C954 v1 (15) gives $1/[32(3+N)]$.
The integers in (3) depend on the prescribed data, and the line test uses exactly two prescribed pairs.
The argument leaves existence with unboundedly many directions open and gives no absolute gap as the data vary.
This finding concerns the intermediate claim only.

### Review evidence and source completeness

I checked the selected decisions and the relevant independent coverage of C977 v1, C1012 v1 and C1012 v2.
For each file the bytes preceding the blank line before the assessment history match the pre-assessment SHA-256 recorded in R2657, R3052 and R3058 respectively.
I used these inputs only at the interfaces below, including the reviewed path inequality through C1012 v1.
I found adequate source evidence for these uses.
Mil22 identifies the intermediate field and degree results proved locally, and Hun74 supplies the primitive product lemma over polynomial coefficient rings over fields.
Den09 supplies the normalized natural logarithm integral and the integrability input for nonzero polynomials.
The explicit root sum is the local deduction from centered Jensen in Hay59 after removing any zero at the origin.
Interior corrections cancel the negative root logarithms, retaining the leading coefficient and exterior terms, with integrable boundary zeros contributing zero correction.
I relied on the cited inspection records at statement and applicability scope without a fresh audit of the original books, articles or entire earlier proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1012 v3 statement](../../claims/Yin_C_G1012_v3.md#statement) | I checked all hypotheses and quantifiers in (1) through (5), including the unknown vectors on the prescribed pairs. |
| [Finding](#finding) | [Scope of the pairing](../../claims/Yin_C_G1012_v3.md#origin) | I checked the preceding exclusions and the distinction between those cases and two repeated products. |
| [Finding](#finding) | [Row division](../../claims/Yin_C_G1012_v3.md#rows) | I checked inversion, projection, merged exponents and the exclusion of cycles including parallel edges. |
| [Finding](#finding) | [Divisor bound](../../claims/Yin_C_G1012_v3.md#divisors) | I checked the common maximizing index, all valuation signs, truncation and the count in (3). |
| [Finding](#finding) | [Infinite family](../../claims/Yin_C_G1012_v3.md#family) | I checked the denominator obstruction, the shared projection and the identities for every allowed integer. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G1012_v3.md#linear) | I checked the quadratic filter, change of basis, ranks, support of the valuations and reversibility of the affine test. |
| [Finding](#finding) | [Numerical example](../../claims/Yin_C_G1012_v3.md#example) | I checked the six quotients, three determinants and two individual failures. |
| [Finding](#finding) | [Covering degree](../../claims/Yin_C_G1012_v3.md#degree) | I checked the full fibers, finite ramification count and the two incompatible products at degree two. |
| [Finding](#finding) | [Primitive measure](../../claims/Yin_C_G1012_v3.md#measure) | I checked both cases of (1), the leading coefficient, the fiber multiplier and the direction bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1012_v3.md#limits) | I checked the remaining integral and the dependence on fixed data. |
| [Finding](#finding) | [C1012 v1 statements](../../claims/Yin_C_G1012_v1.md#statement) | I used (1) and (2) for arbitrary distinct positive rational nodes with spanning integer vectors. |
| [Finding](#finding) | [C1012 v1 equation](../../claims/Yin_C_G1012_v1.md#equation) | I checked the primitive rational equation and the single complex component. |
| [Finding](#finding) | [C1012 v1 units](../../claims/Yin_C_G1012_v1.md#faces) | I checked the edge unit argument below the strict threshold. |
| [Finding](#finding) | [C1012 v1 fiber integral](../../claims/Yin_C_G1012_v1.md#cost) | I checked generic multiplicities, integrability, the leading term and conjugation in the rational case. |
| [Finding](#finding) | [C1012 v1 polygon](../../claims/Yin_C_G1012_v1.md#polygon) | I checked the edge count and use of the shorter path. |
| [Finding](#finding) | [C1012 v1 decision](../../claims/Yin_C_G1012_v1.md#decision-geometric-nodes) | I verified adoption of the rational inputs used here. |
| [Finding](#finding) | [C1012 v2 statements](../../claims/Yin_C_G1012_v2.md#statement) | I checked equivalence of the simultaneous hypotheses and the scope of the proper face result. |
| [Finding](#finding) | [C1012 v2 pair division](../../claims/Yin_C_G1012_v2.md#pairs) | I checked the original row signs and the two earlier product restrictions. |
| [Finding](#finding) | [C1012 v2 limits](../../claims/Yin_C_G1012_v2.md#limits) | I checked the case left open by the earlier division. |
| [Finding](#finding) | [C1012 v2 equation](../../claims/Yin_C_G1012_v2.md#equation) | I checked dimension and agreement of the primitive equations up to sign. |
| [Finding](#finding) | [C1012 v2 residue discs](../../claims/Yin_C_G1012_v2.md#tree) | I checked how the simultaneous rows constrain the nonzero voltage components. |
| [Finding](#finding) | [C1012 v2 lifting](../../claims/Yin_C_G1012_v2.md#lift) | I checked the lifting of a finite edge root with second coordinate zero in the new chart. |
| [Finding](#finding) | [C1012 v2 valuations](../../claims/Yin_C_G1012_v2.md#values) | I checked the nearest node and the resulting restriction to represented lines. |
| [Finding](#finding) | [C1012 v2 vertices](../../claims/Yin_C_G1012_v2.md#vertices) | I checked the separating specialization for a nonunit coefficient. |
| [Finding](#finding) | [C1012 v2 edges](../../claims/Yin_C_G1012_v2.md#faces) | I checked the root signs, endpoint coefficients and zero measure for all proper faces. |
| [Finding](#finding) | [C1012 v2 decision](../../claims/Yin_C_G1012_v2.md#decision-rational-directions) | I verified adoption of the conditional face result and earlier pair restrictions. |
| [Finding](#finding) | [C977 v1 parameter](../../claims/Yin_C_G0977_v1.md#parameter) | I checked the two-generator argument over the complex numbers and the quotient degree formula. |
| [Finding](#finding) | [C977 v1 decision](../../claims/Yin_C_G0977_v1.md#decision-partitions) | I verified the selection of the parameter argument. |
| [Finding](#finding) | [C901 v78 face inequality](../../claims/Yin_C_G0901_v78.md#faces) | I checked the exposing coordinate and Jensen bound used for vertex coefficients in C1012 v1. |
| [Finding](#finding) | [C954 v1 path bound](../../claims/Yin_C_G0954_v1.md#width) | I checked the hypotheses and constant of (15) in dimension two. |
| [Finding](#finding) | [C954 v1 decision](../../claims/Yin_C_G0954_v1.md#decision-relative-width) | I verified selection of the projected edge and path argument. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I checked the independent coverage of (14) and (15) used through C1012 v1. |
| [Finding](#finding) | [R2657](Yin_R_G2657_v1.md#finding) | I verified independent coverage of the generator and degree formulas. |
| [Finding](#finding) | [R3052](Yin_R_G3052_v1.md#finding) | I verified independent coverage of the rational node necessity, integral and bound. |
| [Finding](#finding) | [R3058](Yin_R_G3058_v1.md#finding) | I verified independent coverage of the pair reduction and conditional vertex and edge conclusions. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | I checked the attribution to Kea Books 2022, Theorem 9.19 and Lemma 9.24, pp. 153–154. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the applicability of Lemma III.6.11, pp. 162–163, in the earlier degree and kernel arguments. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and logarithmic integrability in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the polynomial hypotheses and circle zeros in the TIFR electronic text, Part I, §1.2, pp. 3–4, (1.2). |
