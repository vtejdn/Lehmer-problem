---
author: Yin
---

# Independent review of integer leading coefficients on a small orbit

## Finding

I found the full argument of [C1028 v8](../../claims/Yin_C_G1028_v8.md#statement) valid at the stated scope of the external height estimates.
In particular, (5) holds uniformly for the indicated translated boxes, and (2)–(4) follow with the claimed independence of the coefficient field.
The estimate in (2) uses the same leading coefficient at every conjugate and allows all other poles.
The congruence application in (4) retains the stated restriction on the size of the prime.
This finding covers an intermediate Claim only.

I completed this review for Sheng Yin at 2027-01-01T12:57 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1028_v8.md` at SHA-256 `54793C1D7428E270EAC0F32055B1DD2BAD29F59F351B130A14F89DAEDFF9D2E6`.
I first formed my findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant fixed decisions, source inspections and earlier findings at their actual interfaces.
I received no proof-development discussion or author defense.
For all eight directly cited Claim versions the SHA-256 of the mathematical body through its last prose newline matches the digest in each selected review.
I assessed the new estimates directly.

### Scope and normalization

Probability arclength gives the total natural logarithmic measure with the leading term $\log|b|$ and all root multiplicities.
Removing a monomial at zero before applying centered Jensen gives the formula also for Laurent shifts, with integrable logarithms and zero radial correction at circle zeros.
At a prime of ramification index $e$ and residue degree $f$ above $p$, the logarithm in the candidate is $-\operatorname{ord}_{\mathfrak p}(z) f\log p$.
This incorporates the local weight $ef$ for the absolute value extending $|p|=p^{-1}$.
The relative weights sum to the extension degree and the complex embeddings extend with that same multiplicity.
Thus the pair and projective heights survive extension, and the leading coefficient of either entry gives $H\ge0$ by the product formula.
For a unit the means of both positive and negative root logarithms are $h=\mu/d$.

A monic polynomial of degree $j\le10$ and measure at most one has coefficients bounded by $2^j e$ by expansion in its roots.
The finite list has a positive example $X-2$, so an absolute $\mu_0$ strictly below its least positive measure excludes $d\le10$.
The same cutoff applies to any unit of degree at most ten arising as a product of roots.

### Width and simultaneous scales

Failure of an absolute constant in (5) gives a sequence along which the ratio of the two sides tends to infinity, hence $x=\log m\to\infty$ and (6).
A partition into minimal zero sums must have a mixed member since otherwise the sums contained in the original $A$ would give $A(\alpha)=0$.
In that member every nonempty selection from a single row is a proper subsum and stays nonzero at every conjugate.
Equal exponents in different rows can retain separate labels since a positive gap separates entire exponent levels.

Shifting the selected $B$ gives an integral value divisible by $m$ in the ring of integers, with nonzero norm at least $m^d$ in absolute value.
The upper norm bound is $\exp(dJ+W\mu)$.
At a positive gap the normalized suffix has nonzero integral norm, and its exterior values gain the gap power from the opposite prefix.
This gives $(b-a)h\le J+x$ at each cut and proves both inequalities in (7).
Even coincident singleton supports would force $x\le J$, impossible on the tail.

The term count gives $\log q=O(k^2)$ even if many box points coincide.
With the candidate's $L$ one has $\log x=e^{20k}L^{10}$ and $L\to\infty$.
Consequently $\log q=o(\log S_0)$ and $\log S_{2n+1}/\log x=O(L^{-9})$ since $n\le k$.
Also $J,D=x^{o(1)}$.
These estimates allow any fixed power, including powers involving $a_*=32^{18}$, for bounded or growing $k$.
They require no growth of $d$.

### The first application of the asymmetric estimate

Subtracting the initial exponent gives generator vectors of sup norm at most $2R$.
The simultaneous approximation of the $n$ generators has residual at most $2nR/M_0\le\eta$ on each such vector, independently of the size and signs of $w$.
Here $\log T\le n\log M_0=O(e^{20k}L)=o(\log x)$, and $0\le e_i\le W$ forces $0\le b_i\le T$ once $\eta<1/2$.
Since $W\ge x-J$ and $T^2/\eta=x^{o(1)}$, the rounding cost $T/2$ is absorbed by $\eta W/T$, with $M_1\ge1$ and $TM_1\le2W$.

The $b_i=0$ terms give a nonempty subsum of $A_0(\alpha)$, so $U(0)\ne0$ even after collecting coefficients.
The other excluded value follows from $U(\alpha^{M_1})=A_0(\alpha)\ne0$.
The coefficients are integral even for negative $r_i$.
At each embedding the nonnegative bound $J+(2\eta W/T)|\log|\sigma\alpha||$ controls both the logarithmic length and the positive logarithm of the constant coefficient.
Its mean is $J+4\eta Wh/T=H_1$ because the absolute logarithms have mean $2h$.
Factoring over a splitting field, finite Gauss multiplicativity and Jensen at infinity cancel the leading coefficient globally and bound the sum of all root heights by $H_1$ with multiplicities.
A constant polynomial has an empty sum.

For any $z\ne0,1$, the height of $1/(z-1)$ after subtracting one step at each finite zero of $z-1$ is the complex mean in (8) plus a nonnegative sum of excess orders.
For (9), the trace determinant of the basis lattice carries the square of the norm of the generated fractional ideal and a further integral index square.
For the generated ideal $\mathfrak a$, the finite sum before normalization is $-\log\mathrm N\mathfrak a$.
The row norm bound at infinity gives $\log b$ after squaring and dividing by the absolute degree, and the discriminant tower formula gives the difference of the two normalized discriminants.
The power basis has local maxima $\max(1,|\xi|_v)^{b-1}$, so (9) holds also at relative degree one and for nonintegral $\xi$.

Averaging the factorization of $U$ in a splitting field preserves each separate mean in $M_\zeta=\mathbb Q(\alpha,\zeta)$.
For $z_\zeta=\alpha^{M_1}/\zeta$ only $\zeta$ contributes finite support, so $\rho_{M_\zeta}(z_\zeta)\le2h_{\rm abs}(\zeta)$.
The degree is at most $dT$ and the two basis estimates cost at most $D+2\mu+\log T+2T h_{\rm abs}(\zeta)$.
Summing the variable discriminant terms costs at most $2T H_1$ because the sum of the root heights is already bounded.
The sum of the argument heights is at most $2Wh+H_1$.
At $r=\lceil S_0\rceil$ the decisive errors are controlled by
\[
  \frac{Wh}{S_0}\le\frac{2qx}{S_0}=o(x),\qquad
  S_0^{a_*}T H_1=S_0^{a_*}T J+4S_0^{-6}Wh=o(x).
\]
The latter bound absorbs $S_0^3H_1$, and the remaining degree term is $x^{o(1)}$.
This proves (10) with no coefficient field in the estimate.

### Orientation and the common gap

Each root in the central band costs at least $3x/4-J$ in (10), so the band has fraction $o(1)$.
At most $1/8$ of the roots exceed $16h$ in absolute logarithm, and $Wh\le2qx$ gives the lower threshold $h/(8q)$.
One sign therefore accounts for at least $d/3$ roots eventually.
Inverting the entire orbit and substituting $1/X$ in both rows when necessary preserves unit height, width, the translated box after reflection and every required nonvanishing.
The proof uses (10) before this change and needs no estimate for the newly normalized row.

If every indicated interval were occupied, a minimally dependent sublist of its chosen vectors would have a nonzero signed-minor relation with entries at most $(2nR)^n$.
The ratio between successive positive images exceeds $S_0^9$, eventually larger than $(n+1)(2nR)^n$.
The largest image with nonzero coefficient then dominates the sum of all smaller contributions.
This proves the existence of a single gap for both rows, including boxes with dependent generators.
The lower endpoint belongs to the retained range and the upper endpoint is excluded by emptiness.

The leading subsums never vanish, and their negative offsets give height at most $H_2=J+x/S^{10}$ by the mean negative root logarithm.
Here $H_2/\lambda=100qSJ/x+100q/S^9=o(1)$.
The product formula applied to each reciprocal removes at most $dH_2/\lambda$ roots per row.
On the remaining good set of size at least $d/4$, each relative tail is bounded by $\exp(J-12.5\lambda+\lambda)$.
The quotient $Z/m=(1+U_A/T_A)/(1+U_B/T_B)$ has the claimed complex error.
Taking absolute logarithms gives $u\log|\gamma|\ge x/2$, hence $u>0$ and $x/32\le uh\le Wh$.

### The second application and bounded degrees

Rationality and nonvanishing make $Z$ equivariant on the full orbit, so each fiber has size $b$.
Its product is a unit with at most $d/b$ conjugates and height at most $bh$.
For $b\ge d/10$ the total measure is at most $\mu$ in degree at most ten, forcing height zero.
Equality of the images in that fiber bounds the height of each $(\gamma/\gamma')^u$ by $4H_2$.
Multiplication over the fiber gives $buh\le4bH_2$ since multiplying by a factor of height zero preserves height in both directions.
This contradicts (13), including for a constant image and without any assumption on degrees of powers.

There are at least $(d/4)(d/4-d/10)=3d^2/80$ ordered good pairs with distinct images.
Averaging over the orbits of such distinct-image pairs in the full square gives an orbit with good fraction at least $1/40$.
Embeddings of $M_2=\mathbb Q(\gamma,\gamma')$ correspond bijectively to its pairs since the coordinates generate the field and the embeddings extend to the common splitting field.
The estimate applies even when the ratio generates a proper subfield.
The ratio differs from zero and one throughout this orbit, and (12) gives a lower mean of at least $(10\lambda-O(1))/40$.

The two successive degrees are at most $d$, giving $\delta_{M_2}\le2D+4\mu$.
Unit powers cost at most $2uh$ in height and contribute no finite primes.
The four retained values add at most $4H_2$ in height and $8H_2$ in the radical.
At $r=\lceil S^2\rceil$, dividing the right side of (8) by $\lambda$ gives
\[
 O\left(\frac{q^2}{S}+\frac q{S^3}
    +\frac{qS}{x}\big(S^6J+S^{2a_*}(1+D)^{a_*}\big)\right)=o(1).
\]
Both rounded parameters eventually exceed four, and rounding changes only absolute constants.
This contradiction proves (5) even along sequences of bounded degree, since all exceptional counts were bounded as fractions of the orbit.

### Rational descent at the initial orders

Sign change and reciprocal exchange preserve $H$, and inversion reverses $a$.
For a constant quotient after normalization one has $a=0$ and $H=\log m+\mathcal M(G)\ge\log m$, where $\mathcal M$ is the single-entry height.
For a nonconstant quotient I checked the one-variable box argument at the actual $H$.
After common analytic division the averaged squared coefficient mass is at most two.
The shift estimate with $\tau=c_0 e^{-4H}$ bounds the total mean squared norm on any $s$ retained indices outside the shift set by $C_0\tau s$.
At full rank $2s$ the upper mean log determinant is at most $-2sH+(s/2)\log(2C_0c_0)$.
Choosing $2C_0c_0<1$ contradicts the product formula lower bound $-2sH$, including at $H=0$.
Triangular scaling on the first independent rows and the finite minor bound give a signed relation $FV=GU$ of joint coefficient height at most $2sH$.
The common set has $n,\log(2R)=O(e^{4H})$ and $\log(2s)=O(e^{8H})$.
No restriction on the degree of $K$ occurs.

In a finite normal extension containing $K$ and the orbit, transport the algebraic Laurent expansion at $\tau^{-1}\gamma$ by $\tau$ with $t$ fixed.
The same pair in (1) at every root and rationality of $m$ give order difference $a$ and leading ratio $m$ for each conjugate pair at $\gamma$.
For rational coefficients the assertion at $\alpha$ alone transports this way.
Transitivity permutes the list of denominator orders, so its minimum $b$ is common to the orbit.
The same indices attain the numerator minimum $j=b+a\ge0$.
For a row vanishing to order at least $l$, applying $((1+t)d/dt)^l$ and evaluating at zero gives $l!$ times its coefficient of $t^l$.
Thus (15) holds also at indices missing the minima, where both sides vanish.

The lower vanishing conditions and (15) are linear on the span of the concatenated pairs.
For rank $p_0\le2s$ the pivot-normalized basis is rational by uniqueness under conjugation.
Its primitive integral representatives have log lengths at most $\log(2s)+2s p_0H+\log(p_0!)$ by the minor bound.
The denominator functional of order $b$ at $\alpha$ is nonzero on this span since some conjugate attains the minimum.
Some integral basis pair therefore has both required initial terms nonzero by (15).
Its rationality preserves those exact orders on the whole orbit, even when the original pairs have different common factors.

### Blocks and the size of the bound

Interpolation at the distinct occupied exponents bounds each order by $s-1$, also for negative exponents.
The single-row cutoff applies separately to the two nonzero integral rows at the nontorsion unit of degree $d$.
In particular an order $l$ gives $l\mu\le J_0$ by monic divisibility and Jensen.
Vou96 gives $\mu>2/\log^3(3d)$, so $J_0+i\log(1+T_1 e^{J_0})<T_1h$ for $0\le i<l$ upon taking $C_1$ sufficiently large.
The left side is $O((1+\log C_1)J_0^2\log^4(3dJ_0))$ and the right side is at least $2C_1J_0^2\log^4(3dJ_0)$.
Induction at the prefix gaps therefore gives order at least $l$ for every block.
At order $l$ all product terms differentiating a starting monomial vanish on evaluation because they use a lower block derivative.

Write $D_l(L_0)$ for the resulting sum of translated block derivatives of order $l$.
Then $B=b!D_j(U_0)$ and $A=j!D_b(V_0)$ give exactly $B(\alpha)=mA(\alpha)\ne0$, including zero orders.
The exponents stay in the original box and the log length before factorials is at most $J_0+l\log(1+sT_1)$.
Thus the displayed $J$ covers both factorials and the combined length in (5).
Since $\log(2+J_0)=O(k^2)$ and $\log(2+T_1)=O(D+k^2)$, one gets $\log(2+J)=O(k^2+\log(2+D))$.
Taking $k$ a sufficiently large absolute multiple of $e^{4H}$ gives (2).
For fixed $\delta>0$ the lower hypothesis on $\log\log m$ absorbs the degree term eventually, leaving $Ce^{4H}\ge\delta\log\log d-O(1)$ and hence (3).

### The congruence and the circle integral

The full ideal congruence gives integral $F$ even over ramified primes, and $G$ has leading coefficient $\pm1$, so every finite maximum is one.
Separability and positive measure give $P'(\gamma)D_0(\gamma)\ne0$.
In the local coordinate, $P(\gamma(1+t))=\gamma P'(\gamma)t+O(t^2)$, so the pole coefficient of $F/G$ is $+1/p$ at every conjugate.
This also ensures $F\ne0$.
An odd reciprocal degree would force a root at $-1$.

I read the shorthand $I(Z)$ in the application as $\int_{\mathbb T}\log^+|Z|\,d\nu$, as defined in C1028 v7.
The symbol has no separate local definition in v8.
For $q_0=d/(2p)<1$ the reflected kernel $K(z)$ of C992 v1 gives
\[
 \max(1,|XP'/P-d/2|/p)\le |1+q_0K(z)|
\]
on the regular circle with $X=z$, by the purely imaginary centered derivative and $\Re K\ge0$.
The right side has logarithmic mean $\log(1+q_0)$ by Jensen since $K(0)=1$ and $1+q_0K$ has neither zeros nor poles inside the disk.
Boundary singularities are integrable.
Applying $\log^+|v+w|\le\log 2+\log^+|v|+\log^+|w|$ twice adds at most $2\log 2$ to the sum of the individual integrals, and $\log^+q_0=0$.
Factoring $G$ out of the pair maximum gives $H\le\mu+H_E+\log(1+q_0)+2\log2$ because $m(D_0)=0$ with arbitrary multiplicities.
This proves (4) via (3) with $m=p$.

### Source completeness and limits

I found the cited source evidence sufficient for these uses.
I used the existing local source inspections and checked the applications, including Vou96, Corollary 2, at statement scope.
I did not repeat the proof of that corollary or the foundational source proofs.
In ND26, Hexagon 2612.05226v1, Theorem 2.1, p. 6, the factor $r^{a_*}$ with $a_*=32^{18}$ from p. 10 multiplies both $(1+\log d_M)^{a_*}$ and $\delta_M$ in (8).
The covering substitution in ND26 U001 supplies the required auxiliary height with an absolute constant, independently of the unchecked attribution of the sharper constant on p. 7.
The elementary small-height and bounded-parameter cases preserve uniformity over all number fields.

I matched the ND26 and Ser26 U001 files and R2334 v1 to the SHA-256 values recorded in R2337 v1.
I used those reviews for the external theorem and its two-step input at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
At width $27\le32$, the Witt point and both valuation sets are fixed before the tests at a common sufficiently large prime $\ell$.
With $Y=r^{32}$ and $N=Y^2\ell$, the first family's decay $e^{-tN}$ on the second set and elimination coefficients bounded by $e^{t(N-1)}$ give a nonzero polynomial in the first coordinate of modulus at most $e^{-t}$.
A first coordinate of modulus greater than one would give $t>0$ and a unique dominant leading term of modulus at least one, so the second family can test the constant one and contradict unitality.
The range and chain declarations are intermediate results outside the direct challenge targets.
Reliance extends to the reported build and kernel checks, the export's fidelity and correspondence to that release, and the checkers' foundations.
J218 traces references without type checking.
I did not rebuild the formalization, replay the kernels or independently reprove Witt vanishing.
The proof of (5) uses neither the prime-specific bounds of v7 nor its full-power-degree hypothesis.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of v8](../../claims/Yin_C_G1028_v8.md#origin) | I checked which restrictions from v7 are removed. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v8.md#statement) | I checked (1)–(4), the total measure, field quantifiers and uniform constants. |
| [Finding](#finding) | [Sparse values](../../claims/Yin_C_G1028_v8.md#integer) | I checked the cutoff through degree ten and the full range of (5). |
| [Finding](#finding) | [Widths and scales](../../claims/Yin_C_G1028_v8.md#parameters) | I checked the mixed selection, (6)–(7) and the largest required scale. |
| [Finding](#finding) | [Auxiliary heights](../../claims/Yin_C_G1028_v8.md#inputs) | I checked (8)–(9) with normalized prime weights and varying fields. |
| [Finding](#finding) | [One row](../../claims/Yin_C_G1028_v8.md#row) | I checked generator rounding, repeated roots, constant rows and the first application giving (10). |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v8.md#separation) | I checked inversion, the common gap, truncation errors and (11)–(13). |
| [Finding](#finding) | [Orbit of pairs](../../claims/Yin_C_G1028_v8.md#ratio) | I checked the fiber cutoff, embedding counts and the second application proving (5). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G1028_v8.md#descent) | I checked normalization, the common box, simultaneous minima and (14)–(15). |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_G1028_v8.md#blocks) | I checked orders, translated blocks, factorials, length and the deduction of (2). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1028_v8.md#application) | I checked (3), the full congruence, the pole sign and the integral bound in (4). |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, the product formula, Gauss norms and pair heights. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the suffix norm estimate at positive gaps with labelled terms. |
| [Finding](#finding) | [C1028 v7 heights](../../claims/Yin_C_G1028_v7.md#excess) | I checked (2), its absolute constants and the separate fields of application. |
| [Finding](#finding) | [C1028 v7 approximation](../../claims/Yin_C_G1028_v7.md#approximation) | I checked the change from term coordinates to generator coordinates. |
| [Finding](#finding) | [C1028 v7 gap](../../claims/Yin_C_G1028_v7.md#gap) | I checked the signed minors and interval ratios with the new scales. |
| [Finding](#finding) | [C1028 v7 fibers](../../claims/Yin_C_G1028_v7.md#fibers) | I checked the product degree and height argument without a power-degree restriction. |
| [Finding](#finding) | [C1028 v7 evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the inherited limits of the asymmetric estimate and its Witt input. |
| [Finding](#finding) | [C1028 v7 comparison](../../claims/Yin_C_G1028_v7.md#statement) | I checked the definition of the positive integral and the earlier prime range for comparison only. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked the decomposition in (7) for arbitrary fields. |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) with the fractional ideal and the full power basis. |
| [Finding](#finding) | [C944 v5 root sum](../../claims/Yin_C_G0944_v5.md#minor) | I checked the height sum with multiplicities and cancellation of the leading coefficient. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and joint minor height over the given number field. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the concatenated pair with at most two entries per shift. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#gaps) | I checked (3) for a single integral row at degree cutoff equal to the degree of the unit. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel, real part and Jensen estimate for the centered derivative. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 probability normalization in Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen including leading coefficients and circle roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary singularities. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion from total measure to absolute logarithmic height. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, absolute norms and local degrees in arXiv v5, Section 2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the Galois action and orbit degrees in the 2022 edition, pp. 42–46. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 on p. 4 for positive measure and degree at least two at statement scope. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the exact excess, radical, field error and parameter range in Theorem 2.1. |
| [Finding](#finding) | [ND26 local orders](../literature/ND26/Yin_U001.md#charts) | I checked the normalization of one finite step and the mean lower bound. |
| [Finding](#finding) | [ND26 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the scope of the substitute covering bound for the auxiliary height. |
| [Finding](#finding) | [ND26 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the two families and simultaneous tests in Lemma 2.3. |
| [Finding](#finding) | [ND26 elimination](../literature/ND26/Yin_U001.md#auxiliary) | I checked the strict weight bound needed for the second test. |
| [Finding](#finding) | [ND26 uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked the small-height branch and uniform absorption of the error terms. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the specialized parameters and the unrestricted field degree. |
| [Finding](#finding) | [Ser26 charts](../literature/Ser26/Yin_U001.md#charts) | I checked the width, multipliers and the empty coordinate lists. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the common Witt point, quantifier order, weights, clearing and decay. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the release and the limits of the reported external verification. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I used the reviewed transcription at the pinned release for the two-step input. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the use of one family at each step with all pairs fixed in advance. |
| [Finding](#finding) | [R2334 external evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the export identification and the limits of the reference traversal. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I matched the two U001 digests and R2334 digest and checked the scope of the Section 2 review. |
| [Finding](#finding) | [R2337 criterion](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked the use of the two families at width 27 and the strict weight loss. |
| [Finding](#finding) | [R2337 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I used the conclusion for all number fields with the stated external assumptions. |
| [Finding](#finding) | [R2358 v1](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I compared the root sum and the fractional basis bound with the reviewed uses. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the normalization of the relative discriminant tower identity only. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the attribution of simultaneous approximation in v7 at Lecture 10, PDF p. 8. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic division, prefix ranks and both determinant bounds. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed relation on a column basis and one further column. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted choice of exterior rows. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked monotonicity and the scale change in (3). |
| [Finding](#finding) | [C147 v310 scales](../../claims/Yin_C_G0147_v310.md#stages) | I checked the removal budget and the weighted stage selection. |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the close-pair count and the integrated bound for the remaining pairs. |
| [Finding](#finding) | [C147 v310 truncation](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked that the Gaussian tail permits the stated finite box. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked the recorded arithmetic mean inequality and monotonicity under inclusion. |
| [Finding](#finding) | [R2861 box](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I compared the exterior row count and determinant cost at the actual height. |
| [Finding](#finding) | [R2861 descent](Yin_R_G2861_v1.md#rational-rows-and-the-gap-in-every-dimension) | I compared only the rational pivot and length calculation. |
| [Finding](#finding) | [R2555 v1](Yin_R_G2555_v1.md#pointwise-orders) | I checked the cutoff and the differentiated prefix argument against this review. |
| [Finding](#finding) | [R2829 v1](Yin_R_G2829_v1.md#the-circle-estimate-and-the-spectrum) | I compared only the circle estimate with the use of Jensen in (4). |
