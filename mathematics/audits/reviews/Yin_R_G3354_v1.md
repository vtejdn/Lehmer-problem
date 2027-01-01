---
author: Yin
---

# Rational factors of a leading coefficient at one algebraic unit

## Finding

I found no mathematical gap in (4), in either bound in (2), or in (3) of [C1028 v22](../../claims/Yin_C_G1028_v22.md#statement) at the source scope below.
The argument allows any nonzero rational scalar, including a negative scalar or one with comparable numerator and denominator, at a single chosen point.
It imposes no degree bound on the coefficient field or the algebraic multiplier.
This intermediate review makes no Task decision and establishes no existence result for quotients of small joint height.

I completed this review for Sheng Yin at 2027-01-01T15:42 UTC as a delegated Codex reviewer in a fresh isolated context with no role in developing the proof.
I checked the entire 28,661-byte working candidate at SHA-256 `5DF3F29EA39B3A6FF47071EBE3D58CD4E73ABC07CE6F9D4DD6F5502B53A79D97`.
I received the fixed input, the scope of the question and the checks requested by the responsible agent.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the fixed input decisions, relevant prior bindings and source evidence.
I used no development dialogue or author defense.

### Heights and selection of the rows

With probability arclength, removing monomials at zero and applying centered Jensen gives the stated root sum with multiplicities, integrable circle zeros and the term $\log|c|$ for the leading coefficient.
The integer valuation convention puts the local degree into the finite logarithm, since $e f\log(p)/e=\log\mathrm N\mathfrak p$.
Summing relative local degrees and counting extensions of embeddings gives invariance under field extension.
At each embedding the mean log modulus of either polynomial is at least the log modulus of its leading coefficient.
Using that coefficient at the finite places gives $H\ge0$ by the product formula.
For the unit $\alpha$ the positive and negative parts of the log radius each have mean $h_0=\mu/d$.
The coefficient bound $2^{10}e$ for monic polynomials of degree at most ten and measure below one makes the positive cutoff possible and implies $d>10$ here.

Failure of (4) at fixed $\epsilon$ forces $\log(2+D)=o(\log Y)$ and $\exp(C_0 k\log(2+k))=o(\log Y)$, which imply (5).
Inversion of the ratio preserves $Y$.
If every minimal zero list were confined to one row, both original evaluations would vanish.
A mixed minimal list therefore exists and any zero subsum in one of its rows would be a proper zero sublist.
Deleting coefficients cannot increase any local maximum, and the common normalization costs zero globally.
This gives nonnegative local costs and keeps each row nonzero after every simultaneous transport of coefficients and point.

After shifting by the common minimum, the height of the evaluated pair is $h(c)=Y$ and is at most $J+Wh_0$.
Across a gap from $a'$ to $a'+b$ the nonzero prefix can be estimated from either side.
At infinity its log modulus is bounded by $J_\sigma+\log^+|c|+a't_\sigma+b\min(0,t_\sigma)$.
At finite places the extra cost is at most $\log^+|c|_{\mathfrak p}$.
The scalar costs together give $Y$ even for $|c|\le1$.
Averaging and applying the product formula gives $bh_0\le J+Y$ and proves (6) on summing the gaps.

### Separation and the uniform row estimate

Write $a_*=2^{90}$.
For $k\ge2$ we have $\log(10000(a_*+10))<58\log 4$, so $\log B_0\le60\log(2+k)$.
Since $2n+2\le3k$, (5) gives
$$
 \log S_{2n+2}\le(\log Y)^{1/4+360/10000}\le(\log Y)^{1/3}.
$$
Every difference of two support positions comes from a vector of norm at most $2R$ in the maximum norm.
If every even interval were occupied, consecutive positive images in the selected order would have ratio greater than $S_i^{B_0^2-B_0}$ for consecutive even indices.
A minimal dependence among the $n+1$ vectors has nonzero integer coefficients bounded by $(2nR)^n$ by expanding minors of independent rows of the coordinate matrix.
Within that dependence the largest image exceeds the sum of all possible smaller contributions since $\log((n+1)(2nR)^n)=O(k^2)=o(\log S_0)$.
Thus (7) holds on all of $\mathcal E$ and persists under reflection and taking subsets.
In particular $q=S^{o(1)}$, $S^{B_0}=Y^{o(1)}$, $J=o(H_*)$ and $H_*=o(Y/S^{12})$.

For (9) every deletion removes a zero value at the specified point and leaves a nonempty list since the full value is nonzero.
The cost with the adjoined one can only decrease.
The extreme $e_0$ is chosen after deletion.
At the upper extreme use $\theta=1/\gamma'$ and at the lower use $\theta=\gamma'$.
The shifted exponents in $[0,W]$ are still images of differences of box vectors.
The cube argument gives coordinate errors below $1/M$ and hence errors at most $2nR/M\le\eta$ for all $Te_j/W$.
The bound $\log M\le\log(4nR)+40(a_*+2)\log S$ gives $T\le S^{45(a_*+2)(k+1)}$.
Consequently $T^2/\eta=Y^{o(1)}$, while $W\ge Y/2$ eventually by (6).
Rounding $W/T$ thus costs at most $T/2\le\eta W/T$, proving the residual bound and $TN_1\le2W$.

For $b_j=0$ the residual is exactly $e_j$, so $U(0)$ is a nonempty shifted subsum and is nonzero.
The other required value $U(\theta^{N_1})$ equals the entire shifted evaluation.
The archimedean coefficient sum costs at most the local row budget plus $2\eta W|\log|\tau\theta||/T$, whose added mean is $4\eta Wh_0/T$.
The finite norms incur no power cost.
The nonnegative bounds control $h(U(0))$ by $H_1$.
Jensen and finite Gauss multiplicativity cancel the leading coefficient globally and bound the sum of the root heights with multiplicity by the same $H_1$.
For constant $U$ the root sum is empty.

The fractional ideal calculation in C944 v5 bounds the relative log discriminant per absolute degree by $\log b$ plus twice the projective basis height.
Indeed the local inclusion contributes an integral determinant squared, and the ideal norm enters with sign $-2$ on passing to the finite height sum.
The embedding determinant squared costs $b\log b$ per base embedding in addition to the doubled row maxima.
The power basis contributes $(b-1)h(\xi)$ even with denominators.
Two successive adjunctions of conjugates therefore cost at most $2\log d+4\mu$.
For each auxiliary root the next relative degree is at most $T$, giving absolute degree at most $d^2T$ and additional cost at most $\log T+2T h(\xi)$.

In the individual root field $z=\theta^{N_1}/\xi$ avoids zero and one and has the finite support of $\xi$.
The product formula bounds $\rho(z)$ by $2h(\xi)$ and gives $h(z)\le N_1h_0+h(\xi)$.
One may average the factorization over a common splitting field because every embedding of each individual field has the same number of extensions.
Applying (8) in those individual fields with $r=\lceil S^{24}\rceil$ gives the bound
$$
 O\left(H_1+(Wh_0+H_1)S^{-24}+S^{72}H_1+
 S^{24a_*}\big(T(2+D+\log T)^{a_*}+T H_1\big)\right).
$$
Here the sum of the root-dependent discriminant errors is at most $2T H_1$, and the ceiling costs only absolute factors.
The pure field term is $Y^{o(1)}$ by (5) and the bound on $T$.
Since $Wh_0\le2qY$, $Wh_0/S^{24}$ is $o(Y/S^{12})$.
The term $S^{24a_*}T H_1$ dominates both $H_1$ and $S^{72}H_1$ and is at most
$$
 20Y S^{24a_*+45(a_*+2)(k+1)-B_0}+8qY S^{-16a_*-80}.
$$
The first exponent is below $-13$ for every $k\ge2$ by the definition of $B_0$.
Thus (9) holds uniformly for coincident or distinct roots and every allowable remaining list.

### The case with many conjugates near the circle

The retained part in (10) contains the extreme and is nonzero by the subsum condition.
The retained exponents lie in $[-H_*/h_0,0]$, so the negative part of the log radius, of mean $h_0$, adds at most $H_*$ to the height.
At positive log radius all omitted terms gain at least $(Y/S)t_\sigma/h_0$ in the exponent by (7).
For $|u|h_0\le H_*$ this gives $h(Z)\le 2J+3H_*\le5H_*<Y$.
No image of $Z$ equals the rational $c$.
In the identity for $c-Z$ the two numerator terms together cost at most $2\exp(J_\sigma-(Y/S-|u|h_0)t_\sigma/h_0)$ when $t_\sigma>0$.
Division by the retained denominator gives exactly the loss $\log^-|\sigma T_A|$ allowed in (11).

If $|\mathcal C|\ge d/10$, the original minimal rows already have no zero subsum, so (9) applies with their original upper extremes.
In (12) the absolute contribution of the power on $\mathcal C$ is at most $Wh_0/S^4$.
Each shifted positive part there costs at most $J_\sigma+Wh_0/S^4$, and restricting the mean of a nonnegative loss to $\mathcal C$ raises its upper bound by at most ten.
Thus $|\log|c||\ll qY/S^4$.
On $t_\sigma>0$ the two positive parts together cost at most $2J_\sigma$.
Taking absolute values after isolating $u t_\sigma$ and dividing the sum by $d$ gives $|u|h_0<Y/S$ and hence $|u|h_0\le H_*$.
Summation of (11) gives the lower bound $Y/S-H_*-J-\log 2-h(T_A)$ for the mean in (13).

For an ordered pair, the row $B^\tau-(\sigma Z)A^\tau$ lies over the pair field and evaluates to $(c-\sigma Z)\tau(A(\alpha))\ne0$.
Combining like powers leaves at most $q$ positions and costs at most $J+h(Z)+\log 2$ with the entry one retained.
Every embedding of the pair field extends to the normal closure and is determined by the ordered images of its two generators.
Thus (9) gives a uniform upper bound on each orbit after making one deletion choice there and transporting the entire row.
Only the evaluated difference needs to survive these deletions.
The original $A$ still supplies the factor $\tau(A(\alpha))$ in that value.
For $\tau\in\mathcal C$ every possible surviving extreme lies within $W$ of every original position, so the positive log cost of the shifted factor is at most $J_\tau+Wh_0/S^4$.
The inequality $\log^-|xy|\ge\log^-|x|-\log^+|y|$ now permits averaging over all ordered pairs.
The first coordinate and the event $\tau\in\mathcal C$ are independent in this full average.
The resulting lower bound $(1-o(1))Y/(10S)-J-Wh_0/S^4$ contradicts (9).

### The other embedding case and rationality

If $|\mathcal C|<d/10$, one sign occurs more than $9d/20$ times outside $\mathcal C$.
Invert the unit and reflect all exponents if necessary to put those embeddings above $h_0/S^4$.
At most $d/16$ exceed $16h_0$ by the positive mean.
With $\lambda=Y/(100S^5)$ we have $\lambda\to\infty$ and $H_*/\lambda=100S^{5-B_0}\to0$.
For any pair satisfying the hypotheses of (14), Markov's inequality for the local cost and the negative parts of the two retained logarithms excludes at most a fraction $(20+2\cdot21)H_*/\lambda$.
This leaves at least $d/4$ good embeddings.
The tails are bounded by $e^{\lambda-100\lambda}$ and the relative errors by $e^{-98\lambda}$.
The quotient $(1+\sigma(U_{A_1}/T_{A_1}))/(1+\sigma(U_{B_1}/T_{B_1}))$ differs from one by at most $2e^{-98\lambda}/(1-e^{-98\lambda})\le e^{-90\lambda}$, independently of $|c_1|$.

Suppose $|u_1|h_0>H_*$, so (7) gives $|u_1|h_0>Y/S$.
The map to images of $Z_1$ is equivariant because $Z_1\in K_0$.
Its fibers all have size $b$, and each fiber product is a unit with degree at most $d/b$ and height at most $bh_0$.
Its total measure is at most $\mu$.
For $b\ge d/10$ the degree cutoff forces height zero.
Equality of images bounds $h((\gamma/\gamma')^{u_1})$ in one fiber by $4\cdot21H_*$.
Multiplication over the fiber gives $b|u_1|h_0\le84bH_*$ since multiplication by the height-zero factor preserves height.
This contradicts $Y/S>84H_*$ eventually.

For $b<d/10$ at least $(d/4)(d/4-d/10)=3d^2/80$ ordered good pairs have distinct images.
Some distinct-image orbit therefore has good fraction at least $1/40$.
On those pairs (14) bounds the distance of the ratio from one by $2e^{-90\lambda}/(1-e^{-90\lambda})$.
Consequently $\mathbb E_L\log^-|1-\iota z|\gg\lambda$ on that orbit.
The two unit powers contribute only to the height, giving $h(z)\le2Wh_0+84H_*$.
The four retained factors give $\rho_L(z)\le2\cdot84H_*$.
The pair field bound and (8) give an upper estimate which, divided by $\lambda$, is
$$
 O\left(q S^{-19}+S^{77-B_0}
           +Y^{-1}S^{24a_*+5}(2+D)^{a_*}\right)=o(1).
$$
This proves (15) for either pair of rows using the original scales.

For the original rows, distinct images on good pairs differ by at most $2e^{-90\lambda}$ since $|c|\le1$.
On each distinct-image orbit the mean negative log modulus of the difference is at most its height, which is at most $10H_*+\log 2$.
Hence these good pairs number $o(d^2)$.
The lower count $|\mathcal G|(|\mathcal G|-b)$ forces $b\ge d/5$ eventually.
Every fiber product now has height zero, so the log radii in that fiber sum to zero.
At least $d/10$ members per fiber are outside $\mathcal C$, giving positive sum at least $dh_0/(20S^4)$.
The gain in (11) is therefore at least $5d\lambda(1-S^{1-B_0})$ per fiber and the total losses on all embeddings are $o(d\lambda)$.
Since $b\le d$, every image lies within $e^{-4\lambda}$ of $c$.
Two distinct images would give a nonzero difference of degree at most $(d/b)^2\le25$ with negative log modulus at least $4\lambda-\log 2$ and at most $25(10H_*+\log 2)=o(\lambda)$.
Thus $Z$ is rational.

Now $c_1=c-Z\ne0$ and one good embedding gives $|c_1|\le e^{-90\lambda}$.
Combine like powers in $B-ZA$ before deleting zero subsums at $\alpha$.
Its value stays $c_1 A(\alpha)\ne0$, while $A$ retains its original subsum property.
Each row has at most $q$ positions in $\mathcal E$ even if their combined labelled count increases.
The joint cost uses the original $\log q$ and is at most $J+h(Z)+\log 2<20H_*$.
Equations (14) and (15) need only these per-row conditions, the fixed support separation and the new nonzero rational relation.
At any embedding good for the new pair they give $|\log|c_1||\le16H_*+2\lambda+o(1)$, contradicting the lower bound $90\lambda$ since $H_*=o(\lambda)$.
This completes (4).

### Leading coefficient, descent and growth

A constant quotient forces $a=0$ and has height at most $H$ by factoring out $G$ at every place.
Thus $Y\le H+h(\beta)$, and under the second hypothesis $h(\beta)\le Y/2$ for all sufficiently large $Y$ depending on $\epsilon$.

For a nonconstant quotient I checked the one-variable box argument at the given $H$.
Poisson majorization and the Taylor square sums give an averaged mass at most two.
C147 v310 (2) at $\tau=c_0 e^{-4H}$ controls the exterior sum for any $2s$ retained indices, with $s$ the size of the available set of shifts.
Here $c_0$ is an absolute positive constant chosen small enough that $2C'c_0<1$ for the exterior sum constant $C'$.
Triangular division on the first independent rows scales a rank-$p$ minor by $e^{-pL_\sigma}$.
At full column rank the product formula gives a mean log determinant at least $-2sH$ after division.
At least $s$ indices are exterior, so the row norm bound and concavity give at most $-2sH+(s/2)\log(2C'c_0)$.
The resulting dependence gives two nonzero rows via signed minors, with height at most $2sH$ by the column bounds and finite norms.
The shift bounds give $n,\log(2R)\ll e^{4H}$ and $\log(2s)\ll k^2$ for $k$ a sufficiently large absolute multiple of $e^{4H}$.

The Vandermonde matrix on occupied exponents bounds $i,j$ by $s-1$.
In the local parameter $t$, the Euler operator is $(1+t)d/dt$, so the leading terms give $a=i-j$ and $j!\theta^i U(\alpha)=c\,i!\beta\,\theta^j V(\alpha)$.
The unit is of infinite order, so Vou96 Corollary 2 gives $\mu>2/\log^3(3d)$.
With $L_0=\log(3dJ_0)$ this gives $T_1h_0\ge2C_1J_0^2 L_0^4$.
The quantity $2sH+s\log(1+sT_1)+\log s$ is $O((1+\log C_1)J_0 L_0)$, giving strict separation for one absolute $C_1$.

For each row, vanishing of the lower block derivatives removes all contributions where a derivative hits the block monomial.
At the next vanishing order $t'$ the coefficient height costs at most $2sH+t'\log(1+sT_1)$ by the integer offsets, with no added finite cost.
The gap test forces every separated prefix to vanish, hence each block by subtraction.
An identically zero derivative row has disjoint block supports and each block is zero.
This induction also leaves only the offsets in the first nonzero derivative and is vacuous at order zero.
The factorials cost at most $\log(s!)$ jointly and the multiplier costs $h(\beta)$ at all places, giving $J_1$.

All conjugate vectors under the subgroup fixing $K_0$ satisfy the same linear relation because it fixes $\alpha$ and $c$.
The unique basis with prescribed identity pivot columns is fixed by that subgroup.
The signed minors of $p\le2s$ independent conjugate rows have projective height at most $pJ_1+\log(p!)$, and the pivot denominator cancels.
Some normalized row has nonzero first evaluation since the original vector belongs to the span.
Thus the descended pair stays in the box and $\log(4s)$ covers the labelled count in (4).
Since $\log(2+J_0)\ll k^2$ and $\log(2+T_1)\ll D+k^2$, this proves (16).

Use (4) with exponent $1/2$ when $J\le Y^{1/2}$ and use $Y<J^2$ otherwise.
Under the multiplier restriction use exponent $\epsilon/2$ when $J\le Y^{1-\epsilon/2}$.
In the remaining case for $Y\ge1$, dividing (16) by $Y^{1-\epsilon}$ gives $Y^{\epsilon/2}\le e^{C_2 k^2}(D+2)$.
Bounded $Y$ is harmless.
Taking logarithms of the bounds from (16) costs $O(k^2)$ in the support parameter, and $k\log(2+k)\ll(1+H)e^{4H}$ in (4).
This yields (2) with an absolute constant inside the exponential.
In (3) the degree term is negligible, so two logarithms give $4H+\log(1+H)\ge\log\log\log d-O_{\epsilon,\delta}(1)$.
For $H<\log\log\log d$ the second term is at most $\log\log\log\log d+O(1)$, and larger $H$ already suffices.

### Source evidence and limits

I found the local source evidence sufficient at the following scope.
For each of the ten supporting Claim versions I matched the mathematical body ending with one line feed before the appended assessment history to the digest in its selected review or reviews.
I used the local source records for Den09, Hay59, Smy08, BGH21 and Mil22 and accepted Vou96 at statement level.
I did not recheck the original publications, Voutier's determinant proof or its numerical verification.

For Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, the height of $1/(z-1)$ minus one finite step at each zero leaves exactly the archimedean mean in (8) plus the nonnegative finite excess.
Put $E_0=r^{a_*}((1+\log d_L)^{a_*}+\delta_L)$.
The elementary bound $h(z)+\log 2$ suffices for bounded $r$ or $h(z)<E_0$.
Otherwise the auxiliary height bound in ND26 U001 fits $r h(z)$ for sufficiently large absolute $r$.
The two mean estimates give excess below $6h(z)/r+40r^3(1+\rho_L(z))$ since the product of the chart parameters is $2r^4$.
The constant part $40r^3$ is absorbed by $O(E_0)$.
This establishes the uniform dependence used in (8) at the scope of R2337.
The substitute covering bound suffices and the sharper covering attribution on page 7 remains unchecked.

The digests of ND26 U001, Ser26 U001 and R2334 v1 agree with those in R2337 v1.
At Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` the range uses $(2,2,32,r,32^{18},0)$ and width $27\le32$ with arbitrary field degree.
The same Witt point and valuation sets precede both tests.
For $N=r^{64}\ell$ the first family gives decay $e^{-tN}$ on the second set and elimination coefficients of weight at most $N-1$ give an eliminant bounded by $e^{-t}$ there.
A first coordinate of modulus above one forces $t>0$ and a dominant term of modulus at least one.
The resulting bound on that coordinate permits the second family to test one, contradicting unitality.

I used R2334's selected export comparisons and the reported external build and kernel checks subject to export fidelity, correspondence with that release and the checkers' trusted foundations.
The range and vanishing declarations are intermediate theorems outside the direct challenge targets.
J218 traces references without type checking.
I did not rebuild the formalization, replay kernels, certify source-to-export equality or independently prove the underlying vanishing theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v22.md#origin) | I checked the comparison with the integer case and the roles of the two embedding alternatives. |
| [Finding](#finding) | [Rational coefficient](../../claims/Yin_C_G1028_v22.md#statement) | I checked (1)–(3), the total measure, both height hypotheses and the unrestricted field degrees. |
| [Finding](#finding) | [Sparse relation](../../claims/Yin_C_G1028_v22.md#sparse) | I checked (4)–(6), mixed minimality, normalization, finite denominator costs and both width bounds. |
| [Finding](#finding) | [All differences](../../claims/Yin_C_G1028_v22.md#gap) | I checked the powers of the scales, the signed minors and the persistence of (7). |
| [Finding](#finding) | [Height inputs](../../claims/Yin_C_G1028_v22.md#input) | I checked (8) for the actual fields, prime weights, uniform constants and evidence assumptions. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G1028_v22.md#row) | I checked (9) after deletion, both extremes, rounding, root multiplicities and every error term. |
| [Finding](#finding) | [Retained terms](../../claims/Yin_C_G1028_v22.md#leading) | I checked nonvanishing, the signs of the offsets, both tails and (10)–(11). |
| [Finding](#finding) | [Near the circle](../../claims/Yin_C_G1028_v22.md#central) | I checked (12)–(13), the transported deletion choices and the two different averages over pairs. |
| [Finding](#finding) | [Away from the circle](../../claims/Yin_C_G1028_v22.md#images) | I checked (14)–(15) for either pair, both fiber sizes and the second use of (8). |
| [Finding](#finding) | [Rationality](../../claims/Yin_C_G1028_v22.md#rational) | I checked the count of distinct images, every fiber sum, the degree bound and the subtracted row. |
| [Finding](#finding) | [Leading derivatives and conclusion](../../claims/Yin_C_G1028_v22.md#descent) | I checked the constant case, common box, block derivatives, descent, (16) and the final growth estimates. |
| [Finding](#finding) | [C1028 v20 integer case](../../claims/Yin_C_G1028_v20.md#statement) | I compared the original one-point scope with the rational extension. |
| [Finding](#finding) | [C1028 v20 selection](../../claims/Yin_C_G1028_v20.md#field) | I checked the mixed selection and the change to the finite costs for rational scalars. |
| [Finding](#finding) | [C1028 v20 offsets](../../claims/Yin_C_G1028_v20.md#offsets) | I checked the dependence argument with the new scales and all position differences. |
| [Finding](#finding) | [C1028 v20 estimates](../../claims/Yin_C_G1028_v20.md#input) | I checked both lines of (8) with the full discriminant factor. |
| [Finding](#finding) | [C1028 v20 auxiliary roots](../../claims/Yin_C_G1028_v20.md#row) | I checked the extension to pair fields and the stronger saving required in v22. |
| [Finding](#finding) | [C1028 v20 images](../../claims/Yin_C_G1028_v20.md#images) | I checked the orbit weights and fiber products with either sign of the exponent. |
| [Finding](#finding) | [C1028 v20 derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked the argument through (15) with an arbitrary nonzero rational factor. |
| [Finding](#finding) | [C1028 v20 descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked invariance under the subgroup fixing the point and the pivot height bound. |
| [Finding](#finding) | [C1028 v8 cutoff](../../claims/Yin_C_G1028_v8.md#integer) | I checked finiteness through degree ten and the strict choice of the measure threshold. |
| [Finding](#finding) | [C1028 v8 height bounds](../../claims/Yin_C_G1028_v8.md#inputs) | I checked the normalized radical and power basis used in (8)–(9). |
| [Finding](#finding) | [C1028 v7 excess](../../claims/Yin_C_G1028_v7.md#excess) | I checked the absolute exponent and the separation of the finite and infinite contributions. |
| [Finding](#finding) | [C1028 v7 sources](../../claims/Yin_C_G1028_v7.md#sources) | I checked the evidence boundary for the asymmetric estimate and its two Witt steps. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, the product formula and nonnegative polynomial height. |
| [Finding](#finding) | [C904 v286 gap](../../claims/Yin_C_G0904_v286.md#cut) | I checked the two logarithmic bounds at a gap for labelled terms and derivative blocks. |
| [Finding](#finding) | [C901 v624 excess](../../claims/Yin_C_G0901_v624.md#excess) | I checked the exact decomposition (7) for a general number field. |
| [Finding](#finding) | [C944 v5 root sum](../../claims/Yin_C_G0944_v5.md#minor) | I checked the coefficient length and Gauss norm argument with denominators and multiplicity. |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for a fractional ideal and a power basis including relative degree one. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the joint support and height bounds before any descent or differentiation. |
| [Finding](#finding) | [C904 v309 minors](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and the pivot argument restricted to the subgroup fixing the root. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic division, prefix ranks and both estimates for the maximal minors. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed minor relation on the retained rows and its extension to all rows. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the mass hypothesis, uniform exterior sum (2), dimension and radius at the chosen parameter. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked the role of the stated lattice translate inequality in monotonicity and the width change. |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked the mass budget and the weighted choice of a stage. |
| [Finding](#finding) | [C147 v310 level sets](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the adjacent-stage count and the integrated bound for the other pairs. |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked truncation of the level sets, the radius cost and translation. |
| [Finding](#finding) | [Den09 U001 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and integrability of the logarithm. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading coefficient, multiplicities and Laurent shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) with the inspected treatment of circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial normalization and the rational height. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue degrees and the cost of the finite support. |
| [Finding](#finding) | [Mil22 finite Galois statements](../literature/Mil22/readme.md#finite-splitting-field) | I checked extension of embeddings, orbit degrees and the fixed field used for descent. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at statement scope for the chosen unit of degree above ten. |
| [Finding](#finding) | [ND26 U003 tower formula](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the normalization of the relative discriminant norm in the basis bound. |
| [Finding](#finding) | [ND26 U001 statement](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1, the parameter range, the prime sums and the exponent from page 10. |
| [Finding](#finding) | [ND26 U001 place estimates](../literature/ND26/Yin_U001.md#charts) | I checked the single finite step and the coefficients of the mean bound (2.2). |
| [Finding](#finding) | [ND26 U001 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the auxiliary height required from the substitute covering bound. |
| [Finding](#finding) | [ND26 U001 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the two applications with one point, fixed valuation sets and the second constant test. |
| [Finding](#finding) | [ND26 U001 elimination](../literature/ND26/Yin_U001.md#auxiliary) | I checked the weight margins used for the clearing and elimination bounds. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the elementary ranges and the division giving the cubic radical cost. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I matched the parameter values and the full degree and discriminant term. |
| [Finding](#finding) | [Ser26 U001 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the width, the two families and their multiplier thresholds. |
| [Finding](#finding) | [Ser26 U001 tests](../literature/Ser26/Yin_U001.md#chain) | I checked the quantifier order, weight budget and transfer from decay to the test of one. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build and export assumptions and the scope of reference tracing. |
| [Finding](#finding) | [R2334 v1 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I used the recorded comparisons of the intermediate declarations and the limits of the external checks. |
| [Finding](#finding) | [R2337 v1 source identification](Yin_R_G2337_v1.md#finding) | I matched the three input digests for the two source units and R2334. |
| [Finding](#finding) | [R2337 v1 tests](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked the specialization and the two polynomial tests against the recorded source units. |
| [Finding](#finding) | [R2337 v1 weight bounds](Yin_R_G2337_v1.md#construction-for-every-sufficiently-large-prime) | I compared the nonnegative exponents and the strict weight bound for the resultant multipliers. |
| [Finding](#finding) | [R2337 v1 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniform conclusion and retained its verification assumptions. |
| [Finding](#finding) | [R2358 v1 heights](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I compared the root sum and the fractional basis bound with the inspected C944 v5 argument. |
| [Finding](#finding) | [R2861 v1 common box](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I checked the one-variable determinant bounds at the original joint height. |
