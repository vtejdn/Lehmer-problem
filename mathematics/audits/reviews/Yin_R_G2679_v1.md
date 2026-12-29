---
author: Yin
---

# Independent review of ordinary lines and ternary labels for record partitions

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T14:21 UTC I completed an independent review for Sheng Yin of both assertions and the entire argument of [C977 v6](../../claims/Yin_C_G0977_v6.md#statement).
The SHA-256 of the file before any assessment was 5E2B648DEAB938C3CC082F6A6412E6F1BAC19FAD03330E6FAD0070B4D5F56D13.
I worked in a separate agent context and took no part in developing the proof.
I formed and reported my initial findings from the fixed text and necessary mathematical inputs before consulting dependency decisions and source evidence.
I received no prior verdict or development discussion.

Both assertions hold uniformly on a tail of any sequence of strict degree records with positive logarithmic measure tending to zero, for the indicated nonempty families of nontrivial partitions.
The first requires separation and rank three.
The second requires transitivity on unordered pairs of labels and applies to the local spaces of every such family, including families without separation or invariance.
This review establishes neither the existence of these partitions nor completion of the underlying Task.

## Incidence bounds and sources

The fixed line bound and growth of \(t\) exclude rank at most two.
Subtracting a fixed monic representative from the others spans the kernel of the leading coefficient on their span, so the affine dimension is \(R-1\).
The ranks of all subsets are detected by minors in the splitting field.
Thus extension to \(\mathbb C\) preserves the configuration and the Galois action preserves all line sizes, even without an action by complex linear maps.
Point transitivity makes both degrees constant.

I accept Kroeker and Lund, arXiv:2610.21415v1, Theorem 1.3 on p. 3, for these \(t\) distinct points of full affine dimension \(R-1\ge2\).
The two bounds hold at the same point and therefore at every point here.
I checked the proof through pp. 6–10 and Appendix A on pp. 25–27.
The tight sets cover the indices, and the greedy basis bounds the log determinant from below after subtracting the linear term.
Quadratic regularization then gives arbitrarily small gradient and the frame estimate, allowing repeated vectors in the quotient.
Contraction of a flat maximizing excess leaves the required density bound, and distinct original lines have disjoint sets of ordered pairs of distinct points outside that flat.
A line of size \(s\ge3\) meeting the flat in exactly one marked point contributes \(2(s-1)(s-2)\) in rank one, at least \(s(s-2)\).
With \(k=R-2\) in Lemma 3.1 the average deficit \(t-1-\ell\) outside the flat is at most \(2(t-R)/R\).
Each nonordinary line through a point accounts for \(s-1\le2(s-2)\) other points and contributes \(s-2\) to its deficit.
This gives precisely (1), including the additive constants.
In particular \(R\ge4\) forces at least three ordinary lines at each point, while minimum line size four would give \(\ell\le(t-1)/3\).

For comparison I checked Definition 1.7 and Theorem 1.9 of Dvir, Saraf and Wigderson, arXiv:1211.0330v1, pp. 4–5.
Absence of ordinary lines covers all \(t-1\) other points at each point, so the special case \(\delta=1\) gives affine dimension at most two.
I found no missing source for the substantive external steps.
I did not audit the latter theorem's proof or compare the journal edition.

## Evaluation and counting

The kernel fixing the canonical sets fixes the polynomials, so it preserves equality of values of \(f_u/f_v\) on \(B_j\).
Disjointness excludes poles, and constancy would make a nonzero combination of two basis elements divisible by the third of the same degree.
On an oriented half the supported alternating group is doubly transitive.
In the other case the lifts act doubly transitively on pairs, and double flips using a spare pair can correct either chosen sign independently.
An equivalence joining different pairs would therefore also join the two members of each pair via a third root.
There are at least \(b\) values in either case, and \(b/t\ge d/(2t^2)\to\infty\) uniformly.

The pencil relation has nonzero coefficients because any two rows are coprime of positive degree.
Evaluation away from the two cells gives the required nonzero ratio.
More than \(t\) distinct values force polynomial equality, and homogenization to the common cell size restores constant factors as copies of the second variable.
The nonzero linear forms thus have identical multisets of projective directions, which classify lines through the chosen point by passage to the quotient by its span.
Choosing two base points of different colors equates all counts through a third color since \(n\ge3\).
Separation makes every line mixed somewhere, hence of size at least three.

Counting outside the base cell gives total mixed line size \(t\), and each monochromatic line costs at least two other members of that cell.
The resulting upper bound \(3t/(2n)-1/2\) excludes \(n\ge5\).
A triple line forces some partition to have three cells.
If another has four, at least \(5t/12\) points lie outside both base cells and their lines have sizes divisible by twelve.
Each other point lies on just one line through \(f_j\), and \(s-3\ge9(s-1)/11\) for \(s\ge12\).
These lines alone contribute at least \(45t/132>t/3\) to (2), impossible.
For sizes at least six the corresponding factor \(3/5\) bounds the other points on larger lines by \(5(t-9)/9\), leaving at least \(4(t+9)/9\) on triples.

## Ternary labels and pair transitivity

If only triples occur, separation gives an injection and each coordinate sums to zero on every triple.
Translation preserves this relation in characteristic three.
Closure under \(-x-y\) includes equal arguments, so the translated image containing zero is a vector space and every affine line in it gives a projective triple.
I checked the applicable ternary case of C977 v4, including the choice of a four-dimensional affine copy and projection preserving independent triples.
There the two independent forms distinguish all 81 labels modulo the origin's span while each has at most seven values, a contradiction.
Thus some line has size at least six, and transitivity puts one through every point.

Conjugates of a partition still satisfy the pencil condition.
Agreement in every conjugate is an invariant equivalence with more than one class, hence discrete for a primitive action.
Under transitivity on unordered pairs any separated pair also transports to every pair, while line sizes are constant.
Applying the first assertion to the conjugate family excludes rank three because it would require two sizes.
The ordinary degree bound then forces every line to be ordinary.
For any original family a coordinate difference in \(V_j\) avoids \(j\) and would give three distinct collinear points by C977 v3.
I used the accepted upstream record, block and pencil results at the scopes below without reauditing their entire dependency chains or the other cases of C977 v4.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C977 v6 statement](../../claims/Yin_C_G0977_v6.md#statement) | Both uniform assertions, separation by conjugates, primitivity, ranks, sizes, point counts and arbitrary families in the second assertion. |
| [Finding](#finding) | [Incidence](../../claims/Yin_C_G0977_v6.md#incidence) | Affine dimension, rank preservation, both bounds in (1), ordinary lines and minimum size. |
| [Finding](#finding) | [Values](../../claims/Yin_C_G0977_v6.md#values) | Quotient directions, regularity, both local actions and the uniform strict interpolation threshold. |
| [Finding](#finding) | [Balance](../../claims/Yin_C_G0977_v6.md#balance) | Equal degree, homogenization, mixed lines, all possible cell counts, (2) and the triple count. |
| [Finding](#finding) | [Code](../../claims/Yin_C_G0977_v6.md#code) | Translation, linear closure, converse line correspondence, larger lines at every point and the unordered pair argument. |
| [Finding](#finding) | [C977 v3 statement](../../claims/Yin_C_G0977_v3.md#statement) | Record and family hypotheses, factors, transitivity, local rational spaces and the collinearity implication. |
| [Finding](#finding) | [C977 v3 evaluation](../../claims/Yin_C_G0977_v3.md#evaluation) | Pencil ratio, removal of torsion and absolute bound on marked points of a line. |
| [Finding](#finding) | [C977 v1 statement](../../claims/Yin_C_G0977_v1.md#statement) | Nontrivial partitions, the two choices of canonical sets and the block count. |
| [Finding](#finding) | [C977 v1 local actions](../../claims/Yin_C_G0977_v1.md#local) | Supported cycles and sign changes in the kernel on canonical sets. |
| [Finding](#finding) | [C977 v1 limits](../../claims/Yin_C_G0977_v1.md#limits) | Growth of the number of canonical sets in the presence of a nontrivial partition. |
| [Finding](#finding) | [C977 v1 degrees](../../claims/Yin_C_G0977_v1.md#degrees) | Equal cell sizes within each partition. |
| [Finding](#finding) | [C345 v274 dichotomy](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal units with distinct powers, independent inversions and canonical halves. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Local alternating permutations on each half and double flips in the independent case. |
| [Finding](#finding) | [C345 v270 blocks](../../claims/Yin_C_G0345_v270.md#statement) | Uniform growth of block sizes and separately supported alternating factors. |
| [Finding](#finding) | [C345 v270 action](../../claims/Yin_C_G0345_v270.md#partition) | Identification of the block partition and the large block range for the local action. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict degree minimum in (9), growth, irreducibility and reciprocal units. |
| [Finding](#finding) | [C901 v163 powers](../../claims/Yin_C_G0901_v163.md#rows) | Distinct powers of distinct conjugates of the records. |
| [Finding](#finding) | [C976 v7 pencil](../../claims/Yin_C_G0976_v7.md#statement) | Absolute threshold and exceptional form used for the line bound in C977 v3. |
| [Finding](#finding) | [C977 v4 statement](../../claims/Yin_C_G0977_v4.md#statement) | Assertion 1 with field of order three and varying dimension. |
| [Finding](#finding) | [C977 v4 selection](../../claims/Yin_C_G0977_v4.md#selection) | Affine selection and complex projection for the ternary case. |
| [Finding](#finding) | [C977 v4 ternary case](../../claims/Yin_C_G0977_v4.md#three) | Normalized representatives, two projections and the contradiction with 81 distinct labels. |
| [Finding](#finding) | [KL26 degree theorem](../literature/KL26/readme.md#degree) | Theorem 1.3 on p. 3 of v1, the proof on pp. 6–10 and 25–27 and applicability with affine dimension one less than rank. |
| [Finding](#finding) | [DSW14 comparison](../literature/DSW14/readme.md#edition) | Definition 1.7 and Theorem 1.9 on pp. 4–5 of v1 at full coverage only. |
