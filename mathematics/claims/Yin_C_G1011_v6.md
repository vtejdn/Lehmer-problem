---
author: Yin
---

# Integral normalized derivatives of growing sublinear order

<a id="origin"></a>
## Differentiation as finite free multiplication

On 31 December 2026 UTC I investigated the [multiplicative construction](../strategies/Yin_S_G0075.md#mechanism) as responsible agent for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
One input may consist of \(n-k\) ones and \(k\) zeros.
The output then contains a normalized derivative of the other input.
For a growing \(k\), comparison at a coefficient near index \(k\) leaves a greatest common divisor of two binomial coefficients.
I estimate the logarithmic loss from this divisor by using the distribution of reciprocal phases over primes.
A separate argument uses the first four coefficients when few roots remain after centering.

<a id="statement"></a>
## An exclusion for every growing order below a linear scale

Let \(n\to\infty\), \(k\to\infty\), \(k=o(n)\) through integers.
Let \(Q\) be a monic integer polynomial of degree \(n\) with real roots contained in an interval of bounded length.
The interval may vary along the sequence.
If
\[
             F=\frac{(n-k)!}{n!} Q^{(k)}\in\mathbb Z[X],           \tag{1}
\]
then eventually \(Q=(X-a)^n\) for an integer \(a\), possibly depending on \(n\).
In particular, for each fixed bound on the interval length, every sequence of nonscalar inputs with (1) and \(2\le k=o(n)\) is impossible.
The order one is excluded from this last conclusion.

Indeed for \(Q=\sum_{j=0}^n b_j X^{n-j}\) write \((x)_j=x(x-1)\cdots(x-j+1)\), \((x)_0=1\).
The coefficient of \(X^{n-k-j}\) in \(F\) equals
\[
    b_j R_j,\qquad
    R_j=\frac{(n-k)_j}{(n)_j}
          =\frac{\binom{n-k}j}{\binom nj}\qquad(0\le j\le n-k).     \tag{2}
\]
Thus \(X^k F\) is the [finite symmetric multiplicative convolution in MSS15, Definition 1.4](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) of \(Q\) with \(X^k(X-1)^{n-k}\).
The proof uses the coefficient identity and requires no sign condition on the real roots.

Here are two quantitative estimates used below.
Take \(k\to\infty,\ k=o(n),\ n=O(k^C)\) for a fixed \(C\).
For \(1\le j\le n-k\) set
\[
             G_j=\gcd\left(\binom nj,\binom{n-k}j\right).
\]
For \(j=k,k+1\),
\[
 \lim_{k\to\infty}\frac{\log G_j}{k}
   =\int_0^2(2\{1/x\}-1)_+\,dx
   \ \le\ 2\log 2-\tfrac34\ <\log 2 .                             \tag{3}
\]
Here \(\{u\}=u-\lfloor u\rfloor\) and \(v_+=\max(v,0)\).
For \(m\to\infty,\ m=o(k)\) under the additional restriction \(n=O(m^{C'})\) for a fixed \(C'\),
\[
          \frac1m\log\left(\binom nm/G_m\right)\longrightarrow
                                  +\infty .                       \tag{4}
\]
All logarithms are natural.
These estimates concern ordinary positive integers, with no hypothesis of (1).

<a id="sums"></a>
## Short sums of a reciprocal phase

We prove the distribution estimates needed in (3) and (4).
Write \(\mathrm e(t)=\exp(2\pi i t)\).
Fix \(a_0\ge1\) integral and \(K>1\).
For a real phase \(f(x)=W x^{-a_0}\) on \(Y\le x\le 2Y\), write \(T=|W|/Y^{a_0}\).
For some \(c=c(K,a_0)>0\), uniformly on all subintervals \(I\) and \(1\le T\le Y^K\), we have
\[
 \frac1Y\left|\sum_{j\in I\cap\mathbb Z}\mathrm e(f(j))\right|
                   \ll_{K,a_0} T^{-1}+Y^{-c}.                      \tag{5}
\]
It suffices to treat large \(Y\).

For a phase with monotone derivative of constant sign and modulus between \(\delta\) and \(1/2\), the sum is \(O(1/\delta)\).
This is the [Kuzmin–Landau bound in Ari20, Lemma 1, p. 1](../audits/literature/Ari20/readme.md#increments) after sign change or reversal if needed.
We include the estimate directly.
In fact the first differences \(u_j=f(j+1)-f(j)\) on the interval are monotone with the same bounds.
Write each term except the last as
\((\mathrm e(f(j+1))-\mathrm e(f(j)))/(\mathrm e(u_j)-1)\).
The reciprocal denominators have size and total variation \(O(1/\delta)\) since their derivative as a function of \(u\) is \(O(1/u^2)\).
Summation by parts proves the estimate.
This gives \(O(Y/T)\) for the phase in (5) if \(T\le Y^{3/4}\).

Otherwise choose
\[
     v=\log T/\log Y-1/2,\qquad j_0=\lceil 2v\rceil,\qquad
                     H=\lfloor Y^{1-v/j_0}\rfloor .
\]
Then \(1/4\le v/j_0\le1/2\), and \(j_0\) is bounded in terms of \(K\).
Apply \(j_0\) steps of differencing with integer shifts \(1\le h_i\le H\).
We give the quantitative argument because the number of shifts grows.
Compare the fixed shift form in [Tao10, Section 1, Corollary 5](../audits/literature/Tao10/Yin_U001.md#tao10-u001).
For any sequence \(c_j\) of modulus at most one supported on an interval of length at most \(Y\), extension by zero gives
\[
 \left|\frac1Y\sum c_j\right|^2
  \ll H^{-1}+\frac1H\sum_{h=1}^H
                \left|\frac1Y\sum_j c_{j+h}\bar c_j\right| .
\]
Indeed average the sum over translations by \(1,\ldots,H\), apply Cauchy–Schwarz in the outer index over at most \(Y+H+1\) integers and expand the square.
Each correlation is supported on another interval.
Iteration, using Cauchy–Schwarz in previously chosen shifts, bounds the \(2^{j_0}\)-th power of the left side of (5) by a constant times \(1/H\) plus the average of the final absolute normalized sums.

The fraction of shift tuples with some \(h_i<H Y^{-1/(4j_0)}\) is \(O_{K}(Y^{-1/(4j_0)})\).
Use the trivial bound there.
For the other tuples the derivative of the final phase is a repeated integral of \(f^{(j_0+1)}\) over boxes of side lengths \(h_i\).
It has constant sign, is monotone and has modulus comparable to
\[
                  \frac TY\prod_i(h_i/Y),
\]
since all arguments remain in \([Y,2Y]\).
This is between a positive constant times \(Y^{-3/4}\) and a constant times \(Y^{-1/2}\).
The first difference estimate gives normalized sums \(O_{K,a_0}(Y^{-1/4})\).
Taking the indicated root proves (5).

<a id="primes"></a>
## Passing to primes with logarithmic weights

Fix \(0<A<B<\infty\), let \(X\to\infty\), and allow \(W\) to vary with
\(T=|W|/X^{a_0}\to\infty,\ T\le X^K\).
Then
\[
           \sum_{AX<p\le BX}(\log p)\mathrm e(W/p^{a_0})=o(X)       \tag{6}
\]
over primes \(p\).
We can restrict to \(B\le 2A\) by a finite subdivision.
Write \(l=\log X\).

For \(T\le l^{500}\), use the [prime sum estimate from JY22, Theorem 1.1](../audits/literature/JY22/readme.md#error) with exponent \(510\) in its interval consequence.
Partial summation gives the integral over the interval with error \(O(X(1+T)l^{-510})\).
The variation of the exponential is \(O(T)\), and the integral is \(O(X/T)\) by integration by parts since the phase derivative is monotone and comparable in modulus to \(T/X\).
This gives (6) in this range.

For \(T>l^{500}\) use the von Mangoldt function \(\Lambda\) in place of the prime weights.
Terms at powers of exponent at least two cost \(O(\sqrt X\,l^2)\).
Use the [Vaughan identity in Hel12, Section 2.5, (2.20)–(2.21)](../audits/literature/Hel12/readme.md#identity) with both cutoffs \(Z=X^{1/10}\).
For the Möbius function \(\mu_0\), the constant function \(\mathbf 1\) and Dirichlet convolution \(*\), it reads
\[
 \Lambda=(\mu_0)_{\le Z}*\log
       -(\mu_0)_{\le Z}*\Lambda_{\le Z}*\mathbf 1
       +((\mu_0)_{>Z}*\mathbf 1)*\Lambda_{>Z}+\Lambda_{\le Z}.
\]
It follows from \(\mathbf 1*\Lambda=\log\) and \(\mu_0*\mathbf 1\) being the convolution identity.
The last term vanishes in the interval.

In the first two terms sum first over the last factor.
The product \(m\) of the other arguments is at most \(Z^2\).
The corresponding outer coefficient has modulus at most \(1+\log m\), since \(\sum_{d\mid m}\Lambda(d)=\log m\).
For \(AX/m<j\le BX/m\) the reciprocal phase \(W/(m j)^{a_0}\) has scale comparable to \(T\) on a dyadic interval of length comparable to \(X/m\).
Estimate (5) with an enlarged fixed \(K\) gives \(O((X/m)l^{-200})\) for the unweighted sum on any subinterval.
The additional factor \(\log j\) costs \(O(l)\) by partial summation.
Summing over \(m\le Z^2\) gives \(o(X)\).

For the remaining term partition both variables into intervals \(M<m\le2M,\ N<j\le2N\) with \(M,N\gg X^{1/10},\ MN\asymp X\).
Use endpoints starting at \(Z\), keeping the restriction \(AX<mj\le BX\).
There are \(O(l^2)\) boxes.
Write \(a_m=((\mu_0)_{>Z}*\mathbf 1)(m)\), so \(|a_m|\le\tau(m)\), the divisor count.
We have
\[
       \sum_{M<m\le2M}|a_m|^2\ll M l^3 .
\]
Indeed counting pairs of divisors \(gu,gv\) with \(\gcd(u,v)=1\) gives at most \(2M/(guv)\) possible multiples of their least common multiple.
Summing over the three variables proves the estimate.

Apply Cauchy–Schwarz in \(m\) and expand the square in \(j\).
The square of the sum in the box is bounded by
\[
     O(Ml^5)\sum_{j,j'}\left|\sum_m
                   \mathrm e\!\left(\frac{W(j^{-a_0}-(j')^{-a_0})}
                                                  {m^{a_0}}\right)\right|.
\]
For each pair the inner range is the intersection of at most three intervals, hence itself an interval or empty.
For \(|j-j'|\le N l^{-150}\) the total sum of absolute values inside this bound is \(O(M(N^2 l^{-150}+N))\).
For every other pair the scale is comparable to \(T|j-j'|/N\), by the mean value theorem.
It lies between a constant times \(l^{350}\) and a fixed power of \(M\).
Thus the inner sums are \(O(M l^{-150})\) by (5).
After the square root and summation over the boxes this is \(o(X)\), proving (6).

<a id="distribution"></a>
## The resulting distributions and the higher powers

For a fixed finite set of real functions \(W_i=W_i(X)\) of polynomial growth, suppose
\[
         |\sum_i h_i W_i|/X\to\infty
            \quad\text{for every fixed }0\ne h\in\mathbb Z^s,
\]
where \(s\) is the number of functions.
Give each prime \(AX<p\le BX\) weight \((\log p)/X\).
The pairs of data
\[
                   \left(p/X,(\{W_i/p\})_{i=1}^s\right)            \tag{7}
\]
converge in distribution with these weights to ordinary product length on \([A,B]\times[0,1]^s\).
The length in the first variable is not normalized.
Indeed (6) gives each nonconstant character on every fixed subinterval, and the total mass there converges to its length by the prime estimate.
For completeness, continuous periodic functions in the phase variables are uniformly approximated by convolution with the product of the kernels
\(H^{-1}|\sum_{j=0}^{H-1}\mathrm e(jx)|^2\).
These are nonnegative trigonometric polynomials of integral one and mass tending to zero off any neighborhood of zero by the geometric sum.
Uniform continuity gives the approximation.
Bounding interval indicators by continuous periodic functions outside arbitrarily short neighborhoods of their boundaries proves convergence on boxes.
Finite unions of boxes from inside and outside give the result for the sets used below, whose boundaries have volume zero.
The same reasoning permits boundaries moving by \(o(1)\) away from finitely many fixed cuts.
This is the weighted argument for the [character criterion of Tao10, Proposition 1](../audits/literature/Tao10/Yin_U001.md#tao10-u001).

We also need the following consequence for \(N/X\to\infty\) with \(N\) of polynomial size in \(X\).
The primes of this interval for which a multiple of \(p^a\) lies in \([N-cX,N]\) for some integer \(a\ge2\) have total log weight \(o(X)\) for any fixed \(c>0\).
Only boundedly many \(a\) are relevant.
For a fixed \(a\), pass along arbitrary subsequences so \(N/X^a\) tends to a limit in \([0,\infty]\).
If the limit is zero no multiple occurs eventually.
If it is finite positive, the scaled positions \(p/X\) lie in shrinking neighborhoods of finitely many solutions of \(\lim(N/X^a)/x^a\in\mathbb Z\).
The prime estimate on fixed neighborhoods then suffices.
If the limit is infinite, apply (6) at \(W=hN\), \(a_0=a\), for each fixed nonzero integer \(h\).
The fractional parts of \(N/p^a\) are uniformly distributed with the stated weights.
The requisite distance to an integer is \(O(X^{1-a})\), proving the claim by fixed neighborhoods again.
This extends the [higher power calculation in C1003 v4](Yin_C_G1003_v4.md#powers) to arbitrary fixed polynomial ranges.

<a id="common"></a>
## Two adjacent blocks of the same length

To prove (3) fix \(0<\epsilon<1\).
Each prime contributes at most \(\log n\) to \(\log G_j\) since counting multiples in a factorial gives
\[
 v_p\binom Nj
    =\sum_{a\ge1}\mathbf 1_{\,N\bmod p^a<j\bmod p^a}.                \tag{8}
\]
Primes below \(\epsilon k\) contribute \(O_C(\epsilon k)\) in total in the limit, by \(\pi(y)\ll y/\log y\) as proved in [C1003 v4](Yin_C_G1003_v4.md#large).
If \(p>2k+1\) contributes, the intervals of factors in \((n)_j\) and \((n-k)_j\) must share a multiple of \(p\).
They have none in common when \(j=k\), and their only common integer when \(j=k+1\) is \(n-k\).
For \(j=k+1\) both valuations are then the valuation of \(n-k\).
Thus the total from such primes is at most \(\log n=o(k)\).

For \(\epsilon k\le p\le2k+1\) discard primes with a higher power dividing any of the factors in the two intervals.
This costs \(o_\epsilon(k)\) by the preceding estimate, since \(\log n/\log p=O_C(1)\).
For large \(k\) we have \(p^2>j\), so no individual factor of \(j!\) is divisible by \(p^2\).
All multiples of \(p\) in that factorial are counted at the first level of (8).
The remaining contribution is \(\log p\) exactly when
\[
          \{n/p\}<\{j/p\},\qquad \{(n-k)/p\}<\{j/p\}.
\]
Use (7) with \(X=k,\ W_1=n\), writing \(x=p/k,\ t=\{n/p\}\) and \(c_x=\{1/x\}\).
The fractional parts of \(j/p\) differ from \(c_x\) by \(o_\epsilon(1)\) outside shrinking neighborhoods of the finitely many discontinuities.
Thus for each limiting \(x\) away from the cuts the relevant length is that of
\[
               0\le t<c_x,\qquad \{t-c_x\}<c_x .
\]
This length equals \((2c_x-1)_+\).
All cuts and boundaries just described have two-dimensional measure zero.
The upper endpoint \(2k+1\) in place of \(2k\) is immaterial.
This proves the integral formula by sending \(\epsilon\downarrow0\).
On substituting \(v=1/x\), the portion from \(1/2\le v\le1\) is \(2\log 2-1\).
The rest is
\[
       \sum_{a\ge1}\int_{1/2}^1\frac{2w-1}{(a+w)^2}\,dw
         \le\frac14\sum_{a\ge1}(a+1/2)^{-2}\le\frac14 .
\]
The last comparison follows by integrating the convex function \(x^{-2}\) on each interval \([a,a+1]\).
Finally \(\log2<3/4\) since \(\exp(3/4)>2\) by the first three Taylor terms.
This proves (3).

<a id="separated"></a>
## Shorter blocks separated by the derivative order

Suppose \(m=o(k)\) as in (4), and put \(X=m\).
The two numbers \(n,n-k\) satisfy the hypothesis for (7).
Indeed a fixed integral combination is either asymptotic in absolute value to a positive multiple of \(n\), or has absolute value a positive multiple of \(k\).
For any fixed \(B>1\), keep the primes \(m<p\le Bm\) with
\[
        \{n/p\}<m/p,\qquad \{(n-k)/p\}\ge m/p .
\]
Discard the primes with higher powers dividing a factor of \((n-k)_m\), at cost \(o(m)\) in the log weight.
Each remaining prime divides \(\binom nm/G_m\), by (8).
Consequently (7) gives
\[
  \liminf\frac1m\log\left(\binom nm/G_m\right)
      \ge \int_1^B \frac1x(1-1/x)\,dx
      =\log B-1+1/B .
\]
Taking \(B\) arbitrarily large proves (4).

<a id="variance"></a>
## Two initial coefficient tests

We now assume (1) on a sequence of nonscalar \(Q\) with \(2\le k=o(n)\).
All integer translations of the argument preserve (1).
Translate to keep the root mean \(\xi\) in \([-1/2,1/2]\), so all roots \(x_i\) have absolute values at most a fixed \(C_0\ge1\).
Keep the notation \(Q,b_j,F\) after translation.

The first two coefficients give \(k\xi\in\mathbb Z\) and
\[
      n(n-1)A,\quad(n-k)(n-k-1)A\in\mathbb Z,\qquad
      A=\frac{\sum_{i\ne j}x_i x_j}{n(n-1)}
                      =\xi^2-\frac{V}{n-1}
\]
where \(V=n^{-1}\sum_i(x_i-\xi)^2\).
Thus \(k(k+1-2n)A\) is integral by subtraction.
Multiplying by \(k-1+2n\) and using
\((k+1-2n)(k-1+2n)=k^2-1-4n(n-1)\) gives \(k(k^2-1)A\in\mathbb Z\).
Hence
\[
                  k^2(k^2-1)V/(n-1)\in\mathbb Z_{>0}.               \tag{9}
\]
The [parallel fixed-order argument in C1011 v5](Yin_C_G1011_v5.md#variance) also obtains (9).
The calculation above is independent of that comparison.
In particular \(n=O_{C_0}(k^4)\) and \(k\to\infty\).

Let \(m\) now count the nonzero \(x_i\).
We claim \(m\to\infty\) and \(n=O_{C_0}(m^{16})\).
If \(1\le m=O(1)\) then \(0<|b_m|\le C_0^m\) and \(R_m<1,\ R_m\to1\), which makes \(b_m(1-R_m)\) a nonzero integer tending to zero.
Hence \(m\to\infty\).

The real-rootedness argument of [C1003 v4](Yin_C_G1003_v4.md#mean) shows that there are no two consecutive zero coefficients among \(b_0,\ldots,b_m\).
Indeed if \(b_i=b_{i+1}=0\) for \(i<m\), then zero is a multiple root of \(Q^{(n-i-1)}\).
At each derivative a multiple root must have been one order higher before differentiation.
Rolle's theorem supplies a root in every open interval between distinct roots, exhausting the degree together with the inherited roots.
Iteration forces multiplicity at least \(n-i+1\) at zero in \(Q\), impossible since \(m>i\).

Choose \(1\le i\le2\), \(3\le j\le4\) with \(b_i b_j\ne0\).
Each \(R_a\) with \(a=i,j\) has reduced denominator at most \(|b_a|\le (C_0m)^a\).
The factors \(1-k/(n-t)\) for \(0\le t<j\) strictly decrease with \(t\), and for these fixed indices differ from \(1-k/n\) by \(O(1/n)\).
Thus
\[
              (C_0m)^{-2ij}
                 \le R_i^j-R_j^i\ll 1/n.                           \tag{10}
\]
The lower bound uses the nonzero numerator and the product of the two denominators after taking powers.
Since \(2ij\le16\), the claim follows.

<a id="finish"></a>
## Comparing the same coefficient

For every nonzero \(b_j\) with \(1\le j\le n-k\), (1) and (2) give
\[
                        |b_j|\ge\binom nj/G_j.                     \tag{11}
\]
First suppose \(m\ge k\) along a subsequence.
If \(m=k\) use \(j=k\).
Otherwise take a nonzero coefficient at \(j=k\) or \(j=k+1\) by the consecutive zero test.
By (3), (9) and (11),
\[
   \log |b_j|\ge \log\binom nj-(2\log 2-3/4+o(1))k .
\]
On the circle \(|z|=2j/n\), the logarithm of the modulus of \(\prod_i(1-x_i z)\) is at most
\[
          n|\xi|\,|z|+O_{C_0}(n|z|^2)\le j+o(j)
\]
by expansion of each logarithm.
Integrating against the \(j\)-th frequency gives
\[
          \log |b_j|\le j\log(n/(2j))+j+o(j)
                  =\log\binom nj-j\log 2+o(j) .
\]
Here \(\log(j!)=j\log j-j+O(\log(2j))\) by integral comparison and \(\log(n)_j=j\log n+O(j^2/n)\).
This contradicts (3).

We can therefore take \(m<k\).
If \(m\ge c k\) on a subsequence for some fixed \(c>0\), no prime \(p>2k\) divides \(G_m\), since the disjoint intervals of factors in \((n)_m\) and \((n-k)_m\) together lie in an interval of length below \(2k\).
Equation (8) and (9) give \(\log G_m=O(k)=O_c(m)\) by the prime count bound.
But \(\binom nm\ge(n/m)^m\), and \(m=o(n)\).
Thus (11) contradicts \(|b_m|\le C_0^m\).
In the remaining case \(m=o(k)\), (9) and (10) supply both polynomial ranges required for (4).
Now (4) and (11) give the same contradiction.
This proves the exclusion.

<a id="limits"></a>
## Boundary of the application

For a scalar input \(Q=(X-a)^n\), integrality forces \(a\in\mathbb Z\) by the rational root test, since the first coefficient already gives \(a\in\mathbb Q\).
Then \(F=(X-a)^{n-k}\) is integral for every \(k\).
The result constrains the entire normalized derivative.
Clearing a denominator and then taking an individual factor does not give (11).
The argument uses the order restriction in (9) and in both prime estimates.

## Assessment history

### Decision sublinear-derivatives

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:13 |
| status | proved |
| reason | I adopt (1) through (11) at the displayed quantifiers after R3054 and R3055. Each reviewer checked the original text and the four clarifications, including the individual factors of the factorial in (8) and the positive range of (11). I checked the two ranges for reciprocal phases, the carry integral and the independent polynomial size bound in the sparse case. The two-coefficient argument is complete here and the earlier fixed-order investigation is a comparison. The conclusion requires the entire normalized derivative to be integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1011 v6](#statement) | For every sublinear order of at least two, a sequence of real-rooted monic integer polynomials of bounded root range with integral normalized derivatives must eventually be scalar. Two estimates control the relevant binomial denominators. |
| argument | [Reciprocal phases](#sums) | A uniform differencing estimate. |
| argument | [Prime sums](#primes) | Small and large phase ranges. |
| argument | [Distribution](#distribution) | Several phases and the exceptional prime powers. |
| argument | [Common primes](#common) | The limiting integral for overlapping divisibilities. |
| argument | [Separated intervals](#separated) | Growing denominator in the sparse case. |
| argument | [Coefficient tests](#variance) | Two independent polynomial relations among the scales. |
| argument | [Same coefficient](#finish) | Comparison of the integral and real bounds for each possible count. |
| argument | [Scope](#limits) | Scalar values and the order restriction. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Multiplicative coefficient identity. |
| dependency | [JY22](../audits/literature/JY22/readme.md#error) | Strong prime theorem for the slowly growing phase. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#large) | Elementary prime count bound. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#mean) | Consecutive coefficient test for real roots. |
| support | [Ari20](../audits/literature/Ari20/readme.md#increments) | Attribution of the first difference bound proved here. |
| support | [Tao10](../audits/literature/Tao10/Yin_U001.md#tao10-u001) | Character and fixed shift comparisons. |
| support | [Hel12](../audits/literature/Hel12/readme.md#identity) | Vaughan identity, also proved here. |
| support | [C1003 v4](Yin_C_G1003_v4.md#powers) | Prior higher power calculation. |
| support | [C1011 v5](Yin_C_G1011_v5.md#variance) | Parallel derivation of the initial variance identity. |
| support | [R3054](../audits/reviews/Yin_R_G3054_v1.md#verified-clarifications) | Confirmation of the revised wording and attributions. |
| support | [R3055](../audits/reviews/Yin_R_G3055_v1.md#verified-clarifications) | Second confirmation of the revised file. |
| review | [R3054](../audits/reviews/Yin_R_G3054_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3055](../audits/reviews/Yin_R_G3055_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sublinear-derivatives)
