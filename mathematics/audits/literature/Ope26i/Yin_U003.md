---
author: Yin
---

# From an excluded spectral square to exact network compression

<a id="ope26i-u003"></a>
## Scope and conclusion

For Yin, I checked the natural-language proofs in Sections 11–14 of the [24 November 2026 preprint](readme.md), [printed and PDF pp. 54–74](../../../literature/pdf/Ope26i.pdf#page=54), on 30 December 2026 UTC.
This was a coordinated source inspection.
I compared the formulas and Figure 6 with the rendered pages and checked the argument through Proposition 14.1 for a finite field \(\mathbb F\) whose largest spectral flat has dimension one.
Under that hypothesis the argument yields exact compression of tensor powers of a bit network with tagged-permutation gates, with a power saving on the interior size and a separate cost for the open bits.
I found no missing inference in this implication given the inputs below.

I used the price and limit conventions of [pp. 7–9](../../../literature/pdf/Ope26i.pdf#page=7), strict spectral comparison in Lemma 2.2, and the geodesic embedding, squared-distance inequalities and equality criterion in Corollary 3.4 and [Theorem 4.3 through (4.5)](../../../literature/pdf/Ope26i.pdf#page=21).
I checked their use here, taking the preceding geometric and comparison results as inputs.
In particular [p. 30](../../../literature/pdf/Ope26i.pdf#page=30) excludes the Euclidean square of four corners, since filling it and taking pointed limits of dilations about its center would give a spectral plane.
The only use of maximal flat dimension in this branch is the exclusion of those corners.
The exact descent uses the bit-network conventions and Definition 8.1 on pp. 30–31 and the sorting and trace constructions on pp. 48–49.
It requires no approximation theorem for tagged permutations.
The later replacement of the exact gates, the final contradiction, other editions and any companion formalization are outside this inspection.
Logarithms are binary and dyadic orders and degrees are powers of two.

<a id="ports"></a>
## Port graphs from the excluded square

For a symmetric stochastic matrix \(G\) on \(n\) vertices and points \(x_i\) in a spectral space, set
\[
\mathcal V(x)=n^{-2}\sum_{i,j}d(x_i,x_j)^2,\qquad
\mathcal E_G(x)=n^{-1}\sum_{i,j}G_{ij}d(x_i,x_j)^2 .
\]
In [Definition 11.1](../../../literature/pdf/Ope26i.pdf#page=54) a field has ports if it admits a family of regular symmetric multigraphs of bounded degree and unbounded order with a common bound \(\mathcal V\le\gamma\mathcal E_G\) for every such assignment over the field, with \(G\) the normalized adjacency.
An edge gives both directed arcs and a holding loop gives one diagonal arc.
Identifying zero-distance points and embedding in a complete CAT(0) spectral space preserves both energies.
The two-valued assignment on a disconnected graph would violate the inequality.

### The strict gain in Lemma 11.3

For the square one can take \(m=4\) on [pp. 55–56](../../../literature/pdf/Ope26i.pdf#page=55).
The subspaces are binary even when \(\mathbb F\) has odd characteristic.
Map the \(m\)-planes of \(\mathbb F_2^{2m}\) to a complete CAT(0) spectral space over \(\mathbb F\), and let \(B_r\) average squared distances on ordered pairs whose sum has dimension \(m+r\).
For \(r,s>0\) with \(r+s\le m\), take a direct sum of spaces \(K,R_0,R_1,S_0,S_1\) of dimensions \(m-r-s,r,r,s,s\).
The four planes \(K+R_i+S_j\) have two diagonals of type \(r+s\) and two sides of each type \(r,s\).
Automorphisms are transitive on each ordered pair type by extending adapted bases.
Averaging (4.5) gives \(B_{r+s}\le B_r+B_s\) and \(B_r\le rB_1\).

If \(B_1=1\) and \(B_m=m\), applying both bounds to \(r,m-r\) forces \(B_r=r\).
All translated quadrilaterals above attain equality because their nonnegative deficits average to zero.
I checked how equality of opposite side lengths makes individual distances constant for \(0<r<m\).
Represent a pair by two disjoint lists of \(r\) independent columns and a common completion of length \(m-r\), all columns jointly independent.
Replacing one completion column by a vector outside the total span preserves the distance by the quadrilateral of type \((r,1)\).
Such moves connect completions since \(m+r<2m\).
Indeed, extend to bases and use column additions fixing the prescribed columns, first on the quotient and then by prescribed columns.
Any independence-preserving replacement within the present span can go via an outside column, since the desired column has a nonzero component along the removed one.
For a replacement \(z\mapsto z'\) outside the span of the original \(2r\) columns, take a common completion containing \(z+z'\).
Both planes are unchanged and the same connectivity argument applies to the \(2r<2m\) columns.
Thus choosing one column from each of two pairs together with \(m-2\) common columns gives squared image distances equal to the Hamming distances between choices, realizing the Euclidean square.

If \(B_1=0\) the upper bound already gives \(B_m=0\).
Otherwise rescale to \(B_1=1\).
Every distance in this fixed finite array is bounded since its square occurs in a bounded average with fixed positive weight.
A sequence with \(B_m\to m\) would therefore give an equality configuration by a convergent subsequence and the spectral limit construction in Section 2.3.
This proves a uniform \(B_m\le(m-\eta)B_1\) for some \(\eta>0\).

### From sparse matrices to fixed degree

On [pp. 56–57](../../../literature/pdf/Ope26i.pdf#page=56) choose \(1<\alpha=(m-\eta)(1+\varepsilon)<m\), reducing \(\eta\) if necessary.
Start with the uniform matrix of dyadic order \(D\ge2\).
At a step of order \(N\), a random linear map from the binary ambient space to \(E=\mathbb F_2^{\log N}\) gives a vertex of \(E^m\) for each ordered subspace basis.
Complementary planes give independent uniform vertices.
For adjacent planes, conditioning on the intersection leaves one freely chosen vector in \(E\) on each side, independently.
Pair corresponding fibers of size \(N\) by bijections forming a permutation \(\pi\).
Comparing through \(\pi^{-1}\) of the second endpoint costs \((1+\varepsilon)\gamma\) times the within-fiber energy of the old matrix and \(1+1/\varepsilon\) times the symmetrized permutation energy.
The former uses conditional independence and the latter a uniform unconditional endpoint.
Averaging the strict Grassmannian bound over the random map turns the complementary-pair mean into \(\mathcal V\).
Combining the fixed list of adjacencies and normalizing the weighted matrices gives the recurrence \(\gamma'\le\alpha\gamma+(m-\eta)(1+1/\varepsilon)\).
After \(j\) steps the order is \(D^{m^j}\), the bound is at most \(C'\alpha^j\) with \(C'\) independent of \(D,j\), and each row has at most \(C_jD\) entries in its support.
Rounding to \(\lceil hG_{uv}/2\rceil\) arcs for a power of two \(2C_jD\le h\le4C_jD\) uses at most \(h/2+C_jD\) arcs per row.
Holding loops fill the deficit and at least half the energy remains.

I checked the one-map walk estimate on [pp. 57–58](../../../literature/pdf/Ope26i.pdf#page=57).
For a finitely supported probability measure, (4.3) makes minimizing sequences of mean squared distance Cauchy, and (4.4) along a segment from the minimizer to a test point gives an excess at least their squared distance by letting the interpolation fraction decrease to zero.
Put \(A=(I+G)/2\) and \(S=t^{-1}\sum_{h=1}^t A^h\) for even \(t\ge2\).
Let \(x_i^{g+1}\) be the row barycenter of \(x_j^g\), starting with \(x^0=x\).
Write \(D_g\) for mean squared displacement from \(x^0\) and \(E_g\) for the mean row variance about these barycenters.
Conditioning successively backwards in a stationary walk gives \(\mathcal E_{A^h}(x)\ge D_h+\sum_{g<h}E_g\).
Since \(D_0=0\) and each \(E_g\) with \(g<t/2\) occurs at least \(t/2\) times, some such \(g\) has \(D_g+(t/2)E_g\le2\mathcal E_S(x)\).
The lazy half and moving half of each row give \(\mathcal E_G(x^g)\le4E_g\) by comparing through \(x_i^{g+1}\).
The path via \(x_i^g,x_j^g\) gives \(\mathcal V(x)\le3(2D_g+4\gamma E_g)\le\max(12,48\gamma/t)\mathcal E_S(x)\).

Use the rounded graph inside each group of \(Q=D^{m^j}\) ports, with bound \(\beta=\max(1,2C'\alpha^j)\).
Set \(b=2h\) and \(t=m^j/4\).
For large \(j\) and then large dyadic \(D\), the powers of two satisfy \(t(2b)^t\mid Q\) since \(2b\le16C_jD\) and \(Q=D^{4t}\).
Thus for an old \(b\)-regular graph the entries \(QS_{uv}\) are integral since \(A\) has denominator dividing \(2b\).
Symmetry pairs the corresponding port sets by an involution, using fixed points for self-transitions.
Each port has \(h\) internal arcs and \(h\) copies of the matching arc.
For group barycenters \(y\) the mean within-group variance \(V_0\) is at most \(\beta E_{\rm in}\) by minimization.
Comparison via matched ports gives \(\mathcal E_S(y)\le3(2V_0+E_{\rm match})\), and comparison via the centers gives \(\mathcal V(x)\le3(2V_0+\mathcal V(y))\).
As the new energy is \((E_{\rm in}+E_{\rm match})/2\), the coefficient of the old bound is \(O(\beta/t)=O((\alpha/m)^j)\).
Choose \(j\) to make it below \(1/2\) before choosing \(D\).
Iteration from one vertex gives a uniform bound at degree \(b\) on orders \(Q^i\).
For these dyadic orders only the loop removal on p. 55 is needed.
Take two copies, change holding arcs to crossings between corresponding vertices and add \(b\) further crossings per pair.
Paths through the first copy control dispersion since both the moves to representatives and that copy's edge energy cost a bounded multiple of the doubled graph's energy.
This supplies the connected loopless family of Proposition 11.2 at fixed dyadic degree.
The product and nonlinear comparison references [20–22, 31] on p. 55 provide context for a construction whose required bounds are proved here.

<a id="motif"></a>
## Converting metric inequalities into exact identities

In [Theorem 12.1, pp. 59–60](../../../literature/pdf/Ope26i.pdf#page=59), take at least two parties, a multiset \(D\) of demand edges and a connected spanning supply multigraph \(S\), each without loops.
An edge of nonnegative integer width \(b_e\) equates two \(b_e\)-bit strings.
Write \(W_D(b)\) for the product of those tensors, and \(\|b\|_p^2=\sum_D b_e^2/p_e\) for positive rational masses \(p_e\), with analogous notation for \(S,q\).
For a spectral point \(\phi\) over the field, \(d_e=\log\phi(E_e(2))\) is the binary wire distance.
If \(\sum_D p_e d_e^2\le H\sum_S q_e d_e^2\) for every \(\phi\), then for every \(H'>H\ge0\) the source gives an ordinary sum
\[
 W_D(b)=\sum_\alpha\left(\bigotimes_v L_{v,\alpha}\right)W_S(c_\alpha),
 \qquad \|c_\alpha\|_q^2\le H'\|b\|_p^2+O(1)
\]
with a constant independent of \(b\).

For \(b\ne0\), round \(b/\|b\|_p\) upwards on a fixed rational grid to \(z\) with \(\|z\|_p\le1+\epsilon\).
Choose rational \(R\) with \((1+\epsilon)\sqrt H<R<\sqrt{H'}\).
The supply distance norm is positive because binary wires on a spanning tree restrict to the common binary diagonal, of spectral value two.
Weighted duality gives \(\sum_D z_ed_e<R(\sum_S q_e d_e^2)^{1/2}\).
The right side is the maximum of \(\sum_S w_e d_e\) for \(w\ge0\) with \(\|w\|_q\le R\).
Strictness, rational approximation from inside the ball and compactness give one finite list \(\mathcal W\) covering all spectral points and all grid vectors.
Clear denominators by \(B\).
The direct sum \(Y=\bigoplus_{w\in\mathcal W}W_S(Bw)\) strictly dominates \(W_D(Bz)\) at every spectral point.
Lemma 2.2 supplies \(K_z\) copies of \(Y^{\otimes h}\) restricting to \(W_D(hBz)\) for every \(h\ge1\).
Expansion into ordinary summands gives payload norm at most \(hBR\) and a selector of \(s=\lceil\log(\max_z K_z)+h\log|\mathcal W|\rceil\) bits.
Choose \(B\) large first, then \(h\) large after fixing \(K_z\), so \(R+(s/(hB))\|\mathbf1\|_q<\sqrt{H'}\).

Use \(u=\lceil\|b\|_p/(hB)\rceil\) copies, pinning surplus demand bits to zero at both ends.
Group sequences of selectors by their total payload \(v\), allowing all integer \(v\ge0\) with \(\|v\|_q\le uhBR\).
Each supply edge carries \(v_e+us\) bits.
At each party require identical selector strings on all incident edges, valid selectors and the stated total payload on all edges.
Connectedness propagates one global sequence, with exactly one compatible copying of its selectors and exactly one outer index.
Unattained payloads contribute zero.
This proves the ordinary sum without a multiplicity factor in the field.
The width norm is at most \((\|b\|_p+hB)(R+(s/(hB))\|\mathbf1\|_q)\), so the strict gap absorbs the linear term after squaring.
Zero demand uses one unit term.
Making the finite base map entries parameters and imposing the base identities entrywise gives integer polynomial equations simultaneously solvable in the field.
The copying and pinning argument works over every commutative unital ring satisfying them.

For maximum demand width \(M\), the outer index has a fixed number of \(O(M+1)\)-sized coordinates.
Admission and widths require only fixed rational comparisons and rounding, using squares of nonnegative quantities and \(O(\log(2+M))\)-bit integers.
Given the incident bit strings, each map entry is zero or a product of \(O(M+1)\) parameters.
The proof allows rescans for a polynomial bound with absolute exponent.
For the use on [pp. 81–82](../../../literature/pdf/Ope26i.pdf#page=81), maintaining a running offset in each of the fixed number of payload fields lets one read each fixed-size selector and its fields in order.
The resulting scan costs \(O((1+M)\operatorname{poly}(w))\) when the offsets and counters fit in \(O(w)\) bits.

### The two layouts

In [Figure 6 and Lemma 12.2, pp. 61–62](../../../literature/pdf/Ope26i.pdf#page=61), the demands \(AB,CD\) have masses \(r=1/3,1\).
The two supply groups are \(G_1=(AC,AM,CM,DN)\) and \(G_2=(BC,BN,CN,DM)\).
In each group use effective coefficients \((1/2,1/4,5/6,1)\) in this order and let \(E\) sum the weighted squared distances over both groups.
Writing \(XY=d(X,Y)\), put \(U=[C,M]_{1/3}\), \(V=[C,N]_{1/3}\).
Equation (4.4) gives \(AC^2/2+AM^2/4\ge3AU^2/4+CM^2/6\) and the corresponding \(B,N,V\) inequality.
The remaining four unit-weighted squares \(CM^2,CN^2,DM^2,DN^2\) sum to at least \(CD^2+MN^2\) by using the midpoint of \(MN\).
Since \(UV\le MN/3\), weighted Cauchy–Schwarz bounds \(AB^2/3\) by \((25/27)(3(AU^2+BV^2)/4+MN^2)\), with \(25/27=(4/3+4/3+1/9)/3\).
Thus \(AB^2/3+CD^2\le E\).
The coefficient sum per group is \(31/12\), so dividing each coefficient by \(31/16\) gives masses \(q_e\) summing to \(4/3\) per group and \(H=31/16\).
The source's reference [23] is a related construction.

<a id="compression"></a>
## Iterated compression and the width bound

In [Section 13.1](../../../literature/pdf/Ope26i.pdf#page=62) each base vertex has \(d\) indexed incoming and \(d\) indexed outgoing arcs, for a power of two \(d\).
An arc \(e:x\to y\) with \(x\ne y\) carries each binary lane \(g\) to \(g+\tau_e\).
Each actual arc may have its own integer width \(b_e\ge0\).
With \(P\) positions (vertex and lane pairs), all \(Pd\) arcs have mass \(p=1/(Pd)\).
Then \(\mathcal L=\sum_e b_e^2/p\) satisfies \(\sum_e b_e\le\sqrt{\mathcal L}\).
Concatenation with the sum of the component masses does not increase energy by Cauchy–Schwarz.

Equation (13.1) expands the product of the old wire equalities as
\[
 W((a_u)_u)=\sum_\iota\sum_z\prod_v
 K_{v,\iota}\big((a_u)_{\pi_\iota(u)=v},z|_v\big).
\]
Here \(a_u\) lists the old incident half-wire indices, \(\iota\) selects one admitted term per motif, and \(z\) gives one string per new arc shared at its ends.
The map \(\pi_\iota\) sends each entire old position to one new position.
Consequently one can multiply by arbitrary old factors and sum their half-wire indices independently at their destinations, carrying any remaining open indices with their factors.

### Packing and placement

I checked [Lemma 13.2, pp. 63–65](../../../literature/pdf/Ope26i.pdf#page=63) including the case where a thin position serves different roles in several motifs.
Color the base greedily with \(2d+1\) colors.
Write a lane as \((U,h,j,g)\), with a bit of \(U\) per color, \(h\) indexing \(d\) slots, \(j\) a binary tag of order \(J\), and \(g\) the remaining lane.
The position is thick when its base color bit is one and thin otherwise.
With \(K=2^{2d+1}d\) choices of \((U,h)\), the two endpoint color bits along an arc are independent even after translation.
Each thick or thin endpoint combination therefore occurs \(K/4\) times at fixed initial \(j,g\).
Packing thick positions with the same base, tag and remaining lane gives \(P'=P/K\) positions.
The thick–thick arcs form bundles of \(K/4\) wires between packed sites \(A,B\).

For every other wire use its thin end as \(C\), choosing the source when both ends are thin.
Assign each thin position at \(x\) to the bundle leaving \((x,j+\phi_x,g)\) through slot \(h\).
All its \(C\) roles use this bundle.
For fixed \(h,j,g,x\) the outgoing incidences contribute \(dK/(2d)=K/2\), and incoming incidences from thick positions contribute \(dK/(4d)=K/4\).
Thus each bundle gets \(Q=3K/4\) demands \(CD\).
Send each thin position to its assigned \(A\) in layout 1 or \(B\) in layout 2 and always send the map for \(D\) to the actual image \(D^*\) of that old position.

To keep \(D^*\) distinct in base from both bundle ends, set \(L_x=\{0\}\cup\{\tau_f^{\rm tag}:f\text{ leaves }x\}\).
For an incidence \(e\) between \(x,y\), the bundle tags lie in \(j+\phi_x+L_x\).
The thick case excludes \(\phi_x\in\tau_e^{\rm tag}+L_x\), and the thin case excludes \(\phi_x+\phi_y\in\tau_e^{\rm tag}+L_x+L_y\).
Hence a dyadic \(J>2d((d+1)+(d+1)^2)\) suffices for greedy choices.
Each new site begins and ends \(d\) bundles, giving \(dQ\) occurrences of each of \(A,B\).
Thick images supply \(dK/2\) occurrences of \(D^*\).
Thin–thin destinations supply \(dK/4\) more, uniformly over \(h\) before placement.
In layout 1 the offset permutes tags, and in layout 2 each incoming base arc brings \(K/4\) of these occurrences from one source tag, lane and slot.
Thus each site has exactly \(dQ\) occurrences of \(D^*\) in both layouts.

### The two energy estimates

In [Section 13.3](../../../literature/pdf/Ope26i.pdf#page=65) divide the concatenated bundle into \(Q\) nearly equal integer widths and pair them with the \(CD\) demands.
They inherit the total mass because \(Qrp=(K/4)p\).
Splitting an integer into \(q\) such widths increases the sum of squares over equal real division by at most \(q/4\), the variance bound for two consecutive integers.
There are \(P'd\) bundles and \(P'dQ\) motifs, so \(Q/(4rp)\) per bundle and \(O(1/p)\) per converted motif sum to \(O_d(P^2)\).
Take \(31/16<H'<2\) in Theorem 12.1.
For each fixed term list the total supply energy is at most \(H'\mathcal L+O_d(P^2)\).
Layout 1 places \(M\) at \(A\) and \(N\) at \(D^*\), absorbing \(G_1\) locally, and layout 2 places \(N\) at \(B\) and \(M\) at \(D^*\), absorbing \(G_2\).
The identities hold before regrouping, so one common layout chosen after the list is fixed can retain the cheaper group with deterministic tie breaking.
Each absorbed field is summed once and every split or concatenation uses identical slices at both ends.

For dyadic output degree \(d'\), let \(p'=pKd/d'\) and \(m_e=\lfloor pq_e/p'\rfloor\) for each surviving type.
Choose \(0<\delta_0<1-H'/2\), then take \(d'\) sufficiently large that \(m_ep'\ge(1-\delta_0)pq_e\).
Orienting each type by its roles gives identical in- and out-counts \(dQ\sum_e m_e\le dQp(1+r)/p'=d'\) at every position.
Add zero-width arcs to the cyclically next tag for the deficit.
Splitting width \(b\) among its \(m_e\) slots costs at most \(b^2/(m_ep')+m_e/(4p')\).
This proves (13.3) with leading factor \(\rho=H'/(2(1-\delta_0))<1\) and additive \(O_{d,d'}(P^2)\).

In [Section 13.4](../../../literature/pdf/Ope26i.pdf#page=67) fix \(d_0\ge\max(4,d_H+1)\) dyadic, where \(d_H,\gamma_H\) are the degree and common bound of the loopless port family.
Let the last shrinking degree \(D\) be an order in that family.
Group \(D\) positions using \(\log D\) lane bits as ports.
For each base arc, translation bijects the groups at its ends, so concatenation in source-port order gives one external arc between the ports selected by its two slot numbers.
Every port has one incoming and one outgoing external arc.
Changing mass from \(p=1/(PD)\) to \(p'=Dp/d_0\) makes their total energy at most \(d_0\mathcal L\).
Recovering the old half-wires requires two copies of all ordered off-diagonal port pairs per group, with the diagonal ties local.
Their total width energy is at most \(2\mathcal L\), and the distance comparison is
\[
 2p\sum_{u,v}d(u,v)^2
 \le \frac{2\gamma_H Dp}{d_H}\sum_{\text{port arcs }e}d_e^2
 = \frac{2\gamma_H d_0}{d_H}\sum_{\text{port arcs }e}p'd_e^2 .
\]
After dividing masses by \(p\), Theorem 12.1 applies with \(H_R=2\gamma_H d_0/d_H+1\) as its strict upper coefficient.
The bound in (13.4) is \(C_*\mathcal L+O_D(P^2)\) with \(C_*=d_0+2H_R\) independent of \(D\).
Padding cyclically restores degree \(d_0\) without loops.

### Iteration

Choose \(s_0\) with \(C_*\rho^{s_0}\le1/4\) before choosing the successive degrees.
Unbounded port orders let the last degree meet its lower bound.
A block of \(s_0\) shrinking steps and one degree restoration consumes some fixed \(b_0\) lane bits.
The fixed templates use disjoint parameter lists, so their equations have a simultaneous solution.
For \(T\ge1\) blocks start with degree \(d_0\), at least \(Tb_0\) lane bits and maximum width \(W_0\).
Writing \(\kappa_0>2\) for the product of the packing factors in one block gives \(P_i=P_0/\kappa_0^i\) and \(\mathcal L_{i+1}\le\mathcal L_i/4+cP_i^2\).
The geometric sum with ratio \(4/\kappa_0^2\) proves [Theorem 13.1, (13.2)](../../../literature/pdf/Ope26i.pdf#page=63) for every history,
\[
 \sum_{\rm final}b_e\le\sqrt{\mathcal L_T}
 \le 2^{-T}\big(\sqrt{\mathcal L_0}+O(P_0)\big).
\]
Each substep has boundedly many immediate preimages and fields per new position and multiplies the maximum length plus one by at most a fixed constant.
Hence \(C_2^T\) bounds the constituent occurrences per final position and \(C_2^T(W_0+1)\) bounds each field length and each nonzero map entry's parameter degree for a fixed \(C_2\).
These counts concern unevaluated contractions in which all values of a hidden variable share the same occurrence.

<a id="descriptors"></a>
## Recovering the local contractions

[Lemma 13.3, pp. 68–70](../../../literature/pdf/Ope26i.pdf#page=68) assumes \(P_0\le n\), \(W_0\le n^{O(1)}\) and \(T=O(\log n)\).
A descriptor records incident slots at both ends, widths, displacements, immediate preimages, terms, map arguments, ties, slices and local sums.
At each level a position needs boundedly many records of \(O(\log n)\)-bit words, since \(C_2^T(W_0+1)\) is polynomial in \(n\).
When concatenations are repartitioned, intersecting the two bounded lists of intervals supplies the slices without enumerating bits.

The first scan finds colors and offsets in base order, groups arcs by bundle and records both placements.
The second guesses one canonical fixed-length index per motif and rejects inadmissible choices.
The comparison of the two totals uses squared integer widths after cancelling the common mass and clearing fixed rational denominators.
Thus \(O(\log n)\)-bit sums suffice and one tie rule determines the layout.
The third scan records each old position once at its destination and records all its separate role incidences there.
Sorting the bounded slot lists by the motif identity relative to the current lane, type and subdivision preserves translation on the remaining lane.
The absolute arc record receives both endpoint slot numbers, so lane zero determines all displacements independently of the widths.
Degree restoration uses fixed-size port blocks.
These scans cost \(O(P_0\operatorname{polylog} n)\) over all levels, using binary lengths for numerical tests.
Each admitted history gives precisely one successful path, including histories contributing zero after the fields are evaluated.

<a id="descent"></a>
## Exact descent with tagged permutations

A bit network contracts binary indices by summing products over common wire bits.
A trivalent network has at most three ports per tensor.
It is normalized on [p. 70](../../../literature/pdf/Ope26i.pdf#page=70) if it has no self-loops and each open bit has its own equality leaf adjacent to an interior vertex.
Size counts tensors and wires with multiplicity, including open ends and wires at calls.
For \(N=2^h\), the exact \(\operatorname{Tag}(h,h)\) of [Definition 8.1](../../../literature/pdf/Ope26i.pdf#page=31) tests a list of \(N\) payloads \(p_i\) of \(h\) bits against \(N\) records \((a_i,q_i)\), each field of \(h\) bits.
The addresses must permute \(0,\ldots,N-1\) and \(q_i=p_{a_i}\).
The tensor is one on this relation and zero elsewhere.

[Proposition 14.1](../../../literature/pdf/Ope26i.pdf#page=71) gives some \(0<a<1\) over a fixed finite field with ports.
For each fixed \(J\ge2\), all sufficiently large integers \(h\), \(N\le m\le N^J\) and every normalized trivalent network \(G\) of size at most \(m\) with \(e\) open bits, some positive integer \(d\) with \(\log d=O((\log h)^2)\) admits an exact realization of \(G^{\otimes d}\) of size
\[
 O\!\left(d\left(m/h^a+e\operatorname{polylog}h\right)\right).
\]
Only calls to \(\operatorname{Tag}(h,h)\) may exceed valence three.
The bounds are uniform in \(m,G\), with nonuniform wiring and tables allowed by the convention on p. 31.

### Sorting and lookup

In Lemma 14.2 pad length \(l\ge b\) to the next power of two \(L\), with \(b\ge16\) dyadic.
For \(L=kb'\) with \(k^2\le b'/2\) and dyadic factors, sort the columns of height \(b'\), deal each cyclically into \(k\) columns, sort those and read by rows.
For any cut the counts below it differ by at most \(k\) between columns, so at most \(k^2\) consecutive positions remain uncertain.
Sorting aligned blocks of length \(b'\) preserves the ordered prefix and suffix for that cut.
A crossing window lies in a single block shifted by \(b'/2\), so the fourth pass resolves every cut.
End padding costs at most a factor two per pass.
For \(b_0=b,\ b_{i+1}=2^{\lfloor(5/4)\log b_i\rfloor}\), the logarithms grow by at least \(8/7\) and \(b_i<L\le b_{i+1}\) gives \((L/b_i)^2\le\sqrt{b_i}\le b_i/2\).
The recursion thus has \(O(1+\log u)\) levels for \(u=1+\log l/\log b\), multiplying depth and total record volume by at most four and eight per level.
This gives \(O(u^C)\) layers and \(O((l/b)u^C)\) short sorts for an absolute \(C\).

The exact short sort on [p. 48](../../../literature/pdf/Ope26i.pdf#page=48) guesses input positions, tests the tagged permutation and checks ordered keys with increasing original positions at ties.
Using common tags for a bounded number of \(h\)-bit fields, fixed padding and flags gives a unique witness.
With \(b=N\) and \(l\le N^{O(1)}\), stable sorting \(O(h)\)-bit records therefore costs \(O((l+N)h)\), including padding to \(N\) when necessary.
A dictionary record first in each key group, followed by a scan and a return sort, implements simultaneous lookup.
The column construction attributed to [18] is proved on p. 71.

### Counting copies and histories

On [pp. 72–73](../../../literature/pdf/Ope26i.pdf#page=72) put
\[
 s=\lceil2a\log h\rceil,\quad L=2^{b_0s},\quad
 B=\lceil\sqrt h\rceil,\quad R=2^{\lceil4\log h\rceil},\quad d=BLR ,
\]
where \(b_0\) now denotes the compressor's lane cost.
Replace each internal edge by opposite arcs with the payload on just one, copy the topology with zero widths and fill the degree to \(d_0\ge4\) by opposite arcs joining corresponding vertices.
The duplicate factors are units and the extra arcs have width zero.
Use \(LR\) lanes with zero displacements, stacking \(B\) copies per lane.
With \(P=mLR\) there are \(O(P)\) positions and \(\sqrt{\mathcal L_0}=O(PB)\).
Thus \(s\) blocks leave total internal width \(O(dm/h^{2a})\) in each term, and \(d=h^{O(1)}\) meets the claimed bound.

The \(O(s)\) common layout bits determine the unweighted topology because the slot orders ignore widths.
The replication coordinates are untouched, so the hosts have the same slots in all \(R\) replicas even when widths differ.
For each pattern hardwire its incidence lists, set guesses for every inactive pattern to zero and check the active pattern by the actual energy comparisons and tie rule.
Balanced addition of \(O(P)\) terms starting at \(O(\log h)\) bits costs \(O(P\operatorname{polylog}h+h)\) per sum since the word length grows by one while the number of additions halves.
Each active list thus has one encoding.
Local names, finite-field trivalent labels and the contraction descriptors use \(2^{O(s)}\operatorname{polylog}h\) bits per program key.
Fan-out and gathering these data over the patterns cost \(P2^{O(s)}\operatorname{polylog}h\).
Long identifiers of \(O(h)\) bits are shared over replicas, costing \(O((P/R)2^{O(s)}h)\).
Choose \(a<0.02\) small enough that the fixed \(2^{O(s)}\operatorname{polylog}h\) factors are \(O(h^{0.1})\).
A key and its operands then occupy \(O(h^{0.6})\) bits per replica.

### Wire checks and factor evaluation

On [pp. 73–74](../../../literature/pdf/Ope26i.pdf#page=73) concatenate each slot across replicas, then round the resulting stream to whole \(h\)-bit rows.
Counterpart streams have identical segment lengths, so row comparisons enforce all the original bit equalities.
Each exterior stream has \(BR\) bits and a fixed input name.
With \(S_*=d(m/h^{2a}+e)\), the keys, headers and final row padding cost \(O(Ph^{0.1}+(P/R)h^{1.1})=O(S_*)\) because \(dm=PB\), \(B\ge h^{1/2}\) and \(R\ge h^4\).
The streams themselves use \(O(S_*)\) bits by (13.2), counting both internal ends.
Each host occupies \(O(Rh^{0.6}+h^{1.1})\) bits, less than half a bin of \(h^8\) rows.
Sequential packing therefore needs \(O(S_*/h+h^8)\) rows in a fixed array.
Local lengths cost \(O(Ph^{0.1}\operatorname{polylog} h)\) and bin assignment costs \(O(h)\) per host.
Global sorts scatter the controls and match rows by identifier, side and ordinal.
All addresses have \(O(h)\) bits for fixed \(J\), and \(Nh+h^9=O(S_*)\) since \(m\ge N\).

Within a bin a deterministic bit RAM checks padding and uses running stream offsets to assemble self-delimiting records in replica order.
The work is at most the bin capacity times \(\operatorname{polylog}h\), including \(O(h)\) bit transfers per long header.
Checking local transitions and sorting probes by address and time fixes every read from initialization or the last write, as on [p. 49](../../../literature/pdf/Ope26i.pdf#page=49).
Fixed unused bits and the deterministic continuation leave a unique trace.
For this use of sorting on p. 74 the cost follows already by taking \(b=16\) in Lemma 14.2 for polynomial length in \(h\).
This checks the required bound without using an external sorting-network theorem or any special pattern of comparator partners.

Each record eventually fits in half of a \(\lfloor h/2\rfloor\)-bit row.
Packing them in order with unique padding uses \(O(h^8)\) such rows per bin.
Each row determines a product of local factors, including their hidden sums, with the empty product one.
The fixed finite field allows constant-size outputs for a hardwired table of at most \(2^{\lfloor h/2\rfloor}\le\sqrt N\) entries.
One simultaneous lookup over all bins costs \(O(S_*)\).
For a fixed history and fixed open bits, the accepted streams correspond bijectively to the final arc strings.
All auxiliary checks have unique successful completions, so the sum of the returned products over strings and histories is exactly \(G^{\otimes d}\) even in positive characteristic.
The total size \(O(S_*\operatorname{polylog}h)\) has the claimed interior bound since \(h^{-2a}\operatorname{polylog}h=O(h^{-a})\).
