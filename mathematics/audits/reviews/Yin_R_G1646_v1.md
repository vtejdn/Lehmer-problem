---
author: Yin
---

# Simultaneous evaluation lattices and the choice of a projection

<a id="finding"></a>
## Independent whole-proof finding for C926 v22

At 2026-12-13T04:48 UTC I completed the mathematical examination for Yin of the [fixed candidate](../../claims/Yin_C_G0926_v22.md#statement), lines 1–145, SHA-256 `FC5BA6DB66D48E746C8D1FF8AAA60FBF87B6C2A46709AE0F949031E89332E47A`.
I was the independent reviewing agent and took no part in proof development.
I received the fixed text and review brief without proposer discussion, development dialogue or defense.
I formed my findings from the statement, proofs and necessary mathematical inputs before consulting the earlier project review findings on those inputs.

**I recommend adoption of the whole mathematical argument at its stated scope.**
I found no proof gap, circular premise or loss in the constants of (1)–(3) or either application.
The index identity has a prior source missing from the candidate, identified below.
This finding makes no adoption decision and gives no completion verdict for Lehmer's problem.

### Index, rank and saturation

Distinct monic irreducibles are pairwise coprime over \(\mathbb Q\) and separable there.
For \(F_S=\prod_{i\in S}P_i\), any common kernel polynomial is divisible by \(F_S\) over \(\mathbb Q\), hence over \(\mathbb Z\) by division by the monic \(F_S\).
Thus the evaluations of \(1,z,\ldots,z^{d|S|-1}\) form an integral basis when \(S\ne\varnothing\).
Write \(V\) for the full Vandermonde and \(V_i\) for the separate root evaluation matrices.
Then \(V=\operatorname{diag}(V_i)C\) for the integral matrix \(C\) of these columns in the separate power bases.
The ratio \(\det V/\prod_i\det V_i=\det C\) cancels all within-block differences and retains each cross-block pair once.
With the [monic resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions), its absolute value is \(\exp R(S)\).
This computes an integral index even for complex roots, with no squaring or extra metric factor.
The ambient volume is one by orthogonality and the individual normalizations.

For a full sublattice \(L\) of the stated direct sum, put \(L_S=\pi_S L\) and \(V_J=\bigoplus_{i\in J}(O_i\otimes\mathbb Q)\).
Finite index gives \(L_S\) rank \(d|S|\) and rational span \(V_S\).
For \(J\subseteq S\) the sequence
\[
  0\longrightarrow L_S\cap V_J\longrightarrow L_S
      \xrightarrow{\ \pi_{S\setminus J}\ } L_{S\setminus J}
      \longrightarrow 0
\]
is exact by composition of projections.
The kernel has rank \(d|J|\), spans \(V_J\) over \(\mathbb Q\) and is saturated in \(L_S\) since the image is torsion-free.
Saturation in the ambient orders would be unjustified.
The real kernel is the full coordinate space on \(J\), so the image carries exactly the orthogonal quotient metric.
A kernel basis and lifts of an image basis give a block triangular volume determinant, yielding \(l(S)-l(S\setminus J)\) for the kernel log volume.
This includes \(J=\varnothing,S\) with the zero lattice of volume one.
For \(L=\Lambda\), every common polynomial on \(S\) extends by evaluating it on the other orders, so \(L_S=\Lambda_S\) and \(l(S)=R(S)\), proving (3).
For instance, take \(P_a=z^2-az+1\) for \(a=3,5,9\), irreducible by their nonsquare discriminants.
The pairwise absolute resultants are \((a-b)^2\) since the difference is a multiple of \(z\) and the root product is one.
Thus (3) gives slopes \(\log 12\) and \(\log 8\) on the first and second axes, confirming that the invariant sums can have different slopes.

### The simultaneous slope input

I checked [C926 v1, (1)](../../claims/Yin_C_G0926_v1.md#statement) for a possibly reducible automorphism.
At fixed rank bounded integral basis wedges give finitely many rational spans, and saturation minimizes covolume in a span.
Projection after quotienting by the intersection contracts volume, and saturating the sum decreases it weakly.
This gives submodularity of log covolume.
Subtracting a multiple of dimension preserves it, so a supporting line exposing a vertex has a unique primitive minimizer by closure under sums and intersections.
Comparing two such minimizers with their intersection and sum gives nesting in increasing slope order.
Lifting sublattices of each successive quotient to the corresponding segment gives semistability.
For a semistable piece of slope \(\lambda\), subtracting the primitive kernel bound from its log volume bounds a rank-\(a\) quotient above by \(a\lambda\) in logarithms.
Extension of saturated bases and duality with the quotient by the annihilator therefore bound nonzero decomposable integral wedges below by \(e^{a\lambda}\) in the piece and \(e^{-a\lambda}\) in its dual.

In the [two-flag argument](../../claims/Yin_C_G0926_v1.md#crossings) the successive intersection rectangles split over \(\mathbb Q\) since the two preceding rectangles intersect in their common smaller rectangle.
The resulting permutation has \(r_h=\dim V_h-\dim(V_h\cap T^{-1}V_h)\) positions going up across cut \(h\), here using v1's flag notation.
A position from block \(u\) to \(v>u\) contributes one jump at each cut \(u\le h<v\), totalling \(\lambda_v-\lambda_u\).
Thus the sum of all positive increases is \(D=\sum_h r_h(\lambda_{h+1}-\lambda_h)\).
In exterior degree equal to the number of positive positions, selecting exactly those positions uniquely attains \(D\).
The two upper triangular factors cannot raise weight, and equality requires retaining each factor's block even when distinct count vectors have equal weight.
Their invertible diagonal actions leave a nonzero rank-one block with decomposable factors.
In adapted integral lifts the block entries are minors of the integral operator.
Taking primitive generators of the rational factor lines leaves a nonzero integral scalar since their tensor extends to a tensor basis.
Changing to orthogonal lifts preserves this block by triangularity with identity diagonal.
The wedge bounds give its norm at least \(e^D\), while orthogonal compression bounds it above by the exterior norm.
Thus \(D\le E(T)\) simultaneously, also for no positive positions by degree zero.

### Projection and the constant in (1)

The unit constant term of \(F_{\{1,\ldots,k\}}\) gives an integral polynomial inverse to \(z\) modulo that product, so both \(T\) and its inverse preserve \(\Lambda\).
For any admissible \(L\) both actions descend by projection to \(L_I\).
On its full real span \(T_I\) is normal by orthogonality.
Its characteristic polynomial is \(F_I\) and the singular values are the root moduli with both members of each complex pair counted.
Hence \(E(T_I)=M_I\) in total logarithms, without division by degree.
Such metrics exist by using real embeddings and conjugate planes and rescaling each order to covolume one.

Fix any nonempty \(S\) and any maximizer \(I\) of \(l(I)/|I|\) among its nonempty subsets.
Write \(s=|I|\) and \(n=ds\).
Rational Bézout identities for the \(P_i\) give the coordinate projections as polynomials in \(T_I\).
Each rational summand is the simple module \(\mathbb Q[z]/(P_i)\), so a rational invariant space must be \(V_J\) for some \(J\subseteq I\).
For every nonempty proper \(J\) the complement is eligible in the maximum, giving
\[
  \frac{l(I)-l(I\setminus J)}{d|J|}
  \ge \frac{l(I)}{ds}.
\]
The left side is precisely the slope of the primitive intersection just computed.
A genuine interior vertex has initial mean strictly below the full mean because subsequent segment slopes are strictly larger.
Thus ties in the maximum are harmless.
Each proper vertex has crossing rank at least one, and summing the jumps in v1 (1) gives slope range at most \(M_I\).
A single segment has range zero.
Only the selected \(L_I\) needs this crossing property.

Repeat segment slopes with their horizontal lengths and denote the first \(d\) entries' mean by \(A\).
For \(s>1\) the remaining \(d(s-1)\) entries have mean \(B\) with \(0\le B-A\le M_I\).
Thus \(l(I)/n=A+(1-1/s)(B-A)\), with \(A=l(I)/d\) directly when \(s=1\).
Injectivity on each coordinate of \(G\) gives rank \(d\) on every nonempty projection, since the maps are rational on the lattice spans.
Projection contracts the basis wedge and the polygon bounds the log volume of every rank-\(d\) sublattice, including a nonsaturated image.
Consequently
\[
 \log\operatorname{vol}G
 \ge \log\operatorname{vol}(\pi_I G)
 \ge dA
 \ge l(I)/s-d(1-1/s)M_I
 \ge l(S)/|S|-d(1-1/|S|)M_S .
\]
The last comparison uses maximality and \(0\le M_I\le M_S,\ s\le |S|\).
This proves the general assertion and (1) for every \(k\ge1\), including zero expansion, \(d=1\) and singleton subsets.
Neither invariance of \(G\) nor surjectivity of its coordinate maps is needed.
The column description in line 29 retains line 28's full rank in each coordinate.
Total rank alone does not ensure this, as \(z-1\) evaluated modulo \(z-1,z+1\) gives \((0,-2)\).

### Congruences and the two different indices

For \(Q=(P_j-P_i)/q_{ij}\), multiplication by \(Q\) on \(O_i\) is integral and invertible over \(\mathbb Q\) by distinctness and irreducibility.
Its determinant is \(\operatorname{Res}(P_i,P_j)/q_{ij}^d\), so every pair supplies \(d\log q_{ij}\) as a lower bound.
The exact product permits shared primes and composite moduli.
Dividing (1) by \(d\) and taking the maximum over nonempty \(S\) gives (2).
A singleton supplies zero, and \(\binom{k}{2}/k=(k-1)/2\) gives the common-modulus coefficient.
These bounds require no independence among pairs.

For the power example I take the \(j_i\) to be nonnegative integers.
The unit minimum is monic with constant term \(\pm1\), and nontorsion implies \(\mu>0\) by [Kronecker's theorem](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
I checked the finite coefficient box and permutation argument in §3 of [MV226, version 1.0](../literature/MV226/readme.md#edition-1-0-25cfec7).
If all conjugates lay in the closed disk, repeated squaring would repeat a root multiset, forcing the nonzero roots to be torsion.
Full degree makes each powered list the distinct conjugates of the powered unit, since the power field then equals the original field.
Its minimum has measure \(p^{j_i}\mu\), so these irreducibles are pairwise distinct.
No reciprocity assumption enters.

I checked [C911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits) through the [coefficient calculation](../../claims/Yin_C_G0904_v244.md#digits).
The signed elementary symmetric coefficients transform by integral polynomials \(c_h^p+pH_h(c)\), by reduction in the universal symmetric polynomial ring.
This fixes integral coefficients modulo \(p\).
For a change divisible by \(p^u\), \(u\ge1\), the binomial expansion of the first term and integrality of \(H_h\) give divisibility of the change by \(p^{u+1}\), including \(p=2\).
Thus the step from \(p^t\) to \(p^{t+1}\) gives modulus \(p^{t+1}\), regardless of repeated residue roots.
For \(i<\ell\) sum all steps \(j_i\le t<j_\ell\) to retain at least \(p^{j_i+1}\), with no claim of exact valuation.
There are \(k-i\) such later indices, giving the displayed weighted sum times \((\log p)/k\) and cost \((1-1/k)\mu\sum_i p^{j_i}\).
The same count applies after reindexing any retained subset.
Dropping degree preservation would no longer justify substituting the minima for the full lists.

For the coefficient congruence lattice, differences from the first vector map onto \(k-1\) copies of \((\mathbb Z/q)^d\).
Every tuple satisfying equality on a nonempty \(S\) extends by copying a selected vector, giving \(l(S)=d(|S|-1)\log q\).
Under common polynomial congruence the companion matrices and their integral inverses agree modulo \(q\), so both actions preserve this lattice.
Common input polynomials have identical reduced remainders by monic division, proving containment.
For \(q>1,\ k\ge3\), the ambient indices satisfy \(q^{d\binom{k}{2}}>q^{d(k-1)}\) even at the evaluation lattice's lower bound, so containment is strict.
For \(q=1\) this comparison gives no strictness, and for \(k=2\) the exponents coincide.
The all-coordinate gain before cost for coefficient congruence alone is \((1-1/k)\log q\).
The larger pair count needs the evaluation condition or independently established indices.
Neither estimate constructs a lift with small volume or decides the [unrestricted Task](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior evidence

Lines 55–67 prove a known determinant formula without identifying its source.
I checked the map on p. 2 and [Mahatab and Sampath, arXiv:1401.7696v3, Theorem A.3, p. 31, (A.17)](https://arxiv.org/pdf/1401.7696#page=31), published in [Journal of Algebra 435 (2015), 223–262](https://doi.org/10.1016/j.jalgebra.2015.04.006).
Take the integral domain \(\mathbb Z\), factors \(P_i\) for \(i\in S\) and standard power bases.
Their reversed resultant order leaves the absolute determinant unchanged.
The source covers the index calculation, with no slope conclusion.
The candidate independently proves the simple-root case it uses.
The attribution and corresponding bibliography entry should be supplied in the responsible materials, separately from the mathematical decision.

For line 130 the corresponding source is [Mazur and Petrenko, MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with the integral companion matrix of the original minimum and exponent parameter \(t+1\).
I also checked their coefficient argument on pp. 185–187, in particular Theorem 2.5 and Proposition 2.6, and the [existing project attribution](../../claims/Yin_C_G0345_v206.md#congruence).
This and the Kronecker reference identify the results implicit in the power example.
I checked [Grayson, §1, pp. 605–610](../../literature/pdf/Gra84.pdf#page=7) on quotient volumes, slopes, finite fibres and the canonical polygon, and [Taylor, April 2021 edition, Chapter 5, pp. 28–31, Theorem 5.2](../../literature/pdf/Tay92--april2021.pdf#page=38) on refining two rational flags to chambers in a common apartment.
The integral exterior estimate is proved in v1.
These source checks cover the indicated passages and applications only.

After independent examination I compared [R1491](Yin_R_G1491_v1.md#finding) and its [finite-fibre correction](Yin_R_G1491_v1.md#source-recheck), [R1126](Yin_R_G1126_v1.md#finding) and [R0562 v1967](Yin_R_G0562_v1967.md#finding) at the filtration, crossing and coefficient steps above.
I also compared [R1587](Yin_R_G1587_v1.md#finding) on the two invariant axes in [C926 v7](../../claims/Yin_C_G0926_v7.md#gluing).
There the two simple rational summands give exactly the proper nonzero invariant spaces, and invertibility of the residue identification cuts their lattices down to \(qL_1\) and \(qL_2\).
That comparison and the strategy reference supply no premise for the many-order proof.
I found no unresolved mathematical dependency at the uses inspected.
This review covers the fixed mathematics only, with no claim of novelty, proof-assistant verification or coverage of later revisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v22.md#statement) | All assumptions, meanings of rank and volume, (1), (2), common modulus and scope of the comparison. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0926_v22.md#evaluation) | One common polynomial per column, every subset, resultant sum and projection conditions. |
| [Finding](#finding) | [Indices](../../claims/Yin_C_G0926_v22.md#indices) | Integral basis, determinant ratio, exact indices, saturated kernels, quotient metric and (3). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0926_v22.md#projection) | General full invariant sublattice, all maximizers and cuts, dimensions, repeated slopes, contractions and constants through (1). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0926_v22.md#powers) | Resultant divisibility, (2), arbitrary increasing integer exponents, distinctness, precision, pair counts, coefficient lattice and limits. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | Primitive lattices, lower polygon, normal expansion and simultaneous (1) on the projected lattice. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Saturation, volume multiplicativity, submodularity, vertex chain, graded quotients and dual bounds. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Two flags, simultaneous jump count, unique maximal exterior component, integrality and orthogonal norm. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full power lists and (3) at each intervening prime power only. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient map, first digit and contraction for every prime and arbitrary residue multiplicity. |
| [Finding](#finding) | [C926 v7](../../claims/Yin_C_G0926_v7.md#gluing) | Two invariant axes as comparison only. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic product convention only. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Measure-zero exclusion for nontorsion units. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 attribution and companion specialization only. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Natural logarithm, root multiplicity and full polynomial scope only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted objective only. |
