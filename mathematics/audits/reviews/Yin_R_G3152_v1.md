---
author: Yin
---
# Independent review of the critical value polynomial in C1022 v1

## Finding

At 2027-01-01T03:42 UTC I found no mathematical gap in (1), (2) or (4), including the example (23) and the stated limits of the construction.
For $n$ a power of two or odd with at most two distinct prime divisors, the whole output satisfies $\mu(F)=0$ or $\mu(F)\ge 1/100$.
The positive lower limit in (4) concerns $d\mu(F)/n$ under all the stated sequence hypotheses.
I reviewed the entire working [C1022 v1](../../claims/Yin_C_G1022_v1.md#statement) for Sheng Yin at SHA-256 `85D8BEBE01FD08AD1C18738F324DD03F168F44C4ADDD442034DB4D852426655C`.
The hash covers the full file and this finding covers the argument through the final scope section.
I acted as an isolated agent with no role in developing the proof.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then checked the cited source evidence and the precise resultant passage following the history in C426 v1.
I used no earlier proof verdict or author defense.
This review concerns an intermediate Claim and makes no Task decision.

### Elimination and normalization

I accept the Haar probability convention from Den09, arXiv 0905.0604v1, §1, pp. 1–2, and the centered Jensen formula from Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), at the cited inspection scopes.
After removing powers of $z$, the polynomial is analytic across the closed unit disk and nonzero at its center.
The interior corrections cancel precisely the negative root logarithms in the logarithm of the center modulus.
The boundary logarithms are integrable even for repeated zeros, and the leading coefficient contributes its full natural logarithm.
This gives the root sum derived in Den09 U001 and entails no division by degree.
Reciprocity gives $\rho(y)=\log\max_i|z_i|$ for the two roots, continuous also at coalescence and zero exactly when $y$ is a sum of mutually inverse unit complex numbers.

For $H=F'/b$, the determinant of multiplication modulo the monic $F-Y$ specializes modulo every prime.
The reduced $H$ remains nonzero, and each of its possible zeros is algebraic over the prime field while $Y$ is transcendental.
Coprimality makes multiplication by $H$ invertible over the rational function field, even when the degree drops or the reduction of $F-Y$ is inseparable.
Thus the determinant is primitive and the original resultant has content exactly $b^n$.
In characteristic zero the generic fiber is separable because a root of $F'$ would make $Y$ algebraic.
Evaluation gives the product of the $H(\alpha)$, and reversing the differences contributes the sign $(-1)^{n(n-1)}=1$.
Choosing positive leading coefficient removes the sign $(-1)^{n-1}$ in $Y$.
Each critical root then contributes one quadratic per occurrence, giving degrees $n-1,2n-2$, equal leading coefficients $(n/b)^n$ and (1) even for repeated values or value zero.

Since $b$ divides $n$, incomplete cancellation costs at least $n\log 2$.
For $b=n$, the condition $n\mid(n-1)a$ gives $n\mid a$, so the centering shift by $-a/n$ is integral and preserves the derivative multiplicities and critical values.
The derivative condition $n\mid(n-j)A_j$ gives exactly (5), including the free constant term and the zero extension beyond degree $n$.

### Inversion, area and coefficient extraction

In the open parameter disk a collision at nonzero $t$ would cost $n\log(1/|t|)>\mu$ in (1).
The roots at zero are simple, and the contour integrals count and select one root in each local circle.
A finite chain along a radius persists for nearby endpoints because the subsegments lie in open neighborhoods and a matched simple root agrees on a neighborhood of each junction.
This gives a holomorphic selection with linear term zero by (7).
The rotated branches have distinct leading terms, and a meeting would force equality by local uniqueness and analytic continuation.
They therefore exhaust each fiber.
The unique quadratic root outside the unit circle determines $w^n$, so the distinct branches give injectivity.
The derivative of $w^n+w^{-n}$ is nonzero for $|w|>R\ge1$, giving regularity also when $\mu=0$.

For $r>R$, fiber exhaustion identifies the complement of the sublevel set with the image of $|w|\ge r$.
The sublevel set is bounded since $|y|\le2\exp(\rho(y))$ and $F$ grows at infinity.
The map $\psi$ carries the two sides of the circle to strict opposite inequalities, with the sublevel set on the left of the increasing parametrization.
Both boundary coordinates are nonconstant real analytic periodic functions, so the exceptional slice levels are finite.
On each interval of a regular vertical slice the lower and upper ends give the negative $y$ derivative term in (8), and on each horizontal interval the right and left ends give the positive $x$ derivative term.
For $B=U_1+iV_1$, integration by parts reduces the boundary expression to $\int U_1\,dV_1$.
The mixed derivatives cancel and the Jacobian is $|B'|^2$.
This proves the boundary identity even for a many-to-one $B$.
Uniform absolute convergence on $|w|=r$ for the Laurent series and its derivative leaves the diagonal weights $\pi l r^{2l}$ after integration.
With sole positive term $w^h$, nonnegativity gives (9) by taking $r$ down to $R$ in finite partial sums and then increasing the cutoff.
No boundary value at $R$ is required.

The large quadratic root gives $W/X=\exp(L)(1+O(X^{-2n}))$ with the branch fixed by $W/X\to1$.
Under substitution the coefficient of $X^{-1}$ in $W'/W$ is one.
Every other Laurent monomial differential has a Laurent primitive, and the negative tail cannot reach exponent $-1$.
The derivative of $X^hW^k$ has zero residue coefficient, giving the factor $-h/k$ in (10).
The strict cutoff holds for $d+e$ in the degree argument since $d<e\le n$, and for all indices through $2d+e$ in the sequence argument eventually since $n\ge de$.

### The first indices and the degree classes

The recursion has diagonal $n$ and the indices below the first exception $e$ are supported on multiples of $d$.
Thus the first contributions in $U^h$ at $d$ and $e$ are $-hA_j/n$.
Removing positive powers in descending order for $h<e$ uses only exponents $h-md>0$ below $h$.
Each correction would need the absent index $e-md$ to change (11).
The single summand at $k=j-h$ with $h=\lfloor j/2\rfloor$ in (9) gives (12) because $j/\sqrt{\lfloor j^2/4\rfloor}\le3/\sqrt2$ for $j\ge2$.
Under $\mu<1/100$ the resulting nonzero integers have absolute value one or two, giving $e\mid 2n$ and $d\mid n$ outside the stated even case.

For $d=2h$ and $|u|=2$, the equality $dA_d=nu$ gives $h\mid n$ and $s=n/h\ge2$.
For either sign the quotient in (13) obeys the recurrence with initial values $1,Y$, giving $F_0'/n$ integral.
The coefficient $-s\varepsilon$ equals $A_d$.
The possible change of sign in the comparison germ first enters at order $2n$.
At a first discrepancy $2h<k\le n$, the coefficients of $w^{-h}$ and $w^{h-k}$ in $\psi^h$ are $\varepsilon$ and $-h\Delta/n$ because the comparison power has only the two terms $w^h+\varepsilon w^{-h}$.
By (5) and $\gcd(n,k)\le k$, the second term costs at least $h e^{-2\mu}/(2n)$ in (9), exceeding the available $4h\mu/n$.
This proves equality with $F_0$, also immediate for $d=n$.
At a repeated quadratic root the canceled quotient is $s\xi^{s-1}\ne0$.
Elsewhere a derivative zero forces equal powers and critical value squared $4\varepsilon^s$.
The possible extra value $T_s(0)$ lies in the segment, and for $h=1$ there is no extra derivative factor.
If $\varepsilon^s=-1$, a zero of $T_s'$ lifts to a critical point with value $\pm 2i$, whose cost $\log(1+\sqrt2)$ contradicts smallness.
For $\varepsilon^s=1$ all critical values lie in $[-2,2]$, so (1) gives zero measure.

Once $d\mid n$, having only multiples of $d$ in the support gives $F=G(X^d)$.
The derivative identity forces $G'/q$ integral, and each derivative zero of multiplicity $m$ contributes total multiplicity $dm$ above it, including at zero where $d-1$ is added separately.
This proves (14) with the linear convention for $q=1$.
An integer $G(0)$ outside the segment costs at least $\log((3+\sqrt5)/2)$.
Inside the segment, (14) rules out $q=1$ for positive measure and otherwise gives a smaller counterexample since both degree classes are closed under divisors.
The monomial already has zero measure.

For $n$ a power of two, $d\mid n$ and $e\mid 2n$ with $d<e$ contradict $d\nmid e$.
For odd $n$, the coprime integers $a=d/t$ and $f=e/t$ each have an odd prime factor because $f>a\ge3$ and $4\nmid f$.
These exhaust the allowed primes, so none divides $a+f$, proving (15) even with prime powers in $t$.
The only nonlinear decomposition of $d+e$ is the pair $d,e$ since some index must escape the multiples of $d$.
The logarithm and exponential give (16) with cross term $-uv$.
The first two terms are multiples of $a$ by (5), (15) and $fA_e=(n/t)v$, including $A_{d+e}=0$ beyond degree $n$.
As $a>1$ is odd, it cannot divide the power of two $|uv|$, so the coefficient has modulus at least one.
Since $af\mid 2n/t$ and $f\ge a+1$, the exponent satisfies $(d+e)\mu/n<0.04/a<1/(2(a+1))\le\log(e/d)/2$.
Only $w^d$ has positive exponent in $\psi^d$, so (9) gives the strict opposite bound and proves (2).

### Nearby indices and the unrestricted tail

A subsequence with $d\mu/n\to0$ forces $b=n$ eventually and $R^j=1+o(1)$ uniformly for $j=O(d)$.
For $h=(d-1)/2$ the indices below $2d$ have only linear contributions in (10).
The weights at $d,e$ in (17) tend to $1/4$, so a sum of integer squares at least five is impossible.
With $u^2=v^2=1$, the sole quadratic decompositions at $2d,d+e$ give (18).
Odd $n$ allows cancellation of two in (5), giving $n\mid dA_{2d}$ and $n\mid sA_{d+e}$.
Since $n/d$ is odd and $de\mid n$, these give $\ell\in\mathbb Z+1/2$ and $\beta\in\mathbb Z$.

The repeated pair gives a factor $1/2$ and the distinct pair a factor one in the quadratic terms of (19).
The prefactors tend to $3/4$, so $\ell,\beta$ are bounded before taking limits.
The distances $1/4,1/2$ give $1/2+(3/4)(1/16+1/4)=47/64$.
Increasing the first distance to $3/4$ already gives $71/64$, and increasing the second to $3/2$ costs still more.
Thus (20) holds eventually.
Each further nonzero index between $e$ and $2d$ contributes at least $3/16-o(1)$ uniformly by the range of $h/j$.
Two would give at least $71/64-o(1)$.

At odd $J=2d+e$ an additional pair would require two indices in that interval, and the sole possible extra index cannot pair with itself.
This leaves only the possible pairs $(d,d+e)$ and $(e,2d)$.
The only triple is $d,d,e$ and $4d>J$ eventually.
This enumeration also applies to the exponential since the logarithm has the same support below $2d$.
The three permutations cancel the denominator three in the logarithm.
Coprimality and oddness give $d\mid A_{d+e}$ and $e\mid A_{2d}$ by (5), and $vn^2/(d^2e)$ is integral.
Thus only $A_J/n$ can contribute a denominator, which divides $g$ by (5), proving (21).
In the exponential the triple has factor $3/6$, and the terms in (22) simplify using $-s/e+2s^2/(de)=s/d$.
Using $B=X^d$ in (9) gives an upper bound $\sqrt{d/(d+e)}R^J$ tending to $1/\sqrt2$.
Since $v(2\beta+s/d)$ is bounded, any nonzero $L_J$ would force $|dL_J|\ge d/g\to\infty$ along those occurrences.
With $L_J=0$ and $s/d\to1$, the distance of $|c_{d,d+e}|$ from $\{1,3\}$ tends to zero even if $\beta$ alternates.
This contradicts the upper bound and proves (4) without a restriction on later coefficients.

In (23) the odd factors are pairwise coprime and $J$ has residues $4,-2,-8$, so $g=1$.
Differentiating each binomial power gives only the critical values zero and one for that power and an integral derivative after division by $n$.
The correction preserves integrality since $s$ divides both $n$ and $n-2s$.
The leading coefficients sum to one, and the growing binomial supports survive away from the single corrected index.
The inequality $d<e<2d$ places the first two binomial coefficients $n/d,n/e$ at indices $d,e$, so $u=v=1$.
Since $e\nmid 2d$ and neither $d$ nor $e$ divides $d+e$, the coefficients $A_{2d}=\binom{n/d}{2}$ and $A_{d+e}=n(s+a/s)$ give $\ell=-1/2$ and $\beta=a$ for arbitrary integral $a$.

### Source use and limits

C426 v1 treats the unscaled resultant for a trace and C1019 v3 charges repeated-root locations away from its exceptional set.
The new argument computes the measure directly.
C901 v553 supplies a precedent for the exact differential calculation and C904 v43 identifies the positive-sign Dickson recurrence.
The candidate proves the substitution and both signs locally.
The Hay59 area note records the derivative and weight issues in the electronic text.
The exterior formula cited from McM25, 2 December 2025, corresponds to the special case $B=X$ of (8).
I checked that comparison by specialization and used the inspection reported in the candidate for the page attribution.
I used the cited local source evidence without reopening original PDFs or independently auditing the source proofs.
The height issue in Den09 and the general display issue in Hay59 do not affect the probability integral or the centered corollary used here.

The result controls the whole output with multiplicities.
The argument forcing $L_J=0$ uses $g=o(d)$.
It gives no factorwise bound, no representation of general small measures and no example tending to zero.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1022_v1.md#origin) | I checked which earlier results provide context for the construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v1.md#statement) | I checked (1), (2) and (4), their quantifiers, degree classes, normalization and linear convention. |
| [Finding](#finding) | [Primitive elimination](../../claims/Yin_C_G1022_v1.md#content) | I checked reduction at every prime, content, multiplicities, centering and (5). |
| [Finding](#finding) | [Inverse branch](../../claims/Yin_C_G1022_v1.md#branch) | I checked simplicity, holomorphic continuation, fiber exhaustion, injectivity and regularity. |
| [Finding](#finding) | [Weighted area](../../claims/Yin_C_G1022_v1.md#area) | I checked both equalities in (8), orientation, convergence and the limiting inequality (9). |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G1022_v1.md#change) | I checked the inverse germ, differential substitution, sign and cutoff in (10). |
| [Finding](#finding) | [First indices](../../claims/Yin_C_G1022_v1.md#indices) | I checked the cancellation of positive powers and the divisibility consequences of (11) and (12). |
| [Finding](#finding) | [Even first index](../../claims/Yin_C_G1022_v1.md#even) | I checked both Dickson signs, the first discrepancy and every possible critical value. |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G1022_v1.md#degree) | I checked (14) through (16), the linear endpoint, prime counts and the strict contradiction. |
| [Finding](#finding) | [Four area terms](../../claims/Yin_C_G1022_v1.md#nearby) | I checked the uniform estimates, discrete restrictions and bound on additional indices in (17) through (20). |
| [Finding](#finding) | [Mixed coefficient](../../claims/Yin_C_G1022_v1.md#mixed) | I checked every allowed partition of the index, (21), (22) and the use of the small greatest common divisor. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G1022_v1.md#example) | I checked the parameter range, cancellation, support and coefficient identities in (23). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v1.md#limits) | I checked the conditional implication for the whole output and the limits of both exclusions. |
| [Finding](#finding) | [C426 v1 hypotheses](../../claims/Yin_C_G0426_v1.md#statement) | I checked the irreducible trace setting for the comparison. |
| [Finding](#finding) | [C426 v1 §6](../../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) | I compared the sign and multiplicities of the raw resultant in (13). |
| [Finding](#finding) | [C1019 v3 normalization](../../claims/Yin_C_G1019_v3.md#statement) | I checked the meaning of the point weight in the comparison. |
| [Finding](#finding) | [C1019 v3 fibers](../../claims/Yin_C_G1019_v3.md#fibers) | I checked the locations, excluded set and excess multiplicities charged in (4). |
| [Finding](#finding) | [C901 v553](../../claims/Yin_C_G0901_v553.md#norms) | I checked the use of Laurent primitives and the logarithmic differential as a method. |
| [Finding](#finding) | [C904 v43](../../claims/Yin_C_G0904_v43.md#statement) | I compared the initial values and the recurrence for the positive sign. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the source unit's account of the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen hypotheses, sign, multiplicities and integrable boundary singularities. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | I checked the identification of the electronic edition and printed page numbering in the source note. |
| [Finding](#finding) | [Hay59 area note](../literature/Hay59/readme.md#area) | I compared the annular weights and the recorded limits of the univalence argument. |
| [Finding](#finding) | [McM25 as cited](../../literature/pdf/McM25.pdf#page=115) | I checked the role of Theorem 4.14 on printed page 114 in the comparison using the inspection reported in C1022. |
