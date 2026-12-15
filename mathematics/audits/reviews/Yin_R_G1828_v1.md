---
author: Yin
---

# Independent review of ordered lattice quotients and the cyclic shear

<a id="finding"></a>
## Whole-proof finding for G0926 v33

At 2026-12-15T08:31 UTC I found the [whole claim](../../claims/Yin_C_G0926_v33.md#statement) mathematically supported, including (1)–(8), the limiting statements and the stated restrictions.
The example shows that a single integral companion shift with small expansion and an orthogonal initial splitting can have a nonzero square-zero commutator on a semistable lattice.
Its total logarithmic Mahler measure is zero.
The rigidity question for the specified normal companions and both alternatives of the Lehmer problem remain open.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `02F2E981372A2D04CEBFA40E32634918CEE1DAF357DA7DC8461BA9A708C73111`.
This finding covers lines 1–385 before any assessment append.
I read the assignment, applicable rules, selected Task and common contract, allocation, fixed candidate and necessary mathematical inputs.
The inputs identify earlier reviews and the Grayson source unit mentions a correction.
I formed my own mathematical findings before reading the earlier project review texts, then compared their bindings and checked the cited passages in the retained editions.
I found no project erratum file.
This review makes no Claim or Task decision.

### Orders, gains and transport

For \(T_i\subseteq X\subseteq T_i+B_i\), any lattice representative of a class in \(X/T_i\) lies in \(X\).
Thus the lattice there is \(L_X/L_{T_i}\), with log covolume \(l(X)-l(T_i)\) by orthogonal projection and multiplication of volumes.
The two complementary integral projections split \(L_{B_i}\), so their images modulo \(T_i\) give the range and kernel in (6).
The corresponding preimages intersect in \(T_i\) and sum to \(T_i+B_i\).
After quotienting by the intersection, projection perpendicular to one subspace contracts the volume of the other, and saturating the sum can only lower its covolume.
This gives the required submodularity sign and \(D\ge0\).
The increments of the unsplit atoms sum to \(l(V)\), so (6) sums to \(\Delta(F)-G_+-G_-\).

For a swap of \(X,Y\) after \(S\), write \(a=l(S+X)+l(S+Y)-l(S)-l(S+X+Y)\).
Directness gives intersection \(S\), hence \(a\ge0\).
The changes for \(Y,X\) are \(a,-a\), and every later prefix sum is unchanged.
A fixed selection therefore changes by \(0\) or \(\pm a\).
Moving the preferred sign forward uses only such swaps, each increasing its own sum by \(a\), and the final preferred sum telescopes to \(l(V_\pm)\).
Thus the sum of the swap gains is exactly \(G_\pm\) for the corresponding initial order.
This proves both nonnegativities and the absolute bound for any selection, including zero children.

In (7) the selected sign stays \(+\) in both orders.
For each atom its first increment minus its second-position increment is precisely (6).
Since \(J\) commutes with \(F\), each \(F\)-child splits integrally by \(J\).
Selecting both descendants of each selected child preserves its increment by telescoping.
Grouping the preferred \(J\)-value globally keeps the original index order and then the local \(F\)-order within each group.
These are exactly the two orders needed for (7) on \(\mathcal P_J\).
For each original order the relevant gain for \(J\) is at most \(\Delta(J)\) by (1), even though the two gains need not coincide.
Subtracting the two changes proves the factor two in the insertion estimate.

The map \(x+T_i\mapsto Ax+AT_i\) is a lattice isomorphism since \(AL_U=L_{AU}\).
In orthogonal representatives its matrix is the diagonal block of the triangular flag map.
In any exterior degree every factor can only decrease its block index or keep it.
Equal source and target counts force equality of the sums of the indices, so only the diagonal terms survive that compression.
The orthogonal sum over counts has norm the maximum of the block norms.
Consequently \(\mathcal E(M)\le\eta\) for the direct sum \(M\) of quotient maps, with no factor for the number of atoms.
Triangularity gives \(\lvert\det M\rvert=1\), so the inverse has the same expansion.
Intertwining identifies both range lattices and both kernel lattices.
Their basis wedges in the two directions bound each absolute log volume change by \(\eta\), including rank zero, while the total log volume stays fixed.
This proves the second bound of (2).

Minimality of \(n\) and conjugation give commutation for every smaller lag.
The mutually annihilating products of projections and complements sum to the identity and split the lattice into the nonzero simultaneous eigenspaces.
For \(j=1\) only transport is needed, also when \(n=1\).
Otherwise insertion uses indices \(0,\ldots,j-1\) of span less than \(n\).
Transport shifts the first preference to \(E_1\) and the old suffix to \(E_2,\ldots,E_{j-1}\), carrying \(E_{j-1}\) as the tested map to \(E_j\).
This gives (3) for every word with the indicated common suffix, including random words, without commuting the two endpoints.

### The nonnormal companion and all its quotients

The triangular lattice basis has determinant one.
If a basis wedge of a nonzero sublattice has a nonzero integer coordinate involving \(v\), that coordinate survives uniquely in the corresponding orthonormal coordinate involving \(u\).
If all such coordinates vanish, the wedge already has integer orthonormal coordinates.
Hence its norm is at least one in every rank, giving semistability and zero slope spread.

The cyclic images of the \(e_i\) and \(v+e_0\) generate the lattice.
Along the cycle the differences of successive coefficients in \(v-u\), including the wrap with the added \(e_0\), give \(Au-u=q^{-1}\sum_i e_i\).
The zero-sum subspace is isometric under \(A\).
On \(f,u\) the shear with \(t=q^{-1/2}\) has squared singular values of product one and sum \(2+t^2\).
The positive log contribution is \(\log(\sqrt{1+t^2/4}+t/2)=\operatorname{arsinh}(t/2)\to0\).
The two products with the transpose differ on their diagonals.

The initial orthogonal projection kills \(v\) and preserves the lattice, giving \(\delta=0\).
Conjugation selects \(e_{j\bmod q}\) on the cyclic span.
From \(E_jA^jv=0\), the sum of the first \(j\) cyclic vectors contributes nothing for \(j<q\) and contributes \(e_0\) at \(j=q\).
Thus \(E_jv=0\) before \(q\) and \(E_qv=-e_0\).
The first \(q\) maps are diagonal in the lattice basis.
The commutator at \(q\) kills all \(e_i\) and sends \(u\) to \(-e_0\), proving the least lag, norm and square in (4).

Every line atom contributes zero because \(E_q\) kills its generating class, even after the plane has occurred.
On the plane quotient the projected lattice basis \(e_0,v_T\) is orthogonal of lengths \(1,s_T\).
The endpoint maps preserve the prefix and plane, so descent respects their commutator.
The range and kernel of the induced \(E_q\) have primitive generators \(e_0,v_T+e_0\), with product of lengths \(\sqrt{1+s_T^2}\) against area \(s_T\).
The commutator sends \(v_T\) to \(-e_0\) and kills \(e_0\).
The shortest length is one, so the polygon has slopes \(0,\log s_T\), coincident when \(s_T=1\).
This verifies (5) for every subset of preceding lines, also for \(q=2\).

The lower polygon gives a log volume of at least \(k\lambda_{\min}\) for a rank-\(k\) image.
Subtracting the log volume of a primitive kernel of corank \(k\) from the total gives at most the last \(k\) units of polygonal rise, hence at most \(k\lambda_{\max}\).
The kernel of an integral endomorphism is primitive since its image is torsion-free.
Comparing these volumes across the map on the quotient gives \(\|N\|^k\ge e^{-kw}\) for \(k>0\), with no saturation assumption on the image.
Here \(\|C_H\|e^{w_H}=1\).
The product contains the unit line and projects orthogonally onto the lattice generated by \(v_T\), so its spread is at least \(\log s_T\).

With the plane first, \(s_T^2=q/3+1/2+1/(6q)\), giving \(D\sim3/(2q)\) and \(w_H=\tfrac12\log(q/3)+o(1)\).
With the plane last, \(s_T=1\) gives \(D=\tfrac12\log2\).
For arbitrary order laws,
\[
 \mathbb E D\ \ge\ \tfrac12\log(1+e^{-2K})\,\Pr(w_H\le K)
 \qquad(K\ge0).
\]
Thus vanishing expected cost forces divergence of the spread in probability, and (5) gives the deterministic implication directly.

For \(j<q\) the first differing bit between line \(i<j\) and the zero word is \(i\), so that line follows the large atom exactly when \(\sigma_i=0\).
Removing the real components along \(e_j,\ldots,e_{q-1}\) leaves the orthogonal vector \(z\) in the claim.
The induced map kills the projected \(v\), hence takes \(z\) to \(-(j/q)e_j\).
Its only nonzero row in unit coordinates has squared length \(1+(j/q)^2/\|z\|^2\).
The quotient lattice stays fixed during this real coordinate calculation.
The angle formula gives (8) from \(j=1\) with empty sum to \(j=q\) by (5).
For all preferences equal to one, differentiating \(\tfrac12\log(1+x^2)\) bounds each successive difference by \(1/(2q)\), consistent with the final value \(\tfrac12\log2\).

### Arithmetic scope and sources

The successive differences of the orbit basis are precisely \(e_0,\ldots,e_{q-1}\).
Together with \(v\) they give a unimodular basis change.
Since \(A^qv-v\) is fixed, the last column represents \(A^qv+Av-v\), giving the full companion polynomial \((X-1)(X^q-1)\).
In general the last column recovers every coefficient below the monic term, including denominators.
The \(g-1\) disjoint pairs and central coordinate of the reciprocal perturbations give rank \(g\) at degree \(2g\).
This uses only the observation space of C910 v16.

All the example's roots have modulus one and \(1\) is repeated.
For a normal automorphism the singular values are the eigenvalue moduli with multiplicity, so expansion equals the total logarithmic measure.
The example has positive expansion, zero measure and a reducible polynomial.
Under the hypotheses of v31 every positive power of the root generates the full field, excluding a nontrivial permuted rational decomposition since some power would fix each summand.
Consequently the exact negation of uniform rigidity requires that for every \(\epsilon>0\) there exist a normal unit companion satisfying all the v31 hypotheses and a nontrivial integral idempotent with \(0<m(P)<\epsilon\) and \(\Delta(E)<\epsilon\).
Such witnesses would give a genuine shrinking sequence.
The example excludes only the inference to commutativity under the weaker assumptions.
Obtaining cheap splittings on a subsequence of every hypothetical shrinking family remains a separate obligation.

I checked the opening comparison with v31 as well.
Each crossed sample uses independent bits for its children.
Adding the four submodular inequalities bounds the crossed difference by the quotient angle cost, at most \(\delta\) for \(E_0\).
Taking expectations gives the full refinement bound because the two crossed samples have identical marginals and the centering terms cancel.
At bias \(1/2\), transport and one refinement therefore give a quotient for each atom with last cost at most \(2\delta+4\mu\) and first cost at most \(\delta\).
The map \(b\mapsto b+T\) intertwines the restriction of the commutator to the atom with its action on the quotient and is bijective by directness.
Writing the commutator as one quarter of the commutator of the two involutions gives spectral radius at most \(e^s/2\), with \(s<1/5+2/5<\log2\) at the stated thresholds.
Integrality then precludes a nonzero eigenvalue by the constant term after removing zero roots.
This contextual result supplies no vanishing conclusion for a nilpotent map.

I found the source identifications adequate at the uses checked.
Grayson, §1, printed pp. 605–610, gives the quotient volume rule, submodularity direction, slope sign, lower polygon and semistability conventions.
The scan agrees with the corrected finite-fibre reading of Lemma 1.15 in R1491.
For the idempotent block in v31, lifting the kernel graph multiplies volume by \(\det(I+D^*D)^{1/2}\), the product of the positive singular values since \(FF^*|_{\operatorname{im} F}=I+DD^*\).
This agrees after complexification with Faßbender and Halwaß, Lemma 2.2 and Theorem 2.3, where \(t=\tan\psi\) gives \(\sqrt{1+t^2}=\sec\psi\).
The local arguments supply the formulas.
I checked the relevant source passages without auditing either paper in full.

The pre-assessment prefixes for v31 and C910 v16 match the hashes in R1827 and R1668.
I could not recover the historical R1491 candidate hash from the present v1 text before its assessment.
I checked the needed v1 statements and arguments directly in the current file, SHA-256 `BE82CB0540C60E1171006EB7CB58177063A78441DDB47FF561772D264EA6D4B1`, and compared the scoped evidence in R1491 and R1827 without assuming historical byte identity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered quotients](../../claims/Yin_C_G0926_v33.md#statement) | Entire fixed claim, definitions, hypotheses, (1)–(2), both signs and arbitrary fixed selections. |
| [Finding](#finding) | [Window orders](../../claims/Yin_C_G0926_v33.md#shift) | Least lag, shared suffix and the pointwise bounds (3) for all words. |
| [Finding](#finding) | [Every order](../../claims/Yin_C_G0926_v33.md#obstruction) | All ranks in the family, formulas (4)–(5) and the deterministic limit. |
| [Finding](#finding) | [Adjacent swaps](../../claims/Yin_C_G0926_v33.md#rearrangement) | Induced lattices, (6), submodularity, telescoping and the selected increment bound. |
| [Finding](#finding) | [Insertion](../../claims/Yin_C_G0926_v33.md#insertion) | Both orders in (7), commuting refinements, zero descendants and the first bound of (2). |
| [Finding](#finding) | [Flag transport](../../claims/Yin_C_G0926_v33.md#transport) | Quotient maps, exterior compression, determinant, inverse and the second bound of (2). |
| [Finding](#finding) | [Shift proof](../../claims/Yin_C_G0926_v33.md#recursion) | Commuting products, first step, endpoint indices and translation of preferences. |
| [Finding](#finding) | [Lattice and shear](../../claims/Yin_C_G0926_v33.md#construction) | Covolume, semistability, integral inverse, orthogonal blocks, nonnormality and expansion. |
| [Finding](#finding) | [First failure](../../claims/Yin_C_G0926_v33.md#commutator) | Integrality, conjugate actions, least lag, sign, norm and square. |
| [Finding](#finding) | [Plane quotient](../../claims/Yin_C_G0926_v33.md#quotients) | All orders, primitive generators, slopes, product lattice, equality in the norm bound, extreme orders and random laws. |
| [Finding](#finding) | [Intermediate costs](../../claims/Yin_C_G0926_v33.md#intermediate) | Real representatives, singular value, (8), empty sum, final plane and accumulation. |
| [Finding](#finding) | [Companion](../../claims/Yin_C_G0926_v33.md#polynomial) | Unimodular orbit basis, last column, full rank, measure, missing hypotheses and exact logical limits. |
| [Finding](#finding) | [Project and source inputs](../../claims/Yin_C_G0926_v33.md#provenance) | Earlier lattice construction, mathematical attribution and extent of prior evidence. |
| [Finding](#finding) | [Lattice conventions](../../claims/Yin_C_G0926_v1.md#statement) | Primitive lattices, semistability, singular values, degree zero and normal expansion only. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, quotient volume, (3), polygon and extreme slope bounds. |
| [Finding](#finding) | [v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selection of the filtration argument and the two R1491 findings. |
| [Finding](#finding) | [Earlier claim](../../claims/Yin_C_G0926_v31.md#statement) | Question and scope of the comparison. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Definition on the original lattice and subquotients. |
| [Finding](#finding) | [Decomposition](../../claims/Yin_C_G0926_v31.md#bernoulli) | Integral atoms, refinement and the two sampling bounds used in the opening comparison. |
| [Finding](#finding) | [Normal hypotheses](../../claims/Yin_C_G0926_v31.md#companion) | Positive measure, power degrees, first lag and the thresholds in (4) of v31. |
| [Finding](#finding) | [Idempotent metric](../../claims/Yin_C_G0926_v31.md#metric) | Primitive quotient, graph volume, (6)–(8), rank-zero convention and singular-value attribution. |
| [Finding](#finding) | [Earlier transport](../../claims/Yin_C_G0926_v31.md#transport) | Two-sided volume change and one conditional split for the comparison. |
| [Finding](#finding) | [Crossed samples](../../claims/Yin_C_G0926_v31.md#crossing) | Child marginals, submodular sum and expected increment in the comparison. |
| [Finding](#finding) | [Commuting windows](../../claims/Yin_C_G0926_v31.md#window) | Integral products, absence of permuted decompositions, first failure and refinement estimate. |
| [Finding](#finding) | [Spectral comparison](../../claims/Yin_C_G0926_v31.md#nilpotence) | Choice of quotient, similarity, involutions, integrality and the strict threshold. |
| [Finding](#finding) | [Rank argument](../../claims/Yin_C_G0926_v31.md#atom) | Only the volume comparison in (11) before substituting a bound on the slope spread. |
| [Finding](#finding) | [Earlier example](../../claims/Yin_C_G0926_v31.md#example) | Triangular basis and exterior-coordinate argument as construction provenance only. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0926_v31.md#scope) | Precise quantifiers, failure of the implication and the separate splitting requirement. |
| [Finding](#finding) | [v31 decision](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Identification of the argument, sources and R1827 selection. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal convention at even degree only. |
| [Finding](#finding) | [Arithmetic observations](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rational affine rank of the full column only. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the observation statement and selected R1668 review. |
| [Finding](#finding) | [Grayson conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Integer lattice case, projection metric, polygon and semistability. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Saturation and index in Lemma 1.15, including the corrected reading. |
| [Finding](#finding) | [Grayson edition](../literature/Gra84/readme.md#edition) | Retained journal scan and page correspondence. |
| [Finding](#finding) | [Gra84](../../literature/pdf/Gra84.pdf#page=7) | Printed pp. 605–610, Lemma 1.8, Definitions 1.9–1.10, Theorem 1.12(ii), Discussion 1.16 and filtration conventions through Definition 1.23. |
| [Finding](#finding) | [Gra84 p. 608](../../literature/pdf/Gra84.pdf#page=10) | Wording of Lemma 1.15 in the scan identified by R1491. |
| [Finding](#finding) | [FH24](../../literature/pdf/FH24.pdf#page=3) | arXiv 2403.05214v1, pp. 1–4, edition, idempotent blocks (2.2)–(2.4), Lemma 2.2 and Theorem 2.3 for singular values. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Earlier independent checks of expansion, filtration and quotient bounds at their mathematical scope. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding source reading of Lemma 1.15 on printed p. 608. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent evidence for the v31 interfaces above, the v1 volume estimates and source attributions. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence on the reciprocal perturbation space and injectivity at full rank. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective for scope comparison. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total measure only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer polynomial domain, multiplicities, leading coefficient and both alternatives for comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the selected common contract. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 objective and full arithmetic observation requirement only. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Route context only. |
