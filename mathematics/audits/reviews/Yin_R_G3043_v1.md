---
author: Yin
---

# Independent review of ternary bases and paired determinants in C1008 v8

## Finding

At 2026-12-31T05:14 UTC I independently reviewed the entire working file [Yin_C_G1008_v8.md](../../claims/Yin_C_G1008_v8.md#statement) for Sheng Yin.
Its SHA-256 was `41A22F724FD1C7F7ACCACDCB4327B3C53A89528EC1A95C39FC6B5EB561A3518E`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the research scope, earlier adoption information and the questions to check.
I formed my initial findings from the candidate and the relevant mathematical sections of C1008 v4 before consulting the v4 decision, R3035 or the source audit findings.
I used no development dialogue, author defense or later candidate.

I found no mathematical gap in the stated intermediate results, including the probability estimates and the direct representation in both directions.
The last probability bound applies to the joint event that both bases exist and a nontorsion zero has the specified order.
Conditioning on existence of both bases could divide this estimate by a very small probability.
The existence of exceptional deterministic pairs remains open here.
This review makes no Task assessment.

### Rank, integrality and the second moment

Every set of at most $s$ columns of $A(x)$ is independent by restricting to the initial rows of the corresponding size and factoring out the nonzero weights.
In particular $\dim\ker A(x)=r$, and the $s$ independent rows of $A(x)$ span $\ker X$ when the rows of $X$ form a ternary basis.
For integral $x$ the falling factorials of orders below $s$ express the derivatives of $F_u$ at one as vanishing moments.
The monic divisor $(z-1)^s$ gives an integral quotient, so any nonzero value $F_u(-1)$ has magnitude at least $2^s$.
If all values vanished, cancellation of the $x_e$ in the description of $\ker X$ would interpolate the alternating signs by a polynomial of degree below $s$.
The nodes $0,\ldots,s$ exist even for $s=L-1$, and the discrepancy in the $s$-th difference is $(-2)^s$.
This proves (1).

For fixed $x$, a proper span of the ternary solutions leaves a real unit vector in the kernel perpendicular to all of them.
Conversely a zero second moment in (5) forces that perpendicularity because every ternary vector has positive mass.
The torus integral selects exactly $A\xi=0$ by integrality, with no limit interchange since the sum over $\xi$ is finite.
The second derivative of the shifted characteristic function is $-4\pi^2\Psi_v$.
The logarithmic second derivative contributes $\tfrac12\sum v_e^2\sec^2(\pi u_e)$ after division by $-4\pi^2$, and the square of the first logarithmic derivative contributes the negative square in (6).
The logarithmic derivatives are used only where every factor of the characteristic function is positive.

### Interpolation across exceptional positions

With $s=\lceil(\log L)^2\rceil$ the integer $b$ tends to infinity and $(L-b)/(b+1)\sim4s\sqrt L$.
The $s$ consecutive rounded values therefore determine $I$ in a nonexceptional interval.
Identity (8) with steps of both signs extends their integrality in both directions indefinitely.
For $q=p_t-I$ the initial error propagates along the interval since $(2^s-1)\eta/H<1/2$ makes $I(e)$ the unique nearest integer at each next position.
For an extension into a new endpoint, each old exceptional index forbids at most one step for each $j$ in (8).
Even at the initial length there are at least $\sqrt L$ available step lengths before exclusions, against at most $sb\le\sqrt L/4$ exclusions.
At an exceptional endpoint one can enlarge the interval while keeping the induction assertion restricted to its nonexceptional positions.

To bound the error at such an endpoint or any other index, the longer direction admits $\lfloor(L-1)/(2s^2)\rfloor$ step lengths for the square nodes.
This dominates $\sqrt L$, and each exceptional index again excludes at most $s$ lengths.
For node $j^2$ the product of the absolute denominator differences is $(s-j)!(s+j)!/(2j^2)$ and the numerator at zero has magnitude $(s!)^2/j^2$.
Thus every absolute interpolation weight is at most two.
The resulting bound $2s\eta/H$ at every index uses a single integer-valued polynomial for the whole phase.

### Uniform positivity and the integral over the remaining phases

For each good phase, $u_e=x_eq(e)$ represents the required residue because $x_eI(e)$ is integral.
The vector $u$ is in the row space of $A(x)$, so the linear term in the tangent sum vanishes for every kernel vector.
The cubic remainder is bounded uniformly on the unit sphere by $\tfrac43\sqrt L(4\pi s\eta)^3=O(s^3L^{-1/10})=o(1)$.
Also $4\pi s\eta\le1/2$ eventually, so (6) is valid there and its parenthesis is at least $1/4$.
On the stated box the polynomial bound $s/(HL^3)$ puts every node below the exceptional threshold, and the sum of the sine squares is at most $4\pi^2s^2L^{-5}$.
This gives a contribution at least $V/8$, with nonnegative integrand on the rest of the good set.

For $d_0\ge1/H$ the geometric sum gives $|D_0|\le1/2$.
For $d_0\le1/H$ the selected differences occur with probability at least $1/8$ and have $|(a-a')d_0|$ between $Hd_0/4$ and $1/2$.
Hence $1-|D_0|^2\ge 2(1/8)(Hd_0/2)^2=H^2d_0^2/16$.
Using $1-|D_0|^2\le2(1-\operatorname{Re}D_0)$ gives (9), including $d_0=0$.

Expanding the square in the original expectation removes at most two factors from each product, only one for a diagonal term.
This bound applies even at zeros of the characteristic function.
The set $\mathcal G$ depends only on the unweighted phases, so at fixed $t$ outside it at least $b-2$ independent remaining factors have mean at most $1-\eta^2/64$.
Consequently the expected integral of $U_x$ there is at most $L^2\exp(-(b-2)\eta^2/64)$.
The exponent in magnitude grows as $L^{1/10}/(256s)$, dominating $\log(16L^2/V)=O((\log L)^5)$.
The single exceptional event in (10) thus has probability tending to zero.
Outside it the lower bound $V/8-V/16$ holds simultaneously for the entire unit sphere of the sampled kernel since $U_x$ is independent of the choice of $v$.

Full span gives $r$ independent ternary rows, also independent over $\mathbb Q$.
Dividing by the weight gcd preserves the kernel, and the lower and upper bounds on the minimum primitive height have $s$-th roots $2L^{-1/s}$ and $2^{1+1/s}$, both tending to two.
A union bound for the two failures suffices for the paired construction.

### Recovering the weights and pairing the determinants

Comparing the coefficient of degree $L-1$ in the interpolation formula gives (11) up to degree $L-2=(r-1)+(s-1)$.
Thus the rows of $R_x$ annihilate $A(x)^{\mathsf T}$ and have rank $r$.
Solving on any invertible $r$-column minor gives the rational invertible change to $X$, and the same reasoning gives the change to $Y$.
Multiplication at each node gives the coefficient $1/(x_ey_eP'(e)^2)$ of $f$.

Conversely every coefficient matrix in the direct representation is nonzero of rank one.
Comparing its column and row lines gives the two scalars with product $c_e$, and the scaled Vandermonde columns give both full ranks.
Multiplication by $T^{-1}$ converts the rational system for the first weight vector to all moments of $\lambda_e w_e$ through degree $L-2$ because the two index ranges add to that entire interval.
It has complex rank $L-1$ and the exhibited null vector has no zero coordinate.
The original rational system has the same rank over $\mathbb Q$ by its minors, so a rational generator exists and is proportional to that vector over $\mathbb C$.
The second system uses $(S^{\mathsf T})^{-1}$ in the same way.
The two constants of proportionality give the same ratio $1/(x_ey_eP'(e)^2c_e)$ at every node, so $f$ is proportional to $h$ even for $r=1$ or $s=1$.

In (12) the two alternating determinants for each ordered subset give the square of its Vandermonde product.
Unique extreme subsets preclude cancellation of either end coefficient.
After clearing the common denominator over $E$, the factor for $I$ becomes
$$
 \mathcal V(I)^2\prod_{e\in J}x_ey_eP'(e)^2
   =\mathcal V(E)^2\mathcal V(J)^2\prod_{e\in J}x_ey_e .
$$
This follows by counting each difference internal to $J$ twice in the product of the absolute derivatives and each cross difference once.
Complementing the exponent sum gives exactly the reversal and nonzero rational constant in (2).
Inversion has nonzero derivative at every point under consideration, and the extra monomial is a unit there.
For $N=L$ the first block elimination of C1008 v4 gives $(-1)^r\det M$ at size $L+r$.
The second block operation multiplies it by $2^{L+r}$ times a nonzero integral sign determinant, fills every zero and doubles the size.

### Degree, height and the two sampling intervals

Rescaling $g$ to its primitive integral representative rescales $H_s$ by a nonzero constant.
Dividing $H_s(g_*)$ by $z^{s(s-1)/2}$ leaves degree $s(L-s)$ by the difference of the two extreme sums.
For $\beta=\alpha^{-1}$ the degree is still $d$, and separability gives exactly $k$ copies of its primitive irreducible polynomial $F$ over $\mathbb Q$.
The monomial removal preserves them since $F(0)\ne0$.
The product of $F^k$ and the primitive part of the remaining factor is primitive, so an overall rational denominator in lowest terms must be one.
This proves $kd\le s(L-s)$ and makes the remaining factor integral.

Each squared Vandermonde product is at most $L^{s(s-1)}$ and the number of subsets is at most $L^s$.
The triangle inequality gives (13) even with coincident sums.
The circle bound and nonnegative total logarithmic measure of the integral cofactor yield $k\,m(F)\le s^2\log L+s\log B$.
For $d\ge2$ the nonzero nontorsion number $\beta$ meets the hypotheses of Vou96 and $m(F)=d\,h(\beta)>2/(\log(3d))^3$.
For $d=1$ the maximum of the absolute values of the coprime numerator and denominator is at least two, so $m(F)\ge\log 2>1/(2(\log 3)^3)$.
The weaker common constant in (3) therefore holds throughout.

In the first pair of intervals $\log B\le\log 4+2s\log 2$ and $d\le sL$, giving the stated eighth power of $\log L$.
For $k\ge L\log L$ the degree bound sharpens to $d\le s/\log L$.
After dividing (3) by $L\log L$ the term independent of $B$ is at most $2s^2(\log(3s))^3/L=o(1)$.
This establishes the necessary divergence in (4).

For a fixed nonzero ternary vector, support of size at most $s$ is excluded by independence of the corresponding columns.
On larger support, conditional on all other weights, an invertible signed Vandermonde system allows at most one tuple of the remaining $s$ weights out of $W^s$ equally likely tuples.
The union bound on the wider side gives at most $3^L/W^s\le2^{-L}$ when $W^s\ge6^L$, and a basis requires a nonzero solution.
Otherwise $B\le C_0^2 W^2$ gives $s\log B\le2s\log C_0+2L\log6$.
At the proposed threshold the sharpened degree bound then gives $k=O_{C_0}((L+s^2\log L)(\log(3s))^3)=o(L\log L)$ uniformly over both widths.
These two cases include equality at the split and intervals on either side of zero.

### Scope and source evidence

The size $2(L+r)$ makes the growth test in S73 equivalent to divergence of $k/(L\log L)$.
In the local coordinate $z=\beta e^t$ the derivative orders $K,\ldots,K-s+1$ for $K\ge s-1$ are distinct.
The leading Wronskian determinant in v4 is nonzero by the falling factorial Vandermonde formula, so subtracting $\binom{s}{2}$ from their sum gives $s(K-s+1)$, including zero for $K=s-1$.
For the interior intervals the four shifted minors in v4 give second difference $-2$ at each positive order, since the leading term for order $k_j>0$ and leading coefficient $a$ is $-k_ja^2t^{2k_j-2}$.
The two zero endpoints determine the quadratic in v4.
The coefficient estimate in v8 requires no lower bound on the order of $g$ itself.

I checked the cited v4 interfaces directly and then compared their scopes with the selected decision and the corresponding bindings of R3035.
The file prefix through the mathematical body of v4 matches the SHA-256 recorded in R3035.
I checked the Vandermonde formula and its divisibility and coefficient proof in Kra99, arXiv v3, §2.1, p. 5, and the ordered deletion identity used in v4 in Kra23, arXiv v5, Proposition 2, p. 9.
I checked Haar probability in Den09, arXiv v1, §1, p. 1, and used the cited Den09 and Hay59 audits for the one-variable deduction.
Dividing out the power of $z$ at zero permits the centered formula at radius one.
The interior corrections cancel the negative logarithms, and boundary zeros have integrable logarithms with zero correction.
The leading coefficient remains in the total measure.
I used the Hun74 inspection of Lemma III.6.11 over $\mathbb Z$ for the content step.
I checked the height convention and Corollary 2 directly in Vou96, arXiv v1, pp. 1 and 4, and accepted the corollary at statement scope.
I did not re-audit the original proofs in Hay59, Hun74 or Vou96.
I found no missing source support for the uses reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1008_v8.md#origin) | I checked the scope of the separate kernel question for consecutive exponents. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v8.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions of the candidate. |
| [Finding](#finding) | [Evaluation at minus one](../../claims/Yin_C_G1008_v8.md#parity) | I checked rank, integral divisibility and the obstruction from alternating signs. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G1008_v8.md#integral) | I checked the span criterion, torus projection and differentiated product. |
| [Finding](#finding) | [Polynomial approximation](../../claims/Yin_C_G1008_v8.md#lifting) | I checked propagation past exceptions and interpolation at square nodes for every index. |
| [Finding](#finding) | [Good phases](../../claims/Yin_C_G1008_v8.md#positive) | I checked uniform orthogonality, the tangent remainder and the positive box integral. |
| [Finding](#finding) | [Remaining phases](../../claims/Yin_C_G1008_v8.md#tail) | I checked the independent weight average, simultaneous probability estimate and primitive height limit. |
| [Finding](#finding) | [Rational weights](../../claims/Yin_C_G1008_v8.md#dual) | I checked both changes of basis and the rational null lines in the converse. |
| [Finding](#finding) | [Complementary determinant](../../claims/Yin_C_G1008_v8.md#pair) | I checked the expansion, nonvanishing, reversal constant and signed realization. |
| [Finding](#finding) | [Height and order](../../claims/Yin_C_G1008_v8.md#height) | I checked integral division, exponent spread, total measure and both degree cases. |
| [Finding](#finding) | [Interval sampling](../../claims/Yin_C_G1008_v8.md#boxes) | I checked the two asymptotic consequences, conditioning on fixed coordinates and the uniform joint probability bound. |
| [Finding](#finding) | [Remaining scope](../../claims/Yin_C_G1008_v8.md#limits) | I checked the growth test, the threshold for inherited orders and coverage of interior intervals. |
| [Finding](#finding) | [C1008 v4 statement](../../claims/Yin_C_G1008_v4.md#statement) | I checked the notation and hypotheses of (5), (7) and (9). |
| [Finding](#finding) | [C1008 v4 signs](../../claims/Yin_C_G1008_v4.md#signs) | I checked both block operations with the given ternary factors. |
| [Finding](#finding) | [C1008 v4 orders](../../claims/Yin_C_G1008_v4.md#orders) | I checked the local coordinate and leading determinant in (12). |
| [Finding](#finding) | [C1008 v4 complement](../../claims/Yin_C_G1008_v4.md#dual) | I checked the weighted orthogonality calculation on the consecutive nodes. |
| [Finding](#finding) | [C1008 v4 common derivatives](../../claims/Yin_C_G1008_v4.md#trigger) | I checked (7) at size $s$ for $g$ at the reciprocal point. |
| [Finding](#finding) | [C1008 v4 intervals](../../claims/Yin_C_G1008_v4.md#interval) | I checked the minor identity and endpoint calculation underlying (9). |
| [Finding](#finding) | [C1008 v4 remaining test](../../claims/Yin_C_G1008_v4.md#limits) | I checked the specialization of the interior interval question to $N=L$. |
| [Finding](#finding) | [C1008 v4 decision](../../claims/Yin_C_G1008_v4.md#decision-tensor-and-wronskian) | I checked the selected support for the invoked v4 results. |
| [Finding](#finding) | [R3035](Yin_R_G3035_v1.md#finding) | I compared the prior independent coverage with the v4 passages used here. |
| [Finding](#finding) | [Kra99 v3](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked (2.1) and the monic specialization of (2.2) on p. 5. |
| [Finding](#finding) | [Kra23 v5](../../literature/pdf/Kra23--arxiv-v5.pdf#page=9) | I checked (3.3) for the last two rows and columns in the v4 interval calculation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in the v1 convention. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the reduction to the centered formula with the leading coefficient retained. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of Part I, §1.2, (1.2) at radius one including circle zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked that Lemma III.6.11 applies to the primitive factors over the integers. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the absolute height normalization and the scope of Corollary 2 for the inverse zero. |
| [Finding](#finding) | [Vou96 v1 definition](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | I verified the measure and degree factor on p. 1. |
| [Finding](#finding) | [Vou96 v1 corollary](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | I verified the strict inequality and parentheses in Corollary 2 on p. 4. |
| [Finding](#finding) | [S73 kernel question](../../strategies/Yin_S_G0073.md#orders) | I checked the stated motivation for testing the two kernels separately. |
| [Finding](#finding) | [S73 growth criterion](../../strategies/Yin_S_G0073.md#mechanism) | I checked the multiplicity scale for the signed determinant as context. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited provenance of the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original class and normalization to delimit the intermediate conclusion. |
