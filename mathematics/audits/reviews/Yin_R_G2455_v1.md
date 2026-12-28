---
author: Yin
---

# Independent review of integral column recovery and the binary tree construction

## Finding

At 2026-12-28T07:55 UTC I found no mathematical gap in the full statement and argument of [C958 v2](../../claims/Yin_C_G0958_v2.md#origin) at SHA-256 `8930C1B1B37EA8550FF1DDDB92F16B98D1103B3C32BA3EB2FF4DF72E86E18298`, before assessment.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development.
I formed and reported my initial findings from this candidate and the mathematical text of C958 v1 before consulting earlier decisions, review findings, the cited strategy test or the original paper.
I received no development dialogue, draft or author defense.
I then checked the relevant passages and bindings of R2452 against the selected decision and the mathematical text of C958 v1, whose preassessment hash agrees with that finding.

### Recovery and the two actions

Injectivity of \(Y^\top\) makes the feasible set of the rounding inequalities bounded.
Even at a vertex of a lower-dimensional feasible set the active normals must span, since a common null direction would allow a short segment in both directions.
The determinant condition therefore supplies an integral vertex, and subtracting twice that vertex from the lift realizes the lower bound \(w_Y\).
In any column basis of \(Y\), every column has coordinates in \(\{0,\pm1\}\) by replacement of one basis column.
The dual basis is integral, and each of its vectors attains the bound in its own residue class.

For every minimizer the excess \(f=w_Y-w_E\) dominates the square of its pairing with \(v\).
Since a dual basis detects \(v\ne0\), the nonnegative \(f\) has strictly positive mean.
The mean is half an integer and the count hypothesis bounds it by \(1/2\), forcing equality.
Character orthogonality gives the asserted signed multiplicities \(b_u\), bounded in absolute value by twice the mean.
Equality with \(b_u=1\) requires the character to be negative throughout the support of \(f\).
Two different positive classes would supply two columns independent modulo two and hence independent over the rationals.
In a basis extending them each dual vector annihilates at least one of the two, forcing \(f=0\) on the entire dual basis and contradicting \(v\ne0\).
The sum of the \(b_u\) is one, so exactly one equals one and the others vanish.

In a column basis containing a column \(y\) in the excess class, testing against the dual basis forces all coordinates of \(v\) off that position to vanish and bounds the remaining nonzero integral coordinate by one in absolute value.
Thus \(v=\pm y\) is primitive and the residue multiplicities agree after adjoining \(v\).
For any minimizing vector, equality of the parity lower bound with the full sum of squares forces equality term by term.
Testing a dual basis now kills every column of residue zero and identifies each other column up to sign by its residue, including repeated occurrences.
This also covers \(d=1\), zero columns and deficient rank of the remaining \(E\).

An integral isometry has determinant \(\pm1\), so its transpose preserves the count of nonzero residues.
Separating a nonzero image column gives the count hypothesis with equality because nonzero columns of \(Y\) are primitive.
Zero labels may be fixed, and on exchanged lines equal multiplicities and the square of the isometry give pairs with consistent signs.
If \(Z\) is unimodular, its full-rank sublist \(E\) is too, so both signed actions follow.
For grounded incidence matrices expansion along a sparse column or a vanishing sum of rows proves the minor condition, and connectedness gives full rank.
For the other reduction, the switch preserves the number of labels and every column of \(E\) counts toward \(n(E)\) under either stated hypothesis.
Consequently the recovered nonzero list exhausts all labels when \(v\ne0\).
For \(v=0\) both maps preserve \(H\), excluding exterior eigenvalues.

### Tree construction and obstruction

For every \(k\ge2\) the coloring gives at most two incident edges of each color at every vertex and leaves a free input at the root.
The blue paths can be closed using exactly their vacant positions, including two distinct positions for a loop.
Each edge correction preserves the sum of its paired parameters.
For either color its contribution to \(p+q-u-w\) is \(-a\) at the parent and \(a\) at the child.
The initial difference is \(-1\) away from the root and \(m-1\) at the root, so the subtree recursion gives zero everywhere.
Multiplication by the prescribed half Hadamard matrix gives the displayed output, with even numerators because \(p-q\equiv u-w\equiv r-t\pmod2\).
The three forbidden equations exclude at most three choices of \(t\), and all vertical columns are nonzero.
The distinguished occurrence can have the last global label while keeping its position in the ordered root block.

Deleting it leaves \(2m-1\) columns with first entry one and second entries summing to zero.
Negation on red pairs and reflection on blue pairs give involutions of occurrences, with unused zero parameters fixed on the input side and vertical columns fixed with negative sign.
The unchanged \(e\) and any column of first entry one give a lattice basis on either side.
Orthogonality of all disjoint changes gives \(YY^\top=H+vv^\top\).
The sum of squared edge values is bounded by \(2^{2k}\sum_{j=1}^{k-1}2^{-j}<2^{2k}\).
The initial values of \(p,q,u,w\) have squared sum \(m^2+m\) over all vertices.
Since each edge affects just two positions, the same \(O(m^2)\) bound holds after the corrections and extends to \(r^2+t^2\) by \(1\le t\le4\) and \(r=u-w-t\).
The unchanged \(mke\) contributes \(m^2k^2\), which proves the asserted asymptotic and \(h\to0\).

For a hypothetical common list the exceptional cycle starts with \(\pm(1,1-m)^\top\).
Each ordinary transition adds the first coordinate to the second up to an overall sign, so return after \(L\) ordinary occurrences requires \(1-m+L=m\).
These distinct labels alone contribute \(2\sum_{j=1}^{m-1}j^2=n(n^2-1)/12\) to \(H_{22}\).
This grows as \(2m^3/3\), whereas \(s=o(m^3)\) since \(k^2/m\to0\).
The contradiction holds for all sufficiently large \(k\), for real columns as well, and both sides scale by \(b^2\) for any nonzero real scale \(b\).
The cycle argument uses no positive-measure quotient from C958 v1.
Here \(ST\) is the upper triangular shear with off-diagonal entry one, hence has measure zero and fixes the first coordinate axis as do both involutions.

### Other second involutions

In the stated integral basis for any \(d\ge2\), invariance under \(S\) kills the off-diagonal blocks of \(H\).
For every integral involution \(T\) preserving \(K\), Cauchy–Schwarz in that metric gives \(a^2\le K_{11}(K^{-1})_{11}\).
The two factors are \(n(1+\alpha)\) and \((1+\beta)/(n(1+\alpha+\beta))\) by the rank-one inverse formula, so the bound is \(1+\alpha\beta/(1+\alpha+\beta)\).
The span of \(e_1,Te_1\) is invariant under \(T\) by involutivity and contains the image of \(S+I\), so \(ST\) induces \(-T\) on the quotient.
On a line only signs occur, and in dimension two the displayed images give trace \(2a\) and determinant one.
For \(a=0,\pm1\) all roots have modulus one, including repeated roots.
An exterior eigenvalue therefore needs \(a^2\ge4\) by integrality.
Either zero parameter makes the bound one, and for positive parameters the fraction is strictly below both parameters, forcing \(\alpha,\beta>3\).
The tree has \(\alpha=1/n\) for every \(k\ge2\), so changing only \(T\) cannot work.

### Sources and limits

The cited comparisons agree with the inspected passages.
In Su and Wagner's arXiv:0908.4071v2, Lemma 16 starts with a totally unimodular matrix containing an identity submatrix and a weakly unimodular matrix of equal Gram form.
The proof of Theorem 1 recovers the nonzero row supports after choosing bases, and Corollary 17 treats isometry of integer cut lattices of regular matroids up to deletion of loops.
The local argument works in fixed coordinates and replaces the second minor hypothesis by an explicit count of nonzero residues.
The comparison supplies no proof step.
I checked the cited edition and passages without auditing the external proofs, consulting the journal text or making a priority search.
I did not reconstruct draft history or recheck unrelated results of C958 v1.
This review covers the intermediate Claim only and leaves the existence of arbitrarily small positive measures open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0958_v2.md#origin) | Same lattice, two lists, cost and requirement of positive measure. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0958_v2.md#minima) | Full recovery assertion and proof for all ranks of the remaining list, including multiplicities and primitivity. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0958_v2.md#consequences) | Integral isometries, involutions on labels, graph example, both reductions and zero functional. |
| [Finding](#finding) | [Tree](../../claims/Yin_C_G0958_v2.md#tree) | All blocks, tree assignments and lattice assertions for every \(k\ge2\), asymptotics, obstruction for sufficiently large \(k\), real scaling and zero measure. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0958_v2.md#limit) | Every integral second involution in the specified splitting in all dimensions \(d\ge2\) and all tree parameters. |
| [Finding](#finding) | [C958 v1 setup](../../claims/Yin_C_G0958_v1.md#statement) | Two preserved forms, integral lattice, measure and exterior eigenvalues. |
| [Finding](#finding) | [C958 v1 cost](../../claims/Yin_C_G0958_v1.md#bound) | Rank-one upper bound and the need for positive measure separately. |
| [Finding](#finding) | [C958 v1 two lists](../../claims/Yin_C_G0958_v1.md#test) | Orthogonal block, parity, signed actions and common lattice. |
| [Finding](#finding) | [C958 v1 common list](../../claims/Yin_C_G0958_v1.md#columns) | Labelled cycles and the positive-measure restriction on the quotient argument. |
| [Finding](#finding) | [C958 v1 graph](../../claims/Yin_C_G0958_v1.md#collisions) | Grounded incidence minors and connectedness only. |
| [Finding](#finding) | [C958 v1 sign](../../claims/Yin_C_G0958_v1.md#sign) | Vanishing at one for common fixed vectors. |
| [Finding](#finding) | [C958 v1 decision](../../claims/Yin_C_G0958_v1.md#decision-square-cost) | Selection of the relevant arguments and independent review. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Earlier independent coverage of the cited C958 v1 interfaces and their exact bindings. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Positive total logarithmic measure over integer polynomials. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Cited participation decision only. |
| [Finding](#finding) | [Two-list question](../../strategies/Yin_S_G0040.md#tests) | Scope of the proposed switch and exterior spectrum test. |
| [Finding](#finding) | [SW10 edition](../literature/SW10/readme.md#edition) | Cited arXiv version, locators and comparison only. |
| [Finding](#finding) | [SW10 p. 1](../../literature/pdf/SW10--arxiv-v2.pdf#page=1) | Authors, title and second arXiv version dated 10 June 2010. |
| [Finding](#finding) | [SW10 p. 3](../../literature/pdf/SW10--arxiv-v2.pdf#page=3) | Section 2.1 definitions of total and weak unimodularity. |
| [Finding](#finding) | [SW10 pp. 11–14](../../literature/pdf/SW10--arxiv-v2.pdf#page=11) | Lemma 16 and the role of support reconstruction in the proof of Theorem 1. |
| [Finding](#finding) | [SW10 p. 14](../../literature/pdf/SW10--arxiv-v2.pdf#page=14) | Section 5.1, Corollary 17 on cuts and deletion of loops. |
