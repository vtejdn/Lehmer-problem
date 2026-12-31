---
author: Yin
---

# Divisibility at a negative edge weight and the parity of the vertex degrees

<a id="origin"></a>
## A second modulus for the cut construction

I considered [the exceptional edge construction](../strategies/Yin_S_G0079.md#mechanism) for [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract) on 31 December 2026 UTC.
The sum of the numerator and denominator of the ordinary edge weight is a modulus at which the weight equals \(-1\).
Every vertex of odd degree away from the terminals then contributes a cancellation until an incident edge has been used in the expansion about \(-1\).
A bound using a spanning tree makes the resulting divisibility useful even for a fixed denominator.

<a id="statement"></a>
## A lower bound for the exceptional parameter

Take a finite connected simple graph on \(n\ge2\) vertices with two distinct terminals \(u,v\).
Write \(r_i\) for the degree of vertex \(i\), choose arbitrary positive integers \(d_i\), and use
\[
 c(S)=|\partial S|,\qquad w(S)=\sum_{i\in S}d_i,\qquad
 q=a/b,\qquad 0<a<b,\quad \gcd(a,b)=1,\qquad T=a+b .
\]
Here \(\partial S\) consists of the edges with exactly one endpoint in \(S\).
With \(U=\{u,v\}\), define
\[
 A(z)=\sum_{|S\cap U|\ne1}q^{c(S)}z^{w(S)},\qquad
 B(z)=\sum_{|S\cap U|=1}q^{c(S)}z^{w(S)},\qquad
 F(z)=A(z)-\lambda B(z),\qquad \lambda>1 .
\]
The sums run over subsets of the vertex set.
Let \(o\) be the number of odd \(r_i\) with \(i\notin U\), and set
\[
 K=
 \begin{cases}
 1 & d_u\ne d_v,\\
 2 & d_u=d_v,\quad r_u\equiv r_v\bmod 2,\\
 T |r_u-r_v| & d_u=d_v,\quad r_u\not\equiv r_v\bmod 2.
 \end{cases}
\]
If \(F\in\mathbb Z[z]\) and \(F(1)<0\), then
\[
 \boxed{\qquad
        \lambda-1>\frac{T^{\lceil o/2\rceil}}{K(1+q)^{n-1}} .
        \qquad}                                                      \tag{1}
\]

In particular, if every nonterminal has odd degree, then \(\lambda-1>1/16\) uniformly.
When the two terminal degrees have the same parity we have the stronger estimate
\[
       \boxed{\qquad
        \lambda-1>\frac14\left(\frac2{\sqrt3}\right)^{n-2}.
        \qquad}                                                      \tag{2}
\]
Consequently the construction cannot have \(\lambda\to1^+\) in any of these cases.
This excludes every odd regular degree simultaneously, including the case of arbitrarily many minimum separating cuts.

Even without the odd degree hypothesis, let \(o_0\) count the nonterminal vertices of odd degree and \(o_1\) count those with \(r_i+d_i\) odd.
For any \(j\ge0\) and \(\varepsilon=0,1\), if \(F\) is integral then
\[
   T^{\lceil (o_\varepsilon-j)_+/2\rceil}
           \ \Big|\ K\,[y^j] F\big((-1)^\varepsilon+y\big) ,
                    \qquad x_+=\max(0,x).                           \tag{3}
\]
Here \([y^j]\) denotes coefficient extraction.
A consequence for every cyclotomic order is given [below](#torsion).

<a id="denominator"></a>
## The coefficient before any other separating cut occurs

Let \(\mathcal R\) be the subring of \(\mathbb Q\) whose elements admit a denominator coprime to \(T\).
In this ring \(a,b\) and \(q\) are units, and \(q+1=T/b\).
At degree \(j_0=\min(d_u,d_v)\), the only separating subsets contributing are singleton terminals of weight \(j_0\).
Thus the coefficient of \(B\) is \(q^{r_i}\) for the lighter terminal if the weights differ, and \(q^{r_u}+q^{r_v}\) otherwise.
In particular it is nonzero.
Integrality of \(F\) implies \(\lambda\in\mathbb Q\) and
\[
                               K\lambda\in\mathcal R .              \tag{4}
\]

To prove (4), it suffices to check that \(K\) divided by the indicated coefficient of \(B\) belongs to \(\mathcal R\), since every coefficient of \(A\) is in this ring.
For a single terminal the result is immediate.
Otherwise put \(s=|r_u-r_v|\).
It remains to consider \(1+q^s\).
If \(s\) is even this is a unit at every odd prime dividing \(T\), since \(q\) reduces to \(-1\).
For \(2\mid T\), \(a,b\) are odd and \(a^s+b^s\equiv2\bmod4\), including at \(s=0\), so the factor two suffices.

Suppose \(s\) is odd.
For every prime \(p\mid T\) we have
\[
               v_p(1+q^s)=v_p(T)+v_p(s).
\]
Here \(v_p\) counts the exponent of \(p\) in a rational number, subtracting its exponent in the denominator.
Indeed use \(x=-q\equiv1\bmod p\) and \(1-x^s\).
Raising \(x\) to a power prime to \(p\) preserves the valuation of \(1-x\) by the geometric sum.
For odd \(p\), if \(x=1+y\) with \(v_p(y)\ge1\), the first term \(py\) in \(x^p-1\) has strictly smaller valuation than all higher terms by the binomial formula.
Each such step raises the valuation by one.
When \(p=2\) only the prime-to-\(p\) step occurs.
This proves (4).

<a id="expansion"></a>
## Untouched vertices

For a fixed choice of terminal membership, write \(x_i=\mathbf 1_{\{i\in S\}}\) and let \(I_e\in\{0,1\}\) indicate that edge \(e\) crosses the cut.
Then
\[
       q^{c(S)}=(-1)^{\sum_i r_i x_i}
                    \prod_e\left(1-\frac{T}{b} I_e\right).          \tag{5}
\]
Indeed \(\sum_i r_i x_i\) and \(c(S)\) differ by twice the number of internal edges.
At each crossing the second factor is \(-q\).

Expand (5) over edge sets \(J\), including the scalar \((-T/b)^{|J|}\) and \(\prod_{e\in J} I_e\).
For any nonterminal vertex \(i\) not incident to \(J\), summing its two possible memberships gives a factor
\[
                              1+(-1)^{r_i}z^{d_i} .                 \tag{6}
\]
The remaining terms, apart from the scalar, have integer coefficients before multiplication by the weight of the terminal choice.
That weight in \(F\) is \(1\) or \(-\lambda\), so after multiplying by \(K\) it belongs to \(\mathcal R\).

At \(z=(-1)^\varepsilon\) there are at least \(o_\varepsilon-2|J|\) untouched vertices whose factor (6) vanishes.
A coefficient of degree \(j\) in \(y=z-(-1)^\varepsilon\) can be nonzero only if \(j\ge o_\varepsilon-2|J|\).
Thus every term of this coefficient in \(K F\) belongs to \(T^{\lceil (o_\varepsilon-j)_+/2\rceil}\mathcal R\).
Its sum is integral, and \(T^h\mathcal R\cap\mathbb Z=T^h\mathbb Z\) by clearing denominators coprime to \(T\).
This gives (3).

<a id="sign"></a>
## A strict comparison at one

For all the present connected graphs,
\[
                 0<B(1)<A(1),\qquad A(1)+B(1)\le2(1+q)^{n-1} .
                                                                    \tag{7}
\]
To obtain the second bound keep only the edges of a spanning tree, which can only increase each positive weight.
One can grow the tree from one vertex by repeatedly adding an edge to a new vertex since the graph is connected.
Once the membership of the first vertex is fixed, the crossing indicators on the tree edges are independent binary choices determining all other memberships.
This gives the stated sum.

For the strict inequality write \(\sigma_i=(-1)^{x_i}\).
The ordinary factor on an edge \(ij\) equals
\((1+q)/2+((1-q)/2)\sigma_i\sigma_j\).
Hence \(A(1)-B(1)\) is the sum over all spins of the product of those factors times \(\sigma_u\sigma_v\).
Expanding gives nonnegative contributions after summation, since a monomial has spin sum zero or \(2^n\) according as some exponent is odd or all are even.
Choosing the second factor exactly along a simple path from \(u\) to \(v\) gives a positive term with all exponents even.
Also a terminal singleton contributes to \(B(1)\).

In particular \(B(1)<(1+q)^{n-1}\).
If \(F(1)<0\), use (3) at \(j=\varepsilon=0\) to obtain
\[
           T^{\lceil o/2\rceil}\le K|F(1)|
                     < K(\lambda-1)(1+q)^{n-1} .
\]
This is (1).

<a id="odd"></a>
## Graphs with many vertices of odd degree

Suppose first that every nonterminal has odd degree.
If the two terminal degrees have the same parity, \(n\) is even since the total degree sum is even.
In (1) use \(K\le2,\ o=n-2\), and
\[
          \frac{\sqrt T}{1+q}=\frac b{\sqrt{a+b}}\ge\frac2{\sqrt3}.
\]
Indeed \(a+b\le2b-1\) and \(3b^2-4(2b-1)=(3b-2)(b-2)\ge0\).
Since \(1+q<2\), (2) follows.

For opposite terminal parities \(n\) is odd, \(n\ge3\), and \(1\le s=|r_u-r_v|\le n-2\) by connectedness and simplicity.
Using \(K\le Ts\) gives
\[
     \lambda-1>\frac{(b/\sqrt T)^{n-1}}{Ts}
          \ge\left(\frac bT\right)^2
                  \frac{(2/\sqrt3)^{n-3}}{n-2}
          >\frac{(4/3)^v}{4(2v+1)},\qquad v=(n-3)/2.
\]
The rightmost expression for integers \(v\ge0\) is minimized at \(v=3\), since the ratio at consecutive indices is \(4(2v+1)/(3(2v+3))\).
Its minimum \(64/(27\cdot28)\) exceeds \(1/16\).

More generally, on any sequence with \(n\to\infty\), \(T\to\infty\) and \(\lambda\) bounded, integrality and \(F(1)<0\) require \(o/n\to0\).
Indeed \(K\le Tn\), and (1) gives
\[
          (\lceil o/2\rceil-1)\log T
                   \le (n-1)\log 2+\log n+O(1).
\]

<a id="torsion"></a>
## Other roots of unity

Let \(D=\sum_i d_i\) and let \(\xi\) be a root of unity.
Write
\[
   h(\xi)=\#\{i\notin U:1+(-1)^{r_i}\xi^{d_i}=0\},\qquad
   F_j(z)=[y^j]F(z+y).
\]
For \(0\le j\le D\), integrality of \(F\) implies
\[
       F_j(\xi)\ne0\quad\Longrightarrow\quad
          T^{\lceil(h(\xi)-j)_+/2\rceil}
               \le 2K\lambda(1+q)^{n-1}\binom Dj .                  \tag{8}
\]
This implication does not need the sign condition at one.

Indeed let \(M\in\mathbb Z[z]\) be the monic minimal polynomial of \(\xi\), which divides \(z^l-1\) for its order \(l\) by the [primitive product argument](../audits/literature/Hun74/readme.md#primitive-products).
It has distinct roots, all on the unit circle.
Each polynomial (6) vanishing at \(\xi\) vanishes at every root of \(M\).
The same expansion as before now gives
\[
        K F_j(\xi)\in T^{\lceil (h(\xi)-j)_+/2\rceil}\mathcal R[\xi].
\]
Since \(M\) is monic, \(1,\xi,\ldots,\xi^{\deg M-1}\) form a basis over \(\mathcal R\) of this ring and over \(\mathbb Z\) of \(\mathbb Z[\xi]\).
All coordinates of \(K F_j(\xi)\) are integers, so the divisibility holds also in \(\mathbb Z[\xi]\).
If \(F_j(\xi)\ne0\), multiplication by this nonzero element \(K F_j(\xi)\) has nonzero integer determinant divisible by \(T^{\deg M\lceil (h(\xi)-j)_+/2\rceil}\).
The determinant is \(\prod_{M(\eta)=0}K F_j(\eta)\) since evaluation at the distinct roots diagonalizes multiplication by polynomial interpolation.
Every factor has modulus at most \(2K\lambda(1+q)^{n-1}\binom Dj\) by the triangle inequality and (7), giving (8).

<a id="limits"></a>
## Scope of the obstruction

For even regular degree, \(o=0\) and (1) alone gives no uniform separation as the graph grows.
For instance (8) at \(-1\) can instead use the number of odd nonterminal vertex weights, but \(F(-1)\) may vanish.
I have no general bound here for the first nonzero \(j\) in (8) or for the product of the binomial costs for different orders.
The argument rules out the stated ways of approaching the endpoint with a negative value at one.
It neither bounds the total measure away from zero for all larger values of \(\lambda\) nor excludes all possible integral couplings.

## Assessment history

### Decision odd-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:48 |
| status | proved |
| reason | I adopt (1) through (8) and the uniform exclusions after R3091. I checked the earliest separating term, including different terminal degree parities at equal weights, the factor two for an even modulus, the contribution of the untouched vertices and the spanning tree estimate. The sign condition at one is essential to the parameter exclusion. The divisibility and the estimates at other roots of unity do not require it. The even regular case still needs control of vanishing or another source of divisibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1015 v2](#statement) | In a connected simple graph with a common rational edge weight, the number of odd nonterminal degrees forces a lower bound for the exceptional parameter under integrality and a strict sign. If every nonterminal degree is odd the distance to one exceeds one sixteenth. There are also divisibilities and multiplicity tests at roots of unity. |
| argument | [Terminal coefficient](#denominator) | Control of the denominator at primes dividing the sum of the two integers. |
| argument | [Expansion](#expansion) | Untouched vertices at a given degree of the expansion. |
| argument | [Sign at one](#sign) | Spanning tree and strict path comparison. |
| argument | [Parity](#odd) | Uniform lower bounds and the necessary proportion for large denominators. |
| argument | [Roots of unity](#torsion) | Norm bound at each Taylor order. |
| argument | [Scope](#limits) | Remaining cases with even degrees. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integrality of the minimal polynomial of a root of unity. |
| review | [R3091](../audits/reviews/Yin_R_G3091_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-odd-degrees)
