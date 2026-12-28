---
author: Yin
---

# Uniform gap for bordered pencils with a weighted matching

<a id="finding"></a>
## Independent finding

At 2026-12-28T08:39 UTC I found no mathematical gap in the full statement and proof of [C959 v2](../../claims/Yin_C_G0959_v2.md#statement).
The lower bound holds uniformly in the dimension, placement and number of pairs, their nonzero integral weights, the integral border and the positive integer quotient satisfying the stated congruence.
It concerns the total logarithmic measure with multiplicity.

I reviewed the submission for Sheng Yin in a separate context and took no part in developing the argument.
The SHA-256 digest before assessment was 2D92EC99E0370165FDCCDCBF261D6E3939C70EE5B5D0A1BA8297C93769024021.
I received no previous finding, draft, discussion or defense of this proof.
I first read the submission, the cited mathematical interfaces and the common contract.
Locating the alternating matrix comparison in C455 v1 also exposed lines about that older work's origin, assessment scope and self-check before my first report.
I checked the square identity directly from the proof in C959 v2 and make no independent assessment of C455.
After reporting my initial findings I checked the selected decisions and review evidence for the two proof inputs, their applicability and the source of the square identity.

### The determinant estimate

The inverse shift sum restricts to \(J\) on every ordered set of matched vertices, including adjacent ones.
Each matched block of \(W\) has determinant \(t_e^2\) and inverse upper entry \(1/t_e\).
In \(I+C\) the last pivot adds \({\bf1}{\bf1}^\top\) to \(I+D\), giving exactly \(2(J+W^{-1})\).
Deleting or appending the last index gives a bijection between the even principal sets and the \(2^{2r}\) choices of endpoint bits.
This accounts for the normalization in (2).
The exterior power gives the matching sign and the determinant factor under congruence, so reduction to alternating planes gives the square formula even with a nontrivial radical.
The empty minor contributes one.

Expansion along the first index of the unperturbed even matrix gives an alternating sum of an odd number of ones.
In selecting the added entries, a previously extracted edge removes an odd number of intervening endpoints exactly when it crosses the current edge.
This counts each crossing once, independently of extraction order, and the last index contributes no such parity.
Thus (3) also holds when conditioning changes the parity of the number of selected endpoints.

For an edge of absolute weight at least two, each of the three retained endpoint patterns has unconditional probability \(1/4\).
A singleton changes precisely the signs of the surviving weights whose intervals contain it.
All three shorter sums therefore retain the same product of squared weights.
Choosing the smallest determinant costs a factor \(3t^2/4\) at each deletion.
One maximum weight supplies \(T^2/4\) when there is a deletion, and the empty product suffices otherwise.
Originally consecutive unit edges retain their signs.
The surviving edges that become consecutive have disjoint interiors containing deleted endpoints, so at most \(2h\) such edges can disappear from the original count in addition to the \(h\) deletions.

For unit weights the empty term is odd and all other terms are even.
Extracting a factor three for every active consecutive positive edge preserves oddness of the remaining sum.
Independent activation therefore gives the second moment bound \(3^a\).
Among nonconsecutive edges only the outermost possible pair can have both endpoints at the extremes.
Each selected neighborhood uses at most three edges, each incident to at most five candidate neighborhoods, so a greedy step discards at most fifteen choices.

For distinct neighboring pairs the success probability is \((1/4)(1/2)(1/4)=1/32\), and for a common pair it is \(1/8\).
Disjoint incident edge sets give independent events.
Conditioning on success and the remaining bits leaves the two neighbor choices equiprobable at each success, independently across successes.
The neighbors are inactive and the sole endpoint strictly between them is \(i\), so exactly the chosen active edge changes its interval parity.
The crossings are unchanged.
For \(g\) successes the coefficient of the product of all free signs divided by \(2^g\) is odd, since choosing all corresponding edges and no others contributes a unit.
Orthogonality gives a conditional second moment at least \(4^g\), including \(g=0\).
Each trial thus gives a factor at least \(1+3/32\) on averaging.
Taking the geometric mean with the consecutive bound and using \(3^h\ge(35/32)^{3h/30}\) proves (1) with the original \(f\).

### Integral change of coordinates and uniformity

The first differences identify the integral lattice with the sum-zero sublattice of \(\mathbb Z^{n+1}\), with energy half the squared norm.
Moving a block \(i+1,\ldots,j\) past the preceding indices reverses just the cross terms between the block and the prefix.
Their change in the negative ordered sum is \(x_i y_j-x_j y_i\), the sign required for weight \(-1\).
Increasing order of the disjoint moves preserves the preceding set at each step.
For a remaining endpoint \(p\), all blocks to its right precede the permuted prefix through \(p\), which occupies the next \(p\) positions.
The last boundary index stays fixed.
Each endpoint evaluation thus uses at most two new coordinates, allowing the zero boundary.
Each edge in (5) contributes at most four nonzero rows, an absolute entry sum bounded by \(8|t_e|\) and rank at most two.

The inverse congruence extended by the identity on the border preserves both determinants and \(q=d\,u^\top B^{-1}u\).
The new symmetric part is still the positive definite path form.
In [C959 v1](../../claims/Yin_C_G0959_v1.md#poles) the final Schur complement gives \(\det K=q-kd=1\).
The surviving trace poles lie in \([-2,2)\) with positive weights summing to \(\ell/d\), and \(q>0\) ensures a surviving pole.
Monotonicity, the negative value at \(2\) and the limit one give the unique final zero \(L>2\).
All other zeros interlace the poles and all omitted factors have roots on the circle.
Thus there is one simple exterior lift \(\lambda\), and the root equation gives \(\ell/d\le L+2\le9/2\) for \(1<\lambda\le2\).

For \(i\notin\mathcal I\), the two equations modulo \(d\) control respectively \(\Delta_{i+1}v\) and \(\Delta_i w\).
Their common exceptional set is contained in \(\{1,n+1\}\cup\mathcal I\cup(\mathcal I+1)\).
If \(f\to\infty\), (1) forces \(d\to\infty\), so \(\sqrt{2\ell}\le3\sqrt d<d\) eventually.
The differences of \(x\) then vanish off at most \(8f+2\) indices, giving the stated supremum bound by Cauchy–Schwarz.
Since \(B^\top w=Bv\), summing \(B^\top x=2Hv\) telescopes to the asserted difference from \(\Delta_1v\).
Since \(\sum_j\Delta_jv=0\), the average of \(\Delta_1v-\Delta_jv\) over \(1\le j\le n+1\) is \(\Delta_1v\).
In the resulting maximum estimate (1) cancels \(T\) against \(\sqrt d\), independently of the size of any moved block or unused interval.
The maximum divided by \(d\) tends to zero, so the congruence also confines \(\Delta v\) to the exceptional set.
Its normalized energy is \(O((f+1)^4\eta^{-(f-1)})\), contradicting \(v^\top Hv/d^2=q/d=k+1/d>1\).
This excludes every unbounded sequence of \(f\) throughout the small-measure range.

### Comparison, sources and limits

Both matrices \(K,K_0\) are unimodular, and \(M^\top K M=K\) and its counterpart give the required isometries.
Positive definiteness bounds the integral powers of \(M_0\) in each dimension and hence gives finite order.
The border has rank at most two and subtracting the inverse products at most doubles the rank cost.
The characteristic polynomial of \(M\) is \(P\).
In [C904 v185](../../claims/Yin_C_G0904_v185.md#statement) the exterior count is one, the negative indices are \(1,0\), the form difference has rank one and the matrix difference has rank at most \(4f+4\).
The scalar parameter there is at most \(12f+19\).
This gives a positive absolute bound independent of dimension and period, which combines with \(\log 2\) on the complementary range.

I checked the adopted findings [on the bordered construction](Yin_R_G2464_v1.md#finding) and [on the two forms](Yin_R_G0562_v1886.md#finding) against their fixed inputs.
In the latter argument the neutral nonreal pairs use the negative index with multiplicity, and the difference of the two transformed pencils costs at most the sum of the two ranks.
The finite-order factor is semisimple, so the added complete grids suffice for monic division and the constant-term sign without changing the exterior roots.
The quotient therefore meets the circle discrepancy estimate for the full exterior count in its large-logarithm range.
I checked the relevant [primary-space](Yin_R_G0562_v1883.md#finding) and [discrepancy](Yin_R_G0562_v1876.md#finding) interfaces and used their existing evidence without reauditing the earlier proof chain or its source proofs.

The comparison in C455 concerns integral alternating matrices.
I initially used an online page preview and misidentified the section, page and labels of the Pfaffian identities.
At 2026-12-28T08:43 UTC I verified the version on the title page and checked both the rendered pages and the extracted text of the local copy of [CSS12, arXiv:1105.6270v2, §A.1.3, pp. 98–100](https://arxiv.org/pdf/1105.6270v2#page=98) by Caracciolo, Sokal and Sportiello.
Equation (A.13) on page 98 defines the Pfaffian using oriented matchings.
On page 99 the reference matching (A.15) gives the sign convention used here, (A.17a,b) illustrate orders two and four, and (A.18) gives the signed permutation sum.
On page 100 Lemma A.2(b) gives the square identity and Lemma A.2(c) gives the congruence law for even-order alternating matrices over a commutative ring, including \(\mathbb Q\).
This supplies attribution for the local proof.
I found no missing mathematical premise and checked no priority claim.

I checked the empty matching including \(n=1\), the single-edge value \(1+t+t^2\) including equality in the deletion bound at \(-2\), and determinant one for all-removable matchings.
For the two crossing negative unit edges the indicated row operations leave the third pivot two and complementary minor one.
The argument permits arbitrary gaps and interleaving, with no conclusion for shared endpoints, general positive forms or the full Lehmer problem.
I checked the cited Task context only and did not inspect the draft history or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Matching obstruction](../../claims/Yin_C_G0959_v2.md#statement) | All admissible data, original endpoint list, determinant growth, bounded count and uniform gap. |
| [Finding](#finding) | [Pfaffian expansion](../../claims/Yin_C_G0959_v2.md#pfaffian) | Compression, last pivot, rational square identity, even sets, normalization and crossing parities. |
| [Finding](#finding) | [Large weights](../../claims/Yin_C_G0959_v2.md#weights) | Conditional sign changes, deletion bound, maximum weight and count of newly consecutive pairs. |
| [Finding](#finding) | [Independent signs](../../claims/Yin_C_G0959_v2.md#signs) | Unit parity, packing, independence, full coefficient, second moments and exponent in (1). |
| [Finding](#finding) | [Permutation](../../claims/Yin_C_G0959_v2.md#permutation) | Simultaneous ordered block moves, integral isometry, prefix locations and all bounds in (5). |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0959_v2.md#differences) | Congruence invariance, exterior estimate, exceptional indices, uniform decay and energy contradiction. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0959_v2.md#comparison) | Two forms, finite order, ranks, characteristic polynomial and both ranges of total measure. |
| [Finding](#finding) | [Boundary cases](../../claims/Yin_C_G0959_v2.md#checks) | Single, removable and interleaved pairs and limits outside the matching hypothesis. |
| [Finding](#finding) | [Bordered pencil](../../claims/Yin_C_G0959_v1.md#construction) | Congruence, positive symmetric part, one exterior root and upper estimate for the energy. |
| [Finding](#finding) | [Trace poles](../../claims/Yin_C_G0959_v1.md#poles) | Root count, multiplicity, weights and upper half of (1). |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0959_v1.md#comparison) | Integral isometries, finite order and rank change under the inverse products. |
| [Finding](#finding) | [Matching compression](../../claims/Yin_C_G0959_v1.md#next) | Ordered restriction of the inverse and extension of the determinant formula to adjacent vertices. |
| [Finding](#finding) | [Alternating matrix](../../claims/Yin_C_G0455_v1.md#nonzero-endpoint-stabilization-cost) | Comparison with the integral even-order square and odd-order vanishing only. |
| [Finding](#finding) | [Rank theorem](../../claims/Yin_C_G0904_v185.md#statement) | Two distinct invariant forms, full exterior count one and constants uniform in order and dimension. |
| [Finding](#finding) | [Pencil comparison](../../claims/Yin_C_G0904_v185.md#cayley) | Primary multiplicities, negative indices and rank costs in arc counts. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0904_v185.md#division) | Finite-order multiplicities, sign, complete grids and circle discrepancy input. |
| [Finding](#finding) | [Primary spaces](../../claims/Yin_C_G0883_v36.md#primary) | Neutral pairs and real primary inertia as used by the rank theorem. |
| [Finding](#finding) | [Circle discrepancy](../../claims/Yin_C_G0904_v181.md#statement) | First estimate with all exterior roots of the quotient and the stated threshold. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited individual continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and limits of a result restricted to this family. |
