---
author: Yin
---

# Independent review of a cyclotomic correction with prescribed residues

## Finding

At 2027-01-01T11:53 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1028_v3.md#statement) or any part of the argument of C1028 v3.
I checked the entire working candidate at SHA-256 `DAC2EA003EEA3977966130B29EAF0C50249BED80327F640F27ABF840114F23F6` for Sheng Yin.
I was the delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories withheld.
I then checked the relevant fixed decisions, review evidence and source passages at the scopes below.
I used no development dialogue, author defense or earlier assessment of this candidate.
This finding concerns the intermediate claim, including the example and the limits of the conclusions.
The existence of corrections satisfying (5) along shrinking records remains open.

### The original pair and the height

I used the total natural logarithmic measure with the leading coefficient, all multiplicities and probability arclength.
Removing a power of $X$ permits centered Jensen at zero, and each interior term cancels the corresponding logarithmic radius in the constant term.
Boundary singularities are integrable.
The congruence clears to $pY=PE-CR$ even with negative exponents.
At every root $\alpha$ of $P$ its right side equals $C(\alpha)\alpha P'(\alpha)\ne0$ by separability and the disjointness of torsion and nontorsion roots.
The residue is $\alpha/p$.
Common division removes only cyclotomic factors and units in the Laurent ring.
Primitivity and a common shift therefore give the ordinary pair of joint height $m(D_0)+I(f)=\mu+I(f)$.

Reciprocity makes $W/P$ purely imaginary on the regular circle.
Reflecting the exterior roots in the kernel of C992 v1 gives $\Im(W/P)=-g\Im K$.
For $q=g/p<1/2$, the real part of $1+qK$ is at least one, so its modulus dominates both one and $q\sqrt{1+(\Im K)^2}$.
Jensen on its numerator and denominator gives mean logarithm $\log(1+q)$.
Applying the sum inequality to $A=f+R/(pP)$ and to the reverse difference costs at most $\log 2+\log(3/2)=\log 3$ each way.
This uses the modulus of the entire signed function.

### Preserving the residues and bounding the span

The poles ensure linear independence.
C147 v310 gives one multiplier with $n,\log(2R_0)\ll k$ and $\log(2s)\ll k^2$.
Each entry has measure at most $H$, so (5) of C147 v293 and the support count give a length parameter $1+H\le J\ll k^2$.
Coprimality makes the multiplier integral and removing its content makes $V$ primitive.
The pole is $1/(pt)+O(1)$ in $X=\alpha e^t$.
For row orders $l-1,l$ the leading coefficient ratio is $l\partial^{l-1}U(\alpha)/\partial^lV(\alpha)$, giving exactly (9).

Since $l\mu\le m(V)\le J$, the individual degree bound gives $l\ll J\log^3(3d)$.
The part of each row in a combined block is a union of whole individual blocks, possibly empty.
The separate minimum formula gives orders at least $l-1,l$ on every such block.
Consequently every term involving a derivative of a translating monomial vanishes in (9), including when $l=1$.
With $s\le e^J$, the logarithmic length of the nonzero differentiated list is at most
$$
 J+\log(2pl)+l\log(1+T_1e^J)
 \ll (1+\log C_1)J^2(1+\log p)\log^4(3dJ).
$$
Here the extra logarithm of $1+\log p$ is bounded by $\log p$.
The lower bound for $T_1\mu/d$ has the same factors with $C_1$ replacing $1+\log C_1$, up to absolute constants.
For a nonzero prefix at a cut of size $G>T_1$, the outer and inner radii give a net contribution $-G\mu$ to the log norm.
The unit property covers negative shifts.
The resulting strictly negative bound contradicts integrality of a nonzero norm.
Successive differences give (11), also for a single block or an identically zero list.

The comparison proof of C147 v311 applies to every vector preserving the indicated zero relations.
Its radius is independent of the enlarged cutoff.
The two coordinate rows belong to the comparison list, so subtracting the smaller order gives the correct nonnegative denominator weight.
The old weighted mass is $\mu$, and the identity matrix meets the height restriction since $H\le J$.
In the integer solution the minors are bounded independently of $T_1$.
The particular solution and the number of forbidden hyperplanes grow at most linearly in $T_1$.
With $K$ excluded hyperplanes and $h>0$ free coefficients, at most $K(K+1)^{h-1}$ of the $(K+1)^h$ choices are forbidden.
In full rank the unique solution already works.
Thus (12) simultaneously preserves distinct positions, both coefficient lists and every signed edge difference within a block.
Applying the minimum formula again at the new positions rules out cancellation raising either order.
The translated identities give residue $\alpha/p$ at every original pole.

The span before division is at most $2nR_0\|w_*\|_\infty$, and a common factor adds its own span by additivity at both extremes.
In (13), $\log J=O(\log(2k))$ and $k\log(1+\mu)\ll k^2$.
Expanding $\log(1/\eta)$ and using $k\log B\ll k\log L+k^2+k\log(1/\epsilon)$ gives the claimed $N$ with the single prefactor $d(1+\log p)$.
Also $k\log L\ll k^2+L$, so $\log(2+S_*)\ll(1+\log(1/c_0))B$.
The original simple poles contribute exactly $\mu$, leaving at most $(e^\eta-1)\mu\le2c_0/B^4$ for further nonzero nontorsion factors.
Each such factor has degree at most $S_*$ and costs at least a constant times $(1+\log(1/c_0))^{-3}B^{-3}$, including nonmonic factors and the elementary linear case.
Since $B\ge1$ and $c_0(1+\log(1/c_0))^3\to0$, a single absolute choice excludes them all.

Primitive common division now gives denominator $PC_*$ up to a Laurent unit.
The common factor has order $l-1$ on the orbit, so the numerator $Y_*$ is nonzero there.
The new reduced height is $\mu+I(f_*)$, so its comparison gives the precision in (2).
The preserved residues force $pY_*+C_*R$ to vanish on the whole orbit.
After clearing a monomial, division by monic $P$ gives integral $E_*$ and recovers (1).
The triangle inequality gives the remaining bound in (2).
Bounded span and length give finitely many integer lists after a common shift, and the normalized denominator then fixes the reduced presentation.

### Periods and reduction of the differential

The traces are integral by symmetry and the unit condition.
Their reductions count multiplicities for all integer indices.
The Vandermonde system on the distinct residues is invertible and each $m_z$ on $\Lambda$ is nonzero modulo $p$.
This proves the least common multiple formula and gives a genuine simple pole of $\bar R/\bar P$ at each such $z$.
For $p\nmid a$, separability gives exact order $a$ on $\bar\Phi_a$, and the quotient of the two substitutions by consecutive powers of $p$ gives $\bar\Phi_{ap^h}=\bar\Phi_a^{\varphi(p^h)}$ for $h\ge1$.
Thus distinct orders require distinct factors of $C_*$.
Their degrees give the totient sum, and $d+\deg C_*\le S_*$.

Each required factor divides the sparse $V_*$.
In the minimal rational relation containing its chosen term, normalizing by one root and grouping modulo a prime dividing the generated order gives a polynomial of degree at most that prime minus one with nonzero constant term.
For a prime $q$ occurring to exponent at least two the relative degree is $q$, which is impossible.
For exponent one the minimal polynomial is $\Phi_q$, forcing all $q$ classes to occur.
This also covers coincident roots of unity and gives $ap^h\mid Q_s|e_i-e_0|$ for some other term.
Taking the common product of the nonzero differences charges $Q_s$ once.
At precision $1/2$, $\log(2s)\ll k^2$ and $\log N\ll L+k^2+k\log L$, yielding (4) with an enlarged absolute constant since the period depends only on $P,p$.

I checked (15) by local coefficient extraction in mixed characteristic.
At the unique prime-to-$p$ lift $\xi$ of $z\ne0$, $R/P$ is regular in characteristic zero even if $P(\xi)$ reduces to zero.
Outside $\mathcal B$ the only factors of $C_*$ reducing to zero there come from the exact lift itself.
Writing $C_*=(X-\xi)^j C_1$ leaves $C_1(\xi)$ a unit.
For $j>0$ the residue of $pf_*\,dX/X$ is the coefficient of $(X-\xi)^{j-1}$ in $E_*/(XC_1)$, an integral series because $\xi$ is a unit.
For $j=0$ it is zero.
This commutes with reduction for arbitrary repetitions, including $j\ge p$ and negative Laurent exponents.
In every characteristic the logarithmic derivative of $(X-z)^{m_z}P_1$ has residue $m_z$ at $z$ when $P_1(z)\ne0$.
The regular $d/X$ term leaves the sign $-m_z$ in (15).
This equality uses the image of the integer in the residue field, even in characteristic two or if the characteristic divides that integer.
The detection of every occupied point uses $p>d$.

Each exceptional order costs at least $(p-1)\varphi(a)$ degrees even if several factors reduce onto it.
In the quartic, the two real conjugates of $X+X^{-1}$ give opposite signs for its square minus four, yielding degree four and a real exterior root.
I obtained $(X^2-7X+1)^2$ modulo thirteen, $z^7=1$ with $z\ne1$, and $PE_0-GR=-13X^5(1+X)$.
At one the three residues are $-26/7,-13/7,-1$, summing to $-46/7\equiv-1\pmod{13}$ despite $m_1=0$.
The poles at primitive thirteenth roots persist, so the exclusion in (15) is necessary.

### Coset values and possible denominator zeros

Along the given sequence (2) gives $k=(\log d)^{o(1)}$.
For fixed realized $k$, the logarithmic derivative used for (16) in $u=\log p$ is negative uniformly for $u\ge\log d$, since $L\ge\log d$ and $k=o(\log d)$.
Comparison at the lower endpoint bounds $\log(1+|\mathcal B|)$ by $O(k^2+(1+k)\log\log(3d))$ without restricting $p$.
With $b\ge d/B_d$ we have $T/b\le B_d^2$ and
$$
 n\log Q\ll k^3+k\log\log(3d)+k\log B_d=o(\log d)
$$
for each fixed $\delta>0$.
The cube argument gives $c_1\le q\le Q^n$, so $M\ge d^{1-o(1)}$.
The substitution $Z\mapsto\gamma Z^a$ gives a bijection from $\boldsymbol\mu_M$ onto the chosen coset since $\gcd(a,M)=1$.
Only the values of the monomials on this grid use the short representatives.
The binomial coefficients in the series still use the original exponents, including $e-1$ in the numerator from $dX/X$.

The minimum order $j$ is taken in characteristic zero.
The Vandermonde determinant on distinct integer exponents stays nonzero there even when some exponents agree modulo $p$.
Thus $j<s$ and the earlier coefficients vanish everywhere on that coset.
For $j>0$ where $v_j\ne0$, each inverse-series term with $h$ higher coefficients contributes denominator $v_j^{h+1}$, giving exactly $F_j/v_j^j$ before multiplication by $p$.
The extra common factor $v_j$ in $F,G$ excludes points of higher vanishing order and also works for $j=0$ with $F=0$.
After clearing denominators each product uses at most $j+1\le s$ factors supported in $[-W,W]$.
The support span of each polynomial is at most $D_1=2sW\le bM/(32T\log d)$.

The denominator is nonzero somewhere in characteristic zero, so division by a coefficient of minimum valuation gives integral $\widetilde G$ with nonzero reduction.
It loses at most $D_1$ grid points after a Laurent shift, counting all collisions of its terms.
At least $M-D_1-e_\gamma>D_1$ distinct reduced arguments remain eventually, since $b\le T$ and $e_\gamma\le|\mathcal B|=o(M)$.
On them (15) gives integral values of $\widetilde F$.
A coefficient of negative minimum valuation would produce a nonzero reduction vanishing at every one of these arguments upon rescaling, contradicting the same span bound.
Thus (17) holds there with a separate normalization allowed on each coset.
Zero reduced numerator gives at most $D_1+e_\gamma$ occupied points, and a nonzero one gives at least $M-2D_1-e_\gamma$.
The exceptional points are disjoint across this partition, so the sparse cosets account for at most $b/(32\log d)+|\mathcal B|=o(b)$.

### Counting collisions and exact orders

A fixed degree bound admits only finitely many nonzero integer polynomials below the ceiling $\log 2$ by the coefficient bounds from the root product.
Shrinking strict records therefore have $d\to\infty$.
Minimality excludes a zero root and a proper positive-measure factor, and small measure forces unit constant term.
Smyth's threshold gives reciprocity and inverse pairing gives even degree.
If a power reduced the degree, the norm to the power field would be a unit of lower degree with positive measure at most $\mu$, since the embeddings above each powered value have the same modulus.
This contradicts strictness even in the equality case.

Multiplication by $\bar P'$ modulo $\bar P$ has nullity $d-r$ because $p>d$.
Lifting a basis ending in the kernel gives $d-r$ columns divisible by $p$ in a matrix of determinant equal to the discriminant up to sign and a $p$-adic unit.
Thus $(d-r)\log p\le\log|\operatorname{disc}P|$ and $\Delta\le x$.
The degree condition makes the index $J_M$ in C992 v27 finite and the powered measure $M\mu$.
The squared index identity and the Vandermonde row bound give $2\log J_M\le d\Delta+2M(d-1)\mu$.
Hensel lifting separates the coprime powers of distinct linear factors of $\bar P$.
For each unordered colliding pair the product of powered differences between the two lifted root lists is integral by separate symmetry and reduces to zero, and the original product is a unit.
Thus each such pair contributes at least one full factor of $p$ in the unramified ring.
The remaining individual ratios are integral by the geometric sum and different pairs of lists use disjoint pairs of indices.
Doubling gives exactly the ordered count in (18), including repeated reductions.

The dense cosets contain $(1-o(1))b$ points and each such point has $(1-o(1))M$ other points with equal $M$-th power.
Since $0\le\Delta\le\log d$ and $\mu\gg\log^{-3}(3d)$, $\Delta/M=o(\mu)$.
Division of (18) by $dM$ gives (6), with the smaller $b$ already covered by its first term.
The error estimates are uniform over $T,\omega$ along each sequence in (5) for fixed $\delta$.
They require no common rate in (5) across different sequences.

C933 v233 gives $\Delta\to\infty$, hence $x\to\infty$ and eventually $\log|\operatorname{disc}P|\le d\log d$.
For $p\le d^2$ this gives $r\ge d/(2\log d)$ eventually, and for $p>d^2$ the nullity bound gives $r>d/2$.
Thus both $d/B_d$ and $d\mu/\log p=r\mu/x$ are $o(r)$.
The union estimate and the restriction on $T_0$ follow, including for binomials whose exponents have a $p$-part removed on reduction.

For fixed $D>1$ and $p\le d^D$, (3) at precision $1/2$ gives $\log(N/d)=(\log d)^{o(1)}$.
The prime divisor product bounds $a/\varphi(a)$ by $1+\log a/\log 2$, also for $a=1$.
Thus $a\ll N^2$ and then $a\ll N\log(2N)$, which implies the first part of (7) for each fixed $\rho>0$.
Taking $\rho=\delta=1/2$ makes every order eligible and $\log p/(\mu B_d)\ll_D\log^4(3d)/B_d=o(1)$.
Elements of each exact order form disjoint sets, each bounded by the count on its own grid.
Summing the uniform bound and inverting $2+o(1)$ gives precisely the second part of (7).

For $Y,PC$ every finite-place term vanishes by integrality and primitivity of $PC$.
Disjointness holds at every conjugate of $P$, so (10) of C904 v309 applies at height $H$.
It implies $\log(1/\mu)\le36H-3\log(1+H)+O(1)$, excluding $I(A)=o(\log(1/\mu))$ by (2).
The lower bound for $\mu$ gives only $\log(1/\mu)=O(\log\log d)$ here.
Even fixing $C$, adding $pC$ times an arbitrary integer to $E$ preserves admissibility and translates $A$ by that integer.
On any fixed closed arc of positive length avoiding its poles this makes the positive logarithm uniformly large as the integer tends to infinity.

### Source evidence and scope

I found the source evidence adequate for these uses.
I checked editions, locators, statements and reported proof coverage through the linked local inspections, with direct reading of the retained HTML for The26b.
Den09 supplies the convention and the inspected centered formula of Hay59 justifies the root sum.
The retained checks distinguish the content proof, cyclotomic integrality and rational irreducibility.
The cut estimate and the rational relation are proved locally, with the attribution to Mann checked through Evertse.
I used the recorded statement of Voutier's Corollary 2 for individual primitive minimal polynomials and the description of the complete ring in Bui15.
I checked the two lifting statements directly in the retained The26b HTML.
I did not inspect the original determinant proof, the construction of the ring, the underlying proofs of the lifting statements or Mann's original proof.
I used the fixed proved inputs at their cited interfaces and the existing independent coverage identified below.
I did not repeat the full transitive audits or assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v3.md#origin) | I checked the comparison with the earlier pole model and the least-period argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v3.md#statement) | I checked the normalization, finite bounds (1)–(4) and all quantifiers and hypotheses of (5)–(7). |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G1028_v3.md#poles) | I checked the Laurent cancellation, joint height, residue sign and two-sided circle estimate. |
| [Finding](#finding) | [Sparse rows](../../claims/Yin_C_G1028_v3.md#rows) | I checked the simultaneous estimates in (8) and the factorial ratio in (9). |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the minimum orders, length in (10), unit norm at every cut and divisibility in (11). |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1028_v3.md#move) | I checked the simultaneous class comparison, cutoff dependence, signed translations and span before division. |
| [Finding](#finding) | [Integral pair](../../claims/Yin_C_G1028_v3.md#precision) | I checked the absolute precision, exclusion of extra factors and recovery of the admissible pair. |
| [Finding](#finding) | [Least period](../../claims/Yin_C_G1028_v3.md#period) | I checked all three bounds in (4), including the use of the sparse denominator before division. |
| [Finding](#finding) | [Local differential](../../claims/Yin_C_G1028_v3.md#residue) | I checked (14)–(15) for arbitrary multiplicities and the effect of orders divisible by the characteristic. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G1028_v3.md#example) | I checked the congruence, every residue at one and survival of the primitive thirteenth poles. |
| [Finding](#finding) | [Grid compression](../../claims/Yin_C_G1028_v3.md#cosets) | I checked (16), the simultaneous approximation and the coefficient supports in the local parameter. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_G1028_v3.md#values) | I checked the inverse series, higher orders, normalization after collisions, (17) and both counts. |
| [Finding](#finding) | [Equal powers](../../claims/Yin_C_G1028_v3.md#collisions) | I checked (18), ordered pairs, both prime ranges, uniformity in (6) and its consequences. |
| [Finding](#finding) | [Exact orders](../../claims/Yin_C_G1028_v3.md#orders) | I checked the totient inversion and the disjoint partition giving (7). |
| [Finding](#finding) | [Cost scales](../../claims/Yin_C_G1028_v3.md#limits) | I checked the height over the rationals, the two growth scales and the open existence question. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I used (5) for both entries with the identity matrix and the same multiplier. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the improved box in (8) with integrality and coefficient control retained. |
| [Finding](#finding) | [C147 v311 model](../../claims/Yin_C_G0147_v311.md#statement) | I matched the length parameter, coordinate forms, class masses and height threshold. |
| [Finding](#finding) | [C147 v311 orders](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the separate minimum formula at degree cutoff $d$ for each configuration. |
| [Finding](#finding) | [C147 v311 comparison](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the radius and gcd correction for any vector preserving the short zero relations. |
| [Finding](#finding) | [C147 v311 vector](../../claims/Yin_C_G0147_v311.md#vector) | I checked the minors and hyperplane count for arbitrary positive integer cutoff. |
| [Finding](#finding) | [C147 v312 model](../../claims/Yin_C_G0147_v312.md#statement) | I checked the earlier conclusion about nontorsion poles as context. |
| [Finding](#finding) | [C147 v312 precision](../../claims/Yin_C_G0147_v312.md#precision) | I checked the exclusion argument with the new span bound. |
| [Finding](#finding) | [C345 v250](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the unit norm estimate for a prefix separated from its suffix. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I checked the local rational subsum proof for all ratios and the common product argument. |
| [Finding](#finding) | [C904 v10](../../claims/Yin_C_G0904_v10.md#cosets) | I checked the cube argument and division by the common gcd. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I matched both parts of the joint height for the rational integral pair. |
| [Finding](#finding) | [C904 v309 bound](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the whole orbit condition and the precise height dependence in (10). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strictness, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) with absolute constants for irreducible unit polynomials of small positive measure. |
| [Finding](#finding) | [C933 v233 constants](../../claims/Yin_C_G0933_v233.md#induction) | I checked that the threshold in (1) is independent of degree. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the kernel, imaginary part and boundary mean at $q=g/p$. |
| [Finding](#finding) | [C992 v27 context](../../claims/Yin_C_G0992_v27.md#statement) | I distinguished its periodic representative and cost from the hypotheses here. |
| [Finding](#finding) | [C992 v27 grid](../../claims/Yin_C_G0992_v27.md#grid) | I checked bilateral integral traces and their reduction with multiplicities. |
| [Finding](#finding) | [C992 v27 index](../../claims/Yin_C_G0992_v27.md#collisions) | I checked (8)–(10) for every positive exponent, including repeated residual roots. |
| [Finding](#finding) | [C992 v27 periods](../../claims/Yin_C_G0992_v27.md#period) | I checked the simultaneous approximation and the use of dense cosets for counting. |
| [Finding](#finding) | [C992 v27 example](../../claims/Yin_C_G0992_v27.md#example) | I checked the quartic, the repeated reduction, order seven and the original numerator. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, §1. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the attribution of the deduction from Jensen including the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR edition, Part I, §1.2, (1.2) with the inspected boundary argument. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for content after clearing Laurent shifts. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization and Theorem 7 in the author notes of 12 April 2017. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked rational irreducibility and the degree formula from Theorem 5.10 in the Kea Books edition. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the recorded Corollary 2 of the author manuscript for degree at least two and total measure. |
| [Finding](#finding) | [Len99a](../literature/Len99a/readme.md#yins-inspected-author-copy) | I checked the author copy locator for the statement of Proposition 2.3 on printed page 270. |
| [Finding](#finding) | [Eve99](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the retained account of the attribution after (2.1) and the all-pairs calculation in the published §2 on pages 46–48. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | I used the unramified ring and prime-to-$p$ roots of unity from the journal edition, §1, page 246. |
| [Finding](#finding) | [The26b Theorem 59.32.3](../../literature/pdf/The26b/03QD--20261117.html#03QG) | I checked henselianity for a complete local ring in the retained 17 November 2026 text. |
| [Finding](#finding) | [The26b Theorem 59.32.4](../../literature/pdf/The26b/03QD--20261117.html#03QH) | I checked (1)–(2) for the coprime powers of distinct residual linear factors. |
| [Finding](#finding) | [Smy71 via C933 v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold on page 169 and the exclusions for reciprocity. |
| [Finding](#finding) | [Smy08 via C992 v27](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared Vandermonde estimate in §9, (33). |
| [Finding](#finding) | [Mil22 via C992 v27](../literature/Mil22/readme.md#symmetric) | I checked the coefficient rings for separate symmetry in Theorem 5.36. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I verified coverage of the coefficient bound in C147 v293 for the common multiplier. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I verified coverage of (8) and the retained coefficient assertions of C147 v310. |
| [Finding](#finding) | [R2555](Yin_R_G2555_v1.md#finding) | I verified coverage of the uniform comparisons, minimum orders and integer system of C147 v311. |
| [Finding](#finding) | [R2556](Yin_R_G2556_v1.md#finding) | I verified coverage of the precision argument in C147 v312. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified coverage of strict records and descent in C933 v35. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I verified coverage of the uniform deficit estimate in C933 v233. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I verified coverage of the whole orbit bound in C904 v309. |
| [Finding](#finding) | [R2957](Yin_R_G2957_v1.md#finding) | I verified coverage of the index, local lifting and multiplicity count of C992 v27. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the existing binding for the reflected kernel and Jensen calculation. |
| [Finding](#finding) | [R562 v250](Yin_R_G0562_v250.md#finding) | I checked the binding for the cut estimate in C345 v250. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | I checked the binding for the rational vanishing blocks in C345 v204. |
| [Finding](#finding) | [R562 v1309](Yin_R_G0562_v1309.md#finding) | I checked the binding for the approximation argument in C904 v10. |
