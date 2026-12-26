---
author: Yin
---

# Independent review of torsion and degrees in a transitive system of rectangles

## Finding

At 2026-12-26T17:04 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0345_v971.md#statement) or either branch of the argument of C345 v971 under the stated hypotheses.
The arithmetic argument proves (1)–(4) and the stated sufficient conditions for descent.
The example establishes an obstruction for all nontorsion integral monomials in the specified abstract group with its assigned height.
It supplies no algebraic counterexample and settles neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I was the Codex reviewer in a separate context and took no part in developing or repairing the proof.
I checked the entire 33,624-byte working candidate with SHA-256 `D03161D9BD426A5812C5887DEC61ADAA7C0E3E74CB19C1B95CB5011203D86541`, including the two limit assertions.
I received its locator, digest, review questions and scope, with no development dialogue, defense or earlier review of v971.
I departed from the requested reading order when my excerpt of v966 continued beyond the last proof section into the assessment, including the reason for acceptance, before I had formed my initial findings on v971.
That disclosed the decision on the input theorem and its correction concerning constants.
I checked the application against the mathematical statement directly.
I consulted the prior R findings, the other input decisions and the supplementary source inspection records after forming my initial findings.
This is an independent review of the intermediate proof with that disclosure, without a Task decision.

### Heights, ranks and intersections

For each positive integer power the images are precisely the powers of the original conjugates.
A collision for some power is equivalent to a torsion quotient, so the hypotheses give an injection of actual roots into the lattice modulo torsion.
Assignment through the labels then gives a transitive set of cells and a transitive action of each cell stabilizer on its assigned roots.
Even if a class lies in additional planes, it has only one assignment.
Thus \(D=qg\ell b\).
The height convention gives \(h=m(y)/D\le A/\sqrt D\) also for nonunits.
The local formula in a common field includes finite places and gives subadditivity, invariance under torsion and homogeneity for positive powers.
Reversal preserves total measure and degree for nonzero roots, giving the same height for inverses.
The height is positive off torsion.

On any transitive set of planes the assigned classes generate a stable free lattice of rank equal to the dimension of their span.
The action on it determines the plane permutation, and for a fixed plane it determines the root permutation by injectivity.
In the level-three kernel a nonidentity element of prime order \(p\) would have the form \(I+3^aM\) with \(a\ge1\) and \(M\not\equiv0\bmod 3\).
In its \(p\)-th power minus the identity the linear term has strictly least valuation, \(a\) for \(p\ne3\) and \(a+1\) for \(p=3\).
Thus the finite image injects modulo three, proving (5) and \(q\le3^4\) independently of the size of the ambient rank.

Choose two assigned classes spanning \(P\) and a third assigned to \(Q\ne P\) outside \(P\).
Such choices exist by the spanning and distinctness assumptions.
Any multiplicative relation gives a rational dependence, and a rational dependence gives a multiplicative relation after clearing denominators and raising the resulting torsion element to its order.
Every embedding of the joint field extends to \(E\).
For \(s=|G_P Q|\), the ordered image of the two planes has \((D/q)s\) possibilities, so the joint degree of the three actual roots is at most \(Dq^2s\).
In (6) one has \(\log(3J_t)\le t\Lambda\) for conjugate tuples.
The exponent at three is \(144\), giving
\[
  s\ge\frac{\sqrt D}{81^2 A^3(1050\cdot3^6\Lambda)^{144}}.
\]
Within the row or column of \(P\) the orbit avoids \(P\) and has size at most \(b-1\) or \(\ell-1\), respectively.
This gives both lower bounds in (2) and then (8) by division in (1).

Two such planes meeting only at zero would supply four independent assigned roots with \(J_4\le Dq^3s\).
The upper bound (8) gives \(s\ll_A\sqrt D\,\Lambda^{144}\), so \(J_4h^4(1050\cdot4^6\Lambda)^{400}\ll_A D^{-1/2}\Lambda^{544}\to0\), contradicting (6).
Distinctness forces a line of intersection.
Each row and each column has transitive stabilizer on its cells, so its span has dimension at least four eventually by (5) and the uniform size bounds.
Take two members and their three-dimensional sum.
A member outside this sum meets it in at most one dimension and must meet both original members, hence meets the sum in their common line.
Any member missing that line lies in the sum by its two distinct intersections, contradicting its nontrivial intersection with the outside member.
The common lines are therefore intrinsic and equivariant.

### Signs, perfect subgroups and actual torsion

In an invariant inner product the stabilizer on a plane acts by signs on the chosen common line and its orthogonal complement within the plane.
Both coordinates of an assigned class are nonzero since its orbit spans the plane.
A trivial sign image or one generated only by simultaneous negation would give just one label.
The sign image is therefore generated by a flip of just the first coordinate, by a flip of just the second, or by both flips.
The first two cases give two roots and the last gives four, always with two equally frequent labels.
Orienting the first component positively by the exponents in (9) makes the second components cancel in either case, even if opposite classes represent roots with a nontrivial torsion product.
For inversion-closed \(\Omega\), the actual inverse of each root is assigned to the same plane, and the two positive roots have product whose square is (9).
Reversing the orientation inverts the actual product in both constructions.
This proves equivariance of the pairs, the height bounds \(4h\) and \(2h\), and preservation of units.

The number \(b\) of columns in each rectangle eventually exceeds five.
Three-cycles generate each alternating group used here and are conjugate to their inverses by swapping two of their letters and two spare letters.
Their images vanish in the abelianization.
Thus every term of the derived series of the preimage still surjects, and finiteness gives a perfect stable term.
On a preserved plane its determinant is trivial and the rotation group is abelian, so its action is trivial.
Moving a cell gives a nonzero difference since equal classes would give the same assigned root.
Every other disjoint lift fixes both planes of that difference and acts trivially there.
Averaging over the lift that supplied the difference kills it and preserves the other differences.
Subtracting the average isolates its coefficient, proving \(r\ge g\lfloor b/5\rfloor\) without commutation of lifts.

The lift on all columns of one rectangle is transitive in each row and has trivial sign on its line.
It also fixes \(\mu(E)\) elementwise because the automorphism group of this cyclic group is abelian.
Consequently \(\sigma\mapsto\sigma(x)/x\) on the lift is a homomorphism into \(\mu(E)\) for every product with class on that line.
Perfectness makes it trivial, giving a single actual inverse pair \(X_R\) throughout each row.

In a column, transitivity and the sign action give a unique choice in each \(Z_Q\) with class \([z_P]\ne0\).
The ratios \(\xi_Q=z_Q/z_P\) identify precisely equal inverse pairs.
Transitivity on the column gives equal fiber sizes, and transitivity on cells transports the counts to all columns.
For \(\sigma\in G_P\) the same sign acts at numerator and denominator, giving (10) also when the denominator is inverted.
Inversion commutes with every automorphism of \(\mu(E)\), so the ratio permutations commute.

If \(f=1\), the bijection \(Q\mapsto\xi_Q\) identifies the column action of \(G_P\) with this abelian permutation image.
On any orbit away from \(P\) its induced image is regular since a point stabilizer in a transitive abelian image fixes every point.
The orbit size \(s\) tends uniformly to infinity by (7), so its planes span at least four dimensions by (5).
For four independent assigned roots there, one of the \(s\) permutations specifies all four image planes under \(G_P\).
The remaining choices cost at most \(q^4\), giving \(J_4\le (D/q)s q^4\) after taking cosets.
Since \(s\le\ell\), this gives the same contradiction as the four-root intersection test.
Now \(f\ge2\) allows a different \(Q\) in the fiber of \(P\).
Its orbit stays in that fiber and avoids \(P\), so \(f-1\ge s\gg_A\sqrt D\,\Lambda^{-144}\).
Together with the bound on \(b\), this yields \(gT=D/(qbf)\ll_A\Lambda^{288}\) for the actual pairs.

### Distinct lines, degrees and compression

Coincidence at one cell propagates to every cell, so each rectangle has a single common line and \(Z_P=X_R\) throughout each row.
One column then accounts for all pairs in its rectangle.
This gives \(\deg z\le2gT\) and \(0<m(z)\le8gTh\).
At least one of \(2,3\) is independent of \(z\), since their two classes are independent by unique factorization and \([z]\ne0\).
The joint field for the chosen pair is \(\mathbb Q(z)\).
At \(t=2\), (6) gives
\[
  1\le m(z)\log 3\,\big(33600\log(3\deg z)\big)^{36}
      \ll_A D^{-1/2}\Lambda^{324},
\]
using even the weaker degree bound \(D^4\) from the four factors inside the logarithm.
This excludes coincidence.

Now \(P=L_R\oplus M_C\), and some stabilizer element acts by opposite signs since otherwise there would be just one label.
Its isometry forces orthogonality.
A repeated row line or column line within one rectangle would repeat a plane in the transverse direction.
For any one column there is an alternating permutation moving it within its rectangle and fixing every cell of every other rectangle.
This excludes shared column lines between rectangles.
Thus there are \(gb\) column lines and at least \(\ell\) row lines, each row line occurring in at most \(g\) rows.
Every pair determines its line and transitivity makes \(S\) uniform, so \(S\le g\) and \(nS\le u\).
The two collections have \(nS\) and \(gbT\) pairs.
Each representative orbit meets every pair in its collection in one or two points, giving both degree intervals.
In the inversion-closed case an element sending an assigned root to its inverse preserves the plane and negates both nonzero components.
It therefore inverts both representatives exactly and both degrees reach their upper endpoints.

From \(u=g\ell\) and \(gbT=D/(qf)\) both measures are \(O_A(\Lambda^{144})\).
In v966 take its original number \(\alpha=x\) and its class product equal to \(\gamma\) of v971.
The torsion-quotient classes have common size \(a\), so each product equals the \(a\)-th power of any member times a root of unity.
Two products with torsion quotient would already identify the original classes.
Consequently
\[
 d=\deg x/a,\qquad h(\gamma)=a h(x)=m(x)/d,\qquad m(\gamma)=m(x).
\]
The conjugate classes of \(x\) have equal positive norm, so they lie on the same line exactly when equal up to sign.
Multiplication by \(a\) preserves this test, yielding the equivariant identification of the compressed labels with the \(n\) row lines and \(n\le d\le2n\).
In particular \(d\ge\ell\to\infty\) and
\[
  0<m(\gamma)/d^{1/4}\ll_A D^{-1/8}\Lambda^{180}\longrightarrow0.
\]
The exponent \(U\) of v966 is \(o(\log d)\), so (1) there holds for its fixed threshold constant.
Its (2) and first bound in (3) supply independent alternating factors with \(b_0\gg d^{1/2}/\log^{36}(3d)\to\infty\).
Restriction from \(G\) onto the splitting group of \(\gamma\) is surjective by normality and extension of embeddings.
Perfect lifts for disjoint five-element sets of row lines fix all other chosen lines pointwise by the trivial sign.
In each set choose a lift element carrying one line to a different line and take a nonzero vector on the first.
Its difference from its image is nonzero, so the averaging argument gives \(r\ge(n/b_0)\lfloor b_0/5\rfloor\ge n/10\).

Together with \(gb\le10r\) this gives the constants \(8\) and \(80\) in (4) by multiplying the two upper degree bounds by \(4h\) and taking the minimum.
The minimum of the two measures lies between \(\min\{nS h(x),gbT h(z)\}\) and twice this quantity.
This proves the final equivalence even when the cheaper product changes along the sequence.
The sufficient limits follow from (4), \(S\le g\) and \(rh=r m(y)/D\).
The estimate \(\min\{S,T\}\le\sqrt{gT}\ll_A\Lambda^{144}\) alone does not force the required limit from \(rh\to0\).

### The formal group and its orbits

For (13) write \(g_i=(e_i,d_i,\chi_i,v_i,w_i)\).
Applying \(g_1\) and then \(g_2\) gives
\[
 (e_2 e_1,d_2 d_1,\chi_2\chi_1,\chi_2 d_2 v_1+v_2,\chi_2 e_2 w_1+w_2).
\]
For example the torsion exponent on an \(A\)-generator is
\(\chi_2 e_1 w_1+e_1 e_2 w_2=e_2 e_1(\chi_2 e_2 w_1+w_2)\), and on a \(B\)-generator it is \(d_2d_1(\chi_2d_2v_1+v_2)\).
The inverse parameters are \((e,d,\chi^{-1},-\chi^{-1}dv,-\chi^{-1}ew)\).
Each block relation is respected because \(k\mid N\).
Conjugation permutes the alternating block factors, as the signs and torsion multipliers are constant within each block.
The finite parameter set and the finite product of the internal alternating groups therefore give a finite group of automorphisms, including for composite \(k\).

The torsion exponent on a root becomes \((e\epsilon)c'+(d\delta)s'\) for all four sign choices.
One can prescribe the signs first, then the new block indices by the two translations, then the internal indices by independent permutations.
The centered coordinate lines in one block are distinct for \(N\ge3\), and different blocks are independent summands.
Thus the signed free classes distinguish all \(4k^2N^2\) roots even after any positive power, while simultaneous sign reversal gives actual inversion.
Intersections with the \(A\) and \(B\) summands recover the two coordinate lines of each plane.
Representatives of the two labels span it and their sums and differences recover twice the coordinate classes.
Thus \(r_*=2k(N-1)\le\sqrt{D_*}\) over the rationals.
For each of the \(k\) choices of \(c\) there are \(kN\) rows and \(N\) columns, with the same \(kN\) row lines across rectangles and independent \(B\)-permutations of their columns.

Multiplying the two roots with fixed positive \(A\)-sign gives \(A_{si}^2\zeta^{2c}\), and fixing the positive \(B\)-sign gives \(B_{cj}^2\zeta^{2s}\).
Doubling permutes the residues for odd \(k\), and inversion changes the nonzero oriented free class.
Thus \(S=T=k\) and \(f=N\).
Each orbit has \(kN\) coordinate positions, \(k\) twists and two signs, giving \(2k^2N\) values.
A pure \(w\)-translation multiplies \(x\) by \(\zeta^{2w}\) without changing its coordinate, and a pure \(v\)-translation multiplies \(z\) by \(\zeta^{2v}\) in the same way.
By the composition formula the \(e\)-flip conjugates the \(w\)-translation to its inverse, and the \(d\)-flip does the same for the \(v\)-translation.
Their commutators give translations by \(-2w\) and \(-2v\), exhausting both translation groups.
For any surjection \(H\to G_*\), the image of \(H'\) is \(G_*'\).
The subgroup \(H'\) fixes each additional root of unity under the stated action since the automorphism group at each order is abelian.
Thus multiplication by such a root leaves at least \(k\) images over the chosen class.
This conclusion uses the action on the actual formal elements including torsion.

### Uniform height bounds and all integral monomials

Centering has kernel exactly the constant vectors in each integral block.
The sum of the absolute centered coordinates gives the stated invariance, triangle inequality and absolute homogeneity.
It vanishes exactly on torsion and is at least one elsewhere by a difference of two integral entries.
Each free coordinate generator contributes \(2(1-1/N)\), giving \(h_*(Y)=h_*(x)=h_*(z)=4(1-1/N)/(k^2N)\).
The orbit counts give \(m_*(Y)=16(N-1)\) and \(m_*(x)=m_*(z)=8(1-1/N)\).
Dividing the first by \(2kN\) and multiplying the height by \(2k(N-1)\) give the two vanishing quantities in (17).
In particular the extra factor \(\min\{S,T\}=k\) cancels the decay of \(r_*h_*(Y)\).

For an independent ordered tuple, concatenate its centered matrices across the blocks.
The row rank is \(t\), and a block with \(p\) distinct columns contributes at most \(p-1\) dimensions because the rows are constant on the column parts with weighted sum zero.
For \(p\ge2\) a symmetric orbit has size \(N!/\prod m_\nu!\), and restriction to the alternating group loses at most a factor two.
Transferring one entry from a part of size \(j\ge2\) to a largest other part of size \(i\ge j\) multiplies the factorial product by \((i+1)/j\).
Keeping a largest recipient gives \(\prod m_\nu!\le(N-p+1)!\).
The largest \(p-1\) factors have geometric mean at least \((N!)^{1/N}\ge N/\mathrm e\) by integrating \(\log x\).
Thus the orbit is at least \((N/(2\mathrm e))^{p-1}\), also valid for \(p=1\) by the trivial bound.
Different centered images distinguish actual tuples.
Multiplication over independent blocks and \(t\le\sum(p-1)\) prove (18).

Since \(\log(N/(2\mathrm e))=k\log 2+\log k-\log 2-1\ge k/2\) for \(k\ge5\), one has \(\log(3J_*)\ge k\) for \(t\ge2\).
Using \(h_*(a_i)\ge1/(k^2N)\), the product \(J_*\prod_i h_*(a_i)\,(1050t^5\log(3J_*))^{t^2(t+1)^2}\) in the model is at least
\[
 (2\mathrm e k^2)^{-t} k^{t^2(t+1)^2}
 \ge \big(k^{16}/(2\mathrm e)\big)^t\ge1
\]
because \(t(t+1)^2\ge18\).
No threshold depends on the tuple length.

For one nontorsion element the sum of the \(p-1\) is positive.
If it is at least two the cost is at least \(N/(4\mathrm e^2 k^2)\).
If it is one, exactly one block has two different entries.
When both multiplicities are at least two the minimum binomial count gives cost at least \((N-1)/(4k^2)\).
Both lower bounds diverge uniformly.
Otherwise removal of the repeated entry leaves a power \(m\ne0\) of one generator times \(\zeta^j\).
With the signs and \(\chi\) fixed at one, one translation and internal permutations give \(kN\) positions and the other translation independently gives \(k/\gcd(k,|m|)\) torsion choices per position.
The translations exchange roles for the other type of generator.
Since \(L\ge |m|\), the cost is at least \(|m|/\gcd(k,|m|)\ge1\), including negative powers and multiples of \(k\).
This exhausts the integral group regardless of the number of factors or the torsion multiplier within the model.
The numerical inequalities alone therefore allow this obstruction, without supplying any arithmetic realization.

### Inputs and scope of reliance

I found adequate evidence for the source uses at their stated scopes.
I accept the normalization and height-zero criterion recorded for Smy08, arXiv v2, and the individual-height bound in AV12, published Corollary 1.6, p. 359, with absolute joint degree and exponent \(t^2(t+1)^2\).
The arithmetic uses have lengths two, three and four.
The model verifies the numerical inequality directly.
I relied on the cited local source inspections and did not re-audit the external proofs.

I checked the selected decisions and the relevant portions of the findings below against the uses of v264, v966 and v968.
Both reviews of v966 address the order of the constants, and the current proof fixes \(C_2\) before choosing \(C_0\ge2C_2+1\) as required.
I use its proved compressed-label theorem at that scope without a fresh review of its classification argument.
The first 22,949 bytes of v968 match the digest in R2191.
The edge argument supplies methods whose rectangular applications are checked above.
The diagonal example of v270 is motivational only.
The rectangular action is assumed explicitly, and the proof requires no alternating action on the original rows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v971.md#origin) | Rectangular assumptions and mathematical comparisons only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v971.md#statement) | Power stability, assignment, quantifiers, (1)–(4) and descent conditions. |
| [Finding](#finding) | [Suborbits](../../claims/Yin_C_G0345_v971.md#suborbits) | Transitivity, (5)–(8), absolute tuple degree and uniform bounds. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G0345_v971.md#lines) | Four independent roots, dimension of the sum and common lines. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0345_v971.md#products) | Sign orbits, both versions of (9), heights, inversion and units. |
| [Finding](#finding) | [Perfect lifts](../../claims/Yin_C_G0345_v971.md#rank) | Disjoint differences, rank and fixation of actual products along rows. |
| [Finding](#finding) | [Column fibers](../../claims/Yin_C_G0345_v971.md#twists) | Oriented ratios, (10), regular orbit count, exclusion of singleton fibers and (3). |
| [Finding](#finding) | [Coincidence](../../claims/Yin_C_G0345_v971.md#coincident) | Propagation, actual degree, (11) and the independent rational auxiliary number. |
| [Finding](#finding) | [Distinct lines](../../claims/Yin_C_G0345_v971.md#distinct) | Orthogonality, multiplicities across rectangles, degree intervals, equality under inversion and (12). |
| [Finding](#finding) | [Row rank](../../claims/Yin_C_G0345_v971.md#row-rank) | Compression, threshold in v966, transfer of the action, rank and (4). |
| [Finding](#finding) | [Formal action](../../claims/Yin_C_G0345_v971.md#model) | Relations, composition, signed roots, transitivity, rank and (13)–(15). |
| [Finding](#finding) | [Twists and translations](../../claims/Yin_C_G0345_v971.md#translations) | Products (16), actual orbit counts, commutators and torsion extensions. |
| [Finding](#finding) | [Formal height](../../claims/Yin_C_G0345_v971.md#height-model) | Centered vectors, (17)–(18), joint orbits and the product inequality for growing tuple size. |
| [Finding](#finding) | [Integral monomials](../../claims/Yin_C_G0345_v971.md#monomials) | All multiplicities, single-coordinate powers and uniform obstruction off torsion. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0345_v971.md#limits) | Two-sided limit comparison, conditional descent and scope of the model. |
| [Finding](#finding) | [Smy08 U001 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | arXiv:math/0701397v2, printed pp. 322–327, inspection scope for the height conventions. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, finite places, extension of fields and height zero. |
| [Finding](#finding) | [AV12 U002 product](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, individual absolute heights, degree, constants and exponents. |
| [Finding](#finding) | [AV12 U002 evidence](../literature/AV12/Yin_U002.md#argument) | Recorded primary reading of the conventions and corollary, with limits on source proof inspection. |
| [Finding](#finding) | [C345 v264 classes](../../claims/Yin_C_G0345_v264.md#labels) | Torsion-quotient products, exact degree and height, signed labels. |
| [Finding](#finding) | [C345 v264 lattice](../../claims/Yin_C_G0345_v264.md#block) | Faithfulness on roots and injection modulo three for a finite integral image. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected proved scope for class products and finite lattice actions. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Prior checks of compression with finite places and reduction modulo three. |
| [Finding](#finding) | [C345 v966 theorem](../../claims/Yin_C_G0345_v966.md#statement) | Original input, compressed degree, fixed saving, independent factors and first block bound in (3). |
| [Finding](#finding) | [C345 v966 suborbits](../../claims/Yin_C_G0345_v966.md#suborbits) | Orbit comparison, first block bound and current order of threshold constants. |
| [Finding](#finding) | [C345 v966 product](../../claims/Yin_C_G0345_v966.md#product) | Action on the actual label partition with separate natural factors. |
| [Finding](#finding) | [C345 v966 decision](../../claims/Yin_C_G0345_v966.md#decision-alternating-actions-below-the-square-root-range) | Selected proved statement (1)–(3) and recorded correction before (7). |
| [Finding](#finding) | [R2187](Yin_R_G2187_v1.md#finding) | Compression, constant order, block bounds and product on labels at the reviewed input. |
| [Finding](#finding) | [R2188](Yin_R_G2188_v1.md#finding) | Compression, fixed saving, uniformity of constants and scope of the alternating product. |
| [Finding](#finding) | [C345 v968 statement](../../claims/Yin_C_G0345_v968.md#statement) | Comparison of edge and rectangular assumptions only. |
| [Finding](#finding) | [C345 v968 tuples](../../claims/Yin_C_G0345_v968.md#planes) | Joint degree of actual roots, independence and logarithmic exponents. |
| [Finding](#finding) | [C345 v968 intersections](../../claims/Yin_C_G0345_v968.md#stars) | Common line argument in a span of dimension at least four. |
| [Finding](#finding) | [C345 v968 signs](../../claims/Yin_C_G0345_v968.md#projection) | Sign cancellation in an invariant two-dimensional plane. |
| [Finding](#finding) | [C345 v968 lifts](../../claims/Yin_C_G0345_v968.md#rank) | Perfect preimages, action on preserved planes and independent differences. |
| [Finding](#finding) | [C345 v968 products](../../claims/Yin_C_G0345_v968.md#degree) | Perfect group action on roots of unity and actual fixation. |
| [Finding](#finding) | [C345 v968 decision](../../claims/Yin_C_G0345_v968.md#decision-descent-from-incident-pairs) | Selected proof containing the cited methods for incident planes. |
| [Finding](#finding) | [R2191](Yin_R_G2191_v1.md#finding) | Prior review of the edge methods and input interfaces used for comparison. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Linked diagonal actions as motivation before their size exclusion. |
| [Finding](#finding) | [T1 v1 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Individual problem and normalization for the scope comparison only. |
| [Finding](#finding) | [T2 v1 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the positive logarithmic gap for comparison only. |
