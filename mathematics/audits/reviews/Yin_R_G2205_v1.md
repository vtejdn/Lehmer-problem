---
author: Yin
---

# The Mahler spectrum over linked splitting fields and solvable extensions

## Finding

**I find no unresolved mathematical gap in the statement or any of the six argument sections of [C345 v979](../../claims/Yin_C_G0345_v979.md#statement).**
The field equality concerns the two matched class products.
Formula (3) gives an equality of sets of positive total logarithmic measures, allowing all overlaps.
The formula supplies no input-independent positive lower bound on the two contributions.
This is an intermediate proof review and gives no verdict on the unrestricted Lehmer problem.

At 2026-12-26T17:52 UTC I completed this isolated independent review for Sheng Yin, the human record author.
I was the Codex reviewer and had no role in developing or repairing the proof.
I checked the entire working candidate with SHA-256 `CAF447FECCB0AB2B3A3BF9A872039865D8C8F671ACDC6B3EB0BCC75ABF02FC25`.
The assignment identified the interfaces to challenge.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their selected decisions, earlier review findings and supplementary source evidence.
I used no development dialogue, author defense, drafts or global summaries.

### Heights and a sufficient orbit bound

For a torsion-quotient class of size \(f\) containing \(x\), its product is \(x^f\) times a root of unity.
The classes have equal sizes by transitivity.
A torsion quotient of two products forces a torsion quotient of their representatives, so there is one distinct conjugate per class even after taking any fixed positive power.
Compression divides the degree by \(f\) and multiplies the absolute logarithmic height by \(f\), including the contributions from finite places.
This preserves the total measure, and every nonzero power of the product generates its field, using inversion for negative powers.
For a root of unity the single class has product \(\pm1\).
In the positive-measure case identifying a class modulo torsion with its inverse leaves a common fiber size \(w\in\{1,2\}\) over the labels.

Specializing to two coordinates gives \(1050\cdot 2^5=33600\) and \(2^2\cdot3^2=36\) in AV12, Corollary 1.6.
If \(a_i\) depended on both 2 and 3, eliminating the nonzero powers of \(a_i\) would give a relation between these two primes.
With the independent prime the joint degree is \(d_i\), so one can take
\[
 c_0=(33600^{36}\log 3)^{-1},
 \qquad M_i\log^{36}(3d_i)\ge c_0.
\]
Using the input attaining \(d_*\) in (2) gives \(N\le d_*/c_0\) for \(c_\eta\le1\).

Write \(z=a(v)\), \(n=\deg z\), \(k=\lceil 3/\eta\rceil\) and \(K_\eta=2k^2\).
For \(J_0=L L_v\) and \(H=\operatorname{Gal}(J_0/\mathbb Q)\), the stabilizer \(U=H_z\) has fixed field \(\mathbb Q(z)\).
For a conjugate \(a\) of \(a_i\), its orbit under \(U\) has size \([\mathbb Q(z,a):\mathbb Q(z)]\).
If this is at most \(K_\eta\) and \(n\le2d_i^3\), the absolute joint degree \(J=n|Ua|\) is at most \(2K_\eta d_i^3\).
For \(6K_\eta\le81d_i\) we have \(\log(3J)\le4\log(3d_i)\).
Independence would therefore imply
\[
 1\le J\frac{m(v)}n\frac{M_i}{d_i}(33600\log(3J))^{36}
 \le c_\eta K_\eta(4\cdot33600)^{36}.
\]
Taking \(c_\eta=(2K_\eta(4\cdot33600)^{36})^{-1}\) excludes independence even at the upper endpoint of (2).
Here (2) is used again for the matched index, which need not minimize the degree or the ceiling.

### The joint label action

For a class product \(y\) each root \(x\) in its class satisfies \(x^{fr}=y^r\) for a common multiple \(r\) of all within-class torsion orders.
Over the splitting field of the products, adjoining the required roots of unity and then all these radicals has two abelian steps.
The kernel down to the class products is therefore solvable, and the next kernel embeds in a product of groups of order at most two.
These assertions use no bound on measure or degree.
Likewise, for towers over a normal base, including all conjugate radicands at each step ensures a normal extension over \(\mathbb Q\) with solvable relative group.

The kernel on \(L\) embeds by simultaneous restriction in the product of the individual label kernels, irrespective of intersections among the fields.
The kernel over \(L\) in \(J_0\) is solvable by hypothesis, so \(W\) is solvable.
Each block kernel is normal, so each \(B_i\) and their compositum \(B\) are normal over \(\mathbb Q\).
Put \(P=\operatorname{Gal}(J_0/B)\).
It consists of the elements fixing every block setwise in every input.
The signs within the blocks define a homomorphism on \(P\) with kernel \(F\).
Hence \(P/F\) is abelian even if the parity choices are constrained.
If \(F\) had solvable image on the conjugates of \(z\), so would \(P\), and the class-product kernel would give solvable image on the conjugates of \(v\).
That last image is \(\operatorname{Gal}(B L_v/B)\) by restriction, a contradiction.

Each individual projection of \(H\) is onto \(G_i\) by normality of the splitting fields.
Each \(D_i\) is normal in \(G_i\) because block permutations transport the alternating factors, so their product has normal preimage \(F\) in \(H\).
Consequently \(D=F/W\) in its joint realization projects to a normal subgroup of \(G_i\) inside \(D_i\).
Commuting with a simple coordinate having nontrivial projection forces the entire coordinate into this projected subgroup.
Transitivity on blocks then gives either trivial projection or all of \(D_i\).
In particular one cannot assume that every input survives.

On the remaining coordinates the subdirect induction works for unequal simple groups as well.
Deleting a coordinate has full or trivial kernel in that coordinate by simplicity.
In the trivial case the graph homomorphism onto the deleted group receives commuting normal images from the existing simple factors, exactly one of which maps isomorphically onto it.
This accounts for links of any multiplicity.
Two coordinates of the same surviving input cannot use the same diagonal factor because their joint projection is full.
The factors acting on that input form exactly one \(H\)-orbit, since their supports there are its blocks and conjugation transports them transitively.
The action on factors is intrinsic to \(D\) and needs no splitting of \(F\) over \(W\).

### The case \(n\ge d_*^3\)

Here \(m(v)\le n^{1/3}/c_0\).
With \(L_n=\log(3n)\), the loss exponent in v966 is \(C_0 L_n^{3/4}\log(2L_n)^{1/4}=o(\log n)\).
It is eventually at most \((\log n)/6+\log c_0\), proving its hypothesis uniformly up to the boundary.
Its first bound in (3) gives \(b_z\gg c_0^2 n^{1/3}/L_n^{36}\to\infty\).

In the faithful label image \(G_z\) every nontrivial normal subgroup contains its unique minimal normal subgroup \(D_z\).
Since \(D_z\) is nonsolvable, the solvable normal image of \(W\) on these labels is trivial.
The image of \(F\) remains nontrivial because the kernel on passing from the conjugates of \(z\) to their labels is abelian.
This normal image is a quotient of \(D\), hence a product of simple factors containing \(D_z\).
As a normal subgroup of this product, \(D_z\) is a subproduct.
Any complementary factor centralizes it, but a commuting permutation preserves each individual support and fixes each letter there since its alternating point stabilizer fixes only that letter.
Thus the image equals \(D_z\).

The surviving factors in \(D\) correspond bijectively and equivariantly to the factors in \(D_z\).
They form one \(H\)-orbit, so taking any input touched by one of them gives exactly this orbit on that input.
Hence \(u_i=u_z\) and \(b_i=b_z\) by the factor count and orders.
I checked the relabeling argument for \(b\ge9\) in v270.
Single three-cycles have uniquely largest centralizer among elements of order three, and counts of common disjoint triples distinguish intersections of zero, one and two letters.
The largest cliques for intersection two recover pairs, the largest families of pairwise intersecting pairs recover letters, and faithfulness on triples removes any remaining automorphism.

It follows that in both label sets a stabilizer in \(D\) contains every factor except the moving one, where it is one of exactly the same distinct natural point stabilizers.
This includes all factors killed in both actions.
Equality of stabilizers specifies a bijection, equivariant under \(H\) by conjugation on \(D\), without assuming equality of the label fields in advance.
Hence \(U\) preserves the matched input label, giving \(|Ua|\le2\) even if an element of \(W\) exchanges roots.
Also \(n=w_z b_i u_i\le2d_i\).

### The case \(n<d_*^3\)

I checked the two permutation estimates independently of any structure theorem for \(z\).
In a transitive permutation group with a transitive solvable normal subgroup, restrict to the stabilizer of a coarse part in a maximal invariant partition chain.
Any element of the normal subgroup taking a point of that part to another point in it preserves the part.
Thus its intersection with the stabilizer induces a transitive solvable normal subgroup on the immediate finer parts.
The constituent is primitive since an intermediate invariant partition there transports to all coarse parts.
For constituent degree \(a>1\), the last nontrivial derived term of the solvable image has a nonzero characteristic subgroup killed by a prime.
This abelian normal subgroup is transitive by primitivity and regular by faithfulness.
Normalizing it gives the order bound \(a\,a^{\log_2 a}\) from one point image and images of generators.

The logarithm of this bound is \(O(\log^2(3d_*))\), whereas \(\log(b!/2)\gg b\log b\) for \(b\ge d_*^\eta\).
For a simple quotient of a subgroup, intersecting with any normal kernel either retains a surjection or lets the map descend.
The successive partition kernels have quotients embedded in products of the constituents, and the same test applies to coordinate kernels of such products.
Thus a section \(A_b\) would occur in a constituent, impossible by order.
Degree one is immediate.
This controls sections even if the whole transitive group is nonsolvable and has many imprimitive levels.

Next a proper \(V_0<A_b\) of index at most \(n\) has \(\log|V_0|\ge\log(b!/2)-(3/\eta)\log b\gg b\log b\).
For a transitive imprimitive action with \(a\) parts of size \(c\), matched exchanges give at least \(2^{(c-1)\lfloor a/2\rfloor}\ge2^{b/6}\) partitions.
Only complementary choices within a matched pair agree, and an odd permutation inside a part corrects parity.
This exceeds \(b^{3/\eta}\) eventually.

For the primitive case I checked which estimates in v973 survive replacement of its section hypothesis by this order lower bound.
A transitive minimal normal subgroup \(M\) of size at most \(b^2\) gives \(|V_0|\le b|\operatorname{Aut}(M)|\) with logarithm \(O(\log^2 b)\), excluding abelian and regular cases.
For a product of simple factors, full stabilizer projections require diagonals without singletons by factor transitivity, again giving \(|M|\le b^2\).
With proper projections their product equals the stabilizer in \(M\) by maximality of the point stabilizer in \(V_0\).
For \(s\ge2\) factors this gives a Cartesian action of degree \(b=a^s\) and order at most \((a!)^s s!\), with logarithm \(O(\sqrt b\log^2 b)\).
The remaining simple nonregular subgroup has trivial centralizer, since a transitive centralizer would force regularity.

LS99 Theorem 1.3 now applies to the faithful almost simple primitive group.
A bounded base gives polynomial order.
For nonnatural subset or partition actions the underlying number of letters is \(O(\sqrt b)\) or \(O(\log b)\), respectively, by the pair count after complementation or the matched exchanges.
For classical actions the least faithful degree gives \(b\ge Q^{d/4}\) outside bounded exceptions for natural dimension \(d\) and module field size \(Q\), allowing the square field for unitary groups.
Hence \(\log|M|\le d^2\log Q=O(\log^2 b)\), and a generating set of at most \(\log_2|M|\) elements gives \(\log|V_0|=O(\log^4 b)\).
All these bounds contradict the required order.
The natural action would contain \(A_b\), also impossible.

Consequently \(V_0\) is intransitive.
Parity correction gives transitivity of \(A_b\) on subsets of a fixed size.
Since \(\eta(k+1)>3\), we have \(\binom b{k+1}/d_*^3\gg_\eta d_*^{\eta(k+1)-3}\to\infty\).
An invariant subset of size in \([k+1,b-k-1]\) is therefore impossible.
Without an orbit of size at least \(b-k\), accumulating orbits of size at most \(k\) first past \(k\) would give such a subset of size at most \(2k\) once \(b>3k\).
The unique large orbit has complement of size \(1\le j\le k\), so the index is at least \(\binom bj\ge b\).

### From a small index to actual conjugates

For \(V=\pi(U\cap F)\), we have \([D:V]=[F:W(U\cap F)]\le [F:U\cap F]\le n\).
If \(V=D\), then \(Fz=Wz\).
On this orbit the image of \(W\) is solvable, normal and transitive.
The image of \(F\) modulo that image is a quotient of \(D\).
Any nontrivial such quotient retains a simple factor as a section, excluded by the first estimate.
The orbit image of \(F\) would therefore be solvable.
All its orbit images on the conjugates of \(z\) are conjugate by \(H\) since \(F\) is normal.
Their product contains the simultaneous image as a subgroup, contradicting nonsolvability.

A proper \(V\) projecting fully onto every simple factor would link at least two of them and have index at least the order of one, greater than \(d_*^3\).
Thus the number \(r\) of deficient factors is positive.
Since \(V\) lies in the product of its projections, the second estimate gives
\[
 d_*^{\eta r}\le
 \prod_j [T_j:\operatorname{pr}_j V]\le[D:V]\le n<d_*^3 .
\]
In particular \(r\le k\).
Conjugation by \(U\) preserves \(V\) through \(\pi\), so it permutes the deficient factors.
For a fixed input meeting one of them, the blocks belonging to these factors are permuted among themselves, even for repeated or conjugate inputs.
Each block sees precisely that factor projection via an isomorphism.
The complement of its unique largest orbit transports with the block.
The union of these complements in this input is nonempty and \(U\)-invariant with at most \(k^2\) labels.
Lifting to actual roots costs at most two per label, giving \(|Ua|\le2k^2\), and \(n<d_*^3\le d_i^3\).

All thresholds here use fixed \(\eta>0\), including \(\eta=1\).
They allow arbitrary finite family size, field intersections, block counts and derived lengths.
There is no uniform assertion as \(\eta\) tends to zero.
If every projection of \(D\) vanishes, \(F=W\) and \(P\) is solvable, so the case \(v\in\mathcal S(L)\setminus\mathcal S(B)\) cannot arise.

### The two inclusions and the weights

The height contradiction gives a relation between nonzero powers of \(z\) and \(a\), since neither is torsion.
Killing any torsion and using power stability gives \(\mathbb Q(z)=\mathbb Q(a)\), hence \(n=d_i\) for the match.
Moving \(a\) to \(a_i\) carries \(z\) into the saturation in \(E_i=\mathbb Q(a_i)\).

For \(t^q=\zeta a_i^p\) in \(E_i^\times\), the unique exponent \(p/q\) is additive and \(h(t)=|p/q|h(a_i)\).
In a bounded exponent interval both the degrees and the heights are bounded, so the primitive polynomial coefficient bounds give only finitely many \(t\).
Division with remainder shows that the least positive exponent generates the image.
Since one occurs, this generator is \(1/e\) for an integer \(e\ge1\).
For a representative \(\rho\) of this element, \(\rho^e/a_i\) has exponent zero and hence is a root of unity in \(E_i\).
Conversely an extraction of order \(e'\) gives exponent \(1/e'\), so \(e=k_i\).
For nonzero exponent a power of \(t\) equals a nonzero power of \(a_i\), forcing \(\mathbb Q(t)=E_i\).
At exponent \(j/k_i\ne0\) the total measure is therefore \(d_i h(t)=|j|M_i/k_i\), including for inverses and nonunits.
The equality \(m(v)=m(z)\) introduces no original class-size factor.

Every listed multiple occurs via \(\rho^j\) in \(L\), which is normal and contains all its conjugates.
Restriction embeds \(\operatorname{Gal}(L L_v/L)\) in \(\operatorname{Gal}(B L_v/B)\), giving the other contribution.
If an input is already in \(\mathcal S(B)\), its progression already occurs there since the relevant splitting fields lie in \(L_{x_i}\).
The matching argument proves the reverse inclusion through the same endpoint \(N\).
No uniqueness or disjointness is needed.

At a fixed common ceiling \(M\), v270 gives \(b_i/d_i^{1/2}\gg_M d_i^{1/2}/\log^{212}(3d_i)\to\infty\), with the automatic threshold allowed to depend on \(M\).
The function \(d/\log^{36}(3d)\) is eventually increasing, so (2) permits at least \(c_{1/2}d_*/(M\log^{36}(3d_*))\) as a ceiling.
For a power-stable strict record the torsion-quotient class is a singleton, since two members would coincide after powering.
Any \(k_i>1\) gives a competitor of positive total measure \(M_i/k_i\) in degree \(d_i\), contradicting minimality among all integer polynomials of degree at most \(d_i\).
This verifies the example conditionally on such records.

### Source evidence and scope

I checked the selected decisions on the direct Claim inputs and compared the earlier findings below at the indicated interfaces.
The current v966 fixes the witness \(C_2\) in (6) before taking \(C_0\ge2C_2+1\) in (7), the order justified in R2187 and R2188.
The application here needs only the resulting absolute constants.
I used the proved structural conclusions of v966 and v270 at their respective ranges.
I checked the group arguments reused from v973 directly under the new order bound.
The bounded ceilings, independence and block comparison in v279 play no role in the new matching proof.

I accept the height normalization and coefficient estimate, the AV12 product bound and the LS99 inputs at the statement and applicability level on the cited local source evidence.
I found no missing source support affecting these uses.
I did not reopen the original publications, re-audit their proofs or undertake a fresh review of every antecedent of the structural theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v979 statement](../../claims/Yin_C_G0345_v979.md#statement) | Full family, field and measure quantifiers, (1)–(3), comparison and strict-record example. |
| [Finding](#finding) | [v979 joint degree](../../claims/Yin_C_G0345_v979.md#reduction) | Both uses of AV12, uniform constants, absolute degrees and endpoint contradiction. |
| [Finding](#finding) | [v979 joint action](../../claims/Yin_C_G0345_v979.md#normal) | Two kernels, parity quotient, nonsolvability, trivial projections and arbitrary diagonal links. |
| [Finding](#finding) | [v979 large degree](../../claims/Yin_C_G0345_v979.md#large) | Growth threshold, faithful label quotient, surviving orbit, equivariance and actual root degree. |
| [Finding](#finding) | [v979 permutation estimates](../../claims/Yin_C_G0345_v979.md#permutation) | Transitive solvable normal subgroup, primitive order test and the small complement bound. |
| [Finding](#finding) | [v979 short orbit](../../claims/Yin_C_G0345_v979.md#small) | Full-image contradiction, deficient projections, invariant union and degree costs. |
| [Finding](#finding) | [v979 spectrum](../../claims/Yin_C_G0345_v979.md#spectrum) | Field equality, saturation, exact coefficients, two inclusions and limits. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, §§1–4, pp. 322–327, absolute logarithmic height, finite places and bounded-degree coefficient estimate. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, absolute joint degree, independent pair, individual heights and exponent 36. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Published conventions on pp. 355–356 and scope of the recorded source check. |
| [Finding](#finding) | [v264 classes](../../claims/Yin_C_G0345_v264.md#labels) | Distinct products, compression for nonunits, sign labels and equal fiber sizes. |
| [Finding](#finding) | [v264 radical steps](../../claims/Yin_C_G0345_v264.md#permutations) | Closure under conjugation at each radical step, applied over a normal base. |
| [Finding](#finding) | [v267 kernels](../../claims/Yin_C_G0345_v267.md#normal) | Solvability before compression and abelian fiber kernel without using a bounded-measure radical theorem. |
| [Finding](#finding) | [v268 subdirect argument](../../claims/Yin_C_G0345_v268.md#normal) | Induction by deleting one coordinate and identifying isomorphic factors. |
| [Finding](#finding) | [v268 partitions](../../claims/Yin_C_G0345_v268.md#standard) | Matched exchanges in disjoint pairs, complementary choices and the exponential lower bound. |
| [Finding](#finding) | [v270 bounded measures](../../claims/Yin_C_G0345_v270.md#statement) | Natural independent factors and the uniform block count for a fixed common ceiling. |
| [Finding](#finding) | [v270 automorphisms](../../claims/Yin_C_G0345_v270.md#partition) | Triple supports, recovery of letters for degrees at least nine and centralizers. |
| [Finding](#finding) | [v278 point stabilizers](../../claims/Yin_C_G0345_v278.md#letters) | Label identification by subgroups, adapted to the joint product and its two quotient actions. |
| [Finding](#finding) | [v279 comparison](../../claims/Yin_C_G0345_v279.md#statement) | Definitions of solvable spectrum and radical towers, and the extra hypotheses of the earlier comparison. |
| [Finding](#finding) | [v279 saturation](../../claims/Yin_C_G0345_v279.md#progressions) | Cyclic exponent image in the actual field, full degree, realization and converse. |
| [Finding](#finding) | [v966 growing measures](../../claims/Yin_C_G0345_v966.md#statement) | Range (1), natural product and unique minimal normal subgroup in (2), block growth in (3). |
| [Finding](#finding) | [v966 constants](../../claims/Yin_C_G0345_v966.md#suborbits) | Absolute witnesses in (6)–(7) and the two-label estimate used in (3). |
| [Finding](#finding) | [v966 product](../../claims/Yin_C_G0345_v966.md#product) | Normality, simple factors on the actual labels and trivial centralizer. |
| [Finding](#finding) | [v966 selected decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Scope of the accepted conclusions and correction to the order of the constants. |
| [Finding](#finding) | [v973 sections](../../claims/Yin_C_G0345_v973.md#section) | Simplicity in the large degrees and localization through partition and product kernels. |
| [Finding](#finding) | [v973 primitive groups](../../claims/Yin_C_G0345_v973.md#primitive) | Minimal normal subgroup alternatives and order comparisons without the row-action hypotheses. |
| [Finding](#finding) | [v269 classical degree](../../claims/Yin_C_G0345_v269.md#degrees) | Module field convention, matrix order and least faithful degree as used in v973. |
| [Finding](#finding) | [LS99 U001 base theorem](../literature/LS99/Yin_U001.md#almost-simple) | Journal Theorem 1.3, pp. 499–500, exceptions for almost simple primitive groups. |
| [Finding](#finding) | [LS99 classical exceptions](../literature/LS99/Yin_U001.md#subspace-action) | Journal §1.1, pp. 497–498, all three subspace cases. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Journal pp. 501 and 508, group invariant for faithful actions and unitary field conversion. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), all same-degree competitors and power stability in the record specialization. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class-product, height, fiber and radical tower checks. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Solvability of the two kernels at their actual scope. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Subdirect induction and partition count. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Bounded-measure partition and recovery of natural stabilizers. |
| [Finding](#finding) | [R562 v278](Yin_R_G0562_v278.md#finding) | Stabilizer correspondence and passage from labels to roots. |
| [Finding](#finding) | [R562 v279](Yin_R_G0562_v279.md#finding) | Progression argument inside a matched field only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Scope of strict minima and degree preservation in the records passage. |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | v966 findings on constants, the natural product and source limits. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | v966 quantitative witnesses, block and normal subgroup conclusions. |
| [Finding](#finding) | [R2197](Yin_R_G2197_v1.md#finding) | v973 section localization, primitive order calculation and LS99 applicability. |
