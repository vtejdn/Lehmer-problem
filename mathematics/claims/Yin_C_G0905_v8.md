---
author: Yin
---

# Equality of the square order and distinct local contributions to the full Frobenius resultant

<a id="family"></a>
## A reciprocal unit with two real exterior conjugates

Fix an even integer \(A\ge4\), let \(m=3^r\) with \(r\ge1\), put \(d=2m\), and set
\[
 P_m(z)=z^{2m}+z^m+1-A(z^{2m-2}+z^2).
\]
This monic reciprocal polynomial is irreducible over \(\mathbb Q\).
Its two exterior roots are real, one positive and one negative, and their limits as \(r\to\infty\) are \(\sqrt A,-\sqrt A\), respectively.
The negative root has strictly larger modulus for every \(r\).
In particular \(m(P_m)\to\log A\), where \(m(P_m)\) denotes logarithmic Mahler measure, and every positive power of a root retains degree \(d\).

Modulo two, \(P_m\) equals \(\Phi_{3m}(z)=z^{2m}+z^m+1\).
This reduction is irreducible since the multiplicative order of two modulo \(3^{r+1}\) is \(2\cdot3^r\), the full degree.
Indeed an exponent giving one must be even, and \(v_3(4^s-1)=1+v_3(s)\) for \(s\ge1\).
Cubing a number congruent to one modulo three increases the valuation of its difference from one by exactly one, by factoring off \(x^2+x+1\equiv3\bmod9\), and raising to a power prime to three preserves it.
The Frobenius orbit of every primitive \(3m\)-th root in characteristic two consequently has size \(d\).
Monicity now gives irreducibility in characteristic zero.

Write \(C_j(z+z^{-1})=z^j+z^{-j}\).
The degree-\(m\) trace polynomial is \(C_m(x)-A C_{m-2}(x)+1\).
At \(x=2\cos(j\pi/(m-2))\), \(0\le j\le m-2\), its sign is opposite to \((-1)^j\), since the term \(-2A(-1)^j\) dominates the other terms of total absolute value at most three.
There are \(m-2\) sign changes in \((-2,2)\).
At \(x=2\) the trace polynomial is negative, and at \(x=-2\) it is positive.
Since it is monic of odd degree there is also a root beyond each endpoint, exhausting the degree and proving simplicity.
The compact traces lift to \(2(m-2)\) unit-circle roots, and each exterior trace gives a real reciprocal pair.
At the positive exterior root \(\lambda>1\), \(P_m(-\lambda)=-2\lambda^m<0\), whereas \(P_m(-t)>0\) for all sufficiently large \(t\).
Thus its negative exterior root has modulus larger than \(\lambda\).
For any fixed \(t>1\), \(t^{-(2m-2)}P_m(\pm t)\to t^2-A\).
Testing on both sides of \(\sqrt A\) proves the two limits and gives the limit of the total logarithmic measure.
Only the conjugate of greatest modulus maps to its own \(b\)-th power for each \(b\ge1\).
Galois transitivity gives equal fiber sizes at every image, proving degree preservation.

<a id="square"></a>
## An exact global order equality and a divisibility bound at all powers prime to three

For a root \(\alpha\) write \(P_{[a]}=\prod_i(z-\alpha_i^a)\), \(R_{a,b}=|\operatorname{Res}(P_{[a]},P_{[b]})|\) for distinct positive \(a,b\), and \(I_{a,p}=[\mathbb Z[\alpha^a]:\mathbb Z[\alpha^{pa}]]\).
These are indices of full-rank power orders by the [powered-degree and discriminant identity](Yin_C_G0231_v1.md#powered-order-index).
At the first doubling,
\[
                  I_{1,2}=1,\qquad A^d\mid R_{1,2}.
\]
Indeed \(\alpha^m=-E(\alpha^2)\), where \(E(y)=y^m+1-A(y^{m-1}+y)\).
Since \(m\) is odd and \(\alpha^2\) is a unit in its own integer order,
\(\alpha=\alpha^m(\alpha^2)^{-(m-1)/2}\in\mathbb Z[\alpha^2]\).
This gives equality of the two orders globally.

More generally, for every \(a,b\) prime to three,
\[
      P_{[a]}\equiv P_{[b]}\equiv\Phi_{3m}\pmod A .
\]
The coefficient map for taking powers has integer coefficients by symmetric functions, and raising to any such power permutes the primitive \(3m\)-th roots in characteristic zero.
Apply that map to \(P_m\equiv\Phi_{3m}\bmod A\).
For distinct \(a,b\), the powered minima are distinct because their largest root moduli differ.
Evaluating the coefficient difference at the \(d\) roots of the first polynomial gives \(A^d\mid R_{a,b}\).
In particular the single global index \(I_{1,2}=1\) is compatible with \(d^{-1}\log R_{1,2}\ge\log A\) along an unbounded-degree sequence, with the measures bounded for each fixed \(A\).

For \(3\nmid a,\ p\ne3\) prime, the [Frobenius coefficient congruence](Yin_C_G0911_v1.md#digits) and the last congruence combine to give
\[
     \operatorname{lcm}\bigl(A,p^{1+v_p(a)}\bigr)^d\mid R_{a,pa}.
\]
Yet for every prime \(\ell\mid A\) with \(\ell\ne3\), one has \(v_\ell(I_{a,p})=0\) under the same conditions.
Both powered minima reduce at \(\ell\) to \(\Phi_{3m}\), which is separable since \(\ell\nmid3m\).
Their discriminants are therefore \(\ell\)-units, and the quotient of discriminants is the square of the order index.
Thus the specified local contribution to the full positive integer resultant persists even when the corresponding local index is one.

<a id="signs"></a>
## Identical power orders and different odd-prime valuations of doubling resultants

Compare \(\alpha\) with \(-\alpha\), as in the [two-sign power-order observation](Yin_C_G0905_v3.md#sign-data).
They have the same logarithmic Mahler measure, and \(\mathbb Z[(-\alpha)^b]=\mathbb Z[\alpha^b]\) for every \(b\ge1\).
All adjacent power-order indices for the two inputs therefore agree exactly at every level and prime.
Write \(R^+_{a,2a}, R^-_{a,2a}\) for their absolute doubling resultants.
For every odd prime \(\ell\mid A,\ \ell\ne3\), and every \(a\) coprime to six,
\[
            v_\ell(R^+_{a,2a})\ge d\,v_\ell(A),
            \qquad v_\ell(R^-_{a,2a})=0 .
\]
For the negative input at this \(a\), the lower polynomial is \(P_{[a]}(-z)\), since its degree is even, and the upper polynomial is \(P_{[2a]}(z)\).
Their reductions are \(\Phi_{6m}\) and \(\Phi_{3m}\), respectively, since \(3m\) is odd.
They have disjoint root orders in characteristic \(\ell\), which is prime to \(6m\).
Their resultant is consequently an \(\ell\)-unit, whereas the positive sign satisfies the preceding divisibility.

For example take \(A=10,\ \ell=5\).
At every \(a\) coprime to six the normalized contribution of five to \(\log R^+_{a,2a}\) is at least \(\log5\), while that to \(\log R^-_{a,2a}\) vanishes.
These \(a\) have density \(1/3\) in intervals of increasing length, uniformly in their starting point, by counting residues modulo six.
The positive input also satisfies \(d^{-1}\log R^+_{a,2a}\ge(1+v_2(a))\log2+\log5\) for every \(3\nmid a\), by the coprime divisibilities at two and five.
Hence an index-one first step admits a fixed normalized excess in the full archimedean logarithm, and the whole collection of identical power orders on the two signs leaves different local contributions on a positive density of exponents.
At the exponents coprime to six the valuation calculation isolates the contribution of five.

<a id="full"></a>
## Separation of the two complete absolute resultants at the first doubling

On this same family the difference of the complete normalized logarithms at \(a=1\) has the uniform lower bound
\[
   \frac1d\log\frac{R^+_{1,2}}{R^-_{1,2}}
       \ge\left(1-\frac4d\right)\log\frac{2A+3}{2A+1}.
\]
For a conjugate \(z\) of \(\alpha\), set \(c=(z^m+z^{-m})/2\).
This is real since every conjugate is real or on the unit circle.
The trace equation gives \(z^{m-2}+z^{-(m-2)}=(2c+1)/A\).
After doubling both frequencies put
\[
 V=(z^{2m}+z^{-2m})-A(z^{2(m-2)}+z^{-2(m-2)})
   =4c^2+2A-2-(2c+1)^2/A .
\]
The two evaluations \(P_m(z^2),P_m(-z^2)\) are \(z^{2m}(V+1),z^{2m}(V-1)\), respectively, because \(m\) is odd.
The quadratic in \(c\) has global minimum \(2A-2-1/(A-1)>1\).
Thus every conjugate contributes a ratio \((V+1)/(V-1)>1\).
For the \(d-4\) unit-circle conjugates, \(|c|\le1\) also gives \(V\le2A+2\), so each ratio is at least \((2A+3)/(2A+1)\).
Multiplication proves the displayed bound, since the upper squared list is the same on the two signs.
For fixed \(A\), the normalized full logarithms are separated at this first step despite equality of all power orders and both Mahler measures.

## Assessment history

### Decision power-orders-and-frobenius

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:40 |
| status | proved |
| reason | The reciprocal unit family has identical power orders for both signs and separates their complete first doubling resultants as well as selected local contributions on a positive density of powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Irreducible reciprocal family](#family) | Irreducible reciprocal family. |
| argument | [Global and local power orders](#square) | Global and local power orders. |
| argument | [Two signs](#signs) | Two signs. |
| argument | [Two complete resultants](#full) | Two complete resultants. |
| dependency | [Discriminants and power orders](Yin_C_G0231_v1.md#powered-order-index) | Discriminants and power orders. |
| dependency | [Frobenius coefficient congruence](Yin_C_G0911_v1.md#digits) | Frobenius coefficient congruence. |
| dependency | [Power orders under a sign change](Yin_C_G0905_v3.md#sign-data) | Power orders under a sign change. |
| review | [Independent review of the signed power orders](../audits/reviews/Yin_R_G1243_v1.md#finding) | Independent review of the signed power orders. |

## Current assessment

[Selected decision](#decision-power-orders-and-frobenius)
