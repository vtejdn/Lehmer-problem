---
author: Yin
---

# Independent review of the distinct zero bound in C1004 v6

## Finding

At 2026-12-30T23:00 UTC I found no mathematical gap in the proof of (2) for the stated reciprocal or antireciprocal polynomials and signed exponents in (1).
I reviewed the entire working [C1004 v6](../../claims/Yin_C_G1004_v6.md#statement) with SHA-256 `7EA85F5F4B83D6E4019173F4A7995230942C451F110A3DB0F389633AE06A6708`.
I worked as a separate Codex reviewer for Sheng Yin in a fresh context and took no part in developing the proof.
The assignment supplied the scope, prior adoption metadata and the checks requested.
I formed my initial findings from v6 and the cited mathematical sections of C1004 v4 and C904 v334 and v337 before reading earlier decisions, review findings or source inspection reports.
I then checked the selected input decisions, the relevant review evidence and the two local source records.

### Angular concentration

After removing the power of $z$, let $c_0,c_n$ be the endpoint coefficients and write $s_x=|\log |x||$ for each remaining root, with repetitions.
For $n=0$ the left side of (3) vanishes.
For $n>0$ the root formula and the product of the roots give
$$
 \sum_x s_x=2m(W)-\log|c_0c_n|\le 2m(W).
$$
Both endpoint moduli are at least one.
The nonnegative mean of $\log|W|$ gives $\|\log|W|\|_1\le 2\log\|W\|_\infty$ by splitting into positive and negative parts.

For $x=|x|e^{it_x}$ the centered factor has coefficient $-e^{-ijt_x-|j|s_x}/(2|j|)$ for $j\ne0$.
This follows by reflecting an exterior root to $1/\bar x$ and using the square mean limit of the logarithm series at radius one.
Thus $F_k*\tau-n=-2(\mathcal D F_k)*\log|W|$, including the zero mode since $\tau$ has mass $n$.
The second differences of $|j|(1-|j|/k)_+$ have bounded absolute sum, giving the pointwise bound $O(\min(k^2,|t|^{-2}))$ and hence $\|\mathcal D F_k\|_1=O(k)$.
Differentiating the finitely many smoothed coefficients in $s$ gives the negative of this kernel convolved with a rotated Poisson probability, also at $s=0$ with a point mass.
The cost of replacing all radii by one is therefore at most $Ck\sum_x s_x$ in $L^1$.

The geometric sum gives a Fejér kernel tail of order $1/D$ beyond angular distance $D/k$.
Take $D\ge1$ large enough for a tail at most $1/4$ and $k=\lceil10DB\rceil$.
The phase arcs have total probability at most $BD/(\pi k)<1/4$, even with overlapping arcs or coincident phases.
On their complement the constant $n$ has integral at least $3n/4$ and the positive smoothed mass has integral at most $n/4$.
This proves (3) with an absolute constant since $k=O(B)$.

### Reversal, cancellation and the first coefficient

Fix $A,L$ and suppose a sequence violates the conclusion with $m(P)\to0^+$.
Bounded degrees admit only finitely many coefficient lists by Fourier inversion and (1).
Thus $N\to\infty$ and $M/N\to1$ since $|w|\le A\sqrt N\log N$.
Writing $s=(-1)^{\sum_b e_b}$ gives $U(z)=s z^w U(1/z)$ even for negative exponents.
Consequently $H(z)=\epsilon s z^M H(1/z)$.
For $M>0$ the kernel of $\theta(\theta-M)$ on Taylor series consists of the terms of degrees zero and $M$.
If $G=0$, the rational identity $H=1+c z^M$ and reversal force $c=\epsilon s$.
After cancellation all roots of $P$ would then be on the circle and its leading coefficient is $\epsilon$, forcing $m(P)=0$.

For $T_M F(z)=z^M F(1/z)$ one has $\theta T_M=T_M(M-\theta)$, so the two factors of the operator exchange with two minus signs.
The sign of $G$ is $\epsilon s$, and multiplication by $E^2 U$ gives sign $\epsilon$ and reversal exponent $M+2L+w=N+2L$ for $W$.
Expanding $(\theta-R)^2P-M(\theta-R)P$ gives the coefficient $R^2-\theta R+MR$ of $P$ in (4).
Each $1-z^b$ divides $E$ by a geometric sum, giving $ER$ integral of degree at most $L$ and $E^2\theta R=E\theta(ER)-(ER)\theta E$ integral of degree at most $2L$.
The coefficient sums in absolute value of these two polynomials are $O_L(\sum_b b|e_b|)$.
Using $\|\theta^j P\|_\infty\le (N+1)N^j\|P\|_\infty$ for $0\le j\le2$ in (4) proves (5).

Off the $L$-th roots of unity the multiplier $E^2U$ is finite and nonvanishing, so every nonzero root of $W$ there is a zero of the reduced $G$ with the same order.
At the exceptional points all cancellations together can add at most $L$ distinct locations.
At zero the multiplier has value one, preserving the order $a$ and first coefficient.
Reversal pairs the lowest exponent $a$ with the highest exponent $N+2L-a$, including the monomial case.
Putting $T=\sqrt N/(\log N)^9$, the assumed count gives $B\le T/2+L$ and (3) gives
$$
 0\le N+2L-2a\ll_{A,L}(T/2+L)\sqrt N\log N
                  \ll_{A,L} N/(\log N)^8
$$
eventually since $T\to\infty$.
Thus $a/N\to1/2$ and $N/3<a<M$ eventually.
The integer powers of the factors and their geometric inverses give $H\in\mathbb Z[[z]]$.
Since $j(j-M)\ne0$ for $0<j\le a$, all $h_j$ with $0<j<a$ vanish and $h_a$ is a nonzero integer.
In particular $[z^a]W=[z^a]G=-a(M-a)h_a$, and $a(M-a)/N^2\to1/4$ justifies the lower bound $N^2/8$.

### Normalization and simultaneous use of v4

For any polynomial $Q$ of degree $n\ge1$, the normalized logarithmic derivative averages $z/(z-x)$ over the full root list with multiplicities.
The two groups $|x|\le1$ and $|x|>1$ give fractions $1/(1-x\bar z)$ and $1-1/(1-z/x)$ on the circle.
Each nonempty group of fractions of the form $1/(1-av)$ has normalized average $J$ with $\Re J\ge1/2$ in the disk and $J(0)=1$.
The mean of $\Re\sqrt J$ on inner circles is one, so $|J|^{1/2}\le\sqrt2\Re\sqrt J$ and Fatou's lemma bound the boundary half moment by $\sqrt2$.
The group weights are at most one, so subadditivity gives $1+2\sqrt2\le4$ even with an empty group or roots at zero.
Thus $\log^+t\le2\sqrt t$ gives $I(\theta Q/(NQ))\le8$ for $Q=P$ and $Q=\theta P$, both of degree $N$.
The product of their normalized quotients is $\theta^2 P/(N^2 P)$ almost everywhere.
The cleared numerator bounds above control $ER/N$ and $E^2\theta R/N^2$ uniformly, and $I(1/E)$ is finite by logarithmic integrability.
Dividing (4) by $N^2E^2P$ now gives (7) by the positive logarithm bounds for products and finite sums.

Set $d=f_1-f$.
The factors of $U$ and $E$ have zero mean logarithm, so $\int d\,d\nu=m(W)-2\log N-m(P)$.
Jensen's formula for $W/z^a$ gives $m(W)\ge\log|[z^a]G|\ge2\log N-\log8$.
If $\int d_+\,d\nu\le C(A,L)$ in (7), then for $m(P)\le1$ we have
$$
 \|d\|_1=2\int d_+\,d\nu-\int d\,d\nu\le 2C+1+\log8,
 \qquad m(W)\le2\log N+C+1 .
$$
This verifies both parts of (8) with the same normalization.

In v4 take the scalar $N^{-2}$, integral numerator $WU_-$ and denominator $E^2U_+$, representing $G/N^2$ for the very same $P,U,H,L$.
The numerator has measure $m(W)$ and at most $T/2+L\le T$ distinct nonzero roots eventually, since $U_-$ only adds points in the same exceptional set.
All denominator zeros are permitted and v4 allows common factors.
For $\log N\ge1$ a single fixed $A'\ge\max\{A,3,2C+1+\log8,C+3\}$ covers (1), the order $a\ge N/A'$, the numerator measure and the logarithmic error.
The point bound in v4 is independent of $A'$.
The argument includes $U=1$ by setting all exponents to zero.
The positive alternative in v4 gives $m(P)\ge\delta(A',L)>0$, contradicting the sequence and establishing the asserted uniform existence of $\delta(A,L)$.

### Evidence and limits

For C1004 v4, C904 v334 and C904 v337 I verified that the exact file prefixes ending with the mathematical text match the SHA-256 hashes in R2971, R2941 and R2945 respectively.
I relied on the adopted v4 gap at its reviewed scope and checked the kernel, factor and half moment estimates directly.
The local Den09 preprint record and the Hay59 electronic edition record support the stated total measure and centered Jensen formula, including boundary zeros and the real log modulus in the corrected reading of Hay59.
I found no missing source input for these uses.
I did not re-audit the original literature proofs or the entire upstream chains of the adopted Claims.
This finding concerns the distinct finite nonzero zeros of the differentiated quotient under (1).
It gives no count of roots of $P$ off the circle and no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v6 context](../../claims/Yin_C_G1004_v6.md#origin) | I checked how the two annihilated monomials enter the stated test. |
| [Finding](#finding) | [C1004 v6 statement](../../claims/Yin_C_G1004_v6.md#statement) | I checked the quantifiers, both signs, the case $U=1$ and the strict count after cancellation. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G1004_v6.md#degree) | I checked the radial sum, Fourier identity, smoothing error and concentration on the union of phase arcs in (3). |
| [Finding](#finding) | [First term](../../claims/Yin_C_G1004_v6.md#center) | I checked the zero function case, clearing and reversal, the count for $W$ and the integral first coefficient in (4)–(6). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1004_v6.md#comparison) | I checked (7)–(8), the scalar normalization, the exceptional points and the simultaneous substitution in v4. |
| [Finding](#finding) | [C1004 v4 kernels](../../claims/Yin_C_G1004_v4.md#kernels) | I checked the multiplier norm and tail in (5) with probability arclength. |
| [Finding](#finding) | [C1004 v4 statement](../../claims/Yin_C_G1004_v4.md#statement) | I checked the order, integral numerator, allowed poles, error and one common constant in (1)–(4). |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the centered factor coefficients with exterior reflection and boundary atoms. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment argument for repeated and zero roots in the two degree $N$ polynomials. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Section 1 of the preprint as recorded for probability measure, natural logarithms, leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) in Part I, Section 1.2 for nonzero center value and integrable boundary zeros. |
| [Finding](#finding) | [R2971](Yin_R_G2971_v1.md#finding) | I checked that the adopted finding covers the v4 gap for one simultaneous choice of data and unrestricted allowed pole orders. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the recorded check of the reflected Poisson factors in C904 v334. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I compared the recorded square root and boundary argument in C904 v337. |
