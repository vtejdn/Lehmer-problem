---
author: Yin
---

# Critical values and individual trace factors in C1022 v9

## Finding

At 2027-01-01T07:47 UTC I found no mathematical gap in the complete conditional argument of [C1022 v9](../../claims/Yin_C_G1022_v9.md#statement).
The first inequality of OpenAI's Theorem 1.1 implies the two height bounds in (1), the strict total measure bound for each indicated factor and the full rational lift alternative (2).
This review of an intermediate Claim gives no Task verdict.

I conducted the review for Sheng Yin as a separately assigned Codex agent in a fresh context with no role in developing the proof.
The SHA-256 of the entire working file was `AE959A9CE575248A1B1020947236BC483BD79488DFF8F755BDCE71DF94C008E0`.
I checked the argument through the final scope section.
I formed my initial findings from the candidate, the cited mathematical bodies with assessment histories withheld and the primary statement and local definitions in Ope26w.
I then compared the relevant input decisions, their selected findings and the cited source inspections with those uses.
I received no proof development dialogue or author defense.

### The two layers and the height convention

I checked [Theorem 1.1 on page 1](../../literature/pdf/Ope26w.pdf#page=1) of OpenAI, *Absolute spectral height inequalities on the projective line*, 14 December 2026.
The first inequality applies to every nonrational algebraic $x$ in a finite Galois extension of $\mathbb Q$ containing it.
The choice of embedding at each finite place, $\nu_v(p)=\log p$, $n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$, the chart at valuation zero and the cap $d_v=\min(c_v,\nu_v(\partial t_v))$ all agree.
At $T=2$ the divisor $T-1$ is one, and the total reality condition belongs only to the second inequality.
Only finitely many pairs are nonzero, and $j_v(x)>0$ forces $d_v<0$.

For $d_v<0$ the positive part of the difference of square roots vanishes and $b_2=d_v=-j_v(x)$.
For $0\le d_v\le c_v$ we have $j_v(x)=0$ and $2c_v-d_v\ge d_v$, so $b_2\ge(1-(\sqrt 2-1)^2)d_v\ge0$.
This includes a zero derivative under the convention $\nu_v(0)=+\infty$.
Consequently $-J_0(x)\le\sum_v n_v b_2(c_v,d_v)<2h_2(x)-0.8588$.
At every embedding the Euclidean norm of $(1,\sigma x)$ is at most $\sqrt 2$ times the maximum norm, so averaging the logarithms adds at most $\tfrac12\log 2$.
The finite contributions are identical, giving $2h(x)+J_0(x)>0.8588-\log 2>0.1656$.
With these absolute values the finite terms of $d h(z)$ supply $\log a$ for the primitive minimal polynomial of degree $d$ and positive leading coefficient $a$.

### Local differentiation and the source and target charts

I checked the [period ring on page 8](../../literature/pdf/Ope26w.pdf#page=8) and the [unit test and algebraic lifts on page 10](../../literature/pdf/Ope26w.pdf#page=10) at slot zero.
In $A=A_{\rm inf}$ the kernel of evaluation is $\xi A$, with $\xi=p-\langle p\rangle$ regular.
In $H=A[1/p]/(\xi^2)$ the kernel has square zero and division on that kernel by $\xi$ is unique modulo $\xi$.
The algebraic splitting agrees with the prescribed root lift by separability and uniqueness of the first-order correction.
Changing an integral representative by $\xi u$ with $u\in A$ changes the derivative by $-\theta(u)$, preserving its negative valuation when present and preserving integrality otherwise.

For $a=\langle t\rangle$ the hypothesis that $V(t)$ is a unit gives $V(a)^{-1}\in A$ by the evaluation test.
Writing $\delta=\widetilde t-a$, the inverse of $V(a)+V'(a)\delta$ is $V(a)^{-1}-V'(a)V(a)^{-2}\delta$ since $\delta^2=0$.
The splitting fixes the coefficients and preserves the quotient, so the coefficient of $\delta$ in the expansion is $G'(a)$.
Both $G(a)$ and $\langle G(t)\rangle$ lie in $A$ and evaluate to $G(t)$.
Their difference contributes an integral term after division and evaluation, proving (4) even when $\partial t$ has a denominator.

For a finite critical value $y\ne0$, specialize the two forms at $(c,1)$ for integral $c$ and at $(1,1/c)$ for nonintegral $c$, using $(1,0)$ at infinity.
In each case the reduction is a projective point and at least one specialized value is a unit.
If the second is a unit the original quotient gives the integral coordinate $y$, including the case of two units.
Otherwise the first is a unit and the reversed quotient gives $1/y$.
The chosen coordinates are local parameters after subtracting their values, so the local degree greater than one forces the derivative of this quotient to vanish in characteristic zero.
Thus (4) gives $j_v(y)=0$ everywhere, and (3) gives $h(y)>0.0828$ for nonrational $y$.
Zero is rational and has only the torsion lifts $\pm i$.

### Trace lifts and powers

For a nontorsion lift, $z\ne0$, $y\ne0$ and $z^2\ne1$.
At $|z|_v=1$ the trace is integral and (4) makes $(1-z^{-2})\partial z$ integral.
Its derivative factor has valuation $\nu_v(z^2-1)$, which retains both branch contributions even above $2$.
For either $|z|_v<1$ or $|z|_v>1$, take $t=z$ or $t=1/z$ respectively.
Then $|t|_v<1$, $|y|_v>1$ and $1/y=t/(1+t^2)$ has unit denominator and unit derivative since $1\pm t^2$ are units.
This forces $j_v(z)=0$.
In these cases $|z^2-1|_v=\max(1,|z^2|_v)$, proving that the right side of (5) vanishes there.

For $x=z^2$ the right side of (5) sums to $L_1(x)$ because $\Phi_1(X)=X-1$.
The argument of C345 v730 applies in the same field even if $x$ is rational or has smaller degree.
Its auxiliary product is nonzero at $x$ since $x$ has infinite order.
In the Vandermonde determinant on consecutive powers, a difference of indices $j$ occurs $N-j$ times and the discarded monomial has modulus one on the circle.
The row norm bound gives $N^{N/2}$ there, and the maximum principle applied to the polynomial and its reversal gives the bound $N^{N/2}\max(1,|x|)^{N(N^2-1)/6}$ at each archimedean embedding.
The product formula includes all finite positive parts, and each cyclotomic deficit is nonnegative by integrality and monicity.
Dividing by $N(N-1)/2=E_1(N)$ leaves weight one on $L_1$ and gives $\log N/(N-1)+(N+1)h(x)/3$.
The local formula gives $h(x)=2h(z)$ at the level of absolute heights, proving (6) without a unit or field degree assumption.

For nonrational $z$, setting $N=42$ gives the coefficient $2+86/3=92/3$.
I checked by rational arithmetic that the exponential sums through degrees seven at $0.6932$ and ten at $3.74$ exceed $2$ and $42$, respectively.
The difference $0.1656-3.74/41-(92/3)0.0024$ is $4/5125>0$.
Hence $h(z)>0.0024$ and $m(P_z)>0.0048$ since $d\ge2$.
For rational $z$ the maximum of the absolute reduced numerator and denominator is at least two, giving $m(P_z)=h(z)\ge\log 2$ directly.

### Elimination, factors and the full rational lift

I read the inclusion of monic polynomials under the stated nonconstant hypothesis.
Homogenizing to $\deg A$ leaves numerator one at $(1,0)$ in every characteristic.
At finite points multiplication by $B$ modulo the monic $A$ has determinant $\prod_{A(u)=0}B(u)=\pm1$ with multiplicities, since the successive root product basis triangularizes multiplication even for repeated roots.
The adjugate gives an integral inverse and hence an inverse after every reduction, including for $B=1$.

In v1 the primitive part of the derivative gives one quadratic for each critical point with its multiplicity in the derivative.
In v3 dividing $A'B-AB'$ by $G=\gcd(B,B')$ leaves value $-m_r A(r)(B/G)'(r)\ne0$ at a pole $r$ of multiplicity $m_r$.
Off the poles the derivative of the quotient has exactly the remaining zeros with the same multiplicities, and infinity is a pole.
In both eliminations a root of the reduced primitive derivative numerator is algebraic over the residue field and cannot annihilate the generic monic pencil, since that would force a common zero of the reduced pair.
This confirms primitivity of the determinant even if the reduced degree falls.
The root products give precisely the reciprocal quadratics with both end coefficients of the full lift equal to the positive leading coefficient of $D$.

For $h=\deg D$, at each prime let $j$ be the largest index whose coefficient in $D$ survives reduction.
The coefficient of $z^{h+j}$ in $z^hD(z+z^{-1})$ then survives, so the lift remains primitive.
Its nonzero constant term excludes a factor $z$, and a torsion root has cyclotomic minimal polynomial up to sign.
Every other irreducible factor is therefore a primitive minimal polynomial covered by (1), up to sign.
Additivity with multiplicities and leading coefficients gives the strict full bound whenever the measure is positive.
A monic linear input has lift one.

For $b=\deg B\ge1$, v5 uses the same $P$ with $L=\operatorname{lc} P$ and $\mu=m(P)$.
Its full bound covers $L>1$ and the monic cases outside $A=B^2+1$.
I checked the split at $k=b/(\deg A-b)$, integral when $L=1$.
For $k=1$ a nonzero discrepancy gives $e^{-4\mu}\le4\mu$ and hence $\mu\ge1/8$.
For $k\ge2$ the opposite exponents $m_rh_t-h_rm_t$ cancel in the product over pole pairs, leaving the nonzero integral absolute resultant in v5 (8).
For the orders $h_r$ in v5 put $N=\sum_r h_r\le\deg A-1$.
The weighted mean bound gives $2s(1+N/b)\ge\log(b^2/((\deg A-b)N))$, so $N/b\le1+1/k$ yields $(4+2/k)\mu\ge\log(k^2/(k+1))$ in the limit.
The right side is at least $\log(4/3)$ and the coefficient at most five.
Both arguments first take the area estimates at $s>\mu$ and pass only scalar inequalities to the limit.

In the simultaneous exception $L=1$ and $A=B^2+1$, the normalized numerator is $(B^2-1)U$ with $U=B'/(bG)$ monic integral and $|\operatorname{Res}(U,B)|=1$.
The fibers $B=\pm1$ give double torsion roots and any shared zeros of $U$ contribute their additional multiplicities.
The remaining pairs $B(\xi),B(\xi)^{-1}$ have $U(\xi)=0$, so $B'(\xi)=0$.
The monic resultant $Q$ has constant term of modulus one, making every $B(\xi)$ a unit and the sum of their logarithmic moduli zero.
The absolute values of those logarithms therefore sum to $2m(Q)=m(P)$, also for the empty product.
Positive $m(Q)$ requires a nonrational root since rational units are $\pm1$.
Applying (1) to $B$ itself gives this root a height greater than $0.0828$.
Its minimal polynomial divides $Q$ and has degree at least two, so it contributes more than $0.1656$.
Thus $m(P)>0.3312>\log(4/3)/5$ in the positive exceptional case.

### Scope and source evidence

The examples have critical point zero and traces $-1$ and $3$, giving primitive cube roots and real reciprocal roots off the circle, respectively.
The bounds are uniform as the map varies.
A strict new positive minimum by degree below $\log 2$ must be primitive and irreducible up to sign, since otherwise a positive factor of lower degree would already attain at most that measure.
Thus along records tending to zero, once the measure is at most $0.0048$ no root can have a trace of the stated kind.
The argument supplies no representation of arbitrary small points and leaves the unrestricted problem open.

I found the source evidence adequate for this implication.
The Ope26w inspection records conditional coverage of the opening inequality.
I used that inequality as a hypothesis and did not review the global spectral comparison.
The JT26b comparison motivates the calculation and supplies no identification with Kähler differentials or numerical bound here.
I used the local BGH21 and Smy08 inspections for absolute height, total measure and the measure-one characterization, and JT26 only for the resultant convention.
For the earlier eliminations and full bound I checked the relevant local evidence on primitive products, disk comparison and the centered Jensen formula, including integrable boundary zeros.
I did not re-audit those original publications.
The mathematical prefixes of [v1](../../claims/Yin_C_G1022_v1.md#decision-critical-values), [v3](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) and [v5](../../claims/Yin_C_G1022_v5.md#decision-all-nonexceptional-pole-ratios) through their final newline match the hashes recorded by their respective selected reviews.
I compared the elimination findings in [R3152](Yin_R_G3152_v1.md#finding), [R3153](Yin_R_G3153_v1.md#finding), [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding) and the uniform bound and exception in [R3183](Yin_R_G3183_v1.md#finding) and [R3188](Yin_R_G3188_v1.md#finding).
I also compared the [selected decision for C345 v730](../../claims/Yin_C_G0345_v730.md#decision-simultaneous-cyclotomic-norms-reviewed) and the estimate in [R562 v870](Yin_R_G0562_v870.md#finding).
I checked the uses of those inputs and the consecutive powers estimate directly.
The factor estimate uses the pointwise argument of v9.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v9 statement](../../claims/Yin_C_G1022_v9.md#statement) | I checked the exact conditional premise, both height bounds, the individual factor claim and the two full lift bounds. |
| [Finding](#finding) | [C1022 v9 first-order denominator](../../claims/Yin_C_G1022_v9.md#charge) | I matched the local conventions and checked both signs of the truncated derivative and the conversion to absolute height. |
| [Finding](#finding) | [C1022 v9 critical point](../../claims/Yin_C_G1022_v9.md#chain) | I checked the quotient expansion, the unit denominator and ramification in both coordinates at every finite place. |
| [Finding](#finding) | [C1022 v9 trace map](../../claims/Yin_C_G1022_v9.md#lift) | I checked the two branch points, both nonunit cases, the powers bound, strict constants and rational lifts. |
| [Finding](#finding) | [C1022 v9 outputs](../../claims/Yin_C_G1022_v9.md#outputs) | I checked good reduction, primitivity, multiplicities, individual factors and the exceptional unit polynomial. |
| [Finding](#finding) | [C1022 v9 scope](../../claims/Yin_C_G1022_v9.md#scope) | I checked both examples and the exclusion for varying maps and records tending to zero. |
| [Finding](#finding) | [C1022 v9 motivation](../../claims/Yin_C_G1022_v9.md#origin) | I distinguished the cited comparison from the spectral hypothesis and the calculation used here. |
| [Finding](#finding) | [OpenAI Theorem 1.1](../../literature/pdf/Ope26w.pdf#page=1) | I matched the nonrational domain, heights, weights, truncation and first strict inequality in the 14 December 2026 edition. |
| [Finding](#finding) | [OpenAI period ring](../../literature/pdf/Ope26w.pdf#page=8) | I checked the integral ring, evaluation, generator and slot zero quotient. |
| [Finding](#finding) | [OpenAI lifts](../../literature/pdf/Ope26w.pdf#page=10) | I checked unit detection, the algebraic splitting and uniqueness of division modulo the kernel. |
| [Finding](#finding) | [Ope26w two layers](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the specialization at two and the scope of the total reality restriction. |
| [Finding](#finding) | [Ope26w inspection](../literature/Ope26w/Yin_U001.md#audit-scope) | I verified the recorded limit on the inspection of the global comparison. |
| [Finding](#finding) | [Ope26w integral representatives](../literature/Ope26w/Yin_U001.md#first-order-ring) | I matched the first-order ring and integral ambiguity with the local derivative used in (4). |
| [Finding](#finding) | [BGH21 height](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute local degrees and finite terms for points with denominators. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, leading term, additivity and the torsion and zero cases. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic root product with repeated roots. |
| [Finding](#finding) | [JT26b comparison](../literature/JT26b/readme.md#critical) | I checked the role of the local charge as motivation and the limits of the comparison. |
| [Finding](#finding) | [C345 v730 statement](../../claims/Yin_C_G0345_v730.md#statement) | I checked (1) at the square with all finite places in the original field. |
| [Finding](#finding) | [C345 v730 consecutive powers](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the Vandermonde estimate, product formula, degree and weight one for the first cyclotomic polynomial. |
| [Finding](#finding) | [C1022 v1 statement](../../claims/Yin_C_G1022_v1.md#statement) | I checked the polynomial input, the primitive lift and the linear convention. |
| [Finding](#finding) | [C1022 v1 elimination](../../claims/Yin_C_G1022_v1.md#content) | I checked the determinant and the quadratic factors for every critical value with multiplicity. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I matched the rational family and the degree, normalization and finite critical divisor of the lift. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the pole removal, integral inverses, determinant content and leading coefficient. |
| [Finding](#finding) | [C1022 v3 monicity](../../claims/Yin_C_G1022_v3.md#denominator) | I checked divisibility and the unit resultant for the normalized derivative when the output is monic. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked the separation and exhaustion of the fibers used for the common integration domain. |
| [Finding](#finding) | [C1022 v3 area](../../claims/Yin_C_G1022_v3.md#area) | I checked the oriented level curves and the bound on the logarithmic coefficients for the ratio one. |
| [Finding](#finding) | [C1022 v3 discrepancy](../../claims/Yin_C_G1022_v3.md#coefficient) | I checked the first nonzero coefficient estimate giving the bound of one eighth. |
| [Finding](#finding) | [C1022 v3 exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked the two endpoint fibers and additional reciprocal pairs counted with multiplicity. |
| [Finding](#finding) | [C1022 v5 statement](../../claims/Yin_C_G1022_v5.md#statement) | I matched the full bound and the simultaneous conditions defining its exception. |
| [Finding](#finding) | [C1022 v5 orders](../../claims/Yin_C_G1022_v5.md#orders) | I checked the bound on the sum of the orders at the finite poles. |
| [Finding](#finding) | [C1022 v5 area](../../claims/Yin_C_G1022_v5.md#area) | I checked the single positive Laurent power and the first negative terms on the same level. |
| [Finding](#finding) | [C1022 v5 product](../../claims/Yin_C_G1022_v5.md#product) | I checked the cancellation of distance exponents and the remaining resultant. |
| [Finding](#finding) | [C1022 v5 bound](../../claims/Yin_C_G1022_v5.md#bound) | I checked the weighted mean estimate, scalar limit and both ranges of the integral degree ratio. |
| [Finding](#finding) | [C1022 v5 exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked the monic unit polynomial, the empty product and the exact doubling of its measure. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I matched natural logarithms and Haar probability in the earlier lifts. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum from the centered formula. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary convention at unit roots in the earlier lift calculations. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for the integral monic factors used in elimination. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary inequality used to follow separated roots in v3. |
