---
author: Yin
---

# Ordinary lines and a ternary labeling test for record partitions

<a id="statement"></a>
## Incidences among individual factors

On 29 December 2026 UTC I investigated [the constraints on single records](../strategies/Yin_S_G0057.md#relative) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The researcher working on translated partitions suggested bounding the rank of the individual factors by line incidences and then counting cells by evaluating at a single canonical set.
In the search for that bound I found the degree estimate of [Kroeker and Lund](../audits/literature/KL26/readme.md#degree), which also handles nonuniform line sizes.
The new step after these counts is to use the whole collection of partitions to construct affine coordinates.

Use [the record partitions and canonical sets in C977 v3](Yin_C_G0977_v3.md#statement), including the nonempty family \(\mathcal F\) of nontrivial partitions.
Call the family separating if any two labels lie in different cells of at least one of its partitions.
One can always take all Galois conjugates of a partition, which form a separating family if the action on \(\Omega\) is primitive.
Indeed equality of all cell memberships is then an invariant equivalence relation with more than one class.

Write \(R\) for the dimension of the span of the \(t\) monic factors \(f_i\) over \(k=\overline{\mathbb Q}\).
For the corresponding projective points call a line spanned if it contains at least two points, ordinary if it contains exactly two.
The sizes of lines count only these marked points.
The following assertions hold uniformly on a tail.

1. For a separating family, if \(R=3\), then every partition has three cells, every spanned line has size divisible by three, and sizes three and at least six must both occur.
   Each line in each partition is either contained in one cell or meets each cell equally often.
   In this case each point has at least \(4(t+9)/9\) other points on lines of size three through it, and at least five other points on larger lines.
2. If \(G\) acts transitively on unordered pairs in \(\Omega\), every spanned line is ordinary and \(R\ge4\).
   In particular no \(V_j\) for any such family contains a difference \(e_x-e_y\) of distinct coordinate vectors.
   This conclusion needs no affine structure on the action.

<a id="incidence"></a>
## Line degrees and the rank of the canonical factors

By [the bound on line size](Yin_C_G0977_v3.md#evaluation) and \(t\to\infty\), we have \(R\ge3\).
View the monic representatives in a complex affine space of dimension \(R-1\).
Their affine span has this dimension since they linearly span dimension \(R\), extension to \(\mathbb C\) preserves the rank, and the leading coefficient is identically one.
The incidences and line sizes are unchanged on passing to this chart.
The action of \(G\) need not be by complex projective transformations, but it preserves all ranks since the entries lie in the splitting field.
In particular the number \(\ell\) of spanned lines and the number \(o\) of ordinary lines through a marked point are each independent of that point by transitivity.
By [Theorem 1.3 of Kroeker and Lund](../audits/literature/KL26/readme.md#degree),
\[
                   \ell\ge t+1-\frac{2t}{R},\qquad
                   o\ge t+3-\frac{4t}{R}.                           \tag{1}
\]
In particular the absence of ordinary lines implies \(R=3\), also the conclusion of [the full-coverage case of the theorem of Dvir, Saraf and Wigderson](../audits/literature/DSW14/readme.md#edition).
Some spanned line must have size at most three, since otherwise
\(\ell\le(t-1)/3<(t+3)/3\), contrary to (1).

<a id="values"></a>
## Evaluating the projective coordinates on a root set

Assume \(R=3\).
Fix a label \(j\) and choose \(u,v\) so that \(f_j,f_u,f_v\) form a basis.
Write
\[
                f_i=a_i f_u+b_i f_v+c_i f_j .
\]
The coordinates are in the splitting field by linear algebra.
For \(i\ne j\), \((a_i,b_i)\ne(0,0)\), and \([a_i:b_i]\) identifies exactly the spanned line joining \(f_j\) to \(f_i\).

On \(B_j\), the function \(f_u/f_v\) is regular and takes at least \(b\) distinct values, with \(b\) the size of the underlying block of inverse pairs.
Indeed the kernel of the action on \(\Omega\) preserves the equivalence relation of equal values, since it fixes both polynomials.
If all values coincide, subtracting the corresponding multiple of \(f_v\) from \(f_u\) gives a nonzero multiple of \(f_j\) by the degree bound, a contradiction.
In the oriented case the [alternating action](Yin_C_G0345_v274.md#cycles) on the \(b\) roots is doubly transitive for large \(b\), since a permutation of either parity can send a given ordered pair to any other by using two spare positions.
Thus every value is distinct.
In the independent inversion case two roots from different pairs cannot be equivalent.
Otherwise the [double flips and local cycles](Yin_C_G0977_v1.md#local) would give equivalence of every ordered pair of roots from distinct pairs.
Here one can flip either chosen sign separately by using a spare pair as the other flip.
Transitivity of the equivalence relation would then give a constant value.
This proves the claim in both cases.
In particular \(b>t\) eventually by [the block count](Yin_C_G0977_v1.md#statement), since \(b\ge d/(2t)\) and \(t\ll(\log(3d))^{212}\).

<a id="balance"></a>
## Equal counts on mixed lines

For two cells \(B,C\) of a partition with \(j\notin B\cup C\), their products have constant nonzero ratio on \(B_j\), by [evaluation in their pencil](Yin_C_G0977_v3.md#evaluation).
Since \(|B|=|C|\), dividing both products there by \(f_v^{|B|}\) gives
\[
           \prod_{i\in B}(a_i X+b_i)
                         =\lambda\prod_{i\in C}(a_i X+b_i),
                  \qquad X=f_u/f_v
\]
on \(B_j\) with \(\lambda\ne0\).
Both sides have degree at most \(t\), so this is a polynomial identity by the preceding count.
Homogenizing to degree \(|B|\) includes the factors with \(a_i=0\).
Factoring the binary forms gives equal multisets of directions \([a_i:b_i]\) for \(B,C\).

Thus on a line through \(f_j\) all cells other than the cell of \(j\) have equal counts.
If that line meets two cells, choose \(j\) successively in the two.
Since \(n\ge3\), all counts on the line are then equal.
Under separation every spanned line is mixed for at least one partition, so has size at least three.
For a fixed partition into \(n\) cells, count the points outside the cell of \(j\) using all lines through \(f_j\).
On a mixed line of size \(s\) there are \(s(n-1)/n\) such points.
Summing gives
\[
                    \sum_{L\ \mathrm{mixed\ through}\ f_j}|L|=t .
\]
The mixed lines through \(f_j\) number at most \(t/n\).
Each monochromatic line there uses at least two other points of its cell, so
\[
           (t+3)/3\le\ell\le t/n+(t/n-1)/2 .
\]
This excludes \(n\ge5\).
Some line has size three by (1), and hence some partition has \(n=3\).

For every point, writing \(s_L\) for the size of a spanned line, (1) gives
\[
          \sum_{L\ni f_j}(s_L-3)=t-1-2\ell\le(t-9)/3 .               \tag{2}
\]
If there were also a four-cell partition, at least \(t-t/3-t/4=5t/12\) points would lie outside the cells of \(j\) in both it and the chosen three-cell partition.
Each such point is on a line through \(f_j\) of size divisible by twelve, by balance in both partitions.
On each of these lines \(s_L-3\ge9(s_L-1)/11\).
The left side of (2) would be at least \(45t/132>t/3\), impossible.
Thus every partition has three cells, with no common cell count assumed in advance.

Every spanned line now has size divisible by three.
On the lines of size at least six, \(s_L-3\ge3(s_L-1)/5\).
By (2) at most \(5(t-9)/9\) other points lie on these larger lines through \(f_j\).
This gives the asserted lower bound \(4(t+9)/9\) for the remaining points.

<a id="code"></a>
## Labeling by all partitions at once

If every spanned line has size three, label the cells of each partition arbitrarily by \(\mathbb F_3\) and send a point to its vector of labels in \(\mathbb F_3^{\mathcal F}\).
This map is injective by separation.
For each collinear triple the three vectors sum to zero.
Indeed the three entries in any coordinate are either all equal or all distinct by balance.
Translate the image to contain zero, which preserves the sum condition.
For any two distinct vectors \(x,y\) the third point on their line gives \(-x-y\) in the image.
This membership also holds when \(x=y\) since \(-2x=x\).
Taking \(y=0\) gives closure under negation, and then under addition.
The image is a vector subspace over \(\mathbb F_3\).
Every affine line in it corresponds to three collinear projective points, since the third label on the projective line of any two is forced.
This contradicts [C977 v4, assertion 1](Yin_C_G0977_v4.md#statement).
Thus a larger line exists, and by transitivity one passes through every marked point, contributing at least five other points there.
This completes the proof for \(R=3\).

Finally, if \(G\) acts transitively on unordered pairs, the conjugates of any nontrivial partition separate every pair because the partition separates some pair.
All spanned lines have the same size, since the coordinate ranks are preserved.
Rank three is therefore impossible by the first assertion, so \(R\ge4\).
The second bound of (1) gives at least three ordinary lines through every point.
Hence all spanned lines are ordinary, and [the local test](Yin_C_G0977_v3.md#statement) excludes every stated coordinate difference, even for a family that does not contain all conjugates.

The argument permits a separating family of partitions when the rank is high and the local spaces contain no differences of individual coordinates.
It does not show that a shrinking record must give a nontrivial partition.

## Assessment history

### Decision labels

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:25 |
| status | proved |
| reason | I accept both results. The local actions give enough distinct values to reconstruct each identity of binary forms in the plane case. The incidence deficit rules out coexistence of three and four cells, and the ternary labels would realize every affine line if every spanned line had size three. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C977 v6 statement](#statement) | Both uniform assertions, separation by conjugates, primitivity, ranks, sizes, point counts and arbitrary families in the second assertion. |
| argument | [Incidence](#incidence) | Affine dimension, rank preservation, both bounds in (1), ordinary lines and minimum size. |
| argument | [Values](#values) | Quotient directions, regularity, both local actions and the uniform strict interpolation threshold. |
| argument | [Balance](#balance) | Equal degree, homogenization, mixed lines, all possible cell counts, (2) and the triple count. |
| argument | [Code](#code) | Translation, linear closure, converse line correspondence, larger lines at every point and the unordered pair argument. |
| dependency | [C977 v3 statement](Yin_C_G0977_v3.md#statement) | Record and family hypotheses, factors, transitivity, local rational spaces and the collinearity implication. |
| dependency | [C977 v3 evaluation](Yin_C_G0977_v3.md#evaluation) | Pencil ratio, removal of torsion and absolute bound on marked points of a line. |
| dependency | [C977 v1 statement](Yin_C_G0977_v1.md#statement) | Nontrivial partitions, the two choices of canonical sets and the block count. |
| dependency | [C977 v1 local actions](Yin_C_G0977_v1.md#local) | Supported cycles and sign changes in the kernel on canonical sets. |
| support | [C977 v1 limits](Yin_C_G0977_v1.md#limits) | Growth of the number of canonical sets in the presence of a nontrivial partition. |
| dependency | [C977 v1 degrees](Yin_C_G0977_v1.md#degrees) | Equal cell sizes within each partition. |
| dependency | [C345 v274 dichotomy](Yin_C_G0345_v274.md#statement) | Reciprocal units with distinct powers, independent inversions and canonical halves. |
| dependency | [C345 v274 lifts](Yin_C_G0345_v274.md#cycles) | Local alternating permutations on each half and double flips in the independent case. |
| support | [C345 v270 blocks](Yin_C_G0345_v270.md#statement) | Uniform growth of block sizes and separately supported alternating factors. |
| dependency | [C977 v4 statement](Yin_C_G0977_v4.md#statement) | Assertion 1 with field of order three and varying dimension. |
| dependency | [C977 v4 selection](Yin_C_G0977_v4.md#selection) | Affine selection and complex projection for the ternary case. |
| dependency | [C977 v4 ternary case](Yin_C_G0977_v4.md#three) | Normalized representatives, two projections and the contradiction with 81 distinct labels. |
| dependency | [KL26 degree theorem](../audits/literature/KL26/readme.md#degree) | Theorem 1.3 on p. 3 of v1, the proof on pp. 6–10 and 25–27 and applicability with affine dimension one less than rank. |
| support | [DSW14 comparison](../audits/literature/DSW14/readme.md#edition) | Definition 1.7 and Theorem 1.9 on pp. 4–5 of v1 at full coverage only. |
| review | [R2679](../audits/reviews/Yin_R_G2679_v1.md#finding) | Independent review of both assertions and the proof, the incidence estimate including its derivation, and the direct inputs with the ternary case only from C977 v4. |

## Current assessment

[Selected decision](#decision-labels)
