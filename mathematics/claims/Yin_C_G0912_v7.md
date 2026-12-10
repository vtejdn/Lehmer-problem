---
author: Yin
---

# A finite search for the nearest signed cyclotomic correction in quadratic mean

<a id="finite"></a>
## A finite set of corrections for every input of a fixed degree

Use probability Haar measure and let \(f=\log|P(e^{it})|-m(P)\) for a nonzero real polynomial \(P\) of degree \(d\ge1\).
For \(n\ge1\) put \(L_n(t)=\log|1-e^{int}|\).
By the binomial and cyclotomic factorizations, the centered logarithms of signed cyclotomic corrections are exactly the finite sums \(g=\sum b_n L_n\) with \(b_n\in\mathbb Z\).
Every degree \(d\) admits a computable finite list of such sums containing all minimizers of \(\|f+g\|_2\) and attaining its infimum.
This list can be chosen independently of the coefficients or the Mahler measure of \(P\).
The minimum is a computable real number for computable polynomial coefficients with specified degree and nonzero leading term.
The list does not assert that the minimizing norm is bounded as the degree increases.

Here are bounds giving the finite list.
Reflection of the roots into the disk gives \(|-2\widehat f(k)|\le d/k\) at \(k>0\) and hence \(\|f\|_2\le d\pi/\sqrt{12}\), including unit-circle roots by their logarithmic Fourier series.
Only corrections with \(\|f+g\|_2\le\|f\|_2\) need be considered, and these have \(\|g\|_2\le2\|f\|_2\).
Put \(a_n=-2\widehat g(n)\), so \(\|a\|_{\ell^2}=\sqrt2\|g\|_2\le B:=4d\).
The identity and its Möbius inverse are
\[
       a_n=\sum_{h\mid n} b_{n/h}/h,\qquad
       b_n=\sum_{h\mid n}\mu_{\rm M}(h)a_{n/h}/h .
\]
Let \(H=\lceil4 B^2\rceil\).
For each \(n\) the part of the latter sum with \(h>H\) has modulus at most \(B/\sqrt H\le1/2\) by Cauchy–Schwarz and \(\sum_{h>H}h^{-2}\le1/H\).
Where \(b_n\ne0\), its absolute value is consequently at most twice the absolute value of the sum with \(h\le H\).
The \(\ell^2\) norm of this short divisor sum is at most \(B(1+\log H)\), since each dilation \(n\mapsto a_{n/h}1_{h\mid n}\) preserves the norm.
In particular, with the integer \(M=\lceil4B^2(1+\log H)^2\rceil\),
\[
          \#\{n:b_n\ne0\}\le\sum_n |b_n|\le\sum_n b_n^2\le M.          \tag{1}
\]

At a cut between successive occupied exponents write \(g=g_0+g_1\), with \(N\) the first exponent of \(g_1\).
At \(N\), the coefficient \(-2\widehat g_1(N)=b_N\) is a nonzero integer, giving \(\|g_1\|_2^2\ge1/2\).
If \(D=d+\sum_{j<N}j|b_j|\), then \(|-2\widehat{(f+g_0)}(k)|\le D/k\).
Since \(-2\widehat L_n(k)=n/k\) at its positive multiples and is zero elsewhere,
\[
    |\langle f+g_0,L_n\rangle|\le\zeta(2)D/(2n),\qquad
    2|\langle f+g_0,g_1\rangle|\le\zeta(2)DM/N .
\]
Whenever \(N>4DM\), the squared objective is strictly smaller after dropping \(g_1\), using \(\zeta(2)<2\).
Truncate at the first such gap if one exists.
The retained prefix obeys (1) and each of its successive occupied indices satisfies \(N\le4M(d+\sum_{j<N}j|b_j|)\).
There are finitely many recursively enumerable prefixes with these properties, including the empty one.
Every correction competitive with zero belongs to this list or is strictly dominated by an element of it.
This proves both attainment and finiteness of the candidates for every optimum.
Given computable input, the reflected Fourier coefficients and the explicit quadratic bound \(D^2/(2K)\) for the tail beyond \(K\) give approximations of the finite minimum to any prescribed accuracy.
This last assertion concerns its value and does not require a procedure deciding ties between arbitrary computable real numbers.

<a id="lehmer"></a>
## Unique optimum for Lehmer's degree-ten example

Let \(P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\).
Among all signed integral cyclotomic corrections the unique minimizing boundary logarithm is obtained by division by \(1+X\).
In the normalization above its squared minimum satisfies
\[
          1.409<\left\|\log|P(e^{it})/(1+e^{it})|-m(P)\right\|_2^2<1.412 .
\]
Every other correction has squared norm greater than \(71/50=1.42\).
The uniqueness concerns the signed log, so redundant numerator and denominator factors give the same correction.

The [exact certificate and its executable search](../computations/programs/Yin_J_G0198/readme.md#certificate) use \(P(X)=X^5 Q(X+1/X)\), with \(Q(y)=y^5+y^4-5y^3-5y^2+4y+3\).
Sign-changing disjoint intervals isolate four real roots of \(Q\) in \((-2,2)\) and a fifth above two, accounting for all five.
Let \(r\) be the real root of \(P\) in \((3/4,7/8)\).
For each of the four interior trace values \(y=2\cos\theta\), the real trace sequence is \(u_k(y)=2\cos(k\theta)\).
Thus
\[
                  -2k\widehat f(k)=2r^k+\sum_y u_k(y).
\]
The verifier encloses these values by bisection and by \(u_{2j}=u_j^2-2,\ u_{2j+1}=u_j u_{j+1}-y\), with outward rounding.
For the candidate \(b_1=1,b_2=-1\), all other \(b_j=0\), the positive-frequency tail of the squared norm beyond \(65536\), including its equal negative-frequency contribution, is bounded by \(13^2/(2\cdot65536)\).
This gives the displayed enclosure.
The binomial identity \(L_1-L_2=-\log|1+e^{it}|\) identifies the candidate.

For completeness, at any partially chosen coefficient vector and index \(n\), the two signs of that frequency contribute one half of the squared modulus of
\[
       -2\widehat f(n)+\sum_{j\mid n,\ j<n} j b_j/n+b_n .
\]
The sum of the lower bounds already charged is monotone since later coefficients cannot affect earlier frequencies.
Every integer \(b_n\) still compatible with \(71/50\) is either zero or is passed to a recursive branch.
After trying the next position, if the first further nonzero index were \(k\ge n+1\), its contribution would be at least \(\tfrac12(1-D/(n+1))_+^2\) in addition to the already charged prefix.
When this excludes further corrections the zero extension is checked separately.
The [reproducible run](../computations/programs/Yin_J_G0198/readme.md#run) visited 3279 prefixes, the last branching position inspected was 54 and exactly the indicated candidate survived.
The search permits all conductors and all integer multiplicities.
This example certifies a minimum at one fixed positive measure.
For hypothetical shrinking degree-preserving reciprocal units the [signed correction bound](Yin_C_G0909_v4.md#tail) forces the achievable norm to diverge.

## Assessment history

### Decision finite-nearest-correction

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:07 |
| status | proved |
| reason | A finite search suffices in every fixed degree, and rigorous interval pruning identifies the unique optimum for the degree-ten example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite list of candidates in fixed degree](#finite) | Finite list of candidates in fixed degree. |
| argument | [Unique optimum on the degree-ten polynomial](#lehmer) | Unique optimum on the degree-ten polynomial. |
| dependency | [Exact Fourier coefficient and search certificate](../computations/programs/Yin_J_G0198/readme.md#certificate) | Exact Fourier coefficient and search certificate. |
| dependency | [Comparison with vanishing-measure seeds](Yin_C_G0909_v4.md#tail) | Comparison with vanishing-measure seeds. |
| review | [Independent review](../audits/reviews/Yin_R_G1179_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-finite-nearest-correction)
