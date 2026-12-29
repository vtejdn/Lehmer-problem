---
author: Yin
---

# Comparing a polynomial pair with its fibers at a prescribed order of contact

<a id="statement"></a>
## A test on a smaller circle over an arbitrary number field

On 29 December 2026 UTC I investigated [complete inverse images](../strategies/Yin_S_G0057.md#fibers) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [product space estimate of C345 v995](Yin_C_G0345_v995.md#contact) uses all conjugates of an algebraic unit over the rational numbers.
We allow any distinct nonzero algebraic targets, unrelated to one another or to the field of the map.
An equal number of exceptional indices at every point makes it possible to charge the analytic and arithmetic sizes of a short approximation only in proportion to this number.

Use [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and the [sum of root heights](Yin_C_G0975_v2.md#height) \(w\), counting multiplicities.
Fix a number field \(K\) containing all coefficients and targets.
Write \(\sum_f\) for the weighted sum over finite places, with \(|p|_v=1/p\) and weights \([K_v:\mathbb Q_p]/[K:\mathbb Q]\).
Use \(\mathbb E_\sigma\) over all complex embeddings, \(\nu\) for probability arclength, and natural logarithms.
At finite places use the coefficient maximum norm, also viewed as the Gauss absolute value in \(K(z)\).
These conventions give the product formula and do not require a degree bound on \(K\).

Take \(U,V\in K[z]\) linearly independent with \(U(0)=1\).
We allow common factors.
Write
\[
 b=\operatorname{ord}_0(V-V(0)U),\quad C_v=\max(\|U\|_v,\|V\|_v),
 \qquad\gamma=\sum_f\log C_v .
\]
Thus \(b\ge1,\ \gamma\ge0\).
Use the [joint height at depth \(s\)](Yin_C_G0975_v3.md#statement)
\[
 g_\sigma(z)=\max(|U^\sigma(z)|,|V^\sigma(z)|),\qquad
 H(s)=\gamma+\mathbb E_\sigma\int\log g_\sigma(e^{-s}z)\,d\nu(z)
               \qquad (s\ge0).
\]
It is nonnegative, bounded for each input, continuous and nonincreasing by [the circle comparison](Yin_C_G0345_v993.md#common), applied at each embedding after extracting any common factor and using the root formula for its contribution.
The integral at each embedding is itself nonnegative by the constant term of \(U\).

For \(n\ge2\) take distinct \(y_i\in K^\times\) such that \(P_i=U-y_i V\) has nonzero constant term for each \(i\).
Put
\[
 M=\frac1n\sum_i w(P_i),\qquad
 \tau=\frac{\log(2n)}n+\frac1n\sum_i h(y_i),\qquad
 \lambda=\sqrt{\tau/\log(2/\tau)},\qquad
 \epsilon=\lambda\log(2/\tau).
\]
We work with \(\tau\) below a sufficiently small absolute constant.

Take \(A,B\in K[z]\) with \(A(0)=1\) and \(AV-BU\ne0\).
Let \(J=\operatorname{ord}_0(AV-BU)\), \(\Lambda=\operatorname{supp}A\cup\operatorname{supp}B\), \(l=|\Lambda|\), and take \(L\ge\max(2,l)\).
Assume
\[
            J\ge1,\qquad 0\le j\le(1-1/L)J\quad(j\in\Lambda).
\]
Write \(H_0=h_{\rm coeff}(A,B)\) for the logarithmic projective height of all coefficients together.
For absolute \(c,C>0\), if \(l\lambda\le c\), then for every \(0<s\le\min(1/b,1/J)\)
\[
 \boxed{\quad H(s)\le M+C\lambda\left[
             H_0+l\left(M+\log\frac{2L}{\lambda}+
                           \log\frac1{Js}\right)\right].\quad}        \tag{1}
\]
In particular
\[
                     H(1/b)\le M+O(\lambda M+\epsilon).              \tag{2}
\]
To see this after (1), take \(A=1,\ B=V(0)\), \(L=2,\ J=b\).
We have \(H_0\le H(1/b)\) by the two constant terms and the finite maxima.
Absorb this term, using \(\lambda\log(2/\lambda)\ll\epsilon\).

<a id="places"></a>
## Deleting the same number at each place

For nonzero pairs put
\[
      d(p,q)=\frac{|\det(p,q)|}{\|p\|\|q\|}
\]
with maximum norm at the given place, as in [C975 v1](Yin_C_G0975_v1.md#statement).
At a finite place use \(p=(U,V)\) over the Gauss field and \(q_i=(y_i,1)\).
At an embedding use the corresponding pairs evaluated at \(e^{-s}z\) and under that embedding.
The values at the finitely many exceptional angles are immaterial.
Put \(\mathcal L_i=-\log d(p,q_i)\), with the place understood.
At an embedding use \(\mathbb E\) for the combined average over embeddings, angle and the \(n\) indices.
Thus
\[
 \mathcal L_i=\log\frac{g_\sigma\max(1,|\sigma y_i|)}{|P_i^\sigma|}
\]
there, with the polynomials evaluated on the indicated circle.
Taking the mean of the local identities and using [the height formula](Yin_C_G0975_v2.md#height) gives
\[
 H(s)+\frac1n\sum_i h(y_i)
  \le M+\mathbb E\mathcal L_i+\sum_f\frac1n\sum_i\mathcal L_i .       \tag{3}
\]
Indeed the only inequality is that the mean logarithm of each polynomial at depth \(s\) is at most that at depth zero, by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
There is equality at zero.

Take \(k=\lceil n\lambda\rceil\).
Then \(1\le k<n,\ \lambda\le k/n\le2\lambda\) when \(\tau\) is small, since \(\tau\ge\log(2n)/n\) gives \(n\lambda\to\infty\).
At each finite place, and separately at every embedding and angle, take \(E\) to be the \(k\) indices of smallest distance, using the original indices to order ties.
The contribution from outside \(E\) to the last two terms of (3) is at most \(O(\epsilon)\).
Also at depth zero the full contribution to those two terms is at least \(-O(\epsilon)\), giving
\[
                            M\le H(0)+O(\epsilon).                    \tag{4}
\]
To verify these assertions for an arbitrary list rather than a relative orbit, in the [ordered pair calculation](Yin_C_G0975_v1.md#discriminant) use the nonzero field element \(\prod_{i<j}(y_i-y_j)^2\).
The weighted sum of the ordered projective energies is now \(2(n-1)\sum_i h(y_i)\) by the product formula.
The [finite estimate (3)](Yin_C_G0975_v1.md#discriminant) and [infinite estimate (7)](Yin_C_G0975_v1.md#energy) there are local for any distinct list.
After division by \(n\) the resulting bound is \(O(\tau/\lambda)=O(\epsilon)\).
The same substitution works in the [upper estimate (8) for the full product](Yin_C_G0975_v1.md#upper) with \(r=\sqrt\tau,\ a=n\lambda\).
Its sign is reversed for \(\mathcal L_i\).
This gives (4) since the average target height is at most \(\tau\).

For the \(k\) remaining indices at a finite place use the [first coefficient minor as in C904 v290](Yin_C_G0904_v290.md#minor).
Write \(\Delta=[z^b](V-V(0)U)\).
The determinant of the columns at \(0,b\) is unchanged by replacing \(U\) with \(P_i\), and replacing \(V\) with \(P_i\) instead multiplies it by \(-y_i\).
Thus
\[
  0\le \mathcal L_i\le 2\log C_v-\log|\Delta|_v,\qquad
  \sum_f(2\log C_v-\log|\Delta|_v)
                   \le 2H(s)+\log 2+bs.                             \tag{5}
\]
For the last bound apply the product formula to \(\Delta\).
At an embedding the mean logarithm of \(V-V(0)U\) is at least \(\log|\sigma\Delta|-bs\).
It is at most \(\log 2\) plus twice the mean logarithm of \(g_\sigma\), by the bound on the constant terms.
This proves (5) without a size restriction on any coefficient.
Consequently the finite contribution on \(E\) after division by \(n\) is \(O(\lambda(1+H(s)))\) when \(bs\le1\).

<a id="derivatives"></a>
## Derivatives over the embeddings and targets

Write \(\partial=z\,d/dz,\ Z_i=P_i/U,\ H_*=H(s/4)\).
For \(s>0\) with \(Js\le1\) set
\[
             D_i=\max_{0\le j\le l}
                    \frac{|\partial^j Z_i|}{J^j |Z_i|}
\]
after taking the embedding and evaluating at depth \(s\).
We omit \(\sigma\) in expressions involving a single embedding when clear.
For an event \(E'\) of probability \(0<\beta\le1\) in the product of embeddings, angles and indices, we have
\[
 \mathbb E[\mathbf 1_{E'}\log D_i]\ll
     l\beta\left(\log\frac{2l(1+H_*)}{\beta}+\log\frac1{Js}\right).     \tag{6}
\]
To see this in the [derivative calculation of C345 v995, (10)](Yin_C_G0345_v995.md#local), replace its \(B_i\) by
\[
 B_{\sigma i}
   = 2\left(1+\int\log g_\sigma(e^{-s/4}z)\,d\nu(z)
                    +\log(1+|\sigma y_i|)\right)
                                     -\log|\sigma P_i(0)| .
\]
This is at least two by Jensen.
Its average over embeddings and indices is \(O(1+H_*)\).
Indeed the product formula gives
\[
  -\mathbb E_\sigma\log|\sigma P_i(0)|
      =\sum_f\log|P_i(0)|_v\le\gamma+h(y_i)
\]
and the average of \(\log(1+|\sigma y_i|)\) over the embeddings is at most \(\log 2+h(y_i)\).

Here are the details of the averaging.
At a depth in \([s/4,s/3]\) avoiding all zeros of \(U,P_i\) after embedding, \(B_{\sigma i}\) bounds both the angular integral of \(|\log|Z_i||\) and the sum of the depths of the interior zeros of \(U,P_i\) relative to this circle.
For the first bound write the absolute difference as twice the maximum minus the two logarithms.
For the second use Jensen and count multiplicities.
In both use \(\max(|U|,|P_i|)\le(1+|y_i|)g_\sigma\) in the embedded notation.
Thus the [annular calculation of C345 v993](Yin_C_G0345_v993.md#annulus) gives
\[
  \int_{3s/4}^{5s/4}\int
          |(\partial Z_i/Z_i)(e^{-x}z)|\,d\nu(z)\,dx\ll B_{\sigma i}.
\]
It bounds the zero-free part by the absolute boundary logarithm and the disk factors by the sum of depths, so common zeros only enlarge the available allowance.

In the coordinate \(z=e^{-w}\) at \(w_0=s-\mathrm i\theta\), take \(r_i\) to be the smaller of \(s/16\) and one quarter the distance to the lifts of the zeros of \(U,P_i\), taking infinite distance if there are none.
Let
\[
   T_i=1+s^{-1}\int_{|w-w_0|\le s/4}
                       |(\partial Z_i/Z_i)(e^{-w})|\,d{\rm area}(w).
\]
Every such point is counted over angles of measure \(O(s)\), so \(\mathbb E T_i\ll 1+H_*\).
For \(u>16\) the angles with \(s/r_i>u\) lie in intervals of length \(O(s/u)\) about the arguments of zeros at depths at least \(3s/4\).
There are \(O(B_{\sigma i}/s)\) such zeros, by their depths relative to the chosen circle.
Thus \(\Pr(s/r_i>u)\ll(1+H_*)/u\) for \(u\ge1\), also using the trivial bound for \(u\le16\).

The [disk estimate of C345 v993](Yin_C_G0345_v993.md#circle) gives
\[
           D_i\le \left(\frac{C_1 l}{Js}
                                  (s/r_i)^2 T_i\right)^l .
\]
Indeed on the disk of radius \(r_i\) the modulus of \(\partial Z_i/Z_i\) is at most \(O(sT_i/r_i^2)\) by the area mean bound on disks of radius \(r_i\).
Starting at one, iterate \(J^{-1}(\partial+\partial Z_i/Z_i)\), shrinking by \(r_i/l\) each time and applying Cauchy's estimate.
The outputs are the normalized derivatives divided by \(Z_i\).
Both \(T_i,s/r_i\) have tails bounded by \(C_2(1+H_*)/u\), using Markov's inequality for the former.
Integrating the smaller of \(\beta\) and \(C_2(1+H_*)e^{-v}\) over \(v\ge0\) bounds the expectation of either logarithm multiplied by \(\mathbf1_{E'}\).
These estimates give (6).

<a id="operator"></a>
## The contact coefficient as an algebraic number

Use the [operator from C345 v995](Yin_C_G0345_v995.md#threshold)
\[
                 W=U^{l+1}J^{-l}
                     \prod_{j\in\Lambda}(\partial-j)(AV/U),
\]
where the product denotes composition.
It is a polynomial over \(K\), since each application of the Euler derivative increases the required denominator power by at most one.
The operator kills \(B\), so use \((AV-BU)/U\) in its argument.
Since \(U(0)=1\) its first term is at degree \(J\), with coefficient
\[
                 [z^J](AV-BU)\prod_{j\in\Lambda}(1-j/J)\ne0.
\]
Write \(M_\sigma\) for the largest coefficient modulus in the embedded pair \(A,B\), \(M_v\) for the corresponding finite maximum and \(\gamma_0=\sum_f\log M_v\).
Then \(H_0=\mathbb E_\sigma\log M_\sigma+\gamma_0\).
At finite places \(|[z^J](AV-BU)|_v\le C_v M_v\).
At infinity the product of the rational factors is at least \(L^{-l}\).
Hence the product formula and Jensen give
\[
      \mathbb E\log |W|\ge -\gamma-\gamma_0-l\log L-1               \tag{7}
\]
at depth \(s\) with \(Js\le1\).

For an embedding, since the same operator kills \(A\), use \(-A Z_i/y_i\) in place of \(AV/U\).
After moving any monomial \(z^a\) of \(A\) outside, the normalized factors are \(J^{-1}\partial+(a-j)/J\) with \(|a-j|/J\le1\).
Thus at almost every angle
\[
 |W|\le 2^l L M_\sigma\,g_\sigma^l |P_i|D_i/|y_i|,\qquad
 X=\log\frac{2^l L M_\sigma\,g_\sigma^{l+1}}{|W|}.
\]
In this expression and the next calculation all coefficients and targets are viewed under the embedding.
Using \(|P_i|\le(1+|y_i|)g_\sigma\) gives
\[
 \mathcal L_i\le X_++\log D_i+\log^+(1/|y_i|),\qquad
 X_-\le\log 2+\log D_i+\log^+(1/|y_i|),                              \tag{8}
\]
where \(X_+,X_-\) are the nonnegative parts of \(X,-X\).
The mean of \(\log^+(1/|y_i|)\) is at most \(\tau\), since \(h(1/y_i)=h(y_i)\).
By (7),
\[
 \mathbb E X\le
    l\log 2+(l+1)\log L+1+H_0+(l+1)H(s)
\]
after dropping the nonpositive term \(-l\gamma\).
Apply (6) on the full product space to control \(X_-\).
Consequently
\[
   \mathbb E X_+ \ll H_0+l\left(H_*+\log(2L)+\log\frac1{Js}\right).
\]

<a id="iteration"></a>
## Passing to larger radii

For each embedding and angle \(X_+\) is independent of \(i\), so
\(\mathbb E[\mathbf1_E X_+]=(k/n)\mathbb E X_+\).
Apply (6) also on \(E\) with \(\beta=k/n\).
The last term in the first inequality of (8) can be charged on the whole space.
Inserting these bounds and (5) into (3), with the estimate outside \(E\), gives
\[
 H(s)\le M+C_3\lambda
     \left[H_0+l\left(H(s/4)+\log\frac{2L}{\lambda}
                        +\log\frac1{Js}\right)\right].               \tag{9}
\]
Here \(\tau\le\epsilon\ll\lambda\log(2/\lambda)\), \(l\le L\), and \(\log(1+H_*)\le H_*\).
Take \(c\) small enough that \(q=C_3 l\lambda\le1/2\).
At \(s/4^j\) the last logarithm increases by \(j\log4\), and the remainder is at most \(q^j H(0)\), tending to zero for each fixed input.
Summing the geometric series and its first moment proves (1).

This estimate still requires a prescribed order of contact or a pair with sparse enough support for the operator.
It gives no bound on a selected factor inside a fiber.

## Assessment history

### Decision contacts

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:20 |
| status | proved |
| reason | I accept the bounds at a prescribed order of contact and at the first minor. The same exceptional proportion at every angle and every place controls both the cost of the new coefficient and that of the finite minors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C975 v4 statement](#statement) | All quantifiers, common factors, radial means, (1) and the specialization to (2). |
| argument | [C975 v4 places](#places) | Local identities, arbitrary lists, both product estimates, fixed deletion count and (3)–(5). |
| argument | [C975 v4 derivatives](#derivatives) | Constants over embeddings, annulus, disks and every event in (6). |
| argument | [C975 v4 operator](#operator) | Polynomiality, first coefficient, both substitutions, finite and infinite costs in (7)–(8). |
| argument | [C975 v4 iteration](#iteration) | Conditional proportion, (9), uniform constants, convergence and scope. |
| dependency | [Absolute height](../audits/literature/BGH21/Yin_U001.md#normalization) | Preprint v5, §2, p. 4, local absolute values and weights over any containing field. |
| dependency | [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2), centered formula after removing initial powers and treatment of boundary zeros. |
| dependency | [C975 v1 statement](Yin_C_G0975_v1.md#statement) | Projective normalization, targets in valued extensions and the role of the relative orbit. |
| dependency | [C975 v1 discriminant](Yin_C_G0975_v1.md#discriminant) | Ordered pairs, finite estimate (3) and Vandermonde lower bound with arbitrary distinct points. |
| dependency | [C975 v1 energy](Yin_C_G0975_v1.md#energy) | Circle regularization, signed energy, positive part and local (7) for a list. |
| dependency | [C975 v1 upper bound](Yin_C_G0975_v1.md#upper) | Full product (8), parameter choice and direction of the estimate at zero. |
| dependency | [C975 v2 heights](Yin_C_G0975_v2.md#height) | Formula (2) for actual degrees, constants and multiplicities over a splitting field. |
| dependency | [C975 v3 statement](Yin_C_G0975_v3.md#statement) | Joint height at variable radius and projective coefficient height only. |
| dependency | [C345 v993 means](Yin_C_G0345_v993.md#common) | Phase integral and radial monotonicity after extracting common factors. |
| dependency | [C345 v993 annulus](Yin_C_G0345_v993.md#annulus) | Boundary data, kernel and disk factors in (9)–(10) before summing over indices. |
| dependency | [C345 v993 disks](Yin_C_G0345_v993.md#circle) | Lifts, area averages and derivative bounds in (11)–(12) for one index. |
| dependency | [C345 v995 statement](Yin_C_G0345_v995.md#statement) | Comparison with the original algebraic unit and its full list of conjugates. |
| dependency | [C345 v995 product space](Yin_C_G0345_v995.md#local) | Event bound (10) with the new average over embeddings and targets. |
| dependency | [C345 v995 contact](Yin_C_G0345_v995.md#contact) | Comparison of the index-independent term and the iteration in (12)–(14). |
| dependency | [C345 v995 operator](Yin_C_G0345_v995.md#threshold) | Support annihilation, leading term and expansion after moving a monomial outside. |
| dependency | [C904 v290 minor](Yin_C_G0904_v290.md#minor) | First nonzero minor argument in (10), adapted to both row replacements. |
| review | [R2647](../audits/reviews/Yin_R_G2647_v1.md#finding) | Isolated independent review of the full product estimate, the finite losses, the derivatives, the contact coefficient and iteration. |

## Current assessment

[Selected decision](#decision-contacts)
