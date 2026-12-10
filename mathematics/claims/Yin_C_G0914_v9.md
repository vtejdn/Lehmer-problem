---
author: Yin
---

# Endpoint poles in a bounded type IV limit

<a id="contact"></a>
## Contact with the endpoint forces a pole of order three, four or five

Suppose that \(\tau_i\to1\) through Salem outputs of monic type IV witnesses \(P_i,Q_i\), and that at least one input radius stays bounded.
Use \(F_i=2(z-1)P_i-(z+1)Q_i\), \(U_i=-P_i/F_i\), and \(V_i=Q_i/F_i\).
Pass to any [bounded-input limit](Yin_C_G0914_v8.md#limits) with exterior input roots \(r_{P,i}\to r\), \(r_{Q,i}\to R\) and rational disk limits \(U_i\to U\), \(V_i\to V\).
Write
\[
             W=(1-z)U-zV=\frac{(1-z)^2U+z}{1+z}.                             \tag{1}
\]
At \(z=1\), \(U\) has a pole of order \(m\in\{3,4,5\}\); \(V\) and \(W\) have poles of orders \(m-1\) and \(m-2\), respectively.
In particular a polynomial candidate for \(U\) fails this necessary condition.

Set \(y=2+z+z^{-1}\) and \(v_i=2+r_{P,i}+r_{P,i}^{-1}\to v>4\).
On \(y>4\) use the preimage \(0<z<1\).
The finite [interlacing partial fractions and simple Salem crossing](Yin_C_G0904_v189.md#poles) read
\[
 G_i(y)=\frac{(1+z)Q_i(z)}{(z-1)P_i(z)}
       =2-\frac1{(1-z)U_i(z)}
       =1+\sum_{0<u\le4}\frac{C_{u,i}}{y-u}-\frac{C_i}{y-v_i},
 \qquad C_{u,i},C_i>0.                                                       \tag{2}
\]
The coefficients \(C_i\) tend to a finite positive \(C\).
In fact \(t_i=1/r_{P,i}\to t=1/r\) and \(U_i'(t_i)\to U'(t)\ne0\) by locally uniform convergence and the simple zero of \(U\) at \(t\).
Taking residues in (2) gives \(C_i=(1-t_i^{-2})/[(1-t_i)U_i'(t_i)]\), whose limit is finite and nonzero, and whose sign is positive for each \(i\).

Put \(y_i=2+\tau_i+\tau_i^{-1}\), which tends to four from above.
This is the unique solution of \(G_i=2\) on \((4,v_i)\) and it is simple.
Since \(G_i(y)\to+\infty\) at \(v_i\) from the left, \(G_i-2\) is positive immediately to the right of its simple zero and \(G_i'(y_i)>0\).
For \(4<y<v_i\), differentiation yields
\[
 G_i'(y)\le\frac{C_i}{(v_i-y)^2},\qquad
 G_i''(y)\ge\frac{2C_i}{(v_i-y)^3}.
\]
Choose \(\varepsilon>0\) with \(4+2\varepsilon<v\).
On \((4,4+\varepsilon)\) these bounds give \(G_i'\le M\) and \(G_i''\ge c>0\) for all sufficiently large \(i\), with constants for the chosen limiting sequence.
Integrating from \(y_i\) to any \(y_i<y<4+\varepsilon\), using \(G_i'(y_i)>0\) for the lower bound, gives
\[
      \tfrac12 c(y-y_i)^2\le G_i(y)-2\le M(y-y_i).
\]
For fixed \(4<y<4+\varepsilon\), the corresponding \(z\in(1/r,1)\) is away from the unique open-disk zero of \(U\), so (2) converges there to \(G(y)=2-1/((1-z)U(z))\).
It follows that
\[
             \tfrac12 c(y-4)^2\le G(y)-2\le M(y-4).                           \tag{3}
\]
Because \(y-4=(1-z)^2/z\), (3) bounds the positive function \(-1/((1-z)U(z))\) between positive multiples of \((1-z)^4\) and \((1-z)^2\) for real \(z\uparrow1\).
It is rational in \(z\), so its zero there has integral order two, three or four.
This gives the asserted pole order \(m\) of \(U\), with \(U(z)<0\) near one from the left.
The identity \(V=[2(1-z)U-1]/(1+z)\) gives order \(m-1\), and (1) gives order \(m-2\).

The finite analogue \(W_i=(1-z)U_i-zV_i=(z-1)(P_i-zD_i)/F_i\), where \(D_i=Q_i/(z-1)\), also retains the intermediate Pisot root.
In degree \(\deg P_i\), \(P_i-zD_i\) is the reversal of \(P_i-D_i\).
By the [full Pisot factorization](Yin_C_G0904_v189.md#pisot) its only open-disk zero is the simple zero at \(1/\theta_i\), with \(1<\tau_i<\theta_i<r_{P,i}\) and \(\theta_i\) at least the plastic number.
It is distinct from the open-disk zero \(1/\tau_i\) of \(F_i\).
Upon passage to a subsequence \(\theta_i\to\theta\), the [first input-radius comparison](Yin_C_G0914_v8.md#radii) ensures \(1<\theta<r\).
The disk limit \(W\), normalized by \(W(0)=1\), has its unique simple open-disk zero at \(1/\theta\) by local uniform convergence and the argument principle on circles enclosing the limiting zero and avoiding all zeros of \(W\).
For instance, the candidate \(U=1-z-z^2\) with \(V=[2(1-z)U-1]/(1+z)\) also fails this zero condition: the numerator \((1-z)^2U+z=(1-z)^2+z^2+z^3(1-z)\) is positive on \(0<z<1\).

<a id="models"></a>
## Two exact integral models at the collapsed endpoint

The lower and upper pole orders in the theorem occur for finite integral interlacing data when the output pair is already at \(z=1\).
These are endpoint models; neither supplies a sequence of Salem outputs tending to one.

For an integer \(a\ge3\), set \(b=2a-2\) and take
\[
  P=(z+1)(z^2-az+1),\qquad Q=(z-1)(z^2-bz+1).
\]
These monic coprime polynomials have opposite reciprocity signs and each has a simple positive exterior pair.
The two circle roots \(-1,+1\) alternate, and \(b>a\) puts the larger exterior root in \(Q\).
Direct calculation gives
\[
 F=(z+1)(z-1)^3,\qquad
 (P-Q/(z-1))/z=(z-1)(z-(a-1)).
\]
Here the intermediate Pisot number \(\theta=a-1\) lies below \(r_P\) since \(\theta+\theta^{-1}<a\).
The normalized functions are
\[
 U=\frac{z^2-az+1}{(1-z)^3},\qquad
 V=\frac{z^2-bz+1}{(z+1)(z-1)^2}.
\]
Thus the pole order of \(U\) is three.
The finite trace function is \(G(y)=(y-2-b)/(y-2-a)=1-(b-a)/(y-2-a)\), with the required negative exterior residue.

For an example of order five, use \(A(y)=(y-2)(y-6)\) and \(B(y)=2A(y)-(y-4)^2=y^2-8y+8\).
With \(y=2+z+z^{-1}\), take
\[
       P=(z+1)z^2 A(y),\qquad Q=(z-1)z^2 B(y).
\]
These are monic integral polynomials of degree five with the indicated opposite reciprocity signs.
The roots \(4-2\sqrt2,4+2\sqrt2\) of \(B\) satisfy \(0<4-2\sqrt2<2<4<6<4+2\sqrt2\).
Hence the two exterior pairs are positive and simple, and the larger exterior member belongs to \(Q\).
On the upper semicircle \(y\) decreases from four to zero, so the simple circle roots alternate in the order \(Q\) at \(+1\), \(P\) at \(y=2\), \(Q\) at \(y=4-2\sqrt2\), \(P\) at \(-1\), with the conjugate order on the other semicircle.
These lists also show coprimality.
Here \(G=B/A=1+1/(y-2)-1/(y-6)\), with its positive compact and negative exterior residues, and
\[
     F=(z+1)(z-1)^5,\qquad
     (P-Q/(z-1))/z=(z-1)(z^3-3z^2-z-1).
\]
Since \(P(1)\ne0\), \(U=-P/F\) has a pole of order five.
The cubic has a single real root \(\theta\in(3,4)\) by its negative discriminant and the endpoint signs.
It is irreducible by the rational root test, and its two nonreal roots have modulus \(\theta^{-1/2}<1\).
At \(r_P=2+\sqrt3\) the cubic has value \(2r_P-2>0\), so \(1<\theta<r_P<r_Q\) in this model as well.
Both examples have the required intermediate zero of \(W\), rational disk functions, and the crossing bounds (3) at the endpoint with the indicated respective orders.

## Assessment history

### Decision endpoint-contact-orders

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:43 |
| status | proved |
| reason | The finite interlacing derivatives control the order of contact in the bounded limit, and the two explicit integral models realize the extreme orders at the collapsed endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Orders of the limiting poles](#contact) | Orders of the limiting poles. |
| argument | [Integral models of orders three and five](#models) | Integral models of orders three and five. |
| dependency | [Bounded input limit](Yin_C_G0914_v8.md#limits) | Bounded input limit. |
| dependency | [Relative input radii](Yin_C_G0914_v8.md#radii) | Relative input radii. |
| dependency | [Interlacing partial fractions](Yin_C_G0904_v189.md#poles) | Interlacing partial fractions. |
| dependency | [Intermediate Pisot factorization](Yin_C_G0904_v189.md#pisot) | Intermediate Pisot factorization. |
| review | [Endpoint contact, intermediate zero and exact data](../audits/reviews/Yin_R_G1190_v1.md#finding) | Endpoint contact, intermediate zero and exact data. |

## Current assessment

[Selected decision](#decision-endpoint-contact-orders)
