---
author: Yin
---

# A restriction on the symmetric representatives of periodic power traces

<a id="origin"></a>
## Which choices could keep the two conjugate measures bounded?

On 30 December 2026 UTC I investigated the [pencil from a periodic sequence](Yin_C_G0992_v1.md#statement) as the responsible research agent for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I use the method of [controlling cancellation by three logarithmic derivatives](Yin_C_G0979_v10.md#loss).
I give the required argument here for the two conjugate polynomials, including the treatment of common zeros and the choices of representatives.
The main issue is that deleting common factors can erase much of a grid on which a derivative has a large integer product.
The orders at the erased points impose simultaneous linear equations on the representatives.

<a id="statement"></a>
## The grid and the number of choices

Write \(\nu\) for probability arclength on the unit circle \(\mathbb T\).
Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
      m(F)=\int_{\mathbb T}\log|F|\,d\nu
          =\log|a|+\sum_j \log^+|\gamma_j|,
       \qquad F=a\prod_j(X-\gamma_j).
\]
Here \(a\ne0\), the roots are listed with multiplicity and \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).
Use \(m(F/G)=m(F)-m(G)\) for nonzero rational functions.

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(d=2g\ge2\) with \(P(0)=1\) and \(\mu=m(P)>0\).
Put \(t_j=\sum_{P(\alpha)=0}\alpha^j\) for all integers \(j\).
Let \(D>2d\) be an integer and \(T\ge1\) a period of these traces modulo \(D\).
Choose integers \(r_j\) with
\[
             r_{j+T}=r_j=r_{-j},\qquad r_0=d,\qquad
             r_j\equiv t_j\pmod D .
\]
Put \(\partial=X\,d/dX\), \(n=d+T\) and
\[
\begin{aligned}
 H&=1-X^T, & W&=\partial P-gP,\\
 Y&=-g(1+X^T)-\sum_{j=1}^{T-1}r_jX^j, &
 L&=(HW-PY)/D,\\
 A&=PH, & B_\pm&=A\pm iL,\\
 b&=m(B_+)=m(B_-), &
 \mathcal J&=A\partial L-L\partial A .
\end{aligned}                                                       \tag{1}
\]
The polynomials \(L,\mathcal J\) are nonzero and integral.
For \(\xi^T=1\) put \(q_\xi=\operatorname{ord}_\xi\mathcal J\) and set
\[
       Q=\sum_{\xi^T=1}q_\xi,\qquad
       t=\#\{\xi:\xi^T=1,\ Y(\xi)=0\}.
\]
Then \(2t\le Q\le2n\).
For all sufficiently small \(\mu>0\), put \(x=\log(1/\mu)\).
There is an absolute constant \(C\) such that
\[
       \boxed{\quad \frac{x}{24}
        \le 2b+C+\frac{Q+t}{T}\log T .\quad}                        \tag{2}
\]
In particular, when \(Y\) has no zero on this grid, \(b\ge x/48-C/2\).

For each of the \(\lfloor T/2\rfloor\) orbits of nonzero residues under \(j\mapsto-j\) modulo \(T\), offer any finite set of at least two distinct integer choices in the required congruence class.
The sets and their sizes may vary independently with the input and the orbit.
Among all resulting sequences the fraction satisfying \(b\le x/96\) is at most
\[
                  \exp\left(-c\,\frac{Tx}{\log T}\right)             \tag{3}
\]
for an absolute \(c>0\) and all sufficiently small \(\mu>0\).
Neither assertion requires the least period, bounded representatives, restrictions on the degrees of powers or any prescribed factorization of \(D\).
The estimate permits individual exceptional choices.

<a id="period"></a>
## The surviving poles and the size of the period

Inversion permutes the roots of \(P\).
The identity \(P(X)=\prod_\alpha (1-\alpha X)\) gives \(W/P=-g-\sum_{j\ge1}t_jX^j\), so all traces are integral, with \(t_{-j}=t_j\).
The recurrence with characteristic polynomial \(P\) acts invertibly on the \(d\) successive traces modulo \(D\) since the constant and leading coefficients are one.
This gives a period by finiteness.
The symmetry of the traces permits all the choices in the statement.
Since \(r_T=2g\), we have \(Y/H=-g-\sum_{j\ge1}r_jX^j\).
Consequently
\[
           \frac{L}{A}=\sum_{j\ge1}\frac{r_j-t_j}{D}X^j
                       \in X\mathbb Z[[X]].
\]
Multiplication by \(A\) proves \(L\in\mathbb Z[X]\).
It has degree less than \(n\), since the top coefficients of \(HW\) and \(PY\) agree.
Thus \(A,B_+,B_-\) have degree \(n\), constant one and leading coefficient \(-1\).
Conjugating coefficients preserves the measure.

No root \(\alpha\) of \(P\) is torsion by irreducibility and \(\mu>0\).
The identity
\[
              D L(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0             \tag{4}
\]
holds at each such simple root.
In particular \(L/A\) is nonconstant and its simple poles of infinite multiplicative order are exactly those roots.
We have \(\mathcal J=A^2\partial(L/A)\ne0\) of degree at most \(2n\).
The product of \(L(\alpha)\) over the roots is a nonzero integer, as the determinant of multiplication by \(L\) on \(\mathbb Z[X]/(P)\).
Take absolute values in (4), multiply over the roots and use \(\prod_\alpha|\alpha|=1\).
The product of the absolute derivatives is \(\Delta=|\operatorname{disc}P|\) by the root formula for the discriminant.
It follows that
\[
      D^d\le 2^d e^{T\mu}\Delta,\qquad
      \frac{T\mu}{d}\ge \log\frac{D}{2d}+\log d-\frac{\log\Delta}{d}.
\]
By [C933 v233, (1)](Yin_C_G0933_v233.md#statement), the last two terms together are \(\gg\mu^{-1/3}x\) for the stated monic irreducible unit.
Hence \(T\to\infty\) uniformly as \(\mu\to0^+\) and \(n\le2T\) for all sufficiently small \(\mu\).

<a id="loss"></a>
## The derivative and the two conjugate polynomials

Consider the joint height
\[
             h=\int_{\mathbb T}\log\max(|A|,|L|)\,d\nu .
\]
Apply [C147 v304, (2)](Yin_C_G0147_v304.md#models) to \(L/A\) with the identity matrix and these integer polynomials.
The denominator has \(m(A)=\mu\le1\) and the polynomial of simple nontorsion poles is \(P\) by (4).
We get \(\mu\gg e^{-24h}\), hence \(h\ge x/24-O(1)\).

For a rational function \(Z\) write \(\partial\log Z=(\partial Z)/Z\).
For a quotient of two complex polynomials of degree at most \(n\), both with constant one, we have
\[
    \int_{\mathbb T}\log^+\left|\frac{\partial\log Z}{n}\right|
                              \,d\nu\ll 1 .                           \tag{5}
\]
Here is the [grouping in C917 v94, (7)](Yin_C_G0917_v94.md#green) in this setting.
Each root \(\gamma\) contributes \(z/(z-\gamma)\) with sign determined by its row.
For \(|\gamma|\le1\) this equals the conjugate of \(1/(1-\overline\gamma z)\) on the circle.
For \(|\gamma|>1\) it equals \(1-1/(1-z/\gamma)\).
Use the four groups by sign and radial range, and combine the constants from the exterior roots.
After division by \(n\), the absolute value of the derivative in (5) is bounded by the sum of the moduli of at most five rational functions \(Z_j\) with nonnegative real part in the open disk.
For the constant group take its absolute value.
Each \(Z_j(0)\) lies in \([0,2]\).
The positive logarithm is bounded by \(\sum_j\log(1+|Z_j|)\), and \(1+|Z_j|\le 2|1+Z_j|\).
As \(1+Z_j\) has neither zero nor pole in the open disk, the mean of its logarithmic modulus is \(\log(1+Z_j(0))\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), also for poles on the boundary.
This proves (5).

Set \(R=B_+/A\), so \(2-R=B_-/A\).
We have
\[
    f=\partial\log R=\frac{i\mathcal J}{A B_+},\qquad
    f_1=\partial\log(B_+/B_-)=\frac{2f}{2-R},\qquad
    f_2=\partial\log(B_-/A)=\frac{-Rf}{2-R}.
\]
These functions are nonzero and the pointwise comparisons below hold almost everywhere.
Since \(L=(B_+-A)/i\), we get
\[
\begin{aligned}
 h &\le \log 2+b+\int_{\mathbb T}\log^+
                    \frac{\max(1,|R|)}{|2-R|}\,d\nu ,\\
 \log^+\frac{\max(1,|R|)}{|2-R|}
   &\le \sum_{j=1}^2\log^+|f_j/n|+\log^-|f/n|,
\end{aligned}
\]
where \(\log^-y=\max(0,-\log y)\) for \(y>0\).
The last term has integral \(\log n-m(f)+\int\log^+|f/n|\,d\nu\).
Use (5) for all three quotients and \(m(f)=m(\mathcal J)-\mu-b\) to conclude
\[
              \frac{x}{24}\le 2b+\log n-m(\mathcal J)+O(1).          \tag{6}
\]

<a id="grid"></a>
## Accounting for lost points of the grid

At \(\xi^T=1\) we have
\[
           \mathcal J(\xi)=T P(\xi)L(\xi),\qquad
           D L(\xi)=-P(\xi)Y(\xi).
\]
Call a point active if \(Y(\xi)\ne0\).
Thus the inactive points are exactly those with \(q_\xi>0\).
There \(X-\xi\) divides both \(A\) and \(L\), so its square divides the alternating derivative \(\mathcal J\) by the product rule.
This proves \(2t\le Q\le2n\).

Put
\[
          S=\prod_{\xi^T=1}(X-\xi)^{q_\xi},\qquad
          J_0=\mathcal J/S .
\]
The order \(q_\xi\) is constant on the primitive roots of any given order by [cyclotomic irreducibility, Mil22, Theorem 5.10](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
Consequently \(S\) is a product of monic integral cyclotomic polynomials, \(J_0\) is integral by monic division and \(m(J_0)=m(\mathcal J)\).
Products of values of an integer polynomial over a union of such primitive root sets are integers by the same multiplication determinant as in (4), now with the monic product for that union.
The absolute product of \(\mathcal J\) over the active points is therefore at least \(T^{T-t}\).

For a full set \(E\) of primitive roots of one inactive order,
\[
       \prod_{\xi\in E}\prod_{\substack{\eta^T=1\\\eta\ne\xi}}
                                    |\xi-\eta|=T^{|E|}
\]
by differentiation of \(X^T-1\).
The factors with \(\eta\in E\) have product equal to the absolute discriminant of the corresponding cyclotomic polynomial, at least one.
The factors with \(\eta\) in other inactive sets have product at least one by the multiplication determinant above.
Removing these two groups gives an upper bound \(T^{|E|}\) on the product with \(\eta\) active.
Raising to the common order on \(E\) and multiplying over the inactive orders gives
\[
                  \prod_{\eta\ {\rm active}}|S(\eta)|\le T^Q .
\]
At the inactive points the absolute product of \(J_0\) is at least one since \(J_0\) is integral and has no zero there.
Combining the two parts and using the factorization of \(J_0\) gives
\[
          T^{T-t-Q}\le\prod_{\xi^T=1}|J_0(\xi)|
                     \le 2^{2n}\exp(Tm(\mathcal J)).
\]
Indeed each root \(\gamma\) gives \(|1-\gamma^T|\le2\max(1,|\gamma|)^T\) and the leading coefficient occurs \(T\) times.
Substitution in (6) proves (2) since \(n\le2T\).

<a id="rank"></a>
## Independent conditions from the Taylor coefficients

Fix the list of orders \(q_\xi\) of an actual choice.
The conditions \(\operatorname{ord}_\xi\mathcal J\ge q_\xi\) are affine linear in the \(\lfloor T/2\rfloor\) complex variables obtained by freeing the independent representatives.
Every variation \(Z\) of \(Y\) has zero constant, degree at most \(T-1\) and satisfies \(X^T Z(1/X)=Z(X)\).
Conversely all such \(Z\) occur.
The variation of \(\mathcal J\) is
\[
                        -\frac{A^2}{D}\partial(Z/H).
\]
At a point where an order \(q\ge2\) is imposed, \(A,H\) have simple zeros and the point is nonzero.
A simple pole of \(Z/H\) would give order zero in this display.
For \(Z/H\) analytic there, its derivative has order at least \(q-2\) exactly when its Taylor coefficients of degrees \(1,\ldots,q-2\) vanish.
Thus the homogeneous condition is
\[
             Z\equiv c_\xi H\pmod{(X-\xi)^q}
                       \quad\text{for some } c_\xi\in\mathbb C .       \tag{7}
\]

Choose \(q'_\xi\le q_\xi\) constant on the pairs \(\xi,\xi^{-1}\), each positive entry at least two, with
\[
               \tfrac12\min(Q,T)\le Q'=\sum_\xi q'_\xi\le T-1 .
\]
This is possible for \(T\ge8\).
The original orders are stable under inversion, so start at zero and fill each orbit to its prescribed order, first assigning two and then increasing by units simultaneously on the orbit.
Each increment of the sum is at most four.
Stop before the first increment exceeding the available capacity \(T-1\), if any, in which case \(Q'\ge T-4\).

First ignore symmetry on the polynomials of degree at most \(T-1\) with zero constant.
Their Taylor data at the indicated points through degree \(q'_\xi-1\) fill the whole space of dimension \(Q'\).
Indeed the kernel consists of the multiples of \(X\prod_\xi(X-\xi)^{q'_\xi}\) in this space and has dimension \(T-1-Q'\).
The involution \(Z\mapsto X^TZ(1/X)\) acts on the data since it preserves the orders after exchanging inverse points.
Averaging a preimage with its image under the involution gives a symmetric preimage of any fixed data.

At a pair of distinct inverse points with common positive order \(q'\), the fixed data have dimension \(q'\) since one list determines the other.
Condition (7) for this truncated order leaves at most one dimension, hence costs at least \(q'-1\ge q'/2\).
At a point equal to its inverse the involution on the list is triangular with diagonal \((-1)^j\) in degrees \(0\le j<q'\), since \(\xi^T=1\) and the derivative of inversion is \(-1\) there.
Its fixed dimension is \(\lceil q'/2\rceil\) since it is an involution over \(\mathbb C\).
The class of \(H\) is nonzero and changes sign under the involution, so (7) leaves only zero in the fixed space there.
Adding over orbits, the original affine conditions have rank at least \(Q'/4\), hence at least \(\min(Q,T)/8\).

<a id="count"></a>
## Counting the exceptional choices

For \(b\le x/96\) and \(x\) large, (2) and \(t\le Q/2\) give \(Q\gg Tx/\log T\).
Since \(Q\le2n\le4T\), the rank is also \(\gg Tx/\log T\).
For a fixed list of orders select a nonsingular minor of size the rank.
Once the variables outside its columns are chosen, at most one value of each remaining variable is possible.
As each of their sets has size at least two, the fraction for this list is at most two raised to the negative rank.

There are at most \((2n+1)^{\tau(T)}\) possible lists by constancy on each primitive order, where \(\tau(T)\le2\sqrt T\) counts positive divisors by pairing them.
The logarithm of this bound is \(O(\sqrt T\log T)=o(Tx/\log T)\) uniformly as \(\mu\to0^+\).
Summing over the lists proves (3).
In particular the bound applies when each symmetric choice is one of the nearest representative and its two neighbors at distance \(D\), with one nearest representative selected at a tie.
It gives no lower bound for the minimum of \(b\) over that set beyond bounds obtained separately for individual choices.

## Assessment history

### Decision rank-of-the-grid-conditions

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:01 |
| status | proved |
| reason | I adopt (2) and (3) after R2830. I checked the norm after removing all the grid zeros, the orders above two in (7), the fixed subspaces at both real roots and the count with different choice sets. The historical review R1647 records an earlier input for C917 v94. Its decision specifies the two qualifications added to the introduction. The grouping in (5) here has its own proof and independent check. The uniform estimate leaves the exceptional choices unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C992 v2](#statement) | A lower bound for each pencil and a bound on the fraction of lifts with small conjugate measures. |
| argument | [Period](#period) | Integrality and the original degree compared with the period. |
| argument | [Derivative](#loss) | Joint height and comparison with the two conjugate polynomials. |
| argument | [Grid](#grid) | Products of the remaining values after division with multiplicities. |
| argument | [Taylor data](#rank) | Linear conditions on inverse pairs and on the two possible fixed points. |
| argument | [Choices](#count) | Counting all multiplicity lists and choices in their affine solution sets. |
| dependency | [C933 v233](Yin_C_G0933_v233.md#statement) | Discriminant bound for monic irreducible units with no restriction on the power degrees. |
| dependency | [C147 v304](Yin_C_G0147_v304.md#models) | Height of a pair with a prescribed polynomial of simple nontorsion poles. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure and the root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Boundary means for rational functions. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Constancy of orders on primitive roots. |
| support | [C992 v1](Yin_C_G0992_v1.md#statement) | Trace representatives and the pencil. |
| support | [C979 v10](Yin_C_G0979_v10.md#loss) | Derivative comparison adapted to conjugate entries. |
| support | [C917 v94](Yin_C_G0917_v94.md#green) | Grouping rederived in (5). |
| support | [C917 v94](Yin_C_G0917_v94.md#decision-original-germ) | Scope of the introductory qualifications. |
| support | [R1647](../audits/reviews/Yin_R_G1647_v1.md#finding) | Earlier input and the qualifications on lines 68 and 69. |
| support | [R2817](../audits/reviews/Yin_R_G2817_v1.md#finding) | Independent check of the discriminant input. |
| support | [R2547](../audits/reviews/Yin_R_G2547_v1.md#finding) | Independent check of the pole estimate. |
| review | [R2830](../audits/reviews/Yin_R_G2830_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-rank-of-the-grid-conditions)
