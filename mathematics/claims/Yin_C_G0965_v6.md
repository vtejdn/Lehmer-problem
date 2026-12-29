---
author: Yin
---

# A common factor degree modulo the numerator plus the denominator

<a id="question"></a>
## Which factor degrees must a change preserve?

On 29 December 2026 UTC I investigated the isolated changes of the two parity parts as a research delegate for Sheng Yin in [S52](../strategies/Yin_S_G0052.md#competitors) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested factoring the two differences of squares and testing the resulting relation among the four lifts of small measure.
The [congruence for the squared roots](Yin_C_G0965_v3.md#degree) is compatible with simply taking the same polynomial on both sides.
Here a nontrivial change forces a proper factorization of the original trace over a single residue ring, even when the two reductions coincide.
A second test uses the [quantitative height of an arbitrary companion](Yin_C_G0147_v290.md#partners).

<a id="statement"></a>
## A common modulus and the two factor degrees

Use the [setting of C965 v2](Yin_C_G0965_v2.md#statement).
Let \(T=E+O\) and \(U=E'+O'\) be monic integral polynomials in \(t\) of the same degree \(g\ge2\).
Here \(E,E'\) collect the powers congruent to \(g\) modulo two, and \(O,O'\) collect the remaining powers.
For a monic polynomial \(F\) of degree \(n\), write \(F^\dagger(t)=(-1)^n F(-t)\) and \(F^\sharp(z)=z^n F(z+z^{-1})\).
Assume
\[
             E'^2+\lambda O'^2=E^2+\lambda O^2,\qquad
             \lambda>0,\qquad O'\ne\pm O .
\]
Then \(\lambda=a/b\) with coprime positive integers \(a,b\), by comparison of a nonzero coefficient of \(O^2-O'^2\).
Set
\[
 \begin{aligned}
 r&=g-\deg(O-O'), & s&=g-\deg(O+O'), & j&=(r+s)/2,\\
 R&=UU^\dagger-TT^\dagger=(1+\lambda)(O^2-O'^2),&
 M&=\operatorname{cont}(R).
 \end{aligned}
\]
The content is positive.
There is an integer \(\Delta\) given by
\[
                  \Delta=
                  \begin{cases}
                    M/4 &\text{if }T\equiv U\pmod2,\\
                    M   &\text{otherwise}
                  \end{cases}
                  \quad\text{with}\quad a+b\mid\Delta.
\]
There are monic polynomials \(F,K\) over \(\mathbb Z/\Delta\mathbb Z\) with
\[
 \boxed{\qquad T=FK,\qquad U=F^\dagger K,\qquad r\le\deg F\le g-s .\qquad}       \tag{1}
\]
Both \(r,s\) are positive odd integers.
In particular, at every prime dividing \(a+b\) the trace \(T\) must have a proper monic factor of the same degree \(\deg F\).
This also holds modulo every prime power dividing \(\Delta\), without a separability hypothesis.

Put \(P=T^\sharp,\ Q=U^\sharp,\ d=2g\) and use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\).
The weight bound [C965 v2, (2)](Yin_C_G0965_v2.md#height) gives
\[
      jM\le j|\operatorname{lc}(R)|\le 2d\exp(2m(P)+2m(Q)).                    \tag{2}
\]
Thus a candidate weight and the two degrees of the changes restrict both the allowable modulus and the degrees to be tested.
For example, if \(T=T_0 H\) with \(\deg H=h\) and \(T_0\) irreducible modulo one prime dividing \(\Delta\), either \(\deg F\le h\) or \(\deg K\le h\).
Indeed \(T_0\) divides one of the two factors over that field.
This rules out \(r,s>h\) simultaneously, including for the [cyclotomic multipliers of C965 v3](Yin_C_G0965_v3.md#question).

<a id="factorization"></a>
## Integral parameters for both differences of squares

Put \(S=E+E'\), \(X=O+O'\), \(Y=O-O'\), \(Z=E'-E\).
All four are nonzero and \(SZ=\lambda XY\).
Take the monic gcd of \(S,X\) over \(\mathbb Q\) and let \(A\) be its primitive integral associate with positive leading coefficient.
Let \(C,D\) be the primitive integral associates of \(S/A,X/A\), again with positive leading coefficients.
Then \(C,D\) are coprime, so \(C\mid Y\) over \(\mathbb Q\).
Use the same convention for the primitive associate \(B\) of \(Y/C\).
By primitivity of products,
\[
               S=wAC,\quad X=xAD,\quad Y=yBC,\quad Z=vBD,
               \qquad wv=\lambda xy,
\]
with nonzero integers \(w,x,y,v\) and \(w>0\).
Indeed a product of primitive polynomials remains nonzero modulo every prime, so each rational scalar yielding an integral polynomial must be integral.
If \(\gcd(E,O)=1\) then \(A,B\) are coprime as well, since a common root would annihilate all four products.
No coprimality of \(E',O'\) is needed.

Reflection preserves the monic gcd, so \(A,C\) each contain only powers of the parity of their degrees.
The same is true of \(B,D\), with parities opposite to those of \(A,C\), respectively.
In fact
\[
            \deg A+\deg C=g,\qquad \deg A-\deg B=r,\qquad \deg C-\deg D=s .
\]
In particular neither \(A\) nor \(C\) is constant.

First \(w\operatorname{lc}(A)\operatorname{lc}(C)=2\).
Since \(S\equiv Z\) and \(X\equiv Y\) modulo two, primitivity gives \(w\equiv v\) and \(x\equiv y\) modulo two.
The four scalars cannot all be odd.
Otherwise \(a,b\) would be odd, so the exchange identity would give \(T^2\equiv U^2\pmod2\), hence \(T\equiv U\pmod2\).
Comparing the two parity parts would give \(S\equiv0\pmod2\), impossible.
All four scalars are even exactly when \(T\equiv U\pmod2\).

In that last case divide all four scalars by two and put \(L=1\).
Otherwise keep them unchanged and put \(L=2\).
Using the new scalars from now on gives
\[
 \begin{aligned}
 LT&=wAC+xAD+yBC-vBD,\\
 LU&=wAC+xAD-yBC+vBD,\qquad
 w\operatorname{lc}(A)\operatorname{lc}(C)=L .
 \end{aligned}                                                                \tag{3}
\]
We have \(wv=\lambda xy\) and
\[
              R=\frac4{L^2}(wv+xy)ABCD .
\]
Thus \(\Delta=|wv+xy|\) by primitivity, and \(a+b\mid\Delta\) since \(wv,xy\) are integral multiples of \(a,b\) by the same nonzero integer.
For \(L=1\) we have \(w=1\).
For \(L=2\) exactly one of \(wv,xy\) is odd, so \(\Delta\) is odd.
In either case \(Lw\) is a unit modulo \(\Delta\).

Now
\[
 \begin{aligned}
 LwT&=(wA+yB)(wC+xD)-(wv+xy)BD,\\
 LwU&=(wA-yB)(wC+xD)+(wv+xy)BD.
 \end{aligned}
\]
The leading coefficients of the two bracketed factors multiply to \(Lw\), so each is a unit modulo \(\Delta\).
Make the factors \(wA+yB,wC+xD\) monic there to obtain \(F,K\).
The opposite parity of \(B\) changes the first monic factor to \(F^\dagger\) in the second line.
This proves (1).

<a id="boundary"></a>
## Why the factor four can be necessary

Take
\[
              T=t^3+3t^2+1,\qquad U=t^3+t^2+2t-1,\qquad \lambda=1/2.
\]
Here \(E'^2-E^2=4t^2(t^2+1)\) and \(O^2-O'^2=8t^2(t^2+1)\).
The polynomials \(O=3t^2+1\) and \(O'=t^2-1\) are linearly independent.
We have \(M=12,\ \Delta=3\), and modulo three
\[
                    T=(t+1)^3,\qquad U=(t-1)(t+1)^2 .
\]
But \(T\bmod 2\) is an irreducible cubic since it has no root in \(\mathbb F_2\).
There can be no factorization of the indicated degrees modulo the full content.
This example tests the congruence only.

<a id="rank"></a>
## The number of terms in the relation among the four lifts

Suppose now that \(O,O'\) are linearly independent over \(\mathbb Q\).
Use the four polynomials
\[
              p=P(z),\quad u=P(-z),\quad q=Q(z),\quad v=Q(-z)
\]
and put \(e=(p+u)/2,\ o=(p-u)/2,\ f=(q+v)/2,\ h=(q-v)/2\).
They are the lifts \(z^g J(z+z^{-1})\) for \(J=E,O,E',O'\), respectively, with the same exponent \(g\) for all four.
In particular \(e,f\) are even of degree \(d\) with constant term one, while \(o,h\) are odd of smaller degree.
Up to a scalar the only constant linear relation over \(\mathbb C\) among \(p^2,u^2,pu,q^2,v^2,qv\) is
\[
          p^2+u^2-q^2-v^2+\frac{2(1-\lambda)}{1+\lambda}(pu-qv)=0 .       \tag{4}
\]
Thus even if \(q,v\) have a common zero, no relation on three of these six products is available.
When \(\lambda=1\) the relation has four terms.

Indeed \(f^2+\lambda h^2=e^2+\lambda o^2\), so the even part of the span has basis \(e^2,o^2,h^2\).
Their independence follows from the value at zero and the nonproportionality of \(o,h\).
The odd part is spanned by \(eo,fh\).
If these are proportional, then \(f^2h^2=\rho e^2o^2\) for some nonzero \(\rho\), and
\[
              (f^2-\lambda h^2)^2=(e^2+\lambda o^2)^2-4\lambda\rho e^2o^2 .
\]
For \(\rho=1\) this gives \(f^2=e^2\) or \(f^2=\lambda o^2\), each impossible by the exchange and the values at zero.
Otherwise \(X^4+2\lambda(1-2\rho)X^2+\lambda^2\) has four distinct roots.
Write \(e/o=N/D\) in lowest terms, with \(n=\deg N>\deg D\).
The product of the four polynomials \(N-\xi D\), with \(\xi\) ranging over those roots, is a square in \(\mathbb C(z)\).
These polynomials are pairwise coprime of degree \(n\), so each has only zeros of even multiplicity.
A zero of multiplicity \(k\) in one of them contributes at least \(k-1\ge k/2\) to \(N'D-ND'\), using ordinary derivatives here.
This gives at least \(2n\) zeros counted with multiplicity in a nonzero polynomial of degree at most \(2n-2\).
Thus the odd part has dimension two, proving (4) and its uniqueness.

<a id="scales"></a>
## Quantitative restrictions on the first independent Taylor coefficients

Continue to assume \(O,O'\) linearly independent and suppose \(P\) is irreducible with \(0<\mu=m(P)\le1\) and \(m(Q)\le1\).
These bounds on the measures hold eventually in the question on simultaneous convergence to zero for [strict records](Yin_C_G0965_v1.md#exchange).
For the pair \(eo,fh\) let \(i_o<j_o\) be the two orders at which the rank of the successive Taylor rows increases, starting with the row of order zero.
Write \(D_o\) for the absolute determinant of these two rows.
Define \(i_e,j_e,D_e\) in the same way for \(o^2,h^2\).
The odd orders are positive and odd, the even orders are positive and even, and \(D_o,D_e\) are positive integers.
For a set \(I\) of distinct integers put
\[
           V(I)=\prod_{\substack{i,j\in I\\ i<j}}(j-i).
\]
There are absolute \(c,C>0\) such that
\[
 \boxed{
 \begin{aligned}
 \lambda=1:\quad&
       D_o V(\{0,i_o,j_o\})\le C\mu^c d^3,\\
 \lambda\ne1:\quad&
       (1+\lambda)D_oD_e V(\{0,i_o,j_o,i_e,j_e\})\le C\mu^c d^{10}.
 \end{aligned}}                                                              \tag{5}
\]
For example, one of the gaps between consecutive indices, including the first positive order, is at most \(C'\mu^{c/10}d\) in either case.

To see this take the list \(G=(p^2,u^2,v^2)\) for \(\lambda=1\) and \(G=(p^2,u^2,pu,v^2,qv)\) otherwise.
Write \(k\) for its size, \(m_0=k(k-1)/2\), \(\theta=z\,d/dz\) and
\[
                W=\det(\theta^i G_j)_{0\le i<k,\ 1\le j\le k}.
\]
Replacing \(p^2\) by \(q^2\) leaves this determinant unchanged by (4).
For each polynomial \(J\) in either list put
\[
                 B_J=\max_{0\le i<k}\frac{|\theta^i J|}{(2d)^i|J|}.
\]
The [logarithmic derivative estimate in C345 v902, (6)](Yin_C_G0345_v902.md#derivatives) on the full circle gives \(\int\log B_J\,d\nu=O(1)\), since \(\deg J\le2d,\ k\le5\) and \(d\nu\) is probability arclength.
At each point choose the list containing the smaller of \(|p|^2,|q|^2\) in its first column.
Expanding the determinant, bounding the derivative ratios by the product of the \(B_J\) over both lists, and integrating gives
\[
      m(W)\le m_0\log(2d)+O(1)+\sum_{J\in G}m(J)
                   -2\int\log^+|P/Q|\,d\nu .
\]
Here \(\log^+ x=\max(0,\log x)\) for \(x>0\).
The sum of measures is bounded and the integral differs from \(\int\log^+|Q/P|\,d\nu\) by \(m(P)-m(Q)\).
Since \(P,Q\) are monic of the same degree and \(P\ne Q\), \(P\) does not divide \(Q\).
Thus [C147 v290, (4)](Yin_C_G0147_v290.md#partners) gives
\[
                    m(W)\le m_0\log d-c\log(1/\mu)+O(1) .                \tag{6}
\]

For the lower bound, change the polynomial basis to \(e^2+o^2,eo,fh\) in the first case and \(e^2,o^2,h^2,eo,fh\) in the second.
The absolute determinants expressing the original columns in these bases are \(8\) and \(16(1+\lambda)\), respectively.
Indeed \(p^2=e^2+o^2+2eo,\ u^2=e^2+o^2-2eo,\ pu=e^2-o^2\), while
\[
         v^2=e^2+\lambda o^2+(1-\lambda)h^2-2fh,\qquad
         qv=e^2+\lambda o^2-(1+\lambda)h^2 .
\]
The rows of first rank increase in these bases have exactly the index set \(I\) displayed in the relevant line of (5).
The row of order zero first isolates the sole column with constant term one, and all later rank increases split by parity.
The absolute minor on these rows in the new basis is therefore \(D_o\) or \(D_o D_e\).

By the [Euler determinant expansion](../ledger/Yin_L_G0486_v1.md#minor), the first nonzero coefficient of \(W\) has modulus \(V(I)\) times the absolute minor on the same rows in the original columns.
Indeed any ordered set of \(k\) row indices giving a nonzero minor must be at least the successive rank indices component by component, so only \(I\) contributes at their least possible sum.
The determinant of powers of these indices gives \(V(I)\).
Thus \(W\ne0\) and \(m(W)\) is at least the logarithm of this coefficient modulus by the root formula after removing a power of \(z\).
Combining this with (6) proves (5).

<a id="examples"></a>
## Two ways to read the scale condition

First suppose \(g-\deg O\) and \(g-\deg O'\) are distinct, and write them in increasing order \(\alpha<\beta\).
For \(B_0=|\operatorname{lc}(O)\operatorname{lc}(O')|\) we have
\[
 \begin{aligned}
    (i_o,j_o,D_o)&=(\alpha,\beta,B_0),\\
    (i_e,j_e,D_e)&=(2\alpha,2\beta,B_0^2).
 \end{aligned}
\]
These follow by taking the leading terms in the two pairs, since \(e(0)=f(0)=1\).
In particular for \(\lambda=1\) we get \(B_0\alpha\beta(\beta-\alpha)\ll\mu^c d^3\).
For \(\lambda\ne1\) the corresponding bound is
\[
       (1+\lambda) B_0^3(\alpha\beta)^3(\beta-\alpha)^2
                  (2\beta-\alpha)|2\alpha-\beta|
                   \ll \mu^c d^{10}.
\]

Next suppose the two orders \(r,s\) in (1) differ, and replace \(U\) by \(U^\dagger\) if necessary so \(r<s\).
Then \(h=-o+H\), with \(o\) of order \(r\) and \(H\) of order \(s\).
Write \(b_0,b_1\) for the absolute leading Taylor coefficients of \(o,H\), respectively.
Since \(f-e\) has order \(r+s\) by the exchange, \(fh+eo\) first has coefficient of modulus \(b_1\) at order \(s\).
Also \(h^2-o^2\) first has coefficient of modulus \(2b_0b_1\) at order \(r+s\).
Consequently
\[
      (i_o,j_o,D_o)=(r,s,b_0b_1),\qquad
      (i_e,j_e,D_e)=(2r,r+s,2b_0^3b_1).
\]
In this case \(|\operatorname{lc}(R)|=2(1+\lambda)b_0 b_1\).
In particular for \(\lambda=1\),
\[
                         M r s(s-r)\ll\mu^c d^3 .                    \tag{7}
\]
The general determinant formulation in (5) also applies when all four initial orders \(g-\deg O,g-\deg O',r,s\) coincide.

The [Taylor contact result in C917 v96](Yin_C_G0917_v96.md#statement) already gives \(r,s=o(d)\) along a sequence with \(m(P),m(Q)\to0\).
Indeed \(P/Q\) and \(P/Q(-z)\) are integral germs with a surviving nontorsion zero of \(P\), and their first differences from one occur at \(r,s\) because \(E'-E\) has degree \(g-r-s\).
In that result take \(X=Y=1\), any auxiliary orders tending to infinity and weights \(1,-1\) on the two displayed numerator and denominator polynomials for each quotient.
The new bounds keep the coefficient minors appearing in (5) and a power of \(\mu\) in the separation of the orders.
For instance (7) gives \(s\ll_\epsilon\mu^{c/3}d\) when \(\epsilon s\le r\le(1-\epsilon)s\).
The estimates allow early or closely spaced orders, as in the [loss for a single minor](../ledger/Yin_L_G0486_v1.md#clustering).
They leave open the existence of nonproportional changes with both measures tending to zero on strict records.

## Assessment history

### Decision modulus

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:38 |
| status | proved |
| reason | I accept the common modulus and proper factor degree at every weight. With independent parts the unique relation and Taylor bounds retain information even when the changed trace shares roots with its reflection. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#question) | Nontrivial input, squared-root comparison and purpose of the height test. |
| statement | [Common degree](#statement) | The common modulus and factor degrees, the sharp loss at two, the unique relation for nonproportional parts and the quantitative determinant restrictions with their examples. |
| argument | [Factorization](#factorization) | Primitive products, parity, (3), divisibility, units and simultaneous normalization over the whole ring. |
| argument | [Boundary](#boundary) | Cubic identity, content, independence and both reductions. |
| argument | [Rank](#rank) | Independence of the two parity blocks, all values of the squared ratio and uniqueness in (4). |
| argument | [Scales](#scales) | Hypotheses, constants, both determinants, integrated estimates, pivot minors and the gap in (5)–(6). |
| argument | [Examples](#examples) | Both specializations, (7), coincident orders, the conditional sequence and limits of the comparison. |
| support | [Record setting](Yin_C_G0965_v1.md#exchange) | The strict record input, trace parity and rotation of the lift. |
| dependency | [Strict minima](Yin_C_G0933_v35.md#records) | Irreducibility by descent in degree for the small strict record comparison. |
| dependency | [Weight setting](Yin_C_G0965_v2.md#statement) | Monic integral traces, positive real weight and (2) for the first coefficient change. |
| dependency | [Weight bound](Yin_C_G0965_v2.md#height) | Squared roots, sign, first differing index and doubling of total measures. |
| dependency | [Coefficient estimate](Yin_C_G0345_v624.md#coefficient) | Equation (4) for monic degree \(d\) polynomials with multiplicities. |
| dependency | [Cyclotomic multiplier](Yin_C_G0965_v3.md#question) | Monic product and the trace degree of the auxiliary factor. |
| support | [Squared-root congruence](Yin_C_G0965_v3.md#degree) | The congruence at primes dividing \(a+b\) and its compatibility with equal reductions. |
| dependency | [Total measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, integrability, monomial invariance and root formula. |
| dependency | [Centered formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's lower bound after removing the initial monomial, including boundary zeros. |
| dependency | [Arbitrary partners](Yin_C_G0147_v290.md#partners) | Equation (4), absence of cancellation, absolute constants and direction of the quotient. |
| dependency | [Derivative estimate](Yin_C_G0345_v902.md#derivatives) | Equation (6) on the full circle for both lists with degree bound \(2d\). |
| dependency | [Euler expansion](../ledger/Yin_L_G0486_v1.md#minor) | Direct verification of the expansion for the unnormalized polynomial determinant and the least index sum. |
| support | [Clustering](../ledger/Yin_L_G0486_v1.md#clustering) | Single-minor example and the two powers of the degree parameter in the comparison. |
| dependency | [Taylor contact](Yin_C_G0917_v96.md#statement) | Both integral germs, weights, unweighted measure sum and surviving residue. |
| dependency | [Weighted degree](Yin_C_G0917_v96.md#costs) | Equation (3) at the first discrepancy with \(X=Y=1\) and \(V=2d\). |
| review | [R2579](../audits/reviews/Yin_R_G2579_v1.md#finding) | Isolated independent review of the factorization, rank, derivative estimates, examples and comparisons. |

## Current assessment

[Selected decision](#decision-modulus)
