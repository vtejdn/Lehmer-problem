---
author: Yin
---

# Independent review of the endpoint count and the uniform Mahler measure gap for a constant tail

## Finding

I find both assertions of (2) proved for the stated factor of the signed cyclic product.
For every integer $h\ge4$ and every integer $h\le b\le3h$, the minimal polynomial $Q$ of the least real root greater than one satisfies $m(Q)\ge c_0$ for an absolute $c_0>0$.
For $\mu=m(Q)\le1$ the unweighted count $M$ is at most $Ch$ with an absolute $C$, including orders properly dividing the matching exponents.
I found no unresolved mathematical or source dependency at the interfaces used below.
This finding covers the intermediate claim only and makes no Claim assessment or Task decision.

I completed this review for Sheng Yin under author key `Yin` at 2027-01-01T16:36 UTC.
I was the delegated agent in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1030_v4.md` with bytewise SHA-256 `B2C814C1D69D5608C3962C38A4F29ACBC5DE0AA4B5CBC7E57F1449DBE9130C5D`.
I received the fixed input, objective, scope and requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable decisions, review findings and local source evidence at their actual scopes.

### The factor and the available residues

The entry formula with cyclic indices gives the sign $(-1)^{\sum u_{j-1}u_j}$ in addition to the selected signs.
Complementing the bits changes that exponent by $2h-2\sum u_j$ and preserves the sign product because there are four negative positions.
The extreme words give constant and leading coefficients one and degree $5h^2+hb$.
At one, $T(1)^2=2I$ and $T(-1)^4=-4I$ give trace $-2^{h+1}$, including $h=4$.
Reciprocity and the zero between zero and one give the specified exterior root.
Its monic irreducible factor is integral with unit roots, all nontorsion since one conjugate exceeds one.
The total logarithmic measure is positive and counts all $d$ embeddings.

If $M/h$ is unbounded for $\mu\le1$, choose a sequence on which it tends to infinity.
The bound $6h$ per pair forces both $h$ and $D$ to tend to infinity, whence $d\asymp hD$.
C1030 v2 (C) applies with $J=B_0=1$, including even $b$ and all repetitions.
It gives $D\ll1+\log\log(3h)$, so every fixed power of $D$ is $o(H)$ for $H=\lceil\log^2(3h)\rceil$.
All the subsequent size comparisons hold eventually on this same sequence.

In the edge expansion a nonempty selection of $l$ edges pays $l$ in valuation and removes at most $2l$ binomials.
Thus some binomial has valuation at least $1/2$, a threshold unchanged by switching its sign.
A matching odd exponent gives exactly $x_\alpha$ by the unit derivative at the lift.
This proves the two alternatives of (4), since $q\mid b$ also gives $\nu(1-\alpha^b)\ge x_\alpha$.
The product $Q(X)Q(X^2)$ is squarefree because conjugacy to the square would imply torsion.
Its degree is $3d$, its measure is $2\mu$, and its discriminant contains the squared resultant.
The discriminant inequality therefore bounds the resultant valuation by $O(d\log(3h))$.
A Frobenius lift $\tau$ preserves the valuation and sends $\zeta_\xi$ to $\zeta_\xi^2$.
The indexed pairs $(\alpha,\tau\alpha)$ contribute at least $\sum x_\alpha$.
Separately, when $q\nmid b$ all $m_\xi^2$ pairs above $(\xi,\xi^2)$ contribute at least $1/2$ each, since squaring preserves the multiplicities.
Adding the two estimates only costs an absolute factor.

The roots with $x_\alpha>H$ cost $O(d\log(3h)/H)$.
For $q\le h^{1/3}$ and $q\nmid b$, Cauchy–Schwarz on $O(h^{2/3})$ possible residues gives $O(h^{1/3}\sqrt{d\log(3h)})=o(d)$ roots.
At cutoff one the determinant in C147 v6 has degree $K(K^2-1)/6$, circle bound $K^{K/2}$ and first cyclotomic weight at least $K^2/8$.
Every remaining norm is a positive integer in absolute value.
Using all original embeddings, including coincident powers, gives
$$
 \sup_{1\le n\le6h}\frac{\log R_n}{d}
 \le\frac{4\log K}{K}+\frac{8Kh\mu}{d}.
$$
Taking the upper limit for fixed $K\ge2$ and then increasing $K$ gives zero.
The integers $b,4h-1-b,6h+1-b$ and the first fourteen exponents at each end form a bounded list in this range for large $h$.
Each excluded root contributes at least $1/2$ at one of these norms, removing only $o(d)$ roots.

For $q\nmid b$ only progression entries occur in the weight list.
The block estimate of v2 applies to the factor because truncating first at the lesser of the requested level and the last assigned weight allows subtraction of every omitted root at a cost at most that level.
Each omitted weight pays that full cost.
At the smallest weight this bounds every $x_\alpha$ from below, and above all weights it bounds the assigned sum by the actual sum.
Hence $x_\alpha\le H$ forces a match within $H+1$ positions of an end for the remaining orders.
Two matches within $q/20$ of the ends are excluded by the same-end difference or by $0<6k+4l-5<q$ across ends.
In v3 (5) the two potential leading factors are nonzero since $q\nmid b$, $q>2k$ and $q\mid b+2\sigma k$ would contradict the corresponding offset exclusion.
Thus $x_\alpha=k$ with $15\le k\le H$.
The first weight is $k-1$ and every later weight is at least $q/25$.
A repeated class therefore costs at least $m_\xi q/50$, even when some of its roots were already discarded.
Equation (4) leaves $d-o(d)$ distinct simple residues in $\mathcal R$.

### Nonvanishing after specialization

For the v2 scale bound the contributing classes can each be assigned to one multiple of their order among $1,\ldots,4r$ and the near-end delays.
Truncation at $2r$ charges at least $r$ per counted weight to the assigned norms.
The union of the initial segment of length $r$ with its translates by these multiples has $O(r)$ elements of size at most $7h$ whenever the scale is occupied.
Each required difference occurs at least $r$ times.
The Vandermonde bound over all embeddings thus gives $r^2M_r\log2\ll dr\log(2r)+h\mu r^2$ for the assigned count $M_r$.
For (5), weights in ranges starting below $\sqrt D$ cost $O(h\sqrt D)$ together.
Over larger distinct dyadic ranges the first term after division sums to $O(d\log(2D)/\sqrt D)$.
The second costs $O(h\mu\log D)$ over any $O(\log D)$ ranges.
These estimates are $o(d)$ uniformly in the chosen ranges, so the ranges can depend on the polynomial.

If the specialized nonzero $F$ vanished at $\beta$, removing the common power of two would preserve divisibility by the monic $Q$ over the integers and give a nonzero reduction vanishing on $\mathcal R$.
One representation per occupied exponent suffices even when several triples specialize to that exponent.
For a nonexceptional $n=Ah+c$, the $T_0+1$ fractional parts in $T_0$ intervals give $r=At$ and $v$ as stated, with $rh\equiv-tc$ and $rb\equiv v$ modulo $n$.
The replacement in $\overline F(\gamma Z^r)$ has exponent $ri-tcj+vl$.
Two equal replacements would give $n\mid r(e-e')$, and multiplication by $\gamma^e$ keeps every occupied coefficient nonzero.
A monomial shift therefore gives a nonzero polynomial of degree at most $B$ uniformly in $\gamma$.

The order $n$ is odd, so $\Omega_n$ has $n$ distinct points.
If $g=\gcd(r,n)$, the power map on this group has kernel size and image index both equal to $g$.
Across one translate per image coset there are at most $gB$ zeros in the parameter, and each target zero appears exactly $g$ times.
The bound is $B$ for the entire group, including elements of every proper divisor order.
The sum over at most $2H$ choices is $O(LH^6+Lh/H^3)=o(h)$.

In (8), $\lambda=(e-e')/n$ is nonzero, has size $O(L)$ and has reduced denominator dividing the witness $r$.
For $l=0$ the error $O(LH/h)=o(1/T_0)$ forces $A\lambda=j\ne0$, giving $|c|\le6L$.
Otherwise all fractions $\theta=(A\lambda-j)/l$ have denominator at most $6T_0L$ and lie within $O(LH/h)$ of $b/h$.
Since $L^3HT_0^2=o(h)$, their spacing forces a single value even across opposite ends.
Equation (9) then uses the same $\delta=b-\theta h$ everywhere, and both numerator and denominator are nonzero.

For each of $\delta,\theta$ the fractions added to it are spaced by at least $L^{-2}$ when distinct.
Inside the interval $[-2L,2L]$ at most one fraction gives a distance below $1/(3L^2)$, and the other distances are at most $3L$.
Outside this interval the ratio of extreme distances is at most three.
After discarding zero distances a singleton and one interval of ratio at most $9L^3$ suffice in either case.
Taking quotients costs at most four intervals per $A$ of ratio at most $81L^6$.
Since $|c|/3\le k-1\le|c|/2$, these and the $l=0$ case use $O(\log L)=O(\log D)$ dyadic weight ranges.
Equation (5) discards only $o(d)$ residues there.
Together with the $o(h)$ zeros elsewhere this contradicts the size of $\mathcal R$.
The proof is uniform over all coefficients and supports in (6).

### Congruences at all selected roots

For $D<s\le D^8$ we eventually have $q>100(s+2)$ and $s+D+4<h$ at every selected position.
The separation argument prevents any counted residue from occurring at two positions, and simplicity gives exactly one root above each of the $M$ residues.
For $x_\alpha\ge s$, $\zeta_\xi^n=1$ gives $V\equiv1\bmod 2^s$.
For $x_\alpha<s$ the v3 expansion with $R=s$ forces the already selected position and $x_\alpha=k$.
This split covers roots outside $\mathcal R$ as well.

At $j=k$ the left neighbors reach $2h$ at distance $k$, pass four negative signs and continue through the positive tail.
At $j=h+1-k$ the right neighbors reach $h+1$ at distance $k$ and stop before the negative signs.
All remaining neighbors have the progression arguments $VX^{\pm2l}$ with the indicated direction.
Their reductions differ from one by $q>2s$, and both tail signs reduce to the same value different from one.

In the second valuation case each additional match has distance in positions from either end exceeding $q/20$.
Removing the center and its neighbors removes only $k+s$ progression positions at that end.
The inequality $q/20>k+s+k+1$ and spacing by $q$ leave pairwise disjoint blocks of radius $k+1$ inside the complement.
Multiplication gives $T(a)T(1)T(b')=2T(ab')$, so symmetric collapse at the lift yields $2^{k+1}T(1)$.
Dividing by $\Delta$ at the actual root leaves the constant term of valuation at least one and all terms of original degree at least two of valuation at least $k$.
The reduced linear coefficient has equal rows and row sum equal to the product of the other constant row sums, since the only vanishing row sum is at the center and its derivative is one.
Thus every divided block is integral with nonzero reduced row sum.
The trace remains exactly zero after these scalar divisions.
The product of equal-row matrices has last row vector scaled by the preceding row sums, so the first entry of the last neighbor gives a unit $B_{11}$, also when there were no additional matches.

Left multiplication on a column gives $\phi_t$ on its ratio.
Right multiplication on a row sends $r'$ to $t(1-r')/(1+r')$, giving $\phi_t$ on the transformed ratio.
Both compositions start at one with the furthest neighbor first.
The denominator reduces to $1+\bar t\ne0$, each transformed value belongs to $1+2\mathcal O$, and the ordinary row ratio after each step reduces to $\bar t$.
The reference column and row have unit first entries by the same row sums.
Each side product has determinant of valuation $s$.
Taking determinants with the reference column and row therefore gives both proportionalities modulo $2^s$ for the integral middle product.
The trace divided by $B_{11}$ becomes $1+r+Vw(1-r)$ modulo $2^s$.
Division by the units $1+r,u,w$ gives exactly (13).

### The formal fixed point and support bounds

The factors $1+X^{\pm2l}$ and $1\pm Z$ are invertible after inverting $\Lambda$, and their evaluations are units at every selected root.
For two inputs agreeing through order $a-1$, each neighbor argument and the running series agree modulo $(T')^a$.
Inverting the unit denominators preserves this agreement, and the explicit $T'$ improves it by one order.
The right side of (14) has constant term one and the same improvement, giving existence by coefficient stabilization and uniqueness.
Evaluation at $T'=2$ in the quotient modulo $2^s$ is well defined and gives numerator $-1$.
The actual $V$ and the evaluated fixed point start congruent modulo two, and (13) improves their agreement through precision $s$.
This uses the ideal $2\mathcal O$ even in a ramified field.

The bounds $s(s+1)$ and two for the degrees of $\Lambda$ make the groups $\mathcal A_j$ nested, and multiplication adds their indices.
Cancelling a factor of $\Lambda$ puts $1/(1+t_0)$ and $1-1/(1+t_0)$ in $\mathcal A_1$.
In a product or geometric inverse, $l$ positive degrees with total $a$ cost at most $2a-l$ in the index.
For $(1+t_0U)^{-1}$ at degree $a-1$ the $l$ positive degrees cost $2(a-1)-l$ at most and the explicit denominator factors add $l+1$.
The term with $l=0$ occurs only at $a=1$.
Multiplication by $T'$ now gives the bound $2a-1$ for each transformation, preserved by (14) and every integer power, including negative powers.
Clearing to index $2s$ gives $|i|\le8s^3$ and $0\le l\le4s$ independently of $m$.
Only the constant coefficient in the parameter survives modulo two.
This proves all three assertions in (15) for either choice of series, with at most $4D$ systems fixed before choosing any lifts.

### One coefficient vector for every system

An additive map on a surviving subgroup to $a$ copies of $\mathbb Z/m\mathbb Z$ has kernel index at most $m^a$ by its image size.
Successive indices multiply and the quotient by an intersection embeds in the product of the individual quotients.
The inclusive integer box in (16) has more than $2^B$ elements, so two give a nonzero difference vector with the stated coordinate bound.
Distinct specialized exponents make its polynomial nonzero.
The argument needs no independence of congruences or size bounds for coefficients of $B_m$.

For distinct exponents in (17), $j=Am+r$ gives $Y^j=X^{-cm}Y^rV^m$ at evaluation.
Each substitution agrees with the same unit multiple $\Lambda^{2s}G$ for its roots.
The horizontal displacement is at most $2Ds+8s^3$, the $Y$-degree is below six and the $Z$-degree is at most $5s$.
For $s=D^3$ and $I=s^4$ the $O(Is)$ coefficients per system therefore cost $O(DIs^2)$ bits in total.
Division by $N=(I+1)(s+1)^2$ gives $O(D)$.
The original specialized polynomial satisfies $\log\|F\|_1\ll D$ and $\deg F\le I+4hs\ll hs$.

If two triples collide, $I_0<h$ forces different $l$-coordinates, and subtraction gives (20) with positive $u\le D^3$.
At $s=D^8$ and $I=s^6<h$ the original two-variable box has distinct specialized exponents.
Using $Z^u=X^wY^v$ and Euclidean division of $j+va$ by $A$ gives (21) even for negative $m$ and even $u$.
No extraction of roots is needed.
Imposing even coefficients of $P_t(G_t)$ makes all coefficients of $J_t(G_t)$ even by (15), including after coincidences.
Division by two is additive on that kernel, so each map remains defined on a subgroup of the original coefficient space.
At a corresponding root the congruence before division always has full precision $s$.
Starting with integral $G_s$, equation (22) and the unit $\Lambda$ give $\nu(G_t)\ge s-t$ by descending induction.

At every step $j\le s$ and $l\le5s$, hence $a\le5s$ and $|m|\le1+s+5s|v|$.
The displacement $5sD^{12}+2D(1+s+5sD^3)+8s^3$ is $O(s^3)$.
Accumulation over $s$ steps costs $O(s^4)$, so only $O(I)$ horizontal exponents occur.
The parity test involves at most $Au$ pairs of remaining exponents, giving index at most $2^{O(Iu)}$ per step.
Starting afresh for each system and intersecting in $\mathbb Z^N$ gives index at most $2^{O(DIus)}$.
Now $N=(I+1)(s+1)$, so (16) yields $\log\|F\|_1\ll Du+\log N\ll D^4$ and $\deg F\le I+hs\ll hs$.
In both constructions the chosen vector works simultaneously for the actual valuation choice at every selected root.

### The norm and the uniform gap

In both cases all original indices are at most $D^{60}$.
Nonvanishing applies to the specialized polynomial, and the valuation estimate uses its original coefficients with any common power of two retained.
The absolute norm of $F(\beta)$ over $\mathbb Q(\beta)$ is a positive integer.
The $M$ distinguished roots contribute at least $sM$ to its valuation and the other roots contribute nonnegatively.
At every complex embedding the coefficient sum costs $\log\|F\|_1$ and the degree costs at most $\deg F$ times the positive logarithm of the root modulus.
Consequently
$$
 sM\log2\le\log R\le d\log\|F\|_1+\mu\deg F.
$$
After division by $s$ the two upper bounds for $M$ are $O(h\mu+d/D^2)$ and $O(h\mu+d/D^4)$.
Both are $O(h)$ on the putative sequence independently of how the cases alternate.
This contradiction proves the absolute bound for all inputs with $\mu\le1$, and $15E\le M$ includes the empty sums.

I checked the separate hypotheses and conclusions of C1030 v3 used to finish the proof.
For loss of degree at any positive power, the real relative norm gives the relative polynomial $X^e-\beta^e$, so every prime dividing $e$ supplies a full orbit of rotations.
If $2\mid e$, opposite roots contradict simplicity on the large set of residues.
For an odd prime divisor $p$ at most one residue per orbit has order prime to $p$, and $p>2(H+1)$ would allow at most two endpoint positions for all the others.
For the remaining odd primes the three rotated residues have a common order divisor exceeding $10(H+1)$ and hence the same matching position.
In the rotation test the coefficients at $0,2,4$ span for $G$ and those at $0,2,10$ for $G^{-1}$ work at three, with $0,2,6$ for larger primes.
The cases $c=0$ and $c+k=0$ force a fixed proper span for one of the vectors.
In the remaining cases a generically consistent singular system would put $G$ in the span of $\chi_0,\chi_{c+k}$.
For a nonsingular system an identity $V_*=Uz$ with $v(z)>10-k$ would put the coefficients of $G^{-1}$ through degree ten in the span of $\chi_0,\chi_c$.
Otherwise $\min(v(1/z),k)\ge5$ puts the coefficients of $G$ through degree four in the span of $\chi_{-c},\chi_k$.
The two characters are independent, preventing simultaneous cancellation even at equal orders.
Each contradiction leaves a nonzero polynomial condition of degree $O(k^2)$ after clearing denominators.
The resulting $O(H^3)$ bound contradicts $d-o(d)$ simultaneous triples.
Thus v3 (A) bounds $d/h$ for $\mu\le1$ uniformly in the power.
The annulus and the original-degree unit bound give $1/10\le d\sum_\alpha\log^2|\alpha|\le 2d\mu\log6/h$, proving the gap in this case.

When every positive power preserves degree, the fourth and eighth power lists are simple disjoint orbits by their different maximum moduli.
The square root in v3 is nonrational and integral by successive squaring congruences modulo two, four and eight.
The block congruence modulo eight follows by dividing the product difference by a coefficient of least valuation and reducing modulo the full power $(1-\eta X)^{m_\eta}$ for each class.
The other blocks are coprime to this power and the divided difference has degree at most $m_\eta$ and zero constant term.
The square root coefficient loss is at most two per positive-degree factor, paid by $\max(3,j\delta_\eta)-2\ge j\delta_\eta/3$.
Thus the approximating degrees are at most $6sS$ with one contribution per distinct residue.
After diagonalization, rows with valuation below $s$ yield an invertible minor of the approximation over the extension field.
Summing the complementary counts gives the coefficient $1/(12S)$ in the quadratic determinant valuation bound.
The first nonzero moment against a monic orthogonal polynomial yields a nonzero antidiagonal block and hence arbitrarily large nonzero shifted determinants.

The same shifts arise from the contour integrals with $z^j f(1/z)$.
The common disk comparison uses regular slit boundaries and harmonic differences extending across infinity.
One slit of logarithmic length $v$ contributes at most $2\log\cosh(v/2)\le v^2/4$.
The two powered lists therefore cost at most $20\mu\log6/h$ in logarithmic capacity, with no reciprocity assumption on $Q$.
Taking the determinant limit at fixed contour before decreasing its exterior radius to one gives $\log2/(12S)\le20\mu\log6/h$ along the nonzero integer subsequence.
For v3 (D), the classes with minimum above $D$ cost at most $d/D\le h$.
Writing $b=2^e b_0$ with $b_0$ odd, the classes with $q\mid b$ cost at most $2^{e+1}b_0=2b$ by the valuation threshold under squaring.
The other exceptions cost $O(h)$, including repeated classes by (4) and the large second weight.
The remaining minima give the terms counted in $E$, and $S\le2b+2d$ covers bounded $h$.
Thus $h\log2/(240\mu\log6)\le S\le E+O(h)\ll h$.
Together with the degree-loss case and $\mu>1$ this gives an absolute positive lower bound.
The claim supplies no reduction from unrestricted integer polynomials or from variable tails to this family.

### Source evidence and limits

I checked the cited local source records and the fixed input selections at the scopes below.
Den09 v1, §1, pages 1–2 supplies natural logarithms and Haar probability.
The displayed root sum is the local deduction from Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2).
Removing a monomial at zero preserves the integral, interior Jensen terms cancel the negative logarithms and boundary zeros have integrable logarithms.
The leading coefficient and multiplicities remain, with no division by the degree.
This uses the centered formula and boundary argument identified by the audit despite the malformed electronic Theorem 1 display.
The questioned height sentence in Den09 plays no role.

The26b U001 covers the 15 October 2026 Stacks Project snapshot, Lemma 15.114.4, Tag 09ED, including its short proof.
Over $\mathbb Z_{(2)}$ the finite Galois field containing the roots and lifts has a finite separable residue extension, so surjectivity supplies the required lift even at a ramified prime.
The cited inspection leaves the ancestor proofs outside its scope.
I accept this statement and the classical capacity identities at their recorded scopes.
The discriminant estimate uses Smy08 (33) with its elementary determinant argument.
The nonreciprocal endpoint of C855 uses Smy08 (15) at statement level.
BR10 and Hun74 supply conventions for the formal shifted matrix and invariant factors.

The mathematical text of v3 before its assessment history, normalized to one final LF, has SHA-256 `333351FB0B6C4940E8AE38346D2B4B86AFE8BDB2D798AC3EED0663BA4E44445F`, matching R3355 and R3358.
I used their evidence for the unchanged v3 interfaces, including the Dim19 v1 and BNZ22 v3 passages at their recorded scope.
The extra squaring, repeated-block estimates and extension-field comparison are local to v3.
I checked the matrix identity in the present v1 and the radical and rank arguments in v3 directly, with no transfer across the earlier v1 or C858 digest differences discussed in R3358.
R1255 covers the original-field norm convention.
C904 v47 supplies the idea of counting coefficient vectors in cosets, and v4 proves both index estimates afresh.
I used the local records without a new audit of the external originals or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1030_v4.md#origin) | I checked the passage from the weighted criterion to an unweighted count for a constant tail. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v4.md#statement) | I checked all parameters, the factor, the dyadic order conditions, the total measure and both quantifiers in (2). |
| [Finding](#finding) | [Simple residues](../../claims/Yin_C_G1030_v4.md#residues) | I checked (3) and (4), the uniform exclusions and the count through the longer interval. |
| [Finding](#finding) | [Weight ranges](../../claims/Yin_C_G1030_v4.md#ranges) | I checked (5) for arbitrary collections of the stated size, including choices depending on the support. |
| [Finding](#finding) | [Power substitution](../../claims/Yin_C_G1030_v4.md#nonvanishing) | I checked primitive reduction of the coefficients, the compressed degree and the kernel count on all cosets in (7). |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G1030_v4.md#exceptions) | I checked both cases of (8), the common rational value and the dyadic covering from (9). |
| [Finding](#finding) | [Neighbors](../../claims/Yin_C_G1030_v4.md#neighbors) | I checked the two valuation cases, the cyclic directions and the four negative signs in (10) and (11). |
| [Finding](#finding) | [Additional matches](../../claims/Yin_C_G1030_v4.md#complement) | I checked block spacing, scalar division, the linear coefficient and the unit entry of the normalized product. |
| [Finding](#finding) | [Row and column ratios](../../claims/Yin_C_G1030_v4.md#ratios) | I checked the order in (12), determinant precision, unit denominators and the sign in (13). |
| [Finding](#finding) | [Common series](../../claims/Yin_C_G1030_v4.md#precision) | I checked (14), specialization modulo powers of two and the uniform Laurent supports in (15) for all integer powers. |
| [Finding](#finding) | [Coefficient counting](../../claims/Yin_C_G1030_v4.md#index) | I checked the kernel and intersection indices, the strict box count and (16). |
| [Finding](#finding) | [Distinct exponents](../../claims/Yin_C_G1030_v4.md#distinct) | I checked the system count, coefficient supports and simultaneous estimates in (17) through (19). |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G1030_v4.md#relation) | I checked (20) through (23), including negative quotients, parity on successive subgroups and cumulative displacement. |
| [Finding](#finding) | [Original norm](../../claims/Yin_C_G1030_v4.md#norm) | I checked nonvanishing, all embeddings, the retained coefficients and both bounds from (24). |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G1030_v4.md#limits) | I checked the separate power hypotheses, the empty ranges, the large measure case and the restricted conclusion. |
| [Finding](#finding) | [C1030 v1 product](../../claims/Yin_C_G1030_v1.md#statement) | I matched the full progression and identical remaining delays with the signed product definition. |
| [Finding](#finding) | [C1030 v1 words](../../claims/Yin_C_G1030_v1.md#words) | I checked the cyclic adjacency sign and its behavior under complementation. |
| [Finding](#finding) | [C1030 v1 identity](../../claims/Yin_C_G1030_v1.md#evaluation) | I checked the matrix multiplication and its iteration at every matching center. |
| [Finding](#finding) | [C1030 v2 degree](../../claims/Yin_C_G1030_v2.md#statement) | I checked (C) for one progression and one repeated delay without a parity restriction. |
| [Finding](#finding) | [C1030 v2 annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked the invariant slope disk and the conversion of the square sum in (2). |
| [Finding](#finding) | [C1030 v2 weights](../../claims/Yin_C_G1030_v2.md#weights) | I checked the sorted list (4) and multiplicity assignment when the order misses the tail. |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked (5) by restricting the block estimate to the selected factor at the last assigned weight. |
| [Finding](#finding) | [C1030 v2 resultant](../../claims/Yin_C_G1030_v2.md#total) | I checked the squarefree product and discriminant estimate used for the valuation sum. |
| [Finding](#finding) | [C1030 v2 scale](../../claims/Yin_C_G1030_v2.md#scale) | I checked the difference counts and the two terms in (10) with one progression. |
| [Finding](#finding) | [C1030 v2 summation](../../claims/Yin_C_G1030_v2.md#sum) | I checked the low and high cutoffs and the number of intermediate scales entering (C). |
| [Finding](#finding) | [C1030 v2 tail](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked the edge threshold and absorption of the single tail norm in the degree estimate. |
| [Finding](#finding) | [C1030 v3 criterion](../../claims/Yin_C_G1030_v3.md#statement) | I matched the counts, the minimum per distinct residue and the separate assumptions of (A), (C) and (D). |
| [Finding](#finding) | [C1030 v3 inputs](../../claims/Yin_C_G1030_v3.md#inputs) | I checked the polynomial, the original-degree lower bound (1) and the alternatives in (2). |
| [Finding](#finding) | [C1030 v3 valuations](../../claims/Yin_C_G1030_v3.md#budget) | I checked both counts in (3) against the same resultant valuation. |
| [Finding](#finding) | [C1030 v3 endpoints](../../claims/Yin_C_G1030_v3.md#ends) | I checked (4) through (6) at the long cutoff and at the precision of the selected roots. |
| [Finding](#finding) | [C1030 v3 rotation estimate](../../claims/Yin_C_G1030_v3.md#rotations) | I checked the coefficient tests and uniform solution count used for varying prime rotations. |
| [Finding](#finding) | [C1030 v3 powers](../../claims/Yin_C_G1030_v3.md#powers) | I checked the simple residue extraction and the arbitrary power-loss implication. |
| [Finding](#finding) | [C1030 v3 radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked disjoint powered lists, integral coefficients and nonrationality. |
| [Finding](#finding) | [C1030 v3 residue blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked the congruence with multiplicities and the degree bound per distinct residue in (9). |
| [Finding](#finding) | [C1030 v3 determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the rank comparison over the extension, (10) and the nonzero subsequence. |
| [Finding](#finding) | [C1030 v3 contour](../../claims/Yin_C_G1030_v3.md#complex) | I checked the common disk, the shifted integral and the fixed-input limit giving (C). |
| [Finding](#finding) | [C1030 v3 reciprocal sum](../../claims/Yin_C_G1030_v3.md#harmonic) | I checked (D) for even delays, repeated residues, proper divisors and bounded parameters. |
| [Finding](#finding) | [C1030 v3 decision](../../claims/Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | I checked the selected statements and review coverage used in the final implication. |
| [Finding](#finding) | [C147 v6 norms](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked (1) at order cutoff one for all positive powers through six times the progression length. |
| [Finding](#finding) | [C904 v47 method](../../claims/Yin_C_G0904_v47.md#auxiliary) | I checked the coset counting precedent and the need for distinct specialized exponents. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the nontorsion unit hypothesis and the universal square norm at the original degree. |
| [Finding](#finding) | [C855 v2 unit norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding multiplicities and the degree descent in (SC17) through (SC20). |
| [Finding](#finding) | [C855 v2 geometric argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked the single slit, the common disk, the shifted contour and the reciprocal endpoint estimate. |
| [Finding](#finding) | [C855 v2 source scope](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the accepted capacity conventions from Dim19 v1 and the nonreciprocal input. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked its C147 v6 binding for the determinant weights and original-field multiplicities. |
| [Finding](#finding) | [R3355](Yin_R_G3355_v1.md#finding) | I checked the v3 digest, bindings and evidence for the repeated blocks, shifted determinants and final criterion. |
| [Finding](#finding) | [R3358](Yin_R_G3358_v1.md#finding) | I checked the v3 digest, bindings, power cases, capacity estimate and qualifications on earlier evidence. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in the v1 preprint, section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction retaining the leading coefficient and all roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the scope of the TIFR centered formula (1.2) and the boundary-zero argument. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the hypotheses and proof-inspection limits of Tag 09ED for a ramified or unramified dyadic place. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the determinant proof of (33) at the degree and measure in the resultant bound. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the statement-level use of (15) at the nonreciprocal unit endpoint in C855. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I checked the formal one-letter matrix convention applied to the shifted coefficients in v3. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention over a commutative principal ideal domain in v3. |
