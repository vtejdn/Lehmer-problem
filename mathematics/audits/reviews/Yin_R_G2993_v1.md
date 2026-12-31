---
author: Yin
---

# Least differential order and the number of short intervals in C1004 v16

## Finding

I found no mathematical gap in the full proof of [C1004 v16](../../claims/Yin_C_G1004_v16.md#statement), including the uniform bounds, the variant for bounded multiplicities, the equality of minima and sharpness.
The argument controls the sum of the orders needed for the separate intervals, which is essential for preserving the original bound $r$.
This is an intermediate proof review and gives no Task verdict.

I completed this review for Sheng Yin (Yin) at 2026-12-31T00:42 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I reviewed the entire working candidate with SHA-256 `C9065737D2FA23A740C202D49316869789031AAB337C9C16B945147ED2B24ECD`.
The assignment supplied the mathematical scope, earlier adoption notices and the points to test.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld, without proposer dialogue or defenses.
I then compared the relevant decisions, source evidence and prior findings at their actual interfaces.
I checked the integral comparison against [R562 v333](Yin_R_G0562_v333.md#arbitrary-interval-mahler-gap-review) through the absorption estimate.
The bodies of v12 and v14 up to the assessment histories, with one final newline, match the hashes recorded in [R2987](Yin_R_G2987_v1.md#finding) and [R2991](Yin_R_G2991_v1.md#finding).

### Uniformity and removal of large multiplicities

For fixed $r$ each individual polynomial has an admissible positive integer bound in (3) by taking $U=D=1$ and one block equal to the polynomial.
Thus failure of uniformity at fixed $h,H$ gives a sequence whose individual minima tend to infinity.
The least failing $r$ is taken over all choices of the two fixed bounds.
For every smaller positive order the conclusion therefore holds for any fixed coefficient degree and measure bounds, including those obtained only after taking a subsequence.
A lower order on infinitely many members would contradict divergence, and multiplication by a nonzero polynomial cannot kill a nonzero polynomial.

At a nonzero root $x$ of multiplicity $m\ge r$, the coefficient of degree $m-r$ in the local expansion of $\theta^r P$ is the first nonzero coefficient of $P$ at $x$ times $x^r m!/(m-r)!$.
All lower iterates vanish to higher order, so $A_r(x)=0$.
There are at most $h$ such points, and integrality of $P$ puts them in full conjugacy classes with equal multiplicities.
By Gauss's lemma and additivity, the corresponding primitive integral factors have measure at most $H$ and degree at most $h$.
Expansion gives $\ell(P)\le |c|\prod_i(1+|x_i|)\le 2^{\deg P}e^{m(P)}$, so the set of possible factors is finite.
For each factor $f$ of positive measure the exponent is at most $H/m(f)$.
The others are cyclotomic up to sign, with orders in a fixed finite set.

Restoring the signed content of modulus at most $e^H$ and the removed positive measure factors costs bounded degree and length in every block.
The removed cyclotomic powers go into $U$, and a power of $z$ increases each shift by the same nonnegative integer.
Consequently any bounded subsequence of minima for the reduced polynomials would contradict the original choice.
For the removed product $V$, the power of $z$ contributes a constant to $\theta V/V$ and each distinct nonzero root contributes a multiple of $z/(z-x)$.
Conjugation replaces $\theta$ by $\theta+\theta V/V$ and preserves the top order after clearing denominators of bounded degree by the product rule.
At $r=1$ this leaves only constants.
Otherwise the reduced sequence has nonzero endpoints, multiplicities at most $r-1$, measure at most $H$ and degrees tending to infinity by (4).

### Transfer of the sum of orders

I checked the extension in v14 against the construction in v12, whose original endpoint and measure restrictions would preclude direct application.
Both endpoint moduli lie in $[1,e^H]$.
In each squarefree layer of reciprocal roots the leading coefficient in the discriminant gives a lower bound of $-2NH$ for the logarithm of the ordered distance product.
Reflection costs at most another $2NH$ because the sum of positive logarithms of the reciprocal moduli is $m(P)-\log|P(0)|$.
The smoothed sum of squared moments in v14 therefore gives $\log\ell(P)=O(\sqrt N\log N)$ and the fixed coefficient bounds for $\theta P/P$.
The half moment argument applies with repeated roots.
The radius $e^{-H}/2$ stays at distance at least $e^{-H}/2$ from each interior root, so the Poisson correction summed over those roots is $O_H(1)$.
This gives a polynomial bound on the first occupied coefficient of every nonzero integral operator output of the prescribed size.
At each elimination pivot the other multipliers are zero or first occupied coefficients too.
The fixed number of steps supplies the integral exact operator required in v12.

Write $q=\operatorname{ord}_0Y$, $c=P(0)$ and $G_i=z^{-q}(\theta-q)^iY/P$.
The recursion $G_{i+1}=\theta G_i+(\theta P/P)G_i$ gives the same initial exponent in the v11 bound for every fixed window and derivative order.
Replacing $P,Y$ by $P(cz)/c,c^{-q}Y(cz)$ replaces $G_i$ by $cG_i(cz)$.
The new series are integral, and the factor $c^{j+1}$ at index $j$ is bounded independently of $q$ for fixed $j$.
A coefficient degree bound $d$ permits the inverse substitution with denominators cleared by $c^d$.
Both substitutions preserve excess vanishing and polynomial coefficient bounds, including for every lower order competitor on a subsequence.
This transfers the v11 coefficient ratios to the original operator, where one takes the leading vector limit.
The same reasoning applies to the reversal.

Let $p\le r$ be the least exact order in the class of v12 on further subsequences.
In successive right divisions any recurring nonzero remainder, after left denominator clearing, would increase the initial vanishing by an unbounded amount at strictly smaller order than the chosen initial relation.
The factors thus exhaust order $p$ by minimality of the exact operator.
Reversal sends $\theta$ to $N-\theta$ and preserves $p$.
The two exact products are eventually proportional by cancellation of their leading terms.
In the normalized symbols every differentiation of a coefficient costs a factor $1/N$, so the vanishing minors pass to the two nonzero limits.
The resulting multiset of indices includes both endpoints and has total multiplicity $p$.

At an index of multiplicity $s_i$, the strict preceding orders $a,b$ from the two ends satisfy $a+b=p-s_i$.
The spaces of dimensions $p-a$ and $p-b$ in the space of dimension $p$ therefore supply $s_i$ independent rows in their intersection.
Clearing both presentations costs only bounded shifts.
If the chosen rows are dependent, minors give a dependence with coefficients of bounded degree and polynomial size.
Separated supports force a participating group to vanish separately on $P$, contradicting minimality since its row is nonzero and of order below $p$.
The same argument after reducing $\theta T$ by the exact operator keeps differentiation within each group.
Thus $s_i+1$ iterates of its contribution to $DP$ give an equation of order at most $s_i$.
Omitting zero groups can only decrease the sum, and the extreme exponents of $DP$ force both endpoint groups to remain.
Removing content and the common polynomial gcd in v14 preserves each order by conjugation.
This proves $1\le s_i<r$ and $\sum_i s_i\le p\le r$ for the rows actually used in (5).

### The reduced multiplier and the integral of the maximum

Disjointness permits division of all rows by the content of $D$ and removes any common power of $z$ when the gcd is taken.
For a root $x\ne0$ of the remaining primitive multiplier, coprimality gives a last index $j$ with $B_j(x)\ne0$.
Its index is the same at all places.
At $|x|_v>1$ the earlier rows cost the power $w-c_0N$ of $|x|_v$ after division by $x^{n_j}$, where $w=o(N)$ is the largest width.
At the other places direct evaluation suffices.
Integrality eliminates finite coefficient costs, and the archimedean cost $\log(k\max_i\ell(B_i))$ is $o(N)$ by disjointness and the length estimate.
The product formula applied to $B_j(x)$ gives $(c_0N-w)h_{\rm abs}(x)\le o(N)$ with the local degree weights.
The primitive factor measures tend uniformly to zero since their degrees are bounded.
Finiteness from (4) and primitivity now give a cyclotomic product $D_*$ up to the common sign, including the constant case.

In v14 the integral coordinates of the limiting positions in a scaled rational basis and the rounded shifts leave Laurent rows of width $O(d_N)$ with $d_N=o(N)$.
Removing their full Laurent gcd $g$ of least exponent zero preserves the support bounds and gives primitive integral rows.
Both $m(g)$ and $m(D_*P/g)$ are nonnegative and their sum is at most $H$.
In the model of C345 v333 the fixed fast exponents are distinct and the limiting direction has rationally independent coordinates.
At fixed clipping level, finite Fourier approximation and variation $O(d_N)$ give vanishing error for the finitely many nonconstant modes of frequencies comparable to $N$.
On the good intervals the separated frequencies and Vandermonde inversion bound at least one derivative of order zero through $k-1$ away from zero after normalization.
The disk estimates on the remaining blocks cost $O(\sum_i M_i^2/N)=O(d_N(1+I_N)/N)$ for independent mean $I_N$.
At clipping level $1/2$ one can therefore absorb the term $O(d_N/N)I_N$ to bound $I_N$ using the diagonal mean alone.
Extracting the fast coefficients one variable at a time costs at most the sum of the fixed widths times $\log 2$ in the logarithm.
Restoring $g$ adds $m(g)$, and the shifts have modulus one.
This gives (5) with constants allowed to depend on the subsequence.
This use of the comparison ends before its irreducible application and requires no gap for divisors of bounded length polynomials.

### Cyclotomic multiplicities and extraction

Apply (3) at each smaller order with the bounds on this subsequence.
There are finitely many rows, so one finite set $E$ contains the orders used by all $U_i$.
The lengths of $S_i$ are bounded by the sums of the lengths of their blocks, and those of $D_i$ are bounded by (4).
For each nonzero integral polynomial $A$, its circle logarithm is integrable and has nonnegative mean.
Writing the absolute value of that logarithm as twice its positive part minus itself proves (6).
Thus $\log|Z_i|-\log|U_i|$ has bounded $L^1$ norm.
The nonnegative difference $\log\max_j|Z_j|-\log|Z_i|$ has integral bounded by (5), since $m(Z_i)\ge0$.
Subtracting the comparisons for two rows proves (7) in $L^1$, with the finite sets of zeros harmless.

At a primitive $e$-th root the singular term is $\log|t-t_0|+O(1)$ in the angular coordinate, and all other terms in the finite list stay bounded nearby.
A nonzero real coefficient would preclude vanishing almost everywhere on that arc.
For nonempty $E$ the continuous norm of the linear combination therefore has a positive minimum on the coefficient unit sphere.
This bounds every pairwise exponent difference, with no assertion needed for empty $E$.
For each $e$, the common power with exponent $\min_i a_{ie}$ divides all $Z_i$ and hence their nonzero sum.
Even if the sum has extra cancellation, this minimum is at most $\operatorname{ord}_{\Phi_e}(D_*P)\le\deg D_*+r-1$.
All the $U_i$ now have bounded degrees and lengths.
In (8) the factor on $S_i$ is exactly $U_i\prod_{j\ne i}D_j$, so each nonzero block stays nonzero and the number of shifts is at most $\sum_i t_i\le r$.
This gives a fixed bound on the reduced subsequence and hence on the corresponding original subsequence, contradicting divergence.
No uniform choice of limiting directions is required.

Choose $L$ divisible by every positive integer up to $B_0$ and by every cyclotomic order occurring in the finitely many possible products $D$.
Then $W=(P/P_L)/U$ is integral and monic, and $S=DW P_L$ is nonzero with at most $b=r(B_0+1)$ occupied exponents.
For $a$ occupied exponents, vanishing to order at least $a$ at a nonzero point would annihilate the coefficient vector scaled by powers of that point under an invertible Vandermonde matrix of Euler derivatives.
Thus even at shared roots the total multiplicity in $DW$ is at most $b-1$.
All these roots lie among the simple roots of $1-z^L$, so monic division gives an integral quotient $(1-z^L)^b/(DW)$ of degree at most $bL$ and measure zero.
Its length is at most $2^{bL}$ by (4), and distributing it over the blocks introduces no new shifts.
If nonzero multiplicities are bounded by $M$, then $P/P_L$ has degree at most $ML$ and measure zero, giving the asserted variant for $P$.

### Converse and sharpness

The identity $m(P)=m(S)\le\log(rB)$ for $S$ in (2) retains the content and follows from additivity and the circle bound.
For each summand the shift cancels in the derivative ratio, leaving $(\theta+n_j)^iF_j/F_j$.
For $i\ge1$ multiplication by $V^i$ yields degree at most $i\deg V$, with $\deg V\le tB$.
The constant zeroth column guarantees rank $q\ge1$ over $\mathbb C(z)$.
I read the nonzero maximal minor as a nonzero minor of size $q$, also when shifts or rows coincide.
There is an extra column since $q\le t$.
The signed minors of these $q+1$ columns give a dependence on the selected rows with nonzero coefficient on the extra column.
The selected rows span the row space over $\mathbb C(z)$, so the dependence holds on every row.
The minors have degrees at most $qt\deg V$.
Multiplication of coefficient $i$ by $V^i$ gives a nonzero polynomial operator of order at most $t$ annihilating the sum.

For $R=S/P$, the function $\theta R/R$ is a sum of signed integer multiples of $z/(z-\zeta)$ over $\zeta^L=1$.
It has common denominator $z^L-1$ and numerator degree at most $L$, regardless of the removed multiplicities.
In the equation for $S=RP$, dividing by $R$ replaces $\theta$ by $\theta+\theta R/R$.
Clearing the denominator to power $t$ preserves the leading order and bounds the coefficient degrees in terms of $r,L,b,B$ alone.
The equivalence at every positive integer bound gives the same minima, including the empty set of admissible bounds.

For fixed $r\ge2$ the example has length $2r-1$ and the given product of Euler factors kills every monomial.
The modulus on the unit circle is at least $r-(r-1)=1$, so $(P_N)_L=P_N$ for this example.
Once $N>\max(bL,B)$ the constant term of the multiplier preserves each of the $r$ coefficients at $jN$, and a shifted block of degree at most $B$ can reach at most one such position.
Overlaps and cancellations cannot cover these positions with fewer blocks.
For $r=1$ a fixed nonzero constant suffices.

### Source evidence and limits

I found the local source evidence adequate for these uses and identified no unresolved attribution issue in v16.
I used Den09 v1, Section 1 for the total measure convention and Hay59, Part I, Section 1.2, centered formula (1.2) and its proof for the circle mean, including integrable boundary zeros.
An initial power of $z$ can be removed before applying the centered formula since it has unit boundary modulus.
The recorded defect in the electronic theorem display does not affect that formula.
Hun74 Lemma III.6.11 applies over $\mathbb Z$.
I used Smy08 v2 for the product form of the zero measure criterion, the absolute height with finite places and the discriminant normalization in the layer argument.
I relied on the cited local inspections without reauditing the original publications.
The classification assumes bounded total measure and uniform equation bounds in its forward direction.
It supplies no such equation for unrestricted shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v16.md#origin) | I checked how the stated motivation relates to the classification and its limits. |
| [Finding](#finding) | [C1004 v16 statement](../../claims/Yin_C_G1004_v16.md#statement) | I checked the family quantifiers, total measure, full removal, both bounds and the two minima. |
| [Finding](#finding) | [Intermediate multiplier](../../claims/Yin_C_G1004_v16.md#preparation) | I checked the least failing order, diverging minima, reduction, restoration and order one. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1004_v16.md#comparison) | I checked (5) through (8), the sum of orders, logarithmic independence, exponent bounds and the uniform contradiction. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G1004_v16.md#common) | I checked extraction of all prescribed roots, integral division, the block count and the bounded multiplicity variant. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G1004_v16.md#converse) | I checked the measure, polynomial matrix, rank deficient case and conjugation back to the original polynomial. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G1004_v16.md#sharpness) | I checked the equations, absence of unit circle roots and separation for every fixed choice of bounds. |
| [Finding](#finding) | [C1004 v14 setting](../../claims/Yin_C_G1004_v14.md#statement) | I checked the hypotheses of (1) and the scope of the earlier multiple assertion cited as context. |
| [Finding](#finding) | [C1004 v14 reduction](../../claims/Yin_C_G1004_v14.md#induction) | I checked only the initial reduction through bounded nonzero multiplicities and growing degree. |
| [Finding](#finding) | [C1004 v14 extension](../../claims/Yin_C_G1004_v14.md#bounds) | I checked the changes in the moment, Poisson and integral series estimates at both endpoints. |
| [Finding](#finding) | [C1004 v14 multiplier](../../claims/Yin_C_G1004_v14.md#multiplier) | I checked common division, order preservation, the product formula and eventual zero measure. |
| [Finding](#finding) | [C1004 v14 rows](../../claims/Yin_C_G1004_v14.md#rows) | I checked the Laurent gcd, comparison and restoration through (5). |
| [Finding](#finding) | [C1004 v12 decomposition](../../claims/Yin_C_G1004_v12.md#statement) | I checked the precise subsequence conclusion, individual orders and their sum. |
| [Finding](#finding) | [C1004 v12 minimum](../../claims/Yin_C_G1004_v12.md#operators) | I checked polynomial size, minimality on subsequences and reversal. |
| [Finding](#finding) | [C1004 v12 division](../../claims/Yin_C_G1004_v12.md#factor) | I checked the initial minima, vanishing of the right remainders and exhaustion of the exact order. |
| [Finding](#finding) | [C1004 v12 symbols](../../claims/Yin_C_G1004_v12.md#symbols) | I checked the normalized products, reflection, coincident limits and endpoint multiplicities. |
| [Finding](#finding) | [C1004 v12 intersections](../../claims/Yin_C_G1004_v12.md#spaces) | I checked the two strict cutoffs, dimensions and support bounds after denominator clearing. |
| [Finding](#finding) | [C1004 v12 basis](../../claims/Yin_C_G1004_v12.md#basis) | I checked independence, surviving groups and differentiation within each group. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and leading coefficient convention. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product rule for integer factors and integral quotients. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the zero measure criterion with multiplicities and the local normalization of height. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula, signs and integrability at boundary zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the leading coefficient power in the discriminant of a squarefree layer. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected distance, power sums and circle estimate used in v14. |
| [Finding](#finding) | [C1004 v10 estimates](../../claims/Yin_C_G1004_v10.md#statement) | I checked which first coefficient and centered bounds require extension. |
| [Finding](#finding) | [C1004 v10 Poisson formula](../../claims/Yin_C_G1004_v10.md#height) | I checked the half moment and interior corrections at the reduced radius. |
| [Finding](#finding) | [C1004 v10 recurrence](../../claims/Yin_C_G1004_v10.md#centered) | I checked the exponent independent of each fixed coefficient window. |
| [Finding](#finding) | [C1004 v10 elimination](../../claims/Yin_C_G1004_v10.md#elimination) | I checked the integral pivot bounds for an exact operator of polynomial size. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked only the half moment calculation for the normalized logarithmic derivative. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked only the reflected linear factor identity through the boundary case. |
| [Finding](#finding) | [C1004 v11](../../claims/Yin_C_G1004_v11.md#statement) | I checked the transformed series, lower order competitors and transfer of (3) and (4). |
| [Finding](#finding) | [C1004 v11 minors](../../claims/Yin_C_G1004_v11.md#minors) | I checked that each fixed window permits the constant from scaling. |
| [Finding](#finding) | [C1004 v11 subsequence](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the order of the window and subsequence choices. |
| [Finding](#finding) | [C345 v333 model](../../claims/Yin_C_G0345_v333.md#model) | I checked the integral primitive rows, fixed directions and bounded diagonal mean. |
| [Finding](#finding) | [C345 v333 clipped means](../../claims/Yin_C_G0345_v333.md#clipped) | I checked variation, the finite mode comparison and the independent logarithmic loss. |
| [Finding](#finding) | [C345 v333 diagonal](../../claims/Yin_C_G0345_v333.md#diagonal) | I checked the fixed width coefficient bound, separated frequencies and absorption at fixed clipping level. |
| [Finding](#finding) | [C345 v327](../../claims/Yin_C_G0345_v327.md#quadrature) | I checked the variation argument for the clipped quotient. |
| [Finding](#finding) | [C345 v324](../../claims/Yin_C_G0345_v324.md#orders) | I checked the real divided difference bound for sublevel sets. |
| [Finding](#finding) | [C345 v332 averaged zeros](../../claims/Yin_C_G0345_v332.md#curvature) | I checked the averaged zero counting measure and the energy estimate used in v333. |
| [Finding](#finding) | [C345 v332 covering](../../claims/Yin_C_G0345_v332.md#packing) | I checked the quadratic sum and enlarged disk mass used in the loss bound. |
| [Finding](#finding) | [C345 v332 normalization](../../claims/Yin_C_G0345_v332.md#green) | I checked the real harmonic normalization and the lower bound on a subset of positive relative length. |
| [Finding](#finding) | [C345 v332 charts](../../claims/Yin_C_G0345_v332.md#charts) | I checked the threshold count and the good intervals for the separated frequency argument. |
| [Finding](#finding) | [C345 v332 blocks](../../claims/Yin_C_G0345_v332.md#blocks) | I checked the block length, disk estimate and summation for the diagonal clipping loss. |
