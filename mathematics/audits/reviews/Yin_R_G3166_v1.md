---
author: Yin
---

# Independent review of precision on weighted Fourier rectangles

## Finding

I find no mathematical gap in (1)–(12) of [C931 v2](../../claims/Yin_C_G0931_v2.md#statement) under the stated assumptions on a single price.
The individual bounds, the simultaneous construction at strict interior rates and the supremum hold for the specified diagonal operators.
At a crossing I take the unrestricted arrays to be over the fixed number field carrying the chosen place, as in the height implication.
Endpoint attainment and arbitrary four-legged approximants at the rectangle remain outside the conclusion.
This review concerns an intermediate Claim only.

I performed this review for Sheng Yin at 2027-01-01T04:31 UTC as a separate agent in a fresh isolated context with no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0931_v2.md` with SHA-256 `856E79579D4B465AA691BA455C9408128A1BC1E5BCE24E751733E1D6F4C4B3BA`.
I first read the fixed proof and relevant mathematical inputs with assessment histories withheld and formed my findings before consulting input decisions and earlier audit evidence.
I checked the cited primary passages and compared the local source records and the relevant input selections at their actual scope.
I used no development discussions, defenses or prior verdicts as proof.

### Price and field conventions

On pages 6–7 of Ope26o, multiplying the base-two price by \(\log 2\) gives the common-label cost \(w\log q\) and makes (2.2) subadditivity of \(\exp(H/w)\).
Grouping and inserting trivial legs allow one to use the union of the sites for a product or a sum.
The two triangles in (3) have sides \(L,\sqrt{1+L^2}/2,\sqrt{1+L^2}/2\), so the row and column costs have exactly the stated coefficients even for unequal dimensions.
At height zero the two grouped spaces carry a matrix of the original rank, since each map to the repeated index coordinates has a left inverse.
Local rank reduction and its reverse identify this price with log rank at unit width.

I checked Definition 2.1 and Theorem 2.2 of Ope26af, Paper I, on pages 14–15 of the 30 December 2026 text.
Its forward comparison for an extension of an admissible rational Euclidean price specializes to the singleton used here, with positive fixed savings, the whole Euclidean entry norm at infinity and the maximum entry norm at finite places.
The candidate assumes that implication together with the geometric properties for the same \(H\).
I checked the exact swap and force arguments on pages 8–10 of Ope26o and the adaptations below.
The construction of the geometric price, the proof of the arithmetic comparison and existence of a joint choice are outside this conditional finding.

For a prime over \(p\) of ramification index \(e\) and residue degree \(f\), the local term for a scalar \(z\ne0\) is \(-f\operatorname{ord}_{\mathfrak p}(z)\log p/[F:\mathbb Q]\).
Indeed the logarithm uses \(\operatorname{ord}_{\mathfrak p}/e\) and the local degree is \(ef\).
Summing and taking a quotient of algebraic integers cancels the archimedean norm contribution, with complex embeddings counted in pairs.
This checks the use of C904 v313 and its local degree inputs, including total infinite weight one and invariance under field extension.

### Crossing and amplification

For the order \(p,r,-r,-p\) the \(q\)-wire joins the first leg to the fourth after diagonalizing the translations, and the \(l\)-wire joins the second to the third.
In the array, the \(y\)-labels pass through unchanged at a finite place and each \(x\) acquires their sum.
External Fourier changes on the \(x\)-wires therefore give a product of characters at the intersections even for a subset \(Y\) with no group structure.
At infinity one can undo the final wire permutations and express each factor using the two initial labels by composing with the preceding permutations.
Copying to the intersections implements both multiplication and division by these nonzero factors.
The \(s\) wires of each type have length \(2s\), proving the price in (5).
In the original bases each of the \((ql)^s\) inputs contributes one root of unity, giving finite norms one and Euclidean norm \((ql)^{s/2}\) at every embedding.

At a finite place each summand of each contracted error entry has \(s^2\) small factors.
At infinity the independent input signs kill an off-diagonal pair as soon as either index differs.
The permutations average the diagonal to \(\|E\|_v^2/(ql)\).
In decreasing \(i+j\) order the current operator acts on the two available wires tensored with identities on the rest.
Conditioning on the accumulated map \(K\) thus multiplies \(\operatorname{tr}(K^*K)\) in expectation by at most \(e^{-2\gamma k}\).
The initial trace is \((ql)^s\), so some choice gives the claimed relative error after taking the square root.

Write \(w_0,w_s\) for the crossing and boundary widths.
Since \(\log l=\log q+o(k)\), failure of (4) gives the proposed linear saving \(\delta_0 k\) on a subsequence.
The price overhead for \(E\) is at most \(w_0\log 2\).
Consequently \(C_s=s^2(w_0+w_s)\log 2\) bounds both overheads for \(Z_*,E_*\), with the saving \(\delta_0 k\) retained for \(Z_*\) because every surviving term contains \(Z\).
If \(E_*=0\), this already contradicts \(Z_*=B\) for large \(k\).
For the retained words at power \(j\) a valid per-copy saving is \(\delta_0 k/2-C_s-w_s\log 2\).
For the omitted words a valid rate is \(\gamma k s^2/2-2\log 2\), allowing factors \(2^j\) for the count and for the relative norms of the \(Z_*\) factors.
Choose \(s\) with \(n_v\gamma s^2/2>s\log N\), then one available \(k\) making the saving positive and the weighted rate greater than \(sk\log N\ge h(B)\).
Now the field, maps, format, placement and \(B\) are fixed while \(j\) grows.
This is exactly where the one-place hypothesis rules out the saving.

### Register order and the finite inverse

For the negative phase in the first register label, the second-register entry from \(y\) to \(t\) is \(q^{-1}\sum_u\zeta^{(t-x-y)\cdot u}\) with \(Q^{-1}\) first and \(Q\) last.
It selects \(t=x+y\), with the first register restored to \(x\).
The exact subtraction and negation send \((x,t)\) to \((t-x,t)\), so (6) has \(y\) at the first output and \(x+y\) at the last.
At infinity, \(Q^{-1}\) on the first input and \(Q\) on the last output diagonalize the remaining translation.
Each Fourier pair has cancelling scalar norms, so the error in Euclidean entry norm is at most \(qe^{-ka_v}\).
All unnormalized maps are over \(F\).

At a finite place write \(A U B_1=\Delta\) with both change matrices and their inverses integral at \(v\).
A largest pivot makes every elimination multiplier integral, also when the matrix being reduced has denominators.
Write \(A_k,B_{1,k},\Delta_k\) for their powers and \(\Pi\) for the retained diagonal coordinates of (7).
Then \(P_k=A_k^{-1}\Pi A_k\) and \(Q^{-1}P_k=B_{1,k}\Delta_k^{-1}\Pi A_k\).
The identity \(U^2=NJ\) for a permutation \(J\) gives mean log modulus \(-\lambda_v\), so the variance bound discards \(o(q)\) coordinates.
Only the displayed inverse costs \(e^{k(\lambda_v+\epsilon)}\), since the entire later exact operation is a permutation.

Reduction preserves the projection rank \(l\) by this integral conjugacy.
For column set \(I\) and row set \(Y\) of a unit minor, use the injection into \(I\) composed with \(P_k[Y,I]^{-1}\).
After \(P_k\) the coefficients on \(Y\) are the original coordinates and the injection has norm at most one.
On basis input \(x,j\) every component \(z\) before row selection has output \(e_z\otimes e_{x+z}\) with its projected coefficient.
Selecting \(Y\) on the first output therefore gives precisely \(e_j\otimes e_{x+j}\) for \(j\in Y\).
This preserves the error estimate and leaves both internal registers of dimension \(q\).

### Supporting vectors in varying formats

Each separate restriction is valid for every placement of its leg.
Identifying the two positions of each contracted pair bounds the output support function by that of the compact convex image of the two force sets.
Separation lifts the output force extended by internal zeros, with opposite components at each pair.
After dividing by \(\log q\) the external bounds in register order are \(1,\log l/\log q,\log l/\log q,1\), and each internal bound is one.
Thus (4) forces all four dot products to tend to one.
The limiting vectors live in a fixed product of planar disks even though the tensor spaces grow.

Grouping the first phase's columns leaves at most \(q\) simple terms indexed by rows, and grouping the second phase's rows gives the analogous column expansion.
The triangle support bound places the partial sums \(0,p,p-u\) and \(0,-p,v'-p\) in respective disks of radius \(1/2\).
The first two points fix each center, so \(u,v'\) both lie within \(1/2\) of \(p/2\).
Their midpoint \((p+r)/2\) is on the boundary by force balance and \(|r|=1\), giving equality of the internal limits.
At fixed \(R\) this gives the lower bound at \(Rp,Rr,A',B'\) on a subsequence realizing the original lower limit.
The first phase has matched labels before restriction, allowing both input legs to be moved by copying and erasing.
Expansion of each distance \(|Rp-X|=R-p\cdot X+O_X(1/R)\) and its \(r\) counterpart is uniform after normalization.
Subtracting the copying costs and then sending \(R\) to infinity gives the crossed terms \(p\cdot(A-B')\) and \(r\cdot(B-A')\) in addition to the two vertical lengths, all with coefficient \(1/2\).
The two diagonal directions are nonparallel for \(L>0\), proving (8).
The exact swap saturates the external bound and (3) gives the reverse inequality in (9), with invertible weights removable at individual legs.
Thus (1) contradicts (8) whenever the transformed error decays exponentially.
The grouping and copying steps need the original diagonal-operator format.

### Weights, attainable rates and grid norms

The determinant contribution per letter is \(B_v+C_v+\tfrac12\log|N|_v\).
At infinity the Euclidean norms of the two weight vectors each contribute at least their mean log modulus plus \(\tfrac12\log N\) on the logarithmic scale.
At finite places each maximum dominates the mean and \(\lambda_v\ge0\).
This verifies (10), nonnegativity and the unweighted specialization, with finite support by the unit property away from finitely many primes.

On the typical rows and columns the inverse weight cost is at most \(e^{k(-B_v-C_v+2\epsilon)}\), so the exponent per letter in (11) is \(A_v-\lambda_v-a_v+2\epsilon\).
At this same \(k\), \(m=\lceil\log_2 q\rceil+1\) independent translates leave at most \(q2^{-m}<1\) points uncovered in expectation in each coordinate.
Choose a cover for each and take the product of their first-cover partitions.
Translating by \(d,e\) contributes \(\zeta^{d\cdot y+x\cdot e+d\cdot e}\), removable by separate unit scalings.
Restriction, relabeling of both copies and zero extension give at most \(m^2\) summands with price overhead at most \((1+L)\log(m^2)\).
The error multiplier \(m^2\) still leaves rate \(\lambda_v+\epsilon/2\) for large \(k\), alongside discount \(\delta/2\).
This proves the individual bound on any unbounded sequence at that place.
Summing uses nonnegativity outside \(V\) and scalar cancellation for \(\det M\), giving (2).

The exponential estimate for either upper tail follows by choosing \(s>0\) with \(\log\mathbb E e^{sX}<s\epsilon/2\) for the centered finite distribution.
When \(\lambda_v=0\), the union of exceptional rows and columns splits into the exceptional rows and the exceptional columns on the remaining rows.
Each nonempty piece saves at least \(\eta k(L+\sqrt{1+L^2})/2\) by (3), before the cost \((1+L)\log 2\) of addition.
The omitted entries cost at most \(q^{\chi_v}e^{k(B_v+C_v+2\epsilon)}\) in norm, sufficient for (1).

At a bad prime the diagonal products above the threshold have rank at most \(qe^{-\eta k}\), and reversing the integral changes keeps the residual norm at most \(e^{k(b_v+\epsilon)}\) in the original matrix.
The resulting matrix is then used as the coefficient array of the diagonal operator.
At height zero its log rank saves \(\eta k\) or more, and \(2L\log q\le\eta k/2\) for \(L\le\eta/(4\log N)\).
Equation (9) gives the claimed strict discount.
The finite list allows a common height range, positive discount and starting power, with empty pieces omitted.
Approaching all positive \(A_v\) from below exhausts the sum, with the empty list giving zero.

For either sign the grid is permuted under embeddings and the monomial degrees are distinct modulo \(N\).
Orthogonality gives the sum \(N\|Q_0\|_2^2\) of squared row weights, and the \(N\) columns give the additional factor \(N\) in the squared entry norm.
Integrality gives finite norms at most one before rescaling.
Scalar multiplication at power \(k\) by the \(k\)-th power of the scalar preserves relative rates and prices, and the product formula preserves height.
This proves (12), including the dyadic constant-polynomial case where only the places over two contribute and their weights sum to one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v2](../../claims/Yin_C_G0931_v2.md#origin) | I distinguished the stated sources of the construction from the premises used in the proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v2.md#statement) | I checked (1)–(2), both power quantifiers, the place weights and the strict interior supremum. |
| [Finding](#finding) | [Price assumptions](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the joint price assumptions, movement of a leg and the rectangular bound (3). |
| [Finding](#finding) | [Crossing array](../../claims/Yin_C_G0931_v2.md#grid) | I checked (4)–(5), the two norms, price equality, amplification constants and the order of choices. |
| [Finding](#finding) | [Register maps](../../claims/Yin_C_G0931_v2.md#inverse) | I checked (6)–(7), the inverse basis, the unit minor and the external output order. |
| [Finding](#finding) | [Force limits](../../claims/Yin_C_G0931_v2.md#forces) | I checked the lift, dimensions, disk constraints, matched labels and both limits in (8)–(9). |
| [Finding](#finding) | [Weight removal](../../claims/Yin_C_G0931_v2.md#weights) | I checked (10)–(11), the independent translations at one power and the sum in (2). |
| [Finding](#finding) | [Constructions](../../claims/Yin_C_G0931_v2.md#sharp) | I checked both tail estimates, prices after extension and movement, and the common positive discount. |
| [Finding](#finding) | [Root grids](../../claims/Yin_C_G0931_v2.md#grids) | I checked (12), the sign choices, rescaling, the dyadic specialization and the stated limits. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula for scalars and the change of field for the place weights. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and norm calculation (16) underlying the normalization. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I compared the embedding and ideal weights used for scalar invariance in (1). |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal orders, residue norms and absolute values used in the conversion. |
| [Finding](#finding) | [BGH21, §2](../../literature/pdf/BGH21.pdf#page=4) | I compared the local degrees and the embedding formula on page 4. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I compared the four-leg convention and two-phase argument with the cited 24 November 2026 edition. |
| [Finding](#finding) | [Ope26o, Theorem 2.1](../../literature/pdf/Ope26o.pdf#page=6) | I checked the price units, spectral restrictions, copying and sum bounds on pages 6–7. |
| [Finding](#finding) | [Ope26o, Lemma 2.3](../../literature/pdf/Ope26o.pdf#page=8) | I checked controlled addition, subtraction and the outer change of basis on pages 8–9. |
| [Finding](#finding) | [Ope26o, Proposition 2.4](../../literature/pdf/Ope26o.pdf#page=9) | I compared the fixed-format force proof on pages 9–10 with the varying-format argument. |
| [Finding](#finding) | [Ope26af, prescribed price](../literature/Ope26af/readme.md#price) | I used the source locator for the admissibility hypothesis and the one-place specialization. |
| [Finding](#finding) | [Ope26af, Paper I](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the norms and fixed-input quantifiers of Definition 2.1 and Theorem 2.2 on pages 14–15. |
| [Finding](#finding) | [C931 v1, statement](../../claims/Yin_C_G0931_v1.md#statement) | I compared the earlier dyadic normalization, matched-leg format and scope. |
| [Finding](#finding) | [C931 v1, evaluation](../../claims/Yin_C_G0931_v1.md#argument) | I checked the evaluation identity (1) and the coefficient norm conversion for the two signs. |
| [Finding](#finding) | [C931 v1, prices](../../claims/Yin_C_G0931_v1.md#prices) | I checked the center construction and the collapsed matrix placement used for comparison. |
| [Finding](#finding) | [C931 v1, examples](../../claims/Yin_C_G0931_v1.md#controls) | I identified the comparison with the padded and unpadded examples as context independent of (12). |
| [Finding](#finding) | [C928 v29, box](../../claims/Yin_C_G0928_v29.md#box) | I checked the origin of the boundary idea, whose crossing calculation is given in v2. |
| [Finding](#finding) | [C928 v29, repetition](../../claims/Yin_C_G0928_v29.md#power) | I compared the order of fixing the boundary and taking the further power as context. |
| [Finding](#finding) | [C928 v29, truncation](../../claims/Yin_C_G0928_v29.md#inverse) | I compared the projection idea with the output-basis truncation proved in (7). |
| [Finding](#finding) | [Ope26ae, version note](../literature/Ope26ae/readme.md#version) | I treated the paper comparison as context only and drew no verification claim from the catalogue. |
