---
author: Yin
---

# Discriminants and absolute residues with one factor of preserved power degree

## Finding

At 2026-12-30T15:18 UTC I found **no mathematical gap** in the full statement and argument of [C933 v236](../../claims/Yin_C_G0933_v236.md#statement), including (1)–(17), the examples and the qualifications on their use.
I reviewed the 26,749-byte working file at SHA-256 `01F95F3007E9ADA8F1BD81F79E13D7F8B6EE8C9320E29833D8D54063C58165A0`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed candidate, questions to test, Task and startup context and the adoption reference for C904 v330.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories excluded.
I then checked the applicable decisions, the source inspections and the finding in R2903.
I used no proposer dialogue, author defenses or private materials.
This finding covers the intermediate Claim alone and makes no Task assessment.

### Roots and exceptional primes

Removing the possible single zero preserves the measure and leaves $1\le\lvert S(0)\rvert\le e^\lambda<2$.
Thus every nonzero root is an algebraic unit and both sums of strict logarithmic parts equal $\lambda$.
The ordered diagonal gives $2\lambda$, and for each sign the sum of minima is at most that sign's count times $\lambda$.
This gives $1/N\le r\le n/(2N)$ with the full $N$ in the denominator.
The extra squared differences at zero have product $\lvert S(0)\rvert^2=1$, giving (4) even for negative $E(S)$.

If $\mu=0$, all conjugates of the chosen unit have modulus one, so the integral polynomials on the powered conjugates have bounded coefficients and only finitely many roots occur over all powers.
This contradicts nontorsion.
All $d$ conjugates remain distinct under every power, so $m(P_a)=a\mu$ and unequal exponents give coprime minimal polynomials.
For strict records below $\log 2$, a zero root or a proper factorization would give a lower degree competitor of positive measure at most $\mu$.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^a)$, extensions of each embedding of $L$ have the same modulus on $\alpha$.
The norm $\beta=\mathrm N_{K/L}\alpha$ therefore has minimal polynomial of measure $\mu/[L:\mathbb Q(\beta)]>0$.
A proper subfield $L$ contradicts the strict decrease even if the measure stays equal.
This verifies the application to records without requiring minimality elsewhere.

In $\beta^q=\alpha_i^p$ the degree of $\beta$ is at least $d$ and the ratio of absolute heights is $p/q$ even if taking the power lowers the degree of $\beta$.
The allowed $q$ make this a reduced fraction, including $q=1$.
The ratio is constant on the factor containing $\beta$ and recovers a unique numerator prime.
It excludes $P$ and all torsion factors.
Charging one distinct factor of degree at least $d$ outside $P$ per prime gives (5) for the union over all $q$.
An intersection at the same prime needs no such charge.

### Layers and cross terms

In C933 v232 take the base $S$, degree $n$ and exponent $p$.
The columns with exponents $j-1+ph$ for $0\le h<\deg F_{p,j}$ use distinct residue classes for distinct layers since $b_y\le p$.
Inverting each fiber Vandermonde leaves the layer Vandermondes on the block diagonal, with entries below those blocks zero.
All these determinants are nonzero, hence the integral remainder determinant has modulus at least one.
The squared modulus of the determinant in a fiber is at most $b_y^{b_y}\lvert y\rvert^{b_y(b_y-1)/p}$.
For fixed fiber size the product of the moduli $\lvert y\rvert$ is one by Galois invariance and the unit property.
This gives (6) with loss $\sum_y b_y\log b_y\le n\log p$, including singleton fibers and degree-one layers.

Writing $f=t+(f-t)$ and $g=t+(g-t)$ gives (7) with the factor two from ordered pairs.
The excesses have disjoint supports and are constant on whole orbits.
Each pair of such orbits contributes its constant weight product times the logarithm of a nonzero absolute integer resultant.
This justifies discarding orbit pairs even when some individual distances are below one.

At a nonexceptional $p$ the entire $P_p$ orbit is new to the current maximum, even if it occurs again in higher layers for $p$.
On $P$ the maximum before this step is one, so the retained excess is at least $1-c_p$ even when $D_p$ contains $P$.
Frobenius on the full powered list gives $P_p-P\in p\mathbb Z[X]$ since the coefficient quotients are rational algebraic integers.
Monicity and coprimality then give $\lvert\operatorname{Res}(P,P_p)\rvert\ge p^d$.
Thus the retained term is at least $2d c_p(1-c_p)\log p$, allowing zero gain at $c_p=1$.

Together the maximum and the saved minimum preserve the pointwise sum and the sum of squares.
Counting every higher layer separately gives exactly $n c_p^2$ in the sum of squared weights for the original prime list and $c_p b_y$ at $y$ in the sum of weights.
Consequently (8) uses the loss $n c_p^2\log p$ once per prime and (9) includes all multiplicities.
Coincidences between other images never require a resultant of two identical factors.

### Radial comparison

The kernel in C147 v272 (7) is a sum of a rank-one kernel and integrals of rank-one kernels for the two strict signs.
Multiplication by the angular phases preserves positivity, and $b=e^{-2v}<1$ makes the logarithmic series absolutely convergent.
The diagonal bound follows from $1-b\ge v/2$ for $0<v\le1/n$.
Off the diagonal $\lvert1-b\xi\rvert^2\ge b\lvert1-\xi\rvert^2$ costs $v$ and the remaining distance contributes $\max(s_x,s_y)-\log\lvert x-y\rvert$.
The linear part of the ordered off-diagonal maximum sums to
$$
 \left(\sum_x w(x)\right)\sum_x w(x)s_x-\sum_x w(x)^2s_x=0
$$
because each orbit consists of conjugate units with constant weight.
This proves (10) separately on each list of distinct points, including a zero list.

The mass and absolute-difference kernels have entrywise nonnegative coefficients, so adding all cross terms between lists is an upper bound.
Equation (9) gives mass $nC$ and absolute logarithmic moment $2\lambda H$.
The half-difference identity subtracts the full ordered $J$ sum, including repeated powered values whose actual difference is zero.
Keeping just prime pairs gives a saving at least $2N\lambda r\sum_{p,q}c_pc_q\min(p,q)$, including $p=q$.
Combining with (8) gives (11).
After division by $N$, (4) controls $nRE(S)/N$ by $RE(T)$ directly.
Only nonnegative costs are enlarged using $n/N\le1$, so the saving in (12) keeps its full coefficient.

### Prime optimization and uniform error

C147 v277 Theorem 2 allows the independent real parameter $u=\lambda/\rho$ and the whole closed range of $r$.
The base contributes one to $R$.
With $c_p=t f(p/Z)$, the identities $tL/M=t^2$ and $ut^2 Z/M=t^4$ give precisely its single and double integrals.
At modulus one the prime count gives $t^2\pi(bZ)\to 3b/2$ for each fixed $b>0$.
The bounded integrands on the atoms permit omission of a neighborhood of zero at a cost tending to zero with its length.

I checked the uniformity of the optimization used in (13).
A fixed small test function on $[1,2]$ gives a positive score uniformly in $r$.
In the rescaled problem the Jensen bound in v277 (6) forces positive mass bounded away from zero and bounded first moment for scores above this test level.
Since $B_r(z,z')\ge z$, the cross terms with the retained mass dominate the linear term beyond an absolute cutoff.
The score attains its maximum on the finite set of primes up to that cutoff, and the coordinate equation bounds $c_p/t$ uniformly even on the smallest atoms.
Together with the prime count this gives $c_p\le1$ eventually and all of (14).

For a convergent subsequence of parameters the coordinate equation passes to the limit by equicontinuity away from zero and the preceding control at zero.
Writing $g=3/2$ and $K_*$ for the limiting score, integration against the maximizing weights gives $K_*=\int f$ in the limit.
The profile on its positive interval $[0,a)$ has $K_* f''=-2rg f$, $f'(a)=-g$ from the left and $f'(0)=-g(1-2r)$ from the right.
For $r>0$ monotonicity fixes $\omega a=\theta\le\pi/2$ for $\omega^2=2rg/K_*$.
The equation at zero gives $\omega^3=g^3(\theta-\sin\theta\cos\theta)$, hence the factor $4r/3$ in the numerator of $K(r)$.
The linear solution at zero gives $ga^2/2=12^{-1/3}$ with $a=(2/3)^{2/3}$, agreeing with the expansion $\theta-\sin\theta\cos\theta\sim 2\theta^3/3$.
At $r=1/2$ the formula gives $(2/3)(2/\pi)^{2/3}$.
Continuity and subsequence uniqueness give uniform convergence and a positive minimum.
The optimal coefficient concerns this prime score, with no assertion of attainment by polynomial discriminants.

The loss from the quadratic part of the gain is $O(\rho L)$.
The exceptional linear terms cost $O(\rho\,\#\mathcal E\,tL)=O(tL)$ even for unbounded $N/d$.
At $v=u/(nL)$ the layer and diagonal costs are $O(L)$ and $nvC^2=O(t/L)$.
Expanding $CH=(C-1)(H-1)+C+H-1$ gives the prime kernel plus the stated base cost $2\lambda(C+H-1)=O(\rho L)$.
These estimates give (15) with an absolute error before division by $R\ge1$, proving (1).

For $\rho\ge\sqrt\lambda$ the error in the coefficient in (2) is bounded by an absolute constant times
$$
 \sup_{0<s\le\sqrt\lambda}\eta(s)+1/L(\lambda)+\lambda^{1/3},
$$
using boundedness of $\rho^{4/3}\lvert\log\rho\rvert$.
For $\rho<\sqrt\lambda$ the coefficient itself is $O(\lambda^{2/3})$ and the squared Vandermonde row bound gives $E(T)\ge-2(1-1/N)\lambda$ even with a zero root.
Thus the error is uniformly small in units of $M(\lambda)$ and can dominate the leading term for small $\rho$.
The bound $\rho\ge1/A$ for fixed $A$ gives the asserted eventual positive lower bound.

### Examples and residues

In $P P_5 P_3(X^2)$ the height ratios $1,5,3/2$ separate the three simple root sets.
The degree is $4d$ and the measure is $9\mu$.
The last factor supplies both square roots of every root of $P_3$, so $3$ occurs at $q=2$ and $5$ at $q=1$.
The reduced ratios exclude every other prime.
For each allowed $j$ separately, adjoining $X^{2^j}-1$ adds at most $d$ roots of height zero and at least $j+1$ irreducible factors by the pairwise coprime displayed factors, including $j=0$.
The product with one $P_p$ for each prime in a finite set gives equality in (5), also for the empty set.
These tests of the count apply independently of the size of the measure, with the stated small-measure hypotheses required for the asymptotic bounds.
For $k=\lfloor\mu^{-1/2}\rfloor$ one has $k>1$ eventually and $(1+k)\mu\le\mu+\sqrt\mu$, giving the claimed unbounded ratio along the assumed sequence.

The absolute derivative product is $\Delta(T)$ and the value product for $F$ is the absolute nonzero integer resultant.
Comparing the arithmetic and geometric means over all $N$ simple roots proves (3) with the $\log N$ term, including a possible zero root and arbitrary numerator degree.
A cancelled monic common divisor is integral and monic division preserves the integral coefficients of both quotients.
Restricting to $P$ inserts the additional divisor $\lvert\operatorname{Res}(P,B)\rvert$ for $T=PB$ by the derivative identity, with the negative sign shown in the candidate.
The full estimate gives no corresponding bound on this loss or on cancellation on the circle.

### Additional denominator

I used C904 v330 (2) for the $n$ distinct nonzero units of $S$.
Its mathematical body before assessment with one terminal line feed matches the 13,685-byte SHA-256 input recorded in R2903.
The selected decision adopts that finding for the evaluation theorem and its applications.
The estimate at distinct arguments allows reducible $S$, arbitrary field degree and $e=0$.
The earlier irreducibility and separation assumptions enter only the applications in C904 v330 (3).

Each embedding permutes this root set and all finite root costs vanish, so $\mathcal H=\lambda$ and the averaged logarithm of the absolute discriminant is $\log\Delta(S)$.
Multiplying by $X^\epsilon$ is invertible in the Laurent ring.
At each root the cleared numerator $SQf$ thus has nonzero value $S'(z)Q(z)\gamma_z$.
At finite primes its modulus is at most $\|Q\|_{\mathfrak p}\|f\|_{\mathfrak p}$ by multiplicativity of the coefficient norm and the unit property for negative powers as well.
The product formula with the stated ideal norms and the average over all embeddings, counting both members of each complex pair, gives
$$
 E(S)\le C_\gamma+\frac1l\sum_{\mathfrak p}\log^+\|Q\|_{\mathfrak p}
        +\frac1n\sum_z\mathbb E_\sigma\log\lvert\sigma(Q(z))\rvert .
$$
Both extra terms vanish for $Q=1$.
The bounded joint height and the evaluation estimate give (17) in general.
The arithmetic and geometric mean comparison for $n\lvert\sigma(\gamma_z)\rvert$ at each embedding gives the claimed sufficient upper bound on $C_\gamma$.

Applying (2) of the candidate afresh to $S$ uses $d/n\ge1/A$ and its own radial statistic.
Hence $E(S)\gg_A M(\lambda)$ and $\log E(S)+L(\lambda)=o(E(S))$.
For $e/n<E(S)/\lambda$ this absorbs the logarithmic loss, including $e=0$ with $\log^+0=0$.
The constant term and the upper bound on $C_\gamma$ can also be absorbed eventually, giving $e\lambda/n\gg_{H_0}E(S)$.
The complementary case gives the same bound immediately.
Since $n\ge N/2$, the second constant in (16) can depend on $A,H_0$, while the threshold can also depend on the bound for $C_\gamma$.

### Source evidence and scope

I checked the selected Claim decisions at the interfaces below and used R2903 for the established evaluation estimate within its recorded scope.
I checked the retained source evidence for the total measure including the leading coefficient, the degree divisor in absolute height, the monic resultant and the polynomial discriminant.
Degree preservation on $P$ avoids the multiplicity problem for powered minimal polynomials identified in Smy08 U001.
I accepted Ked07 Theorem 4 at its inspected statement scope with modulus one and a fixed error exponent greater than one.
I found no missing source input for these uses.
I did not re-audit the original source proofs or the internal dependencies of the earlier evaluation theorem.

For a torsion choice, powering to its order forces $d=1$.
The coefficient bounds $\binom Nj e^\lambda$ then preclude a positive shrinking sequence at bounded $N/d$ and force $1/N\to0$ on any such sequence of unrestricted degrees.
The Vandermonde bound then gives (2) for this limiting case without the height ratio argument.
For the stated nontorsion setting, $E(T)\le\log N$ follows from the nonzero integral discriminant.
The estimates retain that degree dependence and permit arbitrarily large correcting degrees under the stated joint height hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v236 opening](../../claims/Yin_C_G0933_v236.md#origin) | I checked which intersections the comparison needs and the scope of the earlier separated case. |
| [Finding](#finding) | [C933 v236 statement](../../claims/Yin_C_G0933_v236.md#statement) | I checked every hypothesis, normalization, uniformity assertion, residue inequality and degree conclusion. |
| [Finding](#finding) | [Nonzero roots](../../claims/Yin_C_G0933_v236.md#units) | I verified the unit conclusion, both endpoints for the statistic and (4) with or without a zero. |
| [Finding](#finding) | [Excluded primes](../../claims/Yin_C_G0933_v236.md#exceptions) | I verified the union in (5) over all allowed exponents and the degree cost per distinct prime. |
| [Finding](#finding) | [Power fibers](../../claims/Yin_C_G0933_v236.md#layers) | I checked the full discriminant product in (6) and its loss for unequal fiber sizes. |
| [Finding](#finding) | [First layers](../../claims/Yin_C_G0933_v236.md#split) | I checked (7)–(9), the ordered orbit contributions, Frobenius gain and preservation of every higher layer. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0933_v236.md#radii) | I checked positivity, diagonal removal, repeated images and the full-degree normalization in (10)–(12). |
| [Finding](#finding) | [Rescaled weights](../../claims/Yin_C_G0933_v236.md#weights) | I checked (13)–(14), the density, optimization, endpoint constants and uniform admissibility of the weights. |
| [Finding](#finding) | [Uniform error](../../claims/Yin_C_G0933_v236.md#error) | I checked all costs in (15) and both ranges of the degree ratio in deriving (1) and (2). |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0933_v236.md#boundary) | I checked the exact exceptional sets, torsion additions, equality cases and varying measure ratios. |
| [Finding](#finding) | [Absolute residues](../../claims/Yin_C_G0933_v236.md#residues) | I checked (3), the pole at zero, unrestricted numerator degree and monic cancellation. |
| [Finding](#finding) | [Additional denominator](../../claims/Yin_C_G0933_v236.md#correction) | I checked (16)–(17), the finite norms, evaluation hypotheses, constant case, absorption and dependence of constants. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v236.md#limits) | I checked the torsion qualification, mixed resultant, degree dependence and limits on cancellation. |
| [Finding](#finding) | [C933 v231 statement](../../claims/Yin_C_G0933_v231.md#statement) | I compared the prior separation condition and the scope of its product estimate. |
| [Finding](#finding) | [C933 v231 weights](../../claims/Yin_C_G0933_v231.md#weights) | I checked the ordered expansion in (5) and the use of disjoint excess orbits. |
| [Finding](#finding) | [C933 v231 radii](../../claims/Yin_C_G0933_v231.md#radial) | I checked why (7) applies separately to each list here without separation of the bases. |
| [Finding](#finding) | [C933 v232 statement](../../claims/Yin_C_G0933_v232.md#statement) | I matched the first line of (1) to the nonzero part of the denominator and each prime exponent. |
| [Finding](#finding) | [C933 v232 columns](../../claims/Yin_C_G0933_v232.md#columns) | I checked the triangular determinant identity and integrality of the nonzero minor. |
| [Finding](#finding) | [C933 v232 discriminants](../../claims/Yin_C_G0933_v232.md#entropy) | I checked the fiber norm bound and cancellation of the moduli within each size class. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality through the given degree and the reduction to an irreducible unit. |
| [Finding](#finding) | [C933 v178 powers](../../claims/Yin_C_G0933_v178.md#inputs) | I verified the relative norm argument for every positive exponent. |
| [Finding](#finding) | [C147 v277 statistic](../../claims/Yin_C_G0147_v277.md#statement) | I checked the ordered minimum statistic and both definitions of the coefficient. |
| [Finding](#finding) | [C147 v277 Theorem 2](../../claims/Yin_C_G0147_v277.md#score) | I checked the real parameter range, uniform supremum and bounded prime support in (3). |
| [Finding](#finding) | [C147 v277 compactness](../../claims/Yin_C_G0147_v277.md#proof) | I checked (5)–(6), the moment bounds and existence of a maximizer on a common rescaled interval. |
| [Finding](#finding) | [C147 v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | I checked the coordinate inequality at zero, the atom bounds and the limiting equation. |
| [Finding](#finding) | [C147 v277 profiles](../../claims/Yin_C_G0147_v277.md#profile) | I checked the sine and linear profiles and the coefficient at both ends of the interval. |
| [Finding](#finding) | [C147 v277 weight sums](../../claims/Yin_C_G0147_v277.md#application) | I checked the three size estimates with the base retained and the measure parameter replaced by the rescaled value. |
| [Finding](#finding) | [C147 v272 positivity](../../claims/Yin_C_G0147_v272.md#statement) | I verified the bounded coefficient argument for the chosen nontorsion unit. |
| [Finding](#finding) | [C147 v272 arithmetic and kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the full powered list in the congruence and the positive kernel identity (7). |
| [Finding](#finding) | [C147 v274 density](../../claims/Yin_C_G0147_v274.md#density) | I checked the prime interval asymptotic including the left endpoint zero. |
| [Finding](#finding) | [C904 v330 evaluation](../../claims/Yin_C_G0904_v330.md#statement) | I checked the hypotheses of (1) and (2) for the nonzero root list and the distinction from the applications of (3). |
| [Finding](#finding) | [C904 v330 ordinary evaluations](../../claims/Yin_C_G0904_v330.md#regular) | I checked the constant case and the scope of the ordinary evaluation bound before common zeros are treated. |
| [Finding](#finding) | [C904 v330 circle estimate](../../claims/Yin_C_G0904_v330.md#circle) | I checked how the uniform moment bound is used at the cancelled arguments. |
| [Finding](#finding) | [C904 v330 sampling](../../claims/Yin_C_G0904_v330.md#sample) | I checked the dependence of the summed height bound on the number, heights and distinctness of the arguments. |
| [Finding](#finding) | [C904 v330 finite costs](../../claims/Yin_C_G0904_v330.md#residues) | I checked the product formula, the unit evaluations and the exact specialization to a denominator equal to one. |
| [Finding](#finding) | [C904 v330 full lists](../../claims/Yin_C_G0904_v330.md#entire) | I compared the original two applications and the absorption argument with the present discriminant input. |
| [Finding](#finding) | [C904 v330 decision](../../claims/Yin_C_G0904_v330.md#decision-evaluation-height) | I verified the adopted scope and selection of R2903 for the evaluation theorem. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked finite normalization, multiplicativity on Laurent fractions and the field degree in the product formula. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, multiplicities and circle zeros in Section 1 of arXiv 0905.0604v1. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention and the Vandermonde bound (33) in Section 9 of arXiv math/0701397v2. |
| [Finding](#finding) | [Smy08 U001 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree divisor and the embedding normalization in Sections 1–4 of arXiv math/0701397v2. |
| [Finding](#finding) | [Smy08 U001 multiplicity](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | I checked why the degree hypothesis permits the minimal polynomial in the prime congruence. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product formula for resultants in the conventions of Section 2 of arXiv 2610.33631v1. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on printed page 3 of the Spring 2007 edition for the sole use at modulus one. |
| [Finding](#finding) | [R2903 finding](Yin_R_G2903_v1.md#finding) | I verified the matching C904 v330 body and the independent coverage of evaluation heights, the finite costs and the original applications. |
