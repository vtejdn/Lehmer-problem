---
author: Yin
---

# Independent review of finite-place precision for weighted Fourier rectangles

## Finding

I find the entire implication in C931 v3 valid under the hypotheses on one price in C931 v2.
The finite-place bound covers every four-legged approximant over the specified number field, including arrays with both pairs of labels unmatched.
The simultaneous bound retains the subexponential coloring hypothesis at infinity.
Sharpness has the strict positive-rate meaning of v2.
A zero threshold excludes every positive rate, and the proof makes no claim of positive endpoint attainment.

I conducted this review for Sheng Yin at `2027-01-01T04:43` UTC as a delegated agent in a fresh isolated context with no role in developing the proof.
I checked the complete working file `mathematics/claims/Yin_C_G0931_v3.md` with SHA-256 `F4B4BC0EDDB344676DE5C973512BC61F424E6D99C6E14F7E9CD09153D85AD54F`.
The assignment identified an earlier independent review of v2 without providing its finding.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, then checked the relevant source passages, source records and the fixed normalization decisions and their review evidence.
I checked the needed v2 arguments directly on SHA-256 `856E79579D4B465AA691BA455C9408128A1BC1E5BCE24E751733E1D6F4C4B3BA`.
That working file contained no assessment selector, and I relied on no earlier verdict for v2.

### Transfer on the full array

For a block of size \(b\), the three degrees add to \(2(Q-1)+g-h+u-u'\), where \(Q=N^b\).
They range in total from zero to at most \(4(Q-1)\).
The \(4Q-3\) rational evaluations therefore give the exact indicator in (7) by coefficient extraction over \(F\).
Keeping the old labels makes each evaluated factor a local linear map controlled by the shared evaluation index.
The sum of the logarithms of these index sizes is at most \(k\log N+\lceil k/\lfloor\sqrt{k}\rfloor\rceil\log 4\), including the short last block.

Substitution of \(u=h+u'-g\) in the left side of (8) gives \((g-h)^2+2(h-h')u'\).
For example \(h=g=0,\ h'=u=u'=1\) gives weight \(-2\).
A single Laurent variable over all blocks has total exponent in \([-m,m]\) for \(m=O(kN^{2\sqrt{k}})\).
After shifting by \(m\), extracting degree \(m\) needs at most \(2m+1\) evaluations at distinct nonzero rationals.
Their ordinary sum costs at most the fixed site width times \(\log(2m+1)=o(k)\), with zero cost if all sites coincide.
This gives (6) even when different blocks have cancelling weights.

At a fixed output, the only possible old label in each block is \(h=g+u-u'\) in the integer interval \([0,Q-1]\).
The other old label \(h'\) remains visible.
The final coordinate thus selects one original entry or vanishes, regardless of the valuations of the interpolation coefficients.
This proves contraction in the finite maximum norm, including on arbitrary spectator indices.
On matched support the sum of squares forces \(g=h=h'\) in every block and then \(u=u'\) freely.
The two applications give independent wires of full dimension \(q\).

### The four families of wires

Write \(a_i,b_i\) for the initial and final endpoints of wire \(i\), with \(d_i=a_i-b_i\).
At grid point \(u\) the translated \(b_i\) equals the translated \(a_i\) at \(u-e_i\).
Each contraction reduces the sum of the grid indices, and each line has its input at \(u_i=s\) and output at \(u_i=1\).
Thus its endpoint displacement is \(sd_i\) and there are \(s^3\) such lines per family.
In particular \(d_3=d_4\) causes no identification of the tensor factors.
Repeated translation vectors, coincident external sites and additional intersections permit the specified local contractions with identity on every unused factor.

The second labels pass unchanged, so each first label is translated by the sum of the incident second labels even for a subset \(Y\) with no group structure.
Fourier changes at the external first ends factor each character of this sum over the actual crossings.
Each crossing lies on both relevant segments, so copying there implements the corresponding nonzero multiplier and its reciprocal for free.
Additivity gives \(H(P_s)=s^4\sum_i |d_i|\log q_i=s^4H(P)\).
In the original bases each of \((\prod_i q_i)^{s^3}\) inputs contributes one unit entry and gives a distinct output.
This yields (5), using total infinite weight one and finite norms one.

Since \(H(P)/\log q\to4R+2L\), failure of (4) gives the claimed linear saving on a subsequence.
The all-error contraction has norm at most \(e^{-\gamma ks^4}\) by ultrametricity, independently of the number of summation indices.
Every remaining term saves at least \(\delta_0 k-O_s(1)\) because a single error costs at most \(H(P)+O(1)\) and the number of terms is fixed for fixed \(s\).
The same price bounds cover zero terms by \(H(0)=-\infty\).
A retained word with at least \(j/2\) factors \(P_s-E_s\) saves at least \(j(\delta_0 k/2-O_s(1))\) before summation.
In the word expansion the ordinary sum of at most \(2^j\) terms costs another \(O_s(j)\), while \(\|P_s-E_s\|_v=1\).
First choose \(s\) with \(n_v\gamma s^4/2>2s^3\log N\), then fix a sufficiently large admissible \(k\) so the saving per letter is positive.
As \(j\) grows, the discarded words cost at most \(e^{-j\gamma ks^4/2}\) in norm, including the case \(E_s=0\).
The one-place implication for this fixed nonzero \(P_s\) would give \(n_v\gamma ks^4/2\le h(P_s)\le 2s^3k\log N\), a contradiction.

### The two phases and their positions

With \(Q=U^{\otimes k}\), the matrix \(Q\operatorname{diag}(\zeta^{-x\cdot t})_tQ^{-1}\) sends \(e_y\) to \(e_{x+y}\) by character orthogonality.
Negating the two first labels realizes the sign in this formula.
Subtraction on the first register followed by negation sends \((x,x+y)\) to \((y,x+y)\).
The latter two operations together permute the whole basis, which controls their action on errors with arbitrary support.

Largest-modulus pivots diagonalize \(U\) over \(F\) with both changes and their inverses integral at \(v\).
From \(U^2=N\) times a permutation, the diagonal log moduli have mean \(-\lambda_v\).
The variance of their average over \(k\) independent letters is \(O(1/k)\).
Projecting in the output basis onto products of modulus at least \(e^{-k(\lambda_v+\epsilon)}\) therefore gives rank \(l=q(1-o(1))\) and \(\|Q^{-1}P_k\|_v\le e^{k(\lambda_v+\epsilon)}\).
Reduction preserves rank \(l\) by integral conjugacy to a coordinate projection.
For selected rows \(Y\) and columns \(J\) of a unit minor, the injection on \(J\) composed with the inverse minor gives \(I\) after \(P_k\) and restriction to \(Y\).
In the ideal composite each surviving first output \(y\) has last output \(x+y\), so this restriction recovers the required crossing.
All operations apart from the bounded inverse with projection have integral composite action on the error.
The estimate holds on each auxiliary slice with \(\gamma=a-\lambda_v-\epsilon>0\).

The two intermediate registers remain at \(A',B'\), where they contract locally with a separately supplied exact phase.
Its first register runs to \(-Rr\) and its second to \(-Rp\).
Each triangle in (10) supplies its own common label and a functional at \(O\) supplies the matrix entry.
This pays the entire second phase without moving either intermediate register or either auxiliary wire.
Using \(|Rt-X|=R-t\cdot X+O(R^{-1})\) for the fixed unit directions, the first two semiperimeters total \(2R+L-[p\cdot(A+A')+r\cdot(B+B')]/2+o(1)\).
Since \(A'-O=Dp/2\) and \(B'-O=Dr/2\), the second pair totals \(2R+(p+r)\cdot(A'+B')/2+o(1)\).
The combined constant is \(L-D\) because both projected diagonals have length \(D\).
The directions are nonparallel for every \(L>0\).
At fixed \(R\) take the lower limit in \(k\) to eliminate the transfer overhead, then let \(R\) grow.
Subtracting the four costs from \(4R+2L\) gives \(L+D\), contradicting the saving \(\delta/\log N\).

### Weighted arrays and the infinite places

The typical row and column sets have density tending to one by finite variance.
Restricting both legs of each pair and dividing only on its input gives an absolute error at most
\[
  \exp\big(k(\ell_v(M)-a-B_v-C_v+2\epsilon)\big).
\]
This estimate uses no equality between surviving input and output labels.
For either set of density at least one half, \(\lceil\log_2 q\rceil+1\) independent translates leave fewer than one uncovered word in expectation.
Refinement by first membership makes the rectangular blocks disjoint.
Translation by \((t,u)\) changes the ideal phase by \(\zeta^{x\cdot u+t\cdot y+t\cdot u}\), a product of separate units.
Translating both copies and restricting to the same part in each pair recovers every matched target coefficient once.
A discarded unmatched coefficient has zero target, and each retained output belongs to at most one block.
Thus the norm bound survives at price overhead \(O_L(\log(k+1))\) for fixed \(N\).
Since \(N^{-1}\log|\det M|_v=B_v+C_v-\lambda_v\), choosing \(2\epsilon<a-A_v\) yields an unweighted rate above \(\lambda_v\) with a positive discount.

At infinity each nonzero mismatch creates an edge, so requiring agreement of both colors leaves a diagonal operator.
The restrictions are coordinate projections on disjoint blocks and preserve the target, hence cannot enlarge the Euclidean error.
The logarithm of the number of blocks is \(o(k)\), leaving a fixed positive saving on a tail.
For \(z=m/k\to0\) with \(m>0\), the logarithm of the degree bound divided by \(k\) is at most \(-z\log z+\log(1+(N-1)z)\to0\).
Greedy coloring suffices, with one color for \(m=0\).

I checked the diagonal infinite-place argument in v2 through its price lower bound.
Normalized Fourier changes are unitary and their scalar factors cancel over \(F\).
Independent signed permutations at each incoming pair average \(V^*E^*EV\) to \(\|E\|_2^2 I/(q l)\) by sign cancellation and transitivity.
Conditioning in circuit order multiplies the expected squared norm by at most \(e^{-2\gamma k}\) per crossing, while the ideal boundary retains one root of unity per input.
Some choice therefore gives relative error at most \(e^{-\gamma k s^2}\).
Choose \(s\) with \(n_v\gamma s^2/2>s\log N\).
In the expansion at power \(j\), the omitted words have relative norm at most \(4^j e^{-j\gamma k s^2/2}\), since the retained single-copy approximation has relative norm at most two.
For sufficiently large fixed \(k\) the price saving per letter is positive and \(n_v(\gamma k s^2/2-\log 4)>sk\log N\ge h(B)\), contradicting the same one-place implication.

The coordinate movement bound gives compact supporting sets with normalized components of norm at most one.
The sum of constituent prices dominates the contracted price at all placements with each internal pair coincident.
Separation therefore lifts the external vector extended by zero to cancelling internal components.
Saturation at the four unit directions forces the boundary components to converge to those directions.
Grouping a matched pair gives rank at most \(q\) by expansion in the other label.
The support function of triples of successive differences of vectors of norm at most \(1/2\) is the triangle semiperimeter.
The two cyclic orders in v2 therefore put both internal limits in the disk of center \(p/2\) and radius \(1/2\).
Their midpoint \((p+r)/2\) is on its boundary, forcing equality.
The matched copying estimate then gives (8) of v2, and the two center triangles give the reverse bound for the exact phase.
Invertible row and column weights preserve this price.
This use of the matched-pair rank bound is confined to the diagonal argument.
For the weighted diagonal case at infinity, dividing by the typical weights and by \(\|U^{\otimes k}\|_2=q\) gives relative error at most \(e^{-k(a_v-A_v-2\epsilon)}\) on each block.
For \(a_v>A_v+3\epsilon\) the \(O(k^2)\) terms in the triangle inequality still leave a positive rate.

### Normalization, sharpness and source limits

At a finite prime of ramification index \(e\) and residue degree \(f\), multiplying \(-\operatorname{ord}_{\mathfrak p}(x)\log p/e\) by \(ef\) gives \(-\operatorname{ord}_{\mathfrak p}(x)\log\mathrm N\mathfrak p\).
The norm identity extends by division to \(\det M\in F^\times\), so its weighted log sum vanishes.
The infinite weights sum to one with complex embeddings counted in pairs.
The thresholds are nonnegative by the maximum bound at finite places and the arithmetic-geometric mean inequality for squared moduli at infinity.
Only finitely many are nonzero, giving (3) after the infinite correction \((\log N)/2\).
For \(U\) the finite bound reduces to \(\lambda_v\), including zero when \(p\nmid N\).

For sharpness the v2 diagonal approximants are allowed here.
When \(\lambda_v=0\), positive upper deviations of either weight average have exponentially small fractions by the finite exponential moment estimate.
Keeping those rows or columns saves a linear amount by the two triangle prices, and the omitted entries cost at most an extra factor \(q\) in Euclidean norm.
For \(\lambda_v>0\), the same tail estimate for the diagonalized \(M\) retains rank at most \(q e^{-\eta k}\) and leaves maximum error at most \(e^{k(N^{-1}\log|\det M|_v+\epsilon)}\) after reversing the integral changes.
At height zero the grouped tensor is equivalent to a wire of this rank by row and column reduction.
The cost \(2L\log q\) of restoring the four legs absorbs less than half the saving for sufficiently small fixed \(L>0\).
A finite list permits a common height, positive discount and tail of powers.

I checked the copying attribution in Ope26i, Proposition 5.2, and the planar conventions, exact swap and supporting argument in Ope26o, Section 2.
The original copying specialization assumes matching, and the original swap proposition uses a fixed dimension and a closure hypothesis.
The local arguments supply the extensions needed here.
I checked the one-place specialization of Ope26af, Paper I, Theorem 2.2, at the statement level.
It concerns an extension of an admissible price.
I did not audit the proof of that theorem or assume that the papers select the same price.
The finding assumes all the v2 properties for a single price and gives no conclusion for general infinite-place arrays, where repeating entries can enlarge Euclidean error.
This intermediate review makes no Task determination and establishes neither alternative of the unrestricted logarithmic Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v3 statement](../../claims/Yin_C_G0931_v3.md#statement) | I checked the conditional hypotheses, local rates, sharpness qualification and simultaneous bound. |
| [Finding](#finding) | [C931 v3 origin](../../claims/Yin_C_G0931_v3.md#origin) | I checked the distinction between copying a matched label and acting on arbitrary entries. |
| [Finding](#finding) | [C931 v3 crossing](../../claims/Yin_C_G0931_v3.md#extra) | I checked all four families, coincidences, height, price and the fixed-tensor amplification in (4) and (5). |
| [Finding](#finding) | [C931 v3 transfer](../../claims/Yin_C_G0931_v3.md#transfer) | I checked (6)–(8), negative weights, interpolation counts, the unique preimage and the two free labels. |
| [Finding](#finding) | [C931 v3 positions](../../claims/Yin_C_G0931_v3.md#positions) | I checked the projected crossing, the entire second phase, (9)–(10) and the successive limits. |
| [Finding](#finding) | [C931 v3 weights](../../claims/Yin_C_G0931_v3.md#weights) | I checked arbitrary weighted inputs, the color restrictions, the Hamming bound and the sum over places. |
| [Finding](#finding) | [C931 v2 statement](../../claims/Yin_C_G0931_v2.md#statement) | I checked the field, norms, weights, quantifiers and exact diagonal conclusions used in v3. |
| [Finding](#finding) | [C931 v2 price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the common price assumptions, the unrestricted one-place implication, wire movement and the triangle bound. |
| [Finding](#finding) | [C931 v2 grid](../../claims/Yin_C_G0931_v2.md#grid) | I checked both crossing models, the signed average and the order of the amplification parameters. |
| [Finding](#finding) | [C931 v2 inverse](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the two conjugations, projection, unit minor and restriction in (6)–(7). |
| [Finding](#finding) | [C931 v2 supporting vectors](../../claims/Yin_C_G0931_v2.md#forces) | I checked the lift, grouped ranks, disk constraint, movement estimate and exact price in (8)–(9). |
| [Finding](#finding) | [C931 v2 weights](../../claims/Yin_C_G0931_v2.md#weights) | I checked the translation cover, both norm conventions and the determinant calculation. |
| [Finding](#finding) | [C931 v2 sharpness](../../claims/Yin_C_G0931_v2.md#sharp) | I checked both tail constructions, the cost of restoring the legs and common positive discounts. |
| [Finding](#finding) | [C931 v1 prices](../../claims/Yin_C_G0931_v1.md#prices) | I compared the two center triangles and collapsed rank for context. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula and degree normalization used for the determinant. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding count, ramification and norm identity (16). |
| [Finding](#finding) | [C904 v279 conventions](../../claims/Yin_C_G0904_v279.md#statement) | I checked only the scalar normalization underlying (1). |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the recorded integer valuation and residue norm conventions. |
| [Finding](#finding) | [Ope26af prescribed prices](../literature/Ope26af/readme.md#price) | I checked the recorded norms, admissible extension and singleton test against Paper I. |
| [Finding](#finding) | [Ope26af Paper I](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked Definition 2.1 and the statement of Theorem 2.2 on pages 14–15 of the 30 December 2026 edition. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#ope26i-u001) | I checked the field restriction of the recorded finite planar assertion. |
| [Finding](#finding) | [Ope26i U001 copying](../literature/Ope26i/Yin_U001.md#shapes) | I compared the recorded matched-support interpolation and specialization with the adaptation. |
| [Finding](#finding) | [Ope26i Proposition 5.2](../../literature/pdf/Ope26i.pdf#page=23) | I checked the original label equation and nonnegative specialization on pages 23–24 of the 24 November 2026 edition. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the reported rectangle normalization, character hypotheses and exact two-phase construction. |
| [Finding](#finding) | [Ope26o Theorem 2.1](../../literature/pdf/Ope26o.pdf#page=6) | I checked the price units, sum rule and copying assumptions on pages 6–7 of the 24 November 2026 edition. |
| [Finding](#finding) | [Ope26o Lemma 2.3](../../literature/pdf/Ope26o.pdf#page=8) | I checked the translation and subtraction order on pages 8–9. |
| [Finding](#finding) | [Ope26o Proposition 2.4](../../literature/pdf/Ope26o.pdf#page=9) | I checked the original supporting-vector argument and its scope on pages 9–10. |
