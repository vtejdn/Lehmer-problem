---
author: Yin
---

# Independent review of the degree bound for signed corrections at one prime

## Finding

At 2027-01-01T12:04 UTC I found **no mathematical gap** in the full [statement and proof of C1028 v5](../../claims/Yin_C_G1028_v5.md#statement), including (1)–(4) and the application to shrinking strict records.
I reviewed the entire working file with SHA-256 `E23C22B126F948945816F39285245544514084AA5FF0C9A282034384477278BC`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed input, objective, requested checks and startup facts without proposer dialogue or defenses.
I formed my first findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the input decisions, pertinent review findings and bindings, local source evidence and the detailed norm calculation in C231 v1 that follows its assessment history.
This finding covers the intermediate Claim alone.

### Normalization and the original cost

Den09 gives the natural logarithm and Haar probability convention.
After removing a monomial at zero, Hay59 (1.2) adds the interior zero corrections to the logarithm of the absolute constant term.
This leaves the full logarithm of the absolute leading coefficient and the exterior root contributions with multiplicity.
Boundary singularities of logarithms of rational functions are integrable, so omitting finitely many poles in $I$ is harmless.

Reciprocity in odd degree would force a root at $-1$, impossible by irreducibility and $d\ge2$.
Thus $d=2g$ as required in v1 and v3.
Both $\bar P$ and $\bar C$ are nonzero, including for a signed empty product, so the coefficient congruence is precisely the rational identity in those inputs.
For $Y=(PE-CR)/p$ we have integral Laurent coefficients and $pY(\alpha)=\alpha P'(\alpha)C(\alpha)\ne0$ at every conjugate.
Here the roots are simple nonzero units and positive measure excludes any torsion root by irreducibility.
The roots of $P$ are therefore all the nonzero nontorsion poles of $f=Y/(PC)$, each simple.
The primitive denominator gives joint maximum one at every finite prime, and the circle maximum gives $H=m(PC)+I(f)=\mu+I(f)$.
Cancelling common cyclotomic factors and shifting both rows leave that height unchanged.

In the reflected kernel calculation of C992 v1, $XP'/P-g$ is purely imaginary on the regular circle with modulus $g|\Im K|$.
For $q=g/p<1/2$ this gives
\[
 \max(1,|R/(pP)|)^2\le 1+q^2(\Im K)^2\le |1+qK|^2 .
\]
The real part of $K$ is positive in the disk and nonnegative on the regular boundary.
The numerator and denominator of the reduced $1+qK$ are zero-free in the disk, giving logarithmic mean $\log(1+q)$ since $K(0)=1$.
Thus $I(f)\le h+\log 2+\log(3/2)$ and $k=e^{4H}\le 3^4e^4e^{4h}$.
This uses the original signed quotient and $\mu\le1$.

### One integral denominator

At precision $1/2$ the simultaneous bounds of v3 use this same $k$.
The coprime ordinary pair has nonconstant quotient and height $H$ in the identity basis.
C147 v310 (8) gives $n,\log(2R_0)\ll k$ and logarithmic support count $O(k^2)$.
For the same multiplier, C147 v293 (5) bounds each coefficient by $O((1+2H)e^{3H})$ since each entry has measure at most $H$.
Integrality follows from coprimality, and removing the multiplier content can only decrease the lengths.

I checked why the span and coefficient bounds in v3 apply simultaneously before division.
For denominator order $l$ at $\alpha$, the leading term $1/(pt)$ in the coordinate $X=\alpha e^t$ gives the factor $pl$ relating Euler derivatives of orders $l$ and $l-1$.
The cutoff $T_1=\lceil C_1dJ^2(1+\log p)\log^7(3dJ)\rceil$ in v3 dominates the order cutoff for both rows.
Merging their blocks preserves each minimum order since the sum has that order.
The differentiated block lengths have logarithm at most $J+\log(2pl)+l\log(1+T_1e^J)$.
Using $l\mu\le J$ and $\mu\gg\log^{-3}(3d)$ bounds this by $O((1+\log C_1)J^2(1+\log p)\log^4(3dJ))$, strictly less than $T_1\mu/d$ for one large absolute $C_1$.
The prefix norm argument therefore gives the derivative identity separately on every block.
Preserving the short signed differences moves each block by one common shift, and applying the minimum formula again preserves the leading orders.
The new exponents stay distinct, so the coefficient lists and denominator primitivity survive.

The integer substitution bound is linear in $T_1$ because the minors are independent of the cutoff and the number of excluded hyperplanes is at most $(2T_1+1)(1+2\lceil R_1\rceil)^n$.
At precision $1/2$ the precision parameter in v3 has reciprocal $O((1+\mu)(L+k^2+k\log 2)^4)$ with the small absolute constant fixed.
In the logarithm of the span, (13) of v3 therefore costs at most $\log(d(1+\log p))+O(k^2+k\log(2L))$.
In particular the exponent of $1+\log p$ outside the logarithmic factor in $N$ is one.
The old orbit already contributes $\mu$ after common division.
The mass left for any further nontorsion factor is $O(c_0/B^4)$ in the notation of v3, below the individual lower bound of order $((1+\log(1/c_0))B)^{-3}$ for sufficiently small $c_0$.
This also covers degree one by the elementary $\log 2$ bound.
Primitive division then gives $V_*=D_*PC_*$ integrally up to a Laurent unit.
The preserved residues make $(pY_*+C_*R)/P$ integral by monic division, so the new pair is admissible at the same prime.

The number $s$ counts the distinct occupied exponents of $V_*$ itself.
A monomial cannot vanish at $\alpha$, and each nonzero integer coefficient costs at least one in length.
Hence $2\le s\le e^J$ with $1\le J\ll k^2$ and the box of (5) survives intact.
In v1 (3) the whole pole class has weight one over $\mathbb Q$.
The bound $Z\ll e^{12H}$ in C904 v309 and the decreasing ratio $\log(2+Z)/Z$ in C147 v303 give the factor $(1+H)^3 e^{-36H}$ after cubing.
Thus the estimate at the original $H$ gives $\mu^{-1}\ll e^{36H}/(1+H)^3$.
Consequently $W\ge1$ and $\log W\le\log s+\log J+36H+O(1)=O(k^2)$.

### The cover and multiplicities

For $z\in\Lambda$ of multiplicity $m_z$, the principal coefficient of $d-X\bar P'/\bar P$ at $z$ is $-zm_z\ne0$ since $z\ne0$ and $1\le m_z\le d<p$.
Thus $\bar C_*(z)=0$ even when the original reduction has repeated roots.
For $a$ prime to $p$, separability of $X^a-1$ and $\bar\Phi_{ap^j}=\bar\Phi_a^{\varphi(p^j)}$ for $j\ge1$ identify a characteristic-zero factor of $C_*$ above each occupied order $a$.
The same factor divides $V_*$.

At a primitive root of that factor the minimal vanishing part containing the fixed exponent $b_1$ contains a second index.
After normalization, for a prime power $\ell^u$ exactly dividing the group order $r$ of the ratios, grouping modulo the subgroup of order $r/\ell$ gives a polynomial of degree at most $\ell-1$ with nonzero constant coefficient by minimality.
The relative cyclotomic degree is $\ell$ for $u>1$, which is impossible.
For $u=1$ the polynomial is a nonzero multiple of $\Phi_\ell$ of the same degree, requiring all $\ell$ classes and hence $\ell\le s$.
This also treats coincident values, with $r=1$ immediate.
Thus $a\mid Q_s|b_i-b_1|$ for some $i>1$.
Removing every factor $p$ preserves that divisibility.
All differences used are nonzero and at most $N$ in absolute value, so (7) uses at most $s-1$ groups of orders at most $Q_sN$.
Using the product to bound a common multiple would replace $\log N$ by $(s-1)\log N$ in this estimate.

For the minimal subsum $F$ at $\alpha$, no proper nonempty subsum can vanish at any conjugate.
At a gap of length $G$ the shifted upper part has modulus at most $e^J|\gamma|^{-G}$ at exterior conjugates and at most $e^J$ elsewhere.
Its nonzero integral norm gives $G\mu\le dJ$, so the width is at most $dW$.
This gives degree at most $K=\lfloor dW/p\rfloor\le W$ in each coefficient polynomial in $X^p$.

If $K\ge d$, then $d\le W$.
If the strict prime inequality fails, then
\[
 x<\log p\le(2K+1)(\log(2K+1)+K\log2+J)\le\exp(O(k^2)).
\]
This covers equality at the determinant threshold.
In the remaining case $K<d$ and the primitive common divisor cannot vanish at $\alpha^p$ by the full power degree.
After division the integral quotients have length at most $2^Ke^J$ by the root formula.
Their rational Bézout identity uses shifts through $K$ by reduction modulo one nonconstant quotient, with a constant quotient sufficient by itself when present.
Clearing a nonsingular coefficient minor of size at most $2K+1$ gives a constant nonzero modulo $p$ by the strict factorial bound, including $K=0$.
Thus the quotients have no common zero after reduction.
For $u$ occupied residue classes, multiplicity at least $u$ would annihilate the Euler derivatives of orders zero through $u-1$ of the divided relation.
The residue indices give an invertible Vandermonde matrix and $z\ne0$, forcing the forbidden common zero at $z^p$.
Consequently $|\Lambda|\ge d/(s-1)$.
Even with overlaps, some group in (7) has $b\ge d/(s-1)^2\ge d/s^2$.

### Approximation and the exceptional cosets

The exponents of $F$ after shifting are differences of occupied positions, so they have representatives $v_j$ with $\|v_j\|_1\le 2nR_0$.
For $D=2nR_0B$, the $D^n+1$ indices in the box argument give $1\le a\le D^n$ with all coordinate errors at most $1/D$.
Taking the dot products gives errors at most $1/B$ for every exponent simultaneously.
Write $c=\gcd(a,T)$ and $M=T/c$.
If $M\le W$, then $b\le T\le aW$, including $T=1$ or $T\mid a$.

For $M>W$, powering by $a/c$ permutes $U_M$ and gives representatives modulo $M$ in $[-M/B,M/B]$.
Each nonzero collected Laurent polynomial has at most $2M/B$ zeros after a shift, so summing over at most $c$ cosets gives at most $2T/B$ points.
On every remaining coset the zero coefficient selects the same integral subsum $A$ with $M\mid e_j$.
It contains the constant term and its reduction vanishes throughout each such coset.
If $A=F$, the polynomial in $X^M$ would give a relation of degree at most $dW/M<d$ at $\alpha^M$, contradicting the second use of full power degree.
Thus $A$ is proper and has nonzero norm by minimality.

For $b_0$ distinct selected roots on these exceptional cosets, the multiplication map for $A$ modulo $\bar P$ has nullity at least $\deg\gcd(\bar P,\bar A)\ge b_0$.
Lifting a basis extending a kernel basis produces at least $b_0$ columns divisible by $p$ with change of determinant prime to $p$.
The integer determinant therefore has absolute value at least $p^{b_0}$, even if $\bar A=0$.
The conjugate product gives $b_0\log p\le dJ+dW\mu=sdJ$.
This single charge across all exceptional cosets proves (9).

### Uniform estimates and scope

When $\log p\le4s^3J$, we have $x<\log p\le\exp(O(k^2))$.
Otherwise $B=\lceil8s^2\max(1,T/d)\rceil$ gives $2T/B\le d/(4s^2)$ and $sdJ/\log p<d/(4s^2)$.
The second entry of (9) is then strictly below (8), leaving $x\le2\log s+\log W+n\log(2nR_0B)$.
Rounding costs an absolute factor since $B\le9s^2\max(1,T/d)$.
Using $N/d\ge1$, $\log Q_s\le s\log(2s)$ and $L=x+y+\log3-1$ gives
\[
 \log B\le O(1)+2\log s+s\log(2s)+y-1+c_0k^2+c_0k\log(2L).
\]
Here $c_0$ is the span constant of v5.
Multiplying by $n\ll k$ and using $\log(2R_0)\ll k$ yields $x\le\exp(O(k^2))+O(ky)+O(k^2\log(2+x+y))$.
The last logarithm is bounded by the sum of the two separate logarithms.
For any fixed coefficient, the square root bounds and completion of squares absorb their contributions into $x/2+O(k^4)$ and $ky+O(k^3)$ respectively.
Since $k\ge1$, this gives $x\le\exp(O(k^2))+O(ky)$ in all cases and the original cost comparison gives (1) with absolute constants.

If the exponential term in (1) reaches $x/2$, then $8h\ge\log\log(x/2)-\log c$ for large $x$.
Otherwise $4h\ge\log(x/y)-\log(2c')$.
This gives the uniform minimum in (2).
For $y\le x/\sqrt{\log x}$ the second entry is at least $\tfrac18\log\log x$, giving (3).
The range eventually includes all $d<p\le d^D$ for each fixed $D>1$ since $y\le1+\log(1+Dx)$ there.
Under the cost hypothesis of (4), $ce^{8h}\le c(\log x)^{1-8\epsilon}=o(\log x)$, so the first term of (1) is $o(x)$.
Then $y\gg xe^{-4h}\ge x/(\log x)^{1/2-4\epsilon}\to\infty$ and $y=1+\log\log p+o(1)$ gives (4).

For shrinking strict records the minima include all leading coefficients.
The ceiling $\log 2$ bounds each coefficient in fixed degree by twice the corresponding binomial coefficient, so the minima are attained and shrinking forces $d\to\infty$.
Strict decrease excludes zero roots and positive-measure proper factors, and below $\log 2$ the leading and constant coefficients have modulus one.
Smyth's strict threshold applies eventually to the monic irreducible unit, giving reciprocity and constant term one.
If $F_0=\mathbb Q(\alpha^n)$ had smaller degree, the conjugates over each embedding of $F_0$ would have equal modulus.
For $\gamma=\mathrm N_{\mathbb Q(\alpha)/F_0}\alpha$ their product gives $m(P)=[F_0:\mathbb Q(\gamma)]m(\gamma)$ by counting embeddings.
This lower-degree unit has positive total measure at most $\mu$, contradicting strict decrease even at equality.
All finite hypotheses thus hold on a tail, uniformly for the admissible data.
The estimate imposes no extra bound on the original support or cyclotomic multiplicities.
It gives a necessary prime range at low cost and supplies no upper construction or Task conclusion.

### Evidence and limits

The selected proved decisions for v1, v3 and v4 cover the inputs used here.
Their mathematical bodies through the last prose line with one final LF match the digests in R3289, R3298 and R3297 respectively.
I used the finite estimates from v3 and v4 independently of their later conditional asymptotic applications.
I also checked the selected rational relation argument in C345 v204 directly.
My byte comparisons exclude the unmatched historical digest for C147 v199 reported in R3296.
R3296 checked the analytic and entropy steps directly.

I found the local source evidence adequate for these uses.
The root sum is the deduction from the centered formula in Hay59, including the boundary argument despite the electronic display issue.
The constant endpoint qualification in the Smy71 coefficient lemma leaves the threshold intact.
I used Vou96 Corollary 2 at statement depth for individual degrees, with no new check of its determinant proof or numerical choices.
Eve99 supplies the attribution to Mann and the rational statement through the cited inspection.
I did not inspect Mann's original proof, reread the external publications or repeat the full upstream proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v5 setup](../../claims/Yin_C_G1028_v5.md#origin) | I checked that the two uses require the same denominator and treated the route links as context. |
| [Finding](#finding) | [C1028 v5 statement](../../claims/Yin_C_G1028_v5.md#statement) | I checked all hypotheses, total measure, the signed cost, (1)–(4), uniformity and the strict record qualification. |
| [Finding](#finding) | [C1028 v5 cover](../../claims/Yin_C_G1028_v5.md#cover) | I checked (5)–(7), the original height, the support count before division and every occupied order. |
| [Finding](#finding) | [C1028 v5 generators](../../claims/Yin_C_G1028_v5.md#generators) | I checked the size exceptions, (8), simultaneous approximation of the generators and both alternatives of (9). |
| [Finding](#finding) | [C1028 v5 estimates](../../claims/Yin_C_G1028_v5.md#size) | I checked the ceiling, the two error terms, absorption, all logarithms and the prime ranges. |
| [Finding](#finding) | [C1028 v5 scope](../../claims/Yin_C_G1028_v5.md#limits) | I checked the remaining large primes and the absence of an upper construction. |
| [Finding](#finding) | [C1028 v1 finite input](../../claims/Yin_C_G1028_v1.md#statement) | I checked admissibility and the exact joint height and lower bound in (3). |
| [Finding](#finding) | [C1028 v1 pole class](../../claims/Yin_C_G1028_v1.md#height) | I checked the finite maxima, uncancelled orbit and whole class selection over the rationals. |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#support) | I checked only the strict record descent, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C1028 v1 decision](../../claims/Yin_C_G1028_v1.md#decision-support-on-primitive-orders) | I checked the selection of the height and record arguments. |
| [Finding](#finding) | [C1028 v3 compression](../../claims/Yin_C_G1028_v3.md#statement) | I checked (1)–(3) with precision one half and all parameters at the original height. |
| [Finding](#finding) | [C1028 v3 normalization](../../claims/Yin_C_G1028_v3.md#poles) | I checked the residues and the sharper circle comparison used for the absolute constant. |
| [Finding](#finding) | [C1028 v3 rows](../../claims/Yin_C_G1028_v3.md#rows) | I checked the common multiplier, coefficient bound, support count and leading derivative identity. |
| [Finding](#finding) | [C1028 v3 blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the cutoff, merged minimum orders and the strict gap estimate on derivative lengths. |
| [Finding](#finding) | [C1028 v3 substitution](../../claims/Yin_C_G1028_v3.md#move) | I checked the single choice of positions, orders after translation and the joint span before division. |
| [Finding](#finding) | [C1028 v3 denominator](../../claims/Yin_C_G1028_v3.md#precision) | I checked the degree budget, leftover mass, primitive proportionality and restoration of the congruence. |
| [Finding](#finding) | [C1028 v3 orders](../../claims/Yin_C_G1028_v3.md#period) | I checked the forced cyclotomic indices and divisibility by individual differences at one precision. |
| [Finding](#finding) | [C1028 v3 decision](../../claims/Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) | I checked adoption of the simultaneous finite bounds and the order argument. |
| [Finding](#finding) | [C1028 v4 finite estimates](../../claims/Yin_C_G1028_v4.md#statement) | I checked the sparse input, the two strict conditions in (1), the count in (2) and the use of (3). |
| [Finding](#finding) | [C1028 v4 width](../../claims/Yin_C_G1028_v4.md#subsum) | I checked minimality, monomial removal, nonzero products and the sum of the gap bounds. |
| [Finding](#finding) | [C1028 v4 common divisor](../../claims/Yin_C_G1028_v4.md#common) | I checked integral quotients, the degree of the root raised to the prime exponent and the size of the minor. |
| [Finding](#finding) | [C1028 v4 multiplicity](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the Euler derivatives at all distinct nonzero roots even if coefficient rows disappear. |
| [Finding](#finding) | [C1028 v4 cosets](../../claims/Yin_C_G1028_v4.md#coset) | I checked that the modified approximation suffices and that the same proper subsum serves every exceptional coset. |
| [Finding](#finding) | [C1028 v4 determinant](../../claims/Yin_C_G1028_v4.md#norm) | I checked divisibility at the selected distinct roots and the upper bound with the full width. |
| [Finding](#finding) | [C1028 v4 decision](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I checked the finite multiplicity and coset arguments selected here. |
| [Finding](#finding) | [C345 v204 rational relation](../../claims/Yin_C_G0345_v204.md#orders) | I checked the all-pairs order divisibility with repeated roots and arbitrary nonzero rational coefficients. |
| [Finding](#finding) | [C345 v204 decision](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | I checked selection of the local rational relation argument. |
| [Finding](#finding) | [C933 v35 strict minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment among all integer polynomials and the norm contradiction including equality. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) by the product over embeddings and the repetition count. |
| [Finding](#finding) | [C992 v1 kernel](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected roots, the imaginary part and the centered logarithmic integral. |
| [Finding](#finding) | [C904 v309 order weights](../../claims/Yin_C_G0904_v309.md#orders) | I checked (7) for a single invariant class of simple poles. |
| [Finding](#finding) | [C904 v309 specialization](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the power of the height in (10) and the independence of this step from the bounded length estimate. |
| [Finding](#finding) | [C147 v303 class bound](../../claims/Yin_C_G0147_v303.md#statement) | I checked the nonempty whole class selection and the cubed ratio in (2). |
| [Finding](#finding) | [C147 v293 coefficients](../../claims/Yin_C_G0147_v293.md#upper) | I checked (5) on both entries and integrality for coprime ordinary polynomials. |
| [Finding](#finding) | [C147 v310 box](../../claims/Yin_C_G0147_v310.md#rounding) | I checked (8) and the retention of the coefficient bound for the same multiplier. |
| [Finding](#finding) | [C147 v311 order classes](../../claims/Yin_C_G0147_v311.md#statement) | I checked the choice of the denominator form and the height hypothesis at the identity. |
| [Finding](#finding) | [C147 v311 order cutoff](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the minimum formula at the degree of the original orbit. |
| [Finding](#finding) | [C147 v311 radius](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the comparison on short zero relations for the reduced rows. |
| [Finding](#finding) | [C147 v311 linear constraints](../../claims/Yin_C_G0147_v311.md#vector) | I checked the linear dependence on the enlarged cutoff in the integer solution. |
| [Finding](#finding) | [C147 v312 precision](../../claims/Yin_C_G0147_v312.md#precision) | I checked the comparison between additional mass and the individual factor bound used in v3. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, central zeros and Laurent shifts. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary treatment in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [ND26 U005 on Eve99](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the published Eve99 Section 2 attribution and the all-pairs calculation on pages 46–48 for rational minimal relations. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual monic unit. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection of pages 169–175 and the constant endpoint qualification. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the individual degree and total measure in the author manuscript, Section 1, pages 1 and 3–4, at statement depth. |
| [Finding](#finding) | [Bel17 factorization](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic product and integrality in the notes of 12 April 2017, pages 3 and 6–7. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational degree used in the relative degree calculation from the Kea Books edition, Theorem 5.10, pages 83–84. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked primitive divisibility over the integers using Lemma III.6.11, pages 162–163. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the full monic product convention of Section 2 in arXiv 2610.33631v1. |
| [Finding](#finding) | [R3289 v1](Yin_R_G3289_v1.md#finding) | I compared the binding and digest for the v1 height and record inputs. |
| [Finding](#finding) | [R3298 v1](Yin_R_G3298_v1.md#finding) | I compared the v3 digest and the checks of the common integral pair and the period argument. |
| [Finding](#finding) | [R3297 v1](Yin_R_G3297_v1.md#finding) | I compared the v4 digest and coverage of the finite width, multiplicity and coset estimates. |
| [Finding](#finding) | [R3296 v1](Yin_R_G3296_v1.md#finding) | I checked the direct analytic and entropy verification reported for the sparse multiplier and its historical digest limit. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | I checked the earlier verification of the rational order calculation including coincident values. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent record descent and embedding count for C933 v35. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked the selection and scope of the whole pole estimate of C904 v309. |
