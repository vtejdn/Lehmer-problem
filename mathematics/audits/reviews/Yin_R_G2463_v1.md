---
author: Yin
---

# Independent review of the linear bound for unimodular orbit segments

## Finding

At 2026-12-28T08:19 UTC I found no gap in the full argument of [C958 v6](../../claims/Yin_C_G0958_v6.md#statement) for either the length bound (1) or the cost bound (2).
The working file before assessment had SHA-256 9B6A88725D3C008703254E209A25E49A8168716C805993238152D95916B4F0EF.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and received no draft, development discussion or author defense.
I formed and reported my first findings from the candidate, its mathematical inputs in C958 v1, v2, v4 and v5 and the separation statement and deduction in the Seymour source unit.
Only after that report did I consult the cited research context, earlier assessments and review findings, comparing their selections and bindings with the mathematical texts and source evidence.
The texts before the appended assessments match the hashes in R2452, R2455, R2460 and R2461 respectively.

### The ordered graph

The exclusion passes to every subgraph with its inherited order, including each side formed after deleting the last edge.
For \(n\ge7\), \(3(n-1)\le5n-16\), so it suffices to treat counts above \(3(n-1)\).
At least \(3(n-1)\) edges then remain after the deletion.
Failure of the required connectivity then gives a separator of size \(0\le k\le3\), allowing the empty separator for a disconnected remainder.
Each side omits vertices of the other side, so both orders decrease.
For two orders at least seven the sum of the two bounds plus the deleted edge is \(5n+5k-31\le5n-16\), even counting edges within the separator twice.
For just one small side the \(a\) vertices outside the separator contribute at most \(\binom a2+ak\) edges beyond the large side after deletion.
The allowance including the deleted edge is at most \(5a\) since \(1\le a\le6-k\) gives \(1/a+(a-1)/2+k\le1+(5+k)/2\).

For two orders at most six, the excess of \((n_1-k)(n_2-k)\) over \((6-k)(n-6)\) is \((6-n_1)(6-n_2)\ge0\).
These unavailable pairs are counted after deletion, so the original graph has at most \(1+\binom n2-3(n-6)\) edges.
At \(n=7,8,9\) this gives \(19,23,28\) against \(19,24,29\) allowed by (3).
For \(n\ge10\) the two complete six-vertex graphs and the deleted edge give at most \(31\le5n-16\).

### The rank induction

A column basis of any restriction extends within the original list to a lattice basis, so it generates the intersection lattice of its span.
Any configuration in the restriction embeds back into the original space with the same order and signs.
The same full bases occur over every field because their determinants are units and the remaining maximal minors vanish.
Hence ranks of all restrictions agree, and a simple list remains simple over the binary field.
The binary counts in ranks one and two are \(1,3\).
Seven elements in rank three would realize every nonzero binary triple and hence the Fano matroid, excluded by the rational representation argument of v5.
That argument also excludes its dual as a minor by rational contraction and duality.

I accept the separation input at the depth of [the published statements recorded in the source unit](../literature/Sey80/Yin_U001.md#decomposition) and the [primary-source check in R2461](Yin_R_G2461_v1.md#finding).
For a separation of order one or two the side sizes are at least the order, sufficient for \(2^k\) since \(k\) is at most the order minus one.
Otherwise (14.2) applies in the three-connected case outside the graphic and cographic classes.
The splitter property (7.4) leaves only \(R_{10}\) itself in the case of that minor.
For the \(R_{12}\) minor, (9.2) supplies four elements on each side when \(k=2\), the extra element beyond the ordinary definition of a three-separation.

In the graphic case the incidence isomorphism of v5 preserves the labels and allows independent signs, so a connected representation has \(n=r+1\) and (3) gives \(5(r-2)-1\) for \(n\ge7\).
For \(n=5,6\) simplicity gives \(10,15\), and a split into nonempty edge components has \(k=0\).
In a simple cographic matroid deletion of any two edges of the representing multigraph preserves its components, forcing at least three nonloop incidences per vertex in nonsingleton components.
With \(c_0\) such components the dual rank formula gives \(m\le3r-3c_0\), and \(m=r\) when \(c_0=0\).
Both bounds suffice for \(r\ge4\), as do the ten elements of \(R_{10}\).

In a separation each rank exceeds \(k\) by the binary count and hence is strictly below \(r\).
For both ranks at least four the two inductive bounds sum to \(5(r+k-4)\le5(r-2)\).
For \(r_X\le3\) the binary intersection of dimension \(k\) leaves at most \(2^{r_X}-2^k\) vectors of the first span outside the second.
This is at most \(5(r_X-k)\) since each successive doubling up to dimension three adds at most four.
Equality of ranks on sublists identifies membership in the second span over both fields, so induction applies to all columns in that span when \(r_Y\ge4\).
Here \(r_Y+(r_X-k)=r\).
Two small sides give at most nine columns if either rank is at most two and at most twelve for two ranks three.
The only remaining case is \(r=4\) with two ranks three, where \(k=2\) gives at most four outside and at most six inside the second span.
This proves (4) with the required order retained throughout.

### Translating the configuration

In the equal-minor variant, division by the first basis determinant gives all nonzero maximal minors absolute value one, and replacing one basis vector at a time gives integral coordinates.
The companion matrix in that basis is integral with unit determinant in absolute value by the characteristic polynomial of \(C\).
The initial segment spans even at \(N=r-1\).
Invertibility excludes zero columns, and a parallel pair anywhere in the continued orbit forces \(C^j=bI\) on the cyclic basis for some \(j>0\).
Its determinant forces \(|b|=1\), contradicting the spectral radius.

If the segment exceeds (4), fix the graph and its last index \(i\le N\) once.
At every step \(m>N\) the translated embedding is injective on the same vertex difference space, and each earlier index satisfies \(0\le m-i+j<m\) for \(0\le j<i\).
The graph left after deletion has at least \(3(n-1)\) edges and survives all deletions of up to three vertices.
The v5 completion theorem applies to the whole current unimodular prefix with this embedded graph, in any codimension and with arbitrary other columns.
For any proposed basis of the enlarged list, the proof of v5 selects a subset whose span complements the graph span.
This subset consists of old columns and extends to a lattice basis, so projection gives a free lattice quotient in which the graph embedding remains injective and becomes spanning.
The missing difference is \(y_m\) up to sign, and keeping just that new column preserves unimodularity.
Induction from \(m=N+1\) would produce a simple binary restriction of size greater than \(2^r-1\).
Thus (4) bounds \(N+1\), with the low ranks also giving \(N<5r\).
Rank one admits no integral automorphism of the stated spectral radius.

### Cost and scope

Full row rank makes \(E\) unimodular whenever \([E\ v]\) is unimodular.
For either list the transposed isometry preserves the count of nonzero residues modulo two.
Separating any nonzero image column meets the v2 recovery hypothesis with equality, even if the remaining columns lose rank.
This gives the required signed actions with multiplicities, allowing zero labels.
Both the absolute basis determinant and the largest absolute maximal minor of the enlarged list equal one.
If \(v=0\), both maps preserve one positive form and the positive measure hypothesis fails.

For the more general assertion fix signed actions and a choice of basis as in v1 yielding \(\Delta=1\).
The complement of the distinguished cycle spans a periodic invariant space, so the quotient retains an exterior eigenvalue and has \(r>0\).
The first \(N\) columns span the quotient, and an earlier dependence would trap the orbit in a proper invariant subspace.
Thus \(N\ge r\) and the first \(r\) columns form a basis.
The periodic span meets the original lattice in a saturated sublattice, so the induced automorphism on the free quotient has monic integral characteristic polynomial with unit constant term.
Its recurrence gives integral coordinates in the orbit basis even when that basis need not generate the whole quotient lattice.
Appending any \(r\) orbit columns through index \(N\) to the same basis of the periodic span gives an absolute determinant equal to \(\delta\) times the absolute quotient minor in orbit coordinates.
The enlarged determinant has absolute value at most \(\delta\Delta=\delta\), so each integral quotient minor is zero or a unit.

Lifting quotient functionals gives \(u_N\le h\), and inversion of \(G_{n+1}\ge CG_nC^\top\) shows that the subsequent determinant ratios are at most \(1+h\).
In the doubled Gram sum the second summand normalized by \(G_N^{-1/2}\) has positive eigenvalues of product one.
Multiplication of \(1+t\ge2\sqrt t\) gives \(2^r\le D_{2N}/D_N\le(1+h)^N\).
Consequently \(\log(1+h)\ge(r/N)\log 2>(\log 2)/5\), including the strict endpoint asserted in (2).
There is no step requiring irreducibility, squarefreeness or distinct images of roots under powers.
For connected graph incidence data v4 uses the translated differences themselves and obtains \(N/r<4\), giving the larger threshold in the comparison.
The upper estimate \(m(\chi_{ST})\le\tfrac12\log(1+h)\) cannot transfer either lower bound on \(h\) to a lower bound on positive measure.

I found the recorded source evidence sufficient for these uses.
I reused the published edition checks for Seymour and the earlier attribution and comparison records for the local rigidity and recovery proofs.
I did not reread the original papers, audit the proofs of Seymour's three input results, reconstruct development history or check unrelated parts of the earlier Claims.
This finding covers the intermediate Claim and does not assess completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0958_v6.md#origin) | Common list question, graph comparison and use of completion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0958_v6.md#statement) | Every indicated rank and segment, nonzero maximal minors of equal magnitude, both hypotheses for the strict cost bound and the graph comparison. |
| [Finding](#finding) | [Ordered graph](../../claims/Yin_C_G0958_v6.md#ordered) | Last edge of each subgraph, all separator sizes, the small orders and (3). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0958_v6.md#density) | Ordered restrictions, all regular matroid cases, both fields and every rank in (4). |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_G0958_v6.md#propagation) | Infinite simplicity, translation for every later index, completion in the current prefix and the finite binary obstruction. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0958_v6.md#cost) | Both classes of presentations, quotient normalization, strict endpoint and limits for the measure. |
| [Finding](#finding) | [v1 conventions](../../claims/Yin_C_G0958_v1.md#statement) | Integral involutions, forms, logarithmic measure and cost. |
| [Finding](#finding) | [v1 upper bound](../../claims/Yin_C_G0958_v1.md#bound) | Direction of the exterior power estimate for the final qualification. |
| [Finding](#finding) | [v1 common columns](../../claims/Yin_C_G0958_v1.md#columns) | Labelled cycles, periodic span, free quotient and cyclic basis. |
| [Finding](#finding) | [v1 minors](../../claims/Yin_C_G0958_v1.md#minors) | Choice of complementary basis and determinant comparison through the added label. |
| [Finding](#finding) | [v1 length](../../claims/Yin_C_G0958_v1.md#length) | Lifted functionals and the doubled determinant inequality (5). |
| [Finding](#finding) | [v1 decision](../../claims/Yin_C_G0958_v1.md#decision-square-cost) | Selection of these inputs and review. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Independent coverage of the upper bound, quotient, length and minor normalization. |
| [Finding](#finding) | [v2 recovery](../../claims/Yin_C_G0958_v2.md#minima) | Minima and residue multiplicities for an isometric transpose image, including a possible rank drop. |
| [Finding](#finding) | [v2 actions](../../claims/Yin_C_G0958_v2.md#consequences) | Recovery on each full rank unimodular list with zero and repeated labels. |
| [Finding](#finding) | [v2 decision](../../claims/Yin_C_G0958_v2.md#decision-different-lists) | Selection of recovery and signed actions. |
| [Finding](#finding) | [R2455](Yin_R_G2455_v1.md#finding) | Independent coverage of recovery and isometries. |
| [Finding](#finding) | [v4 graph bound](../../claims/Yin_C_G0958_v4.md#statement) | Connected incidence data and the stronger cost threshold. |
| [Finding](#finding) | [v4 graph quotient](../../claims/Yin_C_G0958_v4.md#contraction) | Component sums and the simple graph for that comparison. |
| [Finding](#finding) | [v4 rigidity](../../claims/Yin_C_G0958_v4.md#rigidity) | Recovery of differences in incidence coordinates in the proof of v5. |
| [Finding](#finding) | [v4 translation](../../claims/Yin_C_G0958_v4.md#length) | Earlier last-edge argument and the strict ratio below four. |
| [Finding](#finding) | [v4 decision](../../claims/Yin_C_G0958_v4.md#decision-resistance) | Selection of the graph bound and rigidity proof. |
| [Finding](#finding) | [R2460](Yin_R_G2460_v1.md#finding) | Independent coverage of the graph comparison and rigidity. |
| [Finding](#finding) | [v5 completion theorem](../../claims/Yin_C_G0958_v5.md#statement) | Graph order, density, connectivity, signs, arbitrary additional columns and codimension. |
| [Finding](#finding) | [v5 regularity](../../claims/Yin_C_G0958_v5.md#regular) | Equality of ranks over all fields, binary bounds, Fano exclusions and separation. |
| [Finding](#finding) | [v5 graphic representation](../../claims/Yin_C_G0958_v5.md#graphic) | Lattice incidence coordinates preserving the edge labels up to signs. |
| [Finding](#finding) | [v5 cographic bound](../../claims/Yin_C_G0958_v5.md#cographic) | Rank formula with the contribution from nonsingleton components. |
| [Finding](#finding) | [v5 partition](../../claims/Yin_C_G0958_v5.md#partition) | Two-color spanning alternative at intersection dimension at most two. |
| [Finding](#finding) | [v5 completion proof](../../claims/Yin_C_G0958_v5.md#completion) | Graphic spanning case and projection for every proposed enlarged basis. |
| [Finding](#finding) | [v5 decision](../../claims/Yin_C_G0958_v5.md#decision-dense-completion) | Selection of the theorem, proof and separation input. |
| [Finding](#finding) | [R2461](Yin_R_G2461_v1.md#finding) | Independent coverage of completion, the matroid arguments and the published separation input. |
| [Finding](#finding) | [Sey80](../literature/Sey80/Yin_U001.md#decomposition) | Regularity, size of the exceptional matroid and side sizes from the stated published results. |
| [Finding](#finding) | [Sey80 edition](../literature/Sey80/readme.md#edition) | Recorded edition and page correspondence for the reused statement checks. |
| [Finding](#finding) | [Kel88 edition](../literature/Kel88/readme.md#edition) | Attribution only of the star argument in v4. |
| [Finding](#finding) | [SW10 edition](../literature/SW10/readme.md#edition) | Comparison only in the recovery argument of v2. |
| [Finding](#finding) | [Common list](../../strategies/Yin_S_G0040.md#tests) | Context of the orbit length question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity and scope of the cited continuation only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the cost bound. |
