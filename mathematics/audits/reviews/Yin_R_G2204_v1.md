---
author: Yin
---

# Independent review of the growing Mahler spectrum over composita and solvable extensions

## Finding

At 2026-12-26T17:52 UTC I found **no unresolved mathematical gap in the full statement and proof of [C345 v979](../../claims/Yin_C_G0345_v979.md#statement)**.
I checked the 19,383-byte working file with SHA-256 `CAF447FECCB0AB2B3A3BF9A872039865D8C8F671ACDC6B3EB0BCC75ABF02FC25`, including both degree ranges, the exact set equality and the strict-record specialization.
Sheng Yin is the human record author.
I was the isolated Codex reviewer and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting the selected input decisions, earlier findings and source inspection reports.
I used no development dialogue, author defenses, drafts, profiles or global summaries.
This finding concerns the intermediate theorem only and makes no Task decision.

The decisive bound is that for \(v\in\mathcal S(L)\setminus\mathcal S(B)\) in (2), some input has a compressed conjugate \(a\) whose orbit under the stabilizer of \(z=a(v)\) has size at most \(2\lceil3/\eta\rceil^2\).
The index calculation counts simple factors even when a factor acts on several inputs.
This is what permits an arbitrary finite family and the absence of field independence.

### Heights and the choice of constants

In a torsion-quotient class of size \(f\), the product is the \(f\)-th power of any member times a root of unity.
Two class products with torsion quotient would already have representatives with torsion quotient.
Transitivity therefore divides the degree by \(f\) while absolute height is multiplied by \(f\), including finite-place contributions for nonintegral numbers.
The compressed conjugates remain distinct under every nonzero power, so each power generates the same field.
Passing to classes up to inversion identifies at most two of these conjugates, with a common fiber size by transitivity.
For torsion the single class product is rational of measure zero, outside the positive spectrum.

At \(t=2\), AV12 gives \(1050\cdot2^5=33600\) and \(2^2\cdot3^2=36\) in (4).
Dependence of \(a_i\) with both \(2\) and \(3\) would give a relation between the two primes by elimination, since \(a_i\) is nontorsion.
For the independent pair the joint degree is \(d_i\), and the rational number has height at most \(\log 3\).
Thus \(c_0=(33600^{36}\log 3)^{-1}\) works in the lower bound for \(M_i\log^{36}(3d_i)\).
Taking an input of least degree gives \(N\le d_*/c_0\) whenever \(c_\eta\le1\).

Write \(k=\lceil3/\eta\rceil\) and \(K=2k^2\).
Given (5), the actual joint degree \(J\) satisfies \(J\le Kn\le 2K d_i^3\).
The product of heights is \(m(v)M_i/(nd_i)\), so for an independent pair (4) and (2) imply
\[
 1\le K\,\frac{m(v)M_i}{d_i}
       \big(33600\log(6Kd_i^3)\big)^{36}
 \le c_\eta K(4\cdot33600)^{36}.
\]
Here \(6Kd_i^3\le(3d_i)^4\) eventually in terms of \(\eta\) alone.
Taking \(c_\eta=1/(2K(4\cdot33600)^{36})\) excludes independence even at the upper endpoint.
The minimum in (2) permits choosing \(i\) after examining the action.
No upper bound on the \(M_i\) enters these estimates.

### The group over the block fields

Restriction from \(H=\operatorname{Gal}(LL_v/\mathbb Q)\) surjects onto each individual splitting group by normality.
For an original root \(x\) and its class product \(y\) one has \(x^{fe}=y^e\) for a common multiple \(e\) of the orders of the within-class quotients.
Over the product's splitting field, adjoining \(\mu_{fe}\) and then all the indicated radicals gives two abelian steps.
The original splitting field is contained in this extension.
The next kernel, from compressed conjugates to labels, embeds in a product of groups of order at most two.
These two kernel calculations in v267 are independent of its bounded-measure hypothesis.
For each input the composite kernel is solvable by extension.
The image of \(W\) on \(L\) embeds in the product of these composite kernels, with solvable restriction kernel by \(v\in\mathcal S(L)\).
Thus \(W\) is solvable for every finite family.

Put \(P=\operatorname{Gal}(LL_v/B)\).
Fixing \(B\) means fixing every block setwise in every input.
The combined signs on those blocks have kernel \(F\) in \(P\), so \(P/F\) is abelian even when the signs are constrained.
If \(F\) had solvable image on all conjugates of \(z\), the same would hold for \(P\).
Lifting to the conjugates of \(v\) adds only a subgroup of the solvable class-product kernel.
Restriction of \(P\) to \(B L_v\) is onto, and its image acts faithfully on the conjugates of \(v\) because it fixes \(B\).
This would give \(v\in\mathcal S(B)\).
In particular \(F\) has nonsolvable image and \(D=F/W\) is nontrivial.

Each projection of \(D\) is normal in \(G_i\) and lies in \(D_i\).
Commuting a normal subgroup with a simple factor on which it projects nontrivially forces it to contain that factor.
Block transitivity thus leaves only the trivial projection or all of \(D_i\).
In fact the trivial projection is equivalent to \(x_i\in\mathcal S(B)\).
In that case the label image of \(P\) factors through \(P/F\), and lifting to the roots of \(x_i\) adds a solvable kernel.
In the full case the image contains \(D_i\), impossible for a quotient of a solvable \(\operatorname{Gal}(B L_{x_i}/B)\).

After dropping the trivial projections, forgetting one simple coordinate in a subdirect product leaves either a full kernel in that coordinate or a graph of a surjection to it.
In the graph case exactly one existing simple factor maps isomorphically onto it, by normality and commutation of their images.
This induction works for unequal degrees and arbitrarily many coordinates.
Consequently \(D\) is a product of simple diagonals \(T_j\).
Surjectivity onto each retained \(D_i\) prevents a diagonal from meeting two blocks of that input.
Conjugation by \(H\) permutes the intrinsic factors and preserves the set meeting each fixed input.
The correspondence with its blocks makes that set a single \(H\)-orbit.
Different inputs may use the very same orbit.

### Large compressed degree

When \(n\ge d_*^3\), we have \(m(v)\le n^{1/3}/c_0\).
The loss exponent \(C_0(\log(3n))^{3/4}(\log(2\log(3n)))^{1/4}\) of v966 is \(o(\log n)\), so the margin \(\tfrac16\log n+\log c_0\) suffices uniformly for large \(d_*\).
The first bound in (3) there gives \(b_z\gg c_0^2 n^{1/3}/\log^{36}(3n)\to\infty\).
The resulting unique minimal normal subgroup \(D_z\) belongs to the faithful label image \(G_z\).
Any nontrivial solvable normal image of \(W\) would contain \(D_z\), which is impossible.
Hence the action of \(F\) on these labels factors through \(D\), and its image is nontrivial since forgetting the individual roots costs only an abelian kernel.

This image is normal in \(G_z\), contains \(D_z\) and is itself a product of simple factors.
Within that product \(D_z\) is normal, so the complementary factors centralize it.
Its centralizer is trivial since each support must be preserved and a natural alternating point stabilizer fixes only its own point.
Thus the image equals \(D_z\).
The map from \(D\) to \(D_z\) respects conjugation by \(H\), since two lifts from \(D\) to \(F\) differ by an element of \(W\).
Its surviving factors correspond bijectively to the block factors of \(D_z\) and form one \(H\)-orbit.
Any input met by one of them uses exactly that orbit, giving \(u_i=u_z\) and, by strict growth of \(b!/2\), \(b_i=b_z\).

For \(b\ge9\) the argument of v270 recognizes single three-cycles by maximal centralizer among elements of order three.
The common disjoint triple counts \(\binom{b-6+s}{3}\) separate intersection sizes \(s=0,1,2\).
The largest families intersecting in two letters recover pairs, and the largest intersecting families of pairs recover individual letters.
Faithfulness on triples then makes every isomorphism between the two alternating actions a relabeling.
In either action a label stabilizer in \(D\) contains every factor except the one moving the label, in particular every factor killed in both actions.
Within the moving factor the two collections of natural point stabilizers agree and distinguish all the letters.
Equality of stabilizers specifies a unique matching of labels and is preserved by \(H\)-conjugation.
This use of v278 requires no prior equality of splitting fields.
The stabilizer of \(z\) fixes its matched label, giving \(|H_z a|\le2\) and \(n\le2u_i b_i\le2d_i\).

### The permutation estimates for \(n<d_*^3\)

Let \(P_0\) act faithfully on at most \(n\) letters with a transitive solvable normal subgroup \(R\).
In a maximal chain of invariant partitions, the action of a coarse part stabilizer on the finer parts inside it is primitive.
Any intermediate invariant partition there would transport consistently to every translate, refining the chain.
For a coarse part \(C\), \(R\cap (P_0)_C\) is normal in \((P_0)_C\) and transitive on \(C\), since an element of \(R\) carrying a point of \(C\) to another point of \(C\) preserves \(C\).
Its induced image is therefore solvable, normal and transitive on the finer parts.

At primitive degree \(a>1\) the last nonzero derived term of this image contains a nonzero characteristic subgroup killed by a prime dividing its order.
It is elementary abelian and normal in the constituent, hence transitive by primitivity and regular by commutativity and faithfulness.
A normalizer element is determined by one point image and its conjugation on this regular subgroup.
The latter has a generating set of size at most \(\log_2 a\), giving order at most \(a^{1+\log_2 a}\) for the constituent.
For \(a\le n\) its logarithm is \(O(\log^2(3d_*))\), smaller than \(\log(b!/2)\) uniformly for \(b\ge d_*^\eta\).
Degree one contributes nothing.

The kernels on successive partitions run from the identity to \(P_0\), with successive quotients embedded in products of the induced groups.
For a subgroup mapping onto a simple group, its intersection with a normal kernel maps either onto that group or trivially.
In the second case the surjection factors through the projected subgroup.
Applying this dichotomy through the chain and then through coordinate projections locates any simple section in one constituent.
The order bound thus excludes each \(T_j\) even as a quotient of a subgroup.

For the other estimate, \([A_b:V_0]\le n\le b^{3/\eta}\) gives \(\log|V_0|\gg b\log b\) at fixed \(\eta\).
A transitive imprimitive action with \(a\) parts of size \(c\), both at least two, has index at least \(2^{(c-1)\lfloor a/2\rfloor}\ge2^{b/6}\).
Matched exchanges have exactly the complementary choices identified in each paired set of parts, and swapping two letters inside a part corrects parity.
This exceeds \(n\).

I checked the primitive case in v973 with its permutation degree replaced by \(b\).
Its deductions after (5) need only \(\log|V_0|/(\sqrt b\log^2 b)\to\infty\).
A minimal normal subgroup \(M\) is transitive, so \(|V_0|\le b|\operatorname{Aut}(M)|\).
The generator bound excludes \(|M|\le b^2\), including the regular case.
For a product of simple factors, full projections of \(M_o\) give diagonals without singletons by transitivity of the point stabilizer on factors, forcing \(|M|\le b^2\).
For proper projections their product is \(M_o\) by maximality of the point stabilizer, giving the Cartesian action.
With \(j\ge2\) factors and \(b=a^j\), the bound \((a!)^j j!\) has logarithm \(O(\sqrt b\log^2 b)\).

The remaining nonregular simple \(M\) has trivial centralizer, since a transitive centralizer would force regularity.
LS99 Theorem 1.3 now applies to the primitive almost simple group.
A bounded base gives polynomial order.
For nonnatural subsets and equal partitions the underlying letter count is respectively \(O(\sqrt b)\) and \(O(\log b)\), both too small for the required order.
For every classical exception the faithful degree bound \(b\ge Q^{d/4}\) in natural dimension \(d\) and module field size \(Q\) gives \(\log|M|\le d^2\log Q=O(\log^2 b)\) outside bounded exceptions.
The automorphism bound then gives \(\log|V_0|=O(\log^4 b)\).
Only the natural action or its complement remains, incompatible with \(V_0<A_b\) proper.
This argument uses neither the row hypotheses of v973 nor an assumed large alternating section of \(V_0\).

Thus \(V_0\) is intransitive.
The index of the stabilizer of an \(s\)-subset is \(\binom bs\) by parity correction.
Since \(\eta(k+1)>3\), \(\binom b{k+1}>d_*^3\) eventually, excluding every invariant subset of size in \([k+1,b-k-1]\).
Without a large orbit all orbits would have size at most \(k\), and the first partial union exceeding \(k\) would have size at most \(2k<b-k\).
The unique large orbit consequently has a nonempty complement of size \(j\le k\), giving index at least \(\binom bj\ge b\).

### The short orbit and the joint field

Set \(U=H_z\), \(V=\pi(U\cap F)\).
Then \([D:V]=[F:W(U\cap F)]\le [F:U\cap F]=|Fz|\le n\).
If \(V=D\), then \(Fz=Wz\), so the image of \(W\) is solvable, normal and transitive in the permutation image of \(F\) on this orbit.
The quotient by that image is a quotient of \(D\).
Every nontrivial such quotient retains a simple factor as a section, excluded by the first estimate.
The image on \(Fz\) would therefore be solvable.
As \(F\) is normal in \(H\), each \(h\) transports \(Fz\) to \(F(hz)\) and conjugates the corresponding permutation images.
The action on all conjugates embeds into the product of these solvable images, a contradiction.

Since \(V\) is proper, full projections onto all simple factors would require a diagonal identification of index at least \(|T_j|>d_*^3\).
Hence there is a deficient factor.
For \(r\) deficient factors the product of their projection indices is bounded by \([D:V]\), by containment in the product of projections.
The second estimate gives \(d_*^{\eta r}\le n<d_*^3\), hence \(1\le r\le k\).
This bound counts a shared diagonal only once.
Conjugation by \(U\) preserves \(V\), so it permutes the deficient factors.
Fix an input met by one deficient factor.
The deficient factors meeting that particular input form a nonempty \(U\)-invariant set, and each occurs on just one of its blocks.
The image of \(V\) there is the corresponding proper projection, and \(U\) transports its unique largest orbit to the largest orbit on the transported block.
The union of complements in that input is therefore invariant, nonempty and of size at most \(k^2\).
Lifting to roots costs at most two per label.
Since \(J_0/\mathbb Q(z)\) is Galois with group \(U\), orbit size gives \([\mathbb Q(z,a):\mathbb Q(z)]=|Ua|\le2k^2\).
Also \(n<d_*^3\le d_i^3\), completing (5).

### Equality of fields and both inclusions of the spectrum

Dependence gives \(z^q=a^p\) for nonzero integers after clearing any torsion.
Each side generates its original compressed field, also for negative powers by inversion.
Thus \(\mathbb Q(z)=\mathbb Q(a)\) as subfields of the given closure.
Carrying \(a\) to \(a_i\) by a rational automorphism carries \(z\) into the saturation in \(E_i=\mathbb Q(a_i)\).

For \(t^q=\zeta a_i^p\) with \(q>0\), cross multiplication proves uniqueness of \(p/q\) by nontorsion.
Products and inverses give an additive image containing \(1\), and \(h(t)=|p/q|h(a_i)\).
In bounded exponent intervals, degree at most \(d_i\) and this height bound give bounded coefficients of the primitive integer minimal polynomial, hence finitely many values.
The least positive exponent generates the image by division with remainder and equals \(1/s\) for a positive integer \(s\).
For a representative \(\rho\) of \(1/s\), \(q=sp\) gives \((\rho^s/a_i)^p=\zeta\).
Thus the quotient itself is torsion in \(E_i\), and any larger extraction would contradict minimality.
This proves \(s=k_i\).

Every representative of nonzero exponent has a power generating \(E_i\) after removing torsion, so has degree exactly \(d_i\).
Its measure is therefore a positive integral multiple of \(M_i/k_i\).
Conversely all positive powers of \(\rho\) have that degree and realize each multiple inside \(E_i\subseteq L\).
Normality of \(L\) gives membership in \(\mathcal S(L)\), while restriction embeds \(\operatorname{Gal}(L L_v/L)\) in \(\operatorname{Gal}(B L_v/B)\).
Together with \(m(v)=m(z)\) this gives both inclusions with precisely the truncation in (3).
For a tower of radicals over a normal base, one can adjoin the requisite roots of unity and the radicals of every rational conjugate radicand at each step over the preceding normal closure.
The successive relative groups are abelian at the cyclotomic and radical steps, so the resulting normal extension is solvable over the base.

Repeated inputs, trivial projections and overlap with the spectrum over \(B\) require no uniqueness.
For a common measure ceiling \(M\), v270 gives \(u_i\ll_M\log^{212}(3d_i)\), so \(b_i\ge d_i/(2u_i)\ge d_i^{1/2}\) eventually with a threshold allowed to depend on \(M\).
A power-stable record has singleton quotient classes.
An extraction with \(k_i>1\) gives a positive measure \(M_i/k_i<M_i\) in degree at most \(d_i\), excluded by the minimum over all degrees through \(d_i\), including equality of degrees.
The specialization is conditional on such records and supplies no degree-independent lower bound or construction of arbitrarily small positive measures.

### Source evidence and limits

I checked the selected decisions and the relevant parts of the fixed findings below at their actual interfaces.
The v966 reviews identify the order of the constants before (7) in their earlier working copy.
The [selected v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) records the local clarification.
I checked the present wording directly.
The estimate in (6) is uniform for \(C_0\ge1\), so fixing \(C_2\) first and taking \(C_0\ge2C_2+1\) gives the margin \(C_0-2C_2\ge1\) when \(m\ge1\).
For \(m<1\) the loss is \(O(\log\log(3d))\) in the logarithm.
This leaves the existential input used above intact.

I accept the external statements at the scope of the retained source evidence.
Smy08, arXiv:math/0701397v2, supplies the normalization on pp. 322–327 and the elementary coefficient bound recorded with it.
The separate issue concerning a resultant plays no role.
AV12, published pp. 355–356 and Corollary 1.6 on p. 359, concerns individual absolute heights in a field of absolute degree \(J\).
LS99, journal pp. 497–501 and 508, supplies the exceptional action list and least faithful degree comparison within v973.
The latter concerns the group invariant even in a subspace action and allows \(Q=q^2\) in the unitary case.
I found no missing source input for these uses.
I used the local source units and cited inspections without reopening the publications, re-auditing the external proofs or performing a fresh full review of every antecedent theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Growing spectrum](../../claims/Yin_C_G0345_v979.md#statement) | All hypotheses, quantifiers, (1)–(3), radical towers, the bounded case and strict records. |
| [Finding](#finding) | [Height reduction](../../claims/Yin_C_G0345_v979.md#reduction) | Constants, both applications of (4), the uniform threshold and endpoint contradiction from (5). |
| [Finding](#finding) | [Normal subgroups](../../claims/Yin_C_G0345_v979.md#normal) | Restriction kernels, parity over the block fields, nonsolvability and diagonal factors across arbitrary inputs. |
| [Finding](#finding) | [Large degree](../../claims/Yin_C_G0345_v979.md#large) | Range of v966, surviving factors, equivariant label matching and actual root degree. |
| [Finding](#finding) | [Permutation estimates](../../claims/Yin_C_G0345_v979.md#permutation) | Transitive solvable normal images in each constituent, simple sections and every small-index case. |
| [Finding](#finding) | [Short orbit](../../claims/Yin_C_G0345_v979.md#small) | Proper projection, transport among orbits, number of deficient factors and invariant complement union. |
| [Finding](#finding) | [Exact measures](../../claims/Yin_C_G0345_v979.md#spectrum) | Power stability, field equality, discrete exponent group, maximal extraction and realization in both directions. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height including finite places, positive measure and fixed-degree coefficient finiteness. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition, scope of normalization and separation from the resultant issue. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Corollary 1.6 for two independent numbers, individual absolute heights and absolute joint degree. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Published statement and the limits of the recorded source proof inspection. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Class sizes, quotient separation, total measure, label fibers and transitivity. |
| [Finding](#finding) | [C345 v267](../../claims/Yin_C_G0345_v267.md#normal) | Solvable original-to-compressed kernel and abelian fiber kernel without size hypotheses. |
| [Finding](#finding) | [C345 v268 diagonals](../../claims/Yin_C_G0345_v268.md#normal) | Subdirect induction for the joint group and the stabilizer image. |
| [Finding](#finding) | [C345 v268 partitions](../../claims/Yin_C_G0345_v268.md#standard) | Matched exchanges and the lower bound for the number of equal partitions. |
| [Finding](#finding) | [C345 v270 bounded case](../../claims/Yin_C_G0345_v270.md#statement) | Block size and independent natural actions under a common fixed measure ceiling. |
| [Finding](#finding) | [C345 v270 automorphisms](../../claims/Yin_C_G0345_v270.md#partition) | Triple supports, recovery of letters, natural point stabilizers and centralizer. |
| [Finding](#finding) | [C345 v278](../../claims/Yin_C_G0345_v278.md#letters) | Equality of stabilizer collections and equivariance in the common product action. |
| [Finding](#finding) | [C345 v279 comparison](../../claims/Yin_C_G0345_v279.md#statement) | Definitions, radical towers and scope of the earlier separated family theorem. |
| [Finding](#finding) | [C345 v279 saturation](../../claims/Yin_C_G0345_v279.md#progressions) | Cyclic exponent image, preservation of degree and realization within one input field. |
| [Finding](#finding) | [C345 v966](../../claims/Yin_C_G0345_v966.md#statement) | Sub-square-root range, natural factors, uniqueness on labels and block lower bound. |
| [Finding](#finding) | [C345 v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Uniformity in the choice of constants before (7) for the application of (1)–(3). |
| [Finding](#finding) | [C345 v966 product](../../claims/Yin_C_G0345_v966.md#product) | Passage from the large minimal blocks to the unique minimal normal subgroup. |
| [Finding](#finding) | [C345 v966 selection](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Scope of the wording correction relative to the two earlier findings. |
| [Finding](#finding) | [C345 v973 sections](../../claims/Yin_C_G0345_v973.md#section) | Alternating simplicity, primitive constituents and successive kernels for subgroup quotients. |
| [Finding](#finding) | [C345 v973 order](../../claims/Yin_C_G0345_v973.md#primitive) | Order comparison after (5), maximal point stabilizer and exhaustion of primitive exceptions. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#degrees) | Classical least degree and natural field convention used in v973. |
| [Finding](#finding) | [LS99 Theorem 1.3](../literature/LS99/Yin_U001.md#almost-simple) | Bounded bases and exceptions in the primitive almost simple case of v973. |
| [Finding](#finding) | [LS99 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Scope of the classical exceptions including linear pairs and orthogonal stabilizers. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Least faithful permutation degree, finite exceptions and unitary field conversion. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Minimum (9) through the current degree over nonzero integer polynomials. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class products, roots above a label and normal closure of a radical tower. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Two solvable restriction kernels at the root and label levels. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Subdirect induction, partition counts and statement scope of the base theorem. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Classical least degree in natural field notation. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Bounded-measure structure, alternating automorphisms and point stabilizers. |
| [Finding](#finding) | [R562 v278](Yin_R_G0562_v278.md#finding) | Matching through intrinsic factors and lifting labels to roots. |
| [Finding](#finding) | [R562 v279](Yin_R_G0562_v279.md#finding) | Saturation and realization for a matched input, excluding reliance on separation. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Growth threshold, compatible constants, orbit bounds and global product in v966. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Uniform estimates, order of constants, natural actions and uniqueness in v966. |
| [Finding](#finding) | [R2197](Yin_R_G2197_v1.md#finding) | Localization of simple sections and the primitive order proof in v973. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Scope of the strict minimum and same-degree competitors in v35. |
