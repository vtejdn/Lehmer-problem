---
author: Yin
---

# Independent review of interpolation on ordered distinct block labels

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T10:30 UTC I completed an independent mathematical review for Yin of [C930 v8](../../claims/Yin_C_G0930_v8.md#statement), lines 5–205, file SHA-256 `683659C1AA047FE8912E484CDF5815380162ECF0A5E2B4123D089C2FAAA35E19`.
I was outside proof development and received the fixed candidate and review questions without proposer discussion.
I checked the statement, argument and necessary mathematical inputs and formed my findings before consulting the earlier dependency reviews below.

**I recommend acceptance of all three ranges and the additional \(K=2\) consequence at the stated hypotheses.**
I found no mathematical gap or unresolved source premise at this scope.
In particular, the first missing degree gives the entire annihilator for ordered injections, and the argument controls the entire new image even when one separating column would be insufficient.
The conclusion is \(\mathcal D_+/r=o(d)\) along the inputs with \(r>0\).
The finding makes no adoption decision.

### Inputs and quotient estimate (lines 10–26, 49, 53, 89, 121 and 202)

I used the independent inversion case of [v6](../../claims/Yin_C_G0930_v6.md#data) throughout.
Both orbits contain all automorphisms, with the same signed integer power \(1\le |m|\le M\) on every coordinate of the second orbit.
Here \(M\mu=o(d)\), \(0<\mu\to0\) is total log measure, \(K\ge2\) is fixed, \(j=K-1\), \(d=2g=2ub\to\infty\), \(u\ll\log^{212}(3d)\) and \(b>K^2\) eventually.
Thus \(u^{O(1)}=d^{o(1)}\) and \(u\log(3u)+\log d=o(b)\).
Only the first range requires \(|m|>1\).
I use \(H(z)=\mathbb E_\iota\log\max(1,\|\iota z\|_\infty)\) throughout, counting conjugate embeddings separately and reading the height estimates as upper bounds.
For \(m=1\) the rank gain vanishes, and the arguments allowing \(m=-1\) need no separation of the two lists of paired polynomials.

At a strict record, first attainment forces a positive-measure irreducible factor to have full degree.
Once \(e^\mu<2\), the nonzero endpoint coefficients have modulus one, and a zero root would lower degree.
Coefficient bounds at fixed degree force \(d\to\infty\), and [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity below its fixed multiplicative threshold.
The conjugates in a torsion-quotient class of size \(f\) have product equal to a root of unity times the \(f\)-th power of a member.
Different classes give distinct products even modulo torsion.
Their degree \(d/f\) times height \(f\mu/d\) would preserve \(\mu\), forcing \(f=1\).
This checks [C904 v82](../../claims/Yin_C_G0904_v82.md#records) via [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) independently of the wider open assertion in [C345 v421](../../claims/Yin_C_G0345_v421.md#norm).
Thus distinct roots remain distinct under every allowed power, with none becoming \(\pm1\).

Two different inverse pairs give independent representatives since a relation would force equal absolute exponents by positive equal heights.
Their joint degree in one block is at most \(\min(d^2,2db)\).
With measure ceiling one, [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) gives the block bound with exponent \(2(3(3!)^2-2)=212\).
I used [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) at this original degree.
The [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) leave the natural alternating or symmetric action on each minimal block.
The block kernel projects normally with index at most \(u!<b!/2\), and a diagonal link in its commutator would give a block of equal point stabilizers of size between two and \(u\), violating the same size bound.
These are independent alternating factors **within** blocks.
The hypothesis on \(P\) **between** blocks is additional wherever used.
I relied on [R562 v264](Yin_R_G0562_v264.md#finding), [v268](Yin_R_G0562_v268.md#finding), [v269](Yin_R_G0562_v269.md#finding) and [v270](Yin_R_G0562_v270.md#finding) for these upstream results, without re-auditing the classification.

The even inversions supported within each block correct the signs of a fourth-power lift of each supported three-cycle on pairs.
A coset of the resulting product subgroup gives a complete layer on the original positions, since entrywise automorphisms and common powering commute with permutation and inversion of slots.
For each prefix width \(h+1\le K\), \(b>(h+1)^2\) allows the [paired-letter cancellation](../../claims/Yin_C_G0930_v1.md#parity) with each even inversion mask fixed.
In the signed sum of squared functionals on the operators permuting word positions, two positions with the same ordered pair of source letters give a cancelling transposition in every term.
This yields equality of field spans with unrestricted permutations and a fixed clearing integer at each width.
No equality modulo a prime dividing that integer is needed.

In [v4](../../claims/Yin_C_G0930_v4.md#basis) the unique leading chamber term has coefficient one, and centering fixes cost parity.
The paired coefficient substitution is triangular with diagonal one.
The unrestricted basis monomials span by interpolation at the distinct tuples and specialize independently since their number equals the orbit size.
Odd slack permits a nonzero spin factor.
Hence [v5 (3)](../../claims/Yin_C_G0930_v5.md#factor) separates every copy \(w\) by full column rank within each layer.
The common unimodular box change and intersection with integral columns give exactly the simultaneous old kernels.
The same field separation for the powered layers gives
\[
 r=\sum_{\mathbf t} n_{\mathbf t} k_{\mathbf t},\qquad
 k_{\mathbf t}=\dim B_{\mathbf t}(\ker A_{\mathbf t}).
\]
Here \(A_{\mathbf t},B_{\mathbf t}\) are the old and powered invariant matrices at \(t_B=j-h(w_B)\).
Local diagonalization of the old matrix identifies the saturated kernel with the free coordinate complement in the transformed coordinates.
It survives finite extension, and the normalized weights over a place sum to the original weight.

I checked both options of [v6 (1)–(4)](../../claims/Yin_C_G0930_v6.md#mixed).
For old rank \(p\) on retained characters and gain \(k>0\), a preselected nonzero full-row minor of \(p\) old and \(k\) powered rows bounds the local kernel determinant valuation from above.
Indeed the stack ideal after local diagonalization is the kernel minor ideal multiplied by the product of the integral old pivots.
The product formula and the determinant bound charge \(pH_0+kH_+\) with \(H_0=d^{1/2+o(1)}\), \(H_+=o(d)\).
Alternatively, if integral old-kernel columns of uniform height \(o(d)\) span the evaluated image over the field, select \(k\) of them and \(k\) actual powered rows before valuation.
For presentation length \(L\) the extra logarithmic cost beyond their individual heights is at most \(k\log L+(k/2)\log k\).
This removes the old charge.
An integral presentation of full row rank maps the field kernel onto the original one and maps integral columns into it.
The resulting subideal gives the required upper bound even over two.

The [prefix pivot bound](../../claims/Yin_C_G0930_v5.md#pivots) uses inclusion of raw maximal-minor ideals in prefix ideals.
At \(h=0\) the pivot is a unit.
For \(h\ge1\) the [single-block estimate](../../claims/Yin_C_G0930_v1.md#minor) uses the pure even rows at width \(a=h+1\), with missing fraction at most \((b+1)^{a-1}\exp(-b^{3/5}/(2a))\) and mean log entry maximum bounded by \(2h\sum_{i\in B}h_{\rm abs}(x_i^m)\) on the assigned block.
The prefix rank divided by the exact-cost count tends to one.
The triangular selection in [v6](../../claims/Yin_C_G0930_v6.md#assembly) therefore charges each chosen layer's block pivots \(n_{\mathbf t}/n_{B,h}\) times apiece.
Since the sum of the representative heights is \(|m|\mu/2\), the total pivot cost is \(O_K(r(u\log(3b)+M\mu))=o(d)r\).
This argument uses actual rows before character projection for elimination and does not divide the full box cost by a possibly small \(r\).

### Signed columns and the two permutation actions (lines 28–77)

For \(\rho_\ell^2=x_\ell\) the products \(U_i=\prod_{\ell\in B_i}(\rho_\ell+\rho_\ell^{-1})\) and \(V_i=\prod_{\ell\in B_i}(\rho_\ell-\rho_\ell^{-1})\) are nonzero.
They square to \(F_i(-1)\) and \((-1)^bF_i(1)\), respectively, for the monic paired polynomial of [v7](../../claims/Yin_C_G0930_v7.md#coordinates).
In the equations from \(F_i(1)\) and \((-1)^bF_i(-1)\), the two middle unknowns have rows \((2,1),(-2,1)\) after reciprocity, of determinant four.
All other coefficients are signed paired invariants or constants.
Thus \(4^q\) clears the forward substitution at \(t=2q,2q+1\), including the entries with only \(q-1\) paired factors.
Each cleared coefficient uses \(O(b)\) total absolute coefficient weight, and each spin sum or difference uses two terms.
For fixed \(K\) the log column sum and log length of the product presentation are \(O_K(u\log(3b))\).

Conversely, an admissible spin degree has parity \(t\).
Expanding \(S_\pm=(U\pm V)/2\) and removing squares leaves \(1\) or \(UV\) at positive even width and \(U\) or \(V\) at odd width, according to the parity of the \(V\)-exponent.
The remaining coefficient degrees are at most \(q,q-1\) and \(q,q\) respectively, with padding by the leading coefficient.
Only the constant appears at \(t=0\).
These polynomial identities before evaluation give full row rank, allowing repeated ordered tensor coordinates.
Transported inversion fixes \(U\) and changes the sign of \(V\) for odd parity.
Changing square-root choices changes both by the same sign, hence the whole row at fixed width by a common sign.
The calculation works starting with \(x^m\) also for negative \(m\).

Right composition by \(d_0\in D\) acts on mask \(e\) by \((-1)^{e\cdot d_0}\) after common row scaling.
Averaging against a character over the field isolates precisely its class in each orbit.
At \(K=2\) each mask has one coordinate.
Since \(D_{\rm ev}^{\perp}=\langle\mathbf1\rangle\), \(D\supseteq D_{\rm ev}\) gives classes of size at most two, and each retained class has gain at least one.
Thus the refined old rank is at most \(2k_{\mathbf t}\), including zero after discarding all classes of zero gain.
With full \(D\) every such class is a singleton with a nonzero old entry, hence all gains vanish at \(K=2\).
In the full third range the old charge is at most \(2H_0r\).
For a Salem record the conjugates of complex conjugation give \(\mathbf1+e_i\) on the \(g\) pairs by transitivity.
Their sums in pairs give every double flip, and for even \(g\) they generate the full space.
Every even block mask lifts by selecting one pair in each marked block.
This verifies [C383](../../claims/Yin_C_G0383_v1.md#salem-kernel-class-population) at the needed scope without assuming any splitting or a large \(P\).
For bounded \(u\) each retained character has old rank at most \(|P|\le u!\), giving the same conclusion with a bounded factor.

For \(P\supseteq A_u,\ u\ge9\), work in the signed **block image**.
The cube of a lift \(a\) of a three-cycle lies in the elementary abelian kernel.
Thus \(a^4\) has order three, fixes all signed letters off the triple and has positive edge-sign product on it.
If \(D\) contains a nonconstant vector, subtracting its image under a three-cycle on a mixed triple gives a double flip and conjugation gives every such flip, sufficient for correction.
If \(D\) is constant on the letters, no nonidentity kernel element is supported on three or four of them.
This gives uniqueness of a supported lift and triviality of \((g_i g_l)^2\) for lifts of \((1\,2\,i),(1\,2\,l)\) with \(i\ne l\), since the projected product is \((1\,i)(2\,l)\).
With edge signs \(a_i,b_i,c_i\) around the first triple the sign at 1 in the square is \(a_l b_i c_i=a_l a_i\).
The common first edge and the edges from 2 orient all the generators positively, as in [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles).
These cycles generate \(A_u\) since conjugating them and taking inverses gives all three-cycles through 1, which generate all three-cycles.
Reversing one representative in a chosen block implements its change of orientation.
For reversal matrix \(J\), \(a_K(z^{-1})=z^{-j}a_K(z)J\), a common reversal of columns in that slot and unit row scalings in both orbits.
This preserves the kernel correspondence and quotient ideal.
Pure block permutations here concern parity data only.

### Height and span of the integral columns (lines 79–121 and 153–157)

For a paired block of degree \(n=2b\), use the [finite confluent estimate](../../claims/Yin_C_G0930_v5.md#heights) with multiplicity \(a=\lceil n/\sqrt b\rceil\).
The discriminant is a nonzero algebraic integer, so its log may be dropped after averaging.
After division by \(a\) the three upper bounds at an embedding with block log measure \(m_B\) are
\[
 \tfrac12(\sqrt b+1)\log(4b),\qquad
 (\sqrt b+1)m_B,\qquad
 \tfrac12(a-1)\log(4eb).
\]
Here \(n+a\le4b\), \((n+a)/a\le\sqrt b+1\), and \(\sum_{i<a}i=a(a-1)/2\).
The circle maximum bounds all coefficients and the squares of the two spin products.
The sum of old mean block measures is \(\mu\).
Even summing over at most \(2u\) old possibilities per position gives a bound \(O_K(u^2\sqrt b\log(3b))=d^{1/2+o(1)}\) for the mean log of the maximum, with cutoff one.
For powered rows \(a=\lceil\tau n\rceil\) gives total mean circle log at most
\[
 (u\log(4b)+2M\mu)/\tau+(\tau d+u)\log(2e/\tau)
 \quad(0<\tau<1).
\]
Divide by \(d\), take the upper limit and then send \(\tau\) to zero.
This is uniform per preselected row and requires no maximum over a growing powered list inside the mean.

Allow both local signs before compression.
The dimensions satisfy \(l_0=1,\ l_{2q}\le r_q+r_{q-1}\) for \(q\ge1\) and \(l_{2q+1}\le2r_q\), with \(r_q\le r_1^q\).
Thus \(l_1\le2\) unconditionally.
For a local span of dimension \(a\), take a nonsingular \(a\)-row minor on selected coordinates \(I\), with matrix \(T\).
For an omitted column \(y\) on those rows, the column having \(\det T\) there and \(-\operatorname{adj}(T)y\) on \(I\) kills the entire span.
The coefficients are integral minors.
Their simultaneous log maximum at an embedding is at most \(\log(a!)+a\log X\), where \(X\ge1\) bounds all local entries there.
This suffices even for \(a\le u\) in interpolation.
Tensoring each relation with arbitrary coordinate columns elsewhere permits successive elimination over the field.
The remaining kernel is exactly the kernel on the selected coordinates, lifted by zero insertion.
Only field spanning requires division by the pivot determinant.

For \(P\supseteq A_u,\ u\ge9\) and bounded \(l_t\), choose the same coordinates for each occurrence of \(t\).
Right composition by a pure width-preserving even permutation translates the compressed tensor positions up to a common sign.
One row per realized signed permutation therefore suffices, and adjoining all such translates with multiplicities preserves the span.
For list size \(J_0\le 2^u(u!)^2\) and compressed dimension \(L_0=\prod_B l_{t_B}\), the matrix \(G=\sum z^*z\) is integral in a normal field.
At the chosen embedding \(c^*Gc=\sum |zc|^2\) gives precisely the old kernel.
Conjugating by any width-preserving even position permutation permutes the summands.
Under the full width stabilizer, the orbit of an ordered pair of coordinate words is determined by the joint letter counts in each width.
Passing to its even subgroup splits each orbit at most in two.
Thus the space of commuting matrices has dimension at most \(D_0=2(u+1)^{\sum_t l_t^2}\), since entries are constant on these orbits.
The \(D_0+1\) powers starting with the identity are dependent, bounding the number of distinct eigenvalues by \(D_0\).
They are algebraic integers by the monic characteristic polynomial.
The candidate's \(Q(G)\) kills every nonzero eigenspace and acts by \(Q(0)\ne0\) on the kernel.
Diagonalization at this embedding proves the required image equality over the enlarged field by preservation of ranks, including zero kernel or the empty product.

Let \(X_\iota\) be the maximum of one and all absolute compressed entries over the list, and let \(c_0\) denote complex conjugation in the chosen realization.
The maximum absolute row sum satisfies
\[
 \|\iota G\|_\infty\le L_0J_0 X_\iota X_{\iota\circ c_0}.
\]
The two log averages agree by reindexing.
Both \(\log L_0\) and \(\log J_0\) are \(O(u\log(3u))\) for a fixed local rank bound.
Using a largest coordinate of an eigenvector gives \(|\iota\lambda|\le\|\iota G\|_\infty\), even without Hermitian symmetry at \(\iota\).
Hence each column of \(Q(G)\) has height at most
\[
 D_0\bigl(\log 2+\log(L_0J_0)+2\mathbb E_\iota\log X_\iota\bigr)
 \le d^{1/2+o(1)}.
\]
Only a polynomial in \(u\) multiplies the old height.
Together with the local columns this proves the required spanning condition in every pattern, for arbitrary \(D\) under the stated \(P\) and local rank hypotheses.

### Ordered tensors and the first missing degree (lines 123–157)

For a list at position \(l\) of rank \(R_l\le u-l+1\) with every \(R_l\)-subset independent, fixing the previous \(l-1\) different labels leaves a spanning list.
Filling slots from the last backwards proves that the ordered injections have rank \(\prod_l R_l\), with rank one for the empty product.
For one repeated rank-\(R\) list in characteristic zero with \(2\le R\le u\) and every \(R\) vectors independent, this is \(R^s\) for \(0\le s\le u-R+1\).

At \(s=u-R+2\), each set \(H\) of \(R-1\) labels spans a hyperplane containing no other label.
Thus \(\ell_H\) has support \(s-1\), so its \(s\)-fold power annihilates all injections.
Fixing any \(s-2\) distinct labels in the other slots of an annihilator leaves a bilinear form diagonal in the basis of the remaining \(R\) labels.
It is symmetric.
Since length \(s-2\) spans, this proves symmetry for each transposition of slots on the entire tensor product.
For any ordering of the \(s-1\) labels outside \(H\), contraction leaves a multiple of \(\ell_H\) independent of that ordering.
Among the proposed powers only the one indexed by \(H\) survives, with coefficient \(\prod_{i\notin H}\ell_H(v_i)\ne0\).
These contractions prove independence and permit simultaneous subtraction.
Length \(s-1\) spans, so the remainder vanishes.
The exact ordered rank is therefore
\[
 R^s-\binom{u}{R-1}.
\]
This covers \(R=u\) with \(s=2\) and empty fixed tensor, and \(R=2\) with \(s=u\), including their intersection.
The proof at these endpoints concerns **all** injections.
It cannot by itself replace them by just the even permutations.

For \(u\ge3\), a permutation carrying one subset onto another can be made even by a transposition inside the image or its complement, one of which has size at least two.
Galois transport of the paired coefficient rows therefore carries an independent subset to every subset of that size.
The projective version needs actual transport by the same field automorphism up to nonzero row scalars, as holds on each separate list in (1).
An abstract permutation of labels alone would not ensure preservation of minors.
On \(R\) selected coordinates the signed maximal minors on \(H\) give a nonzero normal by cofactor expansion.
The local minor estimate above, with \(R\le u\) and \(s\le u\), gives height at most \(d^{1/2+o(1)}\) also for the tensor powers.
For local ambient length \(L\) the omitted-coordinate relations account for \(L^s-R^s\) independent dimensions, by reduction and independence of the selected coordinates on the product of the local spans.
Adding the \(\binom{u}{R-1}\) compressed powers lifted by zeros gives the entire ambient kernel.
The height assertion uses the actual bounded degrees from (1), with integral representatives.
No large or nonintegral inverse of a row scalar enters these columns.

### Positive tests, mixed widths and savings (lines 159–205)

Consider \(K\ge3,\ |m|>1,\ P\supseteq A_u\), after the bounded-\(u\) and \(r_1\le4\) cases.
For each \(1\le q\le\lfloor j/2\rfloor\), contraction on the leading coefficient gives \(r_q\ge r_{q-1}\) and \(5\le r_q\le u\).
The paired tensors recover the monic coefficient vector by the same contraction.
The two projective lists each consist of \(u\) distinct points by root distinctness.
They are disjoint since old and powered roots have absolute heights \(\mu/d\) and \(|m|\mu/d\).
If any powered point leaves the old span, a form supported on the positive part of width \(2q\) separates it at the corresponding identity position.
This is a one-block witness of cost \(c_{2q}\le\log K\).
The bounded-support criterion in [v6](../../claims/Yin_C_G0930_v6.md#first) applies since \(\lceil\log K/c_1\rceil\log(2u)=o(\log d)\).

Otherwise all the local inclusions hold.
For each \(q\) I checked the [v7 hyperplane argument](../../claims/Yin_C_G0930_v7.md#flats) in the old \(R=r_q\) dimensional space.
If every old-generated hyperplane had new count at least old count, this inequality would descend to every old-generated subspace \(W\).
Indeed the \(v\ge2\) distinct one-label extensions of a subspace of codimension at least two intersect pairwise in \(W\) and cover the old points.
Summing the new counts gives at most \(u+(v-1)N(W)\), while the old sum is \(u+(v-1)O(W)\).
Descent to an old line contradicts disjointness.
A violating hyperplane contains exactly \(R-1\) old labels, hence at most \(R-2\) new ones.
Its form is nonzero on \(u-R+1\) old labels and at least \(s_q=u-R+2\) new ones.
Consequently the product test works at **every** prescribed set of \(s_q\) positions of width \(2q\), with other widths zero.
Indeed \(2\le s_q\le u-3\), and one can correct the parity of an extension of the desired injection on two unused positions.
The test uses the \(e=0\) part and survives every lift.
It proves positive gain at cost \(C_q=s_qc_{2q}\), while (2) describes all missing directions there in that component.

At least \(u-2\) widths of size at least two cost at least \((u-2)c_2\ge C_1+c_2\).
In every remaining pattern there are at least three positions of width zero or one.
When each mask is a separate character, its local degrees in (1) are \(0\) at zero width, \(q\) or \(q-1\) at \(2q\), and \(q\) at \(2q+1\).
All scalar factors are nonzero and multiply an entire projected row.
After ignoring degree-zero slots, all ordered injections occur because the parity adjustment can use the spare slots.
This includes the empty list.
Sorting by nonincreasing rank, if every \(R_l\le u-l+1\), the old span is the whole product of the local spans and contains the powered rows.
Such a component has zero gain.

At a failure at \(l\), all first \(l\) ranks are at least \(u-l+2\).
The smallest degree \(q\) there is positive, \(l\ge u-r_q+2=s_q\), and each of these widths is at least \(2q\).
Since
\[
 c_t-c_{t-1}=\log\frac{K-t+1}{K-t},\qquad \eta_K=c_1>0,
\]
any additional position of positive width or any width increase costs at least \(\eta_K\).
Equality at \(C_q\) forces \(l=s_q\), all these widths \(2q\) with effective degree \(q\), and all other widths zero.
Thus any positive component without a cheaper witness is covered by the full kernel calculation above.
Both row spaces split over the same coordinate groups.
Their kernels split accordingly, and the rank of the powered image on the old kernel adds over groups.
Zero extension of the columns from the positive groups therefore spans that image even if the other old kernels are nontrivial.

For each exact basis cost \(h=j-t\ge1\), the signed count is \([z^h]\bigl((1-z)^2(1-z^2)^{b-1}\sum_{a\ge0}(a+1)^b z^a\bigr)\).
Its relative error from \((K-t)^b\) is \(O_K((b+1)^j((K-1)/K)^b)\), and \(h=0\) has count one.
Thus \(n_{\mathbf t}=(1+o(1))K^g e^{-bC(\mathbf t)}\) uniformly.
Each discarded pattern has a witness with \(r\ge n_{\mathbf t_*}\) and \(C(\mathbf t_*)\le C(\mathbf t)-\eta_K\).
Even allowing a different witness each time, the discarded old charge divided by \(r\) is at most
\[
 (1+o(1))H_0 K^u 2^u u!\exp(-b\eta_K)=o(1).
\]
The remaining charge per rank is \(o(d)\) by the small columns.
This proves the first assertion for full \(D\).
For \(D\supseteq D_{\rm ev}\) a zero width precludes distinct complementary supported masks, proving the stated contribution bound there under the same argument.
For \(D=D_{\rm ev}\) and all widths positive, complementary masks agree on \(D\).
For example, even equal one-dimensional projections cannot distinguish the two lines through \((1,1)\) and \((1,-1)\) in their direct sum.
This illustrates the scalar issue only.
No extension to that general coupled case follows from this step.

### Evidence, source completeness and limits

I matched the mathematical prefixes of v1, v4 and v5 through lines 237, 227 and 247 respectively to [R1696](Yin_R_G1696_v1.md#finding), [R1699](Yin_R_G1699_v1.md#finding) and [R1700](Yin_R_G1700_v1.md#finding).
The current v6 through line 250 has SHA-256 `4424C144F890A07DE512B2F5CE9ED7F938750D1E7A92833C4A1D8D1210E526B2`.
Reversing only the clarifications at lines 78 and 236–237 in memory reproduced the input hash of [R1715](Yin_R_G1715_v1.md#finding).
The current wording agrees with that finding on nonzero determinants and basis cost zero.
I used these reviews at the unchanged interfaces inspected above, including the classical attributions and the limits on importing comparison formulas in R1699.
I also compared the lift calculation with [R562 v274](Yin_R_G0562_v274.md#finding), the torsion exclusion with [R562 v1725](Yin_R_G0562_v1725.md#finding) and the Salem calculation with the [self-review in R588](Yin_R_G0588_v1.md#current-matching-average-kernel-union-finding).
For v7 I independently checked the required signed coordinates, definitions and tests through line 88, prefix SHA-256 `329DC95659581900CAD6BEAAD81685CCBF97FA17D01ABF9C5B63C08B42FF7EA1`.
I then compared these interfaces with [R1716](Yin_R_G1716_v1.md#finding), whose input hash matches v7 through line 175 before its assessment.
I use its identification of the cover count with the counting step of Kruskal's permutation lemma in [Stegeman and Sidiropoulos, §4.1, Lemmas 4.2–4.3, pp. 549–551](https://www.alwinstegeman.nl/docs/Stegeman%20Sidiropoulos%20LAA%20%282007%29.pdf#page=10), taking the old columns for \(\bar C\) and the powered ones for \(C\).
The count here is direct over the number field.
No iteration, Lech input, interpolation-ideal criterion or whole-v7 verdict is needed.

I found the source identification sufficient for the actual uses, with the following explicit identifications for the elementary linear algebra.
[Stacks, Lemma 10.15.6](https://stacks.math.columbia.edu/tag/080R) gives the determinant-cleared Cramer relation on transposing the selected rows with an omitted coordinate appended.
I checked the adjugate expansion there over the ring of integers.
[DLMF §1.3(i), (1.3.3)–(1.3.5)](https://dlmf.nist.gov/1.3.i) gives the signed cofactor and expansion conventions, and [§1.3(iv)](https://dlmf.nist.gov/1.3.iv) gives an orthonormal eigenbasis for the finite complex Hermitian matrix at the chosen embedding.
I checked [Nenashev, P1.32, pp. 1–2](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1p32/pdf/#page=2) directly.
For a real full-row-rank matrix his facet normal has exponent \(m(H)+k\) with \(m(H)\) the number of columns it does not kill and \(k=1\) in the external case.
Here \(R-1\) independent columns in the normal's kernel give the corresponding facet direction in a real realization, so the exponent would be \(u-R+2\).
This is a comparison only.
The ordered-tensor argument uses no real realization or external algebra theorem.

I accepted the upstream Smy71 and AD99 statements at the application depth of the cited units and R1696, with [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Xia24](../literature/Xia24/Yin_U001.md#almost) for conventions.
The [CM10 attribution](../literature/CM10/readme.md#cm10-salem-kernel-attribution) concerns Proposition 2.3 in the accepted manuscript, without its separate splitting result.
This is a mathematical proof review without a new full source-proof audit, numerical certification or proof-assistant verification.
It concerns the common ideal on the saturated quotient, with no bound of this order for a prescribed individual minor.
It covers neither subsequent versions nor completion of the [common question](../../tasks/Yin_T_G0002_v1.md#contract) or [Yin's individual Task](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v8 statement](../../claims/Yin_C_G0930_v8.md#statement) | Entire claim, three ranges, extra width-two case, bounded block count, positive rank and all inherited restrictions. |
| [Finding](#finding) | [Signed presentation](../../claims/Yin_C_G0930_v8.md#signed) | Both substitutions in (1), every width and parity, scalar transport, clearing, refined rank and Salem projection. |
| [Finding](#finding) | [Pure lifts](../../claims/Yin_C_G0930_v8.md#lifts) | Both kernel alternatives on signed blocks, common orientation and invariance of the ideal. |
| [Finding](#finding) | [Bounded ranks](../../claims/Yin_C_G0930_v8.md#gram) | All local relations, width stabilizer, translates, Gram spectrum, embeddings, uniform heights and full kernel. |
| [Finding](#finding) | [Ordered interpolation](../../claims/Yin_C_G0930_v8.md#interpolation) | Mixed and pure spanning, all endpoints of (2), projective transport, ambient columns and source comparison. |
| [Finding](#finding) | [Pure thresholds](../../claims/Yin_C_G0930_v8.md#thresholds) | Each usable degree, one-block escape, injections, costs, positive components, image spanning, zero widths and complementary-mask limit. |
| [Finding](#finding) | [C930 v6 estimate](../../claims/Yin_C_G0930_v6.md#statement) | Weighted bound, character refinement and alternative small-column condition for the full old orbit. |
| [Finding](#finding) | [Full orbits](../../claims/Yin_C_G0930_v6.md#data) | Signed strict records, common power, size limits, integral kernel, rank and normalized ideal. |
| [Finding](#finding) | [Strata](../../claims/Yin_C_G0930_v6.md#strata) | Complete layers, copies, unused widths, field ranks and uniform heights. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0930_v6.md#heights) | Old maximum and powered row averages with the required order of limits. |
| [Finding](#finding) | [Presentation rule](../../claims/Yin_C_G0930_v6.md#presentation) | Common redundant integral map, length, column sum and ideal direction. |
| [Finding](#finding) | [Sign characters](../../claims/Yin_C_G0930_v6.md#characters) | Source bits, field projections, removal of zero gains, bounded permutation group. |
| [Finding](#finding) | [Mixed determinant](../../claims/Yin_C_G0930_v6.md#mixed) | Old equations, full rank identity, local stack and small columns. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0930_v6.md#assembly) | Actual powered layers, triangular selection and total pivot bound. |
| [Finding](#finding) | [Cost comparison](../../claims/Yin_C_G0930_v6.md#first) | Uniform counts, fixed savings with varying witnesses and bounded support. |
| [Finding](#finding) | [C930 v7 data and test](../../claims/Yin_C_G0930_v7.md#statement) | Paired definitions for all allowed powers, with the one-block and few-block tests used only for \(\lvert m\rvert>1\). |
| [Finding](#finding) | [Paired coordinates](../../claims/Yin_C_G0930_v7.md#coordinates) | Signed endpoint equations, cost two and product tests in the box. |
| [Finding](#finding) | [Hyperplane test](../../claims/Yin_C_G0930_v7.md#flats) | Disjoint lists, descent, separation and support sizes under local inclusion. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Pair-level lifts and the supported three-cycle argument applied separately to the block image. |
| [Finding](#finding) | [C383 Salem masks](../../claims/Yin_C_G0383_v1.md#salem-kernel-class-population) | Complex conjugation, conjugates and the even subspace only. |
| [Finding](#finding) | [C930 v5 quotient](../../claims/Yin_C_G0930_v5.md#quotient) | Local saturation and extension at arbitrary old rank. |
| [Finding](#finding) | [Layer factorization](../../claims/Yin_C_G0930_v5.md#factor) | Signed complete layers, all prefixes and invariant copies. |
| [Finding](#finding) | [Finite height inequality](../../claims/Yin_C_G0930_v5.md#heights) | Divided derivatives, discriminant mean and paired circle maxima. |
| [Finding](#finding) | [Pivot costs](../../claims/Yin_C_G0930_v5.md#pivots) | Exact cost from prefix inclusion at every width. |
| [Finding](#finding) | [C930 v4 counts](../../claims/Yin_C_G0930_v4.md#statement) | Signed ranks and exact counts including zero cost. |
| [Finding](#finding) | [Signed basis](../../claims/Yin_C_G0930_v4.md#basis) | Integral filtration and centered parity. |
| [Finding](#finding) | [Spin evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, spin products, independence and series. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Even permutations for each fixed input mask. |
| [Finding](#finding) | [Paired invariants](../../claims/Yin_C_G0930_v4.md#invariants) | Triangular coefficient substitution through index \(b-2\). |
| [Finding](#finding) | [C930 v1 records](../../claims/Yin_C_G0930_v1.md#data) | Strict record, unit, representatives and fixed box. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Local degree weights, units, heights and field extension. |
| [Finding](#finding) | [Root action](../../claims/Yin_C_G0930_v1.md#action) | Supported pure permutations and coordinate reversal. |
| [Finding](#finding) | [Paired letters](../../claims/Yin_C_G0930_v1.md#parity) | Characteristic-zero cancellation and fixed denominator for \(b>K^2\). |
| [Finding](#finding) | [Block minor](../../claims/Yin_C_G0930_v1.md#minor) | Finite (4)–(6) applied at the actual prefix widths. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Equal-measure descent excluding torsion ratios. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product, height and independence on different labels. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Pair degree, height product and exponent 212. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Independent within-block factors at bounded measure, using the reviewed primitive inputs. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Induced actions on minimal blocks at the same compressed degree, at reviewed input depth. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Removal of the classical alternative at that scope, at reviewed input depth. |
| [Finding](#finding) | [C345 v421 norm](../../claims/Yin_C_G0345_v421.md#norm) | Unit fiber norm only, also established by the class product. |
| [Finding](#finding) | [C345 v73 determinant](../../claims/Yin_C_G0345_v73.md#determinant) | Finite confluence retaining the algebraic discriminant before averaging. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity under the strict multiplicative threshold. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Product of two heights at absolute joint degree. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit height and scaling for both signs of the power. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Place conventions only. |
