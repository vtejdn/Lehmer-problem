---
author: Yin
---

# Coefficient norms, endpoint heights and simultaneous choices in C1029 v6

## Finding

At 2027-01-01T13:16 UTC I found **no mathematical gap in the full intermediate statement and proof of [C1029 v6](../../claims/Yin_C_G1029_v6.md#statement)** at the stated scopes.
For each allowed squarefree reduction, every nonzero cancelling polynomial pair over a ring of integers with degrees at most $N$ gives $Y\ne0$ and $H\ge\log h$.
The bounds in (9) and (11) concern the geometric mean of the scaled coefficient norms for cancelling pairs retaining every double pole.
They leave open the existence of a simultaneous choice with bounded output height along shrinking records.

I worked for Sheng Yin as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1029_v6.md` at SHA-256 `46487E227A735A10A6B9EBED58EC075FEF62829735828E6792A715351263B51D`.
I received the fixed input, objective, startup facts and review scope without development dialogue or author defenses.
I first examined the candidate and the cited mathematical bodies with assessment histories withheld.
The body of v5 itself identifies the earlier objection to the local remainder and names the earlier reviews.
I formed my initial findings before opening prior decisions, review records or source assessments, then checked their applicability at the interfaces below.
This review makes no adoption or Task decision.

### Parameters, measure and field of coefficients

Removing a Laurent monomial puts a nonzero constant at the center for the centered Jensen formula.
The interior corrections cancel the negative root logarithms in the constant term, leaving $\log|c|$ and all exterior contributions with multiplicity.
Circle zeros have integrable logarithms and contribute zero correction.
At degree $j$ the ceiling $\log 2$ bounds the absolute coefficient in position $j-i$ by $2\binom ji$, so bounded degrees offer only finitely many competitors below this ceiling.
The degrees of shrinking strict records therefore tend to infinity.
Strict decrease excludes zero roots and proper factorizations by additivity and nonnegativity on integer factors.
Below the ceiling the leading and constant coefficients have modulus one.
After the sign choice the roots are algebraic units distinct from one, and eventually $e^\mu$ lies strictly below the threshold in Smy71.
Reciprocity gives constant coefficient one and even degree by inverse pairing without fixed points.
This specialization is conditional on shrinking records.

The dyadic interval admits an even power of two for large $d$, also with the strict upper endpoint in the constructions.
Since $2qbM\le N\le 2qbM+n$ and $b\asymp q\log q$, the bounds $q^6\le N\le q^7$, $n\le N^{1/6}$ and $m=N-q/2=nh$ hold uniformly.
The two consecutive choices of $k$ give exactly one odd $h$.
In the square case $k=2dbM$ and no parity condition on $h$ is needed.

For $Y\ne0$ the finite maximum for $(Y,P^2)$ is one at each prime once $Y$ is integral.
Factoring $|P|^2$ out of the archimedean maximum gives $H=2\mu+\mathbb E_\sigma I(R^\sigma)$ before common division.
Every complex embedding extends with the same multiplicity to a common coefficient field.
This preserves both the height and the mean of $\log\mathcal L_\sigma$ for each pair, even for two different original fields.
A common monomial shift preserves every coefficient norm, the two local maxima and all nonzero pole orders.
Rescaling by a nonzero scalar $z$ in the common field changes $\log\mathcal L$ by $\log|\mathrm N_{K/\mathbb Q}z|/[K:\mathbb Q]$ when $K$ denotes that field.
In particular units can change individual norms while preserving their geometric mean.
Every application of the integral norm lower bound requires the resulting coefficients to be integral.

### Cancellation, endpoints and the first degree

The congruence for $A$ gives $A(\alpha)=\alpha^N\ne0$ at the roots of $P$.
Using $m=nh$, differentiation of $nX^{-m}P^{-n-1}F_1=\theta Z$ gives the stated $F_2$ and $AY=BF_2+CPF_1$.
Both rows are integral by $n\mid\theta A$.
Monic division by $A$ after clearing negative exponents proves Laurent integrality over $\mathcal O_K$.
At $\alpha$ the recursion multiplies $F_1(\alpha)=-\theta P(\alpha)A(\alpha)$ by $-(n+1)\theta P(\alpha)$.
Hence $Y(\alpha)=(n+1)(\theta P(\alpha))^2 B(\alpha)$ and the double pole test is exact even when $P$ splits over $K$.

At a zero of $A$ the two differentiations of $X^{-m}P^{-n}A$ contribute the cross term $-2(m+n\theta P/P)\theta A$ after the common factor is removed.
The zero is simple and $P\theta A$ is nonzero there, so the vanishing test gives (12) in both directions.
For ordinary entries, $A(0)=1$ excludes a pole of $Y$ at zero.
The powers of $Z$ at zero and infinity are $-m$ and $m$, since $2N-m-nd=m$.
Thus the Euler derivatives divided by $nZ$ have limits $\mp h$ for the first order and $mh$ for the second, giving both signs and the degree cap in (13).
A nonzero endpoint bounds the measure from below at each embedding by the logarithm of its modulus, using reversal for the constant term.
The remaining factor after division by $h$ has nonzero integral norm, yielding $H\ge\log h$ on averaging.

The inverses of $\bar P$ and $\theta W$ modulo $W$ exist by the prescribed residue, squarefreeness and $W(0)=1$.
Their identities persist over $\mathcal O_K/p\mathcal O_K$.
Reducing (12) modulo $W$ forces $W\mid\bar B$ by the term $2\bar P(\theta W)^2\bar B$.
After writing $\bar B=Wu$, monic cancellation of $W$ leaves the condition $\bar C=-u\theta W\bmod W$.
This proves (14) with $\deg u,\deg v\le t$ and $\bar J=W(v+\theta u)$ even in the presence of nilpotents.
At $t=0$ the vanishing endpoints after division by $h$ require $v=mu$ and $v-Nu=-mu$.
Since $0<2m-N=N-nd<p$, the augmented matrix has full column rank over $\mathbb F_p$ and hence over every number field.
This proves (2) even for a pair that reduces to zero.

Below $N$ both reduced entries vanish, again giving full column rank.
At $N$ the unaugmented remainder matrix has exactly two free parameters modulo $p$ and a $2N$-row minor prime to $p$.
Solving over $\mathbb Z_{(p)}$ lifts $(u,v)=(1,0)$ and clearing denominators preserves a nonzero scalar multiple of $W$ in the first entry.
Thus $P\nmid B$ by monic reduction and irreducibility over $\mathbb Q$ supplies every double pole for this integer pair.

### Larger degrees and multiplicities

For $e>0$ a relation among the shifted columns has the form $fV+gU=0$ for the reduced $U/V=J/B$.
Coprimality forces $U\mid f$ and $V\mid g$, impossible for a nonzero relation with both degrees below $e$.
On any nonsingular choice of $2e$ rows the reductions are generated by the $t+e$ shifts of $W$ through exponent $t+e-1$.
Lifting those combinations integrally makes every nonvanishing term in the determinant expansion contain at least $(e-t)_+$ factors of the rational prime $p$.
The absolute field norm therefore contributes at least $p^{[K:\mathbb Q](e-t)_+}$ even above ramified primes.
Orthogonalizing the restricted complex columns preserves the determinant and bounds its modulus by $(\|B^\sigma\|_2\|J^\sigma\|_2)^e$.
Taking logarithms and averaging proves (3).

The bound $\|J^\sigma\|_2\le3S_1\mathcal L_\sigma$ uses $N+t\le2N$ and $NS_2=S_1$.
Thus for $e>t$ and $\mathcal L\le L_0$ the inequality becomes
$$
12(e-t)\log N\le e\big((13/3)\log N+O_{L_0}(1)\big).
$$
Here $S_1S_2=n^2N^4$, so the limiting factor is $12/(12-13/3)=36/23$ independently of the field and the lift.
The cases $e\le t$ are immediate, including constant quotients and $J=0$.
At $t=0$ a positive $e$ becomes impossible for large $d$.

For (5), $\deg B=N+t\ge\deg J$ gives $\deg D_B=N+t-e$, also for $J=0$.
At a common zero of $D_B$ and $A$, equation (12) forces $C=0$ and $J=0$ then forces $\theta B=0$.
These zeros are nonzero and simple in $D_0$, so $D_0^2\mid B$.
Gauss's lemma for the two monic rational factors of $A$ makes $D_0$ integral, and monic division makes the square divisibility integral.
Since $\bar B=Wu\ne0$, a factor of multiplicity $a$ in $\bar D_0$ has multiplicity at least $2a-1\ge a$ in $u$.
This gives $\deg D_0\le t$ without reducing the possibly nonintegral $D_B$.

The differentiated equation has coefficient $J$ at $\theta^2 Z$ and $\theta C-nR$ at $\theta Z$ after moving $nR\theta Z$ to the left.
Multiplying by $C$ and substituting $C\theta Z=nRZ-B\theta^2Z$ yields (15) without dividing by $C$.
The roots of $D_B$ avoid zero and $P$, so the right side vanishes to each required multiplicity and $Z$ absorbs exactly the overlap with $A$ up to that multiplicity.
Clearing $P^4$ gives the displayed integral $U_R$, with value $nY(\alpha)^2\ne0$ at the original roots.
Hence $D_B/D_0$ divides $U_R$, giving degree at least $N-e$ in the gcd.

For the actual rounded lifts of v5, the error per coefficient is at most $p/2$ and $Z\ge npN^4$ on the circle where finite.
Off the exceptional arcs, the $L^2$ bounds $O(npN^{j+1/2})$ for $\theta^j Z$ cancel the scale $N^{7/2-j}/(npN^4)$.
The integrated logarithmic distance bound on the arcs completes the uniform derivative estimates.
For integer pairs with all poles retained and $\mathcal L\le L_0$ this gives $H=O_{L_0}(1)$, forcing both endpoints to vanish for large $d$.
An occupied endpoint must then have nonzero $B$ coefficient, and $\|B\|_2\le L_0 nN^{3/2}<p$ ensures $\bar B\ne0$.
Thus the extra conditions hold at the two specified support extremes, giving degree at least $N-o(N)$ for $t=o(N)$.

### Determinants of pairs and the signed logarithm

At each zero of $A$ the two rows in (6) lie in the same one-dimensional kernel by (12).
Squarefreeness gives $A\mid D_*$ and monic division gives an integral Laurent quotient over the compositum.
For $D_*\ne0$ the mean measure of that quotient is nonnegative by the norm of its leading coefficient.
Full-circle orthogonality and the product inequality in $L^2$ bound $\int|D_*^\sigma|\,d\nu$ by $2S_1S_2\mathcal L_{1,\sigma}\mathcal L_{2,\sigma}$, also when a product vanishes.
Concavity of the logarithm and extension invariance give (6).
If $B=0$, then $A\mid C$ gives $\mathrm m(A)\le\log(S_1\mathcal L)$, excluded by the strict inequality with $L_0\ge1$.
Under that inequality all eligible pairs have the same quotient whenever any exist.
Inversion preserves $Z$ and the costs, reverses the sign of $G_1$ and fixes $G_2$.
The transformed numerator is $X^{2d}Y(1/X)$, so the transformed pair still cancels and proves (7).
For the v5 rounding, subtracting $\log(S_1S_2)$ from the mass gives $n\mu+\log(2p/n)+O(1)\to+\infty$.
This application needs the mass estimate in addition to the modular hypotheses.

For (8), $n\mid\theta Q$ implies $n\mid\theta^2 Q$, so the corrected numerator $Y_Q$ is integral Laurent.
Irreducibility over $\mathbb Q$ and $P\nmid Q$ give $Q(\alpha)\ne0$ at every original root, even after extending the coefficient field.
The subtracted term is regular there and $Y_Q(\alpha)=Q(\alpha)Y(\alpha)\ne0$.
Consequently the mean signed integral of $\log|R_Q^\sigma|$ is at least $-2\mu$.
A nonzero component supplies an integrable lower logarithmic bound for each of $M_Q,V_\sigma$, and the positive parts are integrable by rationality.
Integrating $|R_Q^\sigma|\le2M_QV_\sigma$ in logarithms and using $\int V_\sigma^2\,d\nu=\mathcal L_\sigma^2$ gives (8).
Taking positive parts with $Q=1$ and using $\log^+ V_\sigma\le\frac12\log(1+V_\sigma^2)$ gives (16).
Uniform control of every $\mathcal L_\sigma$ suffices there with the two derivative bounds.
A geometric mean bound alone gives no such control, and (16) gives no converse estimate from a large norm.

### Exceptional arcs and the two fixed lifts

The angular distance to the ray through each nonzero root bounds the integral of $\log^+(\epsilon/|X-z|)$ by $\epsilon$.
Using $\epsilon=\delta$ at the roots of $P$ and $\epsilon=\delta/(2N+d)$ for the excess at the nearest root of $AP$ gives the two arc estimates, allowing overlap and multiplicities.
In $\Lambda$ the nonconstant terms have total absolute weight $2N+nd\le3N$.
The derivative of each fraction has modulus at most $2/\rho^2$, hence $|\Lambda|\le4N/\rho$ and $|\Lambda^2+\theta\Lambda|\le22N^2/\rho^2$.
The two $Q_s$ and their first two derivatives grow at most polynomially in $N$, giving (17) for all three comparisons.
Indeed $\delta\le2d/q^4$ and $N\le q^7$ make the integrated bound $O(d\log q/M)$ and $\delta\log N=o(1)$.
A uniform exterior estimate $M_Q\ll N^{-\lambda}$ thus gives $\int\log M_Q\,d\nu\le-\lambda\log N+O_\lambda(1)$ for nonzero $M_Q$.
Only the positive part is needed on $E$.

For the second lift, C1025 v5 applies with free length $d^5$ and two single coefficients equal to one.
Both Taylor norms equal $e^\mu$, the projection loss exponent is $10d^2\log d/(d^5-2d)=o(1)$ and the rounding cost is at most $2d^{10}$.
Thus a monic multiple $F$ of degree $d^5+1$ has $F(0)=1$ and $\ell(F)\le3d^{10}\sqrt{d^5+2}\le d^{14}$.
The projection uses the same $D=PC$ of degree below $2d$ for both ends in that input, with threshold $d^2$ for the integral basis.
The basis bound $4d^5\sqrt d\,d^2$ and variance at most $1/4$ per coordinate give squared cost at most $4d^{20}$.

Returning to v6 notation, $u\ge d|F|^2$ on the circle, $p_c\mid u$ and $D=1+u$ has both extreme coefficients one.
The truncated inverse gives $D^4\Phi(u)\equiv1\bmod p_c^{n+1}$ and is at least one on the circle by the derivative formula in v3 for even $n$.
For both choices of $D$, the kernels satisfy $0\le U\le1$, have radius at most $qb(M-1)<N/2$ and give $U\equiv1\bmod p_c^n$ by the order $n$ at each distinct root.
The margin $(n+4)f+ng<k/2$ ensures the two extreme coefficients agree in $A_{0,c}$ and $L_c^n$.
Their difference is divisible by both coprime factors $p_c^n,D^4$, so cancellation at the extremes gives the upper bound $m-4f-1$ on the radius of $J_0$.
The two coprime pencils for $A$ exclude fewer than $8N$ constants in total, so one $t_0$ in the stated interval works for both lifts.

In the second case $D_o=X^fD$ is coprime to $P$ and to $A$ since $X^{-N}A\equiv(1+2nt_0)p_c^n\bmod D^4$.
Differentiating $Z-(1+2nt_0)$ costs at most one copy of $D$, giving $D_o^3\mid F_1$ and then $D_o^2\mid F_2$.
Monic division of $AY$ leaves $D_o^2\mid Y$ integrally for the integer pairs in v3.
Since $\mathrm m(D_o)\ge\log d+2\mathrm m(F)\ge\log d$, every such nonzero output satisfies the separate bound $I(R)\ge2\log d-2\mu$.

Outside $E$, the kernel base is at most $1/4$ and $|P|\ge(2/M)^d$.
The product estimates of v3 through order two cost at most $300N^6 q^{5q}4^{-b}\le1$ for $V$ because $b\ge40q\log q$.
On the whole circle $V\ge0$ wherever finite.
Symmetric rounding and the permitted adjustments cost $O(N)$ in absolute coefficient sum, uniformly in the choices.
Thus $\ell(W_0)\ll wnN$ with $w=1$ or $w\le q^{120}\le N^{20}$, and each differentiation costs at most $N$.
Throughout the specified interval $Z\ge nt_0$, so $\mathrm m(A)\ge n\mu+\log(nt_0)$ gives the strict mass inequality for fixed $L_0$.
For both derivative orders the exterior bound is $wN^{9/2}/t_0$ up to an absolute factor.
With $Q=1$, the signed estimate gives exponents $1000-9/2=1991/2$ and $1000-20-9/2=1951/2$ in (9), uniformly in both coefficient degrees and the field.

### Shared parameters and both derivative scales

For $D=1$ we have $2l=m-n$, so $1<l<m-1$ and $l/N\to1/2$.
The additions leave $T$ symmetric about $m$ in $[1,2m-1]$.
This preserves the unit endpoints, reciprocity, the two polynomial congruences and integrality of $\theta A/n$.
For $i>0$ the coefficient $(2n)^i\binom{1/n}{i}$ has valuation $i-v_2(i!)\ge1$ at two because each $1-jn$ is odd.
At odd primes the root recursion divides by the unit $n$.
Thus the same integral series with argument $P^nT/L^n$ works at zero and infinity by positive order in each local parameter and the unit end coefficients of $L$.
In the completion along $(P)$ the unit $X$ makes $L\equiv X^k\bmod P^n$ invertible.
The argument then lies in $(P^n)$, so multiplication of the series by $L$ gives an exact $n$-th root of $A$ congruent to $X^k$ modulo $P^n$.

Only $cT_{m-1}$ among the adjustments changes $A_1/n$, by $2c$, which covers all residues modulo odd $h$.
The chosen coefficient of $F_1$ and its constant $-h$ force primitivity.
The shift by $t_s$ disappears in $\theta Z$, so $F_1$ is the same for both $s$ and all $\Delta$.
The term $aT_1$ changes it by $2aX^{m-1}P^{n+1}(X^2-1)$.
After removing the forced roots $\pm1$, the two pencil entries are coprime by the values at zero and the roots of $P$, and their degree difference is $m-1$.
The nonzero derivative numerator excludes fewer than $2(2N+d-2)$ values of $a$, with at most two further exclusions for the fixed roots.
This gives a single allowed $a$ and also verifies the same argument before adding $a_0T_l$ in the first fixed lift.
For each $s$ the variable part in $A$ is $\Delta$ times $2nX^mP^n$ of smaller degree and coprime to the fixed part.
Each pencil excludes fewer than $4N$ values, so their union leaves a common $\Delta$ among $10N+1$ integers.
The two $Q_s$ differ by one and $n\mid l$, ensuring the derivative congruence for both and avoidance of $P$ for at least one.

In (19) the Laurent error has coefficient sum $O(nN)$ independently of the allowed adjustments.
Thus $Z\ge2na_0(s-2)-O(nN)\ge na_0s>1$ away from the poles on the circle.
At the remaining circle points $X^{-N}A=1$ by congruence.
Off $E$ the relative error in $Z/(2na_0s)$ is $O(1/s+N/(a_0s))$.
On $E$ the absolute logarithmic error integrates to $O(\delta+q\delta(1+\log(1/\delta)))=o(1)$ by $0\le V\le |P|^{-n}$.
Hence $\mathrm m(A)-n\mu=\log(2na_0s)+o(1)$, exceeding $\log(S_1S_2)$ by a quantity tending to infinity.
The radical integral equals this mass difference divided by $n$ and has order $(\log q)/n$, tending to zero on shrinking records by $(\log q)/n\le\sqrt\mu+(\log n)/n$.

In $Q_s\theta^j Z-Z\theta^j Q_s$ the terms with $2na_0$ cancel exactly for each $j=1,2$.
The remaining numerator is $O(snN^{j+1})$ off $E$ by the error bounds and $|\theta^j Q_s|\le2l^j$.
Division by $nZ$ and multiplication by $S_j$ give $M_{Q_s}\ll N^{9/2}/a_0=N^{-11/2}$.
Dividing by $Q_s\ge s-2$ gives the $O(N^{-9})$ error for both scaled derivatives.
The common factor $N^{7/2}/(s+2\cos(lv))$ differs from one by $O(N^{-7/2})$ for either integer $s$.
The first prefactor has deficit $(ng+n)/N\ge1/N$ and the second is at most $1/2$.
They tend to one and $1/2$, respectively, so the sine and cosine cannot both give small values.
For example $c_*=1/4$ works eventually, and both moduli are at most one off $E$.
Equation (17) then gives both integral bounds in (10), and (8) gives (11) for every eligible choice of $s$.

### Scope of the output comparison and source checks

For primitive squarefree $F_1$ the rows $PF_1,F_2$ have gcd one including content, since differentiation lowers the order at each simple root of $F_1$ and $F_2$ avoids the roots of $P$.
Their Laurent ideal contains an integer and has finite quotient by reduction at its prime factors with multiplicity.
The unit $X$ therefore has a power equal to one in that quotient.
The resulting binomial in v2 preserves the nontorsion poles and costs at most $\log 2$ for the height infima over each field and over all fields.
This comparison supplies no coefficient bound.

Retention gives coprimality with $P$ over the algebraic closure, preserved under every embedding.
All the nonzero nontorsion pole orders are two on the full root set of $P$ and zero elsewhere.
C904 v309 (7) applies to $(Y,P^2)$ with $P_2=P$ and weight one, so $\mu\gg(1+H)^3e^{-36H}$.
I checked the common shifts with mass at most two and $\tau=ce^{-4H}$.
With $C$ the absolute constant in the exterior sum, $2Cc<1$ makes the upper mean log determinant strictly smaller than $-2s_0H$ for $s_0$ shifts, contradicting the product formula under independence.
Taking pivot minors in the two conjugate spans gives the rational rows while preserving the minimum orders by linearity.
At each pole the two orders differ by two at every embedding, so their minima differ by two as well.
Away from the poles the positive part of the difference of minima vanishes.
The weight selects complete realized order classes in C147 v303 with parameter $O(e^{12H})$, giving the stated exponent by cubing the decreasing logarithmic ratio.
This application is independent of the bounded length factor theorem used for C904 v309 (3).

I found the local source evidence sufficient for the indicated uses.
I used Den09 for probability normalization and the local deduction from Hay59 (1.2).
The incorrect normalized height sentence in Den09 and the defective electronic theorem display in Hay59 play no role.
I accepted the strict Smy71 threshold with its separate constant case, since the nonreciprocal proof uses $0<e^{-\mu}<1$.
I used the full period at the top of Sha23 page 97, Gauss's lemma over $\mathbb Z$ and preservation of successive spans in Axl24.
The inherited prime interval and Voutier estimates retain statement-level acceptance, as do the cyclotomic irreducibility and prime count inputs behind the short multiple.
I used the recorded inspections and the reviewed upstream bounds at their stated scopes without a new audit of the original publications or of every upstream proof.

For C1029 v1, v2, v3 and v5 the bodies through the final prose newline match the working digests in their selected reviews.
The v1 decision remains open and I used the retained calculations through the corrected v5 decision.
The regular value is $g-1-\alpha P''(\alpha)/(2P'(\alpha))$ since $\theta A/A=N$ at $\alpha$.
This value can grow with the input and enters no uniform estimate here.
The corresponding bodies of C1028 v1, C904 v284, v309 and v313, C1025 v5 and v6, C933 v35 and C147 v303 and v310 also match the reviewed digests.
For the analytic denominator the C147 v199 body agrees with the later recheck in R2221 and differs from the digest in R1473.
Reflection of interior zeros and the radial logarithmic limit at circle zeros give the disk bound for complex coefficients, with no evenness requirement.
The shift estimate used here is C147 v310 (2).

The C858 v4 body through its final prose newline has SHA-256 `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`.
R1497 records `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1` for its earlier working file.
I checked the present dyadic calculation directly above and used the recorded PS24 v1 statement inspection for attribution only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v6 origin](../../claims/Yin_C_G1029_v6.md#origin) | I checked the distinctions between the height question and the cost of the representing coefficients. |
| [Finding](#finding) | [C1029 v6 statement](../../claims/Yin_C_G1029_v6.md#statement) | I checked (1)–(11), all field and degree ranges, uniformity and double pole requirements. |
| [Finding](#finding) | [C1029 v6 poles](../../claims/Yin_C_G1029_v6.md#poles) | I verified Laurent integrality, both pole tests, (12), (13) and the height from a nonzero endpoint. |
| [Finding](#finding) | [C1029 v6 square](../../claims/Yin_C_G1029_v6.md#square) | I checked (14) over the full quotient ring, both rank calculations and the integral lift at the first degree. |
| [Finding](#finding) | [C1029 v6 minors](../../claims/Yin_C_G1029_v6.md#minors) | I checked independence, integral divisibility at ramified primes, all embeddings and the constant in (4). |
| [Finding](#finding) | [C1029 v6 common](../../claims/Yin_C_G1029_v6.md#common) | I checked (15), the multiplicity loss, nonvanishing in (5) and the hypotheses forced on rounded integer pairs. |
| [Finding](#finding) | [C1029 v6 direction](../../claims/Yin_C_G1029_v6.md#direction) | I checked the common field, determinant estimate, zero first entry, inversion and strict mass condition. |
| [Finding](#finding) | [C1029 v6 comparison](../../claims/Yin_C_G1029_v6.md#comparison) | I checked integrality, retained orders, signed logarithms in (8) and the separate upper bound (16). |
| [Finding](#finding) | [C1029 v6 arcs](../../claims/Yin_C_G1029_v6.md#arcs) | I checked the distance integrals and (17) for all three comparisons including the modified lifts. |
| [Finding](#finding) | [C1029 v6 lifts](../../claims/Yin_C_G1029_v6.md#lifts) | I checked both instances of (18), their full parameter ranges and both exponents of (9). |
| [Finding](#finding) | [C1029 v6 choices](../../claims/Yin_C_G1029_v6.md#choices) | I checked all three expansions, both squarefreeness counts, shared adjustments and the two choices of comparison. |
| [Finding](#finding) | [C1029 v6 scale](../../claims/Yin_C_G1029_v6.md#scale) | I checked (19)–(20), positivity, the mass error, both derivative scales and every eligible choice in (11). |
| [Finding](#finding) | [C1029 v6 limits](../../claims/Yin_C_G1029_v6.md#limits) | I checked the two distinct output comparisons and the conditional use of the whole pole class. |
| [Finding](#finding) | [C1029 v5 statement](../../claims/Yin_C_G1029_v5.md#statement) | I checked which conclusions of v1 are preserved with the revised local convention. |
| [Finding](#finding) | [C1029 v5 calculation](../../claims/Yin_C_G1029_v5.md#calculation) | I verified the regular value in (21) and the double coefficient at each original root. |
| [Finding](#finding) | [C1029 v5 assembly](../../claims/Yin_C_G1029_v5.md#assembly) | I checked the retained proof sections and the independence of their absolute bounds from the local value. |
| [Finding](#finding) | [C1029 v5 decision](../../claims/Yin_C_G1029_v5.md#decision-regular-value-and-retained-height-bounds) | I verified the selection of the correction and the retained portions of v1. |
| [Finding](#finding) | [C1029 v1 statement](../../claims/Yin_C_G1029_v1.md#statement) | I checked the square parameters and (2)–(6) as used through v5, distinguishing the two meanings of $h$. |
| [Finding](#finding) | [C1029 v1 lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked symmetric rounding in one residue class, both endpoints and the squarefree choice. |
| [Finding](#finding) | [C1029 v1 circle](../../claims/Yin_C_G1029_v1.md#circle) | I checked the lower bound on $Z$ and the uniform logarithmic mass for the actual rounded lifts. |
| [Finding](#finding) | [C1029 v1 poles](../../claims/Yin_C_G1029_v1.md#poles) | I checked the cancellation and endpoint identities with the local replacement in v5. |
| [Finding](#finding) | [C1029 v1 estimates](../../claims/Yin_C_G1029_v1.md#estimates) | I checked (3) and (6) on both circle regions and their application to integer pairs. |
| [Finding](#finding) | [C1029 v1 degree](../../claims/Yin_C_G1029_v1.md#degree) | I checked the modular kernel, maximal rank and lifting with $P$ coprime to the first entry. |
| [Finding](#finding) | [C1029 v1 choice](../../claims/Yin_C_G1029_v1.md#choice) | I checked the free middle coefficient giving squarefree residues in the stated range. |
| [Finding](#finding) | [C1029 v1 decision](../../claims/Yin_C_G1029_v1.md#decision-local-remainder-needs-qualification) | I verified the scope of the open decision and its reference to v5. |
| [Finding](#finding) | [C1029 v2 statement](../../claims/Yin_C_G1029_v2.md#statement) | I checked both inclusions and the infimum comparison in (4)–(5) at order two. |
| [Finding](#finding) | [C1029 v2 recursion](../../claims/Yin_C_G1029_v2.md#recursion) | I checked (8) with $m_0=nh$ and the gcd when the first numerator is primitive and squarefree. |
| [Finding](#finding) | [C1029 v2 necessity](../../claims/Yin_C_G1029_v2.md#necessity) | I checked monic division for integral Laurent rows. |
| [Finding](#finding) | [C1029 v2 finite](../../claims/Yin_C_G1029_v2.md#finite) | I checked the finite quotient, the common exponent and preservation of the specified poles. |
| [Finding](#finding) | [C1029 v2 height](../../claims/Yin_C_G1029_v2.md#height) | I checked the additive loss, field infima and shifts for unrestricted degrees. |
| [Finding](#finding) | [C1029 v3 statement](../../claims/Yin_C_G1029_v3.md#statement) | I checked the strict dyadic range, odd $h$, both choices in (1)–(4) and the output restriction. |
| [Finding](#finding) | [C1029 v3 factor](../../claims/Yin_C_G1029_v3.md#factor) | I checked the small multiple, fourth power, sign, inverse and coefficient bounds. |
| [Finding](#finding) | [C1029 v3 lift](../../claims/Yin_C_G1029_v3.md#lift) | I checked the kernels, interpolation, extreme cancellation, radius and the shift to an ordinary polynomial. |
| [Finding](#finding) | [C1029 v3 branches](../../claims/Yin_C_G1029_v3.md#branches) | I checked (10) at both ends and in the completion along $P$. |
| [Finding](#finding) | [C1029 v3 simple](../../claims/Yin_C_G1029_v3.md#simple) | I checked primitivity, the fixed roots and the pencil yielding a squarefree first numerator. |
| [Finding](#finding) | [C1029 v3 constant](../../claims/Yin_C_G1029_v3.md#constant) | I checked the common choice in the full interval starting at $N^{1000}$. |
| [Finding](#finding) | [C1029 v3 multiple](../../claims/Yin_C_G1029_v3.md#multiple) | I checked the forced cube, integral square divisibility of the output and the bound on $I(R)$. |
| [Finding](#finding) | [C1029 v3 bounds](../../claims/Yin_C_G1029_v3.md#bounds) | I checked the linear rounding cost, positivity and estimates through two differentiations. |
| [Finding](#finding) | [C1029 v3 arcs](../../claims/Yin_C_G1029_v3.md#arcs) | I checked (14)–(15) and their use with changed auxiliary roots. |
| [Finding](#finding) | [C858 v4 root test](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the current witness proof of (1) for the dyadic denominator and witness one. |
| [Finding](#finding) | [C1028 v1 support](../../claims/Yin_C_G1028_v1.md#support) | I checked the eventual hypotheses used for shrinking strict records only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, all leading coefficients, strict degree descent and the reciprocal specialization. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the joint height before division, vanishing finite cost and extension invariance. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked orthogonalization for the minor estimate and the normalized initial row determinants in the pole argument. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed minors producing a relation from a column basis and one extra column. |
| [Finding](#finding) | [C904 v309 statement](../../claims/Yin_C_G0904_v309.md#statement) | I matched the joint height of the given pair to the convention for (7). |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked rational pivot rows and the logarithmic length bound (6) for the two separate lists. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked (7) for the whole order-two class with weight one at arbitrary field degree. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the mass, shift inequality and determinant contradiction with the same height. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked equality of the positive order difference with the invariant pole multiplicity. |
| [Finding](#finding) | [C904 v309 shortening](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the complete selection and the exponent $36$ independently of (3). |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common analytic denominator and energy bound at the scope used in C904 v284. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the mass and index count for (1)–(2) in the pole argument. |
| [Finding](#finding) | [C147 v303 statement](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the nonempty selection of complete order classes in a common box. |
| [Finding](#finding) | [C147 v303 iteration](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the degree ranges and the role of the two Voutier bounds. |
| [Finding](#finding) | [C1025 v5 statement](../../claims/Yin_C_G1025_v5.md#statement) | I checked the specialization of (1)–(2) to two prescribed unit endpoints and length $d^5$. |
| [Finding](#finding) | [C1025 v5 factor](../../claims/Yin_C_G1025_v5.md#factor) | I checked the two one-term Taylor norms by the interior product. |
| [Finding](#finding) | [C1025 v5 projection](../../claims/Yin_C_G1025_v5.md#projection) | I checked the projection loss for each of the two ends of the same multiple. |
| [Finding](#finding) | [C1025 v5 integer](../../claims/Yin_C_G1025_v5.md#integer) | I checked the basis bound and squared rounding cost in this interval. |
| [Finding](#finding) | [C1025 v6 peaks](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the real symmetric kernel and angular bounds with the new parameters supplied in v3. |
| [Finding](#finding) | [C1025 v4 growth](../../claims/Yin_C_G1025_v4.md#growth) | I checked the volume increment at the degree and length used for the multiplier. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked disjoint integral endpoint recursions for the larger divisor. |
| [Finding](#finding) | [C986 v25 statement](../../claims/Yin_C_G0986_v25.md#statement) | I checked the threshold, length and cofactor degree supplied to the completion. |
| [Finding](#finding) | [C986 v25 basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the terminal basis bound at the same length and its use for rounding. |
| [Finding](#finding) | [Den09 mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of v1, Section 1. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading term and all multiplicities. |
| [Finding](#finding) | [Den09 height normalization finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor excluded from the total measure convention. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification of the TIFR edition. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on page 169 for the eventual irreducible units. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the inspection of pages 169–175 and the constant endpoint exception. |
| [Finding](#finding) | [Smy71 coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked why the singular endpoint is absent from the theorem application. |
| [Finding](#finding) | [Axl24](../literature/Axl24/readme.md#schur) | I used only preservation of successive spans in fourth edition 6.32 on page 201. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for content over the integers. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I used the full period at the top of page 97 for exact coefficient orthogonality. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the strict endpoints for the prime interval in the lift with $a=N^{12}$. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal exponent and prime norm convention in the inherited height formula. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked extension of embeddings and the fixed field used for rational descent. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the statement scope of the Theorem and Corollary 2 for C147 v303. |
| [Finding](#finding) | [R3304](Yin_R_G3304_v1.md#finding) | I checked the original v1 digest and the scope of the local objection. |
| [Finding](#finding) | [R3304 local remainder](Yin_R_G3304_v1.md#the-local-remainder) | I checked the exact regular term and why no absolute bound on it can be used. |
| [Finding](#finding) | [R3305](Yin_R_G3305_v1.md#finding) | I compared the v1 digest and the coverage of the circle and rank arguments. |
| [Finding](#finding) | [R3312](Yin_R_G3312_v1.md#finding) | I checked the corrected v5 input, the retained sections and the direct witness recheck. |
| [Finding](#finding) | [R3313](Yin_R_G3313_v1.md#finding) | I checked the correction, the unchanged estimates and the limits of inherited evidence. |
| [Finding](#finding) | [R3306](Yin_R_G3306_v1.md#finding) | I checked the v2 input and the comparison of unrestricted infima. |
| [Finding](#finding) | [R3307](Yin_R_G3307_v1.md#finding) | I checked the v2 binding for content, finite quotients and height conventions. |
| [Finding](#finding) | [R3308](Yin_R_G3308_v1.md#finding) | I checked the v3 input and the completion, expansion and divisor evidence. |
| [Finding](#finding) | [R3309](Yin_R_G3309_v1.md#finding) | I checked the v3 input and the recorded root-test and source limits. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the older digest and the dyadic witness calculation. |
| [Finding](#finding) | [R1497 on PS24](Yin_R_G1497_v1.md#sources-and-limits-of-reliance) | I used the PS24 v1 statement inspection of Theorem 1.1 and Proposition 1.2 for attribution. |
| [Finding](#finding) | [R1835 on Sha23](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded discrepancy in the two integration limits below Sha23 (8.1). |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the analytic denominator recheck, the initial minors and the historical digest limits. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the independent coverage of (7) and the separate reliance of (3). |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the extension and local height coverage for C904 v313. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I used the reviewed simultaneous order estimate and its statement-level Voutier inputs. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I used the reviewed shift bound for every allowed exterior index set. |
| [Finding](#finding) | [R3277](Yin_R_G3277_v1.md#finding) | I checked the completion proof coverage and the source limits inherited by the short multiple. |
| [Finding](#finding) | [R2743](Yin_R_G2743_v1.md#finding) | I checked the integral basis coverage for the multiplier at the terminal length. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the record-reduction coverage at the specialization in C1028 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the fixed record argument for the unrestricted competitors. |
