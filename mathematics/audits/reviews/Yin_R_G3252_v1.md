---
author: Yin
---

# Independent review of the product polynomial for two points in a cycle

## Finding

I found no mathematical gap in the full statement and proof of C1024 v1 on the specified inputs.
The height bounds cover repeated positions in (2), and the factor counts use distinct positions as required by (1).
For the sublinear extension the constant may depend on the entire function $k$ as well as $K,\kappa$.
The proof leaves (7) open for proportional correction degrees and supplies no representation of arbitrary integer polynomials.
This finding concerns an intermediate Claim and gives no Task verdict.

I completed this review for Sheng Yin (Yin) at 2027-01-01T09:34 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G1024_v1.md` with SHA-256 `9A48B70F782802768F78820A8FDE27AE5468C62FA3350FDDA448F8DA44307A45`.
The hash identifies the entire candidate file at review time.
I first read the candidate and the relevant mathematical sections of the cited Claims with assessment histories and subsequent text excluded.
I formed my initial findings before consulting any decisions, prior findings or source audits.
I then checked the selected input decisions, the scalar proof following the history in C246, the cited source evidence and the relevant portions of R522, R2177 and R3129.
I used no development discussions or defenses.

### Integral fibers and absolute measure

The leading monomial subtraction in each symmetric coefficient terminates at fixed total degree and introduces no denominators.
The resulting polynomial specializes on the full list of roots, even at a collision.
Since $B^*(0)=1$ and $B,B^*$ are coprime, no root over $u\ne0$ is zero or a pole.
At infinity each product of two roots is $O_B(|u|^{2/(b+1)})=o(|u|^r)$, including a square.
The leading coefficients of both specialized products are therefore one.
Reversal gives $X^nF_u(1/X)=-uF_{1/u}(X)$, so the inverse list with multiplicities gives the corresponding small ratios at zero.
There are $bn$ pairs and each root occurs $2b$ times, giving initial term $(-1)^bu^{2b}$ and reversal multiplier $(-1)^bu^{-rbn-2b}$ for the specialized $D_B$.
After division the degree is $bN$, the constant term is $(-1)^b$ and the reversal sign is $(-1)^b$.
For the squares the initial term is $-u^2$, so division gives degree $N$ and constant term $-1$.
Thus every product in (2) is an algebraic unit.
The roots of $F_u$ are integral by transitivity and each inverse is the product of the other roots divided by the unit $u$.
A coincident value contributes to (1) only at two different positions.
For $X\ne Y$, choosing $z^r=X$ gives $(u/z)^r=Y$ and the two map equations, with the specified rotation and interchange ambiguities.
The proof needs no assertion that every diagonal solution lifts to a fixed point.

The large radius case gives $R^{b+1-2/r}\le1/\kappa$.
The worst ratio $b/(b+1-2/r)$ is $3/2$ at $b=3,r=1$ and the ratio is at most one for $r\ge2$.
The small radius case and inversion give both sides of (4), since $2N/(br)<5$.
Every embedding of the product extends to the triple and the unit norm gives equality of the heights of a unit and its inverse.
Reversal leaves at most $bN/2$ exterior roots with multiplicity.
For an individual nontorsion product the monic irreducible polynomial is noncyclotomic and its degree $d$ exceeds one.
The house bound gives $(\log 2)/(4d)\le C/N$, hence $m(p_u)=(d/N)Nh(u)\ge c_*\log(2)/(4C)$.
Only the factor argument of C1021 is used here, with the present upper and lower bounds.

### Scalar correction and multiplicities

For $B=X^b-3$ the zeros of $B$ and $B^*$ have distinct moduli.
The bound at $R=|X|^b=6$ is $3/19$ and $(R-3)/(1+3R)$ increases thereafter, giving $L=\log(19/3)$ in the stated range.
Reduction in the full ring modulo $3$ gives $X^n\equiv Y^n\equiv u$ and division by $u^2$ gives (8).
The quotient $(u^N-1)/3$ is integral in $\mathbb Q(u)$ since it lies there and is integral over $\mathbb Z$.
In C246 (5) take $\alpha=u$, exponent $N$, prime three and residue one.
At $\beta=u^N$ the nonzero auxiliary $(\beta-1)^9(\beta+1)$ has absolute norm at least $3^{9d}$ for nontorsion $u$.
Maximizing $x^9(1-x)$ at $9/10$ gives the circle maximum $2^{10}3^9/10^5$ for the modulus.
The inside and reversed outside bounds over all $d$ embeddings give $Nh(u)\ge\log(\sqrt{10}/2)$ even if the degree drops on powering.
This calculation is independent of the dyadic numerical input.
For torsion the norm bounds $3^d$ and $2^d$ on a nonzero difference force $u^N=1$.

At any contributing $u_0$ all roots are units, and $3\mid b$ makes $F'_{u_0}(X)\equiv X^{n-1}$ at a prime over three.
The derivative is nonzero, so recursive division by it gives separate formal series at the simple roots.
The series factor the monic polynomial because their differences are units in the series ring.
Implicit differentiation gives $X'\equiv X/u_0$, so the pair derivative reduces to $(r-2)u_0^{r-1}\ne0$ as $3\mid r$.
The normalization by $u^{2b}$ preserves these orders.

For torsion, $qT=1$ in (9) gives $3(T-1)(3(T+1)-x-y)=0$.
The equality $x+y=3(T+1)$ would force $u=-XT=-YT$ for a contributing distinct pair.
Thus $T=1$ and $u^{r-2}=1$, equivalent together to $u^g=1$.
Conversely these two power identities make $X\mapsto u^r/X$ an involution of the simple fiber since $u^{r(b+1)}=u^2$.
An odd list with at most two fixed points has exactly one, leaving $b$ unordered pairs.
For nontorsion $q\ne1$, the coefficient of $x+y$ in (9) is nonzero after subtraction.
The sum and product determine the unordered values, and $X=u(1-3x)/(x(x-3))$ recovers each position uniquely since $x$ can equal neither zero nor three.
This gives the cyclotomic multiplicities and squarefree remainder.
Each remaining irreducible factor contributes at least $c_3\deg(p_u)/N$, and their degrees sum to $b(N-g)$, giving the lower bound in (6).
Inversion gives the upper bound and the cap $C_3/N$ yields the stated exterior count.
For $r=b$, $g\le b-2$ and $N=2b^2+b-2$ give both growth assertions.

### The two controls

For $B=X^b$ each label sum modulo odd $n$ has one diagonal ordered pair and $2b$ off the diagonal.
The product over sums gives $(u^{rn}-u^2)^b$, leaving $(u^N-1)^b$ after normalization.
Integral symmetric specialization commutes with reduction modulo three in the scalar family.
At $b=r=3$ I obtained degree $57$, $g=1$ and the displayed cubic by expanding $(X-1)X^3p(X+1/X)$.
Multiplying the four cross terms for two reciprocal pairs gives $(s_i-s_j)^2$.
The cubic gives $D=3s^2+3s-2=4+12/s$, so the logarithmic derivative $4-24/D$ yields $(15-4s)/(6-s)$ for each vanishing factor's linear coefficient.
I reduced $p',sp',s^2p'$ modulo $p$ and checked the determinant $236$ and the discriminant sign $(-1)^3$.
With $p(2)=4$, $p(6)=236$ and $64p(15/4)=3539$, the quotient at one is $-14156$.
Its positive leading coefficient then gives a real root above one.

### Vanishing sums and uniformity

I checked C904 v271 (2) at the unit inputs needed here.
For distinct conjugates of a unit the nonzero integral difference has absolute norm at least one.
After subtracting both positive logarithms this gives the lower bound $-2h$ in the averaged distance estimate for a quotient of height $h$.
Each base embedding occurs equally often and the whole ordered pair sum is transported.
For relative degree $m\ge2$ the disk reflection and the logarithm series at $t=1-1/m$ bound the squared reflected mean on average by $(2\log m+1)/m+2h$.
Replacing radii by one costs at most $4h$ by the unit norm, and $3\log 2\ge1$ covers $m=1$.
The Gram matrix counts each pair twice and the squared row error costs at most twice the sum of quotient heights.
Projection onto the embedded relation space followed by Cauchy–Schwarz thus gives $12+4=16$ for the height coefficient and $6$ for the degree term in (1).
If all relative degrees were at least $64s^2\log(2s)$ at height threshold $1/(16s^2)$, the rank loss would be at most $(53/64)(1-1/s)<1$.
Merging over a small quotient field preserves minimality, and the deleted ratio is recovered in the tower.
This proves the product bound down to degree one for two terms.

A minimal subsum of $s\le s_0$ occurrences meets the threshold eventually since all pairwise quotient heights are at most twice the maximum input height.
The coefficient field starts at $\mathbb Q$ and no coefficient height enters the descent.
The degree bound is uniform over all subsums, and the coefficient bound $2^d e^d$ for height at most one leaves a finite set of possible ratios.
The ratios therefore have height zero eventually, and all positive powers then belong to the same finite set of units of bounded degree and height.
Repetition of powers proves torsion.
Each minimal subsum therefore has one weight for every additive real weight, including when evaluated monomials coincide.
Vanishing holds separately at every weight even for weights chosen anew at each solution.

If $Nh(u)\to0$ with bounded $b$, condition (3) and coprimality locate every zero strictly inside the prescribed radius and leave finitely many integral $B$.
For fixed $B$ and bounded $r$ the pair and square polynomials give only finitely many products.
For $r\to\infty$ the exponent functions $i+jr$ of the fixed nonzero combined polynomial become distinct after collecting terms.
The heights of the evaluated powers are $O_B((1+r)h(u))=o(1)$ and nontorsion makes every ratio between distinct powers nontorsion, which contradicts the subsum conclusion.

For $b\to\infty$ zero correction forces torsion, and a monomial $A=cX^a$ with $c=\pm1$ gives the common factor $X^{b-a}-c$.
For a prime divisor of $c$ with $|c|\ge2$, reduction again gives $p\mid u^N-1$ in the ring of integers.
An odd prime gives $Nh(u)\ge\log(3/2)$ by the norm comparison.
At the prime two, squaring gives divisibility by four and $2Nh(u)\ge\log 2$.
Both norms are nonzero.
For several terms $b-a>a$ eventually, so the Taylor coefficients through $a$ are exactly those of $-A$.
The strict bound on zeros puts the poles outside the closed disk of radius $K^{-1/b}$, and (3) after inversion gives the bound $1/\kappa$ there.
Circle orthogonality gives (10), where each occupied exponent contributes at least $K^{-2}$.
This bounds the number of terms independently of $b,r,A$.

### Elimination and the two largest weights

Dividing by $X$ and $Y$ gives the two displayed quadratics, with products of roots $-U$ and $-V$ respectively.
In the product of the two evaluations $T^2+L_YZ_iT-VZ_i^2$, the identities $Z_1^2+Z_2^2=L_X^2+2U$ and $Z_1Z_2(Z_1+Z_2)=UL_X$ give the quadratic and linear terms of (11) with the stated negative signs.
This also covers a double root or $X=Y$.
Since $br\le N$, we have $brh(u)\to0$ and $h(u^{2-r(b+1)})\to0$.
The expansion uses boundedly many occurrences of products of bounded length with heights controlled by $brh(u)$, $h(u)+L/b$ and $aL/b$.
All tend to zero uniformly along the sequence.
The argument needs no smallness of $h(Z)$ or $h(W)$.
The comparisons with C904 v276 and v279 accurately describe their independence and small monomial hypotheses.

Clearing denominators would turn a zero image of $u$ in the rational quotient into a torsion relation.
Thus a functional with $\ell(u)=1$ exists, and $XY=u^r$ permits $s=\ell(X)\ge r/2$ after interchange.
For bounded $s/r$ on any subsequence, $3M+O((a+1)r)<4M$ eventually, isolating $T^4$.
Consequently $s/r\to\infty$.
In $L_Y$ the weights $1+(j+1)(s-r)$ increase strictly above all $j(r-s)\le0$.
In $L_X$ the weights $1-(j+1)s$ are negative and all $js$ are nonnegative.
The two possible first losses from $H$ are $(a-a')s$ and $(a-a')(s-r)$.
The latter is strictly smaller, so the first two weights of the product each occur once, with coefficients $-A_a^2$ and $-A_aA_{a'}$.
This includes $a'=0$ and gives $3s+1-2r$ and $2s+1-r$ for $A=X+1$.

I obtained $H+ar$ and $H+2-(a+1)r$ for the two weighted squares and $2-r$ for $UV$.
Hence every term outside the first two expressions has weight at most $2M+H+ar<3M+H$ eventually.
Avoiding a unique maximum forces $H=M$.
Even if the top terms cancel, $H=(2a+1)(s-r)+ar+1$ gives $(a-a')(s-r)<M/2$.
The second largest weight in $-T^3L_XL_Y$ is $4M-(a-a')(s-r)>7M/2$.
Every occurrence outside $T^4$ and $-T^3L_XL_Y$ has weight at most $3M+ar<7M/2$.
This singleton contradicts vanishing at each weight and proves (7) for every fixed admissible $K,\kappa,k$.

### Trinomial, range and source evidence

For the trinomial a common zero would have $X^{b-2}=-1$ and $X^2+X+1=0$, which are incompatible.
The constant coefficients rule out a nonzero monomial shift at any prime, and the distinct interior exponents exclude proportionality.
For $R\ge6$ the bound $R^{1/3}\le R/3$ gives the required ratio $1/5$.
At $u=1$ the derivative $2b-3$ at one is nonzero and $G(-1)=-1$, leaving reciprocal pairs of distinct values with multiplicity.
On the positive branch above $\lambda$ the denominator of the fraction in $-G$ has logarithmic derivative greater than $b-1$ since subtracting $b-1$ gives $(X^b+b-1)/(X^b+X^{b-1}-1)$.
The numerator has logarithmic derivative at most $b-1$, giving the strictly increasing branch and continuous inverse with $X(v)\sim v^{1/(b+1)}$.
On the negative branch the odd case grows as $s^{b+1}$ and the even case has its first pole where the strictly increasing $s^{b-1}(s-1)$ reaches one.
Both intervals start at $v(1)=1$.
At the other end $sX(v(s))=O(v(s)^{2/(b+1)})$ is eventually smaller than $v(s)^r$.
Continuity gives a crossing with $sX>1$, and for odd $r$ the signs give $XY=u^r$ and a real cycle of length two.
For $a\le\rho b$ the chosen $K_\rho$ gives $R^\rho+1\le R/2$ and $R/2\ge(1+2R)/5$.
This verifies the modulus estimate under the initial hypotheses.
The terms $aL/b$ and $ar/M$ explain the sublinear restriction in the height argument.

I found the cited source evidence sufficient at the interfaces used.
Den09 v1 supplies Haar probability and natural logarithms.
After removing zeros at the origin, the centered formula in Hay59 (1.2) cancels the negative interior logarithms and allows logarithmically integrable singularities at circle zeros.
The remaining sum includes $\log|c|$ and counts all multiplicities.
Smy08 v2 (5) gives $h(u)=m(p_u)/d$ for the primitive minimal polynomial, retaining its leading coefficient.
This avoids the normalization error identified in the Den09 audit.
I accept Dim19 v1, Theorem 1 on page 1, at statement and applicability scope through the recorded primary reading in Smy08-U001 and R3129.
I used the cited local source evidence without reopening the original PDFs or auditing the original theorem proofs.
I independently checked the prime-three argument and the unit case of the ratio bound above.
The earlier reviews supply the scope of the existing checks and confer no further coverage here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cycle products](../../claims/Yin_C_G1024_v1.md#origin) | I checked the rotation, interchange and convention for positions in a fiber. |
| [Finding](#finding) | [C1024 v1](../../claims/Yin_C_G1024_v1.md#statement) | I checked the hypotheses, all quantifiers, normalization, factor estimates and examples in (1) through (7). |
| [Finding](#finding) | [Integral fibers](../../claims/Yin_C_G1024_v1.md#fibers) | I checked specialization, both endpoint coefficients, reversal, diagonal solutions, units and cycle lifts. |
| [Finding](#finding) | [Moduli and house](../../claims/Yin_C_G1024_v1.md#house) | I checked the constants in (4), the root count and the degree conversion in (5). |
| [Finding](#finding) | [Scalar bound](../../claims/Yin_C_G1024_v1.md#scalar) | I checked the modulus threshold, congruence in the full integer ring, descent and both norm arguments. |
| [Finding](#finding) | [Pair orders](../../claims/Yin_C_G1024_v1.md#pairs) | I checked the local derivatives, torsion involution, nontorsion uniqueness and the two bounds in (6). |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G1024_v1.md#controls) | I checked the label count, reduction, reciprocal factors, determinant and exterior root. |
| [Finding](#finding) | [Vanishing sums](../../claims/Yin_C_G1024_v1.md#sums) | I checked minimal subsums, uniform degree and finiteness, repeated terms and weight classes. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G1024_v1.md#support) | I checked bounded degrees, arbitrary powers, the monomial cases and the uniform support estimate (10). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1024_v1.md#elimination) | I checked both quadratics, every coefficient of (11) and the uniform heights after elimination. |
| [Finding](#finding) | [Largest weights](../../claims/Yin_C_G1024_v1.md#weights) | I checked existence, the two growth cases, both unique occurrences and the strict inequalities after a tie. |
| [Finding](#finding) | [Trinomial](../../claims/Yin_C_G1024_v1.md#trinomial) | I checked every prime, the fixed product, both real branches and the sign for odd powers. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G1024_v1.md#limits) | I checked the proportional degree modulus estimate and the limits of the height conclusion. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithm convention of arXiv:0905.0604v1, section 1, pages 1–2. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and multiplicities. |
| [Finding](#finding) | [Normalization qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the stated degree correction to the height sentence in Den09. |
| [Finding](#finding) | [Hay59-U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and boundary terms in the TIFR electronic edition, Part I, section 1.2, pages 3–4, (1.2). |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive polynomial convention and the degree factor in arXiv:math/0701397v2, page 323, (5). |
| [Finding](#finding) | [House bound](../literature/Smy08/Yin_U001.md#smy08-house) | I matched the recorded Dim19 hypotheses and the exponent at the degree of the product. |
| [Finding](#finding) | [Dim19, Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I used the recorded statement of arXiv:1912.12545v1 on page 1 through Smy08-U001 and R3129. |
| [Finding](#finding) | [C1021 v1](../../claims/Yin_C_G1021_v1.md#factors) | I checked the individual degree argument at the present height and house bounds. |
| [Finding](#finding) | [C1021 decision](../../claims/Yin_C_G1021_v1.md#decision-cycle-factors) | I confirmed the selection of the individual factor argument at this version. |
| [Finding](#finding) | [C246 v1](../../claims/Yin_C_G0246_v1.md#statement) | I checked the power, unit and scalar residue hypotheses for the exact prime-three branch. |
| [Finding](#finding) | [C246 v1 (5)](../../claims/Yin_C_G0246_v1.md#gim+10-arbitrary-prime-scalar-transfer) | I checked the norm over the original field and the exact degree ten maximum with residue one. |
| [Finding](#finding) | [C246 decision](../../claims/Yin_C_G0246_v1.md#decision-complete-retained-proof-adoption) | I confirmed that the selected proof includes the odd-prime estimate. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I checked the ratio degree bound with rational coefficients and the two-term endpoint. |
| [Finding](#finding) | [Relative phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | I checked the integral difference norm, equal extension counts, reflection and phase cost for units. |
| [Finding](#finding) | [Rank bound](../../claims/Yin_C_G0904_v271.md#rank) | I checked the projection and row estimates giving the coefficients in (1). |
| [Finding](#finding) | [Quotient fields](../../claims/Yin_C_G0904_v271.md#descent) | I checked the strict threshold and the tower of fields for a minimal relation. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selected support for (1) and (2) at this version. |
| [Finding](#finding) | [C904 v276 (1)–(4)](../../claims/Yin_C_G0904_v276.md#statement) | I checked the small monomial and independence requirements for comparison only. |
| [Finding](#finding) | [C904 v279 (13)](../../claims/Yin_C_G0904_v279.md#relative) | I checked that the relative estimate retains those hypotheses for the comparison. |
| [Finding](#finding) | [R522](Yin_R_G0522_v1.md#current-published-transfer-finding) | I checked the self-review scope for C246 v1 at the exact prime-three maximum. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the independent coverage of C904 v271 through the degree descent. |
| [Finding](#finding) | [R3129](Yin_R_G3129_v1.md#finding) | I checked the C1021 factor interface and the recorded direct statement check of Dim19 v1. |
