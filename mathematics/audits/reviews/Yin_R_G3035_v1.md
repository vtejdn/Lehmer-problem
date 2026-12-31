---
author: Yin
---

# Signed monomial determinants and integral Wronskians in C1008 v4

## Finding

At 2026-12-31T04:06 UTC I independently reviewed the entire working version of [C1008 v4](../../claims/Yin_C_G1008_v4.md#statement) for Sheng Yin.
The SHA-256 of the complete file was `018726B40765CDFF440AF8C006AE4B4563E0FA56B8C4872A0F05D93C3751E1BF`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed target, the research scope and the main agent's coordination and adoption information.
I formed my initial findings from the mathematical text, the signed determinant argument in C1008 v1 and the cited determinant formulas before consulting assessment records, earlier review findings or source audit conclusions.
I used no development dialogue or author defense.

I found no mathematical gap in (1)–(9), the realizations, the supplementary bounds or the conditional implication for interior intervals.
The conclusion concerns this intermediate claim.
The existence of a sequence realizing the proposed growth remains open here.

### Signs, ranks and tensor factors

In (10) the two top entries at a given position coincide on the zero set of the sign matrix and have opposite signs elsewhere.
Subtracting the second block column from the first leaves diagonal blocks $2M,C$ and a zero lower left block.
The stated $C$ has determinant $(-2)^{n-1}$, including $n=1$.
For (5) the first elimination gives upper blocks $-UDV,0$ and lower right block $I_N$.
Thus the full determinant equals $(-1)^r 2^{N+r}(-2)^{N+r-1}\det A$.
The row exponents one and zero, the initial zero column exponents and the repeated column list give the required product exponents throughout.
Rank over $\mathbb C(z)$ gives $r\le N$, and collecting at most $N$ ternary outer products gives $H=N$ and $L\le N$ even with cancellations.

The change $z=\alpha e^t$ preserves orders since $\alpha\ne0$.
The degree $u$ coefficient is $P^u M(\alpha)Q^u/u!$ with the two diagonal exponent matrices, so each column space has dimension at most $\rho$ even at $u=0$.
A nonzero monomial entry gives $\rho\ge1$.
In a nonzero multilinear term at most $h\rho$ columns have degrees below $h$.
Summing the lower bounds for the counts at or above $h$ gives the first inequality of (1), and cancellation can only increase the order.
For $x=n/\rho$ and $m=\lfloor x\rfloor$ the normalized sum is $m-m(m+1)/(2x)$, which differs from $(x-1)/2$ by the nonnegative quantity $(x-m)(1-x+m)/(2x)$.

The support at $\alpha$ is the polynomial support.
Fixing the other indices at nonzero entries preserves each factor up to row and column scalings and a nonzero scalar, including when the original scalings depend on the entire tuple.
Consequently the tensor of the slices has the original support and is diagonally equivalent at $\alpha$ to the permuted matrix.
Every alternating cycle quotient of their entry ratios is a signed Laurent monomial taking value one at $\alpha$.
Squaring forces its exponent to vanish by infinite order, after which its sign is positive.
Tree propagation in each component and the cycle test on each remaining edge give Laurent monomial vertex factors, all units at $\alpha$.
This establishes the identity before specialization.

The tensor rank multiplies by reduction to identity blocks and zeros.
Factoring a twofold tensor through the two identity factors gives the determinant powers $n/n_i$ on iteration.
Since the original determinant is nonzero, every slice determinant is nonzero.
For $n>1$, the ratio $k/(n\log n)$ in (2) is a weighted mean of $k_i/(n_i\log n_i)$ with weights $\log n_i/\log n$ over the factors of size greater than one.
Size one contributes zero order.
In the direct sum case the off-block zeros persist identically and the corresponding weights $n_i\log n_i/(n\log n)$ sum to at most one.
For $\ell$ singular factors of sizes at most $D$, the comparison becomes $((D/(D-1))^\ell-1)/2\le \ell(D!-1)$.
Indeed each singular slice has at most $D!$ distinct powers and the derivative matrix below bounds its order by $D!-1$.
This bounds $\ell$ for each fixed $D$.

### Integral coefficients and four groups

In (11) the left vector never vanishes and a constant relation among the functions would annihilate the corresponding combination of columns.
Thus the supports agree and $L\ge r$.
The first $L$ derivative rows on the monomials give a Vandermonde matrix with nonzero column multipliers $\alpha^{e_\ell}$.
Elimination therefore yields distinct initial orders $u_j$ below $L$.
After the Laurent factors in (12) are removed, the residual constant determinant is the Vandermonde product on the $u_j$ times the nonzero leading coefficients.
The falling factorials are monic of the required degrees, including their zero evaluations for $i>u_j$.
Subtracting $\binom r2$ from the sum of the largest $r$ possible orders gives $r(L-r)$.

Choosing one nonzero coefficient column per exponent gives integer columns $\lambda_\ell T v_r(e_\ell)$.
Every maximal minor is nonzero since the nodes are distinct, has absolute value at least one by integrality and is bounded above by $(H\sqrt r)^r$ by orthogonalization.
For $2p\le\min(r,s)$ the groups and common set use exactly $r+2p\le L$ indices.
Each group occurs once in the numerator and twice under the square root, so its scalar, internal and common-set factors cancel.
The cross products satisfy $(c-a)(d-b)=(b-a)(d-c)+(d-a)(c-b)$ with both summands positive.
Multiplication of their arithmetic and geometric mean inequalities over the $p^4$ quadruples counts every cross difference $p^2$ times.
This gives $2^{p^2}\le R\le(H\sqrt r)^{2r}$.

Taking $p=q$ proves the second bound of (3) when $q>0$ and it is immediate for $q=0$.
For $L\ge2r$ and $r\ge2$, the inequality $q\ge r/3$ gives $r\log 2\le18\log H+9\log r$.
For large $r$ the last term is at most half the left side, and $\log(2H)\ge\log 2$ covers bounded $r$ including one.
For $L<2r$ use $s\le2q+1$ in (3), which also allows $s=0$.
In the first range (12) and $L\le N$ give (6) with an absolute constant.

### Complement and example

Interpolation kills the sums of $e_\ell^h/P'(e_\ell)$ up to $h=L-2$, exactly the largest combined row degree.
The complementary rows have rank $s$ and annihilate $W$ under transpose.
Since $W$ is real this also gives Hermitian orthogonality.
In the product of $|P'(e_j)|$ over $J$, internal differences occur twice and cross differences once.
This gives (15) with a single positive proportionality factor for all complementary pairs of minors.
The remaining $s-2p$ indices form the new common set, and complementation swaps the two numerator pairs and permutes the four denominator pairs.
The same reasoning works in reverse, with no new height estimate on a complementary basis.

For $W_0$ the triangular minor is $2^r$ and the recurrence annihilates both $1$ and $2^j$ as sequences.
The interpolation matrix with weights $1/P'(e_j)$ has the same two-dimensional kernel and full rank over $\mathbb Q$, giving the invertible rational change of basis.
The coefficient matrices of $W_0 D W_0^{\mathsf T}$ are outer products of its columns with themselves, so the height is at most nine and evaluation at one is positive definite.
The three ternary summands on each side give all nine ordered products and $N=9L$.
Rescaling individual columns cancels in $R$ and rescales complementary columns inversely.
The singleton numerator is $2(x-1)^2$ and the squared denominator is $x(2x-1)(x-2)$ for $x=2^r$.
Hence $R\sim 2^{(r+1)/2}$.
An integral complementary basis of polynomial height in $N$ would have nonzero integer minors of size two with polynomial upper bounds.
The resulting polynomial upper bound for $R$ contradicts this growth since $N=9(r+2)$.
This example tests the height estimate alone.

### Common derivatives and the measure estimate

For $j\le L$ a dependence among the first $j$ derivatives starting at $f$ would make a polynomial of degree below $j$ vanish at all $L$ nodes.
The Wronskian calculation gives $H_j\ne0$, and the square Vandermonde factorization gives the stated monomial for $H_L$.
When $K\ge r-1$, summing the orders $K,\ldots,K-r+1$ and subtracting $\binom r2$ gives $r(K-r+1)$, including zero at equality.
Right multiplication by $S$ takes constant combinations of the functions and both invertible changes preserve every nonzero coefficient matrix and the determinant order.

For (8), reciprocity and complex conjugation give distinct conjugates $\gamma$ and $\beta=1/\bar\gamma$ with $\gamma/\beta=|\gamma|^2>1$.
Rational factorization and separability give multiplicity $K$ at each.
Factoring out $c_\ell\beta^{e_\ell}$ in each column leaves the multipliers $1,e^{ce_\ell}$ in (16), with $c=\log|\gamma|^2>0$.
Singularity on $2K$ distinct real nodes would give a real row relation.
A nonzero polynomial alone has too few zeros, and for $Q\ne0$ the $K$th derivative has polynomial factor of degree $\deg Q<K$ with leading coefficient multiplied by $c^K$.
Rolle's theorem would force at least $K$ distinct zeros of this factor.
Padding any smaller node list proves column independence over $\mathbb C$ for $L\le2K$, contradicting the nonzero weights.

For every positive order $k$ at a nontorsion point in the signed realization, the nonzero integer determinant makes the point algebraic.
Choose the primitive integer minimal polynomial $F$ with positive leading coefficient.
Its constant term is nonzero and separability gives exponent $k$ in the determinant.
Writing the rational quotient as a rational scalar times a primitive integer polynomial shows that the scalar is integral, since the product of the primitive factors is primitive by Gauss's lemma.
The quotient has nonnegative total measure.
The circle row norms bound the absolute determinant by $n^{n/2}$ even at singular specializations, and measure zero for $F$ would force monicity and all roots in the closed disk, contradicting Kronecker's theorem.
This proves (17) for every such $k$, including an interior interval with no root of $f$ at that point.

For $K\ge r$ the order in (7) is positive.
A nonmonic $F$ gives $m(F)\ge\log 2$ from the leading coefficient.
For monic nonreciprocal $F$ the point is an algebraic integer distinct from zero and one, so Smyth's contrapositive gives $m(F)\ge\log\theta_0$.
Both yield (6) since $2N\le n\le4N$.
For monic reciprocal $F$, positivity forces a conjugate outside the circle, and (8) gives $L\ge2K+1\ge2r+1$.
This is the range already covered by (6).

### Intervals and remaining scope

Elimination over $\mathbb C(z)$ uses the nonzero polynomial $H_{j-1}$, so it remains valid as a polynomial identity even at its zeros.
The four bordering minors are $H_{j-1}$ times the entries of the final $2\times2$ block after elimination.
Differentiating any row except the last creates a repeated row.
In the surviving minor with the last row shifted, differentiating any column except the last creates a repeated column.
Thus the two off-diagonal minors equal $\theta H_j$ and the last diagonal minor equals $\theta^2 H_j$, giving (18) also for the empty leading block at $j=1$.
For $k_j>0$ the leading coefficient on the right is $(k_j(k_j-1)-k_j^2)d^2=-k_jd^2$, including $k_j=1$.
The second difference is therefore $-2$ at interior indices of positive order.
The two endpoint values give (9) uniquely, including adjacent endpoints.

For $a=0$ and positive $k_r$, one gets $K=b-1\ge r$.
I read the appeal to the bound following (8) here with its stated rationality and nontorsion hypotheses.
In the example $H_2=z(1-4z-z^2)$ has a simple zero at $\sqrt5-2$, where $f=5\alpha$ and $H_3\ne0$.
The first two nodes each cost one ternary outer product and the last costs four, giving $N=6$.
For the proposed parameters, $(r-a)(b-r)\sim r^{3/2}/8$ is below $rs$ for large $r$, and $q^2\le r/4$ satisfies the second inequality of (3).
These inequalities do not establish realization.
If the stated ratio diverged, (9) and (17) would give $0<m(F)\le n\log n/(2k_r)\to0$.
This review makes no Task determination.

### Source evidence

After forming my initial findings I checked the selected C1008 v1 decision and the scope of R3025 for the signed estimate.
The SHA-256 of the first 27,337 bytes of v1 matches the digest recorded in R3025, with the assessment history following that text.
I independently checked the estimate above, including the nonzero integral quotient and the infinite-order hypothesis.

I checked Den09 arXiv v1, §1, pp. 1–2 for the probability integral and Hay59, Part I, §1.2, (1.2) for the centered Jensen formula.
Removing a monomial gives a nonzero center, and the integrable circle zeros contribute zero correction.
Adding the interior corrections to the logarithm of the center value gives the stated root sum with the leading coefficient and no division by degree.
The root sum is a deduction in the Den09 audit.
I checked the closed disk criterion in MV226 version 1.0, §3 at revision `25cfec7`, using only the repeated finite multiset argument.

I checked Kra99 v3, p. 5, (2.1)–(2.2) including the divisibility and coefficient argument, and Kra23 v5, p. 9, Proposition 2, (3.3) with the last two rows and columns in increasing order.
The local elimination also proves the needed specialization.
Nay18 v2, Theorem 1.1 applies to singleton principal blocks of the positive definite Gram matrices of independent columns or rows.
I checked Hun74, pp. 162–163, Lemma III.6.11 and its proof for the primitive-product step over $\mathbb Z$.

I checked the theorem on the rendered published page 169 of Smy71 against the cited source unit.
The strict product threshold gives the weak lower bound after contraposition and taking logarithms.
The unit records a full article inspection with a separate constant case for the coefficient lemma at $|e_0|=1$, outside the main proof's applications.
I accept the theorem at this scope and did not repeat the full article review.
I found the cited evidence sufficient for the uses above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1008_v4.md#origin) | I checked the conditional motivation for high multiplicity and the scope of the two constructions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v4.md#statement) | I checked the hypotheses, absolute constants, normalization and conclusions of (1)–(9). |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G1008_v4.md#signs) | I checked the two block eliminations, repeated exponents, sizes and coefficient bounds. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G1008_v4.md#rank) | I checked all derivative ranks and the count of column degrees in (1). |
| [Finding](#finding) | [Tensor products](../../claims/Yin_C_G1008_v4.md#tensor) | I checked the lift from one value, the slice identities, direct sums and the bound on singular factors. |
| [Finding](#finding) | [Wronskian orders](../../claims/Yin_C_G1008_v4.md#orders) | I checked the support, the derivative basis and the leading determinant in (12). |
| [Finding](#finding) | [Four groups](../../claims/Yin_C_G1008_v4.md#minors) | I checked the integral minor bounds, all multiplicities in the product and both ranges in (4). |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G1008_v4.md#dual) | I checked interpolation, orthogonality and the complementary ratios in (15). |
| [Finding](#finding) | [Complementary dimension two](../../claims/Yin_C_G1008_v4.md#example) | I checked the rational change of basis, the nine products, the height and exponential growth. |
| [Finding](#finding) | [Common derivatives](../../claims/Yin_C_G1008_v4.md#trigger) | I checked nonvanishing, the exact orders and the conjugate evaluation argument for (8). |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G1008_v4.md#measure) | I checked (17), both basis changes and every case for the minimal polynomial. |
| [Finding](#finding) | [Hankel intervals](../../claims/Yin_C_G1008_v4.md#interval) | I checked the shifted minors, the leading term and the endpoint conditions in (9). |
| [Finding](#finding) | [Interior interval test](../../claims/Yin_C_G1008_v4.md#limits) | I checked the six-term example, the numerical range and the precise conditional measure implication. |
| [Finding](#finding) | [C1008 v1 conventions](../../claims/Yin_C_G1008_v1.md#statement) | I checked only the common total logarithmic measure convention used by the signed estimate. |
| [Finding](#finding) | [C1008 v1 signed estimate](../../claims/Yin_C_G1008_v1.md#limits) | I checked the conditional estimate for a primitive irreducible power in a nonzero full signed determinant. |
| [Finding](#finding) | [C1008 v1 decision](../../claims/Yin_C_G1008_v1.md#decision-adjugate-calibration) | I checked its selection of the conditional signed argument and the limit on its conclusion. |
| [Finding](#finding) | [R3025](Yin_R_G3025_v1.md#finding) | I checked the earlier independent scope and the reviewed bytes for the v1 signed estimate. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and the natural logarithm in arXiv v1, §1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and circle roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the scope of its boundary argument in the TIFR edition. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the monic integral case with nonzero constant term in version 1.0, §3. |
| [Finding](#finding) | [Kra99](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked §2.1, (2.1)–(2.2) for powers and monic polynomials of successive degrees. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked arXiv 1704.05421v2, Theorem 1.1 for the singleton Gram matrix bound. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for contents and its application after clearing denominators. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem for nonreciprocal algebraic integers and its logarithmic normalization. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the published proof inspection and the disclosed review arrangement. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the coefficient lemma endpoint qualification against the use of the main theorem. |
| [Finding](#finding) | [Kra23](../../literature/pdf/Kra23--arxiv-v5.pdf#page=9) | I checked Proposition 2, (3.3) for the ordered row and column deletions in (18). |
