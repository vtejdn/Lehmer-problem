---
author: Yin
---

# Independent review of the degree and length bounds for towers of complete inverse images

<a id="finding"></a>
## Exceptional stages, composition and sharpness

At 2026-12-29T12:18 UTC I found no mathematical gap in the full statement and proof of [C976 v9](../../claims/Yin_C_G0976_v9.md#statement) for the stated integral multiples and all finite towers.
I checked the 8,883-byte candidate before assessment at SHA-256 `3A9DADE76B710AEF31057FA1577B40E3D7733D46A09A24D6D5CBE1D05F0687A4`.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting earlier assessments and review findings.
I received no prior verdict on this candidate, development discussion or author defense.
I rechecked the full text after the clarification of the integer threshold and positivity and again after the addition of the ramification references.
The review concerns this intermediate result and makes no Task completion judgment.

### The initial composites

Rounding the threshold up preserves the implication for \(n\ge N\), since the cost lower bound there is \(cn\).
Kronecker's criterion excludes multiplicative measure one for \(P\), even if it is reducible.
The integer quotient \(F/P\) has nonnegative logarithmic measure by the root formula, so \(B\ge1\).
Divisibility by \(P\) also forces \(G\) to have positive degree.

Homogenizing a reduced pair to the larger degree leaves at least one entry nonzero at infinity.
Absence of a common zero is preserved under composition, so the degrees multiply and the final affine pair is reduced.
A common nonzero scalar in that pair only rescales the homogeneous form.
The two entries for each \(S_j\) are linearly independent, hence distinct linear factors up to scalar give distinct directions even if a fiber is supported at infinity.
Each fiber of \(R_j\) has degree \(e_j\) with multiplicity, so the maps are surjective and \(Y_{j-1}=R_j^{-1}(Y_j)\).
Thus \(n_j\) is nonincreasing from \(n_0\ge d\) to \(n_h\ge1\).

For every \(n_j\ge N\) the same integral polynomial is admissible for \(S_j\).
The strict inequality \(m(F)<cN\le cn_j\) excludes every pencil outside the two types in C976 v8.
A nontorsion parameter either precludes admissibility or costs at least \(d\log 2\), exceeding the allowed measure.
A target change preserves the span, so \(F\) lies in \(k[z^b]\) in both remaining cases.
Each rotation by a \(b\)-th root of unity preserves multiplicity, and the \(d\) rotation orbits are disjoint by distinctness of the \(b\)-th powers.
Monic division therefore gives \(L_b^a\mid F\) over the integers.
Its measure \(ab\mu\) gives \(aD_j\le2B\) for both possible degrees.
For \(B<2\), the lower bounds \(b\mu\) for a power and \(bl\mu\) for a trace with parameter of order \(l\) force \(b=1\) and, for the trace, \(l=1\).
These conclusions concern the stages with at least \(N\) directions.
A single direction permits the example of the map \(P\) itself, without a classification at that stage.

### Counting degrees with few directions

For the dehomogenized pair \(A,B_0\) the determinant in the proof is \(e(A'B_0-AB_0')\) up to sign, by differentiation of each homogeneous monomial.
It is nonzero in characteristic zero.
After coordinate swaps at a point and its image, a local term of order \(q\) in the map minus its value gives order \(q-1\) in the determinant since the denominator is a unit.
The swaps preserve the divisor calculation, including at poles and infinity.
Summing these orders over the chosen fibers gives the loss \(e\,\#Y-\#R^{-1}(Y)\), at most \(2e-2\).

The last \(i\) with \(n_i\ge N\) exists and may be zero.
If \(i=h\), (4) and \(a\ge1\) suffice, including the empty tower.
Otherwise discard \(i+1\).
When the segment thereafter with \(n_j\ge3\) ends at \(t\) and is nonempty, its degree product is at most \((n_{i+1}-2)/(n_t-2)\le N-3\).
An empty segment contributes one, in particular when \(N=3\).
Subsequent strict drops can end only at two and one, each at most once.
At a step with unchanged cardinality each target has one preimage of full local degree.
For any root \(\alpha\) of \(P\), pulling back local parameters along its path multiplies the final positive order by all the local degrees.
A projective chart change contributes only a unit to the local representative of each form.
Hence the product at all unchanged steps in the last segment divides every such order in \(F\), and is at most \(a\).
It follows that the retained degree product is at most \(D_i\max(1,N-3)a\le2\max(1,N-3)B\).
With at most three discarded steps, \(2^h\) is at most eight times that product, giving (1).

### Composition and examples

Taking a fractional linear change of a generator preserves its rational function field.
Invariance under every \(b\)-th root rotation forces \(b\mid b'\) for either later type by its Laurent coefficients.
That condition suffices for an earlier power.
For an earlier trace, inversion \(T\mapsto1/(\xi T)\) lifts to the asserted substitution on \(z\).
It exchanges opposite exponents, excluding a later power and forcing \(\xi'=\xi^u\) for \(u=b'/b\).
The two summands of \(x\) have product \(\xi\), which gives the displayed recurrence for their power sums and proves sufficiency.
At equal exponents the step from a power to a trace still has degree two, whereas repetition of the same type with the required parameter gives degree one.

On a hypothetical shrinking record sequence the degrees tend to infinity and the strict record argument gives monic reciprocal irreducibles with simple nonzero nontorsion roots and distinct powers on a tail.
The first construction has \(Q=1-z^d\) coprime to \(P\).
The composite pair \(PQ^{v-1},Q^v+P^v\) has no common zero, by evaluation at each zero of \(P\) or \(Q\).
The centered circle formula gives \(m(Q)=0\), including the boundary zeros.
Thus \(B=1\), just as for arbitrary cyclotomic and monomial padding up to sign.
Taking \(v=d\) makes the product after omitting at most one degree unbounded.
This excludes a single exception on such a sequence.
The example alone does not determine whether two suffice.
In the second construction \(B=2^l\) and \(h=1+l\).
For instance \(l=\lfloor\frac12\log_2(1/\mu)\rfloor\) tends to infinity and \(2^l\mu\le\sqrt{\mu}\), so both strict cutoffs hold eventually.
This rules out a coefficient below one with bounded additive term on the same conditional family.
Neither example establishes existence of that family.

### Inputs and scope of verification

I checked the selected decisions and the relevant prior findings at the interfaces below.
The mathematical texts of C976 v8, C976 v7 and C972 v7 before assessment history, with LF endings and a single final LF, match the candidate digests in their respective reviews.
I checked the strict record argument in C901 v163 and its reviewed scope directly.
I accept the recorded source evidence for positivity, measure normalization, the centered circle formula and the conditional reciprocity threshold.
For attribution I also checked the characteristic zero formula in [The Stacks Project, §53.12](https://stacks.math.columbia.edu/tag/0C1B) and [Lemma 53.12.4](https://stacks.math.columbia.edu/tag/0C1F) in the official HTML on 29 December 2026 UTC.
Both projective lines have genus zero, the map is separable, ramification is tame and all residue degrees are one, giving exactly the total \(2e-2\) proved locally.
C944 v11 computes this total in two affine charts, and C933 v46 cites the same formula in its application to three fibers.
The local proof in v9 works for every nonempty finite set without any restriction on branch values.
I found no unresolved source issue in the checked scope.
I did not recheck the full proofs behind accepted inputs, reopen the publications covered by the reused source inspections or determine numerical values of the absolute constants.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C976 v9 statement](../../claims/Yin_C_G0976_v9.md#statement) | All input hypotheses and quantifiers, integer threshold, positivity, (1)–(2), empty tower and conditional consequences. |
| [Finding](#finding) | [C976 v9 directions](../../claims/Yin_C_G0976_v9.md#directions) | Homogeneous pairs, admissibility, infinity, (3)–(4), multiplicities and the strict cutoff at two. |
| [Finding](#finding) | [C976 v9 counting](../../claims/Yin_C_G0976_v9.md#few) | Determinant, (5), telescoping, all endpoint cases, local degrees, three exceptions and constants. |
| [Finding](#finding) | [C976 v9 nesting](../../claims/Yin_C_G0976_v9.md#nesting) | Necessity and sufficiency, both types, the parameter, target changes and degree one. |
| [Finding](#finding) | [C976 v9 examples](../../claims/Yin_C_G0976_v9.md#examples) | Both conditional constructions, reduced pairs, measures, unbounded degrees and the logarithmic coefficient. |
| [Finding](#finding) | [C976 v8 hypotheses and costs](../../claims/Yin_C_G0976_v8.md#statement) | Input polynomial, distinct powers, absolute constants, target changes, distinct directions, all three alternatives and cost bounds. |
| [Finding](#finding) | [C976 v8 reduction](../../claims/Yin_C_G0976_v8.md#reduction) | Exceptional pencils, monic integral rotation divisor, squarefreeness, measure and quadratic lines. |
| [Finding](#finding) | [C976 v8 torsion](../../claims/Yin_C_G0976_v8.md#torsion) | Forced rotations for every order and the lower bound \(bl\mu\). |
| [Finding](#finding) | [C976 v8 nontorsion](../../claims/Yin_C_G0976_v8.md#rational) | Absence of rational powers, otherwise disjoint lists and the additional cost of at least \(d\log2\). |
| [Finding](#finding) | [C976 v8 comparison](../../claims/Yin_C_G0976_v8.md#records) | Scope of the single fiber example and the cutoff with sufficiently many directions. |
| [Finding](#finding) | [C976 v7 constants](../../claims/Yin_C_G0976_v7.md#statement) | Absolute \(c>0\) and \(N\ge3\) for the classification used through v8. |
| [Finding](#finding) | [C976 v7 products](../../claims/Yin_C_G0976_v7.md#relative) | Positive multiplicities and the choice of divisor one in v8. |
| [Finding](#finding) | [C972 v7 normalization](../../claims/Yin_C_G0972_v7.md#inputs) | Root height sum with multiplicities for primitive integer factors, and positive content. |
| [Finding](#finding) | [C901 v163 records](../../claims/Yin_C_G0901_v163.md#rows) | Strict degree improvements, unit minima, reciprocity and distinct powers on a shrinking tail. |
| [Finding](#finding) | [C944 v11 local degrees](../../claims/Yin_C_G0944_v11.md#orders) | Comparison with (3), including all poles and infinity. |
| [Finding](#finding) | [C933 v46 attribution](../../claims/Yin_C_G0933_v46.md#belyi) | The26b, Tag 0C1B, characteristic zero ramification and the three fibers in (8) for comparison. |
| [Finding](#finding) | [Smy08 Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Preprint v2, p. 322, measure one for integer polynomials allowing products and multiplicities. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, product formula for roots and degree divisor for absolute heights. |
| [Finding](#finding) | [Hay59 circle formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, centered (1.2) with zeros on the unit circle. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, probability Haar measure, natural logs, root formula and monomial invariance. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Page 169 for the monic irreducible record below the plastic number. |
| [Finding](#finding) | [R2658](Yin_R_G2658_v1.md#finding) | Independent coverage of the three alternatives, admissibility and single fiber in C976 v8. |
| [Finding](#finding) | [R2654](Yin_R_G2654_v1.md#finding) | Independent coverage of the absolute threshold and product inequality in C976 v7. |
| [Finding](#finding) | [R2641](Yin_R_G2641_v1.md#finding) | Independent coverage of the primitive integer normalization in C972 v7. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Strict improvement, reciprocity and preservation of degree under powers in C901 v163. |
| [Finding](#finding) | [R2384](Yin_R_G2384_v1.md#finding) | C944 v11 ramification count at finite points and infinity. |
| [Finding](#finding) | [R1985](Yin_R_G1985_v1.md#finding) | C933 v46 ramification multiplicities and the source of the three-fiber comparison. |
