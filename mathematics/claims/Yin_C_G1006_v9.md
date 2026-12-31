---
author: Yin
---

# Simultaneous denominator bounds for a Hankel matrix of divided power sums

<a id="origin"></a>
## From one prime multiple to a full set of columns

On 31 December 2026 UTC I developed this argument as a research delegate for Sheng Yin in the [late power sum investigation](../strategies/Yin_S_G0072.md#late) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [prime congruences in C1006 v3](Yin_C_G1006_v3.md#primes) test a discrepancy at one index by observing its prime multiples.
We divide the differences of power sums by their indices and form a Hankel matrix.
After multiplication by each selected prime, the first nonzero residue occurs on an entire anti-diagonal.
The rows of an invertible minor may depend on the prime, while the columns and the integral vector being tested stay the same.
This gives a bound for every rational correction of sufficiently small common denominator.
A product of cyclotomic polynomials tests what the bound can say about approximation over the reals.

<a id="statement"></a>
## The column rank and the index of the lattice

Use natural logarithms and the [total logarithmic Mahler measure of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b_0\prod_j(z-\alpha_j)\right)
       =\log|b_0|+\sum_j\log\max(1,|\alpha_j|),\qquad b_0\ne0,
\]
counting roots with multiplicity.
Let \(P\) run through [monic strict records in C933 v35, (9)](Yin_C_G0933_v35.md#records) of degree \(d\) with \(\mu=m(P)\to0^+\).
Thus \(\mu\) is the smallest positive measure among all nonzero integer polynomials of degree at most \(d\) and lies strictly below the minimum through \(d-1\).
By the reduction there, \(d\to\infty\) and eventually \(P\) is irreducible and reciprocal with \(P(0)=1\), and every positive power of a root has degree \(d\).
Work on this tail with \(d\ge3\).

Allow any \(B\in\mathbb Z[z]\) with \(B(0)=1\), \(\deg B\le d\), \(m(B)\le1\) and \(B\ne P\).
In formal series at zero put
\[
 \begin{aligned}
 F&=-\log(P/B)=\sum_{n\ge1}c_nz^n,\qquad
 r=\operatorname{ord}_0(P-B),\qquad a=c_r=-[z^r]\bigl(P-B\bigr),\\
 t&=d/r,\qquad h=\lfloor d/3\rfloor,\qquad
 H_{ij}=c_{d+1+i+j}\quad(0\le i<2h,\ 0\le j<h).
 \end{aligned}                                                        \tag{1}
\]
Indeed \((P-B)/B\) first differs from zero at degree \(r\), where its coefficient is \([z^r]\bigl(P-B\bigr)\).
The series for \(-\log(1+(P-B)/B)\) gives the asserted nonzero integer \(a\).
The numbers \(n c_n\) are the power sums of the inverse roots of \(P\) minus those of the inverse roots of \(B\), by expansion of the linear factors with constant term one.
The inverse roots of \(P\) form its original root list by reciprocity.

Let \(R\in\mathbb Q^{2h\times h}\) and let \(b\ge1\) be any integer with \(bR\) integral.
Define
\[
 \begin{aligned}
 A&=H-R,\qquad
 \Lambda_R=\{x\in\mathbb Z^h\mid Ax\in\mathbb Z^{2h}\},\\
 D&=\operatorname{lcm}(1,\ldots,\lfloor 2t\rfloor),\qquad
 L=\operatorname{lcm}(D,b),\\
 \mathcal P_b&=\left\{p\ \text{prime}\ \middle|\quad
             \frac{d+h}{r}<p\le\frac{d+2h}{r},\quad p\nmid ab\right\},
 \qquad M_b=\prod_{p\in\mathcal P_b}p .
 \end{aligned}                                                        \tag{2}
\]
An empty product equals one.
For integral corrections we can take \(b=1\), and \(\Lambda_R=\Lambda_0\).

**Finite conclusions.**
For every \(p\in\mathcal P_b\), the matrix \(pA\) is integral at \(p\) and has column rank \(h\) modulo \(p\).
Writing \(\mathbb Z_{(p)}\) for the rationals with denominator prime to \(p\), we have
\[
 \begin{aligned}
 \{x\in\mathbb Z_{(p)}^h\mid Ax\in\mathbb Z_{(p)}^{2h}\}
        &=p\mathbb Z_{(p)}^h,\\
 L\mathbb Z^h&\subseteq\Lambda_R\subseteq M_b\mathbb Z^h,\\
 M_b^h&\mid [\mathbb Z^h:\Lambda_R]\mid L^h .
 \end{aligned}                                                        \tag{3}
\]
Each selected prime occurs in the index with exponent exactly \(h\).
If \(M_b>1\), then \(A\) has rank \(h\) and its ordinary kernel is zero over every field of characteristic zero.
In particular a correction lowering the rank must satisfy \(M_1\mid b\).

**Size on records.**
Uniformly in \(B\) we have \(t\gg\mu^{-1/3}\) and \(|a|\ll t\).
For any choices of \(R,b\) with \(\log b=o(t)\), we obtain
\[
 \log M_b=(1/3+o(1))t,\qquad
 \log L=(2+o(1))t,\qquad
 \frac1h\log[\mathbb Z^h:\Lambda_R]\asymp t .                          \tag{4}
\]
Thus full column rank and the zero kernel hold eventually for all such sequences.
A common denominator with logarithm of order \(t\) can already allow rank zero.
The [multiplier bound](#multipliers) has the same logarithmic scale.
The [cyclotomic example](#cauchy) gives (3) and (4) at \(t=d\) together with exponentially accurate real approximations of increasing rank.

<a id="first"></a>
## Size and location of the first difference

We adapt the [first difference calculation of C1006 v3](Yin_C_G1006_v3.md#comparison) to include degree \(d\) and a bounded measure for \(B\).
Let \(D_{2d}(P)\) be the Gram determinant of the coefficient vectors of \(z^jP\), \(0\le j<d\), in length \(2d\), and put \(G=d^{-1}\log D_{2d}(P)-2\mu\).
In [C993 v2, (1) and (3)](Yin_C_G0993_v2.md#statement) take the comparison polynomial \(Q=B\) over \(\mathbb Q\).
The hypotheses on \(P\) hold by the record reduction.
Irreducibility gives \(\deg\gcd(P,B)=0\), since a multiple of \(P\) of degree at most \(d\) with constant term one would equal \(P\).
Thus the reduced degree in that estimate is \(d\), and \(j(Q)\) in its formula (3) equals our \(r\).
At every finite place the maximum absolute value of the coefficients of \(B\) is one by integrality and \(B(0)=1\).
Thus the height used there is \(m(B)\), so
\[
           G\gg\mu^{-1/3},\qquad r\ll d(1+m(B))/G\ll d/G .              \tag{5}
\]
In particular \(t\gg\mu^{-1/3}\to\infty\).

Write \(\theta=z\,d/dz\), \(W=(\theta P)B-P\theta B\) and \(T=W/(PB)=\theta(P/B)/(P/B)\).
The expansion of \(P-B\) in (1) gives \(W=-ra z^r+O(z^{r+1})\).
Use [Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pp. 1–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for \(z^{-r}W\), a polynomial nonzero at zero.
With \(\nu\) probability arclength on the unit circle this gives
\[
 \begin{aligned}
 \log(r|a|)&\le m(W)=\mu+m(B)+\int\log|T|\,d\nu\\
            &\le\mu+m(B)+\log d+\int\log^+(|T|/d)\,d\nu .
 \end{aligned}
\]
Here \(\log^+v=\log\max(1,v)\) for \(v\ge0\), and the equality follows from \(W=PBT\) off finitely many zeros and poles with integrable logarithms.
The rational function \(P/B\) has degree at most \(d\), so the [integrated estimate following (2) in C1007 v1](Yin_C_G1007_v1.md#derivative) bounds the last integral by an absolute constant.
This proves \(|a|\ll t\).

<a id="minor"></a>
## A minor for each prime

The finite argument uses only the integral polynomials with constant term one, \(P\ne B\), their degree bounds and \(d\ge3\).
Use the [formal Euler expansion in C1006 v3](Yin_C_G1006_v3.md#primes)
\[
      P/B=\prod_{j\ge1}(1-z^j)^{a_j},\qquad
      a_j\in\mathbb Z,\qquad
      c_n=\sum_{q\mid n}\frac{a_{n/q}}q .                             \tag{6}
\]
Indeed the quotient has integral Taylor coefficients because \(B(0)=1\).
Successively dividing out the terms of lower degree determines \(a_j\) as the negative of the remaining coefficient of degree \(j\).
The formal logarithm gives the last identity.
We have \(a_j=0\) for \(j<r\) and \(a_r=a\).

The indices in \(H\) range from \(d+1\) to \(d+3h-1\le2d-1\).
A nonzero summand in (6) requires \(q\le n/r<2t\).
Consequently \(DH\) and \(LA\) are integral.
Fix \(p\in\mathcal P_b\).
Since \(p>t\), the only possible denominator \(q\) divisible by \(p\) in a nonzero summand is \(p\) itself.
The matrix \(pR\) is zero modulo \(p\) because \(p\nmid b\).
For \(n=d+1+i+j\) we obtain \(pA_{ij}\in\mathbb Z_{(p)}\) and
\[
      pA_{ij}\equiv
      \begin{cases}
         a_{n/p} & p\mid n,\\
         0 & p\nmid n
      \end{cases}
      \pmod p .                                                        \tag{7}
\]
This includes indices \(n\) divisible by higher powers of \(p\).

Set \(i_p=pr-d-h\).
The interval in (2) gives \(1\le i_p\le h\), so rows \(i_p,\ldots,i_p+h-1\) all lie in the matrix.
In row \(i_p+s\) and column \(j\), the index is \(pr+1-h+s+j\).
For \(s+j<h-1\) the entry in (7) vanishes since \(n<pr\).
For \(s+j=h-1\) it equals \(a\bmod p\).
Reversing the columns makes the minor lower triangular modulo \(p\) with nonzero diagonal.
Thus the determinant before reversal is \((-1)^{h(h-1)/2}a^h\bmod p\).
The minor is nonzero over \(\mathbb Q\), proving the rank and ordinary kernel assertions whenever a selected prime exists.

<a id="index"></a>
## The kernel modulo integers and its index

If \(x\in\mathbb Z_{(p)}^h\) and \(Ax\in\mathbb Z_{(p)}^{2h}\), then \((pA)x\) reduces to zero modulo \(p\).
The minor forces every coordinate of \(x\) to vanish modulo \(p\).
Conversely \(x=py\) with \(y\in\mathbb Z_{(p)}^h\) gives \(Ax=(pA)y\in\mathbb Z_{(p)}^{2h}\).
For integral \(x\in\Lambda_R\) these divisibilities hold on the same vector at every selected prime.
Hence \(\Lambda_R\subseteq M_b\mathbb Z^h\), while integrality of \(LA\) gives \(L\mathbb Z^h\subseteq\Lambda_R\).
Multiplication of indices proves (3).
For each \(p\in\mathcal P_b\) we have \(p\le 2t<p^2\) and \(p\nmid b\), so \(p\) divides \(L\) exactly once.
The two divisibilities in (3) give the asserted exact exponent.
For the full index, reduction of \(LA\) modulo \(L\) gives a homomorphism from \((\mathbb Z/L\mathbb Z)^h\) to \((\mathbb Z/L\mathbb Z)^{2h}\) with kernel \(\Lambda_R/L\mathbb Z^h\).
Its image has cardinality \([\mathbb Z^h:\Lambda_R]\).
Also \(M_b=M_1/\gcd(M_1,b)\), proving the necessary divisibility of \(b\) for any rank loss.

For the sizes use [Ked07, Spring 2007, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent two.
I use the inspected statement of the prime estimate, whose full proof is omitted in the lecture.
In the [von Mangoldt convention](../audits/literature/Vau77/Yin_U001.md#prime-exponential-sum) it gives
\[
 \psi(y)=\sum_{p^j\le y,\ j\ge1}\log p
            =y+O\big(y/(\log y)^2\big)
\]
where \(p\) runs through primes.
The terms with \(j\ge2\) contribute at most \(\sqrt y\log y\), since each prime up to \(\sqrt y\) contributes at most \(\log y\).
The sum of \(\log p\) over all primes in the interval in (2) is therefore \(h/r+o(t)\), as the endpoints both lie between \(t\) and \(2t\).
The excluded primes cost at most \(\log|a|+\log b=o(t)\) under (5), \(|a|\ll t\) and \(\log b=o(t)\).
Since \(h/d\to1/3\), this proves the estimate for \(M_b\).
The exponent of each prime in \(D\) counts its positive powers at most \(2t\), so \(\log D=\psi(2t)=(2+o(1))t\).
Now \(D\le L\le Db\) and (3) give (4).
More precisely, \(b\Lambda_0\subseteq\Lambda_R\) and \(b\Lambda_R\subseteq\Lambda_0\) since \(bR\) is integral.
Taking indices shows that the normalized logarithm of the index changes by at most \(\log b\) under this correction.

The scale for a common denominator allowing rank loss is sharp up to absolute factors in its logarithm.
Indeed \(M_1\mid b\) is necessary, and \(R=H\) has common denominator \(D\) and gives \(A=0\).

<a id="multipliers"></a>
## Polynomial coefficients and the exact integrality test

For \(x\in\mathbb Z^h\) put \(U_x(z)=\sum_{j=0}^{h-1}x_j z^{h-1-j}\).
Reversing the coefficients in this definition gives
\[
 [z^{d+h+i}]U_x F
       =\sum_{j=0}^{h-1}x_j c_{d+1+i+j}=(Hx)_i
                 \qquad(0\le i<2h).                                   \tag{8}
\]
Thus the product coefficients tested run from \(d+h\) through \(d+3h-1\).
Each difference \([z^{d+h+i}]U_x F-(Rx)_i\) belongs to \(L^{-1}\mathbb Z\).
Writing \(\operatorname{dist}(u,\mathbb Z)=\min_{k\in\mathbb Z}|u-k|\), we obtain
\[
 \max_{0\le i<2h}\operatorname{dist}
         \big([z^{d+h+i}]U_x F-(Rx)_i,\mathbb Z\big)<1/L
              \quad\Longleftrightarrow\quad x\in\Lambda_R .              \tag{9}
\]
For \(x\ne0\) in this lattice, (3) gives \(U_x=M_b V\) with \(V\) a nonzero integer polynomial.
The root formula gives \(m(V)\ge0\), hence \(m(U_x)\ge\log M_b\).
The constant polynomial \(L\) gives a vector in \(L\mathbb Z^h\) with measure \(\log L\).
Thus the least measure of a nonzero multiplier satisfying (9) is of order \(d/r\) under (4).
The minimum exists because expansion of the root product bounds every coefficient of a polynomial of degree less than \(h\) and measure at most \(\log L\) by \(2^{h-1}L\) in modulus.

<a id="cauchy"></a>
## A product of cyclotomic polynomials and a Cauchy matrix

For this comparison only take \(P=1+z+\cdots+z^d\), \(B=1\), \(d\to\infty\).
All roots of \(P\) are roots of unity and \(m(P)=0\).
Here \(r=1\), \(a=-1\), \(t=d\).
The [finite argument](#minor) applies, and the [index calculation](#index) gives (4) directly from these parameters whenever \(\log b=o(d)\).

Since \(P=(1-z^{d+1})/(1-z)\), the formal logarithm gives
\[
      c_n=-1/n+\mathbf 1_{\{n=d+1\}}
                      \qquad(d+1\le n\le d+3h-1).
\]
Indeed the only multiple of \(d+1\) in the interval is \(d+1\).
Take the integral correction with \(R_{00}=1\) and every other entry zero.
The resulting matrix is exactly
\[
                         A_{ij}=-\frac1{d+1+i+j}.
\]
For \(0\le k<h\) the matrix
\[
          V^{(k)}_{ij}=-\sum_{\ell=0}^{k-1}
                           \frac{(-j)^\ell}{(d+1+i)^{\ell+1}}
\]
has rank at most \(k\) by separation of the two indices, with the empty sum zero and the zeroth power one.
The finite geometric series gives
\[
 \left|A_{ij}-V^{(k)}_{ij}\right|
       =\frac{(j/(d+1+i))^k}{d+1+i+j}\le \frac{3^{-k}}{d+1}.
\]
The Euclidean operator norm is at most the square root of the sum of the squared entries by Cauchy–Schwarz.
With singular values in decreasing order this gives
\[
       \sigma_{k+1}(A)\le \|A-V^{(k)}\|_{\rm op}
                  \le\frac{\sqrt2\,h}{d+1}\,3^{-k}.                    \tag{10}
\]
For the first inequality the span of the first \(k+1\) right singular vectors of \(A\) meets the kernel of \(V^{(k)}\) in a nonzero vector.
On a unit vector in this intersection the difference has norm at least \(\sigma_{k+1}(A)\).

<a id="limits"></a>
## What an argument on shrinking records would still require

The logarithm of the index in (4), divided by \(h\), recovers \(d/r\) up to constant factors.
The example has measure zero and fails the record hypotheses.
It shows that exponential decay of real singular values is compatible with the full simultaneous denominator obstruction.
The rank assertion uses \(c_n\), the difference of two power sums divided by the observation index \(n\).
Multiplying by that index can remove the prime denominator in (7).

For \(R=0\) and \(b=1\), (9) makes an error strictly below \(1/D\) equivalent to exact integrality on the indicated interval.
Producing such a nonzero \(U_x\) with \(m(U_x)=o(d/r)\) on a subsequence of any hypothetical shrinking record sequence would contradict (4).
There is no construction of this multiplier here, and (10) alone supplies no such implication.

## Assessment history

### Decision simultaneous-divided-traces

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:41 |
| status | proved |
| reason | I adopt (1)–(10) after R3008. I checked the prime interval placing the first discrepancy on a full antidiagonal, the exponent at each retained prime, the role of the common denominator and the reversal in the multiplier. The Cauchy estimate is for its specified correction. It proves that small real singular values can coexist with large integral index. The test still needs a multiplier on actual records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v9](#statement) | A simultaneous lower bound on the denominator of every rank-reducing rational correction to a Hankel matrix of divided power sums, with an index estimate and a cyclotomic boundary test. |
| argument | [Initial discrepancy](#first) | Size and position relative to the degree. |
| argument | [Prime interval](#minor) | Antitriangular minors after scaling. |
| argument | [Integral kernel](#index) | Local equality and the index over the integers. |
| argument | [Rounding](#multipliers) | Exact equivalence to a simultaneous integrality condition. |
| argument | [Boundary family](#cauchy) | Small real singular values and full arithmetic rank. |
| argument | [Scope](#limits) | Unproved supply of small multipliers. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Root formula with leading coefficient. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powering. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#comparison) | First nonzero logarithmic derivative coefficient. |
| dependency | [C993 v2](Yin_C_G0993_v2.md#statement) | Contact length at small measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [C1007 v1](Yin_C_G1007_v1.md#derivative) | Bound on logarithmic derivatives. |
| dependency | [C1006 v3](Yin_C_G1006_v3.md#primes) | Formal Euler expansion. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime counting at modulus one. |
| dependency | [Vau77](../audits/literature/Vau77/Yin_U001.md#prime-exponential-sum) | von Mangoldt convention. |
| review | [R3008](../audits/reviews/Yin_R_G3008_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simultaneous-divided-traces)
