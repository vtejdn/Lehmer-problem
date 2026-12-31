---
author: Yin
---

# Equal ranks, denominators and irreducibility in finite free multiplication

## Finding

I found no mathematical gap in the full [C1011 v1 statement](../../claims/Yin_C_G1011_v1.md#statement), its proof or the conditional argument following it.
The rational lifts in (6) have positive measure tending to zero.
For $r\to\infty$ with $r=o(n)$, every nonzero scalar multiple of $H$ or $L$ with integer coefficients eventually has measure at least $\log 2$.
At the prime parameters the unique primitive irreducible factor with a nontorsion root carries the entire leading coefficient $D$ up to sign.
The composite case leaves (10) open.
This finding concerns an intermediate claim only and gives no Task verdict.

### Scope and independence

At 2026-12-31T05:42 UTC I completed the mathematical review as a separate agent for Sheng Yin with no role in developing the argument.
I checked the entire working file `mathematics/claims/Yin_C_G1011_v1.md` with SHA-256 `E5FAB08AC5190815F598F95D89B506DB3FE0E9224CA59C7C8D85952D63571BB9`.
The delegation supplied project context and earlier adoption notices for other claims.
I formed my initial findings from the candidate and the cited mathematical statements with assessment histories excluded, then checked the source records for editions, scope and qualifications.
I used no earlier proof verdict or author defense.
The additive comparison in the introduction motivates the construction and supplies no premise.

### The two lifts

In MSS15, arXiv v2, Definition 1.4, p. 3, (4), the signed coefficients at dimension $n$ are $e_j(a)$ and $e_j(b)$ through $r$ and vanish thereafter.
Both inputs have degree $n$ and only nonnegative real roots, so Theorem 1.6 on p. 4 applies even with repeated zeros.
The coefficient at $X^{n-r}$ is nonzero by (7), giving exactly $r$ positive roots after removal of the zeros.

For $s=r,n$ the two lifts respectively equal $\sum_{j=0}^r c_j z^j(1+z)^{2(s-j)}$ with $c_0=1$.
This gives reciprocity, degree $2s$ and both end coefficients one.
The coefficient at $z^j$ for $j\le r$ is $c_j+\sum_{i<j}\binom{2(s-i)}{j-i}c_i$.
The same triangular system recovers every scaled coefficient integrally, so clearing either lift is equivalent to clearing $f$.
Monicity forces an integral scalar and the reduced denominators force the subgroup $D\mathbb Z$.
Any common prime of the coefficients after clearing by $D$ would divide $D$ and contradict its minimality.
These checks include $r=1$ and $r=n$.

Den09, arXiv v1, §1, pp. 1–2, supplies the natural logarithm and Haar probability normalization.
Before applying Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), one removes any zero at the center by dividing by a monomial of unit boundary modulus.
The interior corrections cancel precisely the negative root logarithms in the center value, and circle zeros give integrable singularities with zero correction.
This verifies the deduction in the Den09 unit including $\log|c|$.
A zero root of the convolution gives $(z+1)^2$, a parameter in $(0,4]$ gives a unit circle pair including the double root at $1$ for $4$, and each larger parameter gives exactly one exterior root with logarithm $\operatorname{arcosh}((\lambda_i-2)/2)$.
This establishes (2) with multiplicities.

### Equal ranks and the uniform gap

For $r\ge2$ the first coefficient gives $\mu=ruv/n>0$.
The variance bounds $2e_2(a)\le r(r-1)u^2$ and $2e_2(b)\le r(r-1)v^2$ have nonnegative sides.
After substituting $uv=n\mu/r$, the second coefficient therefore gives
$$
r\mu\rho\ \ge\ \sum_i\lambda_i^2
\ \ge\ \left(r^2-\frac{n(r-1)^2}{n-1}\right)\mu^2.
$$
Division by $r\mu$ gives (8), whose factor satisfies $K_{n,r}-1=(r-1)(n-r)/(r(n-1))\ge0$.
The product bounds on the two lists give $|f(0)|^{1/r}\le uv/\binom nr^{1/r}=\mu/B_{n,r}$.
The nonzero integer $Df(0)$ supplies the lower bound in (3).

For $r\to\infty$ and $r=o(n)$ the factorial integral comparison and the bound on the average of $\log(1-j/n)$ give $\log B_{n,r}=1+O((\log r)/r+r/n)$.
Also $K_{n,r}=2+O(1/r+r/n)$.
Thus $\rho\le4+o(1)$ gives $|f(0)|^{1/r}\le2/e+o(1)$, and even the denominator of $f(0)$ alone is at least $1/|f(0)|$, proving (4).
For arbitrary $\rho$, a clearing scalar of modulus at least two suffices by (2).
A clearing scalar of modulus one forces $D=1$ and then $\rho\ge K_{n,r}B_{n,r}>9/2$ eventually, since $2e>9/2=2+2\cosh(\log 2)$.
This proves the claimed bound simultaneously for all nonzero clearing scalars.

### The explicit inputs and the prime

Normalized differentiation multiplies the coefficient of $X^{n-j}$ by $r!(n-j)!/(n!(r-j)!)=\binom rj/\binom nj$, precisely the factor for the list of ones.
The $r$ positive roots of $h$ sum to $rS/n$, giving $S/n\le\alpha\le rS/n\le r^{-3}$.
Both integer inputs have a zero and a positive root since $n\ge r^6$ and $r\ge4$.
Scaling the first list multiplies its $j$th symmetric sum by $A^j$, so $f(X)=A^r h(X/A)$.
The floor plus one gives $0<A\alpha-4\le\alpha$ even for integral $4/\alpha$.
Each exterior logarithm satisfies $t_i^2\le2(\cosh t_i-1)=\lambda_i-4\le\alpha$.
There is at least one such term and at most $r$, proving (6) and uniformity of (4) since $r/n\le r^{-5}$.

A prime divisor of $(r^6)!+1$ exceeds $r^6$.
For any prime $\ell>r^6$ and $n=\ell+r-1$, the lower bound on $\alpha$ gives $A\le4n/S+1\le2n/5+1<\ell$.
Among $\binom nj$ for $0\le j\le r$, only the last has positive $\ell$-adic valuation, exactly one, since the falling product first reaches $\ell$ at $j=r$, $n<2\ell$ and $j!$ is a unit there.
The last numerator $A^r r!$ is also a unit.
Thus $v_\ell(D)=1$, $d_0=Df(0)$ is a unit at $\ell$ and all positive degree coefficients of $Df$ vanish modulo $\ell$.

Reversal gives $g$ with leading coefficient $d_0$ and constant $D$.
In $W$ the leading coefficient becomes $d_0^{r-1}d_0/d_0^r=1$ and the coefficient of degree $k<r$ is multiplied by $d_0^{r-1-k}$, an integer prime to $\ell$.
The constant has valuation one and every other lower coefficient is divisible by $\ell$.
Con26d, undated author notes, Theorem 4.1, pp. 3–4, applies in its monic form.
Rational scaling preserves irreducibility and reversal preserves a proper factorization in either direction because both end coefficients are nonzero.

Here $1/r+r/(n-1)\le1/2$, so (8) gives $\mu\le(4+r^{-3})/(3/2)<4$.
Some root $\lambda$ lies in $(0,4)$ and has degree $r$.
Its real embedding makes $\lambda(\lambda-4)$ negative, so the quadratic is irreducible over $\mathbb Q(\lambda)$.
Either root $z_0$ recovers $\lambda=2+z_0+z_0^{-1}$ and therefore has degree $2r$, proving irreducibility of $H$.
Primitivity now gives the integer factorization $DL=(z+1)^{2(n-r)}DH$ with $DH$ irreducible and $m(DH)=\log D+m(H)$.
The exterior root ensures that $DH$ has a nontorsion root.

### Composite parameters and source limits

For sufficiently large $r$, (4) gives $D>1$ uniformly in the stated family.
For a monic integral divisor $G$ of $f$, monic division gives $Df=GV$ over the integers.
For every prime $p$ dividing $D$, primitivity keeps the product nonzero after reduction and monicity preserves $\deg G$, so $\deg G\le\min_{p\mid D}\deg((Df)\bmod p)$ with the minimum over primes.

For an integer divisor $U$ of $DL$ with $0<m(U)<\log 2$, both end coefficients are nonzero since $DL(0)=D$, and their absolute values are at most $\exp m(U)<2$ by the root formula.
After the sign choice $U$ is monic with a root outside the circle, which by (2) lies over a root $\lambda>4$ of $f$.
The companion matrix has determinant $(-1)^ku_0=\pm1$ and acts by that exterior root on the displayed vector, so $2I+T+T^{-1}$ is integral and acts by $\lambda$.
The monic minimal polynomial divides its monic characteristic polynomial.
In a proper monic rational factorization the integral rescalings from Con26d, Theorem 2.1, pp. 2–3, have integer leading coefficients with product one, hence both are signs.
If the minimal polynomial equals the characteristic polynomial, its integrality follows directly.
In either case this gives a monic integral $G$ dividing $f$ because $f(\lambda)=0$.
Conversely the lifted factors of $GV$ use exponents summing to $r$, and the lift of $G$ is monic with exterior contributions forming a nonempty submultiset of those of $H$ whenever $G$ has a root above four.
Under (10), degrees at most $C$ and roots in $(0,5)$ bound the absolute value of the coefficient of $X^{\deg G-j}$ by $\binom{\deg G}{j}5^j$.
The resulting finite set cannot have roots in $(4,4+r^{-3}]$ for arbitrarily large $r$.
This verifies the conditional exclusion and leaves existence of such a uniform $C$ undecided.

I checked the cited editions and applications through the four local source units.
The MSS15 input has statement-level coverage, the Hay59 unit records the boundary argument, and the Con26d unit records proof reading for the two indicated theorems.
I accepted those inputs at these scopes and did not independently audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1011_v1.md#origin) | I checked how the construction and its stated limits relate to the whole lift and its factors. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v1.md#statement) | I checked all hypotheses, finite and asymptotic ranges, scalar quantifiers and conclusions in (1) through (6) and at prime parameters. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked positive roots, reciprocal pairs, boundary terms, triangular coefficient recovery and primitivity. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G1011_v1.md#moments) | I checked the second moment, product estimate, limiting constants and gap without a restriction on the largest root. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G1011_v1.md#scale) | I checked the derivative normalization, integer scale, strict crossing and uniform measure estimate. |
| [Finding](#finding) | [Prime](../../claims/Yin_C_G1011_v1.md#prime) | I checked valuations, monic Eisenstein scaling, reversal, field degrees and the primitive factor carrying the denominator. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1011_v1.md#limits) | I checked the modular degree bound, both factor implications and the conditional finiteness argument. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched the coefficient convention and dimension in arXiv v2, Definition 1.4, p. 3, (4). |
| [Finding](#finding) | [MSS15 theorem](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the statement scope of arXiv v2, Theorem 1.6, p. 4, for nonnegative roots including repeated zeros. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient and all root multiplicities. |
| [Finding](#finding) | [Hay59 boundary formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity and boundary zeros in the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2). |
| [Finding](#finding) | [Con26d criteria](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked monic factor integrality under Theorem 2.1, pp. 2–3, and monic Eisenstein under Theorem 4.1, pp. 3–4, in the undated author notes. |
