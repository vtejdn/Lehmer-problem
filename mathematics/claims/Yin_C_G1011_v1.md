---
author: Yin
---

# Denominators and irreducibility for finite free multiplication at equal ranks

<a id="origin"></a>
## A construction from positive roots and zeros

I proposed the [multiplicative construction in S75](../strategies/Yin_S_G0075.md#mechanism) and developed the following argument on 31 December 2026 UTC as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [gap for two additive inputs](Yin_C_G1003_v5.md#statement) motivates testing another operation before the reciprocal lift.
Here the two input polynomials have the same number of positive roots, and this number grows sublinearly in their common degree in the asymptotic test.
Scaling one list by an integer can put the largest output root just above four with arbitrarily small total exterior contribution.
The sum and sum of squares of the output roots then force a large denominator at the constant term after removal of the zero roots.
For a choice of prime parameters all the exterior roots belong to one irreducible factor carrying the full denominator.

<a id="statement"></a>
## The whole lift and the factor at prime parameters

Let \(1\le r\le n\) be integers and take the monic integer polynomials
\[
 P(X)=X^{n-r}\prod_{i=1}^r(X-a_i),\qquad
 Q(X)=X^{n-r}\prod_{i=1}^r(X-b_i),
\]
where \(a_i,b_i>0\) are real and multiplicities count.
Call \(r\) the rank of each input.
With \(e_j\) the elementary symmetric polynomial and \(e_0=1\), set
\[
 \begin{aligned}
 P\boxtimes_n Q&=X^{n-r}f(X),\qquad
 f(X)=\sum_{j=0}^r(-1)^j
             \frac{e_j(a)e_j(b)}{\binom nj}X^{r-j},\\
 H(z)&=z^r f(2+z+z^{-1}),\\
 L(z)&=z^n(P\boxtimes_n Q)(2+z+z^{-1})=(z+1)^{2(n-r)}H(z).
 \end{aligned}                                                     \tag{1}
\]
This is the [symmetric multiplicative convolution of MSS15, arXiv v2, Definition 1.4, p. 3, (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) in dimension \(n\).
Both \(H\) and \(L\) are monic reciprocal polynomials over \(\mathbb Q\) with constant term one.
Let \(D\) be the least positive integer for which \(Df\in\mathbb Z[X]\).
It is also the least positive integer clearing either lift.

Use natural logarithms and the [Haar probability integral of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial the [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m\left(c\prod_j(z-\beta_j)\right)=
             \log|c|+\sum_j\log\max(1,|\beta_j|).
\]
Write \(\lambda_1,\ldots,\lambda_r\) for the roots of \(f\) and \(\rho=\max_i\lambda_i\).
All \(\lambda_i\) are positive real numbers.
For every nonzero scalar \(c\) we have
\[
 m(cL)=m(cH)=\log|c|+
       \sum_{\lambda_i>4}\operatorname{arcosh}\frac{\lambda_i-2}{2}.
                                                                    \tag{2}
\]
Either lift multiplied by \(c\) is integral precisely when \(c\in D\mathbb Z\).

**Equal ranks.**
For \(2\le r\le n\) put
\[
 K_{n,r}=r-\frac{n(r-1)^2}{r(n-1)},\qquad
 B_{n,r}=\frac rn\binom nr^{1/r}.
\]
Then
\[
 D^{-1/r}\le |f(0)|^{1/r}\le \frac{\rho}{K_{n,r}B_{n,r}}.           \tag{3}
\]
Along every sequence with \(r\to\infty\) and \(r=o(n)\), the product \(K_{n,r}B_{n,r}\) tends to \(2e\).
In particular, if also \(\rho\le4+o(1)\), then
\[
 |f(0)|\le (2/e+o(1))^r,\qquad
 \log D\ge (1-\log 2-o(1))r.                                       \tag{4}
\]
Along any sequence with \(r\to\infty\) and \(r=o(n)\), all sufficiently late terms satisfy
\[
  m(cL)=m(cH)\ge\log 2\qquad
  \text{for every }c\in D\mathbb Z\setminus\{0\}.
\]
This conclusion requires no upper bound on \(\rho\).

**Rational approximation.**
For integers \(r\ge4\) and \(n\ge r^6\), take \(b_i=i\) and write
\[
 h(X)=\frac{r!}{n!}Q^{(n-r)}(X),\qquad
 \alpha=\max\{x\in\mathbb R\mid h(x)=0\},\qquad
 A=\left\lfloor\frac4\alpha\right\rfloor+1.
                                                                    \tag{5}
\]
Set \(a_i=A\) for all \(i\).
These choices give two nonscalar monic integer inputs and
\[
 f(X)=A^r h(X/A),\qquad
 4<\rho\le4+r^{-3},\qquad
 0<m(H)=m(L)\le r^{-1/2}.                                          \tag{6}
\]
The bound (4) applies as \(r\to\infty\) uniformly for \(n\ge r^6\).

**Prime parameters.**
For the inputs in (5) take a prime \(\ell>r^6\) and \(n=\ell+r-1\).
Then \(\ell\) divides \(D\) exactly once, and \(f\) and \(H\) are irreducible over \(\mathbb Q\).
The primitive integer polynomial \(DH\) is the only irreducible factor of \(DL\) with a nontorsion root, up to sign.
Its total logarithmic measure is \(\log D+m(H)\).

<a id="lift"></a>
## Roots and denominators of the lift

The input coefficients at \(X^{n-j}\) are \((-1)^je_j(a)\) and \((-1)^je_j(b)\) for \(0\le j\le r\), and the remaining coefficients vanish.
This gives (1) with the binomial denominator at dimension \(n\).
I use [MSS15, arXiv v2, Theorem 1.6, p. 4](../audits/literature/MSS15/Yin_U001.md#mss15-u001) at the inspected statement level for preservation of nonnegative real roots.
Both inputs meet its hypothesis including the repeated zeros.
The original proof was not reviewed here.
Since
\[
 f(0)=(-1)^r\frac{\prod_i a_i\prod_i b_i}{\binom nr}\ne0,            \tag{7}
\]
the convolution has exactly \(n-r\) zeros at the origin and all remaining roots are positive.

Each root \(\lambda_i\) gives the factor \(z^2+(2-\lambda_i)z+1\) of \(H\).
For \(0<\lambda_i\le4\) its two roots have modulus one, including a double root at one when \(\lambda_i=4\).
For \(\lambda_i>4\) they are \(\exp(\pm t_i)\) with \(t_i>0\) and \(2\cosh t_i=\lambda_i-2\).
A zero of the convolution at the origin gives \((z+1)^2\).
The root formula, including the circle zeros, proves (2).

If \(f(X)=\sum_{j=0}^r c_j X^{r-j}\), then
\[
                 H(z)=\sum_{j=0}^r c_j z^j(1+z)^{2(r-j)}.
\]
Reading coefficients from degree zero upwards recovers each \(c_j\) by subtracting an integral linear combination of the preceding \(c_i\).
This also works after multiplying by any scalar, and replacing \(r\) by \(n\) in the exponent gives the same recovery for \(L\).
Thus the three polynomials \(f,H,L\) have the same clearing scalars.
Monicity forces such a scalar to be an integer, and the least common multiple of the reduced coefficient denominators is \(D\).
In particular \(Df,DH,DL\) are primitive, since a common prime divisor of the coefficients would also divide the leading coefficient \(D\) and allow a smaller clearing integer.

<a id="moments"></a>
## The first two coefficients and the product of the roots

Suppose \(r\ge2\).
Let \(u,v\) be the respective means of the positive input lists and let \(\mu=r^{-1}\sum_i\lambda_i\).
The coefficient of \(X^{r-1}\) in \(f\) gives \(r\mu=r^2uv/n\).
Subtracting twice the coefficient of \(X^{r-2}\) from the square of this sum gives
\[
 \sum_i\lambda_i^2=r^2\mu^2-
                     \frac{2e_2(a)e_2(b)}{\binom n2}.
\]
Since \(\sum_i(a_i-u)^2\ge0\), we have \(2e_2(a)=r^2u^2-\sum_i a_i^2\le r(r-1)u^2\).
The same bound with \(v\) holds for the second list.
Using \(uv=n\mu/r\) yields
\[
 \rho\ge\frac{\sum_i\lambda_i^2}{r\mu}
       \ge\left(r-\frac{n(r-1)^2}{r(n-1)}\right)\mu
       =K_{n,r}\mu.                                                  \tag{8}
\]
Here the first inequality sums \(\lambda_i^2\le\rho\lambda_i\), and
\[
 K_{n,r}=2-\frac1r-\frac{(r-1)^2}{r(n-1)}\ge1
\]
because \(n\ge r\).

The product of each positive list is at most the corresponding mean to the power \(r\), as follows by summing \(\log x\le x-1\) over the ratios to that mean.
Hence (7) and (8) give
\[
 |f(0)|^{1/r}\le \frac{uv}{\binom nr^{1/r}}
                  =\frac{\mu}{B_{n,r}}\le\frac{\rho}{K_{n,r}B_{n,r}}.
\]
The nonzero integer \(Df(0)\) has absolute value at least one, proving the other inequality in (3).

For \(r\to\infty\) and \(r=o(n)\) we have \(K_{n,r}\to2\) and
\[
 \log B_{n,r}=\log r-\frac{\log(r!)}r+
              \frac1r\sum_{j=0}^{r-1}\log(1-j/n)=1+o(1).
\]
Indeed the last average lies between \(\log(1-(r-1)/n)\) and zero.
The integral of \(\log x\) from \(1\) to \(r\) differs from \(\log(r!)\) by at most \(\log r\), by the upper and lower sums on the unit intervals.
This proves the limit.
If \(\rho\le4+o(1)\), then (3) gives \(|f(0)|^{1/r}\le2/e+o(1)\).
Since \(f(0)\ne0\), its denominator in lowest terms is at least \(1/|f(0)|\) and divides \(D\).
Taking logarithms yields (4).

For an integral multiple \(cH\) or \(cL\) with \(|c|\ge2\), (2) already gives the asserted gap.
If \(|c|=1\), then \(D=1\) and (3) gives \(\rho\ge K_{n,r}B_{n,r}\).
Eventually this exceeds \(2+2\cosh(\log 2)=9/2\), since \(2e>9/2\).
The largest root alone then contributes more than \(\log 2\) in (2).

<a id="scale"></a>
## Choosing the integer scale

For \(b_i=i\), first set all \(a_i=1\).
Differentiating \(Q\) in (5) multiplies the coefficient of \(X^{n-j}\), after normalization, by
\[
             \frac{r!(n-j)!}{n!(r-j)!}=\frac{\binom rj}{\binom nj}
             \qquad(0\le j\le r).
\]
Thus the polynomial after removing zero roots is exactly \(h\) by (1).
In particular \(h\) is monic with \(r\) positive roots.
Writing \(S=\sum_{i=1}^r i=r(r+1)/2\), their sum is \(rS/n\).
Their maximum satisfies
\[
                  0<\frac Sn\le\alpha\le\frac{rS}{n}
                    \le\frac{r^3}{n}\le r^{-3}.                    \tag{9}
\]
Replacing every \(a_i\) by the positive integer \(A\) in (5) multiplies \(e_j(a)\) by \(A^j\).
Consequently \(f(X)=A^r h(X/A)\) and \(\rho=A\alpha\).
The floor in (5) gives \(4<A\alpha\le4+\alpha\), including when \(4/\alpha\) is an integer.
Since \(n>r\), both inputs have a zero root and a positive root.
The lift has at least one exterior root, which has infinite multiplicative order.
Every exterior contribution \(t_i\) satisfies \(t_i^2\le2(\cosh t_i-1)=\lambda_i-4\le\alpha\).
Summing over at most \(r\) such roots gives \(0<m(H)\le r\sqrt{\alpha}\le r^{-1/2}\).
This proves (6).
In (4) the bounds on the errors now use only \(r/n\le r^{-5}\), (9) and the estimate on \(\log(r!)\).

<a id="prime"></a>
## Irreducibility after clearing at one prime

Take \(n=\ell+r-1\) with \(\ell>r^6\) prime.
Such primes exist for each \(r\), for instance by taking a prime divisor of \((r^6)!+1\).
By (9) and \(S\ge10\),
\[
                 1\le A\le4n/S+1\le 2n/5+1<\ell,
\]
where the last inequality follows from \(2r+3<3\ell\).
For \(j<r\) none of the \(j\) consecutive factors in \(n(n-1)\cdots(n-j+1)\) is divisible by \(\ell\), since they lie strictly between \(\ell\) and \(2\ell\).
For \(j=r\) the additional factor is \(\ell\), and every \(j!\) here is prime to \(\ell\).
It follows that \(\ell\) divides \(\binom nr\) exactly once and divides none of the earlier binomial denominators.
The numerator in
\[
                       f(0)=(-1)^r\frac{A^r r!}{\binom nr}
\]
is prime to \(\ell\).
Hence \(\ell\) divides \(D\) exactly once, \(\ell\nmid Df(0)\), and every coefficient of \(Df\) at a positive power of \(X\) is divisible by \(\ell\).

Put \(g(X)=DX^r f(1/X)\) and let \(d_0=Df(0)\) be its leading coefficient.
The polynomial
\[
                        W(X)=d_0^{r-1}g(X/d_0)
\]
is monic and integral.
For \(0\le k<r\) its coefficient at \(X^k\) is \(d_0^{r-1-k}[X^k]g\), divisible by \(\ell\).
Its constant term \(d_0^{r-1}D\) is divisible by \(\ell\) exactly once.
The [monic Eisenstein criterion of Con26d, undated author notes, Theorem 4.1, pp. 3–4](../audits/literature/Con26d/Yin_U001.md#con26d-u001) gives irreducibility of \(W\) over \(\mathbb Q\).
The invertible rational scaling gives irreducibility of \(g\), and reversal gives irreducibility of \(f\) since \(f(0)\ne0\).

For these finite parameters, \(K_{n,r}\ge2-1/r-r/(n-1)\ge3/2\) by \(r\ge4\) and \(n\ge r^6\).
Hence (8) gives \(\mu\le(4+r^{-3})/(3/2)<4\).
There is a root \(\lambda\) of \(f\) in \((0,4)\).
The real field \(\mathbb Q(\lambda)\) has degree \(r\), and \(z^2+(2-\lambda)z+1\) has negative discriminant \(\lambda(\lambda-4)\) there.
For either root \(z_0\) of this quadratic we have \(\lambda=2+z_0+z_0^{-1}\).
Thus \(\mathbb Q(z_0)\) contains \(\mathbb Q(\lambda)\) with relative degree two and has degree \(2r\) over \(\mathbb Q\).
Since \(H(z_0)=0\) and \(\deg H=2r\), this proves irreducibility of \(H\).
Primitivity of \(DH\), the factorization of \(L\) in (1) and the exterior root in (6) give the asserted obstruction to extracting a factor.

<a id="limits"></a>
## The remaining test for a composite parameter

The estimate (4) concerns the whole lift at equal ranks with \(r=o(n)\), \(r\to\infty\) and \(\rho\le4+o(1)\).
It leaves unequal ranks and the cost of individual factors in a reducible lift open.
Keep (5) with \(n\ge r^6\) and \(n-r+1\) composite.
For all sufficiently large \(r\) we have \(D>1\) uniformly in this range by (4).
The next question is whether an absolute \(C\) satisfies
\[
               \min_{p\mid D,\ p\ \text{prime}}
                     \deg\big((Df)\bmod p\big)\le C                 \tag{10}
\]
for every sufficiently large \(r\) and every such \(n\).
Each reduction is nonzero by primitivity.
If a monic \(G\in\mathbb Z[X]\) divides \(f\) over \(\mathbb Q\), division of \(Df\) by \(G\) gives an integral quotient by monicity.
Reduction modulo every \(p\mid D\) preserves the degree of \(G\), so the left side of (10) bounds \(\deg G\) from above.

To see the relevance to all factors of the lift, suppose that an integer polynomial \(U\) dividing \(DL\) has \(0<m(U)<\log 2\).
Its leading and constant coefficients have absolute value one, since they are nonzero integers bounded by \(\exp m(U)\) by the root formula.
Change its sign to make it monic.
Some root \(z_1\) has modulus greater than one and hence \(\lambda=2+z_1+z_1^{-1}\) is a root of \(f\) greater than four.
Write \(U(z)=z^k+\sum_{j=0}^{k-1}u_jz^j\).
Let \(T\) have ones on the superdiagonal, last row \((-u_0,\ldots,-u_{k-1})\) and all remaining entries zero.
Expanding down the first column gives \(\det T=(-1)^ku_0=\pm1\), so the adjugate formula gives an integral inverse.
The vector \((1,z_1,\ldots,z_1^{k-1})^\top\) has eigenvalue \(z_1\) for \(T\) by \(U(z_1)=0\), hence eigenvalue \(\lambda\) for \(2I+T+T^{-1}\).
The latter matrix has monic integral characteristic polynomial.
The monic minimal polynomial \(G\) of \(\lambda\) therefore belongs to \(\mathbb Z[X]\) by [Con26d, Theorem 2.1, pp. 2–3](../audits/literature/Con26d/Yin_U001.md#con26d-u001).
Indeed, in a proper factorization of a monic integer polynomial into monic rational factors, the integral rescalings in that theorem have leading coefficients multiplying to one, so each rescaling is by a sign.
Both uses of Con26d rely on the indicated statements with their proofs inspected on pp. 2–4.
Now \(G\mid f\) over \(\mathbb Q\).
Conversely, let \(G\) be any monic integral divisor of \(f\) with a root greater than four.
Writing \(Df=GV\) with \(V\) integral and substituting \(2+z+z^{-1}\) gives
\[
 DH(z)=\big(z^{\deg G}G(2+z+z^{-1})\big)
        \big(z^{\deg V}V(2+z+z^{-1})\big).
\]
The first factor is monic integral and has positive measure at most \(m(H)\) by the root calculation in (2).

Under (10), these \(G\) would have bounded degree and all their roots would lie in \((0,5)\) by (6).
Expanding the product of their linear factors bounds every integer coefficient in terms of \(C\), so only finitely many \(G\) could occur.
Their roots greater than four would stay a fixed positive distance from four whenever any occur, contrary to (6) for arbitrarily large \(r\).
Thus (10) would exclude shrinking positive measures even after factor selection in this composite family.
The bound (10) remains open here, and unbounded reduction degrees alone would supply no integral divisor.

## Assessment history

### Decision equal-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:01 |
| status | proved |
| reason | I adopt (1) through (9) and the conditional implication of (10) after R3051. I checked the leading coefficient charge for the entire lift, the arithmetic at the last coefficient, the rank range for the explicit scaling and the real embedding used to pass from the trace factor to its lift. The rational example has small positive exterior measure. Its cleared polynomial does not. No uniform assertion of (10) is selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v1](#statement) | For equal growing sublinear positive ranks the entire integral lift has a gap. The rational example approaches the interval and the prime choices retain the denominator in the only nontorsion factor. |
| argument | [Reciprocal lift](#lift) | Exterior roots and the leading coefficient. |
| argument | [Moments and product](#moments) | The cost in the sublinear regime. |
| argument | [Integral scale](#scale) | An exterior root approaching four. |
| argument | [Prime parameter](#prime) | Irreducibility of the trace polynomial and its lift. |
| argument | [Composite parameters](#limits) | Conditional modular test. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Symmetric finite multiplication and nonnegative real roots. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Source scope for preservation of real roots. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total root sum. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Monic factors and the Eisenstein argument. |
| support | [C1003 v5](Yin_C_G1003_v5.md#statement) | Comparison with the additive operation. |
| review | [R3051](../audits/reviews/Yin_R_G3051_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-equal-ranks)
