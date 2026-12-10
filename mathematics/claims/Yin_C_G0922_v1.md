---
author: Yin
---

# Arithmetic restrictions on the distribution and range of boundary moduli

<a id="values"></a>
## Independent values of an integral rational function

Let \(A,B\) be nonzero integral polynomials, put \(F=A/B\), \(a=m(A)\), \(b=m(B)\), and write \(m=a-b\), where \(m(\cdot)\) denotes logarithmic Mahler measure.
All circle integrals use Haar probability measure.
Set \(f(t)=\log|F(e^{it})|-m\), giving the centered boundary logarithm, and \(Y(t)=|F(e^{it})|^2\).
Assume that the rational Laurent function \(A(z)A(z^{-1})/[B(z)B(z^{-1})]\) is nonconstant.
For independent Haar arguments \(t_1,\ldots,t_k\), write \(Y_j=Y(t_j)\).
For every nonzero \(G\in\mathbb Z[X_1,\ldots,X_k]\) with separate degrees \(d_j=\deg_{X_j}G\),
\[
 \mathbb E\log|G(Y_1,\ldots,Y_k)|\ \ge\ -2b\sum_{j=1}^k d_j.                 \tag{1}
\]
All expectations in (1) are finite.
The analogous estimate for the independent inverse values \(1/Y_j\) has \(a\) in place of \(b\).
In particular, signed cyclotomic corrections to an integral numerator admit (1) with zero right side when the denominator consists of monic cyclotomic factors.

Indeed, write \(U(z)=A(z)A(z^{-1})\) and \(V(z)=B(z)B(z^{-1})\).
Multiply \(G(U(z_1)/V(z_1),\ldots,U(z_k)/V(z_k))\) by \(\prod_j V(z_j)^{d_j}\).
The result \(H\) is an integral Laurent polynomial.
It is nonzero because the image of a nonconstant rational function away from its poles is infinite, and the product of \(k\) infinite subsets of \(\mathbb C\) is Zariski dense by induction on the number of variables.
Every nonzero integral Laurent polynomial has finite logarithmic integral over the torus and that integral is nonnegative.
To see this, first clear negative powers by multiplying by a monomial of unit boundary modulus.
The positive logarithm is bounded by the logarithm of the sum of the absolute coefficients.
Treat the polynomial as a polynomial in its last variable with nonzero leading coefficient \(L\) in the other variables.
Off the zero set of \(L\), which has measure zero by induction, one-variable Jensen gives an integral at least \(\log|L|\).
The bounded positive part and the integrability of \(\log|L|\) bound the integral of the negative part by Tonelli.
Induction gives the asserted nonnegativity, starting with the logarithm of a nonzero integer.
Finally \(\int\log|V|=2b\), which proves (1).
Interchanging \(A,B\) gives the inverse-value assertion.
The same clearing argument was used for the [translated reciprocal circle models](Yin_C_G0901_v514.md#circle).

<a id="difference"></a>
## A bound on the probability of nearly equal values

Let \(f'\) be an independent copy of \(f\), and put \(\Psi(u)=-\log(1-e^{-2u})\) for \(u>0\), with \(\Psi(0)=+\infty\).
Then
\[
 \mathbb E\Psi(|f-f'|)\le 2(a+b)+\mathbb E|f-f'|
                     \le 2(a+b)+2\|f\|_1.                                  \tag{2}
\]
In fact, apply (1) to \(G(X_1,X_2)=X_1-X_2\), obtaining \(\mathbb E\log|Y_1-Y_2|\ge-4b\).
In particular \(Y_1=Y_2\) occurs with probability zero.
Away from equality, factoring the larger of \(Y_1,Y_2\) gives the exact identity
\[
 \log|Y_1-Y_2|=2m+f+f'+|f-f'|-\Psi(|f-f'|).
\]
Taking expectations proves (2).
For every \(u>0\) and every real interval \(I\) of length \(u\), independence and monotonicity now give
\[
 \mathbb P(f\in I)^2\ \le\ \mathbb P(|f-f'|\le u)
      \ \le\ \frac{2(a+b)+2\|f\|_1}{-\log(1-e^{-2u})}.                       \tag{3}
\]
Since the denominator tends to infinity with \(\log(1/u)\) as \(u\downarrow0\), a sequence with \(a+b\) and \(\|f\|_1\) uniformly bounded has uniformly vanishing mass in intervals of vanishing length.
The centered value distributions are tight by Markov's inequality, and all their weak limits are atomless.
Indeed the bound in (3) passes to any fixed open interval by the open-set inequality for weak convergence, after which its length can tend to zero.

<a id="scope"></a>
## Scope of the arithmetic hypotheses

For a positive-measure reciprocal irreducible integral unit polynomial \(P\), and a signed product \(D\) of monic cyclotomic polynomials, \(F=P^hD\) with \(h\ge1\) has the required nonconstant squared modulus.
An off-circle zero of \(P\) and its inverse both contribute zeros to the rational Laurent function, while the factors of \(D\) have zeros and poles only at roots of unity.
One can choose \(A,B\) in (1) with \(a=h\,m(P)\) and \(b=0\).
When \(h\,m(P)\) and the centered first moment stay bounded, (3) gives uniform anti-concentration, including along sequences with \(h\,m(P)\to0\).
The nonconstancy assumption matters for general integral rational functions: \(F(z)=(z-2)/(2z-1)\) is nonconstant and has \(Y=1\) on the circle.
The arithmetic cost in (1) also matters for rational monic inputs: clearing a scalar denominator \(q\) by taking \(A=qF\), \(B=q\) for a rational polynomial \(F\) gives \(b=\log|q|\).
Inequality (3) controls concentration of the distribution of the values on the real line.
The estimate alone supplies no lower bound for either signed part of the first moment above an unbounded level.

<a id="shared-angle"></a>
## Simultaneous observations at one argument

For each \(i\) take \(F_i=A_i/B_i\) with nonzero integral polynomials and put \(X_i(t)=\log|F_i(e^{it})|\), \(c_i=m(A_i)+m(B_i)\).
Let \(Y_i(z)=F_i(z)F_i(1/z)\), and assume the rational Laurent functions \(Y_i\) are pairwise distinct.
For every \(i\ne j\) at the same Haar argument, with \(D_{ij}=|X_i-X_j|\),
\[
 \mathbb E\Psi(D_{ij})\le c_i+c_j+\mathbb E D_{ij},\qquad
 \mathbb E D_{ij}\ge \operatorname{arsinh}\!\left(\tfrac12 e^{-c_i-c_j}\right).
 \tag{4}
\]
Indeed the difference \(Y_i-Y_j\) clears to a nonzero integer Laurent polynomial over \(B_i(z)B_i(1/z)B_j(z)B_j(1/z)\).
Hence its log integral is at least \(-2m(B_i)-2m(B_j)\).
Factoring out the larger value as in the independent case proves the first bound.
The function \(\Psi\) is decreasing and convex on \((0,\infty)\), and \(\Psi(v)-v=-\log(2\sinh v)\).
Jensen's inequality yields the second bound, with no upper moment hypothesis.

If \(c_i\le C\) and \(\mathbb E|X_i|\le M\) for \(1\le i\le N\), let \(Q_u(t)\) denote the largest fraction of the \(N\) values \(X_i(t)\) contained in any real interval of length \(u>0\).
The interval may depend on \(t\).
Counting ordered pairs in that interval, including the diagonal, gives
\[
 \mathbb E Q_u^2\ \le\ \frac1N+\frac{2C+2M}{\Psi(u)}.                 \tag{5}
\]
Indeed each off-diagonal indicator \(1_{\{D_{ij}\le u\}}\) has expectation at most \((2C+2M)/\Psi(u)\) by (4).
For a fixed nonconstant squared modulus \(Y\), the substitutions \(Y(z^{a_i})\) at distinct positive integers \(a_i\) are pairwise distinct by multiplicativity of rational-map degree.
They have the same individual costs and first moments as the original function.
Another family is \(F_i=P_{[a_i]}D_i\), where \(P\) is a monic reciprocal unit polynomial of positive measure, the \(a_i\) are distinct positive integers, the full root lists are retained, and each \(D_i\) is an arbitrary signed cyclotomic product.
The largest modulus of an off-circle zero of \(Y_i\) is the house of \(P\) raised to \(a_i\), as reciprocity supplies the inverse roots and every cyclotomic zero or pole lies on the circle.
Taking a cyclotomic denominator gives \(c_i=a_i m(P)\).
Thus (4) applies throughout an actual window \(a_i m(P)\le C\); (5) additionally requires bounded first moments there.
These conclusions compare different powered polynomials at the same argument and permit each polynomial to carry its own correction.

<a id="range"></a>
## A degree-free lower bound on the full range

Let \(P\in\mathbb Z[X]\) be nonconstant of degree \(d\), with \(X^dP(1/X)=P(X)\), and let \(\mu=m(P)\) denote logarithmic Mahler measure.
If \(P\) has no root on the circle, put
\[
      W=\max_{|z|=1}|P(z)|^{-1}-\min_{|z|=1}|P(z)|^{-1}.
\]
Then
\[
                         W\ge4e^{-2\mu},\qquad
                         \min_{|z|=1}|P(z)|<e^{2\mu}/4.                 \tag{6}
\]
The second inequality also holds when \(P\) has a root on the circle.
Consequently \(\min_{|z|=1}|P(z)|\ge\delta>1/4\) forces \(\mu>\tfrac12\log(4\delta)\).
No irreducibility or power-degree condition is required.

If \(d\) is odd, reciprocity forces \(P(-1)=0\).
In the remaining circle-zero-free case \(d=2m\), and \(z^{-m}P(z)\) is real and of constant sign on \(|z|=1\).
Choose the sign of the integral Laurent polynomial \(T(z)=\pm z^{-m}P(z)\) to make it positive there.
It is nonconstant, \(T=|P|\) on the circle, and \(m(T)=\mu\).
The image of \(1/T\) is a compact real interval \(I=[l,u]\) of positive length \(W\).

For each \(n\ge1\) there exists a nonzero integer polynomial \(A_n\) of degree at most \(n\) such that
\[
                     \|A_n\|_I\le2(n+1)(W/4)^{n/2}.                    \tag{7}
\]
Indeed set \(c=W/4\) and use the basis \(B_0=1\) and
\[
    B_k(x)=2c^k\,\mathcal T_k((2x-l-u)/W),\qquad 1\le k\le n,
\]
where \(\mathcal T_k(\cos\theta)=\cos(k\theta)\).
Each \(B_k\) is monic of degree \(k\), since the leading coefficient of \(\mathcal T_k\) is \(2^{k-1}\), and \(\|B_k\|_I\le2c^k\).
In these coordinates the lattice of integer polynomials of degree at most \(n\) has covolume one by triangularity and the monic diagonal.
Put \(C=2c^{n/2}\).
The symmetric box \(|v_0|\le C,\ |v_k|\le C/(2c^k)\) for \(1\le k\le n\) has product of half-lengths \(C^{n+1}2^{-n}c^{-n(n+1)/2}=2\).
Its volume exceeds \(2^{n+1}\), so Minkowski's convex body theorem gives a nonzero lattice point there.
The polynomial \(\sum v_k B_k\) at that point has norm at most \((n+1)C\), proving (7).

The composition \(T^n A_n(1/T)\) is an integer Laurent polynomial.
It is nonzero because \(T\) is nonconstant, and multiplying by a monomial gives an ordinary integer polynomial of the same nonnegative logarithmic Mahler measure.
Therefore
\[
       0\le n\mu+\int\log|A_n(1/T)|\,d\nu
            \le n\mu+\log(2(n+1))+\tfrac n2\log(W/4),
\]
with \(\nu\) the probability circle measure.
Division by \(n\) and passage to the limit prove the range bound in (6).
Since \(l>0\), \(u=W+l>4e^{-2\mu}\), giving the strict second inequality.

<a id="endpoints"></a>
## The absolute constant and the lower-modulus endpoint

For \(a\ge3\) integral, \(P_a(X)=X^2+aX+1\) is irreducible, monic and reciprocal.
Writing \(\mu_a=\log((a+\sqrt{a^2-4})/2)\), its modulus on the circle is \(a+2\cos t\), so \(W_a=4/(a^2-4)\).
It follows that
\[
                   \frac{W_a}{4e^{-2\mu_a}}=(1-e^{-2\mu_a})^{-2}\to1 .
\]
Thus the factor four in the range estimate is optimal over all positive measures.
This sequence has \(\mu_a\to\infty\).

The interval endpoint four also bounds what can be concluded by making an integer polynomial uniformly small on \([0,4]\).
For every nonzero \(A\in\mathbb Z[X]\), the composition \(A(2+z+z^{-1})\) is a nonzero integer Laurent polynomial with nonnegative logarithmic measure.
Since \(2+z+z^{-1}\) covers \([0,4]\) on the circle, \(\|A\|_{[0,4]}\ge1\).
The positive rational function \(T=1/(2+z+z^{-1})\) on the circle away from \(-1\) has logarithmic measure zero, essential infimum \(1/4\) and reciprocal range \([0,4]\) after closure.
For this \(T\) the integrals \(n m(T)+\int\log|A(1/T)|\,d\nu\) are nonnegative for every such \(A\) and \(n\).
This exhibits the endpoint for the auxiliary-polynomial inequality.
Sharpness of the minimum-modulus bound on positive-measure integer polynomials as \(\mu\to0\) remains open.

## Assessment history

### Decision integral-boundary-value-laws

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:39 |
| status | proved |
| reason | Integral differences constrain both independent and simultaneous values. Integer auxiliary polynomials bound the reciprocal range, with the two endpoint claims in their stated classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent boundary values](#values) | Independent boundary values. |
| argument | [Probability of nearly equal values](#difference) | Probability of nearly equal values. |
| argument | [Arithmetic costs and domain](#scope) | Arithmetic costs and domain. |
| argument | [Simultaneous observations on a power orbit](#shared-angle) | Simultaneous observations on a power orbit. |
| argument | [Oscillation of the inverse modulus](#range) | Oscillation of the inverse modulus. |
| argument | [Sharpness and range of the examples](#endpoints) | Sharpness and range of the examples. |
| dependency | [Earlier denominator-clearing argument](Yin_C_G0901_v514.md#circle) | Earlier denominator-clearing argument. |
| review | [Independent and simultaneous value laws](../audits/reviews/Yin_R_G1186_v1.md#finding) | Independent and simultaneous value laws. |
| review | [Reciprocal range and sharpness](../audits/reviews/Yin_R_G1187_v1.md#finding) | Reciprocal range and sharpness. |

## Current assessment

[Selected decision](#decision-integral-boundary-value-laws)
