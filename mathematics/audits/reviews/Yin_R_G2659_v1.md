---
author: Yin
---

# Independent review of coefficient agreement in strict record partitions

<a id="finding"></a>

At 2026-12-29T12:10 UTC I completed an independent mathematical review for Sheng Yin as an isolated Codex agent with no role in developing the argument.
I checked the entire pre-assessment text of [C977 v2](../../claims/Yin_C_G0977_v2.md#statement) at SHA-256 `5311BA01063BA034C5B2961264BA5634EA1D315CB421023F28599F24B39CC32D`.
I formed and reported my initial findings from the proof and its mathematical inputs before reading dependency assessments or earlier reviews.
I then checked the selected inputs and source evidence.
I found no gap in (1), the two counting arguments, the conclusions under (4) or the stated limitation of the coefficient comparison.

## Orders and coefficient ranges

As the positive logarithmic measures tend to zero, the degrees of the strict records tend to infinity and the records are eventually irreducible reciprocal polynomials whose roots are algebraic units.
The nontrivial partitions in v1 have equal row degrees, torsion constants, an absolute bound on \(n\) and a pencil orbit tending to infinity along every choice of such partitions.
All the arguments below use these conclusions on the same tail, with minimality imposed only for (4) and its consequences.

Distinct monic rows with disjoint nonempty root sets are nonproportional.
The normalized and reversed differences therefore span their respective kernel lines, so the two orders are positive and independent of the chosen pair.
The constant term on the monic affine line is constant or injective.
At each embedding the two rows still divide \(P\) disjointly and both series denominators have unit constant term.
Reflecting the roots of the second row preserves its logarithmic measure because their moduli have product one.
Thus (5) of v1 applies also at equal degrees, with the sum of the two measures bounded by \(m(P)\).
If the orders differ, exactly one series contributes at their minimum, so the modulus of each conjugate of one nonzero algebraic integer is at most \(4\sinh m(P)<1\) eventually.
The norm contradiction needs no commutation of embeddings with complex conjugation.

In the counting argument each nonautomatic root condition cuts the current affine space into at most \(n\) nonempty branches of smaller dimension.
A nonempty leaf consists of one point since the root conditions and monicity force the product to be the prescribed squarefree polynomial, with only finitely many ordered factorizations.
The empty monic slice contributes none, and dimension zero allows at most one.
This proves (2) by the depth bound \(n(r-1)\).
A bounded span dimension on any subsequence would bound the number of ordered conjugate factorizations and hence their pencil orbit.

In both products the terms linear in the deviations from the mean cancel and every higher term has order at least \(2p\).
The formal root with constant term one is rational coefficient by coefficient, since lifting to each next degree divides by \(n\).
For equal constants the lower and upper ranges together cover every coefficient if \(4p>m\), whereas equality can leave the middle coefficient uncovered.
The monic mean then has at most \(n\) conjugates in the strict inequality case, since \(\alpha_1^n=1\).
Each conjugate pencil contains one of these means, contradicting orbit growth by the common direction bound checked below.

For distinct constants the normalized row differences are nonzero multiples of \(A\), and the reversed differences are nonzero multiples of \(z^m B(1/z)\).
Hence \(\operatorname{ord}_0 A=p\) and \(\deg B=m-p\).
At every embedding the mean of the distinct roots of unity has modulus less than one, so the two coefficient equations have determinant of modulus \(1-|s|^2>0\).
Within \([p,m-p]\) the possible failures occur at \(h\ge2p\) or \(h\le m-2p\), each accounting for at most \(\max(0,m-3p+1)\) indices.
The two outer ranges contribute at most one fixed list each, and their overlap, if any, forces both coefficients to vanish.
The remaining simultaneous equations contribute at most two fixed lists, since the averaging series and the index sets are unchanged by conjugation.
Adding a monomial at each exceptional index gives the stated dimension bound and forces \(m-3p\to+\infty\) along the distinct case.
Finally the two identities in the last section give the same scalar \(\alpha_i^{-1}-\alpha_j^{-1}\) after conjugating the second at each embedding.
Dividing out this scalar leaves the same first comparison for every \(i\ne j\), so subtraction supplies no further equation.

## Common directions without minimality

The pencil has no base point, including at infinity, and the rows represent distinct directions.
In homogeneous coordinates on its target, \(P/J^n\) is a product of \(n\) distinct linear forms divided by the \(n\)-th power of a linear form.
Cancellation removes precisely one factor if \(J\) represents a row and none otherwise.
Consequently each map field has degree at most \(n\) over the common function field \(k(P/J^n)\).
Adjoining a new map to a field already containing this function increases the degree by at most that same bound.

The two-generator proof in v1 applies to the preceding generator and the new map even if their degrees differ or one already lies in the other's field.
Every original map has degree \(m\), so the tower law makes all outer degrees equal to the index \(e\) over the first map field.
Composition of the reduced homogeneous presentations has no base point.
The original simple finite fibers therefore split into \(ne\) distinct fibers of the new generator of degree \(m/e\), with no root at infinity.
Each lies inside a single row of every partition used so far, and the distinct fiber lines span the new pencil.
Starting with at most \(N\) rows, one step gives at most \(N^2\), so \(d>2N^2\) excludes both trivial types uniformly at every step.
The absolute bound \(N\) thus applies again.
There are finitely many partitions, and grouping at most \(N\) final rows gives at most \(N^N\) possibilities.
This avoids using the disjointness conclusion of v1 outside its minimizing scope.

## Reflection and the field of the rows

Conjugation and reflection preserve the partition hypotheses and its minimum degree, since the roots form a reciprocal Galois set and reversal in the common degree preserves rank.
For distinct pencils the normalized matrix in v1 has square sum at most two.
Subtracting the uniform matrix gives squared norm at most one, and the centered identity has squared norm \(n-1\).
The resulting trace bound contradicts the first strict inequality of (4), since every circle root belongs to the diagonal.
Equality of pencils forces equality of unordered partitions by the common-root test.
Reflection preserves the constant of each monic row because \(1/\bar\alpha=\alpha\).
Distinct constants fix the labels, and when they coincide a swapped pair would have no circle root among its \(2m\) roots, contradicting the second strict inequality.

The formula \(cF=F^\vee/\alpha\) now holds for every conjugate row, giving \(cgF=gcF\) and trivial action of \(U\) on their coefficients.
Conjugating a generator of \(U\) gives a product of two conjugates of \(c\), which lies in \(U\) by inserting \(c^2\).
On \(L^U\) the resulting central involution preserves every subfield and commutes with every embedding.
A nontrivial restriction has totally real fixed field of index two and excludes real embeddings.
Conversely, on a CM field the two embeddings above any real embedding of the fixed field are exchanged by complex conjugation, and on a totally real field conjugation fixes every image.
Consequently \(E=\mathbb Q(\gamma)\cap L^U\) is the largest totally real or CM subfield of \(\mathbb Q(\gamma)\), using just the embedding property from C345 v612.

The stabilizer of the restriction to \(E\) is \(UG_\gamma\).
Indeed, the polynomial with roots \(U\gamma\) has coefficients fixed by both \(U\) and \(G_\gamma\), hence in \(E\), so fixing \(E\) forces the image of \(\gamma\) into this orbit.
Normality then gives the same description of every fiber.
Writing \(a=[E:\mathbb Q]\), each row is a union of orbits of size \(d/a\), so \(m/(d/a)=a/n\) is integral.
A bounded \(a\) would bound all groupings of these orbits, contrary to the growing pencil orbit.
The canonical set through \(\gamma\) has product in \(\mathbb Q(\gamma)\) by stabilizer invariance.
If \(E\) were totally real this torsion product could only be \(1\) or \(-1\), since a nonreal root of unity generates a CM field.
Transitivity then gives identical products for all canonical sets, and equal row sizes give equal numbers of sets and equal constant terms.

## Source scope and limits

I checked the [v1 decision](../../claims/Yin_C_G0977_v1.md#decision-partitions) and its [independent review](Yin_R_G2657_v1.md#finding) against the uses below.
The [Milne account](../literature/Mil22/readme.md#subfield) identifies the two rational function field results proved directly in v1.
The [finite splitting field facts](../literature/Mil22/readme.md#finite-splitting-field) apply over \(\mathbb Q\) and its intermediate number fields.
The [Schinzel convention](../literature/Sch75/Yin_U001.md#sch75-self-inversive) agrees with reflection of the root multiset, and no measure inequality from that source is used.
I found no unresolved source issue for these applications.
I used the recorded source inspections and accepted the upstream project results at their indicated scopes without auditing the original publications or the full upstream chains.
This review establishes no existence assertion for the partitions and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C977 v2 statement](../../claims/Yin_C_G0977_v2.md#statement) | All tail quantifiers, both cases of (1), kernel lines, equality of orders and the embedded norm estimate. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0977_v2.md#count) | General affine bound (2) and divergence of the span dimension. |
| [Finding](#finding) | [Coefficient ranges](../../claims/Yin_C_G0977_v2.md#ends) | Both products in (3), coverage, exceptional indices, uniform span and both conclusions of (1). |
| [Finding](#finding) | [Common direction](../../claims/Yin_C_G0977_v2.md#common) | Cancellation, successive field degrees, simultaneous refinement and the uniform grouping bound. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0977_v2.md#reflection) | Both strict thresholds in (4), all conjugate rows, maximal field, fibers, divisibility, divergence and the CM consequence. |
| [Finding](#finding) | [Method limit](../../claims/Yin_C_G0977_v2.md#limit) | Both scalar identities, conjugation and the limitation of subtraction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, degree growth, unit and reciprocal hypotheses. |
| [Finding](#finding) | [C977 v1 statement](../../claims/Yin_C_G0977_v1.md#statement) | Partition definition, classification, transitive canonical sets and their torsion products. |
| [Finding](#finding) | [Local argument](../../claims/Yin_C_G0977_v1.md#local) | Common-root test and the distinction between trivial and nontrivial partitions. |
| [Finding](#finding) | [Bounds and orbits](../../claims/Yin_C_G0977_v1.md#limits) | Absolute row bound, stabilizer and uniform divergence of pencil orbits. |
| [Finding](#finding) | [Minimum degree](../../claims/Yin_C_G0977_v1.md#minimal) | Scope of the two-pencil comparison and homogeneous maps. |
| [Finding](#finding) | [Parameter](../../claims/Yin_C_G0977_v1.md#parameter) | Rational degree formula and generation from two nonconstant maps of possibly different degrees. |
| [Finding](#finding) | [Refinement](../../claims/Yin_C_G0977_v1.md#refine) | Factoring through a generator and preserving multiplicities before any minimality argument. |
| [Finding](#finding) | [Disjointness](../../claims/Yin_C_G0977_v1.md#disjoint) | Comparison with the common function for minimizing pencils only. |
| [Finding](#finding) | [Intersection bound](../../claims/Yin_C_G0977_v1.md#overlap) | Normalized square sum for distinct minimizing pencils with no degree deficit. |
| [Finding](#finding) | [Equal degrees](../../claims/Yin_C_G0977_v1.md#degrees) | Equal degree conclusion, (5) for any two rows and comparison with the unequal-degree induction. |
| [Finding](#finding) | [Reciprocal prefix](../../claims/Yin_C_G0977_v1.md#prefix) | Comparison with the earlier reciprocal averaging argument. |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_G0345_v612.md#compatibility) | Intertwining of canonical conjugation with embeddings of totally real or CM fields. |
| [Finding](#finding) | [Sch75](../literature/Sch75/Yin_U001.md#sch75-self-inversive) | Actual degree, coefficient conjugation and reflection of roots for the definition only. |
| [Finding](#finding) | [Sch75 inspection](../literature/Sch75/Yin_U001.md#sch75-u001) | Identification of the published 1975 Addendum and printed p. 329. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 for attribution of the field calculation. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic zero, fixed fields and conjugate orbits. |
| [Finding](#finding) | [R2657](Yin_R_G2657_v1.md#finding) | Coverage of the accepted v1 inputs and the scope of its coefficient argument. |
