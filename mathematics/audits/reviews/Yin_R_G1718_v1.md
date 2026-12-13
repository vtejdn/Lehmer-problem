---
author: Yin
---

# Complementary sign characters at odd box width

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T10:38 UTC I completed the independent mathematical review for Yin of [C930 v9](../../claims/Yin_C_G0930_v9.md#statement), lines 5–192, file SHA-256 `FA005FFA18F99DED4B156F4D3F372F5BA0EA5BE50E1099EA1623F682F662B4CD`.
I was the reviewing agent outside proof development.
I received the fixed candidate and the review questions without proposer discussion.
I formed my findings from the argument and the necessary mathematical inputs before consulting the dependency reviews identified below.

**I recommend acceptance of the stated claim for every fixed odd \(K\ge3\).**
I found no gap in positivity or in the estimate for the ideal of all maximal minors on the saturated quotient.
This finding makes no adoption decision.

One qualification concerns the comparison in line 26.
For full \(D\), [v8](../../claims/Yin_C_G0930_v8.md#statement) gives the estimate **when \(r>0\)** at every fixed \(K\ge2\).
Positivity for \(\lvert m\rvert>1\) uses [v7](../../claims/Yin_C_G0930_v7.md#statement) and requires \(K\ge3\) here.
At \(K=2\) with full \(D\), every supported mask is separate and has just one nonzero old coordinate, so every gain is zero.
An extension of both conclusions to that endpoint would be false.
The claim in lines 14–24 excludes it.

### Full orbits, ranks and integral costs

I used the [v6 data](../../claims/Yin_C_G0930_v6.md#data) with \(d=2g=2ub\to\infty\), total log measure \(0<\mu\to0\), \(u\ll\log^{212}(3d)\), \(b>K^2\) eventually and \(j=K-1\).
The matrices \(E_0,E_+\) use the entire old orbit and the entire orbit of the tuple raised to one common integer power \(m\), with \(1<\lvert m\rvert\le M\) and \(M\mu=o(d)\).
The power can vary with the record.
For \(\Lambda_0=\ker E_0\cap\mathcal O_F^{K^g}\), the rank \(r\) of \(E_+\Lambda_0\) over \(F\) equals the stacked rank minus the old rank by clearing denominators.
The quantity \(\mathcal D_+\) is the log norm of the ideal of order-\(r\) minors on this image divided by \([F:\mathbb Q]\).
The conclusion is along every such sequence in the independent inversion case with \(P\supseteq A_u\) and \(D\supseteq D_{\rm ev}\).

At a strict record, first attainment forces a positive-measure irreducible factor to have full degree.
A zero root would lower degree, and \(e^\mu<2\) forces unit endpoint coefficients.
Bounded-degree coefficient finiteness forces degree growth and the strict multiplicative threshold in [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity eventually.
A root has absolute height \(\mu/d\), with mean log modulus zero, so its \(m\)-th power has height \(\lvert m\rvert\mu/d\) for either sign.
In a torsion-quotient class of size \(a\), the class product is a root of unity times the \(a\)-th power of any member.
The products are conjugates distinct modulo torsion, of degree \(d/a\) and height \(a\mu/d\).
Strictness forces \(a=1\), verifying the [record input](../../claims/Yin_C_G0904_v82.md#records) directly by [C345 v264](../../claims/Yin_C_G0345_v264.md#labels).
Thus no two roots merge under powering and no entry becomes \(\pm1\).

Two different inverse pairs give independent representatives since a relation forces equal absolute exponents by height and then a torsion quotient after possible inversion.
Their joint degree in one block is at most \(\min(d^2,2db)\).
With measure ceiling one, [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) gives \(b\gg d/\log^{212}(3d)\), with \(212=2(3(3!)^2-2)\).
The [independent alternating factors](../../claims/Yin_C_G0345_v270.md#partition) act within these blocks at the original degree.
The primitive alternatives and classical exclusion apply to the same minimal blocks.
The block kernel projects normally with index at most \(u!<b!/2\), and a diagonal link of alternating factors in its commutator would give a block of equal point stabilizers of size between two and \(u\), violating the size bound.
The large action \(P\) between blocks remains a separate hypothesis.
In the [inversion alternative](../../claims/Yin_C_G0345_v274.md#cycles), a fourth power of a lift of a supported three-cycle of pairs fixes the other roots and has sign product one on its triple.
A double flip corrects any two negative signs.
Cosets of the product of these pure alternating groups and the independent even inversions give complete layers in both orbits, since common powering commutes with the slot operations.

I checked the following uses of [v6 (1)–(5)](../../claims/Yin_C_G0930_v6.md#strata).

* In [v4](../../claims/Yin_C_G0930_v4.md#basis) the perturbed chamber gives a unique leading term of coefficient one, and centering imposes the parity of the signed cost.
  The paired coefficient substitution preserves the integral triangular basis.
  The unrestricted basis monomials span by interpolation on distinct lifted tuples and their number equals the orbit size.
  Odd slack permits a nonzero spin factor.
  For every prefix width \(a=h+1\le K\), \(b>a^2\) gives the same field rank on even permutations at each fixed even inversion mask, by cancellation on a repeated pair of source letters in the squared functional of [v1](../../claims/Yin_C_G0930_v1.md#parity).
  Thus the tensor of the block matrices in [v5 (3)](../../claims/Yin_C_G0930_v5.md#factor) separates all copies \(w\) in each layer over the field.
  Intersecting with integral columns in the common unimodular basis gives the simultaneous old kernel.
  At \(t_B=j-h(w_B)\), the gain per copy is \(k_{\mathbf t}=\dim B_{\mathbf t}(\ker A_{\mathbf t})\), hence \(r=\sum_{\mathbf t}n_{\mathbf t}k_{\mathbf t}\).
* For a paired polynomial of degree \(n=2b\), confluence at a circle maximum with multiplicity \(a\) gives the modulus \(\lvert\operatorname{disc} F_i\rvert^{1/2}\|F_i\|_{\mathbb T}^{a}\) at the embedding.
  The normalized derivative row of order \(l<a\) has norm at most \(\sqrt{n+a}\binom{n+a-1}{l}\).
  The discriminant log is nonnegative in the mean.
  With \(a=\lceil n/\sqrt b\rceil\), division by \(a\) costs \(O(\sqrt b(\log(3b)+m_B))\) per block in the mean, for mean block log measure \(m_B\).
  The old \(m_B\) sum to \(\mu\), and even summing over at most \(2u\) choices per position bounds the mean log maximum of the old rows by \(O_K(u^2\sqrt b\log(3b))=d^{1/2+o(1)}\).
  For each preselected powered row and fixed \(0<\tau<1\), \(a=\lceil\tau n\rceil\) gives \(O_K((u\log(3b)+M\mu)/\tau+d\tau\log(2e/\tau))\).
  First divide by \(d\) and take the upper limit, then let \(\tau\downarrow0\).
  This gives \(o(d)\) uniformly without averaging the maximum over the powered list.
* For old rank \(p\) on retained coordinates and gain \(k>0\), fix \(p\) actual independent old rows and \(k\) actual powered rows independent modulo them, with a nonzero full-row minor \(\Delta\).
  Over the local discrete valuation ring, diagonalizing the old rows factors the stacked minor ideal as the product of the old diagonal entries times the powered minor ideal on the kernel.
  The latter valuation is therefore at most \(\nu_v(\Delta)\), including the empty old diagonal.
  Localization and finite extension preserve the kernel description.
  With \(\nu_v(p_0)=1\) for \(v\mid p_0\) and weights \([F_v:\mathbb Q_{p_0}]/[F:\mathbb Q]\), the summed log cost of \(\Delta\) equals its mean log modulus counting conjugate embeddings separately.
  The determinant bound charges each selected row once.
  Alternatively, \(k\) integral old-kernel columns of uniform height \(o(d)\) spanning the powered image give cost \(k\,o(d)\) by selecting \(k\) powered rows in advance.
  For presentation length \(N'\) the extra cost is at most \(k(\log N'+\tfrac12\log k)\), with \(\log N'=O_K(u\log(3b))\).
* In [v5 (6)](../../claims/Yin_C_G0930_v5.md#pivots) the raw maximal-minor ideal at width \(a=h+1\) lies inside the prefix ideal by integral factorization.
  Thus it bounds the sum of prefix pivot valuations from above.
  The \(h=0\) pivot is a unit.
  For \(h\ge1\) the pure even rows give [v1 (4)–(6)](../../claims/Yin_C_G0930_v1.md#minor) with missing fraction at most \((b+1)^{a-1}\exp(-b^{3/5}/(2a))\).
  The packet multiplier costs \(O_K(\log(3b)+H_B)\) with \(H_B\) the sum of the assigned representative heights.
  The mean log entry maximum is at most \(2hH_B\), even allowing inversions.
  The missing fraction absorbs the \(O_K(b)\) log dimension, and the prefix rank divided by the exact-cost count tends to one.
  Nonnegativity gives the same order per exact-cost pivot on average.
  In the [triangular assembly](../../claims/Yin_C_G0930_v6.md#assembly) elimination acts on whole powered layers and each selected layer's individual block pivot repeats \(n_{\mathbf t}/n_{B,h}\) times.
  Since \(\sum_B H_B=\lvert m\rvert\mu/2\), this adds \(O_K(r(u\log(3b)+M\mu))=o(d)r\).
  Multilinearity puts the resulting nonzero order-\(r\) determinant in the localized ideal.

Consequently the old charge per gain is controlled by
\[
 \frac{\mathcal D_+}{r}\le o(d)+
 \frac{H_0}{r}\sum_{k_{\mathbf t}>0} n_{\mathbf t}p^{\rm eff}_{\mathbf t},
 \qquad H_0=d^{1/2+o(1)}.
\]
Here \(p^{\rm eff}_{\mathbf t}\) may be the sum of the old ranks over characters of positive gain, or zero where small columns span the image.
Write \(c_t=\log(K/(K-t))\).
For \(h=j-t\ge1\) the coefficient of \(z^h\) in
\((1-z)^2(1-z^2)^{b-1}\sum_{l\ge0}(l+1)^bz^l\)
is \((K-t)^b\) with relative error \(O_K((b+1)^j((K-1)/K)^b)\).
At \(h=0\) the count is exactly one.
Multiplying gives \(n_{\mathbf t}=(1+o(1))K^g e^{-b C(\mathbf t)}\) uniformly for \(C(\mathbf t)=\sum_B c_{t_B}\).
All multiplicities are positive eventually.
For each discarded pattern a positive witness cheaper by \(\eta>0\) gives \(n_{\mathbf t}/r\le(1+o(1))e^{-b\eta}\).
Even with different witnesses, the combined discarded charge per rank is at most
\[
 (1+o(1))H_0 K^u 2^u u!\,e^{-b\eta}=o(1),
\]
since there are at most \(2^u u!\) old directions per pattern and \(u\log(3u)+\log d=o(b)\).

### Signed coordinates and the reductions in lines 25–53

For \(\rho_\ell^2=x_\ell\), multiplying \(\rho_\ell+\rho_\ell^{-1}\) and \(\rho_\ell-\rho_\ell^{-1}\) over block \(i\) gives \(U_i,V_i\) respectively.
Thus \(U_i^2=F_i(-1)\), \(V_i^2=(-1)^bF_i(1)\), both nonzero, also on the powered list.
Reciprocity and the known coefficients through \(b-2\) leave the middle entries with rows \((2,1),(-2,1)\) in \(F_i(1),(-1)^b F_i(-1)\).
The determinant is four.
This gives [v8 (1)](../../claims/Yin_C_G0930_v8.md#signed) using a common clearing factor \(4^q\) at widths \(2q,2q+1\).
Conversely expanding \(S_\pm=(U\pm V)/2\) and replacing squares by endpoint forms leaves \(1,UV\) at positive even width and \(U,V\) at odd width.
The remaining degrees are at most \(q,q-1\) and \(q,q\) respectively, padded with the leading coefficient.
At zero width only the constant occurs.
These identities before evaluation give a common integral presentation of full row rank, with log length and log maximal column sum \(O_K(u\log(3b))\).
A change of lift of the square roots multiplies the whole fixed-width row by a common sign.
Transported odd inversion negates just the \(V\) part up to that sign, also starting with \(x^m\) for \(m<0\).

On source positions right composition by \(z\in D\) multiplies the mask \(e\) part by \((-1)^{e\cdot z}\) up to common scaling.
Averaging against a character over the field isolates precisely its class by cancellation in every nontrivial product character.
The old and stacked ranks therefore add, as do the gains \(k_{\mathbf t,\chi}\).
Setting other columns to zero retains the whole gain when all positive classes are kept.
The forward integral maps send kernel columns into the original kernel and give a subideal, the correct direction for an upper bound on valuations at every prime.
Neither the character average nor a rational inverse has to preserve a lattice.

For \(q\ge1\) the leading entry of \(v_i(q)\) is one and contraction recovers \(a_i\).
The old and powered projective lists each consist of \(u\) distinct points and are disjoint by the two different heights of their roots.
If any \(v'_i(q)\) leaves the old span for \(2q\le j\), a separating form in the even part of that width gives a one-block gain of cost at most \(\log K\).
After discarding costs at least \(c_1\) above it, at most \(\lceil\log K/c_1\rceil+1\) active slots remain, each with at most \(2u\) old directions.
Their old rank is \(d^{o(1)}\), sufficient by the weighted bound.
This covers rank one, in particular \(u=1\).

Under inclusion, \(R=r_q\ge2\).
If every old-generated hyperplane had at least as many new as old points, the inequality would descend to every old-generated subspace \(W\).
Indeed the \(v\ge2\) distinct one-label extensions of a subspace of codimension at least two cover the old points and intersect pairwise in \(W\).
Their new counts sum to at most \(u+(v-1)N(W)\) and their old counts to \(u+(v-1)O(W)\), where \(N,O\) count the respective lists.
At an old line the descended inequality contradicts disjointness.
Thus some form has old support of size \(a\le u-R+1\) and new support of size at least \(a+1\).
Its product on \(a+1\) positions in the new support survives at the powered identity and vanishes on every old assignment by distinctness.
Taking \(q=1\) proves positivity since \(2\le j\), without imposing any lower bound on \(u\).

For bounded \(u\), each retained character has old rank at most \(\lvert P\rvert\le u!\) by the single projected direction over each permutation.
For \(r_1\le4\) and large \(u\) I checked the [v8 Gram argument](../../claims/Yin_C_G0930_v8.md#gram) as follows.
Allowing both local signs gives \(l_0=1\), \(l_{2q}\le r_q+r_{q-1}\) for \(q\ge1\) and \(l_{2q+1}\le2r_q\) for \(q\ge0\).
These dimensions are bounded since \(r_0=1\) and \(r_q\le r_1^q\).
A repeated choice of \(l_t\) independent coordinates at each width gives determinant-cleared relations on omitted coordinates.
Tensoring each with arbitrary coordinate columns elsewhere reduces the kernel over the field to those relations and the compressed kernel lifted by zeros.
The minors cost at most \(\log(l_t!)+l_t\log X\) at an embedding with entry bound \(X\ge1\).
Pure alternating block permutations lift since the signs on any lift of a three-cycle have even total parity after taking the fourth power and can be corrected by \(D_{\rm ev}\).
Translating the compressed rows by all width-preserving even permutations preserves their span.
Starting with one row per realized signed permutation, the translated list with multiplicities has length at most \(2^u(u!)^2\).
Its Gram matrix \(G\) over a normal extension commutes with those permutations and has the desired kernel at the chosen complex embedding.
Pairs of words are classified under the full width stabilizer by joint letter counts, and the even subgroup splits each orbit at most in two.
Thus the commuting space has dimension at most \(2(u+1)^{\sum_t l_t^2}\), bounding the number of distinct eigenvalues by dependence of the powers of \(G\).
The product of \(G-\lambda I\) over distinct nonzero eigenvalues has integral columns spanning the kernel, by integrality of the eigenvalues and diagonalization at this embedding.
At any embedding an eigenvalue is bounded by the maximum absolute row sum there.
The log of that norm with cutoff one is bounded by the log list length and log dimension plus the two log entry maxima with cutoff one for the rows and their conjugates.
Each factor \(G-\lambda I\) costs at most an additional \(\log 2\) above this bound.
Conjugation reindexes the embeddings, so submultiplicativity and the polynomial degree bound give a height upper bound \(d^{1/2+o(1)}=o(d)\).
This verifies the small-column alternative.
Any potentially failing subsequence can therefore be restricted to \(u\to\infty\), \(r_1\ge5\) and all the local inclusions, and to \(D=D_{\rm ev}\) once the full case below is removed.

### Pure thresholds, full signs and zero widths

Contraction gives \(u\ge r_q\ge r_1\) and \(2\le s_q=u-r_q+2\le u-3\) for \(1\le q\le (K-1)/2\).
Every \(r_q\)-subset is independent because the Galois action transports a nonzero minor to every subset of that size.
A permutation realizing a subset image can be made even by a transposition inside the image or its complement.
Thus the violating hyperplane contains exactly \(r_q-1\) old points.
The product test now uses exactly \(s_q\) positions, arbitrarily prescribed since a spare pair corrects the parity of an extension of the injection.
This proves positivity at every \(C_q=s_qc_{2q}\).
At least \(u-2\) widths of size at least two cost at least \(C_1+c_2\).

Since \(D_{\rm ev}\) has codimension one, \(D\) is either full or exactly \(D_{\rm ev}\).
The latter has orthogonal complement \(\langle\mathbf1\rangle\) over \(\mathbb F_2\).
Thus masks separate for full \(D\) or if a zero width precludes the complement.
In the remaining patterns after the preceding cost exclusion, at least three widths are zero or one.
Within a separate component the effective degrees at positive even width \(2q\) are \(q,q-1\), and at \(2q+1\) both are \(q\).
Omit degree-zero scalars, which are nonzero.
Every injection on the remaining positions occurs by parity correction.
For lists with every rank-sized subset independent, fixing the first \(l-1\) labels leaves a spanning list at position \(l\) if its rank is at most \(u-l+1\).
Filling slots from the last backwards proves full tensor spanning under all these inequalities, including the empty tensor.
The powered rows then lie in the old span.

Otherwise sort by decreasing rank and take a failure at \(l\).
The smallest remaining degree \(q\) among those first \(l\) has \(r_q\ge u-l+2\), so \(l\ge s_q\) and each of the \(l\) widths is at least \(2q\).
The increments \(c_t-c_{t-1}=\log((K-t+1)/(K-t))\) increase from \(c_1>0\).
Thus the cost is at least \(C_q+c_1\) unless exactly \(s_q\) widths are \(2q\) with effective degree \(q\) and all others are zero.

In this equality case put \(s=s_q,\ R=r_q\).
For a form killing the ordered distinct tensors, fixing \(s-2\) distinct labels leaves a bilinear form diagonal in the remaining \(R\)-label basis.
Length \(s-2\) spans, so this gives symmetry in any pair of slots.
Contraction on the \(s-1\) labels outside an \((R-1)\)-set \(H\) leaves a multiple of its hyperplane normal \(\ell_H\), independent of their order.
Among the powers \(\ell_{H'}^{\otimes s}\) only that for \(H\) survives this contraction, with nonzero multiplier.
All powers annihilate the injections by their support size.
Subtracting the indicated multiples cancels every such contraction and length \(s-1\) spans, proving exhaustiveness even at \(R=u,\ s=2\).
On \(R\) selected coordinates the normals are signed maximal minors.
The preceding minor bound with \(R\le u\), followed by a tensor power of order \(s\le u\), still gives height \(d^{1/2+o(1)}\).
Together with the omitted-coordinate relations this supplies the ambient kernel.
Zero extension from the positive components suffices because the spans split, so their evaluations cover the whole gain.
This verifies [v8's threshold step](../../claims/Yin_C_G0930_v8.md#thresholds) at precisely the uses in v9.

### Complementary masks and separation in lines 43–87

Now \(D=D_{\rm ev}\), all widths are positive, \(L\) consists of the width-one slots with \(\lvert L\rvert\ge3\), and \(J\) is its complement.
Each character has exactly the two masks \(e,\mathbf1-e\).
For \(J=\varnothing\) each component has dimension at most one, and for \(\lvert J\rvert=1\) each lies in the span of at most \(u\) label rows.
Thus the retained old rank is at most \(2u k_{\mathbf t}\) even with many characters, costing at most \(2uH_0=o(d)\) per new rank.
If the pattern with all widths one gains rank, every other fully occupied pattern costs at least \(c_2-c_1\) more.
Assume henceforth no such gain and \(\lvert J\rvert\ge2\).

Writing the source signs of a lift as \(\epsilon_p\), the multipliers of the two tensors are \(\prod_p\epsilon_p^{e_p}\) and \(\prod_p\epsilon_p^{1-e_p}\).
Their quotient is \(\prod_p\epsilon_p\).
The product is multiplicative because composition permutes the factors, and is one on \(D_{\rm ev}\), so it descends to \(\xi\) on \(P\).
Every three-cycle maps to one, proving triviality on \(A_u\).
This gives (1) without a choice of splitting.
All tensor factors are nonzero.
Equality among \(\delta_i^2=(-1)^bF_i(1)/F_i(-1)\) is preserved by the Galois action on labels.
Transitivity on two-element subsets therefore gives either a common value or pairwise distinct values.

If \(\xi=1\), the all-width-one row for any mask has right-to-left ratio
\[
 T\prod_{p:e_p=1}\delta_{\pi(p)}^{-2}.
\]
No gain implies containment in each projected old span.
For \(e=0\) the old line consequently forces \(T'=T\).
For common square \(z\ne0\), a singleton bit gives the old ratio \(T/z\), so the powered identity at each bit forces \((\delta'_i)^2=z\) for every \(i\).
No equality of unsquared individual ratios is needed.

Fix any injection on \(J\) and extend it evenly on \(L\).
For nontrivial \(\xi\), \(P=S_u\) and every odd permutation has value \(-1\).
Two slots of \(L\) have equal marks.
Their transposition preserves both scalar products and negates the relative sign.
For \(\xi=1\) and mixed marks on \(L\) with distinct squares, a triple with two equal marks and one opposite mark admits a three-cycle.
Moving the exceptional mark from label \(i\) to \(k\) changes the ratio by \(\delta_i^2/\delta_k^2\) or its inverse, never one.
In either case two independent coefficient pairs isolate both component tensors for the fixed injection over the field.
Apply the separate-component test above to each.
A failure forces a gap at least \(c_1\), since the width-one slots rule out equality.
If both tests span, both powered projections are contained and their sum is contained as well.

### The common map and rank test in lines 89–133

In the remaining case \(\xi=1\).
If the marks on \(L\) are constant, exchange the two masks if necessary so that they vanish there.
Otherwise all squares have the common value \(z\).
Extract \(T\) on the right, dividing each right factor by its own \(\delta_i\), and do the same with primes.
The width-one ratios become \(1\) for a zero mark and \(z^{-1}\) for a one mark.
Thus the common multiplier is \(\lambda=T\) if there are no ones on \(L\), and \(\lambda=T z^{-a}\) for \(a>0\) ones there.
It is independent of the assignment and identical on both lists.

I obtain (2) by the following scalings of the **whole** local pair, writing \(v_q=v_i(q)\) and suppressing \(i\) on the scalars.
\[
\begin{array}{c|c|c|c}
 (t,e)&(w_{t,e},\delta^{-1}w_{t,1-e}) &\text{multiplier}&\text{result}\\ \hline
 (2q,0)&(v_q,U^2v_{q-1})&1&(v_q,U^2v_{q-1})\\
 (2q,1)&(UVv_{q-1},(U/V)v_q)&V/U&(V^2v_{q-1},v_q)\\
 (2q+1,0)&(Uv_q,Uv_q)&1/U&(v_q,v_q)\\
 (2q+1,1)&(Vv_q,(U^2/V)v_q)&V&(V^2v_q,U^2v_q)
\end{array}
\]
Here \(q\ge1\) on \(J\), including \(v_0=1\) at width two.
The same identities hold with primes.
For local coordinate spaces \(X_p,Y_p\), the map on \(\bigotimes_{p\in J}(X_p\oplus Y_p)\) is
\[
 \Phi=\left(\bigotimes_{p\in J}\operatorname{pr}_{X_p},\quad
             \lambda\bigotimes_{p\in J}\operatorname{pr}_{Y_p}\right).
\]
Its image on each assigned tensor has exactly the direction (1).
The mixed summands may be discarded, and no injectivity of \(\Phi\) is required for containment.
If a powered pair leaves its local span, take only its position at width \(t\), with all other widths one and all other bits zero.
Every label occurs there by transitivity.
Now \(\Phi=\operatorname{diag}(I,T I)\) is invertible, so this single-position character gains rank.
The original pattern costs at least \(c_2-c_1\) more because another member of \(J\) has width at least two.
This justifies assuming all used local inclusions without presupposing independent variation of the two components.

All scaled pairs involve only paired coefficients and their endpoint forms, hence actual Galois transport gives independence on every subset of size \(R_{t,e}\).
For the first two pairs contracting one tensor factor against the appropriate endpoint form gives the other component from \(v_q\).
The third is diagonal.
All three have rank exactly \(r_q\).
For the fourth, both projections lie in the degree-\(q\) span and the two contractions of \(v_{q+1}\) give the entire pair by one linear map.
Thus \(R_{2q+1,1}\le\min(2r_q,r_{q+1})\).
When the squares are common the projections are even proportional by a fixed scalar.
For odd \(K\), \(2q+1\le j\) implies \(2q+2\le j\).

Ordering the slots by nonincreasing pair rank, the injection argument applies to the lifted lists themselves.
If it spans, local inclusion followed by the same \(\Phi\) proves containment.
At a failure at \(h\) one has \(2\le h\le\lvert J\rvert\le u-3\) and every one of the first \(h\) ranks is at least \(u-h+2\).
A smallest width there of \(2q\) or \(2q+1\) with rank at most \(r_q\) gives \(s_q\le h\).
The first \(h\) slots cost at least \(h c_{2q}\), and \(L\) supplies at least \(c_1\) more.
Ties in either ordering do not affect these bounds.

### Uniform comparison in lines 135–178

Only a fourth entry of width \(2q+1\), \(1\le q\le (K-3)/2\), can remain.
From \(u-h+2\le\min(2r_q,r_{q+1})\) I obtain \(s_{q+1}\le h\) and \(s_q\le(u+h)/2+1\).
With the candidate's \(A,B,D_1,E,\theta=h/u\), put \(L_q(\theta)=B(1+\theta)/2\) for \(q=1\) and \(L_q(\theta)=B\) for \(q\ge2\).
Then
\[
 \frac{C(\mathbf t)}u\ge f(\theta)=A+(D_1-A)\theta,\qquad
 \frac{C_{q+1}}u\le \theta E,\qquad
 \frac{C_1}u\le L_q(\theta)+\mathbf1_{\{q=1\}}B/u .
\]
The last comparison uses \(s_1\le u-3\) for \(q\ge2\).
At \(\theta_0=A/(E-D_1+A)\in(0,1)\) the difference \(f-\theta E\) vanishes, and \(f-L_q\) there is positive precisely under (4) after multiplication by the positive denominator and, for \(q=1\), by two.
At \(\theta=1\) the latter difference is \(D_1-B>0\).

More explicitly, \(f-\theta E\) decreases and \(f-L_q\) increases since \(D_1>B>2A\).
Their maximum is smallest where \(\theta E=L_q(\theta)\), at \(B/(2E-B)\) or \(B/E\) respectively.
Thus the exact minimum of \(f-\min(\theta E,L_q)\) on \([0,1]\) before the \(B/u\) correction is
\[
 \gamma_q=
 \begin{cases}
 \dfrac{2A(D_1-B)-(B-2A)(E-D_1)}{2E-B}, &q=1,\\[6pt]
 \dfrac{A(D_1-B)-(B-A)(E-D_1)}{E}, &q\ge2 .
 \end{cases}
\]
I checked strict positivity over the entire range.

* For \(q=1,\ K\ge5\), integrating \(1/x\) gives \(A\ge1/K\) and \(D_1-B=\log((K-2)/(K-3))\ge1/(K-2)\).
  Also \(0<B-2A=\log(1+1/(K(K-2)))\le1/(K(K-2))\), and \(E-D_1=\log((K-3)/(K-4))\le\log2\).
  The numerator is at least \((2-\log2)/(K(K-2))>0\).
* For \(q\ge2,\ K\ge7\), pairing around the midpoint of \([K-1,K]\) gives \(A\ge1/(K-1/2)\).
  Since \(B-A=\log(1+1/(K-2))\le1/(K-2)\), we have \((B-A)/A\le(K-1/2)/(K-2)\le13/10\).
  Put \(n=K-2q-1\ge2\).
  Then \(D_1-B=\log(1+(2q-1)/n)\ge\log(1+3/n)\) and \(E-D_1=\log(n/(n-1))\).
  At \(n=2\), \(5^{10}=9765625>8388608=2^{23}\) proves the required strict ratio.
  For \(n\ge3\), \((1+3/n)(n-1)/n=1+2/n-3/n^2\ge1+1/n\).
  Concavity of \(\log\) between \(1\) and \(1+1/(n-1)\) gives \(\log(1+1/n)\ge((n-1)/n)\log(n/(n-1))\).
  The ratio is at least \(1+(n-1)/n\ge5/3>13/10\).

For \(K=3\) there is no such odd width in \(J\).
For \(K=5\) only \(q=1\) occurs.
For each fixed odd \(K\ge5\), let \(\gamma_K^*=\min_{1\le q\le(K-3)/2}\gamma_q>0\).
The unnormalized saving over the cheaper of \(C_1,C_{q+1}\) is at least \(u\gamma_K^*-B\), hence at least \(u\gamma_K^*/2\) for \(u\ge2B/\gamma_K^*\).
In particular \(c_1\) is a common eventual saving here and in the other discard cases since \(c_2-c_1>c_1\).

### Conclusion and scope of the evidence

In lines 183–187 the positive rank of a pattern means its gain \(k_{\mathbf t}>0\) under the preceding reductions.
One gaining character suffices to discard that entire pattern by the fixed gap if \(\lvert J\rvert\ge2\) and all widths are positive.
The other fully occupied cases cost at most \(2uH_0\) per new rank after character restriction, and the zero-width cases either have a cheaper witness or admit the small columns.
Thus \(\mathcal D_+/r\le o(d)+2uH_0+o(1)=o(d)\) in the remaining range.
The earlier bounded and one-block cases already have the required estimate.
The scaled pairs are used only for field spans.
All determinant charges use the integral presentations even above two.

For even \(K\ge4\), the endpoint \(2q+1=j\) would require a comparison at \(2q+2=K\), outside the box.
The rank inequality alone supplies no positive pattern there.
I infer no general even-width conclusion for the remaining coupled case, no extension to arbitrary smaller \(P\), and no uniformity for growing \(K\).
The bound concerns common content only and gives no such estimate for a prescribed minor.
It does not resolve the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) or complete [Yin's task](../../tasks/Yin_T_G0001_v1.md#contract).

### Dependency evidence and source completeness

I matched the SHA-256 digests of the mathematical prefixes of v1, v4, v5, v7 and v8 through lines 237, 227, 247, 175 and 205 respectively with [R1696](Yin_R_G1696_v1.md#finding), [R1699](Yin_R_G1699_v1.md#finding), [R1700](Yin_R_G1700_v1.md#finding), [R1716](Yin_R_G1716_v1.md#finding) and [R1717](Yin_R_G1717_v1.md#finding).
The v6 prefix through line 250 matches the digest recorded in R1717.
Reversing only the qualifications at lines 78 and 236–237 in memory reproduced the digest in [R1715](Yin_R_G1715_v1.md#finding).
The current readings specify absence of a nonzero determinant at rank zero and a single copy at basis cost zero.
I used this earlier coverage only at the interfaces checked above.
In particular I used neither the later tests in v7 nor any prior verdict on the coupled case.

I found no unresolved source requirement for this deduction.
I used the [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Xia24 place](../literature/Xia24/Yin_U001.md#almost) conventions and accept Smy71 and AD99 at the statement and application depth of the cited units and R1696's primary checks.
For the underlying block results I used [R562 v264](Yin_R_G0562_v264.md#finding), [v268](Yin_R_G0562_v268.md#finding), [v269](Yin_R_G0562_v269.md#finding), [v270](Yin_R_G0562_v270.md#finding) and [v274](Yin_R_G0562_v274.md#finding) at the indicated fixed hypotheses.
I retain R1699's qualifications on the comparison formulas for the signed basis.
The local triangular argument supplies the filtration.
For confluence, local diagonalization and minor expansion I used the identifications in R1700, and for sign averaging those in R1715.
The cover count uses the step of Kruskal's permutation lemma identified in R1716, with the old columns as \(\bar C\) and powered columns as \(C\).
The integral relations and Gram argument use the cofactor and Hermitian diagonalization facts checked in R1717.
The real zonotopal comparison there is unnecessary for the ordered tensors.
I did not re-audit the external proofs or the underlying group classification.
This is a mathematical proof review without proof-assistant verification or coverage of subsequent revisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v9 statement](../../claims/Yin_C_G0930_v9.md#statement) | Entire claim at the stated hash, both allowed kernels, eventual positivity, normalized common content and the qualification on the full-kernel comparison. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0930_v9.md#reduction) | All prior cases, threshold costs, actual injections, zero and unit widths, rank per character and the no-gain reduction. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_G0930_v9.md#ratios) | Equation (1), lift signs, square classes, forced equalities, both separation arguments and their cost consequences. |
| [Finding](#finding) | [Lifted pairs](../../claims/Yin_C_G0930_v9.md#pairs) | Common projection, all four scalings in (2), powered containment, single-position witness, every rank in (3) and mixed spanning or failure. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0930_v9.md#comparison) | Both bounds for the thresholds, the two lines, (4), all constants and endpoints, and uniform savings for each fixed odd width. |
| [Finding](#finding) | [Assembly and limits](../../claims/Yin_C_G0930_v9.md#limits) | Whole-pattern discard, retained ranks, original integral costs at all primes, even endpoint and limits on the conclusion. |
| [Finding](#finding) | [C930 v8 statement](../../claims/Yin_C_G0930_v8.md#statement) | Full parity kernel and bounded rank ranges at positive gain, including the distinction at width two. |
| [Finding](#finding) | [Signed coordinates](../../claims/Yin_C_G0930_v8.md#signed) | Both directions of (1), parity, nonzero scalars, lengths, integral clearing and transport for either power sign. |
| [Finding](#finding) | [Block lifts](../../claims/Yin_C_G0930_v8.md#lifts) | Pure alternating permutations when the kernel contains every even mask. |
| [Finding](#finding) | [Gram argument](../../claims/Yin_C_G0930_v8.md#gram) | Bounded local ranks, compressed relations, invariant Gram matrix, heights and integral spanning. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0930_v8.md#interpolation) | Mixed lists on shared labels, subset transport, full first annihilator and ambient integral columns. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0930_v8.md#thresholds) | Pure witnesses, separated masks, zero widths, dense patterns, equality and full image at the threshold. |
| [Finding](#finding) | [C930 v7 statement](../../claims/Yin_C_G0930_v7.md#statement) | Paired data and one-block and few-block tests for each usable degree and common power of absolute value greater than one. |
| [Finding](#finding) | [Paired coordinates](../../claims/Yin_C_G0930_v7.md#coordinates) | Signed endpoints and recovery at width two, including the sign depending on block size. |
| [Finding](#finding) | [Hyperplanes](../../claims/Yin_C_G0930_v7.md#flats) | Projective disjointness, descending counts, support, actual assignments and positivity. |
| [Finding](#finding) | [C930 v6 estimate](../../claims/Yin_C_G0930_v6.md#statement) | Weighted full-orbit estimate and both refinements in the independent inversion case. |
| [Finding](#finding) | [Full orbits](../../claims/Yin_C_G0930_v6.md#data) | Actual strict records, box, signed common power, growth, saturation and normalization. |
| [Finding](#finding) | [Strata](../../claims/Yin_C_G0930_v6.md#strata) | Complete layers, invariant copies, gain and small-column criterion. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0930_v6.md#heights) | Old maximum, powered row average, limits and uniformity. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0930_v6.md#presentation) | Common integral maps, retained field image and direction of the valuation inequality. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0930_v6.md#characters) | Sign action, field projections, removal of zero gains, rank bound by group size and (3). |
| [Finding](#finding) | [Mixed determinants](../../claims/Yin_C_G0930_v6.md#mixed) | All old equations, preselection, local minor ideals and the two height charges. |
| [Finding](#finding) | [Triangular assembly](../../claims/Yin_C_G0930_v6.md#assembly) | Actual layers, multiplicity of pivots and uniform total cost. |
| [Finding](#finding) | [First positive costs](../../claims/Yin_C_G0930_v6.md#first) | Exact counts at every width, bounded support and fixed savings with varying witnesses. |
| [Finding](#finding) | [C930 v5 layers](../../claims/Yin_C_G0930_v5.md#layers) | Complete signed layers with even permutations at both powers. |
| [Finding](#finding) | [Saturated quotient](../../claims/Yin_C_G0930_v5.md#quotient) | Kernel localization and field extension for the whole old matrix. |
| [Finding](#finding) | [Layer factorization](../../claims/Yin_C_G0930_v5.md#factor) | Invariant rows, full column rank at every prefix and isolation over the field. |
| [Finding](#finding) | [Confluence](../../claims/Yin_C_G0930_v5.md#heights) | Finite determinant, mean discriminant and circle bounds before elimination. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0930_v5.md#pivots) | Prefix inclusion and exact-cost estimate (6) for every prefix width. |
| [Finding](#finding) | [Layer assembly](../../claims/Yin_C_G0930_v5.md#assembly) | Tensor order and ideal inclusion as used by v6. |
| [Finding](#finding) | [C930 v4 counts](../../claims/Yin_C_G0930_v4.md#statement) | Signed prefix ranks and multiplicities at every basis cost. |
| [Finding](#finding) | [Box basis](../../claims/Yin_C_G0930_v4.md#basis) | Integral triangular change, centering and parity. |
| [Finding](#finding) | [Spin evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, spin products, independence, odd slack and signed count series. |
| [Finding](#finding) | [Even restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Fixed masks and even permutations over the field. |
| [Finding](#finding) | [Invariant factors](../../claims/Yin_C_G0930_v4.md#invariants) | Paired coefficients through index \(b-2\) and integral substitution. |
| [Finding](#finding) | [C930 v1 records](../../claims/Yin_C_G0930_v1.md#data) | Strict first attainment, original units, box and degree. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Local weights, embeddings and absolute heights. |
| [Finding](#finding) | [Action](../../claims/Yin_C_G0930_v1.md#action) | Pure permutations in the independent inversion case. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Paired-letter cancellation at all required widths. |
| [Finding](#finding) | [Block minor](../../claims/Yin_C_G0930_v1.md#minor) | Finite estimates (4)–(6) on a block with pure even rows, at reviewed input depth. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Absence of torsion quotients at the original degree. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product, height and different inverse pairs. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Absolute joint degree and the two-height substitution. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | Reviewed primitive alternatives on these minimal blocks. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | Reviewed classical exclusion at the same fixed measure ceiling. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) | Independent supported alternating factors within the original pair blocks. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | Even inversions within each block and supported lifts. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | Confluent row estimate with discriminant retained before averaging. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Multiplicative threshold for eventual reciprocity. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit heights and conversion from total log measure. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Normalized place convention only. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent representatives and exponent 212. |
