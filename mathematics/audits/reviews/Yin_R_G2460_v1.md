---
author: Yin
---

# Independent review of the resistance bound for incidence columns

## Finding

At 2026-12-28T08:11 UTC I found no mathematical gap in the full statement and proof of [C958 v4](../../claims/Yin_C_G0958_v4.md#statement), including the extension to integral isometries that are involutions.
The working file before assessment had SHA-256 `092CA8CEA416724E1BC9E26B27D905CAF051CD7193D61024D1AA99B14E7AEE4E`.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development.
I formed and reported my initial findings from the candidate and the mathematical inputs of C958 v1 and v2 before consulting prior assessments, reviews, the cited strategy test or the source record.
I received no draft, development discussion or author defense.
I then checked the two selected decisions and the relevant findings and bindings in R2452 and R2455.
The mathematical texts before the appended assessments match the hashes in those reviews.

### The two graph presentations

Grounding one vertex kills the constant kernel of the potential differences, so connectedness gives full row rank and \(H>0\).
The solution of \(Hu=v\) for unit current has voltage drop \(v^\top u=h\).
Every square minor of either list lies in \(\{0,\pm1\}\) by expansion along a column with at most one nonzero entry or by the zero sum of all rows when every column has two nonzero entries.
This tolerates parallel edges and either orientation.
If the extra incidence vanishes, both maps preserve \(H\) and there is no exterior eigenvalue.

For either unimodular list \(Y\), an integral isometry acts under transpose by an invertible map modulo two, preserving the number of columns nonzero modulo two.
Each nonzero column extends to a unimodular basis and hence has nonzero residue.
Splitting off one nonzero image column therefore meets the count condition in C958 v2 with equality, even if the remaining columns lose rank.
The recovery argument uses the dual basis minimizers to detect that column up to sign and then every other residue class with its multiplicity.
Thus the signed permutations are available separately for \(E\) and \([E\ v]\), with zero labels fixed and repeated labels paired on exchanged lines.
There is no need to realize either permutation by a vertex map.

### The quotient and its ordered edges

Cutting the cycle at the extra occurrence leaves exactly \(N\) transitions governed by \((ST)^\top\).
A common power fixes the columns in every other cycle, so all eigenvalues on their invariant rational span \(W\) are roots of unity.
Positive logarithmic measure therefore gives an exterior eigenvalue in the quotient and \(r>0\).
The quotient lattice is free since \(\mathbb Z^d\cap W\) is saturated, and the induced map \(C\) is unimodular.
The original columns span before contraction, so the first \(N\) orbit vectors span afterwards.
A first dependence before reaching rank \(r\) would make the preceding span invariant, proving \(N\ge r\) and cyclicity.
An equality up to sign between any two orbit vectors, even beyond \(N\), gives a positive power fixing this basis by invertibility and commutation.
This contradicts the exterior eigenvalue and also rules out a zero vector.

Restoring the deleted coordinate identifies the original space with the space of vectors of sum zero.
Component sums map it onto the analogous space on the components, since differences of representatives give all component differences.
Path sums inside each component give exactly the kernel \(W\), including the zero contribution of an isolated vertex.
There are consequently \(r+1\) components.
The first \(N+1\) orbit vectors give precisely \(N+1\) distinct unoriented edges there, since a loop would vanish and parallel edges would agree up to sign.

### Images of stars

For \(B\) and for each \(B-x\), deleting a further vertex leaves a connected graph.
Any two incident edges therefore lie on a common simple cycle, including in the three-vertex case of \(B-x\).
The cycle dependence is minimal by leaf elimination on a proper subset, and injectivity preserves this property.
If the image cycle edges lay in distinct components, restriction to one component would give a proper nonempty dependence.
Chaining incident edges proves connectedness on the used vertices in each image.

The respective incidence ranks \(b-1,b-2\) now force \(b,b-1\) used vertices.
An edge at \(x\) lies outside the span of \(B-x\), so its image must use the single omitted vertex \(x'\).
All other edges avoid \(x'\).
Deleting the neighbors of a vertex of degree at most two would isolate it with another vertex still present, so the stars are distinct.
The correspondence \(x\mapsto x'\) is consequently bijective onto the used vertices.
For any distinct \(u,w\), membership in the spans of \(B-x\) for \(x\ne u,w\) restricts the image difference to \(u',w'\).
On a simple path from \(u\) to \(w\) only the first edge contributes at \(u'\), fixing that coefficient to \(\pm1\).
The zero sum fixes the opposite coefficient, which proves the required signed assertion for every pair.

### Induction and strict inequality

Fix any subgraph of order \(n\ge4\) with an edge and let \(j\le N\) be its last index.
For every \(m>N\) and every surviving edge \(i<j\), one has \(0\le m-j+i<m\).
The restriction of \(C^{m-j}\) to the zero-sum subspace on these vertices is injective into the ambient quotient.
It need not preserve that subspace.
If the graph after deletion were three-connected, the preceding assertion would therefore force \(y_m\) to be a coordinate difference by induction starting with \(m=N+1\).
Finiteness contradicts the pairwise distinct orbit.

The separating set can be empty for a disconnected remainder.
Including its \(k\le2\) vertices on both sides only overcounts possible edges there, and both orders are strictly smaller than \(n\).
For orders at least three, \(1+f(n_1)+f(n_2)=4(n+k-4)-1\le f(n)\).
Otherwise \(f(n)-f(n-1)=4\) for every \(n\ge4\), exactly absorbing the removed edge and the allowance of three for the smaller side.
Simplicity covers \(1\le n\le3\), and edgeless graphs satisfy the bound directly.
Thus \(N+1\le f(r+1)<4r\), including \(f(2)=3\) for \(r=1\).

Lifting quotient functionals restricts the maximum defining \(h\), giving \(u_N\le h\) in C958 v1.
The identity \(G_{n+1}=CG_nC^\top+y_0y_0^\top\) makes the subsequent determinant ratios nonincreasing by inversion.
In the doubled Gram sum the second block normalized by \(G_N^{-1/2}\) has positive eigenvalues of product one since \(|\det C|=1\).
Multiplying \(1+t\ge2\sqrt t\) gives \(2^r\le D_{2N}/D_N\le(1+h)^N\).
Hence \(h>0\) and \(\log(1+h)\ge(r/N)\log 2>(\log 2)/4\).
At or below the stated threshold the monic characteristic polynomial has no exterior root, and \(|\det ST|=1\) forces spectral radius one.
The bound excludes positive measure with \(h\to0\) in this graph class even when the dimension varies.

### Comparison, attribution and limits

In the power comparison of C958 v1, the graph minors give \(\Delta=1\).
For any prime \(p\) and positive integers \(a,j\), the conditions \(p^j>2\) and \(ap^j\le N/r\) suffice to force a new coincidence between exponents \(a\) and \(ap^j\).
Without such a coincidence the full powers retain the multiplicities of the minimal polynomial at exponent \(a\), and the congruence modulo \(p^j\) forces equality by the coefficient bound, contradicting distinct spectral radii.
The present argument imposes no condition on these coincidences.

I checked the Kel88 bibliographic entry against the recorded inspection of the English translation in §3, printed pages 239–240.
The recognition of vertex stars in the three-connected case supplies the attribution to Whitney's theorem.
The local proof establishes the signed conclusion directly.
I reused the edition note and did not retrieve the restricted PDF, recheck the original papers or audit the external proof.
I checked only the cited uses of the earlier results and did not reconstruct development history.
This intermediate review gives no conclusion for general unimodular lists or for the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0958_v4.md#statement) | All connected finite graphs on at least two vertices, parallel edges, both involution hypotheses, resistance, strict bound and endpoint. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0958_v4.md#contraction) | Full cyclic quotient, component sums, simplicity and distinctness on the infinite orbit. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0958_v4.md#rigidity) | All injective maps as stated, all orders at least four, connectivity of the images, stars and signs for every missing pair. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0958_v4.md#length) | Every subgraph, every subsequent orbit index, both separator cases, strict length bound and sequence consequence. |
| [Finding](#finding) | [C958 v1 conventions](../../claims/Yin_C_G0958_v1.md#statement) | Product, forms, logarithmic measure, cost and exterior spectrum. |
| [Finding](#finding) | [C958 v1 Gram comparison](../../claims/Yin_C_G0958_v1.md#chain) | Rank-one update and monotonicity of the ratios only. |
| [Finding](#finding) | [C958 v1 quotient](../../claims/Yin_C_G0958_v1.md#columns) | Labelled cycles, integral automorphism, cyclic basis and positive measure. |
| [Finding](#finding) | [C958 v1 length](../../claims/Yin_C_G0958_v1.md#length) | Functional maximum and doubled determinant in (5). |
| [Finding](#finding) | [C958 v1 minors](../../claims/Yin_C_G0958_v1.md#minors) | Basis determinant and coefficient bound (7) for the comparison. |
| [Finding](#finding) | [C958 v1 graph and powers](../../claims/Yin_C_G0958_v1.md#collisions) | Grounded incidence rank, minors, voltage drop and comparison with (8) and (9). |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full power congruence (3) used in that comparison only. |
| [Finding](#finding) | [C958 v1 decision](../../claims/Yin_C_G0958_v1.md#decision-square-cost) | Selection of the cited arguments and review. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Independent coverage and bindings for the quotient, determinant, graph and power comparisons. |
| [Finding](#finding) | [C958 v2 recovery](../../claims/Yin_C_G0958_v2.md#minima) | Column identification for the transpose image, including a possible rank drop after removing a column. |
| [Finding](#finding) | [C958 v2 isometries](../../claims/Yin_C_G0958_v2.md#consequences) | Signed actions for both unimodular incidence lists with labelled repetitions. |
| [Finding](#finding) | [C958 v2 decision](../../claims/Yin_C_G0958_v2.md#decision-different-lists) | Selection of the recovery argument and review. |
| [Finding](#finding) | [R2455](Yin_R_G2455_v1.md#finding) | Independent coverage and bindings for recovery and integral isometries. |
| [Finding](#finding) | [Kel88 edition](../literature/Kel88/readme.md#edition) | Recorded English translation, pages 239–240, and vertex star attribution only. |
| [Finding](#finding) | [Question](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope of the unrestricted question. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Cited continuation only. |
| [Finding](#finding) | [Common list](../../strategies/Yin_S_G0040.md#tests) | Scope of the common list and length test only. |
