---
author: Yin
---

# Bounded prime samples of two Salem minima at totient weight \(2d-2\)

<a id="statement"></a>
## The degree scale for one prime order

For every prime \(l=4m-1\ge7\), put \(d=2m\).
There exist pairs of distinct degree-\(d\) Salem minimum polynomials \(F,G\), with all positive powers of each Salem number preserving degree, for which
\[
 h\bigl(G(\zeta_l)/F(\zeta_l)\bigr)\le\log6,\qquad
 H=\int_{|z|=1}\log\max(|F(z)|,|G(z)|)\,d\nu(z)\longrightarrow\infty . \tag{1}
\]
Here \(\nu\) is normalized circle measure, and the pairs in the limit can vary with an integer parameter at each fixed prime.
The weight is \(\varphi(l)=2d-2\).
Consequently, for arbitrarily large degrees no fixed coefficient below \(2\) in a cutoff \(\varphi(l)\ge c d\) can ensure that one bounded prime sample controls \(H\) for every coprime monic reciprocal pair, even among these Salem minima.
The [upper comparison above \(2d\)](Yin_C_G0911_v11.md#comparison) supplies the converse away from that boundary.
The construction selects two separate minima and gives no assertion about consecutive powers of a single unit.

<a id="trace"></a>
## A determinant equal to the real cyclotomic polynomial

Let \(Q\) be the minimum of \(y_l=\zeta_l+\zeta_l^{-1}\).
It is monic integral of degree \((l-1)/2=2m-1\), since complex conjugation fixes the real subfield of index two and \(\zeta_l\) satisfies \(Z^2-y_l Z+1=0\).
Define \(U_0=1,\ U_1=Y,\ U_{j+1}=YU_j-U_{j-1}\), and put \(A=U_{m-1}\), \(B=U_{m-2}\), \(D=2A+B\).
The \(U_j\) are monic of degree \(j\) and satisfy \(U_j^2-U_{j-1}U_{j+1}=1\), by the recurrence with \(U_{-1}=0\).
Thus \(B^2\equiv1\bmod A\).
Choose a monic degree-\(m\) integer polynomial \(g_0\) with \(g_0\equiv BQ\bmod A\), for instance \(Y^m\) plus the remainder of \(BQ-Y^m\) modulo \(A\).
Then \(f_0=(Dg_0-Q)/A\) is integral and monic of degree \(m\), since the two terms in its numerator have leading coefficients \(2\) and \(1\) in degree \(2m-1\).
For integer \(T\) set
\[
       g_T=g_0+TA,\qquad f_T=f_0+TD,\qquad
                         Dg_T-Af_T=Q.                                \tag{2}
\]
The two monic degree-\(m\) polynomials are relatively prime, since their common root would have minimum \(Q\), of degree greater than \(m\).
The same determinant gives \(\gcd(g_0,A)=\gcd(f_0,D)=1\), since a common root of either pair would again be a root of \(Q\).

Lift the trace polynomials to \(F(X)=X^m g_T(X+X^{-1})\) and \(G(X)=X^m f_T(X+X^{-1})\).
These are monic reciprocal integer polynomials of degree \(d\) and constant term one.
Since neither \(g_T\) nor \(A\) can vanish at \(y_l\), equation (2) gives \(G(\zeta_l)/F(\zeta_l)=D(y_l)/A(y_l)\).
The recurrence gives \(U_j(z+z^{-1})=(z^{j+1}-z^{-(j+1)})/(z-z^{-1})\) for \(z\ne\pm1\).
After multiplication by \(\zeta_l-\zeta_l^{-1}\), the two coordinates \([D(y_l):A(y_l)]\) are therefore algebraic integers whose conjugates have moduli bounded by \(6\) and \(2\), respectively.
Every finite-place contribution to this integral-coordinate height is nonpositive.
This proves the height bound in (1), uniformly in \(l,T\).

<a id="salem"></a>
## The expanding root and the exceptional parameters

Both \(A\) and \(D\) have \(m-1\) distinct simple roots in \((-2,2)\).
Indeed at \(Y=2\cos\theta\), multiplication by \(\sin\theta\) gives \(\sin(m\theta)\) for \(A\) and \(2\sin(m\theta)+\sin((m-1)\theta)\) for \(D\).
At \(\theta=(j+1/2)\pi/m,\ 0\le j<m\), the first sine alternates between \(1\) and \(-1\) and the second summand in the expression for \(D\) has modulus at most one.
The alternating signs give \(m-1\) distinct roots for each polynomial, exhausting its degree.
For \(T\to-\infty\), \(g_T/T\) and \(f_T/T\) converge to \(A,D\) on the compact interval.
The signs at the same test points retain at least \(m-1\) real roots in \((-2,2)\) for each trace polynomial.
The sum of all \(m\) roots tends to \(+\infty\) for each polynomial since its coefficient in degree \(m-1\) is a fixed constant plus \(T\) or \(2T\).
For sufficiently negative \(T\) there is consequently one further real root tending to \(+\infty\) and all \(m\) roots are simple.

For fixed \(m\) there are only finitely many orders \(q\) with \(\varphi(q)\le2m\), the only possible torsion orders in either lifted polynomial.
For each associated trace \(y\), the coprimalities in (2) allow at most one parameter for which \(g_T(y)=0\), and at most one for which \(f_T(y)=0\).
Thus each lift has no torsion roots for all sufficiently negative integers \(T\).
Each then has one positive real root \(\beta>1\), its inverse, and its other roots on the circle.
Any monic irreducible factor missing \(\beta\) has all roots in the closed disk and constant coefficient a unit, so by Kronecker it would be cyclotomic.
This proves irreducibility and, as \(d\ge4\), each lift is a Salem minimum.
Any embedding of \(\mathbb Q(\beta)\) over \(\mathbb Q(\beta^b)\), \(b\ge1\), must send \(\beta\) to a conjugate of modulus \(\beta\), which is unique.
Separability proves preservation of degree under all positive powers.
The expanding root of \(F\) tends to infinity with its expanding trace, whence \(H\ge m(F)=\log\beta\to\infty\).
There are arbitrarily large primes \(3\bmod4\), since a number four times the product of any finite list of such primes minus one has a prime factor \(3\bmod4\) outside the list.
This gives the unbounded degrees claimed in (1).

## Assessment history

### Decision two-salem-sampling-limit

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:31 |
| status | proved |
| reason | The constructed pairs of Salem minima have a uniformly bounded sample at weight two below twice their degree and unbounded pencil integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharpness for independent pairs](#statement) | Sharpness for independent pairs. |
| argument | [Real cyclotomic determinant](#trace) | Real cyclotomic determinant. |
| argument | [Irreducibility and power-degree preservation](#salem) | Irreducibility and power-degree preservation. |
| dependency | [Upper comparison above twice the degree](Yin_C_G0911_v11.md#comparison) | Upper comparison above twice the degree. |
| review | [Independent review](../audits/reviews/Yin_R_G1157_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-two-salem-sampling-limit)
