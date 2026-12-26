---
author: Yin
---

# Descent from a plane fixed by complex conjugation in C345 v978

## Finding

At 2026-12-26T17:54 UTC I completed an isolated independent review for Sheng Yin of the entire working [C345 v978](../../claims/Yin_C_G0345_v978.md#statement), including all three tests and all four argument sections.
The 13,134 bytes reviewed have SHA-256 `FB1E7E998BEB75EFF61650375B2577096A1B2C61B9C013C849C8D1A6B8DC2B36`.
Sheng Yin is the human record author.
I was the Codex reviewer in a fresh context and took no part in developing or repairing the proof.
The assignment identified v977 as independently reviewed and specified the interfaces to challenge.
I formed my initial findings from v978 and the mathematical passages of its inputs with assessment histories withheld.
Only then did I compare the selected input decisions, relevant prior findings and source inspection evidence.
I used no proof-development dialogue, defenses, drafts or project summaries.

**I find the full conditional descent valid, with no unresolved mathematical objection.**
The natural and square actions give the claimed two-factor product.
The unordered-edge action needs no signature condition.
This finding makes no Task decision and does not establish that the stipulated sequence exists.

### Assigned planes and the signature tests

The images of \(y^k\) are the distinct \(k\)-th powers of the conjugates of \(y\).
Thus the degree hypothesis for every \(k>0\) rules out torsion quotients between distinct roots.
An oriented class determines its actual root in \(\Omega\).
A proportionality of two such lattice vectors, even over the reals, gives a rational proportionality.
Clearing denominators and torsion gives equality of two nonzero powers, and the common positive height forces equal absolute exponents.
Hence distinct labels are independent.
Extending the rational span to the reals preserves ranks and equality of subspaces.

Under the pairing in v969, each assigned fiber spans its plane even after equal spans are merged.
For v974 put \(\kappa=D^{1/4-\delta}\).
Two admissible partners giving distinct planes at the same label would give an independent triple of degree \(J\le 2D\kappa^2\).
Indeed each partner costs at most \(\kappa\) over its first root and the second representative of the label costs at most two over the first.
The three-height bound would give
\[
  1\le J h^3(1050\cdot 3^5\log(3J))^{144}
    \ll_C D^{-2\delta}\Lambda^{144}=o(1).
\]
Reversal preserves relative degree because both roots have degree \(D\).
Thus both labels are assigned to the same plane, giving a spanning fiber also in this case.
The plane stabilizer acts transitively on its assigned roots and its finite image on their rank-two lattice determines the root permutation.
Reduction modulo three gives \(2\le q\le 3^4\).
In the paired case the stabilizer of \(y\) preserves the assigned fiber, so the orbit of an independent partner has size at most \(q\).
This gives (2) eventually for any fixed admissible \(\delta\), and uniqueness identifies the assignments.

A real root is fixed by \(c\) and cannot be \(1\) or \(-1\).
In test 2 the distinct roots \(w,c(w)\) have nontorsion quotient and their product \(|w|^2\ne1\) is positive, hence nontorsion.
They are independent, their span is fixed, and a transporter taking \(w\) to \(y\) preserves the stated relative degree.
It need not commute with \(c\).

Condition (1) supplies a neutral root \(v\).
Since \(c(v)=v^{-1}\), transporting this equality shows that \(\Omega\) is closed under inversion.
For each neutral root its inverse has the same label, so its assigned plane is fixed.
Thus every moved plane contributes all \(q\) assigned roots to \(s\).
If no fixed plane contributes, the involution pairs up the moved planes and \(2q\mid s\).
This proves test 3, including the distinction between assignment and mere containment of a vector in a plane.

### The three actions

The two entrances give precisely the maps used in v974's transfer.
For two distinct planes, a basis from the first fiber and a class outside it from the second have at most \(Dq^2 t\) ordered images, where \(t\) is the second plane's orbit size under the first stabilizer.
The three-height estimate with \(h\le C/\sqrt D\) and \(\log(3J)\le3\Lambda\) gives \(t\ge R=c_C\sqrt D\,\Lambda^{-144}\).
In particular \(|\Pi|=D/q\) grows and minimal nonsingleton blocks exist.

In the edge case \(2n\ge R\).
The independence argument of v974 starts with the edge action itself.
It needs no extra local rank hypothesis to apply here.
The \(u\) components have independent vertex factors and \(u(n-1)\le r\).
Thus v968 applies with \(Q=81\), \(n\ge10\) eventually and at least two labels per edge.
Its signed product uses at most three factors and has degree at most \(8un\), including torsion.
This gives \(0<m(x)\le24unh\le24nrh/(n-1)\le80rh\).

In the natural case v977 requires \(rh\to0\), available here, and the existence of at least one minimal nonsingleton block with natural action.
Faithfulness refers to the permutation image on planes acting on rows.
In the directed graph each arc has distinct endpoint blocks and all pairs of their letters.
The endpoint factors act independently on that grid even though a factor may also act in other grids.
A vertex can occur in either role.
The orbit of its line has size at most \(\ell b\le2\ell(b-1)\le2r\) by v977 (2).

In the other case the grids are the edges of the refined bipartite graph in v977 (4).
An entire rectangle may contain several grids.
The supported factors on the two letter sets act independently and the sides are preserved.
Writing \(s_1\) for the left block count to distinguish it from the signature count, the two line counts are \(s_1a\) and \(gb\).
Their sum is at most \(2r\) by \(s_1(a-1)+g(b-1)\le r\).
In both descriptions the parts obtained by varying one letter are blocks.
A point stabilizer preserves each such part through its point, so each side length minus one is at least \(R\).
For side lengths \(a_1,a_2\) the grid count is \(e=D/(q a_1a_2)\ll_C\Lambda^{288}\).

For the product action take the translates of one minimal block.
Here \(2n\ge R\), \(D=qen^2\) and again \(e\ll_C\Lambda^{288}\).
The induced group contains \(A_n\times A_n\) and lies in the product-action wreath product.
Without an exchange it would preserve the partition into rows, contrary to primitivity.
Choosing transporters from one grid reduces transitions to the action of its stabilizer.
The common lines are intrinsic intersections, so these transitions transport the lines as well.
By v974 the \(2n\) lines within a grid are distinct and each cell is their indicated direct sum.
No distinctness between grids or independent action across grids is required.

### Fixed cells and signs

Each grid has \(D/e\) assigned roots and \(D/(qe)\) cells.
The fraction of moved cells in each grid is at most \(es/D=o(1)\), since each moved cell contributes \(q\) nonneutral roots.
The fraction with even one nonneutral root is at most \(qes/D=o(1)\).
Both bounds are uniform, using \(q\le81\) and the exponent \(288\) in (1).
A fixed cell forces its grid to be fixed because the grids partition \(\Pi\).
An axis exchange sends \((i,j)\) to \((f(j),g(i))\), leaving at most one fixed cell per row.
Its fixed fraction would be at most \(1/n\), impossible.
Thus \(c\) preserves the two axes separately on every grid, including those used later for images of the product.

In a wholly neutral cell the spanning classes are all negated, so both fixed index lines have negative sign.
At the fixed cell given by the extra hypothesis, two negative signs would give \([c(z)]=[z^{-1}]\) for every assigned \(z\).
Both numbers are in \(\Omega\), whence equality by power stability, contradicting nonneutrality.
Choose a positive index line \(L\) there and a negative index on the opposite axis from the wholly neutral cell of that same grid.
Their intersection cell \(P\) exists and is fixed even if the original signs were both positive.
Some assigned \(w\) has \([w]=a+b\) with \(0\ne a\in L\) and \(b\) on the negative line.
Then \([w c(w)]=2a\), so \(x=|w|^2\) is positive and nontorsion with \(h(x)\le2h\).
This also works for \(b=0\).

### Actual conjugates on a line

If \([\sigma x]\in L\), then \(\sigma L=L\) because the class is nonzero.
In the grid of \(\sigma P\) the occurrence of \(L\) is fixed by \(c\), by separate preservation of the axes and distinctness within that grid.
This holds even if \(\sigma\) exchanged the axes.
Thus \(c^{-1}\sigma P\) is reachable from \(\sigma P\) by the opposite alternating factor alone.

The preimage of this factor in the grid stabilizer is finite.
Every term of its derived series still surjects onto the perfect alternating factor, as the opposite side eventually has at least five letters.
The stable term \(U\) is perfect, so its sign on \(L\) is trivial.
For \(t=\sigma x\) this gives \(p(t)/t\in\mu(E)\) for \(p\in U\).
The action on the finite cyclic group \(\mu(E)\) is trivial because its automorphism group is abelian.
Consequently
\[
  \frac{pp'(t)}{t}
   =p\left(\frac{p'(t)}t\right)\frac{p(t)}t
   =\frac{p'(t)}t\frac{p(t)}t .
\]
This homomorphism to \(\mu(E)\) is trivial, so \(U\) fixes \(t\) itself.

Choose \(p\in U\) with \(p\sigma P=c^{-1}\sigma P\).
Then \(cp\) preserves both lines of \(\sigma P\) and is positive on \(L\).
Its scalar on the other line is \(1\) or \(-1\) by finiteness.
On the plane these two possibilities are respectively the identity and \(\sigma c\sigma^{-1}\).
They fix or exchange \([\sigma w]\) and \([\sigma c(w)]\).
Power stability of **\(y\)** makes this an actual fixation or exchange of the two roots, including the case of equal factors.
Hence \(c(t)=cp(t)=t\).
This step does not identify \(\sigma c(w)\) with \(c\sigma(w)\) in general.

All images of \([x]\) have the same norm for an invariant inner product, so those on \(L\) belong to \(\{[x],-[x]\}\).
For a given vector, two real values differ multiplicatively by \(1\) or \(-1\).
The map from actual conjugates of \(x\) to their class lines is well defined, equivariant and onto the orbit of \(L\).
Its fibers have equal cardinality by transitivity.
Reality is needed only over \(L\), and gives \(n_0\le\deg x\le4n_0\) without power stability of \(x\).
In the natural case this yields \(m(x)\le8n_0h\le16rh\).

### The square case and the constant

The alternating factor on the chosen axis gives at least \(n\) distinct images of \(L\) in its grid.
Counting even repeated occurrences gives \(n_0\le2en=2D/(qn)\).
Hence \(m(x)\le8n_0h\ll_C\Lambda^{144}\).

Let \(f\) be the common size of the torsion-quotient classes of the actual conjugates of \(x\).
The class product \(\gamma\) equals \(x^f\) times a root of unity.
Two class products can have torsion quotient only if their representatives already do.
Thus \(d_\gamma=\deg x/f\), \(h(\gamma)=fh(x)\) and \(m(\gamma)=m(x)\).
Distinct conjugates of \(\gamma\) have nontorsion quotient, so another compression leaves it unchanged.
The class vectors are multiplied by \(f\), and equal norms on a line identify the vectors up to sign.
The labels therefore correspond equivariantly to the \(n_0\) distinct lines, with \(n_0\le d_\gamma\le2n_0\).

In particular
\[
  \frac{m(\gamma)}{d_\gamma^{1/4}}
       \ll_C D^{-1/8}\Lambda^{180}\longrightarrow0 .
\]
This meets v966 (1) with fixed saving \(1/4\) because its \(U=o(\log d_\gamma)\).
Its (2) and (3) give supported alternating factors on blocks of size \(j\gg\sqrt{d_\gamma}/\log^{36}(3d_\gamma)\to\infty\).
All conjugates of \(\gamma\) belong to \(E\), and restriction onto their splitting group is surjective by extension of embeddings and normality.
The resulting action of \(H\) is on these same lines in \(V\).

For each disjoint five-set within a block, the stable derived subgroup of the preimage of the supported \(A_5\) surjects onto it.
Moving a nonzero vector to a distinct line gives a nonzero difference killed by the average over that lift.
Each other lift fixes both lines individually and acts on them pointwise by perfectness.
Subtracting the average for one lift from the identity therefore isolates just its own difference in any relation.
No commutation of lifts is required.
Consequently \(r\ge(n_0/j)\lfloor j/5\rfloor\ge n_0/10\) eventually, giving \(m(x)\le80rh\).

In every case the primitive integer minimal polynomial of \(x\) has positive total natural logarithmic measure tending to zero by \(rh\to0\).
The height bound is at most \(3h\), and products and inverses of conjugate units remain units.

### Source evidence and scope of reuse

I accept the height normalization in Smy08 U001, arXiv:math/0701397v2, including finite places for the leading coefficient, and the published AV12 Corollary 1.6 on p. 359 at the recorded statement and applicability scope.
The local height formula yields the product inequality and power identity in a common field, and polynomial reversal preserves height under inversion.
The AV12 input uses individual heights and the joint field of independent numbers, with exponents \(36\) and \(144\) for two and three entries.
I found no outstanding source issue affecting these uses.
I did not re-audit the external proofs or the finite-group classifications behind the accepted local inputs.

Through the last mathematical sentence and one final newline, the texts of v968, v969, v971, v972, v973, v974 and v977 match the respective digests in R2191, R2193, R2198, R2196, R2197, R2199 and R2202.
For v971 I used R2198 for isolated coverage in view of the disclosure in R2195.
I checked the elementary compression and label calculation of v264 directly.
The v971 and v973 twist examples and the v972 one-grid divisor are comparisons only.
The former count formal orbits and the latter concerns the generator of a lattice intersection.

The v966 mathematical text differs in digest from the input to R2187 and R2188.
I checked the current order of constants before (7) against both findings.
In v966 notation the preliminary rank bound used to prove (6) is uniform for \(C_0\ge1\), and \(t=O((L/l)^{1/4})=o(\sqrt U)\).
The tuple loss \(A/(t-1)+O(t^3l)=O(E)\) therefore allows \(C_2\) to be fixed first.
For \(m\ge1\), taking \(C_0\ge2C_2+1\) gives the margin \(U\) over \(\tfrac12\log d\) since \(E\le2U\).
For \(m<1\), \(E=l\) and \(U=o(\log d)\) suffice.
This resolves the earlier qualification at the interface used here.
The prior reviews support their own inputs only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v978 Signature condition](../../claims/Yin_C_G0345_v978.md#statement) | All hypotheses, agreement of the two assignments, all three sufficient tests, (3), units and the scope of the sequence conclusion. |
| [Finding](#finding) | [v978 Primitive actions](../../claims/Yin_C_G0345_v978.md#grids) | Edge descent, both natural graphs, square transport, side lengths, grid counts and line orbits. |
| [Finding](#finding) | [v978 Fixed cells](../../claims/Yin_C_G0345_v978.md#signs) | Uniform counts, exclusion of exchanges, signs on fixed lines, the mixed cell and (4). |
| [Finding](#finding) | [v978 Conjugates on the chosen line](../../claims/Yin_C_G0345_v978.md#torsion) | Repeated occurrences, perfect lift, actual fixation or exchange, reality over one line, (5) and natural-case descent. |
| [Finding](#finding) | [v978 Square rank](../../claims/Yin_C_G0345_v978.md#rank) | Orbit size, class product, compressed action, five-letter differences, constant 80 and remaining limits. |
| [Finding](#finding) | [v977 Two natural actions](../../claims/Yin_C_G0345_v977.md#statement) | Both inputs and the graph descriptions in (2) and (4), separate transport, independent factors and ranks. |
| [Finding](#finding) | [v977 Initial sizes](../../claims/Yin_C_G0345_v977.md#scale) | Uniform lower bound for off-point orbits before choosing grids, and availability of both entrances. |
| [Finding](#finding) | [v977 Faithful row action](../../claims/Yin_C_G0345_v977.md#faithful) | Application of v973 to the permutation image and the action of endpoint factors on a directed grid. |
| [Finding](#finding) | [v977 Kernel on rows](../../claims/Yin_C_G0345_v977.md#rectangles) | How supported column factors and separate transport give the rectangle input. |
| [Finding](#finding) | [v977 Refined grids](../../claims/Yin_C_G0345_v977.md#bipartite) | Independent letter factors, full grids within rectangles, bound on their count and the two rank contributions. |
| [Finding](#finding) | [v977 Minimal parts](../../claims/Yin_C_G0345_v977.md#systems) | The transported partitions obtained by varying one letter. |
| [Finding](#finding) | [v974 Low relative degree](../../claims/Yin_C_G0345_v974.md#statement) | Precise hypotheses and rank criterion contrasted with the signature condition. |
| [Finding](#finding) | [v974 Canonical plane](../../claims/Yin_C_G0345_v974.md#canonical) | Uniqueness for both label representatives, reversal, spanning fibers and relative degree. |
| [Finding](#finding) | [v974 Classification on planes](../../claims/Yin_C_G0345_v974.md#transfer) | Three induced actions, suborbit and size bounds, transport and incidence without an assumed pairing. |
| [Finding](#finding) | [v974 Line distinctness](../../claims/Yin_C_G0345_v974.md#coincidence) | Exclusion of a common line, the two distinct line families and cell decompositions in a square. |
| [Finding](#finding) | [v974 Local ranks](../../claims/Yin_C_G0345_v974.md#local) | Difference dimensions used for the rank contributions in the edge and natural cases. |
| [Finding](#finding) | [v974 Complete graphs](../../claims/Yin_C_G0345_v974.md#independence) | Independence across components, global rank, v968 and the bound in (2) starting from the edge action. |
| [Finding](#finding) | [v969 Paired entrance](../../claims/Yin_C_G0345_v969.md#statement) | Partition of labels into pairs, distinct planes, size of an assigned fiber and the three actions. |
| [Finding](#finding) | [v969 Fiber and triple counts](../../claims/Yin_C_G0345_v969.md#planes) | Rank-two lattice and stabilizer orbit estimate on assigned planes. |
| [Finding](#finding) | [v969 Natural rank](../../claims/Yin_C_G0345_v969.md#rank) | Five-letter differences used in the initial size bounds of v977. |
| [Finding](#finding) | [v969 Row and column lines](../../claims/Yin_C_G0345_v969.md#incidence) | Unique common lines transported with the relevant families. |
| [Finding](#finding) | [v968 Product over edges](../../claims/Yin_C_G0345_v968.md#statement) | Hypotheses with component size n and Q equal to 81, number of factors, degree, height and units. |
| [Finding](#finding) | [v968 Signed factors](../../claims/Yin_C_G0345_v968.md#projection) | Whole-root signs and a nonzero sum with at most three terms for distinct vertex lines. |
| [Finding](#finding) | [v968 Actual degree](../../claims/Yin_C_G0345_v968.md#degree) | Triviality of the torsion ratio on a perfect group and the bound using at most three line signs. |
| [Finding](#finding) | [v264 Labels and class products](../../claims/Yin_C_G0345_v264.md#labels) | Independence, common multiplicity, conjugates, compressed degree, total measure and labels up to sign. |
| [Finding](#finding) | [v264 Lattice image](../../claims/Yin_C_G0345_v264.md#block) | Reduction modulo three for a finite integral action, including the prime three. |
| [Finding](#finding) | [v966 Growing measure](../../claims/Yin_C_G0345_v966.md#statement) | Compressed input, fixed saving, action (2) and first block bound in (3). |
| [Finding](#finding) | [v966 Constant dependence](../../claims/Yin_C_G0345_v966.md#suborbits) | Joint field estimate and uniform choice of constants from (6) to (7). |
| [Finding](#finding) | [v966 Supported factors](../../claims/Yin_C_G0345_v966.md#product) | Independent alternating factors acting on the labels themselves. |
| [Finding](#finding) | [v971 Rectangles](../../claims/Yin_C_G0345_v971.md#statement) | Rectangle hypotheses and line estimates entering the nonfaithful branch of v977. |
| [Finding](#finding) | [v971 Orbit estimate](../../claims/Yin_C_G0345_v971.md#suborbits) | Three actual roots and (7) before any rectangle restriction. |
| [Finding](#finding) | [v971 Rectangle line counts](../../claims/Yin_C_G0345_v971.md#distinct) | Distinguishing column lines and allowing repeated row lines in the input to v977. |
| [Finding](#finding) | [v971 Rank on lines](../../claims/Yin_C_G0345_v971.md#row-rank) | Compression, transfer of the action and averaging on disjoint five-sets applied to distinct image lines. |
| [Finding](#finding) | [v973 Directed graph](../../claims/Yin_C_G0345_v973.md#statement) | Spanning surjection, action on vertices and rank used by the faithful branch of v977. |
| [Finding](#finding) | [v973 Vertex lines](../../claims/Yin_C_G0345_v973.md#distinct) | Distinctness of graph lines and the direct sums at edges. |
| [Finding](#finding) | [v971 First comparison](../../claims/Yin_C_G0345_v971.md#translations) | The odd-order twists at a fixed oriented vector in the formal model. |
| [Finding](#finding) | [v973 Second comparison](../../claims/Yin_C_G0345_v973.md#twists) | The formal endpoint orbit with one twist for each residue. |
| [Finding](#finding) | [v972 Exceptional case](../../claims/Yin_C_G0345_v972.md#statement) | Hypotheses and definition of the weight divisor in the comparison. |
| [Finding](#finding) | [v972 Integral projection](../../claims/Yin_C_G0345_v972.md#divisor) | The one-grid lattice intersection (8), used only for context. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded edition and inspection of the height conventions. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer polynomial, positive leading coefficient, all places, natural logarithms and positivity. |
| [Finding](#finding) | [AV12 product inequality](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, joint fields and individual absolute heights in the input estimates. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Source passages checked and limits of proof inspection. |
| [Finding](#finding) | [v977 decision](../../claims/Yin_C_G0345_v977.md#decision-natural-blocks-and-projected-fields) | Selection of the graph classification and rank inequalities. |
| [Finding](#finding) | [v974 decision](../../claims/Yin_C_G0345_v974.md#decision-local-rank-recognition) | Selection of the canonical map, transfer, square structure and edge bound. |
| [Finding](#finding) | [v973 decision](../../claims/Yin_C_G0345_v973.md#decision-directed-edges-from-a-faithful-row-action) | Selection of the directed graph and formal comparison. |
| [Finding](#finding) | [v972 decision](../../claims/Yin_C_G0345_v972.md#decision-divisors-on-rectangular-arrays) | Scope of the one-grid comparison. |
| [Finding](#finding) | [v971 decision](../../claims/Yin_C_G0345_v971.md#decision-multiplicities-on-row-and-column-lines) | Selection of the rectangle input, rank argument and formal example. |
| [Finding](#finding) | [v969 decision](../../claims/Yin_C_G0345_v969.md#decision-primitive-actions-on-planes) | Selection of the paired classification and incidence conclusions. |
| [Finding](#finding) | [v968 decision](../../claims/Yin_C_G0345_v968.md#decision-descent-from-incident-pairs) | Selection of the signed product and its degree argument. |
| [Finding](#finding) | [v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Selected growth theorem and the correction concerning absolute constants. |
| [Finding](#finding) | [v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the elementary label, compression and lattice arguments. |
| [Finding](#finding) | [R2202](Yin_R_G2202_v1.md#finding) | Independent coverage of v977 for both entrances, both graphs, the size estimates, transport and ranks. |
| [Finding](#finding) | [R2199](Yin_R_G2199_v1.md#finding) | Canonical pairs, transfer of v969, distinct square lines and edge descent in v974. |
| [Finding](#finding) | [R2198](Yin_R_G2198_v1.md#finding) | Isolated coverage of the v971 rectangle conclusions, row rank and formal twists. |
| [Finding](#finding) | [R2197](Yin_R_G2197_v1.md#finding) | Directed graph, vertex lines and formal endpoint comparison in v973. |
| [Finding](#finding) | [R2196](Yin_R_G2196_v1.md#finding) | The single-grid divisor calculation of v972 at its stated scope. |
| [Finding](#finding) | [R2195](Yin_R_G2195_v1.md#finding) | Supplementary row-rank check and disclosure of input decision exposure for v971. |
| [Finding](#finding) | [R2193](Yin_R_G2193_v1.md#finding) | Pairing, assigned fibers, primitive classification, local rank and common lines in v969. |
| [Finding](#finding) | [R2191](Yin_R_G2191_v1.md#finding) | Signed products, fixation through torsion and absolute degree in v968. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Numerical margin and independent actions in v966, including the qualification on (7). |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Uniformity of (6), choice of constants and supported alternating groups in v966. |
| [Finding](#finding) | [R562](Yin_R_G0562_v264.md#finding) | Compression for nonunits, label independence and the lattice argument in v264. |
