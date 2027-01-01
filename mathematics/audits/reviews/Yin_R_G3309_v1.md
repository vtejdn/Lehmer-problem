---
author: Yin
---

# Independent review of the two radical constructions in C1029 v3

## Finding

I found no mathematical gap in either construction or in the stated bounds and limitations of [C1029 v3](../../claims/Yin_C_G1029_v3.md#statement).
This finding covers the entire intermediate argument at working file SHA-256 `6840388379DB5495BDAB8A497A5D10941B6CC885756C6A0156032574C6E600FB`.
It gives no Task verdict.

Sheng Yin is the human author of this record.
I completed this review at 2027-01-01T12:34 UTC as an isolated reviewing agent with no role in developing or repairing the proof.
I received the fixed input, its digest, the mathematical objective and the requested checks from the responsible main agent.
I formed my initial findings from the candidate and the relevant mathematical bodies of the cited Claims with assessment histories withheld.
I then compared the applicable fixed decisions, review evidence and local source inspections with the precise uses below.
I received no proposer discussion or defense.

### Parameters and the prescribed factor

The half-open dyadic interval contains exactly one power of two, which is even for large $d$ since $0<\mu\le1$.
Exactly one of the two consecutive choices of $k$ gives odd $h$.
Writing $k=2dbM+\eta$ with $\eta\in\{0,1\}$ gives $N=2qbM+n\eta\asymp q^6\log q$ and $2m+nd=2N$.
In particular $q^6\le N\le q^7$ eventually.
Even for the larger $e$, the expression $(n+4)e+ng$ is $O(nd^5)$ and $k\ge20d q^5\log(2M)$.
Thus (6) holds with an absolute threshold in $d$, uniformly even when $n$ grows much faster than $d$.

The hypotheses on $P$ are exactly those needed in C1025 v5 for a free interval of length $d^5$ and two nonzero one-term blocks, each equal to one.
The inside-root product has modulus $e^{-\mu}$ at zero by reciprocity, so both Taylor norms equal $e^\mu$.
The bound in (2) there is $2e^{\mu+E_1}+2d^{10}\le3d^{10}$ since $E_1=10d^2\log d/(d^5-2d)$.
I checked the placement and rounding in that input and used its reviewed volume and integral basis estimates.
The real lifts leave the opposite endpoint free of contributions, and the rounding error has expected squared norm at most $4(d^5)^3d^5=4d^{20}$ inside the free interval.
The two prescribed coefficients therefore give degree $d^5+1$, constant term one and $\ell(F)\le3d^{10}\sqrt{d^5+2}\le d^{14}$.

The product $F(X)F(1/X)$ is symmetric, is divisible by $p_c$ in the integral Laurent ring and has extreme coefficients one.
The last factor defining $u$ increases its radius by one and is at least $d$ on the circle.
Hence $D_o$ has degree $2e$ and both ends one, and integrating $\log D\ge\log d+2\log|F|$ almost everywhere gives the measure bound in (3).
The zeros of $F$ are harmless by logarithmic integrability.
Convolution gives $\ell(D)\le1+(d+4)d^{28}\le d^{30}$.

For $c_j=(-1)^j\binom{j+3}{3}$, the relation $(j+1)c_{j+1}=-(j+4)c_j$ cancels the coefficients below $n$ in $(1+Y)\Phi'+4\Phi$.
The last coefficient $(n+4)c_n$ is positive.
Thus $(1+Y)^4\Phi-1$ is divisible by $Y^{n+1}$ over the integers and is nonnegative for $Y\ge0$.
This verifies both the inverse used in (8) and the sign used in (12).
The sum of the absolute binomial coefficients is $\binom{n+4}{4}$.
Together with $120+30n+4\le100n\le q$ and $n+4\le q$, this gives (5) in both cases, including $D=1$.

### Interpolation, rounding and the common series

Every root $\gamma$ is nonzero and simple.
At its own node the kernel numerator equals the denominator, which is at least one by pairing reciprocal terms.
Convolution gives $\ell(V_\gamma)\le1$ for the sum of absolute coefficients.
Inversion and coefficient conjugation each permute the factors, and on the circle $0\le V_\gamma\le1$.
In $1-U$ the factor for each node vanishes to order at least $n$, even for coincident directions.
This proves the real Laurent congruence and the radius bound $qb(M-1)<N/2$ with the new parameters.

In (7) the shifted terms reach radii $ng+4e+(k-4e-ng)=k$ and $ng+4e+(m-4e)=N$ with unit coefficients.
Both shifts are positive by (6), and the other terms are strictly interior.
The residues of $L_c,A_{0,c}$ modulo $p_c^n$ are both one, and their residues modulo $D^4$ are $p_c,p_c^n$.
The explicit inverse makes the ideals comaximal, so the numerator in (8) is divisible by their product over the reals.
Its extreme terms cancel at both ends.
Subtracting the denominator radius $ng+4e$ from $N-1$ gives $m-4e-1$ for the maximum radius of the symmetric quotient, a bound also valid for the zero quotient.
Paired rounding and the later changes respect that bound.

Consequently $T$ has support in $[1,2m-1]$, so $P^nT$ has no constant term and has degree at most $2N-1$.
This verifies the ends and reciprocity of $A$ in (9).
Since $P(0)=1$, clearing powers of $X$ preserves divisibility by $P^n$ in $\mathbb Z[X]$.
This proves the polynomial congruences in (1), including $A(\gamma)=\gamma^N$.

For $n=2^r$ the coefficient of $Y^i$ in $(1+2nY)^{1/n}$ for $i>0$ has 2-adic valuation $i-v_2(i!)\ge1$ because all $1-jn$ are odd.
At each odd prime the coefficient recursion divides by the unit $n$.
This checks integrality directly for the witness one in C858 v4.
The substitution $P^nT/L^n$ has positive order at both zero and infinity, with integral expansions because the two end coefficients of $L$ are one.
In every quotient modulo $P^s$, the residue $X^k$ modulo $P$ makes $L$ a unit by lifting through the nilpotent ideal.
The substitution is then divisible by $P^n$, so each truncation modulo $P^s$ uses only finitely many terms and these truncations agree under reduction.
Multiplying by $L$ gives the leading terms $1,X^{2k}$ and the common residue $X^k$ modulo $P^n$.
The formal power identity gives $A$ in all three rings.

### Squarefreeness and the order of the choices

Differentiating (9) makes $\theta A/n$ integral.
The two end coefficients of $F_1$ are $-h$ and $2k-h-d=h>0$, giving degree $2N+d$.
Differentiation of $X^{-m}AP^{-n}$ gives (11) since $m/n=h$.
Varying $t$ adds $2n\Delta t$ to $Z$ and leaves $F_1$ unchanged.

For $D=1$ the first change to $T$ is $c(X+X^{2m-1})$.
It changes $A_1/n$ by $2c$, and hence changes $[X]F_1$ by $2c$ modulo $h$.
Oddness of $h$ permits residue one, forcing content one together with $F_1(0)=-h$.
The next change adds $a(X^{m-1}+X^{m+1})$ to $T$ and preserves this residue since $m-1>1$.
It changes $F_1$ by $2aX^{m-1}P^{n+1}(X^2-1)$.

The rational function $Z$ is invariant under inversion and regular at both fixed points since $P(\pm1)\ne0$.
Its Euler derivative vanishes there.
After removing $X^2-1$, the constant member $R$ of the pencil satisfies $R(0)=h$ and $R(\gamma)=-\gamma^{N+1}P'(\gamma)/(\gamma^2-1)\ne0$ at every root of $P$.
These are all the possible zeros of $Q$, and $\deg R-\deg Q=2N-nd-m-1=m-1$.
Thus the pencil is coprime, and the leading coefficient of $R'Q-RQ'$ is the product of the leading coefficients times this positive degree difference.
Every multiple root determines just one forbidden parameter since $Q$ is nonzero there.
Thus fewer than $2\deg R$ choices fail squarefreeness, and $Q(\pm1)\ne0$ excludes at most two further choices for simplicity at the fixed points.
The interval for $a$ contains more choices than this total.

In either pencil for $A$, the direction $2nX^mP^n$ has degree $2N-m$ and vanishes only at zero and the roots of $P$.
The constant member takes the values one and $\gamma^N$ there.
The same count excludes fewer than $4N$ parameters for each pencil.
Their union misses an integer in the common interval of $10N+1$ choices for $t$.
Both auxiliary polynomials are then squarefree, and the previous numerator conditions persist.

### Divisibility after cancellation

For the second construction the residue of $A_c$ modulo $D^4$ is $(1+2nt)p_c^n$.
Here $1+2nt\ne0$, $D\equiv1\bmod p_c$ and $D_o(0)=1$, giving $\gcd(D_o,AP)=1$ over $\mathbb Q$.
Inverting $X$ and $P$ therefore loses no factor of $D_o$.
In this localization $Z-(1+2nt)$ is a multiple of $D^4$, so $\theta Z$ is a multiple of $D^3$ by the product rule.
Equation (11) yields $D_o^3\mid F_1$ and monic division gives an integer quotient.
This also distinguishes the two pairs since $D_o$ has positive degree.

Differentiating $\theta Z=nX^{-m}P^{-n-1}F_1$ and dividing by $nZ$ gives
$$
 AP^2G_2=P\theta F_1-\big(mP+(n+1)\theta P\big)F_1,\qquad
 AP^2G_1=PF_1.
$$
Both right sides are integral multiples of $D_o^2$, even if $D_o$ has repeated factors.
For the stated integer Laurent multipliers this gives $D_o^2\mid AH$ integrally.
Coprimality with $A$ first gives $H/D_o^2\in\mathbb Q[X^{\pm1}]$ since $H$ is assumed to be a rational Laurent polynomial.
Choose a monomial $X^j$ clearing its negative exponents.
Dividing $X^jAH$ by the monic $AD_o^2$ then gives $X^jH/D_o^2$ in $\mathbb Z[X]$.
For $H\ne0$ the quotient has nonnegative total measure, so
$$
 I(BG_2+CG_1)\ge m(H)-2\mu\ge2m(D_o)-2\mu\ge2\log d-2\mu.
$$
Common zeros in the ratio affect only a finite set.
This argument imposes no degree bound on the multipliers and requires the nonzero Laurent output in (4).

### Uniform estimates on the circle

The rounding and two changes cost at most $(2N+1)/2+2h+2(10N+10)\le N^2$ in coefficient sum.
Substituting (8) into (9) gives (12) exactly.
Since $q^{120}\le N^{20}$ and $n\le N$, the radius and coefficient bounds for $W$ give $|\theta^jW|\le N^{24+j}$ for $0\le j\le2$.
The symmetric Laurent polynomial $p_c$ is real on the circle, so its even power is positive away from its zeros.
The sign of $D^4\Phi(u)U$ gives $Z\ge1+2nt-N^{24}\ge nt$ there.
At a circle zero of $P$ the polynomial congruence gives $A_c=1$ directly.

Off $E$ the geometric sum and the distance to the nonnegative ray give $|V_\gamma|\le1/4$ and $|X-\gamma|\ge2/M$.
The two terms in the second derivative of $K_\gamma$ cost at most $(16b(b-1)+4b)M^2 4^{-b}$ by the radius bound on $V_\gamma$.
The product for $1-U$ has $q$ single choices and $q(q-1)$ ordered distinct choices in its second derivative.
The latter have the additional decay $4^{-2b}$ in place of $4^{-b}$.
This gives the three estimates on $U$ including the constant $16$.

For $Y=p_c^{-n}$, logarithmic differentiation gives $|\lambda|\le q(1+M)/2$ and $|\theta\lambda|\le q(M^2/4+M/2)$.
Hence the derivatives through order two of $Y$, $D^4\Phi(u)$ and $U$ are bounded respectively by $2N^2 q^{4q}$, $N^2 q^q$ and $16N^2 4^{-b}$.
At most nine terms counted with multiplicity give $288N^6 q^{5q}4^{-b}$ for $V$ and its first two derivatives.
This tends uniformly to zero since $b\ge40q\log q$ and $N\le q^7$.
For $j=1,2$ the factor $n$ in the scaled $G_j$ cancels, leaving at most $N^{7/2-j}(N^{24+j}+1)/(nt)<1$ off $E$.

The angular majorant $\log^+(\pi\epsilon/|v|)$ integrates to $\epsilon$ with probability arclength.
Taking $\epsilon=\delta$ at each root gives (14).
Off $E$ we have $Z\le4nt$, and on $E$ the extra term is bounded by $q^q|P|^{-n}$ away from poles.
Thus the error above $\log(8nt)$ in the integral is at most $q\delta(\log q+1+\log(1/\delta))$.
Since $0<\delta\le2d/M$, monotonicity of $x(1+\log(1/x))$ gives $O(qd\log q/M)$ even for overlapping arcs.
Both $\log(nt)$ and $\log(8nt)+O(qd\log q/M)$ have order $\log q$ by (6) and the permitted range of $t$.
Positivity and $Z=|A|/|P|^n\ge1$ almost everywhere give $\int\log Z\,d\nu=m(A)-n\mu=nI(A^{1/n}/P)$.

For the minimum distance take $\epsilon=\delta/s$ at the $s=2N+d$ roots of $AP$ with multiplicities.
The nearest root controls the excess over $\log(s/\delta)$, and summing the integrated excess bounds costs only $s\epsilon=\delta$.
Each differentiated logarithmic fraction has modulus at most $1/\rho^2+1/\rho$.
The weights in $\Lambda$ sum in absolute value to at most $m+2N+nd\le4N$, and the nonconstant terms have weight at most $3N$.
This gives $|\Lambda|\le4N/\rho$ and $|\theta\Lambda|\le6N/\rho^2$.
Using $\theta^2 Z/Z=\Lambda^2+\theta\Lambda$ gives the common bound $22N^{7/2}\rho^{-j}$ for the scaled quantities.
The positive logarithm is supported on $E$ up to null sets.
Equation (15) now gives $O(\delta(1+\log N+\log(1/\delta)))=O(d\log q/M)$ with absolute constants.

### Source evidence, shrinking inputs and limits

I found the source identifications and applicability sufficient at the cited interfaces.
I used the recorded primary inspections and did not re-audit the original publications.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2 supplies the probability normalization and natural logarithm.
I checked the root formula as the deduction in Den09 U001 from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2).
Removing a monomial makes the center value nonzero.
The interior corrections cancel precisely the negative root logarithms in the center value, leaving $\log|c|$ and the positive root logarithms with multiplicity.
Boundary zeros have integrable logarithms and zero correction.
This uses the centered formula with the real logarithmic modulus and avoids the defective electronic theorem display.

The pre-assessment texts through the last prose newline of C1025 v5, C1025 v6, C1028 v1 and C933 v35 match the respective candidate digests in the reviews bound below.
For C858 v4 the analogous digest `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81` differs from the earlier file digest in R1497.
I checked the current root-test argument directly as above and make no claim of byte identity with that earlier file.
C858 v4 and R1497 identify and record the statement check of Pomerat and Straub, PS24, arXiv 2406.12010v1, Theorem 1.1 and Proposition 1.2, pages 1–2.
This supplies attribution for the criterion.

For the specialization in C1028 v1 I checked only the eventual input conditions.
At degree $j$ the ceiling $\log 2$ gives coefficient bounds $2\binom ji$ including the leading coefficient, so bounded degrees admit only finitely many competitors below the ceiling.
Shrinking strict minima require $d\to\infty$.
Below the ceiling the leading coefficient has absolute value one, and strict decrease rules out a zero root or a proper positive-measure factor of smaller degree by additivity.
The monic minimizer is therefore irreducible with nonzero constant coefficient of modulus at most $e^\mu<2$.
I accept Smy71, printed page 169, at the statement and inspection scope of its local unit.
The roots are algebraic integers different from zero and one, and $e^\mu$ is eventually strictly below the real root greater than one of $X^3-X-1$.
This gives positive reciprocity, hence constant coefficient one and even degree by inverse pairing without fixed points.
The coefficient lemma's constant endpoint is excluded in the nonreciprocal branch since the common constant $1/\Lambda$ there lies strictly between zero and one.

The estimate $\log q/n\le\sqrt\mu+\log n/n$ tends to zero for shrinking inputs.
If $\mu$ stays bounded below by a positive constant then $n\asymp\log d$ and $\log(nt)/n$ stays bounded below by a positive constant.
A simple zero of either $A$ excludes an $n$-th power in the rational function field since $n>1$.
The obstruction in (4) concerns the second construction.
For the first, simplicity alone leaves simultaneous extra-pole cancellation, double poles at the roots of $P$ and bounded cost unresolved.
Neither alternative of the unrestricted total-measure problem follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1029_v3.md#statement) | I checked the polynomial class, both pairs, all uniform quantifiers, the local expansions and (1) through (4). |
| [Finding](#finding) | [Construction overview](../../claims/Yin_C_G1029_v3.md#origin) | I checked how division before rounding and the later constant enter the two constructions. |
| [Finding](#finding) | [Fourth power](../../claims/Yin_C_G1029_v3.md#factor) | I checked the prescribed ends, the measure of the divisor, the inverse, its sign and (5). |
| [Finding](#finding) | [Interpolation and rounding](../../claims/Yin_C_G1029_v3.md#lift) | I checked repeated interpolation, (6), the extreme coefficients, the quotient radius, support and polynomial congruences in (7) through (9). |
| [Finding](#finding) | [Expansions](../../claims/Yin_C_G1029_v3.md#branches) | I checked the same formal series at zero, infinity and in the completion at the ideal generated by the input polynomial. |
| [Finding](#finding) | [First numerator](../../claims/Yin_C_G1029_v3.md#simple) | I checked (11), the end coefficients, content, coprime pencil and simplicity at both fixed points. |
| [Finding](#finding) | [Common parameter](../../claims/Yin_C_G1029_v3.md#constant) | I counted the exceptional values for both auxiliary polynomials after the first numerator was fixed. |
| [Finding](#finding) | [Forced factors](../../claims/Yin_C_G1029_v3.md#multiple) | I checked coprimality, the cube, the differentiated identity, integral square divisibility and the cost for every allowed nonzero output. |
| [Finding](#finding) | [Positivity and exterior bounds](../../claims/Yin_C_G1029_v3.md#bounds) | I checked the rounding error, the sign at all circle points and the derivatives through order two in (12) and (13). |
| [Finding](#finding) | [Exceptional arcs](../../claims/Yin_C_G1029_v3.md#arcs) | I checked (14) and (15), the two logarithmic identities, the derivative integrals and the strict record application. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1029_v3.md#limits) | I checked both measure regimes, the obstruction to rational roots and the scope of the remaining questions. |
| [Finding](#finding) | [C1025 v5 completion](../../claims/Yin_C_G1025_v5.md#statement) | I applied (1) and (2) to two unit entries and free length $d^5$ under the full polynomial hypotheses. |
| [Finding](#finding) | [C1025 v5 interior roots](../../claims/Yin_C_G1025_v5.md#factor) | I checked the constant value in modulus and both one-term Taylor norms. |
| [Finding](#finding) | [C1025 v5 projections](../../claims/Yin_C_G1025_v5.md#projection) | I checked the placement of the two real lifts and the exponent at block length one. |
| [Finding](#finding) | [C1025 v5 rounding](../../claims/Yin_C_G1025_v5.md#integer) | I checked preservation of the ends and the bound on the integer correction using the reviewed basis estimate. |
| [Finding](#finding) | [C1025 v6 kernels](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the node normalization and angular inequalities and verified their use with the new multiplicity and lengths. |
| [Finding](#finding) | [C858 v4 root test](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the direct sufficiency proof for a dyadic denominator and witness one, including the attribution to PS24. |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#statement) | I checked the minimum over all integer competitors and the eventual polynomial hypotheses. |
| [Finding](#finding) | [C1028 v1 reduction](../../claims/Yin_C_G1028_v1.md#support) | I checked the initial strict record reduction and its reciprocity input. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), irreducibility, reciprocity and parity at strict drops. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and probability measure on the circle. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading coefficient, multiplicities and Laurent shifts. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign of the interior correction and integrability at boundary zeros in (1.2). |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of pages 169–175 and its endpoint qualification. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked which denominator fails for the constant functions. |
| [Finding](#finding) | [Smy71 constant terms](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked exclusion of the endpoint before the coefficient estimate is applied. |
| [Finding](#finding) | [R3276](Yin_R_G3276_v1.md#finding) | I checked coverage of the projection, integral basis and rounding estimates in C1025 v5. |
| [Finding](#finding) | [R3277](Yin_R_G3277_v1.md#finding) | I checked the supporting volume and basis bounds and the variance calculation for that same interval. |
| [Finding](#finding) | [R3283](Yin_R_G3283_v1.md#finding) | I compared the node calculation and symmetry for the original kernels of C1025 v6. |
| [Finding](#finding) | [R3285](Yin_R_G3285_v1.md#finding) | I compared the support and angular bounds for the original simple interpolation. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the witness and valuation arguments at the scope of the dyadic extraction. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked coverage of strict decreases over all integer polynomials and the Smy71 hypothesis in C1028 v1. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I compared the unit, irreducibility and parity checks in the record specialization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict minimum argument of C933 v35 through reciprocity and even degree. |
| [Finding](#finding) | [R1497 on PS24](Yin_R_G1497_v1.md#sources-and-limits-of-reliance) | I checked the recorded inspection of the v1 statements for the extraction criterion. |
