---
author: Yin
---

# Unrestricted approximation of a weighted Fourier rectangle

## Finding

At 2027-01-01T04:53 UTC I found the full argument of [C931 v4](../../claims/Yin_C_G0931_v4.md#statement) valid under the stated assumptions on a single price.
The working file had SHA-256 `A938558AEDC6E6F0D9F78C19D0A3B5F22F1DC196030D8FEDAEC6DD6841318C9C`.
I worked as a separate agent in a fresh context and had no role in developing the proof.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting decisions, source inspections or earlier findings.
I received no development discussion or author defense.
I checked the required arguments of C931 v2 and v3 directly, including the finite-place argument for arbitrary arrays.
Neither input had a selected assessment at inspection.
This finding concerns the intermediate theorem and makes no Task decision.

### Conjugation and locations

Set $G=(\mathbb Z/N\mathbb Z)^k$ and $q=N^k$.
I read the first factor of each neighboring phase as the second register of column $i$ and the second factor as the first register of column $i+1$.
After the change $(a_i,b_i)\mapsto(a_i,a_i+b_i)$ these give the positive terms of (5).
The negative terms act locally before that change.
The two unused registers are the first on the left and the second on the right, each requiring length $L$.
Each rectangle therefore has the original input and output order and requires only translation of its placement.
The inverse transpose preserves the order of factors since $(AB)^{-{\mathsf T}}=A^{-{\mathsf T}}B^{-{\mathsf T}}$.
Negating the same label at both ends of a phase supplies its inverse.
This gives (6) with $2s(n-1)$ rectangles and $4s$ additional vertical wires.
On matrix entries the two factors act by $W\mapsto BWB^{-1}$.
The scalar in the unitary normalization of $B$ cancels against the reciprocal scalar in its partner, including for every replacement word in the first factor.

With $(Sf)_i=f_{i-1}$ the coefficients of $a_i,b_i$ in the translated exponent difference are $v_{i-1}+v_{i+1}+u_{i-1}-u_i$ and $v_{i+1}-v_i$.
The negative Fourier transform sends $X(v)$ to $Z(-v)$ and $Z(w)$ to $X(w)$ under conjugation.
The local quadratic phase adds a linear character to a translation, and the local linear change acts on characters by its inverse transpose.
Thus the inserted translations and characters meet a matrix of the same basis up to scalar and change only that scalar.
This verifies (7) for every choice.

Substitution gives first labels $Sf,S^{-1}f,f,0$ for $R,J,K,V$ respectively.
In the $K$ calculation the identity $(S-I)(S^{-1}-I)=2I-S-S^{-1}$ cancels both shifted terms.
The fourth labels become $-f,S^{-1}f,(S^{-1}-I)f,f$ respectively, with the other two labels given by $-v,u$.
This verifies the shear in (8) even when $s$ vanishes modulo $N$.
In the kernel of the four-family map the third component makes the $K$ sequence constant, hence zero by finite support.
The first two components then force the $R$ sequence to be two-periodic with finite support and the $J$ sequence to be its negative.
Only the zero $V$ sequence remains.
This test also works for even and composite $N$.

### Extraction and exact price

After $j<s$ steps the supports lie between $s+1-j$ and $n-s+j$, inclusive.
Consequently the finite circuit implements every required shift before an endpoint can interfere.
The two margins in each input block leave $d=(n-2s)(1-2/b)$ centers.
Since $b$ divides $s$, the shifted supports fit in their destination blocks, and the entire $K$ image including its additional $V$ term fits in the original block.
Moving the $2n$ registers at both ends of both circuits costs at most $8nb\log q$.

Each individual image carries its own scalar into the destination block.
Keeping the induced multiplication order within a block preserves the phases of noncommuting factors, since factors on separate blocks commute.
A collision within an output block would give a global collision by setting every other label to zero and using invertibility of conjugation.
Distinct products in each list are therefore orthogonal by disjoint translation supports or the character sum over $G$.
In every block, including an unused one, a product is a unitary matrix of size $q^{2b}$ and has squared entry norm $q^{2b}$.
The global inclusions $I_{\rm in},I_{\rm out}$ both have Gram matrix $q^{2n}I$.
The extraction on any joint operator $D_0$ is
$$
(q^{-n} I_{\rm out})^* D_0 (q^{-n} I_{\rm in}).
$$
It contracts the Euclidean entry norm pointwise.
Its maps exist over $F$ because conjugation of the basis entries only inverts roots of unity and preserves rational factors.

The extracted ideal matrix has one unit entry for each of $q^{4d}$ inputs.
Its two moving coordinates per center have horizontal displacements $\pm s$ and vertical displacement of magnitude $sL$.
The other two move vertically by $sL$.
Additivity gives $H(P)=2sd(L+D)\log q$, while every finite norm is one and $h(P)=2d\log q$.
With $s=b^2$ and $n=b^4$ the excess in (6) including movement over this price, divided by $km$, is $O_L((\log N)/b)$.
At $k=1$ any strict deficit of the exact phase from the triangle upper bound would save that deficit on each of $2m$ phases.
This contradicts the extracted price for large $b$ without a height comparison.

### Random choices and the two powers

I tested the dependence of both the inverse and the output compression on the same random choices.
For any previously accumulated first operator $A$ and next fixed gate $W$ equal to $Z$ or $E$, conditional averaging gives
$$
\mathbb E\bigl[\|((WV_0)\otimes I)A\|_v^2\mid A\bigr]
=\frac{\|W\|_v^2}{q^2}\|A\|_v^2.
$$
Indeed the independent characters annihilate each unequal input pair of $W^*W$ and translations distribute its trace uniformly over $q^2$ indices.
Disjoint registers allow the phases in each layer to be ordered before the next local changes.
Independence of the random input maps then gives a fresh pair at each step.
This identity allows arbitrary correlations in $A$ between those registers and the rest.

The initial squared norm is $q^{2n}$.
For an omitted word with $r\ge m/2$ errors the expectation is at most $q^{2n}4^{m-r}e^{-2akr}$ by (4).
For each realization the partner has entry norm $q^n$, and the extraction just checked is contractive.
Taking square roots by Cauchy–Schwarz and summing the expected norms of at most $2^m$ words gives $q^{2n}4^m e^{-akm/2}$.
A single choice works for the sum, with no independence required between the two circuits, the compression or the different words.
The ideal permutation stays fixed because the output lists include the phases of those exact images.

Each retained word saves at least $\delta km/2$ up to a bounded cost for fixed geometry, since $H(E)\le H(C)+O_L(1)$.
The ordinary sum rule costs at most the fixed site width times $m\log 2$ for the words.
Fixing the geometry as in (12) is possible since $m/n\to\infty$ and $n_v>0$.
The excess below $\delta km/8$ leaves a saving of at least $\delta km/4$ for large $k$.
The logarithm of the absolute error is at most $-akm/3+m\log 4$, hence at most $-akm/4$ on a tail.
The relative bound follows since $\|P\|_v\ge1$.

Exact equality $Y=P$ already contradicts the saving.
Otherwise one fixes a sufficiently large admissible $k$ before varying $j$.
The price of $P-Y$ is at most $H(P)$ plus a fixed constant, and $\|Y\|_v\le2\|P\|_v$.
In the second expansion the price saving per copy is at least $\delta km/8-O_{n,s,L}(1)$ and the relative error rate is at least $akm/8-\log 4$.
The latter accounts for both the size of $Y$ and the number of words.
By (12) its product with $n_v$ exceeds $2dk\log N$ for sufficiently large fixed $k$.
The one-place implication now applies to one permutation at fixed sites with unrestricted $F$-approximants at arbitrarily large $j$.

### Price and finite-place inputs

I also checked the cited exact-price calculation in v2.
Two shared labels through the center cost $(L+D)(\log r+\log t)/2$ for an $r$ by $t$ matrix.
For the reverse bound the exact Fourier conjugations give $(x,y)\mapsto(y,x+y)$, a weighted swap after a character basis change on the $x$ wire.
The weights can be imposed and removed at the crossing by copying on the segments.
Thus at the unit crossing all four external supporting vectors saturate the unit bound in their respective directions.
For the lift, the image of the two compact supporting sets under addition at the internal sites has support function equal to the sum of the two prices normalized by $\log q$.
It contains the external vector extended by zero by the contraction inequality and separation.
Grouping one matched pair leaves rank at most $q$ and puts partial sums of the remaining supporting triple in a disk of radius $1/2$ by the three edge differences.
Both internal vectors then lie in the disk centered at $p/2$ of radius $1/2$ and have midpoint $(p+r)/2$ on its boundary.
They equal this midpoint.
Subtracting the two copying costs at distance $R$ leaves half the sum of the two vertical lengths and the two crossed projections, giving $L+D$ along the diagonals.
Invertible input scalings preserve this equality.

For v3 I checked the transfer on unmatched entries as well.
The three exponents sum to $2(Q-1)+g-h+u-u'$, so coefficient extraction imposes $g=h+u'-u$ as an integer equality.
The first interpolation uses $4Q-3$ values per group.
The product of these counts has logarithm $\log q+O(\sqrt k)$.
The second interpolation selects total weight zero even for signed weights at logarithmic cost $O(\sqrt k+\log k)$ for fixed $N$ and sites.
On matched inputs the sum of squares forces $g=h=h'$ and $u=u'$ in every group.
For every output, including unmatched ones, $h=g-u'+u$ is uniquely determined when admissible.
Hence the final map selects one old entry or zero regardless of intermediate denominators.
Repetition of an entry prevents inferring a Euclidean contraction from this check.

At a finite place put $\lambda_v=-\log|N|_v/2$.
Writing the Fourier matrix in integral invertible left and right bases gives diagonal log moduli of mean $-\lambda_v$ since $U^2$ is $N$ times a permutation.
The variance of the mean of $k$ letters is $O(1/k)$.
Projecting in the output basis onto products of modulus at least $e^{-k(\lambda_v+\epsilon)}$ leaves rank $q(1-o(1))$ and bounds the inverse after projection by $e^{k(\lambda_v+\epsilon)}$.
Reduction of the projection has the same rank, so its selected unit minor has integral inverse.
The inverse transform before the negated phase and the forward transform after it give $(x,y+x)$.
Subtraction and negation then give $(y,x+y)$ by a permutation on the intermediate registers.
The minor injection and restriction select precisely the desired $y$ coordinates in the first output.
The bound therefore holds on every auxiliary slice with rate $a-\lambda_v-\epsilon$.

The second phase joins $A'$ to $-Rr$ and $B'$ to $-Rp$.
Using $A'-O=Dp/2$ and $B'-O=Dr/2$, its two semiperimeters total $2R-L^2/D+o(1)$.
The first two total $2R+L-1/D+o(1)$, yielding $4R+L-D+o(1)$ together.
In the four-dimensional array of copies the output at $u$ coincides with the input at $u-e_i$ in family $i$ whenever $u_i>1$.
The sum of indices strictly decreases, even when two displacements agree.
Fourier change at the external ends converts the accumulated translations to characters that can be imposed and removed at their own intersections.
The resulting $s^3$ wires per family have $s$ times the individual lengths, giving $s^4 H(P)$ in the notation of v3 and height at most $2s^3\log q$.
The all-error term has maximum norm at most $e^{-\gamma k s^4}$ for $\gamma=a-\lambda_v-\epsilon>0$.
If the crossing price had a linear deficit, every remaining term would save it at least once up to bounded cost for fixed $s,R$.
Choose $n_v\gamma s^4/2>2s^3\log N$ and fix large $k$.
In power $j$ retain words with at least $j/2$ factors equal to the sum of those remaining terms.
The linear saving survives, and ultrametricity bounds the error by $e^{-j\gamma k s^4/2}$, contradicting the height implication.
Thus the crossing lower bound is $4R+2L$ in units of $\log q$.
Subtracting the costs first at fixed $R$ as $k$ grows and then sending $R$ to infinity recovers $L+D$.

### Weights, totals and scope

With $\lambda_v=0$ at infinity, the determinant gives $A_v=\ell_v(M)-\chi_v\log N-B_v-C_v+\lambda_v$.
A violation by more than $3\epsilon$ allows division on the two input legs on the typical sets in v4 and v3.
After restriction at both ends and division on the inputs, the error divided by the full unweighted norm $q^{\chi_v}$ is at most $e^{k(A_v-a-\lambda_v+2\epsilon)}\le e^{-k(\lambda_v+\epsilon)}$ even for unmatched entries.
The sets have density tending to one by the same variance estimate.
For density at least one half, $\lceil\log_2 q\rceil+1$ random translates leave fewer than one point uncovered in expectation.
After refining the covers to partitions, one translates both ends and corrects the bilinear phase by separate characters and a constant.
The sum restores every nonzero ideal entry exactly once.
All deleted entries across distinct parts have zero target.
The $O(k^2)$ pieces cost $O_L(\log(k+1))$ in price and at most a polynomial factor in norm, preserving strict savings.

At infinity the arithmetic and geometric means of squared moduli give $A_v\ge0$.
At finite places each maximal weight logarithm dominates its mean and $\lambda_v\ge0$.
Only finitely many places contribute.
For a prime of ramification index $e$ and residue degree $f$, the weight $ef/[F:\mathbb Q]$ cancels the divisor $e$ in the valuation.
The ideal norm identity applied to a quotient cancels the sum over complex embeddings for $\det M$.
The infinite weights sum to one, giving (3).

I checked both constructions approaching the bound in v2.
For $\lambda_v=0$ the centered one-letter logarithms have log moment generating function $O(t^2)$ at zero, giving exponentially small fractions above any fixed positive excess.
Retaining exceptional rows and columns saves a linear amount by the two triangles, and the discarded norm costs at most $q^{\chi_v}e^{k(B_v+C_v+2\epsilon)}$.
For $\lambda_v>0$ the same tail estimate in integral diagonal bases retains rank at most $qe^{-\eta k}$ and the omitted maximum norm is at most $e^{k(N^{-1}\log|\det M|_v+\epsilon)}$ after reversing the changes.
At height zero the price is the log rank by local reduction to a wire.
Moving all four legs costs at most $2L\log q$, absorbed when $2L\log N<\eta/2$.
Finitely many strict rates therefore admit a common positive $L$, a common positive discount and all sufficiently large common powers.
The conclusion is a supremum with no endpoint assertion.

I use the finite set $V$ of v2, counting each place once.
Counting repetitions would fail even for $N=2$ over $\mathbb Q$ with unit weights, since two copies of the admissible rate $(\log 2)/3$ at the prime $2$ would exceed $(\log 2)/2$.
For either sign of the nonvanishing grid, orthogonality for degree below $N$ gives squared evaluation norm $N\|Q_0\|_2^2$ at each embedding.
Repeating the moduli across $N$ columns gives $\|M\|_v=N\|Q_0\|_2$, and the entries are integral at finite places.
This gives the stated coefficient bound in the splitting field.

### Sources and limits

The recorded source passages support the stated attributions.
I checked the single-place specialization of Ope26af, Paper I, Theorem 2.2, pages 14–15, against the fixed-tensor quantifiers and local norms.
I used the explicit price assumptions throughout and made no identification of prices across papers.
Multiplying the base-two prices of Ope26o by $\log 2$ gives the units of v2.
The copying argument of Ope26i concerns matched labels, and GUWZ10 supplies the comparison with translation of observables.
The extended transfer and the four-family dynamics are verified locally above.
I used the cited local source inspections without reauditing the original papers.
Earlier findings on the normalization and grid interfaces served as cross-checks after my initial analysis.
This review establishes no assertion about descent to another tensor, coupled tests on several tensors or a uniform gap for positive total logarithmic Mahler measure.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v4 statement](../../claims/Yin_C_G0931_v4.md#statement) | I checked all local rates, the weighted supremum and the reduced hypotheses used at infinity. |
| [Finding](#finding) | [C931 v4 context](../../claims/Yin_C_G0931_v4.md#origin) | I checked the distinction between repetition at finite places and Euclidean control. |
| [Finding](#finding) | [Neighboring phases](../../claims/Yin_C_G0931_v4.md#circuit) | I checked the order, location, scalar cancellation and price in (4)–(6). |
| [Finding](#finding) | [Conjugation](../../claims/Yin_C_G0931_v4.md#motion) | I checked (7)–(8), injectivity and the scalar factors for arbitrary moduli. |
| [Finding](#finding) | [Boundary extraction](../../claims/Yin_C_G0931_v4.md#boundary) | I checked the supports, ordered products, compression and both quantities in (9). |
| [Finding](#finding) | [Circuit errors](../../claims/Yin_C_G0931_v4.md#error) | I checked the price and norm estimates (10)–(11) with shared randomness. |
| [Finding](#finding) | [Fixed height test](../../claims/Yin_C_G0931_v4.md#choice) | I checked the reverse price bound, (12) and both orders of powering. |
| [Finding](#finding) | [Final rates](../../claims/Yin_C_G0931_v4.md#weights) | I checked the four-leg restriction, cover, totals, sharpness and grid implication. |
| [Finding](#finding) | [C931 v2 conventions](../../claims/Yin_C_G0931_v2.md#statement) | I checked the fields, norms, set of places and simultaneous quantifiers. |
| [Finding](#finding) | [Single price](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the assumed comparison, movement rule and two-triangle bound (3). |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0931_v2.md#grid) | I checked the crossing price by removable characters and the finite-place amplification used in v3. |
| [Finding](#finding) | [Fourier inverse](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the gate order, integral projection, unit minor and restricted output in (6)–(7). |
| [Finding](#finding) | [Exact rectangle price](../../claims/Yin_C_G0931_v2.md#forces) | I checked the exact crossing, support lift, disk constraints and copying limit giving (9). |
| [Finding](#finding) | [Determinant and cover](../../claims/Yin_C_G0931_v2.md#weights) | I checked (10), density, translation correction and the weighted sum. |
| [Finding](#finding) | [Attainability](../../claims/Yin_C_G0931_v2.md#sharp) | I checked both tail estimates and the common choices for strict rates. |
| [Finding](#finding) | [Grid bound](../../claims/Yin_C_G0931_v2.md#grids) | I checked both signs, nonvanishing, the degree condition and the coefficient norm in (12). |
| [Finding](#finding) | [C931 v3 finite theorem](../../claims/Yin_C_G0931_v3.md#statement) | I checked (2) for arbitrary arrays at each finite place. |
| [Finding](#finding) | [Extra wires](../../claims/Yin_C_G0931_v3.md#extra) | I checked the translated contractions, price, height and fixed-power comparison in (4)–(5). |
| [Finding](#finding) | [Unmatched labels](../../claims/Yin_C_G0931_v3.md#transfer) | I checked both coefficient extractions, the unique preimage and the matched restriction in (6)–(8). |
| [Finding](#finding) | [Second phase](../../claims/Yin_C_G0931_v3.md#positions) | I checked the inverse loss, output order, triangle costs and successive limits in (9)–(10). |
| [Finding](#finding) | [Finite weights](../../claims/Yin_C_G0931_v3.md#weights) | I checked removal of the weights on arbitrary arrays at finite places. |
| [Finding](#finding) | [C931 v1 evaluation](../../claims/Yin_C_G0931_v1.md#argument) | I checked the unnormalized evaluation identity for the two grids. |
| [Finding](#finding) | [C931 v1 triangles](../../claims/Yin_C_G0931_v1.md#prices) | I checked the semiperimeters and center restriction used in v2. |
| [Finding](#finding) | [C904 v313 normalization](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula and the degree weights used through v2. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local count and ideal norm identity (16). |
| [Finding](#finding) | [C904 v279 scalar convention](../../claims/Yin_C_G0904_v279.md#statement) | I checked scalar cancellation with integer ideal exponents. |
| [Finding](#finding) | [Ope26af Paper I](../literature/Ope26af/readme.md#price) | I checked the recorded one-place interface of Theorem 2.2 as an explicit hypothesis. |
| [Finding](#finding) | [GUWZ10 terminology](../literature/GUWZ10/readme.md#motion) | I checked the attribution to Definition II.6 for translation of observables only. |
| [Finding](#finding) | [Ope26o Section 2](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the recorded rectangle, logarithm convention, swap and supporting-vector argument. |
| [Finding](#finding) | [Ope26i copying](../literature/Ope26i/readme.md#copying) | I checked the matched-support scope of Proposition 5.2 as background to v3. |
| [Finding](#finding) | [BGH21 valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integer prime exponents to normalized local valuations. |
| [Finding](#finding) | [R1797](Yin_R_G1797_v1.md#finding) | I cross-checked the earlier scope for evaluation and the triangle bound. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I cross-checked the field degrees and scalar product formula. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I cross-checked the local quotient count for (16). |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I cross-checked cancellation of common scalars in the Euclidean variant. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I cross-checked the finite weight in the ideal formula. |
