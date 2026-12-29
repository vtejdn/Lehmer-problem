---
author: Yin
---

# Independent review of partitions of strict records into complete fibers

<a id="finding"></a>

At 2026-12-29T12:03 UTC I completed the mathematical review for Sheng Yin as an isolated Codex agent with no role in developing the proof.
I checked the entire statement and argument of [C977 v1](../../claims/Yin_C_G0977_v1.md#statement) before its assessment, at SHA-256 `E0639658A07450B9F8837123E009A96DE6D95993060BB0963FFC7AE6E6DC2330`.
I formed and reported my initial findings from this text and the mathematical inputs before consulting dependency assessments or prior conclusions.
I then checked the selected decisions of the cited Claims, the relevant arguments and the source evidence below.
I found no gap in the stated conclusions.

## Partitions and uniformity

Strict improvement among integer polynomials of bounded degree excludes compression of the conjugates and forces the degree to tend to infinity as the positive measure tends to zero.
Reciprocity and the absence of torsion quotients identify the labels with inverse pairs.
With a fixed measure ceiling the block size tends to infinity and \(t=O((\log(3d))^{212})\), independently of the partition.
An oriented product is a nonzero algebraic unit of degree at most \(2u<d\) and measure at most \(m(P)\).
Strict improvement therefore forces zero logarithmic measure, and Kronecker gives torsion, which survives the sign in a monic constant term.

Disjoint nonempty root sets give distinct lines and ensure that every triple relation uses all three coefficients.
The rank is detected by coefficient minors and hence survives scalar extension.
Only one line can lose the top coefficient, which gives the ceiling formula even before equality of degrees.
For \(m>s\) the common roots in the chosen long row outnumber the degree bound \(r_j+r_\ell\) for the comparison of the other two rows.
The quotient is constant, its value at infinity is one, and disjoint pole sets force the two equal rational functions to be constant themselves.
The transformed relation then fixes the long row as well.
Fourth powers of lifts of three-cycles fix every other pair pointwise, and double flips in the independent case join the two signs.
Thus invariance gives exactly the required unions for \(m>6\).
For \(m\le6\) there are at least two untouched rows since \(d>42\) gives \(n\ge8\).
These force invariance of the space, and two independent lines with a common root would give a base point.
The two spare labels needed to move a pair while fixing a root from another pair exist even at \(b=9\).
If a pair occurs, the ceiling formula supplies a second pair and their span excludes any singleton with nonzero root.
The two trivial partitions have the claimed spans and are distinct from the block unions once \(L>2\).

The line heights sum to \(m(P)\) because the root lists partition the conjugates of a primitive minimum.
Two rows give a coprime basis over the splitting field, so the absolute many-line threshold applies uniformly.
Taking the lowest exponent to be zero in the exceptional form works also for a negative step and zero parameter, when the two generators are monomials.
A step of absolute value greater than one would give equal powers of distinct nonzero roots.
The remaining degree at most two contradicts \(m\ge L\).
If the orbit size stayed bounded on a subsequence, the unique reduced basis would descend to the stabilizer field of that bounded degree.
The bounded-field result applies to \(P\) itself with at least three distinct directions, leaving only the trivial pencils.
The common-root test identifies the stabilizer, and the action on the \(t\) sets bounds the orbit by \(t!\).

## Two minimizing pencils

The leading coefficient prevents a base point at infinity, and any positive deficit \(q=nm-d<m\) comes entirely from the short row.
For a reduced nonconstant ratio the equation linear in the target is irreducible by coprimality and primitive over the target polynomial ring.
Gauss's lemma thus gives the stated extension degree.
The two cross differences have no one-variable factors, so the polynomial gcd retains its degree over \(k(z)\) and is symmetric up to a unit under exchange of variables.
No simultaneous solution is a pole or algebraic over \(k\).
Substitution gives exactly the embeddings fixing both generators, with simple roots by separability.
The monic gcd therefore has coefficients in the intermediate field, and a nonconstant one has rational degree at most the extension index \(s\).
The tower law forces equality and generation.

Degree-one outer maps would give the same pencil, so \(s<m\).
Composition has no cancellation since the inner and outer maps have no base points.
After discarding all occurrences of any fiber supported only at infinity, simplicity of every finite root excludes repeats and each original row still contributes a distinct fiber.
At most one of these fibers loses degree, so the maximum is \(s\), and their distinct lines span the inner pencil.
Minimality among nontrivial partitions leaves only the two trivial inner maps.
For unions of inverse pairs a short row is impossible since the difference of two long monic rows has zero constant term.
Their ratios are inversion invariant, and conversely every finite fiber through the inverse-pair map is paired here.
This proves both field alternatives and the relation bound in either variable.

A common form would give a common nonconstant function by dividing the product by its \(n\)-th power.
For a common finite union the ceiling recovers its row count \(r\), and the deficit from \(rm\) recovers its full multiplicity at infinity.
The homogeneous products agree with their monic normalizations, so the second common function has parameter degrees at most \(r(n-r)\).
Both bounds are eventually below \(m/2\) since \(t^2=o(L)\).
Clearing denominators gives a nonzero relation because the two independent indeterminates cannot represent the same nonconstant function identically.
The connectedness and stabilizer consequences follow by taking a component or a conjugate partition.

For the intersection estimate \(q\) is a multiple of \(L\), so \(A\) and \(c\) are integers and \(T=nA\le4t^2<m/2\) uniformly.
When \(q>0\), the local parameters of both maps at the short-row values pull back to functions of order \(q\) at infinity, giving the lower bound \(qK a_{ij}\) for the imposed vanishing there.
With the finite roots this forces at least \(mT\) zeros counted with multiplicity in degree \(m(T-1)\).
The relation bound then makes the linear conditions injective on the space of forms.
The balanced bidegree dimension and the upper bound on the number of conditions give \(KA(A-2c^2)\le2nc^3\).
The first possible integer \(A=2c^2+1\) already violates this with \(K=nc\).
Cauchy–Schwarz applied to entries summing to \(n\) after normalization gives the support bound, and each occupied entry consumes at least one unit of size \(L\).

## Equal degrees and the reciprocal prefix

I checked the three-polynomial assertion separately for every \(0<q<m\) under the strict bound at every embedding.
The long-row difference is a nonzero multiple of the short row, so the constant terms differ and reversal introduces precisely \(z^q\) in (4).
Both divisions have unit constant denominators.
At a fixed embedding the scalar in \(D\) makes it monic, and the reflected roots of \(B\) contribute \(m(B)\) there because their original moduli have product one.
The normalized quotient has value one, and the two Blaschke products can both be normalized to \(a=\exp(-m(D))\).
For the averaged disk function \(C\) in the variable \(z^h\), the map \((C-a)/(1-aC)\) fixes zero when \(a<1\), giving \(|C'(0)|\le1-a^2\) by the disk derivative bound.
At \(a=1\) the products are constant.
Agreement through order \(h-1\) makes the next coefficient of their difference \(a\) times the discrepancy, giving \(2(a^{-1}-a)=4\sinh m(D)\).

The difference between the two discrepancies is the image of a single algebraic integer because the difference of the reversed coefficients is known and conjugation inverts each root of unity.
Writing \(M\) for the largest sum of the three logarithmic measures over the embeddings, the bound is \(8\sinh M<1\) at every embedding, forcing zero by the norm.
Together with \(\alpha_1u_{1h}=\alpha_2u_{2h}\) this determines \(u_{ih}=\mathbf1_{h=q}\beta/\alpha_i\).
Only now does conjugating the individual estimates give a second integral norm bound for the \(v_{ih}\).
No commutation of embeddings with conjugation is needed.
The resulting series forces a common factor of positive degree.
For the record, every embedded triple divides \(P\) with disjoint roots, so the same strict threshold holds uniformly on a tail.

For a minimizing paired partition the linear deviations about the mean sum to zero.
The constant-one formal root determines rational coefficients in degrees below \(2j\), with reciprocal coefficients above \(m-2j\).
The ranges cover everything if \(4j>m\), giving a nonzero common rational direction in distinct conjugate minimizing pencils.
At equality a middle coefficient may remain undetermined, consistent with the weak bound.

## Sources and limits

I accept the proved project inputs at the interfaces below and Kronecker's theorem for the nonzero unit as recorded in Smy08, p. 322.
The Milne locators identify Lüroth's theorem and the rational degree formula for attribution to results proved locally.
The primitive product lemma applies over \(k[Z]\) after clearing denominators.
The analytic argument uses the one-embedding coefficient estimate of C345 v274, without its later field restrictions or a real-coefficient assumption.
I found no outstanding source issue for these uses.
I used the recorded source inspections and did not re-audit the original books or papers or the full upstream proof chains.
This review covers the conditional tail statements and the separate three-polynomial lemma.
It establishes neither existence of nontrivial partitions nor a Lehmer gap and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C977 v1 statement](../../claims/Yin_C_G0977_v1.md#statement) | All tail quantifiers, rank, ceiling, classification, sets and torsion constants. |
| [Finding](#finding) | [Local actions](../../claims/Yin_C_G0977_v1.md#local) | Rational comparison, supported permutations and both degree ranges. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0977_v1.md#limits) | Absolute row bound, field descent, stabilizer and divergence. |
| [Finding](#finding) | [Minimal pencils](../../claims/Yin_C_G0977_v1.md#minimal) | Choice of minimum, homogeneous maps, (1), (2) and relation degrees. |
| [Finding](#finding) | [Parameter](../../claims/Yin_C_G0977_v1.md#parameter) | Degree formula, equal gcd degrees, embeddings, separability and generation. |
| [Finding](#finding) | [Refinement](../../claims/Yin_C_G0977_v1.md#refine) | Multiplicities, exceptional infinity fiber, minimality and inversion equivalence. |
| [Finding](#finding) | [Disjointness](../../claims/Yin_C_G0977_v1.md#disjoint) | Both common functions, row counts, connectedness and union stabilizer. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0977_v1.md#overlap) | All orders, dimension argument, integral bound (3) and support consequences. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_G0977_v1.md#degrees) | General three-polynomial lemma, (4), (5), induction and embedded record triples. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0977_v1.md#prefix) | Formal expansion, reciprocal endpoints, conjugate pencils and remaining scope. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima over all integer competitors, unit property and descent. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Reciprocity and distinct conjugate powers on the tail. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Identification of labels with inverse pairs. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Canonical blocks, uniform size bound and alternating actions. |
| [Finding](#finding) | [Block action](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness and supported factor actions at large degree. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | Independent and oriented cases for compressed reciprocal units. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Fourth powers, double flips and transitivity on selected halves. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0345_v274.md#fields) | Degree and total measure of each oriented product. |
| [Finding](#finding) | [First discrepancy](../../claims/Yin_C_G0345_v274.md#gap) | Complex Blaschke coefficient estimate at one embedding. |
| [Finding](#finding) | [C901 v159](../../claims/Yin_C_G0901_v159.md#orbits) | Comparison of the local actions only. |
| [Finding](#finding) | [C976 v7](../../claims/Yin_C_G0976_v7.md#statement) | Absolute many-line threshold and Laurent exceptional forms in one variable. |
| [Finding](#finding) | [C904 v285](../../claims/Yin_C_G0904_v285.md#statement) | Absolute Mahler height convention in one variable. |
| [Finding](#finding) | [C975 v2](../../claims/Yin_C_G0975_v2.md#height) | Height of each line including its actual finite roots. |
| [Finding](#finding) | [C972 v7](../../claims/Yin_C_G0972_v7.md#inputs) | Primitive integer measure as total root height. |
| [Finding](#finding) | [C976 v2](../../claims/Yin_C_G0976_v2.md#records) | Application to \(P\) at a fixed degree bound for the pencil field. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded Kronecker characterization on p. 322 for a nonzero algebraic unit. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books 2022 and the ten-page offset. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 on printed pp. 153–154 for attribution. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma III.6.11 for the polynomial coefficient ring. |
