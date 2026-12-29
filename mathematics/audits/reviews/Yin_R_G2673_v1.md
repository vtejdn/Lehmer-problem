---
author: Yin
---

# Two exceptional degrees in towers of padded records

<a id="finding"></a>
## Independent review of C976 v10

At 2026-12-29T13:27 UTC I found the full statement and argument of [C976 v10](../../claims/Yin_C_G0976_v10.md#statement) valid for every sequence satisfying the two smallness assumptions.
The SHA-256 of the file before assessment was AAB306BD291907C2DEE21102664EFC9773FBFA07BC0E7FBAFF7840FBED5194F6.
Sheng Yin is the record author.
I worked in a separate Codex context outside proof development.
I received the fixed candidate and review instructions without prior verdicts on the candidate, development discussion or author defenses.
I read the candidate and the necessary mathematical passages, including the cited source statements, and reported initial findings before consulting the input Claims' assessments and earlier project reviews.

### Cost and fields of definition

Finiteness at bounded degree and bounded measure forces \(d\to\infty\).
On the record tail, the strict drop excludes reducibility and the endpoint bounds give a unit.
Smyth's threshold gives reciprocity, and a collision of positive powers would give a norm of smaller degree with positive measure at most \(\mu\), contradicting the same drop.
Voutier's Corollary 2 applies to a nonzero nontorsion root of degree \(d\), so \(a< (a\mu)(\log(3d))^3/2=o(d)\).
All estimates permit varying \(a\), padding, maps, forms and tower length.

The homogeneous pullbacks have no base point, so distinct directions have disjoint fibers even at infinity.
Each row meeting \(P\) occurs with multiplicity at most \(a\), since a root of \(P\) has order exactly \(a\) before separating the factors.
The primitive polynomial \(F\) gives total row cost \(a\mu\) with multiplicity, including zero contribution from any extra projective roots at infinity.
For \(n_j\ge N\), the strict bound \(a\mu<cN\) forces an exceptional pencil.
For any number of rows the nontorsion parameter is excluded by emptiness or the cost at least \(d\log 2\).
In either remaining form membership in \(k[z^v]\) would rotate any root of \(P\) through \(v\) nontorsion roots, forcing \(v=1\).
For the trace form both \(1/\alpha\) and \(1/(\xi\alpha)\) are roots of \(P\), so distinct powers force \(\xi=1\).

Fix a relative degree bound \(L\) for the pencil and take \(n_j\ge3\).
The basis is defined over a number field \(K_0\) inside the given extension \(K/E\).
A finite row ratio of degree at least \(N\) over \(K\) has at least that degree over \(K_0\).
Its conjugate lines have the same cost, eventually at most \(a\mu<c\), by invariance of absolute height, whether or not they occur in this product.
This suffices for C976 v7, and ordinary coprimality removes the common Laurent shift.

Otherwise three chosen ratios, including a possible infinite ratio already defined over the base, give joint degree at most \(L(N-1)^3\) over \(E\).
Normalization after dehomogenization uses only this field and produces integral coefficients since every finite nonzero root is a unit.
The three distinct lines remain distinct on dehomogenizing to polynomials of degree at most \(D_j\).
They are pairwise coprime and their relation in the pencil has full support.
At each embedding their normalized product divides \(F\) up to sign with a normalized complement, since the first nonzero coefficient of \(F\) is \(\pm1\).
Jensen's formula after removal of monomials gives nonnegativity for all four factors, including constants, hence an upper bound \(a\mu\) for the three measures together.
One chosen row meets \(P\), so its height sum is positive.
Its finite coefficient norms are one, making the mean of its embedded measures positive as well.
This contradicts the fixed positive gap of C978 v8 on any subsequence of failures, uniformly in the chosen stages and triples.

### Common refinement and a single line

For \(D_j>2\) and \(n_j\ge3\) one has \(3\le n_j<N\) and \(D_j\ge d/n_j\).
A nonconstant \(K\)-rational \(f\) of degree \(q=o(d)\) in \(S_j\) belongs to every conjugate field with the same extension degree \(q\) over \(k(f)\).
Only finitely many conjugates occur, and a minimal polynomial over \(k(f)\) bounds each successive degree by \(q\).
The two-generator calculation gives a parameter \(T\) at each step, with \(S_j=U\circ T\), \(\deg U=e\) and \(\deg T=D_j/e\).
The total ramification \(2e-2\) bounds the loss from the \(en_j\) preimages counted with multiplicity, also at poles and infinity.
Thus the new representation has at least \(2+e(n_j-2)\) directions.
At a first crossing of \(N\) we would have \(N\le e<Nq=o(d)\), forcing both at least \(N\) directions and degree greater than two.
This contradicts the many-line conclusion, independently of the number of adjunctions.
The final \(e<N\) leaves degree greater than two and at least three directions.

The final field is invariant under every automorphism over \(K\), so the degree formula makes its generators equivalent by fractional linear changes.
The reduced homogeneous pairs consequently span the same pencil.
Its unique reduced echelon basis is fixed entrywise.
Even for infinite \(K\), each automorphism of a finite normal closure over \(K\) containing those entries extends to \(k\) by successive adjunction of roots.
The extension permutes each finite set of conjugates and hence is surjective.
The fixed field in that closure is \(K\).
For bounded absolute degree the costs of the distinct rows have positive sum at most \(a\mu\), so C976 v2 gives the exceptional pencil and the same contradiction.
For bounded degree over \(E\) the preceding three-line argument applies.

Two pure rows would span the pencil over \(E\).
After removing the only possible pure row with its full multiplicity, at least two distinct rows remain and their total multiplicity \(r\) is at most \(a(N-1)=o(d)\).
The remaining product \(M\) is defined up to scalar over \(E\) by homogeneous division.
For any line \(A\) in the pencil, \(M/A^r\) is nonconstant because the remaining product has at least two disjoint nonempty fibers.
Cancellation only lowers its degree in \(S_j\) from the upper bound \(r\).
A bounded relative field for \(A\) therefore contradicts descent, ruling out in particular every pure row.
The absolute degree variant uses the undivided \(G_0\) when \(\deg G_j=o(d)\).
For a unique pure row of bounded absolute degree, division by its full power stays over that same bounded field and restores the bound on \(r\) regardless of its removed multiplicity.

### Counting and attainment

Since \(n_0\ge d\), the first drop \(b\) below \(N\), if present, has \(b\ge1\).
The earlier composite degree is at most two, giving \(b\le2\) and forcing the ordinary trace when \(b=2\).
The inequality \(D_b n_b\ge d\) gives \(e_b\ge d/(2(N-1))\).
Without a drop the same classification gives \(D_h\le2\), including the identity tower.

At \(b\) at least one row meets \(P\), and a pure row is possible only for \(n_b=2\).
Every pure direction has at least one preimage, all pure, so \(t_j\) cannot increase.
When equality holds, all pure preimages are accounted for and the nonpure multiplicity sum satisfies \(w_{j-1}=e_jw_j\).
At a strict drop each nonpure direction still has a nonpure preimage, giving \(w_{j-1}\ge w_j\).
The only possible drop removes the sole pure row.
Immediately before it there are two directions by monotonicity of \(n_j\), and the single nonpure preimage direction then forces \(n_s=1\).

With no drop of \(t_j\) after \(b\), the remaining degree product is \(D_{b-1}w_b/w_h\le2a(N-1)\).
With a drop, omitting \(s\) as well bounds the product by \(D_{b-1}w_b/w_h\le2a\).
For \(a=1\) in this latter case both endpoint weights equal one, so every step after \(b\) except \(s\) is impossible.
This yields \(s=b+1=h\).
In the first case deleting one more available degree saves a factor of at least two.
The empty product, the case without \(b\) and the second bound all fit \(a(N-1)\) since \(N\ge3\).
Multiplication by at most \(2^2\) recovers the stated length estimate from the number of retained degrees.

In the example reciprocity gives \(d=2m_0\) and the monic trace polynomial \(Q\).
Its \(m_0\) distinct roots correspond to inverse pairs, so \(n_1=m_0+1\) including infinity.
The pair \(P,z^{m_0}\) is reduced, and the next denominator is nonzero at zero and at every root of \(P\).
The two directions at stage two are zero and infinity, with multiplicities \(a\) and \(a(v-1)\), and only zero remains at stage three.
Thus \(b=2\) and \(s=3\) eventually, including when a final power map is appended.
For \(v\ge d\), the largest degrees are \(v\) and \(m_0\) since \(a=o(d)\), leaving exactly \(2a\).
The construction presupposes a shrinking record sequence and leaves open how to force a representation with at least three directions beyond the identity and the ordinary trace.

### Evidence and limits

I checked the cited mathematical passages against the selected decisions and applicable finding scopes for the direct project inputs.
The condition on C978 v7 in [R2671](Yin_R_G2671_v1.md#finding) is met by the [accepted extraction](../../claims/Yin_C_G0978_v7.md#decision-increase) reviewed in [R2670](Yin_R_G2670_v1.md#finding).
The mathematical texts of C978 v7 and v8 before assessment history, with one final LF, match the respective reviewed digests.
I found the source coverage adequate at the stated uses, relying on the retained editions and passages for the measure convention, Jensen's formula, reciprocity, Voutier's bound and the field facts.
I checked applicability without re-auditing the original literature proofs or the full proofs of the input Claims.
This review covers the intermediate result and its example and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v10 statement](../../claims/Yin_C_G0976_v10.md#statement) | Both sequence hypotheses, uniformity, padding, towers, (1)–(3), first drop, trace and single-copy assertions. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0976_v10.md#fields) | Costs, exceptional forms, orbit threshold, joint field, normalization, positivity and all embeddings. |
| [Finding](#finding) | [Refinement](../../claims/Yin_C_G0976_v10.md#refinement) | Common function, degree growth, first crossing, ramification, descent and both field obstructions. |
| [Finding](#finding) | [One line](../../claims/Yin_C_G0976_v10.md#one) | Pure rows, full division, arbitrary line, cancellation, diverging degree and absolute variants. |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0976_v10.md#count) | Monotonicity, multiplicities, unique drop, all degree bounds, endpoint cases and length. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0976_v10.md#example) | Reduced pairs, stage directions, optional final power, largest degrees, attainment and conditional scope. |
| [Finding](#finding) | [C976 v9 statement](../../claims/Yin_C_G0976_v9.md#statement) | Comparison with the earlier three exceptions and integer threshold. |
| [Finding](#finding) | [C976 v9 directions](../../claims/Yin_C_G0976_v9.md#directions) | Homogeneous substitutions, reduced pairs, fibers, monotonicity and infinity. |
| [Finding](#finding) | [C976 v9 counting](../../claims/Yin_C_G0976_v9.md#few) | Ramification inequality (5) with multiple preimages and points at infinity. |
| [Finding](#finding) | [C976 v9 examples](../../claims/Yin_C_G0976_v9.md#examples) | Comparison with the earlier two large degrees and the map with numerator \(t\). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima in (9), degree growth, norm descent and inverse pairing. |
| [Finding](#finding) | [C901 v163 rows](../../claims/Yin_C_G0901_v163.md#rows) | Reciprocal irreducible unit records and distinct positive powers. |
| [Finding](#finding) | [C972 v7 inputs](../../claims/Yin_C_G0972_v7.md#inputs) | Primitive integer measure and sum of root heights with multiplicities. |
| [Finding](#finding) | [C975 v2 heights](../../claims/Yin_C_G0975_v2.md#height) | Formula (2), finite norms, actual degrees, constants and infinity. |
| [Finding](#finding) | [C976 v7 statement](../../claims/Yin_C_G0976_v7.md#statement) | Absolute thresholds and exceptional Laurent forms including zero parameter. |
| [Finding](#finding) | [C976 v7 relative degree](../../claims/Yin_C_G0976_v7.md#relative) | Orbit of a line over a number field and the common height threshold. |
| [Finding](#finding) | [C976 v8 statement](../../claims/Yin_C_G0976_v8.md#statement) | Record assumptions, admissibility, target changes, many directions and exceptional costs. |
| [Finding](#finding) | [C976 v8 reduction](../../claims/Yin_C_G0976_v8.md#reduction) | Laurent shift, rotations and companion involution. |
| [Finding](#finding) | [C976 v8 rational power](../../claims/Yin_C_G0976_v8.md#rational) | Absence of rational powers or lower bound \(d\log 2\) for the extra cost. |
| [Finding](#finding) | [C976 v2 statement](../../claims/Yin_C_G0976_v2.md#statement) | Three or more lines of positive total cost in a pencil of bounded absolute degree. |
| [Finding](#finding) | [C977 v1 parameter](../../claims/Yin_C_G0977_v1.md#parameter) | Rational function degree formula and generation of a two-map field. |
| [Finding](#finding) | [C977 v2 common direction](../../claims/Yin_C_G0977_v2.md#common) | Comparison of successive adjunctions and refinements without importing simple fibers. |
| [Finding](#finding) | [C978 v8 statement](../../claims/Yin_C_G0978_v8.md#statement) | Joint relative degree, integral normalization, full relation, gcd, maximum and positive gap. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure, monomials and root formula. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a minimal polynomial of degree at least two. |
| [Finding](#finding) | [Mil22 fixed fields](../literature/Mil22/readme.md#finite-splitting-field) | Finite normal closure and fixed field over any characteristic zero base. |
| [Finding](#finding) | [Mil22 subfields](../literature/Mil22/readme.md#subfield) | Theorem 9.19 and Lemma 9.24 for attribution of the parameter calculation. |
| [Finding](#finding) | [C944 v15 embeddings](../../claims/Yin_C_G0944_v15.md#valuation) | Successive extension by roots of transported minimal polynomials only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the plastic number for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros after removal of the initial monomial. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | Independent coverage of the three-line gap and its condition on the later extraction. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | Selection of the extraction at the mathematical revision used in R2671. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | Independent coverage and digest of the extraction required in R2671. |
