---
author: Yin
---

# Independent review of missing Walsh patterns on disjoint blocks

<a id="finding"></a>
## Independent finding on the full argument

At 2026-12-29T03:43 UTC I found the full [C933 v218 argument](../../claims/Yin_C_G0933_v218.md#statement) valid at its stated scope.
The determinant estimate holds on one dyadic tail for each fixed admissible polynomial, uniformly in the integer array, the disjoint blocks and the allowed integer \(r\).
The asymptotic conclusions take the upper limit on that tail before the measure tends to zero.
The estimate for the full distance assumes that every permitted word of weight \(R(c)\) occurs.

I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I checked the 19,041 bytes before assessment with SHA-256 `CDBF4C7986797E784293E5B5FD5389E800B7C27229EB2C8147E610D82D4DC727`.
I received the fixed input, scope and assignment context without development discussion or prior conclusions.
I formed and reported my first findings from the candidate and the necessary mathematical passages of v37, v38 and v215 before consulting assessments, review findings and source evidence.

### Cost on one block and on a product

Walsh inversion in the complementary variables tests all extensions of a block index at once.
The product of the actual projections with free remaining bits contains \(S\), so separate minimization gives a lower bound for \(\rho(c)\).
With exactly one omitted pattern every neighbor of that pattern is present, and the mean distance on the block is \(2^{-k}\).

For (3) the greedy independent rows span each weight prefix when its scan ends, even for ties or zero rows.
The lowest weight contributes exactly \(h t_m\) regardless of its sign.
Normalizing the characters in counting measure gives the diagonal bound \(Q_{xx}\le |T|/2^k\) for the orthogonal projection onto each subspace \(W\) of the Walsh space.
The compression to \(J\) has the rank of the restriction to \(J\), and its eigenvalues \(u\) satisfy \(0\le u\le1\) and \(u-u^2\le\mathbf1_{\{u>0\}}-u\).
Thus the rank minus the trace dominates \(\operatorname{tr}(Q_{JJ}-Q_{JJ}^2)\), which counts the squares of the entries across the cut once.
Summing against the gaps between consecutive weights assigns each unordered pair its absolute weight difference.
For distinct words this difference is twice the absolute value of a signed sum on the labels where they differ, hence has mean at least \(2A(k)\).
The total off-diagonal square mass over ordered pairs is at least \(h(1-|T|/2^k)\).
Together with the lower bound \(-k|\bar w|\) on each mean coordinate weight this proves (4), including the full projection.

For (5) the prefix ranks give the required dimension inequality on every subspace, with the mean minimum weight removed.
Every retained \(A_\nu\) has full row rank, so (6) is continuous on \(X\succeq I\).
On an escaping subsequence the limiting orthonormal basis gives one nonzero maximal minor per map, bounded away from zero along that subsequence.
The chosen columns through each prefix have precisely the rank on that limiting prefix.
Summation against the nonnegative successive log eigenvalue differences therefore bounds (6) below by \(\varepsilon\log\det X-O(1)\), which diverges since all eigenvalues are at least one.
This also works for an empty list of maps, when \(\tau=0\).
The positive rank-one directions at the minimum stay feasible, so the one-sided derivatives give \(\sum_\nu p_\nu P_\nu\succeq(\tau-\varepsilon)I\).

Each change of coordinates is fixed across all \(b\).
At a given \(b\) the nested row spans give eigenvectors of weight \(t_j\) in the corresponding prefix, including the final span.
Tensor products of these vectors expand in coordinate rows of at least the summed weight.
Compressing each spectral projection to the transformed subspace gives trace at most its rank there, bounded in turn by the restricted prefix rank.
Formula (3) thus bounds the trace of the operator sum even when some weights are negative.
The invertible change identifies all original subspaces with the transformed ones and preserves their coordinate basis tests.
For any fixed finite number of factors the total error per dimension is at most that number times \(\varepsilon\), which can tend to zero before any level limit.
Linearity of the average suffices for the common \(b\).

### The complementary rows

Restricting the full Walsh expansion at a fixed \(y\) puts each column in the tensor space, with no factorization of \(c\) required.
Sets of \(h\) independent rows correspond precisely to bases of coordinate restrictions on the column space.
Every such set spans the same row space, so its Gram determinant differs from that of any fixed set by a constant positive square independent of \(b\).
This permits a fixed minimizing integral row set even though the maximizing set for \(\Phi_b\) can vary.
The selected weighted squared norms have product at least \(\exp(\Phi_b(W))\det G_b(I_0)\) by the Gram determinant inequality.
The arithmetic mean bound then gives (8) with \(+\log h\).

Fixing the block coordinates in a row leaves degree at most \(D-r\) on the complement.
Extending at a common word multiplies by an indicator of degree \(M\), preserves integrality and independence, and gives order at least \(\max(0,r-M)\) by v38 (13).
These rows form a basis of their generated lattice, for which v38 (14) requires no saturation.
The extension adds \(h f_b(x^0)\) to the log determinant, of mean \(-hM|\bar w|\).
Removing this term cancels the loss in (7), while the rank term cancels that of (8).
Replacing the order bound by \(r-M\) costs at most \(2M\log2\) relative to \(2r\log2\).
Retaining precisely the blocks with positive surplus gives (1), including equality at the cutoff, \(r=0\), \(r=D-R(c)\), an empty family and a one-point complement.
The only level threshold here is that of v38 (14).

### Small blocks and the top layer

Under the two selection bounds, v38 (4) gives the budget \(7\mu D+g\log2\).
For \(K=o(L)\) the absolute constant in v215 (3) works simultaneously for the finitely many cardinalities through \(K\) at each fixed \(P\), since \(\log(1/(K\mu))=L-\log K\sim L\).
Taking a common tail after fixing \(K\) gives \(A(K)\ge c_0 L\) with a reduced absolute constant.
For \(K2^K=o(L)\), every positive \(p_i\) on a block of size at most \(K\) absorbs the loss because \(p_i\ge2^{-K}\).
The estimates for the distance and the covered coordinates follow from \(\rho_i\le Kp_i\) and \(\mathbf1_{\{p_i>0\}}\le2^Kp_i\), respectively.
Under the explicit density condition the same absorption yields the first two bounds of (2) for the selected blocks with \(K=o(L)\).
The term \(g/(\mu D)\) vanishes in the first limit.
Every further block with a missing word meets the union of a maximal disjoint family of such blocks.
With multiplicity at most \(B\), this bounds the union of all nonvacuous restrictions by \(KBm_0\), giving the stated smallness under \(BK^2 2^K=o(L)\).
With no nonvacuous restrictions the union is empty.

Fixing the covered pattern of a top word permits every completion of weight \(j-u\) by the full allowed layer hypothesis.
The binomial variance bound on the complement gives the stated distance estimate with coefficient \(3/2\) on \(m\).
For \(j>D/2\) the floor in \(r_D\) costs at most one extra bit.
For \(j\le D/2\), (1) at \(r=D-j\) first gives \(j\ge D/3\) for small enough \(\mu\) and large enough \(N\).
Both bit counts then start at least \(D/3\), and \(m\le D/12\) eventually, giving probability at least \(4^{-m}\) for the prescribed pattern.
Using this fraction in v38 (5) and dropping the nonnegative \((D-2r_D)\log2\) yields the claimed bound on \((D-2j)H_N\).
Here \(H_N\ge\mathbb E_a|w_a|-\log2=A(1)-\log2\gg L\).
After division by \(\mu D\), the variance and floor errors vanish at fixed \(P\), and the remaining relative degree error tends to zero in the second limit.
These estimates are uniform over the indicated choices and do not bound arbitrary interactions among the projections.

### Sources and limits

I checked the applicable decisions, independent relationships and bindings of R1896, R1902 and R2568.
The mathematical bodies of v37 and v215 match the reviewed digests, and the v38 body matches after omitting the documented addition of the ODo14 citation key.
On the unit circle the trace conversion changes neither the absolute quotient nor the mean logarithms.
I checked the layer and trace bounds and the local order and Gram determinant arguments of v38, retaining its accepted independence input on a fixed polynomial's tail.
In particular the Ope26u relative Theorem B input retains the equal-field three-term scope, one height normalization and the recorded limits of external verification.
I used only the signed weight separation from v215, with no inference about Walsh support from its bound for vertex support.

I checked André's journal statement and definition on pp. 633 and 646.
The decreasing left-continuous filtration has breaks \(-t_j\) with multiplicities the successive prefix rank increments on \(W\), giving maximal slope \(-|\mathcal B|s(V)\).
Adapted bases for the induced filtrations extend to adapted ambient bases, so the induced tensor filtration agrees with addition of coordinate weights.
Theorem 0.5 therefore supplies the attribution for (5).
The local proof uses the coordinate variation of v203 and the compactness idea recorded for Gur04 as methods, without invoking their full conclusions.
I found no unresolved source issue for these uses.
I did not re-audit the external proofs or the entire upstream chains, run a formal verification or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v218.md#origin) | Distance target and distinction between local exclusions and the full support. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v218.md#statement) | All assumptions, fiber test, distances, uniform (1), endpoints and selection budget. |
| [Finding](#finding) | [Small blocks](../../claims/Yin_C_G0933_v218.md#consequences) | All three bounds in (2), deletion, density alternative and ordered limits. |
| [Finding](#finding) | [Top layer](../../claims/Yin_C_G0933_v218.md#layer) | Both overlap regimes, full allowed layer, binomial error and both degree ranges. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v218.md#weights) | Greedy ranks, projection deficit, signed differences and (3)–(4). |
| [Finding](#finding) | [Tensor estimate](../../claims/Yin_C_G0933_v218.md#tensor) | Filtrations, coercivity and variation of (6), spectral comparison and (5) with common averaging. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0933_v218.md#complement) | Row bases, (7)–(8), integral extension, rank and mean cancellation and width loss. |
| [Finding](#finding) | [Walsh convention](../../claims/Yin_C_G0933_v37.md#statement) | Full cube, weight normalization and common array. |
| [Finding](#finding) | [Target](../../claims/Yin_C_G0933_v37.md#criterion) | The three inequalities in (9) and the record quantifiers. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0933_v37.md#degree) | Orthogonality, degree and integral divisibility. |
| [Finding](#finding) | [Trace setup](../../claims/Yin_C_G0933_v38.md#statement) | Admissibility, labels, orders, weights, energy and degree cutoff. |
| [Finding](#finding) | [Layer estimates](../../claims/Yin_C_G0933_v38.md#maximal) | Equations (4) and (5) including the range of the latter. |
| [Finding](#finding) | [Lattices](../../claims/Yin_C_G0933_v38.md#lattice) | Common tail, integral basis and minimum orders. |
| [Finding](#finding) | [Weighted characters](../../claims/Yin_C_G0933_v38.md#proof) | Maximal coefficient contribution used for (5). |
| [Finding](#finding) | [Trace cost](../../claims/Yin_C_G0933_v38.md#trace) | Normalization and both bounds on the arithmetic cost. |
| [Finding](#finding) | [Layer proof](../../claims/Yin_C_G0933_v38.md#layers) | Top fraction and central coefficient bound for (5). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0933_v38.md#places) | Degree component of (13) at every dyadic place. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0933_v38.md#minor) | Equation (14), integral minor and local normalization. |
| [Finding](#finding) | [Gram argument](../../claims/Yin_C_G0933_v38.md#gram) | Translated minors, archimedean normalization and rank loss in (14). |
| [Finding](#finding) | [Arithmetic inputs](../../claims/Yin_C_G0933_v38.md#inputs) | Two-level independence and retained external scope. |
| [Finding](#finding) | [Grid convention](../../claims/Yin_C_G0933_v215.md#test) | Identical quotient weights and polynomial hypotheses. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v215.md#separation) | Uniform signs and distinct labels in (3), absolute constant and fixed cardinality. |
| [Finding](#finding) | [Coordinate change](../../claims/Yin_C_G0933_v203.md#determinants) | Variation of row coordinates as a method only. |
| [Finding](#finding) | [Eigenbases](../literature/Gur04/Yin_U002.md#capacity-definition) | Compactness argument in the local capacity reconstruction only. |
| [Finding](#finding) | [André edition](../literature/And11/readme.md#edition) | Journal edition and stated attribution scope. |
| [Finding](#finding) | [Additivity](../../literature/pdf/And11--journal.pdf#page=5) | Theorem 0.5, (6), p. 633, for nonzero multifiltered spaces. |
| [Finding](#finding) | [Filtrations](../../literature/pdf/And11--journal.pdf#page=18) | Section 6.2(3), p. 646, real jumps and slope normalization. |
| [Finding](#finding) | [External revision](../literature/Ope26u/readme.md#edition) | Family 383 solution and revision used upstream. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B with three terms and relative degree one. |
| [Finding](#finding) | [Heights](../literature/Ope26u/Yin_U001.md#normalization) | One degree normalization for the unit triple. |
| [Finding](#finding) | [Acceptance limits](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external evidence without new replay. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Independent coverage of the v37 target and degree convention. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | Independent coverage of the v38 estimates and their arithmetic inputs. |
| [Finding](#finding) | [R2568](Yin_R_G2568_v1.md#finding) | Independent coverage of v215 (3) and its grid and height inputs. |
