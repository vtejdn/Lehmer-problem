---
author: Yin
---

# The first differing coefficient and the largest signed count on a circular arc

<a id="question"></a>
## How much angular discrepancy must a dyadic pair have?

On 29 December 2026 UTC in draft D167 I investigated this question for Sheng Yin as a delegate in [S55](../strategies/Yin_S_G0055.md#odd) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing the first differing coefficient by the cumulative counts of real trace roots.
Here I extend the obstruction to angular projections of arbitrary complex roots.

The [analytic test with odd orders in the third fiber](Yin_C_G0967_v1.md#bound) charges the zeros and poles in the disk without multiplicity.
The estimate below also counts only distinct points for its exponential factor, but charges multiplicities in a second term.
It imposes no conditions on the third fiber.
In particular it tests whether angular redistribution can preserve the required large first coefficient before one tries to absorb roots of the difference in a square.

<a id="statement"></a>
## A sharp angular constant and a separate radial error

Write a nonconstant rational function as
\[
        R(z)=\prod_{\alpha}(1-\alpha z)^{m_\alpha}
            =1+c z^b+O(z^{b+1}),
           \qquad b\ge1,\quad c\ne0 .
\]
The parameters are distinct nonzero complex numbers with nonzero signed integer multiplicities.
Assume \(\sum_\alpha m_\alpha=0\), as for a ratio of two equal-degree polynomials with constant term one after cancellation.
Let \(\xi_\alpha=\alpha/|\alpha|\), \(t_\alpha=|\log|\alpha||\), and define
\[
 \begin{aligned}
  M&=\sum_\alpha\log^+|\alpha|,\qquad
  \Delta=\sup_I\left|\sum_{\xi_\alpha\in I}m_\alpha\right|,\\
  E_b&=\sum_\alpha |m_\alpha|(1-e^{-t_\alpha})
             \left(\frac1b\sum_{j=0}^{b-1}e^{-2jt_\alpha}\right)^{1/2}.
 \end{aligned}
\]
The supremum runs over all half-open circular arcs.
Reflection of the circle exchanges the directions of the parameters with those of the corresponding roots and poles, preserving the supremum.
Then
\[
                       |c|\le e^M(2\Delta+E_b).                    \tag{1}
\]
Each radial summand divided by \(|m_\alpha|\) is at most
\[
                  \min\{t_\alpha,\sqrt{\tanh(t_\alpha/2)/b}\}
\]
by summing the geometric series, with value zero at \(t_\alpha=0\).
In particular, for two polynomials with constant one and leading coefficients of modulus one, let \(m\) be the sum of their logarithmic Mahler measures.
Then \(M\le m\), and \(E_b\le2m\) since the product of the parameter moduli in each list is one.
The coefficient two in front of \(\Delta\) is sharp already for
\[
              R(z)=\left(\frac{1-z^b}{1+z^b}\right)^k,\qquad k\ge1 ,
\]
where \(M=E_b=0\), \(\Delta=k\) by alternation, and \(c=-2k\).

<a id="radial"></a>
## Projecting through one factor per distinct inner pole of the logarithmic derivative

Use the [Blaschke and Fejér calculation of C917 v5](Yin_C_G0917_v5.md#coefficient) with a different treatment of the radial displacement.
Set
\[
  U(z)=\prod_{|\alpha|>1}\frac{1-\alpha z}{1-z/\overline\alpha}
           =\sum_{j\ge0}u_j z^j,\qquad
  P(w)=\frac1b\sum_{j=0}^{b-1}u_j w^{b-j}.
\]
Here \(U(0)=1\) and \(|U|=e^M\) on the circle.
Only one factor per exterior parameter is used.
The coefficient at \(z^b\) in \(U z R'/R\) gives
\[
                         c=-\sum_\alpha m_\alpha P(\alpha).         \tag{2}
\]
For \(\alpha\) fixed write \(\xi=\xi_\alpha\), \(t=t_\alpha\), and \(\rho=e^{-t}\).
The exact displacement is
\[
     P(\alpha)-P(\xi)=
          \frac{\alpha-\xi}{b}[z^{b-1}]
                 \frac{U(z)}{(1-\alpha z)(1-\xi z)}.
\]
For \(|\alpha|>1\), cancel \(1-\alpha z\) against its factor in \(U\).
Then \(U(z)/(1-\alpha z)=V(z)/(1-\rho\xi z)\) with \(|V|=e^{M-t}\) on the circle.
For \(|\alpha|\le1\) this identity holds with \(V=U\).
In both cases
\[
                      |\alpha-\xi|\|V\|_\infty=e^M(1-\rho).
\]
Only the first \(b\) coefficients of \(V/(1-\xi z)\) are needed.
Their Euclidean norm is at most \(\sqrt b\,\|V\|_\infty\), by replacing the geometric series by its first \(b\) terms and using Parseval.
Taking their scalar product with the reversed first \(b\) powers of \(\rho\xi\) gives
\[
       |P(\alpha)-P(\xi)|\le e^M(1-\rho)
                            \left(\frac1b\sum_{j=0}^{b-1}\rho^{2j}\right)^{1/2}.
\]
Consequently replacing every argument in (2) by its direction costs at most \(e^M E_b\).
Keeping the exterior parameter up to cancellation in the coefficient formula avoids a separate additive estimate for a derivative of \(U\).

<a id="angular"></a>
## The signed count on the circle

Use radians and let \(N(\theta)\) be the cumulative signed count of the directions, shifted by a constant so its maximum and minimum are opposites.
The total signed count is zero, so \(N\) is periodic and differences of its values give the arc counts.
Thus \(\|N\|_\infty=\Delta/2\).
Integration by parts gives
\[
      -\sum_\alpha m_\alpha P(\xi_\alpha)
         =\int_0^{2\pi}N(\theta) f(e^{i\theta})\,d\theta,\qquad
         f(w)=i w P'(w).                                           \tag{3}
\]
On the unit circle,
\[
             f(w)=i w^b\sum_{j=0}^{b-1}(1-j/b)u_j w^{-j}.
\]
The sum is the Fejér mean of \(U\) at \(1/w\), so its modulus is at most \(e^M\) by averaging with the nonnegative kernel \(b^{-1}|\sum_{j=0}^{b-1}e^{ij\theta}|^2\) of mean one.
Hence \(f(0)=0\) and \(\|f\|_\infty\le e^M\) throughout the disk.

For any \(|\zeta|=1\) we have
\[
            \int_0^{2\pi}|\Re(\zeta f(e^{i\theta}))|\,d\theta\le4e^M .
\]
Indeed on the disk of radius \(e^M\) the harmonic extension of the boundary data \(|\Re w|\) dominates both \(\Re w\) and \(-\Re w\) by the maximum principle.
Compose it with \(\zeta f\) and use the mean value identity at zero, where its value is \(2e^M/\pi\).
The extension can equally be formed by the absolutely convergent Fourier series of \(e^M|\cos\theta|\), multiplying the frequency \(j\) by the normalized radius to the power \(|j|\).
Its coefficients are \(O_M((1+|j|)^{-2})\) by integration by parts on the smooth pieces.
Choosing \(\zeta\) so the rotated integral in (3) is real and nonnegative now bounds its modulus by \(2e^M\Delta\).
Together with the [radial error](#radial) this gives (1).

<a id="norms"></a>
## Integrated discrepancies and fixed lengths

Use probability measure \(d\nu=d\theta/(2\pi)\) for all norms below and allow any additive centering of \(N\).
Put \(\lambda=(e^{-M}|c|-E_b)_+\).
Then
\[
        2\pi\|N\|_1\ge\lambda,\qquad
        \sqrt2\pi\|N\|_2\ge\lambda .                                \tag{4}
\]
Indeed (3) and \(|f|\le e^M\) give the first bound.
For the second, rotate \(f\) as above and use \(\|\Re(\zeta f)\|_2=\|f\|_2/\sqrt2\) by its strictly positive frequencies.

For \(0<y<1/b\) in turns let \(D_y(\theta)=N(\theta+\pi y)-N(\theta-\pi y)\) and \(\Delta_y=\|D_y\|_\infty\).
This gives the signed count on arcs of one specified length.
We have
\[
 \begin{aligned}
   \|D_y\|_2 &\ge\frac{\sqrt2}{\pi}\sin(\pi b y)\lambda,\\
   \Delta_y &\ge
     \frac{\sin(\pi b y)\,e^M\lambda}
          {2+(\pi/\sqrt2)\sqrt{e^{2M}-1}} .                         \tag{5}
 \end{aligned}
\]
To see this put
\[
 H_y(w)=\sum_{k=1}^b
       \frac{k\sin(\pi b y)}{b\sin(\pi k y)}u_{b-k}w^k .
\]
The multipliers are positive and at most one by the decrease of \(\sin x/x\) on \((0,\pi)\).
Translating the variable in each term gives
\[
 2\sin(\pi b y)\int N f\,d\nu=-\int D_y H_y\,d\nu .
\]
The absolute value on the left is at least \(\sin(\pi b y)e^M\lambda/\pi\) by (2), (3) and the radial estimate.
By Parseval,
\(\|H_y\|_2\le e^M\) and \(\|H_y-w^b\|_2\le\sqrt{e^{2M}-1}\).
The real part after a rotation has norm smaller by a factor \(\sqrt2\) for each of these analytic polynomials with zero constant term.
Use Cauchy–Schwarz on the full polynomial for the first bound of (5).
For the second use \(\|\Re(\zeta w^b)\|_1=2/\pi\) on the last term and bound the real part of the remainder in \(L^1\) by its \(L^2\) norm.

<a id="extreme"></a>
## The shape of a nearly minimal count

At \(y=1/(2b)\) the example in the [statement](#statement) attains equality in the second bound of (5).
More generally, along any sequence with \(M\to0\), \(E_b=o(|c|)\) and \(2\Delta_y/|c|\to1\) at this length, one has
\[
     \left\|D_y/\Delta_y+
                \operatorname{sgn}\cos(b\theta-\arg c)\right\|_1\to0 .
\]
Indeed \(-\pi\int D_y w^b\,d\nu=c+o(|c|)\) by the bound on the remainder of \(H_y\).
With \(h=\cos(b\theta-\arg c)\) this says that
\(\int |h|\,|D_y/\Delta_y+\operatorname{sgn} h|\,d\nu=o(1)\), since \(\int |h|\,d\nu=2/\pi\).
On \(|h|>\eta\) divide by \(\eta>0\), and on the complementary set use its measure \(O(\eta)\) uniformly in \(b\) for \(0<\eta<1/2\).
This proves the assertion by letting \(\eta\) decrease to zero.

<a id="dyadic"></a>
## Comparison for full powers

Use the [two full lists in C917 v6](Yin_C_G0917_v6.md#angular-band) of a monic integral unit polynomial with positive logarithmic Mahler measure \(\varepsilon\), at exponents \(a\) and \(pa\) for a prime \(p\).
Write \(m=(p+1)a\varepsilon\), \(J=1+v_p(a)\), and let \(b\) be the first unequal coefficient of the reversed lists.
Their quotient has \(|c|\ge p^J\) by the [power congruence](Yin_C_G0917_v5.md#powers), even with collisions.
Thus \(\lambda\ge(e^{-m}p^J-2m)_+\).
On the full range \(0<y\le1/(2b)\) of the [two-scale pair test](Yin_C_G0917_v6.md#pair-variance), the first bound of (5) replaces \(2by\) by \(\sin(\pi b y)\ge2by\) and removes the subtraction of one inside its positive part.
The same improvement inside the positive part holds for the frequency bound there, by applying Cauchy–Schwarz to the sum in (2) with the projected parameters.
At \(y=1/(2b)\) and \(m\to0\), the second bound of (5) gives \(\Delta_y\ge(1/2-o(1))p^J\) instead of the constant \(\sqrt2/\pi\) obtained from the quadratic norm.
The example giving equality for arbitrary rational functions has only torsion parameters, so it leaves sharpness for full powers of positive measure open.

## Assessment history

### Decision arcs

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:27 |
| status | proved |
| reason | I accept the angular inequalities. Distinct exterior factors remove the radial excess, the bounded harmonic majorant gives the constant two, and equality is attained in the stated class. The estimates on full powers need no assumption on collisions. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#question) | Angular projections, distinct counting and freedom from conditions on the third fiber. |
| statement | [Statement](#statement) | All normalized rational functions with zero total signed multiplicity, (1), radial weights, unit leading moduli sharpness, the length estimates and their application to full power lists. |
| argument | [Radial projection](#radial) | Coefficient (2), one factor per distinct exterior parameter, finite truncation and the error for each radius. |
| argument | [Arc counts](#angular) | Half-open endpoints, centering, (3), Fejér mean and harmonic majorant with its boundary limit. |
| argument | [Norms](#norms) | Both bounds in (4) and (5), all indicated lengths, translation sign and probability normalization. |
| argument | [Near equality](#extreme) | Equality example and phase-sensitive convergence for every sequence under the three hypotheses. |
| argument | [Full powers](#dyadic) | Every positive exponent and prime, collisions, both frequency bounds, pair comparison and small-measure limit. |
| dependency | [Three fibers](Yin_C_G0967_v1.md#bound) | Distinct zeros and poles and odd orders in the third fiber for comparison only. |
| dependency | [Coefficient method](Yin_C_G0917_v5.md#coefficient) | Blaschke boundary modulus, coefficient indexing and Fejér averaging. |
| dependency | [Power lists](Yin_C_G0917_v5.md#powers) | Reversal, divisibility, unequal measures and absolute logarithmic radii. |
| dependency | [Angular band](Yin_C_G0917_v6.md#angular-band) | Trace convention, frequency range and both previous constants. |
| dependency | [Pair comparison](Yin_C_G0917_v6.md#pair-variance) | Signed counts in turns, previous quadratic estimate and its endpoint. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | Formula (3) for all full lists and exponent valuations. |
| dependency | [Coefficient contraction](Yin_C_G0904_v244.md#digits) | Integral coefficient polynomials and the gain of one digit for arbitrary multiplicities. |
| dependency | [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula for constant-one polynomials including circle roots. |
| review | [R2624](../audits/reviews/Yin_R_G2624_v1.md#finding) | Isolated independent review including the equality case, prescribed lengths, the dyadic application and comparison with the earlier estimates. |

## Current assessment

[Selected decision](#decision-arcs)
