---
author: Yin
---

# Independent review of integral antisymmetric differences in C933 v189

## Finding

At 2026-12-27T12:56 UTC I found no mathematical gap in the [stated test](../../claims/Yin_C_G0933_v189.md#statement), its entire argument through (22) or the examples and scope qualifications.
On the prescribed shrinking sequences the upper and lower bounds exclude (S) eventually.
The proof gives no construction satisfying (S) on a subsequence and no sparsity conclusion for a record alone.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I checked all 31,132 working bytes of `mathematics/claims/Yin_C_G0933_v189.md` at SHA-256 `DB4DF6A3E82D401A7177D838641E32919FA0BAAC3B27F1FBDA499593E0674CB3`.
I received the fixed input, the original question, the review instructions and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the fixed input decisions, relevant prior findings and local source inspections with the uses below.
This is an intermediate proof review and makes no Claim or Task decision.

### Boundary moments and dyadic convergence

For each root the contribution to $2zG'/G-h$ is $(z+\beta)/(z-\beta)$.
On the circle this gives the negative exterior kernel and the conjugate interior kernel, with a zero root contributing one and a circle root in the exterior sum.
Repeated roots contribute with multiplicity.
For either nonempty sum $V$ the right half-plane branch gives $\Re V^p\ge\cos(\pi p/2)|V|^p$ in the disk.
The mean of $\Re V^p$ at each smaller radius is $V(0)^p$, and Fatou applies off finitely many poles.
The sine chord bound gives $\cos(\pi p/2)\ge1-p$.
Since $|h/(2d)-t|\le1$, subadditivity gives (8) even with an empty sum or constant $G$.
The coefficient at $j_{s-1}$ survives the entire list, also when $s=1$, so almost everywhere all successive ratios telescope with the same denominator scale $d$.

For $L\le l<2L$ the first $l$ terms have mean at most $2Z_L$ after taking the $p$-th powers, including in the last truncated block.
The factor two in $Q_n=2R_{2n+1}$ stays outside the power.
Using $l<2L$ to distribute $e^{-b\tau}$ and $l!\ge(l/e)^l$ gives the stated $y_L$.
Even for $L=1$ the binomial coefficients absorb the two in $B_L$.
The block integral costs at most $12e^{4p}L^{1-4p}e^{-pb\tau/(2L)}/(p(1-p))$ by the first moment of $Z_L$.
Passing to the squared ratio doubles this bound.
Only the resulting nonnegative numerical sum needs extension to infinitely many blocks.

At $\tau\ge e^2$ the choice of $p$ gives $1\le q=4p-1<3$.
For $x=\tau/L\le1$ the sum of $x^q$ is at most two.
For $x>1$ the bound $x^q e^{-bx/4}\le x^{-1}(16/(eb))^4$ follows by maximizing the fourth power times the exponential.
The reciprocals on this finite dyadic range sum to less than two.
Thus $\tau^{-q}=e^4\tau^{-3}$ and $1/p\le2$ give exactly the permissible constant in (2), uniformly in the degree and support.
With $\mu k^3\to2$ the bound divided by $\mu$ is $O_a((\log k)^{-2})$.

### Integer choices and interpolation

Differentiating $z^mS(z+z^{-1})$ gives the stated $Q_0$.
Every multiplier is diagonal on monomials, and each paired multiplier is symmetric under $x\mapsto1-x$.
The last factor $2x-1$ therefore kills the center and negates the coefficient at the opposite exponent.
Neither operator creates a missing exponent.

For span $v-u>0$ the lower deletion differentiates $F=z^{-u}G$ and costs at most $(v-u)/d$ in multiplicative measure.
For the upper deletion the reversed derivative has multiplier $-(v-j)/d$ at exponent $j$ and the same bound.
The compression proof gives the monic inequality by taking the exterior power corresponding to the exterior derivative roots.
Rescaling restores the leading coefficient, and span one gives equality directly.
At each paired deletion a later pair survives, so the two applications remain valid.
Removing the initial monomial and reversing bounds the first surviving coefficient by $M(A_n)$.
This gives $0<|w_n|\le e^\mu$ and $w_0=-1$.

At each lower occupied position the coefficient is $v_n+w_nu_n$ independently of later choices.
The closed interval in (12) is exact for either sign of $w_n$.
An integral list fixes the opposite coefficients, and excluding the zero list is necessary and sufficient for nonvanishing.
For integral $P$ the entries of the triangular system are rational, so each resulting $u_n$ is rational.
The length bound has logarithm at most $-8\eta k\log k+O_{a,\eta}(k)$ past the stated cutoff, so a fixed prefix has at most one continuation there and can have none.
When $u_0=1$ the extreme coefficients of $T$ are $-1,1$, giving the assertions for $P-T$ with reversal padded to $d$.
The small scalar estimate supplies no bound at scalar one of the proposed order.

Antisymmetry and nonvanishing force a first change with $1\le r\le s$.
For $c=0$ it occurs below the center.
For $c\ne0$ agreement on every lower position would force a change at the center if occupied and otherwise at the first upper position.
Dividing the derivative of order $r$ of a product of $l\ge r$ linear factors by $r!$ leaves $\binom lr$ terms, each bounded here by two on $[0,1]$.
At $l=r+i$ the coefficient bound uses
$$
 \frac{\binom{r+i}{r}}{((r+i)!)^4}
 =\frac{1}{(r!)^4 i!}\left(\frac{r!}{(r+i)!}\right)^3 .
$$
Rolle's theorem thus costs $2eU/(r!)^4$ times the exact product $\prod_{i<r}(j-l_i)/d^r$.
Multiplication by $|a_j|$ is essential because the ratio alone can be nonintegral.
The discrepancy from $ca_j$ is a nonzero integer, and successive lower deletions bound the weighted coefficient by $e^\mu$, proving both sides of (3).

If $c=0$, triangularity forces $u_i=0$ for $i<r$, hence $1\le |w_ru_r|$.
Otherwise all $r$ interpolation nodes are below the center and $y_i=(1-2x_i)^2$ are positive and distinct.
The identity $y-y_i=4(x-x_i)(x-1+x_i)$ supplies the exact powers of four.
For $n=r-1$ the leading coefficient $u_n/4^n$ interpolating $-c/\sqrt y$ has modulus $|c|4^{-n}\binom{2n}{n}\xi^{-n-1/2}$ at some $0<\xi\le1$ by the divided difference formula, including the single value at $r=1$.
This proves (4) with no loss of a central binomial factor.
Both branches imply $4\log((2r-1)!)\le a\tau+\mu$, giving the stated $a/8$ threshold.

### Location of the first change

For squarefree integral $P$ the primitive layer has degree $d$ and multiplicity one.
Keeping frequency $n$ in the nonnegative energy costs $ne^{2n/d}$ before the square root.
At an exterior root of logarithmic radius $v$ reflection preserves phase and changes the power by at most $2nv e^{n\lambda}$ in modulus.
Summing uses $\sum v=\mu$ and gives (15).
Reciprocity and $P(0)=1$ give $P(z)=\prod_\beta(1-\beta z)$.
Expanding $-zP'/P$ and multiplying by $P$ gives the recursion on occupied positions.
Each substitution contributes a minus sign and the denominator $l_{i_t}\ge1$ in (16), and the positive increments sum to $j$.
There are $2^{r-1}$ chains.
Each term with a correction pays at most one $e^{j\lambda}$ and loses at least one factor of $L$, giving the extra $d^{-1/2}$ in (17).

In the short range $j\le(\log d)^5$ and $r\le\log d$ eventually.
Multiplying by $j^r$ in (3) costs at most $(\log d)^{5r}$, and $rE(L+E)^{r-1}$ costs at most $C^r d^{(r-1)/2}(\log d)^{3r+3}$.
Since $8r+3\le11r$, the logarithmic power in (17) suffices even for $r=1$.
The uncorrected term is uniformly $o(1)$ since $a<1/2$ and $\tau\le(1+o(1))\log d$.
Taking logarithms of the remaining lower bound retains $+4\log(r!)$ in (5).
Here $\mu_*\ge\lambda$.
In the long range $j\mu_*>k\log d$ suffices by $r\le k$ and $\log k=o(\log d)$.
The minimum resulting coefficient of $\log d$ is at least $1-a-o(1)>1/2$, so $j>J$ and (6) counts only preceding occupied positions.
For the trinomial example the two distinct nonzero values of $z^m$ give simple roots and total measure $\log((3+\sqrt5)/2)$.
The choice $u_0=1$ gives $r=1$ and $j=m$, with fixed positive measure and collisions of powers for $m>1$.

### Shrinking sequences and the lower bound

Bounded degree and measure at most $\log 2$ give finitely many integer coefficient lists.
Failure of the absolute gap would therefore yield infinitely many strict decreases of attained positive minima.
On a shrinking tail strictness excludes zero roots and proper factors of positive measure, and the leading coefficient can be normalized to one.
Smyth's strict threshold applies to the nonzero algebraic integer distinct from one, giving reciprocity and then even degree since neither fixed point of inversion is a root.
For $F=\mathbb Q(\beta^e)$ all extensions of any embedding of $F$ give the same modulus on $\beta$.
Thus the sum of the positive parts of their logarithms equals the positive part of the logarithm of the modulus of the relative norm image.
The minimal polynomial of the norm $\alpha$ has total logarithmic measure $\mu/[F:\mathbb Q(\alpha)]$.
A proper subfield would contradict strictness even at equality.
This verifies preservation of degree for every positive power on the same tail.

The first estimate in C933 v178 (A) uses exactly $u=k^2/2$ primes and $H=d(k+u)p_u$.
In its derivation the prime congruences give the squared factors $p^{2dk}$, and the repeated block estimate cancels the degree logarithm through the factorial in the Fourier sum.
After division by $d$ the leading terms are $2k^3\log k$ and $k^3\log k/2$ up to relative errors tending to zero.
Division of their difference by $k^2$ gives the joint coefficient $3/2$, and monotonicity at lengths at most $H$ gives coefficient one in (18).
The prime asymptotic $p_u\sim k^2\log k$ gives both length limits there.

The unit triangular block of the shifts identifies $D_H$ with the remainder determinant.
Evaluation then divides the row Gram determinant by the absolute discriminant, at least one by separability and integrality.
The product of squared row norms costs at most $H^d e^{2(H-1)\mu}$.
Subtracting the prescribed measure term leaves $\gamma_H\le\log H+2(1-1/d)\mu$.
Since $\log(H/d)=O(\log k)=o(\tau)$, (18) gives the needed degree scale, and $\mu k^3\to2$ gives $\mu_*=\mu$ eventually.

The integral triangular trace basis represents every nonzero integral $T$ antisymmetric under reversal padded to $d$, even with zero constant coefficient or support outside that of $P$.
Irreducibility and the degree bound exclude a common root since a nonzero constant multiple of $P$ cannot be antisymmetric.
Multiplication modulo monic $P$ then gives $J_P(T)\ge1$.
On the circle the centered trace is real and the centered difference purely imaginary.
Consequently $2\Lambda_\epsilon(V)=I_\epsilon(T)$, with finite integral by the two polynomial logarithms.
In v184 the identity $W+W^\#=2P$ gives the factor two at every reflected or padded node.
Also $J_P(P-\epsilon T)=\epsilon^d J_P(T)$.
Rearrangement of v184 (3) therefore adds $\log(2\epsilon)$ and $d^{-1}\log J_P(T)$ on the lower side of (19).
For both prescribed scalars the first term costs $\tau/2+O(1)$, so multiplication by $d/H$ leaves $(1/2-o(1))\mu+H^{-1}\log J_P(T)$ uniformly.
This contradicts (2) along any subsequence carrying (S).

### Rotation sums and the examples

Fourier inversion gives the integer circulant with entries $h_{i-j}$ and rank $R$.
A nonzero minor of order $R$ factors into the product of the $c_\zeta$ and two Fourier determinants, each of modulus at most $R^{R/2}$ by the row norms.
This proves (20) for every nonzero periodic integer sequence, including constant ones.
Oddness then pairs the coefficients with opposite signs and excludes both real roots of unity.
The shifted indices $j-m$ give an integral antisymmetric polynomial supported on occupied positions, possibly zero.
The arithmetic and geometric mean inequality together with (20) gives (21) without a loss depending on the period.

For each $\zeta\in E$ a common root of $P$ and $P(\zeta z)$ would give two distinct nonzero conjugates with equal $q$-th powers.
Thus every individual logarithmic resultant is finite.
The Fourier formula with integer entries makes $E$ Galois invariant even when it is a proper subset of the nonidentity roots.
The product of the rotated polynomials has rational algebraic integer coefficients, so its nonzero absolute resultant is at least one.
This gives a nonnegative mean logarithm and requires no individual bound of one at every rotation or conjugate.
The equal weights sum to one, each span is $d$, and $p\tau/\log(2H/d)\to\infty$ follows from $pk\to\infty$.
Hence v180 (10) applies uniformly with varying period and support, allowing infinite moments and absorbing the span cost $\mu=o(\tau)$.

Opposite rotations give the stated $D_\zeta$ and the triangle inequalities for $\mathcal B$.
Each sum of two translates is odd and integral, with a real Fourier multiplier of modulus at most two constant on each pair.
If every translated polynomial vanished, each occupied offset $l=j-m$ would give $h_{t+l}=h_{t-l}$ for all $t$.
The gcd of the offsets divides $m$ and each occupied exponent.
A divisor greater than one would give a nontrivial rotation of a nonzero root with the same power, violating the degree assumption.
The periods $2l$ therefore imply period two, which forces an odd sequence to vanish.
A single nonzero translate sum suffices for (19) at $\delta/2$, and the pointwise bound by $2\mathcal B$ gives (22) even when $T_h=0$.

For the quartic and $y=-1-\sqrt5$, the other real embedding of the trace field sends $y^2-4$ to a negative number.
This excludes a square in the trace field, and a root recovers its trace, giving degree four.
The two real roots have distinct moduli different from one, and a power collision of the unit pair would force torsion.
Factoring $D_\zeta$ gives the displayed trace factor, which vanishes at $y=-1-\sqrt5$ for the fifth root specified.
The period-five sequence has a nonzero Fourier coefficient there.
For period seven the original values on $[-2,2]$ vanish and the sum of the two unit translates takes values $-1,0,0,0,1$ in order.
This gives $z^4-1$ and confirms the separate roles of the two examples.
Both majorants bound $|T_h/P|$ from above pointwise almost everywhere.
The lower bounds for their logarithmic costs yield no upper bound on the cost of the signed sum.

### Evidence and limits

I found the recorded source evidence sufficient for the uses here.
I used Den09, arXiv:0905.0604v1, Section 1, pages 1–2 for Haar probability and the one-variable root formula, and JT26, arXiv:2610.33631v1, Section 2 for the monic resultant convention.
AV19, arXiv:1810.12413v1, Section 2, (2.5) identifies Mahler's derivative inequality.
I also checked the compression argument directly.
For the input reductions I accepted Smy71 on printed page 169 at $e^\mu<\theta_0$ and Ked07, Spring 2007, Theorem 4 on page 3 at modulus one, using the local inspections.
I did not re-audit the original publications or perform formal verification.

The mathematical bodies of C933 v178, v180 and v184 through one final line feed match the working digests in R2303, R2305 and R2310.
I checked the scope of v180 (10) against R2305 and the arithmetic premise it left conditional against v178 (A) and R2303.
The later attribution of the geometric determinant in the v180 decision agrees with Kra99 (2.7).
The current pre-assessment body of C345 v901 with one final line feed has a different digest from the working revision recorded in R1490.
I verified the cited boundary decomposition directly and rely on no assumption of byte identity there.

The results concern the indicated coefficient test and the costs of taking absolute values.
They leave open the simultaneous integer choices that would be needed on a subsequence of every hypothetical shrinking record sequence to obtain the proposed contradiction.
They decide neither alternative of the unrestricted question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v189 statement](../../claims/Yin_C_G0933_v189.md#statement) | I checked all hypotheses, scalar choices, quantifiers and conclusions in (1) through (7) and the periodic assertions. |
| [Finding](#finding) | [Selection problem](../../claims/Yin_C_G0933_v189.md#origin) | The trace derivative motivates successive corrections, and the two earlier cancellation examples serve as context. |
| [Finding](#finding) | [Fractional moments](../../claims/Yin_C_G0933_v189.md#moments) | I checked (8), the kernel signs, empty sums, repeated roots and survival through the last factor. |
| [Finding](#finding) | [Dyadic sum](../../claims/Yin_C_G0933_v189.md#blocks) | I checked (9), truncation, both tails, the endpoint exponent, the constant in (2) and the limit relative to the measure. |
| [Finding](#finding) | [Integer choices](../../claims/Yin_C_G0933_v189.md#pivots) | I checked (10) through (12), both deletions, support, rationality, the closed intervals and the distinction between the two scalars. |
| [Finding](#finding) | [First change](../../claims/Yin_C_G0933_v189.md#first) | I checked the range of the index and both interpolation arguments in (13) and (14), including the two cases in (4). |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0933_v189.md#positions) | I checked (15) through (17), both ranges of the first changed exponent, the count in (6) and the trinomial. |
| [Finding](#finding) | [Degree scale](../../claims/Yin_C_G0933_v189.md#degree) | I checked (18), the evaluation determinant, the discriminant and the resulting hypotheses for (5). |
| [Finding](#finding) | [Integral directions](../../claims/Yin_C_G0933_v189.md#exclusion) | I checked (19), the positive integer resultant and uniformity at both scalars for all padded antisymmetric directions. |
| [Finding](#finding) | [Individual rotations](../../claims/Yin_C_G0933_v189.md#rotations) | I checked the minor in (20), the majorant in (21), individual nonvanishing, the Galois product and varying exponents. |
| [Finding](#finding) | [Opposite rotations](../../claims/Yin_C_G0933_v189.md#pairs) | I checked the translate argument, the period obstruction, (22) and the two uses of the quartic. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v189.md#limits) | I checked the conditional selection requirement and the direction of the cost comparisons for the signed sum. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and strict decrease in (9), irreducibility, reciprocity and the degree argument for every power. |
| [Finding](#finding) | [C345 v901](../../claims/Yin_C_G0345_v901.md#boundary) | I verified the two root sums and the conjugation on the circle at the current cited passage. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked the half-power argument underlying the extension to fractional moments in (8). |
| [Finding](#finding) | [C901 v130](../../claims/Yin_C_G0901_v130.md#critical) | I checked the diagonal compression and exterior power estimate for a general monic polynomial. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked the squarefree specialization of (1) at degree $d$, including the damping and discriminant normalization. |
| [Finding](#finding) | [C933 v178 (A)](../../claims/Yin_C_G0933_v178.md#statement) | I matched the first determinant lower bound to the same polynomial, even parameter and length. |
| [Finding](#finding) | [C933 v178 remainders](../../claims/Yin_C_G0933_v178.md#inputs) | I checked distinct powered roots and the equality of the two Gram determinants. |
| [Finding](#finding) | [C933 v178 prime blocks](../../claims/Yin_C_G0933_v178.md#powers) | I checked the prime resultant factors and the comparison of sampled and full remainder matrices used for (A). |
| [Finding](#finding) | [C933 v178 sampling](../../claims/Yin_C_G0933_v178.md#sample) | I checked the repeated block estimate and the cancellation of the degree logarithm. |
| [Finding](#finding) | [C933 v178 lengths](../../claims/Yin_C_G0933_v178.md#primes) | I checked the prime sums, the transfer to the largest length and both asymptotics in (18). |
| [Finding](#finding) | [C933 v184 (3)](../../claims/Yin_C_G0933_v184.md#statement) | I checked the determinant and integral normalization for a real trace polynomial of degree at most $m-1$. |
| [Finding](#finding) | [C933 v184 integral representation](../../claims/Yin_C_G0933_v184.md#integers) | I checked the unit triangular basis including directions of lower degree. |
| [Finding](#finding) | [C933 v184 majorant](../../claims/Yin_C_G0933_v184.md#majorant) | I checked the extra factor two at the reflected and padded nodes. |
| [Finding](#finding) | [C933 v184 trace identity](../../claims/Yin_C_G0933_v184.md#trace) | I checked the squared boundary modulus and the full scalar power in the resultant. |
| [Finding](#finding) | [C933 v184 decision](../../claims/Yin_C_G0933_v184.md#decision-integral-trace-approximation) | I confirmed the adopted scope of (3) used for (19). |
| [Finding](#finding) | [C933 v184 derivative](../../claims/Yin_C_G0933_v184.md#derivative) | I matched the initial direction to the normalized trace derivative in (9). |
| [Finding](#finding) | [C933 v184 denominator](../../claims/Yin_C_G0933_v184.md#records) | I checked the scale in (15) cited as motivation for the integer selection problem. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#separation) | I checked the rotation product argument and its extension to the invariant Fourier support. |
| [Finding](#finding) | [C933 v180 hypotheses](../../claims/Yin_C_G0933_v180.md#statement) | I checked positivity, mean span, weights and the normalized logarithmic resultant for complex inputs. |
| [Finding](#finding) | [C933 v180 determinant](../../claims/Yin_C_G0933_v180.md#series) | I checked the geometric matrix comparison and extension to repeated disk nodes used in v184. |
| [Finding](#finding) | [C933 v180 growth](../../claims/Yin_C_G0933_v180.md#growth) | I checked that the entropy loss is negligible for the allowed variable exponents. |
| [Finding](#finding) | [C933 v180 (10)](../../claims/Yin_C_G0933_v180.md#records) | I checked the use of (A) for the original polynomial and the mean span penalty in the rotation estimate. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, the leading coefficient and integrable circle zeros. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I checked the recorded derivative inequality (2.5) and the normalization after removing a monomial. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked evaluation at all roots of a monic polynomial in the absolute resultant. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used in v35 for reciprocity. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the statement at modulus one used for the prime count in v178. |
| [Finding](#finding) | [Kra99 attribution](../literature/Kra99/readme.md#cauchy) | I checked the recorded substitution for the determinant in v180 at the stated attribution scope. |
| [Finding](#finding) | [C904 v159](../../claims/Yin_C_G0904_v159.md#statement) | The positive Salem interlacer in the introduction serves only as motivation. |
| [Finding](#finding) | [C917 v226](../../claims/Yin_C_G0917_v226.md#cost) | The cost of pairing residues serves only as motivation. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I checked the independent coverage of v178 (A) and the length calculation. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | I checked the transfer estimate and the exact conditional use of the arithmetic bound in v180 (10). |
| [Finding](#finding) | [R2310](Yin_R_G2310_v1.md#finding) | I checked the prior coverage of v184 (3), the integral representation and the denominator comparison. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | I compared the boundary calculation at its recorded scope and verified the current identity separately. |
