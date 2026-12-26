---
author: Yin
---

# Independent review of rectangular descent and the divisor on a square

## Finding

At 2026-12-26T17:12 UTC I found the full argument of [C345 v972](../../claims/Yin_C_G0345_v972.md#statement) valid under its stated hypotheses.
For all sufficiently late terms, the short product works on every nonsquare grid and in the specified elementary cases on a square.
In the remaining case the exact minimum for a single grid is \(qbg\rho\).
With several grids the walk calculation gives the exact lattice divisor \(d\), and (4) gives two bounds for the minimum.
I found no unresolved mathematical dependency in these conclusions or in the length, arithmetic and formal assertions.

Sheng Yin is the human record author.
I worked in a separate context as an independent Codex reviewer with no role in developing or repairing the proof.
I checked the entire 44,416-byte working candidate of 26 December 2026, SHA-256 `4E5DC2BD0ABAF5A44E3E979A215D25186334F0FA04B84E7B21A39BA9520112F3`, before any assessment append.
I received the fixed input, scope and questions to test without development dialogue or a defense.
I formed my first findings from the candidate and the mathematical passages of its inputs before consulting the selected decisions, prior findings and source inspection reports.
This is a review of the intermediate proof at that digest.
It gives no Task verdict on a degree-independent positive gap or arbitrarily small positive total measures for integer polynomials.

### Rectangles and the passage to actual numbers

The distinct conjugates of \(y^n\) are the distinct \(n\)-th powers of the conjugates of \(y\).
Thus power stability excludes exactly the collisions modulo torsion.
Each label has at most two roots, possibly with nontrivial torsion product.
Independence of different labels here is pairwise, since equal nonzero powers up to torsion force equal absolute exponents by the common positive height.
Transitivity on roots gives transitivity on cells and grids and \(D=quab\), counting actual roots.
The absolute height on a common number field includes finite places.
Inversion preserves height by reversal of the primitive polynomial, and multiplication by torsion leaves it unchanged.
Clearing common denominators gives homogeneity and subadditivity on \(V\).
A nonzero class has positive height.

For a minimal lift onto \(A_T\), the kernel on a fixed cell fiber has normal image in \(A_T\).
Trivial image would force a quotient of order \(s!/2>Q!\) from a subgroup of \(S_q\).
Full image forces the kernel to be the entire lift by minimality.
Each chosen difference is nonzero because its terms map to different cells.
The average over its lift kills it and fixes every other difference, independently of commutation between lifts or their actions on other grids.
Hence \(r\ge\lfloor b/s\rfloor\) with \(s\) depending only on \(Q\).
In particular \(rh\to0\) implies (1), and \(rh=(r/\sqrt D)(m(y)/\sqrt D)\).
On a square \(m(y)/\sqrt D=\sqrt{qu}\,bh\).

An ordered tuple has joint degree equal to its orbit size by extension of embeddings.
There are at most \(uabq^3\) choices for three entries over one cell and \(uab(a+b-2)q^4\) for four over two fixed incident cells, allowing exchange.
Once \(bh\le1\), the respective products \(Jh^t\) are at most \(UQ^3/b\) and \(2UQ^4/b\).
Even after multiplication by the logarithmic factors of powers \(144,400\) in (5), both tend to zero.
Independence in \(V\) would give multiplicative independence, so two labels give exactly a plane and adjacent planes have sum of dimension at most three.

The row or column lattice image surjects onto the corresponding cell action since fixing classes fixes cells.
A prime-order element \(I+3^kT\) in the congruence kernel with \(T\not\equiv0\bmod3\) fails the order test modulo \(3^{k+1}\), or \(3^{k+2}\) for order three, by expansion.
Thus rank at most three would give order at most \(3^9<9!/2\), even on the shorter side when \(a=9\).
Double transitivity excludes a repeated plane within either family.
Two planes span a three-space, and a plane outside it must intersect that space in their common line to meet both.
Any plane missing that line lies in the three-space by its two distinct intersections and misses the outside plane.
This proves the intrinsic common line assertion.
Equality across axes propagates to all cells of a grid, and otherwise a repeated line on one axis would repeat planes on the other.

In the coincident case transitivity on the fiber gives two independent classes related by an isometry of the cell plane preserving the common line.
The signs on the two orthogonal summands must differ and neither component vanishes, so one signed sum isolates the line.
For distinct lines the primitive generators in the full lattice are transported up to sign.
A root with a zero coefficient already gives a nonzero class on one line.
With both coefficients nonzero, distinct labels of equal ordered magnitudes have opposite relative signs, so changing a whole sign can cancel one component and double the other.
Without an exchange, transitivity within the cell forces equal ordered magnitudes.
Equal magnitudes also work with an exchange.

The stable derived subgroup of a preimage maps onto any specified perfect image.
A perfect subgroup preserving a rational line acts trivially there and on \(\mu(L)\), whose automorphism group is abelian.
Once it fixes \([x]\), the ratios \(p(x)/x\) form a homomorphism to \(\mu(L)\) and hence are all one.
For a product on a row line let \(\sigma\) stabilize the grid, both axes in order and the row.
Choose \(p\) in the perfect column lift sending the auxiliary column \(j\) to \(\sigma^{-1}j\).
Then \(\sigma p\) restores the cell and \(\sigma p(x)=\sigma(x)\).
There are at most \(q^2\) images with that cell fixed, and the initial stabilizer has index at most \(2ua\), or \(2ub\) with axes reversed.
This gives \(\deg x\le2ubq^2\), and the two factors give \(h(x)\le2h\).
Hence \(0<m(x)\le4ubq^2h\to0\).
Products with negative powers also preserve units.

### Signs, matchings and the first divisor

The remaining possibility requires exchange, unequal nonzero magnitudes and exactly one label for each order in every cell.
Root transitivity fixes the common rational scale \(\lambda\) relative to primitive generators of \(\Gamma\).
Exchange and transitivity give one height \(\rho\) on both axes throughout.
For the first type the sign transformation multiplies \(s_{ij}\) by a row and a column sign.
Rectangle products are constant by the two independent doubly transitive actions, and the product on two rows and three column pairs is one.
Thus that constant is one and \(s_{ij}=s_{i1}s_{11}s_{1j}\), permitting the normalization.
Every preserving element then has one common sign, so the second relative sign \(\delta\) is constant.
An exchange must send \(v\) to the other type, forcing \(\alpha_i\beta_j=\delta\) for all \(i,j\).
It sends \(w\) back to the first type and squares to sign \(\delta\) on both axes.
This description transports across grids even if the axes are reversed.

The signed image \(S\) is abelian, so \(H\) contains a perfect lift of \(A_b\times A_b\).
Consequently every signed action can be corrected to fix a chosen cell.
Inside its stabilizer an exchange changes type and \(-I\) changes the class, whereas the kernel fixes the actual roots by power stability.
Transitivity gives \(q=|S|\).
For \(\delta=1\) the possible signed subgroups containing an exchange are \(\langle J\rangle\), \(\langle-J\rangle\) and the Klein four-group.
For \(\delta=-1\) an exchange generates a cyclic group of order four.
Reciprocity forces \(-I\) and hence \(q=4\) for either sign.
The choices of \(Y,Z\) are equivariant under \(H\), including when a prescribed sign requires an inverse.

Both matching classes are \(H\)-invariant.
The perfect lift fixes each product itself and the kernel on the grid indices fixes every factor.
Together they have index at most four in \(H\), so the degree is at most \(4qu\) and height at most \(bh\).
The primitive coefficient bound gives a finite set at bounded degree and bounded height, uniformly over the matchings.
Both products are therefore eventually torsion.
The determinant \(\delta A^2-C^2=\delta K\ne0\) gives \(E=F=0\).
Subadditivity and averaging \(v_{ij}\) in \(j\) give the two bounds in (7).
Averaging a relation with row \(i\) fixed kills the column list and leaves \(b(p_i-\bar p)e_i/(b-1)\).
Doing this on each axis proves that only the two list sums vanish.

For \(t e_i\in\Gamma_B\) the row coefficients differ from the single entry \(t\) by a constant and all column coefficients are constant.
Comparison with an index other than \(i\) makes both constants and \(t\) integral.
The totals have \(P\equiv t,\ R\equiv0\bmod b\), and \(CP-AR\) is a multiple of \(K\).
Since \(C\) is prime to \(K\), this forces \(g\mid t\).
The two row sums give \(b e_i\) by coprimality, and \(A v_{ij}-\delta C w_{ij}=K e_i\) gives the other generator for Bézout.
This proves (8) on rows and, by exchange, on columns.

In (9) the column lift fixes \(B_i(j)\) as an actual number and takes it to every \(B_i(k)\).
The whole \(H_i\) therefore fixes the displayed product \(x_i\), and a signed action stabilizing \(g e_i\) must belong to \(H_i\) within \(G_B\).
The actual and class stabilizers there coincide, of index \(qb\).
Passing to \(G\) gives the bounds \(qb,qub\) and for \(u=1\) proves power stability.
The height \(g\rho\) is independent of the sizes of the Bézout coefficients.
For reciprocal \(y\) the negative common sign fixing the chosen cell takes the factors to actual inverses at the permuted cells, giving \(x_i^{-1}\).

### Simultaneous action and the full lattice

The kernel \(N\) on the \(2u\) axes has index at most \(2^u u!\).
For each grid the joint image of \(N\) on its two index sets is normal in the image of the axis-preserving grid stabilizer, with index at most this same bound.
Each alternating factor intersects it normally, and a trivial intersection would inject \(A_b\) into the bounded quotient.
Thus for large \(b\) both factors lie in that image.
Commutators kill the common signs and all parities, and their joint image on each grid contains the derived group of \(A_b\times A_b\), the entire product.
An element of \(P=N'\) fixing all indices fixes every root by power stability and hence fixes \(L\).

For the resulting subdirect product, the kernel of dropping the last coordinate is full or trivial in that simple factor.
In the trivial case exactly one previous diagonal factor maps onto the last, since their images commute and are normal there.
The automorphism argument of v270 applies at \(b\ge9\).
Single three-cycles have largest centralizer among order-three elements, and the common disjoint triple counts \(\binom{b-6+i}{3}\) separate intersection sizes \(i=0,1,2\).
The largest families of triples pairwise meeting in two letters recover pairs, and the largest intersecting families of pairs recover letters.
The action on triples is faithful, so relabeling aligns the copies.
Joint surjectivity forbids identifying the two axes of one grid.
This argument permits diagonal links across different grids.

The kernel from \(N\) to \(I_0\) has at most \(2^u\) elements by the signs and injectivity on root classes.
On aligned coordinates, normalizing the diagonal forces the two permutations to differ by an element centralizing \(A_b\).
The centralizer is trivial since a point stabilizer fixes only that point.
The kernel of the remaining parity map is exactly \(I_0'\), the product of the aligned alternating groups.
Hence \([G:P]\le(2^u u!)2^u2^{2u}=16^u u!\).

For two linked positions each pair of incident cells has at most \(b^3\) simultaneous images under \(P\), counting the common index once.
The joint degree of four entries is at most \(16^u u! b^3q^4\), so (5) again excludes rank four.
The two families together satisfy the common line argument even after duplicates are removed.
Common scale gives equal vectors up to sign, and pure transitivity makes that sign constant along each comparison.
The resulting lists are acted on independently by the diagonal factors of \(P\).
The fixed-index average now kills every other list, proving that only the individual list sums vanish and \(r=|\mathcal V|(b-1)\).

In (11) a whole sign can absorb the row choice, leaving a separate \(\epsilon_e\) on each edge.
The integral kernel before quotienting by \(\Gamma\) consists exactly of constant integer lists, by the rational calculation.
Subtracting edge generators with one position fixed gives the two coprime multiples of each difference at the other end.
Thus every difference vanishes in \(\Lambda/\Gamma\), and every vertex occurs.
Conversely the abstract symbols of (12) respect all list sums and annihilate every edge generator.
This gives the inverse map and excludes any missing relations in the presentation.

Eliminating at either endpoint gives annihilator \(K\), hence \(g\) with the list sum.
When \(g=1\) every order is one.
Otherwise \(A,C\) are units modulo \(g\), and the second edge equation follows from the first since \(A^2=\delta C^2\bmod g\).
Reversing the multiplier \(\chi_e\) gives \(\chi_e^{-1}=\delta\chi_e\).
Tree substitution gives one generator per component with precisely the remaining edge relations, each a unit multiple of its closed walk relation.
The resulting order is the gcd in (14) also for composite \(g\).
For instance two parallel edges with the same orientation and opposite signs force the additional relation \(2t=0\), whereas a lone edge leaves order \(g\).
As a check on the presentation alone, take \(A=5,C=1,\delta=1,g=24\) on a directed triangle with all \(\epsilon_e=1\).
The multiplier is \((-5)^3\equiv-5\bmod24\), leaving order \(\gcd(24,6)=6\), consistent with the odd walk restriction.
Transitivity of \(G\) on the scaled lines gives equal orders even in disconnected components.
A rational multiple of \(E_{\nu i}\) in \(\Lambda\) has integral multiplier by comparing two entries of its list.
Thus the order really is the least positive coefficient in \(\Gamma\).

Odd closed walks give multipliers \(\pm AC^{-1}\), hence \(d\mid A-C\) or \(d\mid A+C\).
For \(\delta=-1\) squaring then gives \(d\mid2\).
Even closed walks have multiplier \(1\) or \(-1\), the latter again forcing \(d\mid2\).
Thus \(d>2A\) excludes odd cycles and forces trivial multipliers modulo \(g\), giving \(d=g\).

### All monomials and the length restriction

For (15) the first two classes span \(e_i,f_j\), and \(e_k\) is independent of them since \(b>2\) and only the list sums vanish.
The quotient expression has class \(e_i-e_k\) and height at most \(2h/A\).
The fixed exponents cost no further images beyond those of the four underlying roots, even when some representatives are inverses.
With \(J\le2ub^3q^4\), the unequal-height application of (5) gives
\[
 A\le4u q^4(bh)^3\big(1050\cdot3^5\log(6ub^3q^4)\big)^{144}.
\]
In particular \(d\le g\le K\le2A^2\ll_{U,Q}\log^{288}(3b)\) once \(bh\le1\).

For every class of the lattice outside the individual lines, one integral list has range at least one.
The fixed-index average at a deviation of at least \(1/2\) gives height at least \(\rho/2\).
Centering gives unique lists, so no translations identify distinct permuted centered lists.
Two nonconstant lists give at least \(b^2\) images by independence.
A single nonconstant list with just one exceptional index would give a vector on its line.
In every remaining case a set of values selects between two and \(b-2\) indices, using two values if all are singletons.
Parity correction within the set or its complement gives all subsets of the same size, hence at least \(\binom b2\) images.
Torsion can only increase the number of actual images over these classes.
Consequently every such representative satisfies
\[
 m(x)\ge\binom b2\,\rho/2=\frac{b(b-1)}4\rho
 \gg_{U,Q}\frac{b}{\log^{144}(3b)}.
\]
Indeed \(\rho\ge h/(2A)\gg_{U,Q}1/(b(bh)^2\log^{144}(3b))\).
The ratio of the first lower bound to \(16^u u! b d\rho\) is \((b-1)/(4\cdot16^u u!d)\), which tends to infinity.
The constants use fixed \(U,Q\), and the point at which \(bh\) is small enough can depend on the sequence.

On a line, a nonzero coefficient is a nonzero multiple of \(d\), and its class has \(b\) images under \(P\).
The stabilizer there is \(A_{b-1}\) times the remaining alternating factors, hence perfect, so a monomial representing the generator has actual degree at most \([G:P]b\).
This gives (4), and \(h/(2A)\le\rho\le h/A\) gives both directions of the \(bh\,d/A\) criterion.
For \(u=1\) the class orbit has exactly \(qb\) elements for every nonzero coefficient on either axis.
Equation (9) attains that degree at coefficient \(g=d\).
Using \(m(y)=qb^2h\) gives (3) including both endpoint bounds.

For \(u=1\), an expression of length below \(b-1\) with nonzero class \(t e_i\) leaves a row other than \(i\) unused and a column unused, so both additive constants vanish.
The signed counts solving \((t,0)=l_1(A,C)+l_2(C,\delta A)\) are \(k(A,-\delta C)\), giving \(t=kK\) and length at least \(|k|(A+C)\).
Exchange preserves length and gives the column case.
This excludes length below \(b-1\) for coefficient \(g<K\).
The product \(B_i(j)\) attains length \(A+C<b-1\) eventually by (15), with the same stabilizer and degree \(qb\).
The divergent lower bound off the lines forces any shrinking sequence eventually onto lines.
Thus shrinking positive measure at uniformly bounded length requires bounded \(A\), which suffices since \(qbK\rho\le2qbAh\).

### Arithmetic and the two formal examples

For one grid \(H\) is normal and \([F_0:\mathbb Q]=q\).
Power stability of \(x\) gives the equivariant column choice even if the positive class requires inversion.
Each quotient in (17) is torsion by its class.
A perfect lift acts trivially on torsion and transitively on cells, so the quotients are constant and consequently fixed by \(H\).
If \(x\) is a unit then both powers in (17) are units, and integrality of roots and their inverses gives units for the representatives and also their torsion-twisted opposites.
The converse follows from the construction of \(x\).

Below \(\log\theta\) the leading and absolute constant coefficients of the primitive polynomial of \(x\) are positive integers less than two.
Smyth's strict threshold applies to this nontorsion algebraic integer and gives reciprocity.
The negative row class forces \(-I\in S\) and \(q=4\), excluding \(q=2\) in the shrinking regime.
For any reciprocal unit \(x\) here the stabilizer of the positive row root set is precisely \(H\).
Thus the coefficients of \(f\) generate \(F_0\), its four translates partition the conjugates and the list sum makes its constant coefficient torsion.
Reciprocity and uniqueness at each class identify \(f^\tau\) with the monic polynomial on the inverses.

The abelian Galois group of \(F_0/\mathbb Q\) makes conjugation commute with every embedding.
Consequently \(F_0\) is totally real or CM, and the monic polynomial on inverse complex conjugates is \(f^{\kappa\tau}\).
It differs from \(f\) precisely for \(\kappa\ne\tau\).
In that case Schinzel's second branch applies because the leading coefficient, content and conjugate constant coefficient all generate the unit ideal and the endpoint moduli agree.
The product over all four embeddings counts every conjugate of \(x\) once.
This gives \(4\log((1+\sqrt{17})/4)\) in (18), with no division by the degree.
If \(\mathcal M(y)\to0\), then eventually \(y\) is a unit, \(q=4\) and \(\kappa=\tau\).
Complex conjugation fixes no root of \(y\) in that case since it reverses the sign at each fixed cell.
An exchange for \(\delta=-1\) already has order four on signed axes.
When \(y\) is reciprocal and the sign action is \(-I\), a fixed cell gives the actual inverse by power stability, and modulus one conversely forces the cell to be fixed.

In the formal model the centered lists have only the two sum relations.
Centered vectors with different indices on the same axis are nonproportional since \(b>2\).
Consequently the two projections and their unequal magnitudes distinguish every signed member, and the invertible cell matrix gives rank \(2(b-1)\).
Direct substitution gives \(Jv_{ij}=\delta w_{ji}\), \(Jw_{ij}=v_{ji}\) and \(J^2=\delta I\).
With simultaneous negation and even permutations this gives a single orbit, and every bijection of two-element label fibers respects the partner map.
The unscaled norm of a centered coordinate is \(2(1-1/b)\), giving \(\rho_0=1/(bn(n+1))\), \(h_0=(n+1)\rho_0\) and \(\sqrt{D_0}h_0=2/n\), with rank times height tending to zero.
Here \(g=K\) and the signed axis orbit has \(4b\) elements.
The off-line cost bound divided by \(4bg\rho_0\) is \((b-1)/(16g)\to\infty\) since \(b/g=2^n\).
The exact eventual minimum is \(4(n^2-\delta)/(n(n+1))\to4\) for each sign.
This checks sharpness within the formal model only.
Existence of such algebraic orbits, a uniform arithmetic bound on \(g/A\), and descent from a bare pairing remain outside the conclusion.

### Source evidence and review limits

I found adequate recorded source evidence for the stated uses.
I accept the height and finiteness facts in Smy08, the product of individual heights in published AV12 Corollary 1.6 on p. 359, Smyth's theorem on p. 169 and the corrected Schinzel Theorem 2 on pp. 385–386 at the indicated scopes.
The AV12 unit traces the derivation without a full audit of its estimates.
The qualification at the constant-function endpoint in the Smy71 inspection does not affect the threshold theorem, and the Schinzel correction to the first branch does not change the second.
I used the local source inspections without independently re-auditing the original publications.
I checked the applicable fixed decisions and findings below only for the indicated interfaces.
The rectangular and linked-grid arguments require neither the complete-graph triangle nor the exterior-pair graph nor the bounded-measure classification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v972 · Question and comparisons](../../claims/Yin_C_G0345_v972.md#origin) | Provenance of the incidence argument and distinction from a triangle. No Task or strategy decision reviewed. |
| [Finding](#finding) | [C345 v972 · Statement](../../claims/Yin_C_G0345_v972.md#statement) | Full hypotheses, quantifiers, (1)–(4), unit, length, arithmetic and model assertions. |
| [Finding](#finding) | [C345 v972 · Height and rank](../../claims/Yin_C_G0345_v972.md#rank) | Power stability, labels, rational height, minimal lifts, disjoint supports and sufficient height conditions. |
| [Finding](#finding) | [C345 v972 · Planes](../../claims/Yin_C_G0345_v972.md#planes) | Joint degrees, (5)–(6), both axis ranks and common lines including coincident lines. |
| [Finding](#finding) | [C345 v972 · Short products](../../claims/Yin_C_G0345_v972.md#short) | All elementary cases, perfect lifts, torsion, auxiliary index, degree, height and units. |
| [Finding](#finding) | [C345 v972 · Signed axes](../../claims/Yin_C_G0345_v972.md#orientation) | Common scale, sign normalization, both exchanges, signed image, fiber size and representatives. |
| [Finding](#finding) | [C345 v972 · Matchings](../../claims/Yin_C_G0345_v972.md#matching) | Actual bounded degrees, eventual torsion, (7) and completeness of the rational relations. |
| [Finding](#finding) | [C345 v972 · One-grid divisor](../../claims/Yin_C_G0345_v972.md#divisor) | Integral totals, coprimality, reverse inclusion and both equalities in (8). |
| [Finding](#finding) | [C345 v972 · Actual product](../../claims/Yin_C_G0345_v972.md#product) | Bézout construction, column independence, both stabilizers, (9), power stability and reciprocity. |
| [Finding](#finding) | [C345 v972 · Linked axes](../../claims/Yin_C_G0345_v972.md#links) | Joint projections, diagonal factors, (10), linked intersections, common signs along a link and full rank. |
| [Finding](#finding) | [C345 v972 · Walks](../../claims/Yin_C_G0345_v972.md#walks) | Integral presentation (11)–(12), units, reverse edges, exact orders (13)–(14), components and parity. |
| [Finding](#finding) | [C345 v972 · Orbit costs](../../claims/Yin_C_G0345_v972.md#orbits) | Unequal heights in (15), all nonzero classes in (16) and on lines, uniformity, attainment in (3) and both directions in (4). |
| [Finding](#finding) | [C345 v972 · Length](../../claims/Yin_C_G0345_v972.md#length) | Signed counts, short expressions, least length, the proper divisor case and bounded length criterion. |
| [Finding](#finding) | [C345 v972 · Arithmetic](../../claims/Yin_C_G0345_v972.md#archimedean) | Torsion constants, units, reciprocity, coefficient field, all embeddings, (17)–(18) and conjugation on cells. |
| [Finding](#finding) | [C345 v972 · Formal model](../../claims/Yin_C_G0345_v972.md#example) | Both signs, partner, rank, norms, orbit sizes in the model and exact eventual minimum. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, finite places, positive height modulo torsion and coefficient bound. |
| [Finding](#finding) | [AV12 U002 product](../literature/AV12/Yin_U002.md#product) | Corollary 1.6 for ordered independent tuples of three or four, including unequal heights. |
| [Finding](#finding) | [AV12 U002 inspection](../literature/AV12/Yin_U002.md#argument) | Published edition, absolute joint field, height conventions and proof inspection limits. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict nonreciprocal threshold for the algebraic integer in the one-grid argument. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Edition and applicability of the recorded theorem despite the endpoint qualification. |
| [Finding](#finding) | [Sch73 U001](../literature/Sch73/Yin_U001.md#theorem-2) | Corrected statement, conjugate reversal, second case and full embedding product. |
| [Finding](#finding) | [C345 v264 · Labels](../../claims/Yin_C_G0345_v264.md#labels) | Pairwise independence for distinct labels after power stability. |
| [Finding](#finding) | [C345 v264 · Integral groups](../../claims/Yin_C_G0345_v264.md#block) | Faithfulness on root classes and reduction modulo three. |
| [Finding](#finding) | [C345 v268 · Subdirect products](../../claims/Yin_C_G0345_v268.md#normal) | Induction for subdirect products of nonabelian simple factors only. |
| [Finding](#finding) | [C345 v270 · Automorphisms](../../claims/Yin_C_G0345_v270.md#partition) | Coordinate alignment for the natural alternating groups of degree at least nine. |
| [Finding](#finding) | [C345 v274 · Relative bound](../../claims/Yin_C_G0345_v274.md#gap) | Comparison of conjugate reversal and the torsion-constant specialization with (18). |
| [Finding](#finding) | [C345 v968 · Pairs](../../claims/Yin_C_G0345_v968.md#statement) | Comparison of incidence hypotheses and normalization only. |
| [Finding](#finding) | [C345 v968 · Joint fields](../../claims/Yin_C_G0345_v968.md#planes) | Ordered tuples over one edge or two incident edges, adapted to cells. |
| [Finding](#finding) | [C345 v968 · Differences](../../claims/Yin_C_G0345_v968.md#rank) | Perfect lifts and averaging disjoint differences, with a different fiber argument here. |
| [Finding](#finding) | [C345 v968 · Common line](../../claims/Yin_C_G0345_v968.md#stars) | Dimension obstruction and pairwise intersecting planes. |
| [Finding](#finding) | [C345 v968 · Signed sums](../../claims/Yin_C_G0345_v968.md#projection) | Coincident lines and equal magnitudes, with the triangle only for comparison. |
| [Finding](#finding) | [C345 v968 · Degree](../../claims/Yin_C_G0345_v968.md#degree) | Triviality on torsion, product fixation and correction of auxiliary positions. |
| [Finding](#finding) | [C345 v967 · Weighted pairs](../../claims/Yin_C_G0345_v967.md#weighted) | Origin comparison only, with ordered unequal weights on distinct positions. |
| [Finding](#finding) | [C345 v54 · Exterior pair](../../claims/Yin_C_G0345_v54.md#relations) | Comparison only with signed walk propagation for integral relations. |
| [Finding](#finding) | [C345 v264 · Selected decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the label and integral action arguments. |
| [Finding](#finding) | [C345 v268 · Selected decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selection of the subdirect induction in the normal subgroup argument. |
| [Finding](#finding) | [C345 v270 · Selected decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the relabeling calculation within the partition argument. |
| [Finding](#finding) | [C345 v274 · Selected decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Selection of the relative bound for the comparison with (18). |
| [Finding](#finding) | [C345 v968 · Selected decision](../../claims/Yin_C_G0345_v968.md#decision-descent-from-incident-pairs) | Selected pair arguments used for the rectangular adaptations. |
| [Finding](#finding) | [C345 v967 · Selected decision](../../claims/Yin_C_G0345_v967.md#decision-weighted-paired-orbits) | Identification of the comparison with weighted pairs only. |
| [Finding](#finding) | [C345 v54 · Selected decision](../../claims/Yin_C_G0345_v54.md#decision-exterior-pair-orbit-reviewed) | Identification of the earlier signed graph comparison only. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Reviewed label independence and the integral congruence argument. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Reviewed subdirect induction in the surjective projection case. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Reviewed subdirect factors and coordinate isomorphisms before the separate diagonal exclusion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Reviewed Schinzel hypothesis, torsion endpoints and counting every embedding. |
| [Finding](#finding) | [R2191 v1](Yin_R_G2191_v1.md#finding) | Reviewed edge ranks, disjoint differences, common lines, signed sums and perfect lift degree argument. |
