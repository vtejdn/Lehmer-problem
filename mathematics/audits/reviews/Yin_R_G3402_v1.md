---
author: Yin
---

# Exact orbit values and logarithmic savings in C1036 v6

## Finding

I found no mathematical gap in (1) through (4) or in the stated limits of the construction.
One common precision works for every subset, and the change of coefficients preserves each original value at every pair.
The logarithmic saving is relative to the finite weight and applies to selections of positive weight.
This finding covers the intermediate claim only and gives no Task verdict.

I completed this review at 2027-01-01T18:09 UTC as an isolated Codex reviewer for Sheng Yin, the human author of this record.
I had no role in developing or repairing the proof.
I checked the entire 12,656-byte working file `mathematics/claims/Yin_C_G1036_v6.md` with SHA-256 `7F57817081926A0E37D9FC5642A4CDBBE4A0254308E290ADC6DD2000EF0933A6`.
I received the fixed input, objective and review scope without development dialogue or author defenses.
I formed my first findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the cited projection passage that follows the assessment material in C570.

### Exact orders and values

The minimal polynomial of a unit is monic and irreducible over the integers, and each conjugate and its inverse are algebraic integers.
Transitivity gives all $d$ first coordinates with $1\le m\le d$ distinct second coordinates above each.
Vanishing on each fiber forces all $m$ coefficients in $Y$ to vanish at the corresponding first coordinate, and their degrees below $d$ then force them to vanish identically.
This proves invertibility of $V_0$ and applies modulo each selected prime by squarefree reduction.
The determinant square is a rational algebraic integer by row permutation, so $D=|\det(V_0)^2|$ is a positive integer prime to all selected primes.
A nonzero rational polynomial in the original rectangle has no zero orbit value, since a single zero propagates to all rows.

I checked the simultaneous interpolation used from C1036 v4, (2).
The matrix $V_0^{-1}\operatorname{diag}(y-x^p)V_0$ is rational and integral at $p$ by equivariance and invertibility modulo $p$.
The $d!$-fold Frobenius fixes all residue roots, so the exponent $p^{d!}-1$ makes each unit difference congruent to one.
An error of positive order $b$ gains at least $\min(1,(p-1)b)$ under each further $p$th power, including for $p=2$.
The powers of a difference on $J_p$ tend to zero.
Subtracting the limiting matrix from the identity gives the projector onto the selected evaluations in coefficient coordinates over $\mathbb Z_p$, by completeness.
Its image has rank $l_p=|J_p|$.
Lifts through the complementary projectors of bases modulo $p$ form a basis with unit determinant.
Both evaluation changes preserve the order threshold, so precisely $l_p$ coordinates must vanish modulo $p^t$.
Integer vectors cover the residue classes in this basis, giving index $p^{t l_p}$.

For $n\mid t$, the box with endpoints $0$ and $C=p^{t l_p/n}$ in every coordinate has more than $C^n$ points.
The resulting nonzero difference has length at most $nC$.
The normalized complex values have moduli bounded by $2n e^{2d\mu}$ and their product in modulus is the positive integer $h=|\prod_\lambda z_{p,t,\lambda}|/C^n$.
This bounds $h$ above and each normalized modulus away from zero independently of $t$.
For each $q$ the surplus orders are nonnegative and sum to $v_q(h)$.
Two minimal terms must tie in the monic integral equation formed from all $n$ orbit values, so every surplus has denominator at most $n$.
Thus only finitely many arrays occur, including the orders at primes outside the selected set.

Matching these arrays at $t>t'$ cancels the surplus separately at every pair and every chosen place.
For $q\mid D$ we have $q\ne p$, so the denominator order is at most $v_q(h)$.
Matching coefficients modulo $Dh$ makes each quotient congruent to one to order at least $v_q(D)$, even for fractional denominator orders.
Products preserve this congruence.
Equivariance makes the inverse coordinates rational, and applying $V_0^{-1}$ to the difference from one costs at most $v_q(D)/2$ by cofactors.
The coordinates are therefore integral at every rational prime.

The complex grid in v4 matches all normalized values for all selected primes at the same two precisions.
For tolerance $\tau<1$, $r$ primes and $H_0=1+\sum_{a,b}|(V_0^{-1})_{ab}|$, the lower bound on the divisors gives relative quotient error at most $\tau/(4rH_0)$.
Each subset product then has normalized error at most $e^{\tau/(4H_0)}-1\le\tau/(2H_0)$, so inversion gives coefficient error below $\tau$.
Arbitrarily wide spacings divisible by $n$ force arbitrarily large common differences $s$ by finiteness of the joint data.
The same individual quotients give multiplication on disjoint unions and exact order $s$ on the selected graphs with order zero elsewhere.
Ignoring empty graphs amounts to intersecting each subset with the same set of active primes.
If all graphs are empty, the constant one works throughout and the positive-weight assertions are vacuous.

### Lifting in the given support

In $M=V_0^tV_{\mathcal S}$ every entry is a Galois invariant sum of algebraic integers, including for negative exponents because the roots are units.
The ordinary transpose $V_0^t$ is invertible, and the original columns have determinant $\det(V_0)^2$ in $M$.
Thus $M$ has rank $n$ and its real nullspace consists exactly of real vectors with zero complex evaluations.
Rational elimination and denominator clearing give integral vectors spanning that real space, which suffices for arbitrary real $A-1$ and includes the case of zero nullity.

Rounding $C_s(T)t_j$ changes the normalized coefficient vector by at most $\sum_j\|B_j\|_1/(2C_s(T))$ beyond the original approximation error.
Each positive weight has $C_s(T)\ge 2^{s/n}$, so a single sufficiently large available $s$ makes this contribution at most $\epsilon/2$ after choosing $\tau<\min(1,\epsilon/2)$.
All corrections are supported in $\mathcal S$ and evaluate to zero exactly.
This preserves nonvanishing, all the finite orders and every multiplicative identity of the orbit values.
The separate representatives $G_T$ retain their original rectangle and approximation to one.

### Projection, powers and spans

For the $K$ columns of the enlarged rectangle, $MM^t$ is positive definite over the reals.
The rational symmetric idempotent $M^t(MM^t)^{-1}M$ has trace $n$ and kernel equal to the evaluation kernel.
It plays the role of the complementary projection $I-\Pi$ in C570, (6)–(7).
Summing squared projected coordinate lengths gives $n$, hence one is at most $n/K$ in squared length.
Its evaluation equals the corresponding monomial, which never vanishes on the orbit.
Shifting by its inverse monomial gives $H=1$ there and preserves $\|H\|_2\le\sqrt{n/K}$.
Cauchy–Schwarz on at most $K$ coefficients gives $\|H\|_1\le\sqrt n$.

The support intervals for $H^k$ have lengths $k(U-1)$ and $k(V-1)$ and both contain zero.
Adjoining the original rectangle adds at most $d-1$ and $m-1$ to the respective spans.
Submultiplicativity of coefficient length and rounding with tolerance $\delta\le\epsilon$ give the first bound of (2).
For $k=1$ the coefficient error in quadratic norm is also at most $\delta$.

For a nonzero Laurent polynomial $G$, clearing powers preserves its modulus on the torus.
Outside the finite zero set of the leading coefficient $g(X)$ in $Y$, the slice integral is at least $\log|g(X)|$.
The positive part is bounded by $\log\max(1,\|G\|_1)$, and subtracting the integrable lower bound controls the integral of the negative part by Tonelli's theorem.
Thus logarithms are integrable even in the presence of torus zeros.
Orthogonality of distinct characters identifies quadratic mean with coefficient norm.

For a positive weight and $f=F_T/C_s(T)$ the uniform error gives $|f|^{1/k}\le |H|+\delta^{1/k}$ by the binomial expansion.
Applying concavity to $|f|^{2/k}$ on Haar probability and then the quadratic mean triangle inequality yields
$$
m(F_T)-W_s(T)
\le \frac{k}{2}\log\int |f|^{2/k}\,d\nu
\le k\log\big(\sqrt{n/K}+\delta^{1/k}\big).
$$
Since $k$ is fixed before $s$, imposing $\delta^{1/k}\le\sqrt{n/K}(e^{\epsilon/k}-1)$ is possible and gives exactly the additive error in (2).
This step needs no lower bound for $|H|$ on the torus.

For the strict minima in C933 v35, (9), a measure below $\log 2$ forces a unit constant coefficient after a zero root is excluded by strict decrease.
A proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Thus the assumed shrinking records eventually meet the unit and irreducibility hypotheses.
With $U=2d$ and $V=2m$, we have $K=4n$ and $(D_1+D_2)\mu/d\le(4k+2)\mu$.
Taking $\epsilon\to0$ separately along the sequence gives (3) for all positive weights together when $k\to\infty$ and $k\mu\to0$.
This implication assumes the shrinking sequence and uses no reciprocity or degree assertion for powers.

### Unrestricted spans and the comparison

For fixed $h$, two close power tuples on the product of the circles give a positive difference $l$ with every required $x^l$ close to one.
Continuity of the finite average then gives the weighted error below $\delta/4$ at the circle roots.
Distinct exponents give length one and quadratic norm $1/\sqrt h$ for $B$.
Taking $B=0$ handles the case without circle roots.
At each root exactly its own Lagrange basis polynomial takes value one and its Laurent factor also equals one.
Conjugate choices give real coefficients.
After fixing $B$, the length of each correction off the circle is $|1-B(x)|\|L_x\|_1 |x|^{-a_x}$, which tends to zero with the prescribed sign of $a_x$.
Consequently $A_0(x)=B(x)+1-B(x)=1$ at every root.
The total correction length is below $\delta/2$, so the triangle inequality gives (4), including the smaller length bound when $B=0$.
Evaluation at any circle root forces length at least one.

For any requested saving $L>0$, choosing $2\delta\le\min(\epsilon,e^{-L})$ and using (1) gives normalized length at most $1+\epsilon$ and quadratic norm at most $2\delta$ at every positive weight.
Concavity gives $W_s(T)-m(F_T)\ge L$.
The support can depend on $\delta$ without any bound in terms of the original degree.

To check the last limitation, fix a support and take a sufficiently small tolerance so that one nonzero coefficient of $A$ stays bounded away from zero in $F_T/C_s(T)$.
After a Laurent shift into a fixed rectangle of degrees $a,b$, the root formula bounds each coefficient of $F_T$ by $2^{a+b}e^{m(F_T)}$.
Indeed a coefficient in $Y$ is bounded on each regular slice by $2^b$ times the exponential of its slice integral, and integrating that logarithmic inequality permits the same coefficient estimate in $X$.
Thus $m(F_T)\ge W_s(T)-O(1)$ for this fixed support and tolerance, even when the chosen saving is large.
The finite weight can grow without bound.
The unnormalized coefficient height remains uncontrolled.
C1028 v20 concerns a joint log maximum for two polynomials with a prescribed local leading term of their quotient, including order $-1$ for a simple pole.
The bound for one torus integral here gives no such joint estimate.

### Source evidence and review scope

I found the source evidence adequate for these uses.
I accepted the local inspections of Den09, arXiv v1, Section 1, pages 1–2 for normalization and Hay59, TIFR edition, Part I, (1.2), pages 3–4 for the centered Jensen formula.
Removing zeros at zero permits its use at radius one.
The interior corrections cancel the negative root logarithms, leaving the leading coefficient and all multiplicities, with integrable boundary zeros contributing zero correction.
This is the deduction in the Den09 unit and uses the centered formula unaffected by the general display issue recorded for Hay59.
Mil22, 2022 book, Theorem 3.10 and Remark 3.14, pages 44–46 supply the fixed field and transitivity facts for the characteristic zero splitting field.
I checked the interfaces from these local records without reauditing the original publications.

The first 15,602 bytes of C1036 v4 match the SHA-256 recorded by R3395 and R3397, and the first 27,255 bytes of C933 v35 match R1890.
I compared those findings at the interpolation and strict-minimum steps after my own checks.
The quantitative bound on the number of starting precisions in v4 is unnecessary here.
C570 supplies the projection precedent and C1028 v20 specifies the scope of the final comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v6.md#origin) | I checked the change from the original rectangle to a larger support with the same orbit values. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v6.md#statement) | I checked normalization, integrability, all quantifiers in (1)–(3), zero weights and simultaneous choice. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the real kernel, integral spanning vectors, support and exact preservation of every value. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1036_v6.md#projection) | I checked the rational projection, trace average, Laurent shift and both coefficient estimates. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1036_v6.md#powers) | I checked the enlarged support, order of choices, logarithmic inequality and uniform limit. |
| [Finding](#finding) | [Arbitrary spans](../../claims/Yin_C_G1036_v6.md#long) | I checked simultaneous recurrence, interpolation, real coefficients, (4) and the arbitrary saving. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v6.md#limits) | I checked the dependence on precision and spans and the distinction between the difference and the total measure. |
| [Finding](#finding) | [Original representatives](../../claims/Yin_C_G1036_v4.md#statement) | I checked the normalization, exact orders, common differences and multiplication in (2). |
| [Finding](#finding) | [Evaluation matrix](../../claims/Yin_C_G1036_v4.md#matrix) | I checked injectivity, Galois descent and the integral coordinate criterion (4). |
| [Finding](#finding) | [Single prime](../../claims/Yin_C_G1036_v4.md#single) | I checked the local projector, index, box and bounds on every normalized value. |
| [Finding](#finding) | [Surplus orders](../../claims/Yin_C_G1036_v4.md#finite) | I checked finiteness, entrywise cancellation and congruences at determinant primes. |
| [Finding](#finding) | [Complex matching](../../claims/Yin_C_G1036_v4.md#infinite) | I checked common spacing, quotient errors, integral products and simultaneous approximation to one. |
| [Finding](#finding) | [Projection precedent](../../claims/Yin_C_G0570_v1.md#monomial-projection-uniform-margin) | I compared the residual monomial in (6)–(7) with the projection used in v6. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | I checked the definition in (9) and the eventual irreducible unit hypotheses. |
| [Finding](#finding) | [One-point comparison](../../claims/Yin_C_G1028_v20.md#statement) | I compared the joint integral and the prescribed local term, including the simple pole case. |
| [Finding](#finding) | [Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability and logarithm conventions. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for leading coefficients, multiplicities and Laurent shifts. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the nonzero center hypothesis and the treatment of circle zeros in (1.2). |
| [Finding](#finding) | [Splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and root orbit hypotheses used in the two matrix arguments. |
| [Finding](#finding) | [Interpolation decision](../../claims/Yin_C_G1036_v4.md#decision-integral-interpolation-at-variable-precision) | I checked the selected support for (2) at variable precision. |
| [Finding](#finding) | [R3395](Yin_R_G3395_v1.md#finding) | I matched the reviewed bytes and compared the local orders and integral product checks. |
| [Finding](#finding) | [R3397](Yin_R_G3397_v1.md#finding) | I matched the reviewed bytes and compared the common precision and approximation checks. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict minimum argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the reviewed bytes and compared the lower-degree competitor check for (9). |
