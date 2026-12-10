---
author: Yin
---

# Opposite signs at a moving doubling frequency on two signs of a Salem unit

## Inputs

The [Salem family and its circle roots](Yin_C_G0905_v2.md#family) give the irreducible polynomials and their positive limiting logarithmic measure.
The [positive-sign doubling resultant](Yin_C_G0905_v2.md#signed-resultant) includes the unit norm of \(f\), and the [power-order calculation](Yin_C_G0909_v2.md#primitive-salem) gives the norm at \(\Phi_{12}\) and the bounds on the indices at two and three.
The [circle phase equation](Yin_C_G0905_v2.md#phase-grid) supplies the sampling grid for this same family.
The [finite-band Frobenius estimate](Yin_C_G0909_v1.md#finite-band) specifies the reflection, weights and normalization of a single mixed term.

<a id="sign-data"></a>
## What the two signs share

Let \(h\ge0\), \(n=60h+8\), \(d=n+2\), and set
\[
 f(X)=X^3-X-1,\qquad g(X)=1-X^2-X^3,\qquad
 P_n(X)=\frac{X^nf(X)-g(X)}{X-1}.
\]
Write \(\beta_n>1\) for the unique exterior root and \(\theta>1\) for the real root of \(f\).
The two units \(\beta_n,-\beta_n\) have respective monic irreducible reciprocal polynomials \(P_+(X)=P_n(X)\) and \(P_-(X)=P_n(-X)\), since \(d\) is even.
Their common logarithmic Mahler measure is \(m_n=\log\beta_n\to\log\theta>0\).
If the roots of \(P_+\) are \(\alpha_i\), those of \(P_-\) are \(-\alpha_i\).
Their unique roots of greatest modulus are \(\beta_n\) and \(-\beta_n\), respectively, so the two conjugate sets are distinct.
Every positive power preserves degree on each list.
Indeed a root-of-unity quotient of two different conjugates would remain such a quotient after sending its numerator to the root of greatest modulus.
The denominator would then be a second conjugate with the same modulus.

For either polynomial \(P\) with roots \(z_i\), write \(D_r(P)=\prod_iP(z_i^r)\), \(u(z)=z/\max(1,|z|)^2\), and \(b_k(P)=\sum_i u(z_i)^k\).
All \(b_k\) are real by conjugation.
For every \(k\ge1\),
\[
 b_k(P_-)=(-1)^k b_k(P_+),\qquad |b_k(P_-)|^2=|b_k(P_+)|^2.                         \tag{1}
\]
Every rotated self-distance \(|\alpha_i-\xi\alpha_j|\), for \(|\xi|=1\), also has the same value on the two lists in the matching positions.
The order index of every power \(a\ge1\) agrees for the two signs, since \(\mathbb Z[-\beta_n]=\mathbb Z[\beta_n]\) and \(\mathbb Z[(-\beta_n)^a]=\mathbb Z[\beta_n^a]\).
In particular the indices at two and three stay bounded along this family.
For every odd integer \(r\ge1\), all mixed distances \(|\alpha_i^r-\alpha_j|\) and their modulus-normalized versions agree in the matching positions, as do \(D_r\) and each product \(b_kb_{rk}\).
This follows from \((-\alpha_i)^r=-\alpha_i^r\).
At a doubling, (1) gives \(b_k(P_-)b_{2k}(P_-)=(-1)^k b_k(P_+)b_{2k}(P_+)\).

<a id="two-resultants"></a>
## The two complete doubling resultants

For every \(h\ge0\),
\[
 D_2(P_+)=2^d(n-7)^2,\qquad D_2(P_-)=2^d.                                             \tag{2}
\]
The first formula is the positive-sign doubling calculation in the inputs.
For the second, direct multiplication gives
\[
 g(X)^2 f(-X^2)-g(-X^2)f(X)^2=-2\Phi_{12}(X)\Phi_{30}(X).
\]
Here \(\Phi_{12}=X^4-X^2+1\) and \(\Phi_{30}=X^8+X^7-X^5-X^4-X^3+X+1\).
At each root \(\alpha\) of \(P_n\), we have \(\alpha^n=g(\alpha)/f(\alpha)\).
Since \(n\) is even, substitution in \(P_n(-\alpha^2)\) gives
\[
 P_n(-\alpha^2)=\frac{2\Phi_{12}(\alpha)\Phi_{30}(\alpha)}
                         {(\alpha^2+1)f(\alpha)^2}.                                   \tag{3}
\]
The denominators are nonzero because \(f,g\) have no common root and \(\alpha\) is nontorsion.

The absolute norms of \(f(\alpha)\) and \(\Phi_{12}(\alpha)\) are respectively \(1\) and \(9\) by the input evaluations.
For a primitive fourth root \(z\), \(z^n=1\) gives \(P_n(z)=2z^2+3z+2=3z\), so the absolute norm of \(\alpha^2+1\) is \(9\).
For a primitive thirtieth root \(z\) we have \(P_n(z)=P_8(z)\).
Reducing \(P_8\) modulo \(\Phi_{30}\) gives \(R=-X^4-2X^3-X^2+X+1\), and
\[
 R(X)(X^4-X^3+X^2-X)=1-\Phi_{30}(X).
\]
Thus \(P_n(z)\) is a unit, and the absolute norm of \(\Phi_{30}(\alpha)\) is \(1\).
Taking the product of (3) over the original roots gives the stated absolute value, since \(P_-((-\alpha)^2)=P_n(-\alpha^2)\).
The polynomial \(P_+\) is positive on the real line outside \([\beta_n^{-1},\beta_n]\), which contains neither of its squared real roots.
For \(P_-\), both squared real roots lie on the positive axis, on which \(P_-\) is positive.
The nonreal conjugate pairs contribute positive absolute squares in each resultant, proving the signs in (2).
The normalized logarithms \(d^{-1}\log|D_2|\) therefore both tend to \(\log2\), with exact difference \(2\log(n-7)/d\).

<a id="moving-mode"></a>
## The reflected moments at \(k=n-1\)

Set \(k=n-1=d-3\), an odd integer, and let \(H(z)=g(z)/f(z)\).
For a unit-circle root \(z\) of \(P_n\), the identity \(z^n=H(z)\) gives \(u(z)^{jk}=z^{-j}H(z)^j\) for every fixed \(j\ge1\).
The other two roots contribute at most two in absolute value after reflection.
Let \(\mu\) be uniform probability on the unit circle.
Then
\[
 b_{jk}(P_+)=d\,c_j+O_j(1),\qquad
 c_j=\int_{|z|=1} z^{-j}H(z)^j\,d\mu(z)=[z^j]H(z)^j.                                \tag{4}
\]
Here the coefficient is taken in the Laurent expansion on an annulus containing the unit circle.
To verify the sampling error, write \(H(e^{it})=e^{i\psi(t)}\) with \(\psi(0)=0\) and \(\psi(t)+t\) bounded and periodic.
For sufficiently large \(n\), the phase grid for \((X-1)P_n\) has \(n+1\) points \(t_l\) satisfying \(nt_l-\psi(t_l)=2\pi l\) over one period.
Hence \(t_l=2\pi l/(n+1)+O(1/n)\) uniformly.
The functions \(z^{-j}H(z)^j\) are smooth on the circle for fixed \(j\), so the sum differs by \(O_j(1)\) from \((n+1)c_j\).
Removing the root \(1\), adding the two exceptional reflected terms and replacing \(n+1\) by \(d=n+2\) cost \(O_j(1)\).

The poles of \(H\) are the three simple roots of \(f\), with only \(\theta\) exterior to the unit circle.
Write
\[
 A=\frac{g(\theta)}{f'(\theta)},\qquad
 B=\frac{g'(\theta)}{f'(\theta)}
        -\frac{g(\theta)f''(\theta)}{2f'(\theta)^2},
 \qquad H(z)=\frac{A}{z-\theta}+B+O(z-\theta).
\]
In a partial fraction decomposition of \(H^j\), the interior poles give only negative Laurent powers on the circle, and the polynomial part is constant.
Consequently the only terms contributing to (4) for \(j=1,2\) are \(A/(z-\theta)\), or \(A^2/(z-\theta)^2+2AB/(z-\theta)\), respectively.
Expansion in \(z/\theta\) gives
\[
 \begin{split}
 c_1&=-A/\theta^2=\frac{9+3\theta-2\theta^2}{23}>0,\\
 c_2&=3A^2/\theta^4-2AB/\theta^3
       =\frac{465+132\theta-433\theta^2}{529}<0 .
 \end{split}                                                                        \tag{5}
\]
The polynomial reductions use \(\theta^3=\theta+1\).
For example \(A=-(7\theta^2+\theta+3)/23\) and \(B=(-6\theta^2+\theta-18)/23\).
The rational enclosure \(132/100<\theta<133/100\), obtained by evaluating \(f\), certifies both signs in (5).

The odd tripling product can also be evaluated at this same frequency.
Let \(C=(g''(\theta)/2-3\theta B-A)/f'(\theta)\), the coefficient of \(z-\theta\) in \(H(z)\).
The three exterior principal parts of \(H^3\) have coefficients \(A^3,3A^2B,3A^2C+3AB^2\) in descending pole order.
Extracting the coefficient of \(z^3\) gives
\[
 c_3=-10A^3/\theta^6+12A^2B/\theta^5-(3A^2C+3AB^2)/\theta^4
     =\frac{22525+17981\theta-27704\theta^2}{12167}<0 .
\]
The same rational enclosure verifies this last sign.
Thus \(d^{-2}b_kb_{3k}\to c_1c_3<0\) for both polynomials, while \(d^{-2}b_kb_{2k}\) tends to \(c_1c_2\) for \(P_+\) and \(-c_1c_2\) for \(P_-\).

<a id="weighted-term"></a>
## Contribution at bandwidth \(2d\)

At \(N=2d\) the finite-band sum \(T_{p,N}(P)\) gives the frequency \(k\) the term \(d^{-1}w_{k,N}b_k(P)b_{pk}(P)\).
The substitution \(t=r^d\) in the defining weight gives
\[
 d w_{k,2d}
   =\int_0^1\frac{t^{k/d-1}-t^{\,3-k/d}}{(1+t^2)^2}\,dt
   =\int_0^1\frac{1-t^2}{(1+t^2)^2}\,dt+O(d^{-1})
   =\frac12+O(d^{-1}).
\]
The error follows from \(k/d=1-3/d\) and the integrable majorant \(2t^{-1/2}|\log t|\) for the exponent derivatives when \(d\ge10\).
Combining (1), (4) and (5), the limits of this one term for \(p=2\) are \(c_1c_2/2\) and \(-c_1c_2/2\), respectively, with
\[
 c_1c_2/2\ \simeq\ -0.04667217937.
\]
Every rotation self-energy and every odd-power mixed observable above agrees exactly along the pair, and the complete doubling norms agree at the normalized limiting scale in (2).
These data therefore allow both signs for the specified moving doubling term on genuine reciprocal, degree-preserving orbits.
The single frequency comparison uses the same two inputs on which \(m_n\to\log\theta>0\).
A strict-record sequence with \(m_n\to0\), and the sign of a complete sum of doubling terms, require further estimates.

## Assessment history

### Decision signed-salem-mode

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:42 |
| status | proved |
| reason | The two complete norms and the opposite limits of the moving doubling term passed independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shared data](#sign-data) | The two signs of a primitive Salem number. |
| argument | [Exact doubling resultants](#two-resultants) | Unit norms on the stated progression. |
| argument | [Moment asymptotics](#moving-mode) | Three Laurent coefficients at the moving frequency. |
| argument | [Weighted term](#weighted-term) | Nonzero opposite limits for the single doubling term. |
| dependency | [Salem family](Yin_C_G0905_v2.md#family) | Irreducibility, root locations and limiting measure. |
| dependency | [Integral norms](Yin_C_G0909_v2.md#primitive-salem) | Power indices and cyclotomic evaluations. |
| dependency | [Finite weights](Yin_C_G0909_v1.md#finite-band) | Definition and normalization of the mixed term. |
| review | [Independent examination](../audits/reviews/Yin_R_G1127_v1.md#finding) | The complete sign comparison and its limits. |

## Current assessment

[Selected decision](#decision-signed-salem-mode)
