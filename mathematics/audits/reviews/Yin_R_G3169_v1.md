---
author: Yin
---
# Arbitrary finite-place errors for a Fourier rectangle

## Finding

At 2027-01-01T04:44 UTC I found the full argument of C931 v3 valid under the joint assumptions on a single price in C931 v2.
This covers (2) for unrestricted finite-place arrays, its stated sharpness and (3) with the coloring hypothesis at infinity.
I reviewed the working file `mathematics/claims/Yin_C_G0931_v3.md` with SHA-256 `F4B4BC0EDDB344676DE5C973512BC61F424E6D99C6E14F7E9CD09153D85AD54F`.
The v2 input had SHA-256 `856E79579D4B465AA691BA455C9408128A1BC1E5BCE24E751733E1D6F4C4B3BA`.

I worked for Sheng Yin as an isolated agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment sections withheld.
I then checked the relevant decisions, earlier checks of the local degree convention, literature units and cited source passages.
The inspected v2 file contained no selected assessment.
I checked the v2 arguments used here directly, including the archimedean bound and attainability.
This review makes no Task decision.

### The transfer on unmatched entries

For a block of size $b$ with $Q=N^b$, the three degrees add to $2(Q-1)+g-h+u-u'$.
Extracting degree $2(Q-1)$ therefore imposes (7), with $4Q-3$ evaluations sufficient even at the largest possible degree.
One shared evaluation index per block costs in total at most $w(A,A',Z)(\log q+O(\sqrt k))$ since the block lengths sum to $k$ and there are $O(\sqrt k)$ blocks.
Substitution of $u=u'+h-g$ gives exactly (8).
For unmatched labels the second term can be negative and different blocks can cancel.
The single Laurent coefficient still selects precisely the prescribed entries.
The absolute degree is at most $CkN^{2\sqrt k}$, so shifting to ordinary powers and interpolating costs $O(\log k+\sqrt k\log N)$ in log count.
The ordinary sum inequality on the fixed sites gives the required $o(k)$ in price.

For each fixed output, $h=g+u-u'$ is uniquely determined block by block and $h'$ is retained.
Outside the allowed range or off the selected coefficient the output is zero.
Thus every matrix row of the complete transfer is zero or a single coordinate selector over $F$.
This proves contraction in maximum norm even at primes dividing interpolation denominators.
On matched inputs the coefficient condition is a sum of integer squares equal to zero, forcing $g=h=h'$ and $u=u'$ with the common wire label free.
The two applications act on separate pairs and leave both new wires independent on the ideal tensor.
Repetition of a coordinate gives no corresponding general Euclidean estimate.

### The finite-place inverse and output restriction

With $Q=U^{\otimes k}$ on the full register, $Q\operatorname{diag}(\zeta^{-x\cdot u})Q^{-1}$ sends $e_y$ to $e_{y+x}$.
Negating both copies of the first label implements this sign.
The subsequent subtraction and first-output negation send $(u,v')$ to $(v'-u,v')$, hence give $(y,x+y)$ on ideal inputs.
This second operation is a permutation on the entire intermediate space.

Write $D_0=SUT_0$ diagonal with $S,T_0$ and their inverses integral at $v$.
A pivot of largest modulus makes every elimination multiplier integral, and all operations stay in $F$.
Since $U^2$ is $N$ times a permutation, the diagonal log moduli have mean $-\lambda_v$ even for $p\mid N$.
For their length $k$ sums, the fraction below $-k(\lambda_v+\epsilon)$ is $o(1)$ by the variance bound.
With $I$ the diagonal selector of the remaining products and $S_k=S^{\otimes k}$, the projection is $P_k=S_k^{-1} I S_k$.
Then $Q^{-1}P_k=T_0^{\otimes k}(D_0^{\otimes k})^{-1} I S_k$ has maximum norm at most $e^{k(\lambda_v+\epsilon)}$.
The forward transform is integral and the following permutation has norm one.

Reduction preserves the rank of the projection by its integral conjugation.
Choose rows $Y$ and columns $J$ of a full rank unit minor and inject into $J$ using its integral inverse.
For the resulting injection $K$, restriction of $P_k K$ to $Y$ is the identity.
On ideal input $(x,t)$ the intermediate superposition has coefficients $(P_k K)_{yt}$ at $(y,x+y)$, so restricting the first output removes every unwanted term.
This gives $\log|Y|=\log q+o(k)$.
All these operations tensor with the identity on the auxiliary labels, even where their legs share a site with a contracting index.
On each fixed slice the ultrametric inequality gives error at most $e^{-k(a-\lambda_v-\epsilon)}$ without a dimension factor or a second inverse loss.

### The boundary calculation and order of limits

The output at $u$ and input at $u-e_i$ coincide since $d_i$ is input minus output.
The index sum decreases at every connection, including when $d_3=d_4$.
Each family has $s^3$ independent boundary wires of length $s|d_i|$.
Every incoming tuple determines one path of labels through the circuit and the output recovers the tuple by reversing the translations.
In the original bases this gives finite norm one and $h(P_s)=s^3\sum_i\log q_i/2$.
For price alone, diagonalizing the total translations at the external ends factors the characters over crossings.
Each crossing lies on both relevant segments, so copying permits multiplication by the character and its reciprocal.
The extra wires contribute their own lengths by additivity, giving $H(P_s)=s^4 H(P)$ even at coincident sites.

Failure of (4) gives a saving $\delta_0 k$ on a subsequence since $H(P)/\log q\to4R+2L$.
Each single error costs at most $H(P)+O(1)$.
In $P_s-E_s$ every product contains a discounted factor, and at fixed $s$ the number of terms and the width are bounded independently of $k$.
Thus its saving is at least $\delta_0 k-O_s(1)$, while the all-error contraction has excess price at most $O_s(1)$ and norm at most $e^{-\gamma k s^4}$.
Consequently $P_s-E_s$ has norm at most one.
The words of length $j$ with at least half their factors equal to $P_s-E_s$ save at least $j(\delta_0 k/2-O_s(1))$ including the cost of summing at most $2^j$ terms.
Every omitted word has more than $j/2$ errors and their sum has relative norm at most $e^{-j\gamma k s^4/2}$.
Choosing $n_v\gamma s^4/2>2s^3\log N$ first and then fixing a sufficiently large $k$ gives positive discount and weighted rate greater than $h(P_s)$ for the same fixed tensor as $j$ grows.
A zero all-error contraction already contradicts the price saving.

Here $\gamma=a-\lambda_v-\epsilon>0$ for the unweighted contradiction.
At fixed $R$ the two transfers have sublinear overhead, and the second phase uses the internal legs at $A',B'$ with the first output at $-Rr$ and the second at $-Rp$.
The two displacements from $O$ to $A'$ and $B'$ are $(D/2)p$ and $(D/2)r$, so the constant terms in the four semiperimeters sum to $L-(p\cdot(A-B')+r\cdot(B-A'))/2=L-D$.
The directions are nonparallel for $L>0$.
Subtracting from (4) gives $\liminf_k H(Z_k)/\log q\ge L+D-o_R(1)$ for each sufficiently large fixed $R$, where the remainder tends to zero as $R$ tends to infinity.
This excludes the strict discount without requiring uniformity in $R$.

### Weights, colorings and the simultaneous bound

The typical row and column sets have densities tending to one by finite variance.
Dividing on the input legs alone changes the unweighted finite-place rate to at least $a-\ell_v(M)+B_v+C_v-2\epsilon$.
Since $N^{-1}\log|\det M|_v=B_v+C_v-\lambda_v$, a violation of (2) puts this above $\lambda_v$ for a sufficiently small fixed tolerance.
Each set of density at least one half covers the group with $O(k)$ translates by the expected uncovered count.
Partitioning each cover makes the paired blocks disjoint.
Translation contributes only separate character factors and a scalar of modulus one.
All discarded entries have zero target, and on each retained block only one translated error contributes even for unequal labels.
The $O(k^2)$ summands cost $O_L(\log(k+1))$, preserving a positive discount.

At infinity each pair of color classes gives one product of four coordinate restrictions.
A surviving unequal pair with a nonzero entry would be a monochromatic edge.
The resulting coordinate projection fixes the target and contracts the Euclidean error.
The product of the two color counts is $\exp(o(k))$, so the simultaneous discount survives for the finite list.
For $0<m=o(k)$ the logarithm of the degree bound is at most $m\log(k/m)+(N-1)m=o(k)$ by the stated choice of $z$.
For $m=0$ there are no edges.

For the v2 archimedean argument, the conjugating pairs are unitary after canceling scalar factors, so the error for the weighted swap is at most $q e^{-ka_v}$ in Euclidean entry norm for $U$.
Independent incoming signs kill the off-diagonal entries of the error Gram matrix in expectation, and the two independent permutations average its diagonal to $\|E\|_v^2/(q|Y|)$.
Conditioning in circuit order multiplies the expected squared norm by this factor at each crossing.
Some choice therefore has relative error at most $e^{-\gamma k s^2}$ while the ideal boundary still has root-of-unity weights and height $s\log(q|Y|)/2$.
The same word estimate now loses at most $O_s(1)$ in rate per letter from the ordinary triangle inequality, absorbed by fixing large $k$ after $s$.

For the resulting lower bound, movement bounds each normalized supporting vector component by one.
Near equality at the four unit directions forces convergence to those directions.
The sum of the two phase prices at shared internal positions is the support function of the compact convex image obtained by adding the internal components of their supporting vectors.
It dominates the boundary price for every placement, so separation lifts the boundary vector extended by zero with cancellation at each internal leg.
Grouping the column legs of the first phase and the row legs of the second gives rank at most $q$ in each case.
The triangle bound then places both limiting internal vectors in the disk of radius $1/2$ about $p/2$ by the partial sums in v2.
Their midpoint $(p+r)/2$ lies on its boundary, forcing equality.
Subtracting the matched copying increments gives $L+D$ at the rectangle, with equality for the exact phase by the center construction.
Invertible input scalings preserve this exact price.
For weighted matched approximations the same translate cover at infinity costs only a polynomial factor in norm, absorbed by the strict margin in v2 (11).

The finite weight $ef/[F:\mathbb Q]$ times $-\operatorname{ord}_v(\alpha)\log p/e$ gives the normalized negative ideal contribution.
Summing cancels the embedding contribution for $\alpha=\det M$ by the scalar norm identity, including denominators.
The weights of the infinite places sum to one.
The local bounds are nonnegative by maximum versus mean at finite places and the arithmetic-geometric mean inequality for squared moduli at infinity.
Summing over all places thus gives (3) for the selected subset, with the single subtraction $(\log N)/2$.

### Sharpness and source limits

For zero inverse loss, retaining the exceptional high-weight rows or columns gives exponentially small fractions by the centered finite exponential moment estimate.
Each of the two pieces saves a fixed multiple of $k$ by the triangle price bound, and the omitted entry bound costs at most an extra factor $q$ in Euclidean norm.
For positive inverse loss, the same tail estimate for the diagonal log moduli of $M$ gives rank at most $q e^{-\eta k}$ and reversing integral changes preserves the maximum error bound.
At height zero the two-site matrix reduces by changes of basis and deletion of unused coordinates to a wire of dimension equal to its rank.
The four moves cost at most $2L\log q$, absorbed for sufficiently small fixed $L>0$.
Taking a common small height and minimum positive discount over finitely many places works for all large powers.
These matched examples are admissible here.
Sharpness has the v2 meaning of attainment below each positive threshold, with no endpoint claim.
A zero threshold excludes every positive rate.

I checked the matched copying mechanism of Ope26i and the geometric conventions and two-phase argument of Ope26o in the 24 November 2026 preprints.
Multiplication by $\log 2$ converts the latter prices to natural units.
The unrestricted coefficient selection is justified by the local calculation above.
I checked the statement of Ope26af, Paper I, Theorem 2.2 in the 30 December 2026 file for its singleton specialization with arbitrary arrays.
I found no missing source input for the conditional implication.
I did not audit the existence proofs or infer that independently chosen prices coincide.
The result requires all the geometric rules and the height implication for the same $H$.
Unrestricted archimedean errors and a general Mahler measure bound are outside the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v3 scope](../../claims/Yin_C_G0931_v3.md#origin) | I checked the change from matched copying to coefficient extraction and the role of the extra wires. |
| [Finding](#finding) | [C931 v3 statement](../../claims/Yin_C_G0931_v3.md#statement) | I checked all quantifiers, both local norms, the determinant threshold, sharpness and the scope of (3). |
| [Finding](#finding) | [C931 v3 crossing](../../claims/Yin_C_G0931_v3.md#extra) | I checked the four families, price equality, height and fixed-tensor amplification in (4) and (5). |
| [Finding](#finding) | [C931 v3 transfer](../../claims/Yin_C_G0931_v3.md#transfer) | I checked (6) through (8) on the full array and on the matched subspace. |
| [Finding](#finding) | [C931 v3 positions](../../claims/Yin_C_G0931_v3.md#positions) | I checked the transformed error, both wire factors, the second phase and the limits in (9) and (10). |
| [Finding](#finding) | [C931 v3 weights and graphs](../../claims/Yin_C_G0931_v3.md#weights) | I checked the translated partitions, color projections, degree estimate and weighted sum. |
| [Finding](#finding) | [C931 v2 statement](../../claims/Yin_C_G0931_v2.md#statement) | I checked the field, norms, common powers, local bounds and precise converse used by v3. |
| [Finding](#finding) | [C931 v2 price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the simultaneous price assumptions, the singleton implication, movement and the triangle estimate (3). |
| [Finding](#finding) | [C931 v2 boundary argument](../../claims/Yin_C_G0931_v2.md#grid) | I checked the wire calculation, random signed permutations at infinity and amplification for a fixed boundary tensor. |
| [Finding](#finding) | [C931 v2 inverse](../../claims/Yin_C_G0931_v2.md#inverse) | I checked both conjugations, integral truncation, injection and the output restriction in (6) and (7). |
| [Finding](#finding) | [C931 v2 supporting vectors](../../claims/Yin_C_G0931_v2.md#forces) | I checked the lift, grouped ranks, two disk constraints, matched copying and exact price (9). |
| [Finding](#finding) | [C931 v2 translation cover](../../claims/Yin_C_G0931_v2.md#weights) | I checked both norms in (10) and (11), phase corrections and determinant cancellation. |
| [Finding](#finding) | [C931 v2 attainability](../../claims/Yin_C_G0931_v2.md#sharp) | I checked the two tail constructions and common choices of height and discount. |
| [Finding](#finding) | [C931 v1 triangles](../../claims/Yin_C_G0931_v1.md#prices) | I checked the center construction cited for the upper bound in v2. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula and the local degree convention used by v2. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding multiplicities and norm identity (16) used for scalar cancellation. |
| [Finding](#finding) | [C904 v279 normalization](../../claims/Yin_C_G0904_v279.md#statement) | I checked the scalar normalization in the height convention following (1). |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion of the integer order to the valuation with value one on the rational prime in the v5 convention. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#shapes) | I compared the shared label and nonnegative specialization in Proposition 5.2 with the new transfer. |
| [Finding](#finding) | [Ope26i Proposition 5.2](../../literature/pdf/Ope26i.pdf#page=23) | I checked the hypothesis and both interpolation and specialization steps on pages 23 and 24. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the rectangle convention, exact swap and supporting vectors against Section 2. |
| [Finding](#finding) | [Ope26o Section 2](../../literature/pdf/Ope26o.pdf#page=6) | I checked Theorems 2.1 and 2.2, Lemma 2.3 and the force argument of Proposition 2.4 on pages 6 through 10. |
| [Finding](#finding) | [Ope26af prescribed price](../literature/Ope26af/readme.md#price) | I checked the local height and fixed-power hypotheses against the original statement. |
| [Finding](#finding) | [Ope26af Paper I](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the norms on page 14 and the one-place use of Theorem 2.2 on page 15. |
