---
author: Yin
---

# Linear conditions at one canonical set of roots

<a id="statement"></a>
## Detecting collinearity of three factors

On 29 December 2026 UTC I investigated [the constraints on a single record](../strategies/Yin_S_G0057.md#relative) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A relation between products of many factors has a useful consequence on the roots of any one factor.
Combining these consequences from different partitions can force relations between the factors themselves.

Use [the record partitions of C977 v1](Yin_C_G0977_v1.md#statement) along any sequence of strict records \(P\) of positive logarithmic Mahler measure tending to zero.
Write \(d=\deg P,\ k=\overline{\mathbb Q},\ E=\mathbb Q(\mu_\infty)\), and let \(G\) be the Galois group of the splitting field of \(P\) over \(\mathbb Q\).
Use the canonical sets \(B_i\) of that statement, one per block of inverse pairs in the independent inversion case and one per oriented half in the other case.
Write \(\Omega\) for the transitive \(G\)-set indexing them, \(t=|\Omega|,\ L=d/t\to\infty\), and put
\[
                        f_i(z)=\prod_{\alpha\in B_i}(z-\alpha).
\]
Treat these monic polynomials as distinct projective points in the space of polynomials of degree at most \(L\) over \(k\).

Consider a nonempty family \(\mathcal F\) of nontrivial partitions as in C977 v1.
Their [equal degrees](Yin_C_G0977_v1.md#degrees) and [size restrictions](Yin_C_G0977_v1.md#limits) give \(t\to\infty\), and each partition \(\Pi\) has \(3\le n<N\) cells of size \(t/n\) in \(\Omega\).
Here \(N\ge4\) is a fixed absolute threshold as in [C976 v7](Yin_C_G0976_v7.md#statement), increased if necessary.
For each \(\Pi\) the rows \(F_C=\prod_{i\in C} f_i\) over its cells \(C\) span a space of dimension two.
All conclusions hold on a tail uniformly in the choices of families.

For \(j\in\Omega\) let \(A_j\) be the rational space of vectors on \(\Omega\) with sum zero and coordinate at \(j\) zero.
In \(A_j\) let
\[
   V_j=\operatorname{span}_{\mathbb Q}
        \{\mathbf1_C-\mathbf1_{C'}:\ C,C'\in\Pi,\ \Pi\in\mathcal F,\
                                            j\notin C\cup C'\}.
\]
Thus each generator uses two cells of the same partition.
With coordinate vectors \(e_i\) we have
\[
        \boxed{\quad e_i-e_l\in V_j,\quad i\ne l
                \quad\Longrightarrow\quad
            f_j,\ f_i,\ f_l\ \text{are collinear}.\quad}              \tag{1}
\]
No projective line contains \(N\) of the \(f_i\).
In particular each equivalence class on \(\Omega\setminus\{j\}\) under \(i\sim l\) if \(e_i-e_l\in V_j\) has at most \(N-2\) elements.

<a id="evaluation"></a>
## Removing roots of unity from the value ratios

Fix \(j\) and a generator of \(V_j\) with \(C\ne C'\).
The cell \(D\) containing \(j\) gives a third row in the same pencil.
There is a relation between \(F_C,F_{C'},F_D\) with all three coefficients nonzero, since distinct rows are coprime of positive degree.
Therefore \(F_C/F_{C'}\) has a common finite nonzero value at all roots in \(B_j\).
If \(e_i-e_l\in V_j\), clear denominators and multiply these identities, allowing negative integral powers.
For \(h=f_i/f_l\) this gives a positive integer \(a\) such that \(h^a\) is constant and nonzero on \(B_j\).
The integer need not be bounded.

Let \(H\) be the kernel of the action of \(G\) on \(\Omega\).
Its second derived subgroup \(H''\) still acts transitively on \(B_j\).
In fact the [local actions of C977 v1](Yin_C_G0977_v1.md#local) and [lifts in C345 v274](Yin_C_G0345_v274.md#cycles) give all three-cycles on the underlying block of \(b\) pair labels in the image of \(H\).
Here \(b\to\infty\), and in the oriented case the action preserves the two halves.
Whenever such an image contains all three-cycles it contains a double transposition reversing a given three-cycle, by using two spare labels and expressing the double transposition as a product of three-cycles.
Commuting the reversing permutation with that cycle gives the cycle itself.
The images of \(H'\) and \(H''\) therefore still contain all three-cycles.
In the independent inversion case \(H\) also contains every double flip within the block by [C345 v274](Yin_C_G0345_v274.md#statement).
Commuting a flip of two pairs with a lift taking one label to a third and fixing the other gives the flip of the changed pair and its image.
Thus both derived subgroups contain all double flips as well.
These actions prove the transitivity in either case.

Fix \(\alpha\in B_j\).
All \(h(g\alpha)/h(\alpha)\) for \(g\in H\) are roots of unity in the splitting field.
The subgroup \(H'\) fixes them, since on the powers of any root of unity the automorphisms act through an abelian group.
Also \(H\) fixes \(h\) coefficientwise.
It follows that \(g\mapsto h(g\alpha)/h(\alpha)\) on \(H'\) is a homomorphism, so is trivial on \(H''\).
By transitivity \(h\) itself has a common value \(c\) on \(B_j\).
Now \(f_i-c f_l\) vanishes there and is nonzero of degree at most \(L\).
Comparison of leading coefficients gives \(f_i-c f_l=(1-c)f_j\), proving (1).

Suppose a projective line contains at least \(N\) of the \(f_i\).
Any two of these are coprime, and the sum of the [Mahler heights](Yin_C_G0975_v2.md#height) of all the chosen ones is at most \(m(P)\) by the [primitive root formula](Yin_C_G0972_v7.md#inputs).
As in [the bound on rows](Yin_C_G0977_v1.md#limits), C976 v7 gives a pencil spanned by \(1+\xi z^{2v},z^v\) with \(v>0\), since the least exponent is zero.
If \(v>1\), even one such \(f_i\) has distinct roots with the same \(v\)-th power, impossible for \(P\).
For \(v=1\) its degree is at most two, also impossible.
For any equivalence class the line through \(f_j\) and one member contains the whole class by (1).
This gives the bound \(N-2\).

<a id="relative"></a>
## Orbits and the field of roots of unity

For each partition, every cell has orbit size tending to infinity even under the image in \(G\) of \(\operatorname{Gal}(k/E)\).
Indeed the row has precisely the same stabilizer as the cell, since it is monic with the indicated root set.
Its line has degree over \(E\) equal to this orbit size by [finite Galois correspondence](../audits/literature/Mil22/readme.md#finite-splitting-field) applied to the splitting field over \(E\).
Homogenize all rows to their common degree \(d/n>2\).
Any two of them define a rational map of this degree because they are coprime with no common zero at infinity.
Writing the product of the rows as the corresponding product of linear forms in those two rows gives a [one-stage tower](Yin_C_G0976_v10.md#statement) for \(P\), with \(n\ge3\) distinct directions.
The [exclusion of a single line of bounded relative degree](Yin_C_G0976_v10.md#one) proves the assertion.
The dimension of the \(k\)-span of all the conjugates over \(E\) of the rows of this partition must also tend to infinity.
Otherwise [C977 v2, (2)](Yin_C_G0977_v2.md#count) would bound the orbit of the ordered factorization since \(n<N\).

<a id="stabilizer"></a>
## Size and action of the space of relations

Suppose now that \(\mathcal F\) is \(G\)-invariant.
Write \(r=\dim(A_j/V_j)\), independent of \(j\) by transitivity.
Every orbit \(O\) of the point stabilizer \(G_j\) on \(\Omega\setminus\{j\}\) satisfies
\[
                        |O|\le (N-2)3^{r^2}.                         \tag{2}
\]
Indeed the images in this quotient of the vectors
\[
                   e_i-\frac1{t-1}\sum_{l\ne j} e_l,\qquad i\ne j,
\]
have fibers of size at most \(N-2\).
They are permuted through a finite subgroup of \(\operatorname{GL}_r(\mathbb Q)\).
This subgroup preserves a full lattice obtained by summing the images of a coordinate lattice, since all denominators have a common multiple.
In a basis of this lattice reduction modulo three is injective on the subgroup.
Otherwise the kernel contains an element \(I+3^h M\) of prime order \(p\) with \(h\ge1\) and \(M\) integral and nonzero modulo three.
In the binomial expansion of its \(p\)-th power minus \(I\) the linear term \(p3^h M\) is nonzero modulo \(3^{h+1}\) for \(p\ne3\), or modulo \(3^{h+2}\) for \(p=3\), while every higher term vanishes in the respective modulus.
This proves injectivity and hence (2), including the trivial representation when \(r=0\).

In particular \(G_j\) cannot be transitive on unordered pairs in \(\Omega\setminus\{j\}\).
In that case the orthogonal projection onto \(V_j\) on the real coordinates away from \(j\) would have constant diagonal and constant off-diagonal entries by invariance and symmetry.
Transitivity on points here follows from transitivity on unordered pairs since \(t-1\ge3\).
Thus the projection is scalar on the zero-sum subspace.
It has positive rank there since \(n\ge3\), forcing \(r=0\) in contradiction with (2) as \(t\to\infty\).

If \(G\) acts doubly transitively on \(\Omega\), then for every \(n\) occurring in \(\mathcal F\) one has
\[
           \sqrt{\log_3((t-1)/(N-2))}
                    \ \le\ r\ \le\ \frac{t-1}{n-1}-1 .               \tag{3}
\]
The lower bound follows from (2).
For the upper bound, choose a partition with \(n\) cells and average uniformly over its translates.
For each translate take the orthogonal projection on the span of all cell differences, of rank \(n-1\).
The average is scalar on the zero-sum space by the same symmetry argument, with scalar \((n-1)/(t-1)\) by the trace.
For each translate the projection dominates as a quadratic form the projection onto the span of the differences avoiding \(j\), of rank \(n-2\).
The latter range lies in \(V_j\) after extending scalars.
Taking traces on this space and averaging gives
\[
                        n-2\le (t-2-r)\frac{n-1}{t-1},
\]
as required.
The estimates still allow unbounded \(t\) and a proper space of differences with no coordinate identifications.

## Assessment history

### Decision local

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:04 |
| status | proved |
| reason | I accept the statements including the orbit and dimension bounds. Taking two derived subgroups removes the torsion ambiguity without bounding the exponent. The direct prime-order computation proves the congruence assertion without the incorrect norm sentence identified in the source comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C977 v3 statement](#statement) | All tail and family quantifiers, canonical sets, rational differences, (1), line and class bounds, relative orbits, span growth and the stabilizer results (2)–(3). |
| argument | [Evaluation](#evaluation) | Denominator clearing, both derived actions, removal of torsion, leading coefficient and all exceptional pencils. |
| argument | [Relative orbits](#relative) | Every cell over the cyclotomic field, homogeneous tower, relative orbit and span growth. |
| argument | [Stabilizer action](#stabilizer) | Invariance, lattice, (2), unordered pairs, both inequalities in (3) for each row count and numerical limits. |
| dependency | [C977 v1 statement](Yin_C_G0977_v1.md#statement) | Strict records, nontrivial partitions, sizes and transitivity of the canonical sets. |
| dependency | [Local actions](Yin_C_G0977_v1.md#local) | Supported permutations and transitivity in both cases. |
| dependency | [Sizes and limits](Yin_C_G0977_v1.md#limits) | Absolute row count, growing number of sets and comparison with the exceptional pencil argument. |
| dependency | [Equal degrees](Yin_C_G0977_v1.md#degrees) | Equal degree for every partition on the record tail. |
| support | [C933 v35 records](Yin_C_G0933_v35.md#records) | Strict minimum in (9), degree growth, units and the norm descent. |
| dependency | [C901 v163 powers](Yin_C_G0901_v163.md#rows) | Reciprocity and distinct positive powers of distinct conjugates. |
| dependency | [C345 v270 blocks](Yin_C_G0345_v270.md#statement) | Uniform growth of block sizes and single-block alternating factors. |
| support | [Block action](Yin_C_G0345_v270.md#partition) | Canonical block partition and independently supported alternating permutations. |
| dependency | [C345 v274 dichotomy](Yin_C_G0345_v274.md#statement) | Reciprocal units without torsion quotients, double flips and oriented halves. |
| dependency | [Cycle lifts](Yin_C_G0345_v274.md#cycles) | Localization on three pairs and preservation of the intrinsic selections. |
| support | [C904 v285 height](Yin_C_G0904_v285.md#statement) | Formula (1) in one variable with natural logarithms and normalized local weights. |
| dependency | [C975 v2 line heights](Yin_C_G0975_v2.md#height) | Formula (2) with actual degrees and all finite root heights. |
| dependency | [C972 v7 primitive formula](Yin_C_G0972_v7.md#inputs) | Total root height of the monic integer record. |
| dependency | [C976 v7 pencil](Yin_C_G0976_v7.md#statement) | Absolute mean threshold and Laurent form, including zero parameter and negative step. |
| dependency | [C976 v10 tower](Yin_C_G0976_v10.md#statement) | The two smallness assumptions with a single copy and a single stage. |
| dependency | [One line](Yin_C_G0976_v10.md#one) | Minimum relative field degree for all lines when the map degree exceeds two and at least three directions occur. |
| dependency | [C977 v2 count](Yin_C_G0977_v2.md#count) | Affine branching bound (2) applied to ordered conjugate factorizations over the smaller Galois group. |
| dependency | [Mil22 edition](../audits/literature/Mil22/readme.md#editions) | Kea Books 2022 and the printed to PDF page correspondence for Theorems 3.17(b) and 6.6. |
| dependency | [Mil22 splitting fields](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite Galois extension in characteristic zero, applied over the cyclotomic field. |
| support | [C345 v67 comparison](Yin_C_G0345_v67.md#field) | Prime-order congruence kernel argument only. |
| support | [C345 v264 comparison](Yin_C_G0345_v264.md#block) | Finite integral group bound only. |
| support | [Con26c reduction](../audits/literature/Con26c/Yin_U002.md#reduction) | Attribution and scope of the norm correction for reduction at three, checked against pp. 4–5 and 9. |
| review | [R2676](../audits/reviews/Yin_R_G2676_v1.md#finding) | Independent review of all statements and proofs, the Milne interfaces and the scope of the comparison with Conrad. |

## Current assessment

[Selected decision](#decision-local)
