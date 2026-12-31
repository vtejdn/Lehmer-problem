---
author: Yin
---

# Independent review of the finite logarithmic derivative test

## Finding

I found no gap in (1)–(3) of [Yin_C_G1004_v2](../../claims/Yin_C_G1004_v2.md#statement) for any fixed integer $s\ge1$.
The conclusion determines the rational function exactly and the given series only through degree $m$.
This finding covers the entire intermediate argument and gives no Task verdict.

I reviewed the working file for Sheng Yin at 2026-12-30T22:48 UTC as an isolated agent with no role in developing the proof.
The SHA-256 of the entire file was `0F7FFF7375BCE69B5FA22FBA61DA4E136AC28027F12794A18FBEBA26D17DAB2F`.
The delegation supplied background status on other work and identified points to test.
I formed my initial findings from the candidate and the mathematical statements of its inputs before checking the source audit evidence.
I used no earlier proof review or author defense.
The origin section supplies context, and the proof uses no result about a shrinking sequence of Mahler measures.

### Rational recovery and the tail

The orders of roots of unity of degree at most $s$ have a finite common multiple $L$ because their monic minimal polynomials have bounded degree and all conjugates on the unit circle.
For this fixed $L$, failure of a uniform threshold would give violations with $m/\log X$ tending to infinity.
Since $X\ge2$, this also forces $m$ past every fixed index used below, and increasing $C_s$ to at least $L/\log 2$ ensures $m\ge L$.
The bound in (3) has a uniform constant from the divisor calculation below.

The inverse of $P$ is integral by recursion, so the prefix supplies a consistent rational linear system after normalizing the denominator at zero.
Elimination gives a rational solution and cross multiplication gives a difference numerator of degree at most $2s$ vanishing through degree $m$, hence zero once $m\ge 2s$.
For the reduced $A/D$, put $T=\sum_{i=0}^s u_i z^i$.
The numerator $(A-DT)/z^{s+1}$ of the tail over $D$ has degree at most $b-1$ and remains coprime to $D$ since $D(0)=1$ and $\gcd(A,D)=1$.
For $b=0$ the tail vanishes, including when $R=0$.

For $b>0$, any column relation in $H_0$ propagates from its first $b$ entries by the recurrence.
Its last nonzero coefficient would give a recurrence from the start of order below $b$, contradicting the reduced tail denominator.
Thus $H_0$ is invertible and the companion shift gives $H_j=H_0K^j$.
For $j=m-3s$ the largest original index is $s+1+2b-2+j=m+2b-2s-1\le m-1$.
The determinant bound $0<|\det H_0|\le b!X^b$ follows from the integer entries.
Bounding each cofactor by $(b-1)!X^{b-1}$ gives row sums at most $b\,b!X^b$ for $H_0^{-1}H_j$.
Triangularizing $K$ verifies (4) and the eigenvalue bound with multiplicities even when powers coincide.

### Content and roots

In the free module modulo $W^j-Y$, the determinant of multiplication by the primitive $a d(W)$ is $(-1)^{b(j+1)}a^j\prod_\gamma(Y-\gamma^j)$ by evaluation in characteristic zero.
For every prime $p$, the reduction of $a d(W)$ is a nonzero polynomial over $\mathbb F_p$, even if its degree drops.
Any root is algebraic over $\mathbb F_p$ and cannot satisfy $W^j=Y$ for the indeterminate $Y$.
Coprimality in $\mathbb F_p(Y)[W]$ gives an inverse modulo $W^j-Y$ even for $p\mid j$.
Hence the determinant survives modulo every prime and is primitive.
Comparison with (4) forces $a^j\mid\det H_0$.

Since $j/\log X\to\infty$, the two bounds force $a=1$ eventually and $\max|\gamma|\le1+o(1)$.
Only finitely many monic integral polynomials of degree at most $s$ have all roots of modulus at most two, so eventually all moduli are at most one.
For each positive power of the root list, the elementary symmetric functions are integral by symmetry and bounded in terms of $s$.
The resulting monic polynomials form a finite set, so two distinct powers of each root coincide.
Since $d(0)\ne0$, all the roots are roots of unity of orders dividing $L$.
Smy08, p. 322, identifies Kronecker's theorem at measure one, allowing a monomial and a product of cyclotomic factors with multiplicities as clarified in the cited unit.
This supports the attribution of the result.
The candidate proves the power argument locally, and I make no historical attribution of that proof.

### Prime counts and exceptional coefficients

Partial fractions give degree at most $s-1$ on every tail class, including repeated poles.
The first $s$ nodes beyond $s$ in each class lie within $s+sL$.
Their fixed inverse Vandermonde matrices give a common denominator $B_s$ and coefficient bounds $O_s(X)$.
Recursive matching in the integral series ring gives integer $f_n$ since the new factor changes coefficient $n$ by $-f_n$.
Taking the formal logarithmic derivative gives (5) with the indicated minus sign, and every new divisor of $pj$ is divisible by $p$ even if $p\mid j$.

Let $\pi_{L,a}(x)$ count primes through $x$ in the class of $a$ modulo $L$.
The last paragraph of Sut21, Section 18.4, p. 8, states the relative count $\pi_{L,a}(x)\sim\pi(x)/\varphi(L)$ for fixed $L$ and reduced $a$.
For the absolute scale I used Ked07, Theorem 4, p. 3, with $q=1$, $a=1$, $A=2$ and $\epsilon=1$, giving $\pi(x)=\operatorname{li}(x)+O(x/\log^2 x)\sim x/\log x$.
For $J=s+(s+1)L$ and $x=m/J$, subtraction at $x$ and $x/2$ therefore gives
$$
\pi_{L,a}(x)-\pi_{L,a}(x/2)\sim \frac{m}{2J\varphi(L)\log m}.
$$
The subtraction is valid because the second main term is asymptotic to half the first and both errors are $o(m/\log m)$.
Each counted prime exceeds $m/(2J)$, so their product has logarithm at least $c_s m$ eventually, uniformly over the finitely many reduced classes.
I accepted the two statements from the recorded source inspections without reviewing the original proofs.
Dus10, Theorem 6.11, p. 10, concerns the unrestricted weighted sum $\sum_{p\le x}(\log p)/p$ and served only to check the distinction in scope.

For each $1\le j\le J$ these primes satisfy $s<pj\le m$ eventually.
Reducing the integral polynomial $B_sF_{aj}$ at $pj$ and applying (5) makes their product divide the integer $B_s(t_j-F_{aj}(0))$.
Its modulus is $O_s(X)$ and $\log X=o(m)$, forcing simultaneous equality to zero.
With $a=1$, at least $s$ tail nodes in each class annihilate $F_c-F_c(0)$, so every class polynomial is constant.
The same equalities for $1\le j\le s$ remove every possible initial exception, forcing all positive coefficients of a polynomial $R$ to vanish when $b=0$.
The constant term already vanishes by (1).

All classes have representatives in $1,\ldots,L$.
Varying $a$ gives invariance under units, whose orbits are exactly the classes with fixed gcd with $L$ by taking the unit ratio after removing the common valuation at each prime power and combining the lifts.
This proves (6) for every $u_j$ with $j\ge1$, including the class represented by $L$.

### Integer product

For every $b\mid L$, taking $e_b=f_b$ gives integrality directly, including negative exponents.
Writing $M=\max_{1\le j\le L}|t_j|$, (5) gives $b|e_b|\le M+\sum_{n\mid b,\,n<b}n|e_n|$.
Induction over the fixed divisor set proves (3), including $M=0$.
At each positive index the logarithmic derivative of $U$ has coefficient $-\sum_{b\mid\gcd(j,L)}b e_b=t_{\gcd(j,L)}=u_j$.
Agreement at zero and in every positive degree proves rational equality.
Multiplying the vanishing logarithmic derivative of $P/U$ through degree $m$ by that integral unit gives the same vanishing for $\theta(P/U)$.
Multiplication by each positive index acts injectively on integer coefficients, so $P/U$ equals one through degree $m$, which gives the required integral congruence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1004_v2.md#origin) | I distinguished the motivation from the mathematical premises. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1004_v2.md#statement) | I checked the uniform threshold for fixed degree, the prefix, rational equality and the exponent bound. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G1004_v2.md#shift) | I checked rational recovery, the exact tail, the two determinants and the bounded power argument. |
| [Finding](#finding) | [Residue classes](../../claims/Yin_C_G1004_v2.md#classes) | I checked interpolation, the prime interval, all initial indices and the unit orbits. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G1004_v2.md#product) | I checked integer exponents, the triangular bound and recovery through degree $m$. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the attribution of Kronecker's characterization including zero roots and multiplicities. |
| [Finding](#finding) | [Sut21](../literature/Sut21/Yin_U001.md#fixed-progression-pnt) | I checked the relative ordinary prime count for each fixed reduced class. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the unweighted count at modulus one to normalize both endpoints. |
| [Finding](#finding) | [Dus10](../literature/Dus10/readme.md#weighted) | I checked the unrestricted weighted estimate for comparison only. |
