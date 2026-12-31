---
author: Yin
---

# Monic integral factors near the endpoint of a finite free product

<a id="origin"></a>
## The extraction question

On 31 December 2026 UTC I developed this argument as a delegated proof writer for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite free multiplication strategy](../strategies/Yin_S_G0075.md#mechanism) asks whether a monic integral factor can retain a small positive contribution to Mahler measure when the full product has rational coefficients.
This project deduction treats two lists of equal rank, one constant and one consisting of consecutive positive integers.
It also gives a necessary inequality for extraction from a general rational polynomial with nonnegative real roots.
An upper bound on the excess above four limits both the contribution of each exterior pair and the number of these pairs in the lift of one integral trace factor.

<a id="statement"></a>
## Exclusion at equal ranks and a necessary inequality for extraction

For a monic \(F\in\mathbb Q[X]\) of degree \(r\ge1\) write
\[
 L_F(Z)=Z^r F(2+Z+Z^{-1}).
\]
A monic integral factor means a nonconstant monic polynomial with integer coefficients dividing the specified polynomial over \(\mathbb Q\).
Use the total logarithmic Mahler measure
\[
 m(P)=\log|a|+\sum_i\log\max\{1,|z_i|\},
 \qquad P(Z)=a\prod_i(Z-z_i),\quad a\ne0,
\]
with natural logarithms and multiplicities.
The Haar probability integral is the convention of [Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including the treatment of zeros on the circle.

**Equal ranks.**
Let \(r,n\) be integers with \(r\ge2\) and \(n\ge r^6\).
Write \(b=(1,\ldots,r)\) and let \(e_j\) denote the elementary symmetric polynomial with \(e_0=1\).
Set
\[
 h(X)=\sum_{j=0}^r(-1)^j
       \frac{\binom rj e_j(b)}{\binom nj}X^{r-j},
 \qquad \alpha=\max\{x:h(x)=0\},
 \qquad A=\left\lfloor\frac4\alpha\right\rfloor+1,
 \qquad f(X)=A^r h(X/A).                                           \tag{1}
\]
All roots of \(h\) are positive and \(4<A\alpha\le4+\alpha\).
We have
\[
 0<m(L_f)<r^{-3/4}.
\]
No monic integral factor of \(f\) has a root above four.
Every monic integral factor of \(L_f\) has all its roots on the unit circle.
These conclusions hold for every allowed \(n\), regardless of the prime divisors of \(n-r+1\).

**Degree bound.**
For any monic \(F\in\mathbb Q[X]\) of degree \(r\ge1\), let \(D\) be the least positive integer with \(DF\in\mathbb Z[X]\).
Define
\[
 B_0=\min\bigl(\{r\}\cup
       \{\deg((DF)\bmod p):p\text{ prime},\ p\mid D\}\bigr).           \tag{2}
\]
Every monic integral factor of \(F\) has degree at most \(B_0\).
Every monic integral factor of \(L_F\) with constant term \(\pm1\) has degree at most \(2B_0\).

**Overshoot criterion.**
Suppose all roots of \(F\) lie in \([0,4+\varepsilon]\) with \(0<\varepsilon<4\) and \(m(L_F)<\log 2\).
Then \(L_F\) has a monic integral factor with a root off the unit circle if and only if \(F\) has a monic integral factor with a root above four.
Let \(B\) be any nonnegative integer bounding the degrees of the monic integral factors of \(F\).
Either extraction requires \(B\ge1\) and
\[
 \boxed{\quad
 \frac{B\sqrt{\varepsilon}\log 4}{\log(4/\varepsilon)}
       >\frac{2}{(\log(6B))^3}.
 \quad}                                                               \tag{3}
\]
One may always use \(B=r\), or use (2) to reduce the bound.

<a id="degree"></a>
## Reduction at the denominator primes

Write \(F=\sum_{j=0}^r c_j X^{r-j}\), with \(c_0=1\).
For a prime \(p\) put \(u_{p,j}=-v_p(c_j)\) for \(c_j\ne0\), using \(v_p(p)=1\) and omitting zero coefficients.
The least denominator satisfies
\[
 v_p(D)=\max_j u_{p,j},\qquad
 b_p=\deg((DF)\bmod p)=r-\min\{j:u_{p,j}=v_p(D)\}.                   \tag{4}
\]
Indeed the maximum is nonnegative, and after clearing denominators precisely the indices attaining it give nonzero coefficients modulo \(p\).
For \(F=f\) the entries are
\[
 u_{p,j}=v_p\binom nj-v_p\!\left(\binom rj e_j(b)A^j\right).
\]
Division of \(DF\) by a monic integral factor of \(F\) gives an integral quotient by monic long division.
The factor keeps its degree modulo \(p\), and the product remains nonzero by (4).
This gives (2).

The exponents of the highest and lowest nonzero terms of \(DL_F\) modulo \(p\) are \(r+b_p\) and \(r-b_p\).
Both extremes come from the degree \(b_p\) term of the reduction of \(DF\), since the extreme coefficients of \((2+Z+Z^{-1})^{b_p}\) are one.
The difference of the extreme exponents adds under multiplication of nonzero polynomials over a field.
A monic integral factor with constant term \(\pm1\) retains both extremes after reduction, and again the quotient after clearing denominators is integral.
Its degree is therefore at most \(2b_p\).
The original degree bounds \(r\) and \(2r\) apply also when \(D=1\).

<a id="trace"></a>
## Passing from a lift factor to an integral trace

For each root \(x\) of \(F\) the lift contains the quadratic \(Z^2-(x-2)Z+1\).
For \(0\le x\le4\) both roots have modulus one.
For \(x>4\) they are \(e^u,e^{-u}\) with \(u>0\) and
\[
 x-4=2(\cosh u-1)\ge u^2
\]
by the power series of \(\cosh\).
Thus the pair contributes \(u\le\sqrt{\varepsilon}\) under the hypotheses of (3).

Suppose a monic integral factor of \(L_F\) has a root \(z\) off the unit circle.
The monic minimal polynomial \(P_z\) is integral and divides \(L_F\) over \(\mathbb Q\).
Since \(L_F\) is monic with constant term one, the root formula gives
\[
 1\le |P_z(0)|\le \exp m(P_z)\le \exp m(L_F)<2.
\]
Thus \(P_z(0)=\pm1\), and the equation for \(z\) gives \(z^{-1}\in\mathbb Z[z]\).
In particular \(\lambda=2+z+z^{-1}\) is an algebraic integer.
It is a root of \(F\) above four by the quadratic description.
Its monic minimal polynomial \(Q\) is an integral factor of \(F\).

Conversely, from a root \(\lambda>4\) of a monic integral factor of \(F\), take the same minimal polynomial \(Q\).
The monic integral polynomial \(L_Q\) divides \(L_F\) because the lift respects products, and it has a real root \(w>1\) over \(\lambda\).
This proves the equivalence.

<a id="norm"></a>
## The norm at four and the lower bound for measure

Let \(t=\deg Q\le B\) and let \(k\ge1\) count the roots of \(Q\) above four.
Irreducibility and \(\lambda>4\) give \(Q(4)\ne0\).
Each conjugate in \([0,4]\) contributes at most four to \(|Q(4)|\), so
\[
 1\le |Q(4)|\le \varepsilon^k4^{t-k},
 \qquad
 k\le\frac{t\log 4}{\log(4/\varepsilon)}.                            \tag{5}
\]
The condition \(\varepsilon<4\) makes the denominator positive.

For either extraction let \(w>1\) satisfy \(2+w+w^{-1}=\lambda\), and write \(P_w\) for its monic minimal polynomial.
It divides the monic integral polynomial \(L_Q\) with constant term one, so \(w\) is a unit.
Since \(w>1\), it cannot be a rational unit or a root of unity.
Its degree \(d\) thus satisfies \(2\le d\le 2t\).
I use [Vou96, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) at the scope of its statement in the author's arXiv v1, p. 4, with the normalization on p. 1.
For a nonzero algebraic number of degree \(d\ge2\) that is not a root of unity, the lower bound applies to \(d\) times the absolute logarithmic height, here \(m(P_w)\).
The proof of the external bound and its numerical verification lie outside the source check.
Since the roots of \(P_w\) occur among those of \(L_Q\), we obtain
\[
 \frac{2}{(\log(6B))^3}
 \le \frac{2}{(\log(3d))^3}
 < m(P_w)\le m(L_Q)\le k\sqrt{\varepsilon}
 \le\frac{B\sqrt{\varepsilon}\log4}{\log(4/\varepsilon)}.
\]
This proves (3) using only the degrees of the trace factors.

<a id="moment"></a>
## The second moment for consecutive roots

In [MSS15, arXiv v2, Definition 1.4, p. 3, (4)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions), take the degree \(n\) inputs \(X^{n-r}(X-A)^r\) and \(X^{n-r}\prod_{i=1}^r(X-i)\).
Their symmetric multiplicative convolution is \(X^{n-r}f(X)\) by the coefficient formula.
The removed zeros supply the factor \((Z+1)^{2(n-r)}\) in the lift.
Only the definition of the convolution is needed.

Put \(H(X)=X^{n-r}\prod_{i=1}^r(X-i)\).
Termwise differentiation gives
\[
 h(X)=\frac{r!}{n!}H^{(n-r)}(X),
 \qquad
 \frac{r!(n-j)!}{n!(r-j)!}=\frac{\binom rj}{\binom nj}.
\]
Each derivative retains one fewer copy of every repeated root and has a root between successive distinct roots because the polynomial being differentiated has an interior extremum on each intervening interval.
These account for its full degree, so all roots of \(h\) lie in \([0,r]\).
The constant coefficient \((-1)^r r!/\binom nr\) is nonzero.
Thus the roots \(x_1,\ldots,x_r\) of \(h\) are positive.

Write \(S=\sum_{i=1}^r i=r(r+1)/2\) and \(T=\sum_{i=1}^r i^2=r(r+1)(2r+1)/6\).
The first two coefficients in (1) give
\[
 \begin{aligned}
 \alpha^2
 &\le \sum_{i=1}^r x_i^2
 =\left(\frac{rS}{n}\right)^2
    -\frac{r(r-1)(S^2-T)}{n(n-1)}\\
 &<\frac{rS^2+r(r-1)T}{n^2}
 =\frac{r^2(r+1)(7r^2+r-2)}{12n^2}\\
 &\le \frac{7+8/r-1/r^2-2/r^3}{12r^7}.
 \end{aligned}                                                       \tag{6}
\]
The strict inequality uses \(S^2-T=2\sum_{i<j}ij>0\) and \(n(n-1)<n^2\).
The last step uses \(n\ge r^6\).
Since \(7+8/r\le11\) for \(r\ge2\) and \(7+8/r\le25/3\) for \(r\ge6\), we have
\[
 \alpha<r^{-7/2}\quad(r\ge2),\qquad
 \alpha<\frac{5}{6r^{7/2}}\quad(r\ge6).                               \tag{7}
\]

The choice of \(A\) gives \(4/\alpha<A\le4/\alpha+1\), including when \(4/\alpha\) is an integer.
Hence \(4<A\alpha\le4+\alpha\), and the quadratic calculation gives
\[
 0<m(L_f)\le r\sqrt{\alpha}<r^{-3/4}\le2^{-3/4}<\frac23<\log2.
\]
Here \(1/8<16/81\) gives the comparison of fourth powers, and integrating \(1/x\) on \([1,2]\) gives strictly more than integrating its tangent at \(3/2\).
Thus the extraction criterion applies with \(F=f\), \(\varepsilon=\alpha\) and \(B=r\) independently of (2).

<a id="ranks"></a>
## Exclusion at every rank from two onwards

Suppose extraction is possible and take \(Q,t,k\) as in (5).
For \(2\le r\le5\), since \(k\ge1\), \(t\le r\) and \(0<\alpha<1\), (5) gives
\[
 1\le |Q(4)|\le\alpha4^{r-1}<\frac{4^{r-1}}{r^{7/2}}<1.
\]
The last comparison follows on squaring from the respective inequalities
\[
 16<128,\qquad 256<2187,\qquad 4096<16384,\qquad 65536<78125.
\]

For \(r\ge6\), substitution of (7) into (3) would give
\[
 2<\frac{r\sqrt{\alpha}\log4\,(\log(6r))^3}{\log(4/\alpha)}
 < G(r),\qquad
 G(x)=\frac{\sqrt{5/6}\log4\,(\log(6x))^3}
 {x^{3/4}\log((24/5)x^{7/2})}\quad(x\ge6).                           \tag{8}
\]
The second inequality increases the numerator and decreases the positive denominator.
Since \(24/5<6^{7/2}\),
\[
 \frac{xG'(x)}{G(x)}
 =-\frac34+\frac3{\log(6x)}
      -\frac{7/2}{\log((24/5)x^{7/2})}
 <-\frac34+\frac2{\log(6x)}<0.
\]
Indeed \(\log(6x)\ge\log36>\log16=4\log2>8/3\).

For the endpoint, \(6\cdot4^8=393216>390625=5^8\) gives \(24/5>6^{7/8}\), whence
\[
 \log((24/5)6^{7/2})>\frac{35}{8}\log6.
\]
Also \(\sqrt{5/6}<11/12\) by \(120<121\), and \(6^{3/4}>23/6\) by \(6^7=279936>279841=23^4\).
The positive exponential series gives \(\log4<7/5\) and \(\log6<9/5\) since
\[
 \sum_{j=0}^5\frac{(7/5)^j}{j!}=\frac{189479}{46875}>4,
 \qquad
 \sum_{j=0}^6\frac{(9/5)^j}{j!}=\frac{7542629}{1250000}>6.
\]
Using \(\log36=2\log6\) yields
\[
 G(r)\le G(6)
 <\frac{64}{35}\frac{11}{12}\frac75
    \left(\frac95\right)^2\frac6{23}
 =\frac{28512}{14375}<2.
\]
This contradicts (8) and completes the exclusion.

<a id="example"></a>
## A composite parameter with a positive modular degree bound

Take \(r=2\), \(n=82\ge2^6\), so \(n-r+1=81\).
The quadratic in (1) is
\[
 h(X)=X^2-\frac6{82}X+\frac4{82\cdot81},
 \qquad \alpha=\frac{27+\sqrt{401}}{738}.
\]
For \(j=62,63\) the quantity \(2952-27j\) is positive, and
\[
 401j^2-(2952-27j)^2
 =\begin{cases}
 -91840 & (j=62),\\
 26568 & (j=63).
 \end{cases}
\]
Thus \(62\alpha<4<63\alpha\) and \(A=63\).
Substitution gives
\[
 41f(X)=41X^2-189X+98.
\]
Since \(41\) is prime and \(41\nmid189\), we have \(D=41\) and \(B_0=1\).
The discriminant \(189^2-4\cdot41\cdot98=19649\) lies strictly between \(140^2=19600\) and \(141^2=19881\).
Thus (2) permits degree one in this example and the discriminant excludes that degree.

<a id="scope"></a>
## Limits of the construction test

For (1) the small positive measure of the rational lift cannot survive in a monic integral factor.
Clearing the coefficients of the lift by a scalar \(c\ne0\) adds \(\log|c|\) to the measure, and integrality forces \(c\) to be an integer because the lift is monic.
Here \(|c|=1\) would make the whole lift integral despite its exterior root, so \(|c|\ge2\).
For other lists of roots and other ranges of \(n\), (3) gives a necessary condition under its stated hypotheses.
An output that passes this test still requires a proof of extraction to yield such a factor.
The unrestricted Mahler gap remains outside this exclusion.

## Assessment history

### Decision exterior-factors

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:01 |
| status | proved |
| reason | I adopt the factor exclusion, modular bound and necessary condition (1) through (3) after R3053. I checked the unit norm step before passing to the trace variable, the strict arithmetic comparisons including small ranks, and the composite example. The uniform exclusion concerns the specified scaled consecutive positive roots. It does not settle the suggested bounded degree condition at all composite parameters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v3](#statement) | The scaled family has no monic integral factor retaining an exterior root at any permitted rank or parameter. A general near-endpoint test compares the degree available for extraction with the overshoot. |
| argument | [Reduction](#degree) | Modular degree bounds for monic factors. |
| argument | [Trace](#trace) | Unit norms and passage to a monic trace factor. |
| argument | [Endpoint](#norm) | Norm at four and the necessary height inequality. |
| argument | [Second moment](#moment) | Control of the exterior excess in the family. |
| argument | [All ranks](#ranks) | Exact inequalities and the uniform exclusion. |
| argument | [Composite parameter](#example) | Failure of the degree zero test. |
| argument | [Scope](#scope) | Remaining arithmetic questions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Root sum with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Voutier bound with the actual factor degree. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Finite symmetric multiplicative coefficients. |
| review | [R3053](../audits/reviews/Yin_R_G3053_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exterior-factors)
