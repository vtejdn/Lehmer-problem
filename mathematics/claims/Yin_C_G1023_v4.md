---
author: Yin
---

# Variation under Gaussian smoothing of the weight at each embedding

<a id="origin"></a>
## Can the frequency sum retain the cancellations?

I developed this test for Sheng Yin on 1 January 2027 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [absolute Fourier estimate](Yin_C_G1023_v1.md#fourier) in [S88](../strategies/Yin_S_G0088.md#mechanism) has exponential cost even on a cyclotomic order.
A strategy delegate proposed retaining signs within a difference of two Gaussian multipliers before taking absolute values, with the cyclotomic example as a test.
I compare the total variation with the original weighted sum for general orders.
The argument uses a local Gaussian estimate, a direct estimate by spherical caps for the largest smoothing parameters and a bound on the positive part of the derivative near zero.

<a id="statement"></a>
## All orders and the scale of the variation

Use the [embedding convention of C1023 v1](Yin_C_G1023_v1.md#statement).
Let \(R\) be an order in a number field \(K\) of degree \(d\ge1\).
In \(\mathbb R^d\), use one coordinate for each real place and the real and imaginary parts multiplied by \(\sqrt2\) for each complex place.
Write \(\iota\) for the embedding, \(\Lambda=\iota(R)\), \(V\) for its covolume and \(\Lambda^*=\{\xi:\langle\xi,\Lambda\rangle\subseteq\mathbb Z\}\).
At an infinite place \(v\) the coordinate dimension is \(b_v=1\) or \(2\).
Use
\[
 D(y)=\sum_{v}(\|y_v\|^2-b_v)_+,\qquad
 W_s(y)=e^{-sD(y)},\qquad S_s=\sum_{0\ne x\in R} W_s(\iota x)
                                      =w_R Z_s(R),
\]
where \(w_R\) counts roots of unity in \(R\) and \(a_+=\max(a,0)\).
In particular \(S_s\ge w_R\ge2\).
Use natural logarithms and the Fourier kernel \(e^{-2\pi i\langle \xi,y\rangle}\).
For \(t>0\) put
\[
 g_t(y)=t^{-d/2}e^{-\pi\|y\|^2/t},\qquad
 B_s(t)=\frac1V\sum_{\xi\in\Lambda^*}\widehat W_s(\xi)e^{-\pi t\|\xi\|^2},
 \qquad C_s(t)=B_s(t)-(W_s*g_t)(0).
\]
Here convolution is for Lebesgue measure.
The continuous extensions at zero satisfy \(B_s(0)=1+S_s,\ C_s(0)=S_s\).

There is an absolute \(s_*>2\) such that for every fixed \(s\ge s_*\), uniformly over all orders of degree \(d\), the following assertions hold.
For every \(0<\epsilon<1\) and either \(F=B_s\) or \(F=C_s\),
\[
 \begin{aligned}
      \int_0^\infty (F'(t))_+\,dt
           &\ll_{s,\epsilon}d^{-1+\epsilon}S_s,\\
      \int_0^\infty |F'(t)|\,dt
           &=F(0)+O_{s,\epsilon}(d^{-1+\epsilon}S_s).
 \end{aligned}                                                       \tag{1}
\]
The second line holds also for
\[
           \sum_{j\in\mathbb Z}|F(2^{j+1})-F(2^j)|.
\]
For \(F=B_s\) the summands take the absolute value only after adding all frequencies with their signs for that difference of multipliers.

For any fixed \(a>0\), as \(d\to\infty\),
\[
                    C_s(a/d^2)\asymp_{s,a} S_s .                     \tag{2}
\]
For every fixed \(A>0\) there is \(c_{s,A}>0\) such that
\[
  \sup_{t\ge t_d} C_s(t)+\int_{t_d}^\infty |C_s'(t)|\,dt
            \ll_{s,A} d^{-A},
     \qquad t_d=c_{s,A}(\log(2d)/d)^2 .                              \tag{3}
\]
For orders containing a root of a [strict record below the reciprocal threshold](Yin_C_G1023_v2.md#orders), one can replace \(d^{-1+\epsilon}\) by \(d^{-1}\) in (1), and
\[
     \frac{\sup_{t\ge t_0}C_s(t)+\int_{t_0}^\infty |C_s'(t)|\,dt}{S_s}
               \longrightarrow 0
         \quad\text{if}\quad d\to\infty,\qquad d\sqrt{t_0}\to\infty .
                                                                         \tag{4}
\]
In particular for these orders an upper bound independent of the degree for \(C_s(1/d^2)/w_R\) is equivalent to an absolute positive gap in Lehmer's problem.
The comparison with the full variation gives the same equivalence for either variation in (1) divided by \(w_R\).

<a id="heat"></a>
## Positive spatial sums and their derivatives

The lattice and decay properties follow from [C1023 v1](Yin_C_G1023_v1.md#lattice).
In particular \(D(y)\ge\|y\|^2-d\).
By the [Gaussian periodization formula](Yin_C_G0926_v5.md#duality) with parameter \(\sqrt t\), integration against \(W_s\) gives
\[
      B_s(t)=\sum_{x\in R}(W_s*g_t)(\iota x),\qquad
      C_s(t)=\sum_{0\ne x\in R}(W_s*g_t)(\iota x).                    \tag{5}
\]
On the frequency side the Gaussian factors are summable for \(t>0\) and \(|\widehat W_s|\le\int W_s\).
On the spatial side the integrands are nonnegative.
Thus both integrations are justified, and the sums are real.
For fixed \(d,R,s\) the convolutions at \(0<t\le T\) are dominated by a summable Gaussian in \(\iota x\) for any \(T<\infty\).
Indeed the convolution of \(e^{-s\|y\|^2}\) with \(g_t\) is
\[
       (1+st/\pi)^{-d/2}e^{-s\|y\|^2/(1+st/\pi)}
\]
by completing the square.
Each convolution tends to its unsmoothed value by continuity and boundedness, proving the extensions at zero.
On compact subintervals of \(t>0\), the derivatives of the Gaussian are bounded by polynomials times a fixed Gaussian, which likewise permits differentiation.

For \(0<s'<s\), we have the one-sided derivative bound
\[
                C_s'(t)\le C_{s,s'}\,d\, C_{s'}(t)                 \tag{6}
\]
with a positive constant depending only on the indicated weights.
Indeed \(\partial_t g_t=(4\pi)^{-1}\Delta g_t\) by differentiation.
In one real coordinate, holding the others fixed, the factor of \(W_s\) for its place is constant on the interior segment of the corresponding ball and Gaussian times a constant outside.
At the two transitions its first derivative has downward jumps, since the radial derivative changes from zero inside to negative outside.
When the line misses the ball or is tangent there are no such jumps.
Integrating twice by parts against the positive Gaussian adds the jumps of the first derivative times the Gaussian value to the integral of the ordinary second derivative.
Boundary terms at infinity vanish by decay.
The ordinary second derivative off the boundary in coordinate \(i\) is bounded above by \(4s^2 y_i^2 W_s(y)\).
Integrate in the other coordinates, discarding the nonpositive jump contributions, and sum over \(i\).
The resulting upper bound for the Laplacian uses
\[
       \|y\|^2 W_s(y)\le (d+D(y))W_s(y)\ll_{s,s'} d W_{s'}(y).
\]
Applying it pointwise to each nonzero translate and summing proves (6).
The term \((W_s*g_t)(0)\) is nonincreasing, by writing the integral as the average of \(W_s(\sqrt t\,z)\) against \(g_1(z)\).
Thus \(B_s'\) satisfies the same upper bound with \(C_{s'}\) on the right.

<a id="small"></a>
## Suppression at small positive times

For each \(s>r_0>1\) there are \(t_*>0\) and \(c>0\), depending only on \(s,r_0\), such that
\[
            C_s(t)\le e^{-c d\sqrt t} S_{r_0}
                          \quad(0<t\le t_*).                        \tag{7}
\]
To see this consider a block of dimension \(b=1\) or \(2\) at distance \(\sqrt b\,u\) from zero, where \(u>0\).
Let \(Z\) be a standard normal vector in that dimension, with independent components of variance one.
Write \(e_1\) for the first coordinate vector and set
\[
 H_{b,s}(u,t)=
 \mathbb E\exp\left[-s\left(\left\|\sqrt b\,u e_1+
                             \sqrt{t/(2\pi)}Z\right\|^2-b\right)_+\right].
\]
The expectation is precisely the smoothed block factor.
We prove that for some \(\eta>0\) and \(c>0\) independent of \(b\),
\[
         H_{b,s}(u,t)
             \le e^{-c b\sqrt t}u^{-\eta b}
                       e^{-r_0 b(u^2-1)_+}.                         \tag{8}
\]

First fix \(0<\eta<s-r_0\).
For \(u\ge 1+\kappa\sqrt t\), where \(0<\kappa<1\) is fixed below, dropping the positive part in the weight and completing the Gaussian square gives
\[
 b^{-1}\log H_{b,s}(u,t)\le
           -s(u^2-1)+(s^2/\pi)t u^2 .
\]
Since \(t u^2/(u^2-1)\le t+\sqrt t/(2\kappa)\), for sufficiently small \(t\) the last term is at most \((s-r_0)(u^2-1)/4\).
The inequalities \(2\log u\le u^2-1\) and \(u^2-1\ge 2\kappa\sqrt t\) now prove (8) in this range with \(c\le (s-r_0)\kappa/2\).
For \(0<u\le1-\kappa\sqrt t\), use \(H_{b,s}\le1\) and \(-\log u\ge\kappa\sqrt t\), taking \(c\le\eta\kappa\).

In the remaining interval, the event \(Z_1\ge 8\) has fixed positive probability \(p\), and on this event the first coordinate exceeds \(\sqrt b+\sqrt t\) since \(8/\sqrt{2\pi}>1+\sqrt2\).
Thus the excess is at least \(2\sqrt t\).
For \(2s\sqrt t\le1\), the bound \(1-e^{-z}\ge z/2\) on \([0,1]\) gives \(\log H_{b,s}\le -ps\sqrt t\).
Since \(\log u\le\kappa\sqrt t\) and \((u^2-1)_+\le3\kappa\sqrt t\) when \(t\le1\), it suffices to take \((\eta+3r_0)\kappa\le ps/4\) and \(c\le ps/4\).
Choose \(\kappa\) first, then a positive \(c\) satisfying all these bounds, and then \(t_*\).
This proves (8).

For \(0\ne x\in R\) use \(u=|\sigma_v x|\) in each block, with one embedding \(\sigma_v\) for the place.
The absolute field norm gives \(\prod_v u^{b_v}\ge1\).
Block independence in the convolution and multiplication of (8) prove (7) by (5).

<a id="weights"></a>
## Comparing the unsmoothed weights

For \(r>1\), the [count in one field](Yin_C_G1023_v2.md#count) and the [height comparison](Yin_C_G1023_v2.md#tails) give
\[
                     S_r\ll_r d\log(2d).                            \tag{9}
\]
Indeed \(D(\iota x)\ge2\ell_K(x)\) for these algebraic integers.
The count on the intervals \(j\le\ell_K(x)<j+1\), \(j\ge0\), leaves the summable factor \(e^{-(2r-2)j}\).
For \(s>1,\ 0<\epsilon<1\) choose
\[
     r=(s+1)/2,\quad \gamma=\epsilon/2,\quad
     r_0=(1-\gamma)s+\gamma r,\quad s'=(s+r_0)/2 .
\]
By Hölder's inequality and \(S_s\ge2\),
\[
             S_{r_0}\le S_s^{1-\gamma} S_r^\gamma
                               \ll_{s,\epsilon} d^\epsilon S_s.       \tag{10}
\]
For the orders containing a strict record as in the statement, we have
\(S_{r_0}\ll_{s,\epsilon} S_s\) with no power of \(d\).
Indeed [C1023 v2, (3) and (4)](Yin_C_G1023_v2.md#orders) give \(Z_{r_0}(R)\ll_{r_0} 1+1/\mu\) and \(Z_s(R)\gg_s 1+1/\mu\).
For the latter bound combine \(Z_s\ge1\) with the lower integral estimate, which gives \(Z_s\ge I_s(F)/\mu-1\) with \(I_s(F)\) bounded below by a positive constant for fixed \(s\).
Multiplication by the same \(w_R\) gives the comparison.

From (6) and (7) applied to \(s'>r_0\), for \(0<t\le t_1\) with \(t_1\) small enough,
\[
   \max\{C_s(t),C_{s'}(t)\}\le e^{-c d\sqrt t}S_{r_0},\qquad
   (F'(t))_+\ll_{s,\epsilon} d e^{-c d\sqrt t}S_{r_0}               \tag{11}
\]
for both choices of \(F\) in (1).
Here \(t_1,c>0\) may depend on \(s,\epsilon\).

<a id="caps"></a>
## A count by spherical caps

We need a uniform upper estimate for the weighted frequency tail.
The elementary geometric input is a bound for separated points in a ball.
I give the details to obtain a constant strictly better than the one from disjoint balls of half the minimum distance.

Distinct points of \(\Lambda\) have distance at least \(\sqrt d\), since for \(0\ne x\in R\) the arithmetic mean of the \(d\) squares of the embedding moduli is at least their geometric mean, at least one.
For \(r\ge1\), let \(N(r)\) count the nonzero lattice points of norm at most \(r\sqrt d\).
With \(\beta=4/9\),
\[
                 N(r)\le 18(d+1)(r/\sqrt\beta)^d .                  \tag{12}
\]
Divide all these points by \(r\sqrt d\) and append a nonnegative coordinate making each norm one.
Distances can only increase in this last step.
The points on the unit sphere in \(\mathbb R^{d+1}\) therefore have pairwise inner products at most \(1-1/(2r^2)\).
For a unit direction \(v\), consider the cap of inner product at least \(\sqrt{1-\beta/r^2}\) with \(v\).
If \(m>0\) of the points are in it, their sum has squared norm at least \(m^2(1-\beta/r^2)\) by the projection on \(v\), and at most
\(m+m(m-1)(1-1/(2r^2))\).
Hence \(m\le1/(1-2\beta)=9\).

Write \(\omega_j\) for the volume of the Euclidean unit ball in dimension \(j\).
The orthogonal projection of the cap onto the equatorial hyperplane is a disk of radius \(\sqrt\beta/r\), so its area is at least \(\omega_d(\sqrt\beta/r)^d\).
This follows also by writing the cap as the graph of the last coordinate.
The whole sphere has area \((d+1)\omega_{d+1}\) by radial integration, and \(\omega_{d+1}\le2\omega_d\) by slicing.
Average the upper bound nine over uniform directions \(v\).
Each point lies in the same proportion of caps by rotation, proving (12).

For \(T>0\), integrate (12) against \(2ar e^{-ar^2}\,dr\) with \(a=\pi d/T\).
There are no points counted below \(r=1\), so extending the upper integral down to zero gives
\[
 \sum_{0\ne x\in R}e^{-\pi\|\iota x\|^2/T}
      \le 18(d+1)(a\beta)^{-d/2}\Gamma(1+d/2)
      \ll (d+1)^2\left(\frac{T}{2\pi e\beta}\right)^{d/2}.          \tag{13}
\]
For the last estimate, write \(p=d/2\) and use
\[
 \Gamma(1+p)=p^{p+1}e^{-p}\int_0^\infty
                              (u e^{1-u})^p\,du
               \ll p^{p+1}e^{-p}.
\]
The integrand is bounded by the integrable function \((u e^{1-u})^{1/2}\) because \(p\ge1/2\) and \(0\le u e^{1-u}\le1\).

<a id="large"></a>
## The tails after smoothing

Take the absolute \(T>2\pi\) in the [local Gaussian estimate](Yin_C_G1023_v3.md#statement).
Put
\[
 J_s=\max_{b=1,2}\left(\int_{\mathbb R^b}
                         e^{-s(\|z\|^2-b)_+}\,dz\right)^{1/b}.
\]
As \(s\to\infty\), \(J_s\downarrow\sqrt{2\pi}\).
Indeed the two limits before taking the maximum are the length two of the interval and the square root of the area of the disk of radius \(\sqrt2\), by domination by the integrable factors at \(s=1\).
Since \(e\beta>1\), for all sufficiently large fixed \(s\),
\[
                 J_s<\min\{\sqrt T,\sqrt{2\pi e\beta}\}.
\]
Using \(\int W_s\le J_s^d\), Gaussian duality at zero and (13) gives
\[
 \begin{aligned}
 \frac1V\sum_{\xi\in\Lambda^*}|\widehat W_s(\xi)|e^{-\pi T\|\xi\|^2}
   &\le J_s^d T^{-d/2}\sum_{x\in R}e^{-\pi\|\iota x\|^2/T}\\
   &\ll \left(\frac{J_s}{\sqrt T}\right)^d+
          (d+1)^2\left(\frac{J_s}{\sqrt{2\pi e\beta}}\right)^d
       \ll_s e^{-c_s d}
 \end{aligned}                                                       \tag{14}
\]
for some \(c_s>0\).
The notations for positive constants in this proof permit a decrease from one inequality to the next.
Each Gaussian multiplier decreases in \(t\), and the constant term has zero variation.
Thus (14) bounds both \(\sup_{t\ge T}|B_s(t)|\) and \(\int_T^\infty |B_s'(t)|\,dt\), by summing the separate variations on this range.
The frequency series converges to \(\widehat W_s(0)/V\) as \(t\to\infty\).
The omitted spatial term at zero decreases to zero and at \(T\) is at most \(B_s(T)\).
Consequently (14) gives the same exponential estimates up to a constant for \(C_s\).

<a id="middle"></a>
## Connecting the two ranges

First take the constants in (7) for weights \(3,2\), and fix \(0<\delta_0<T\) inside its validity interval.
Use [C1023 v3, the weighted comparison](Yin_C_G1023_v3.md#weighted) on \([\delta_0,T]\).
The normalization there gives exactly \(H_{b,s}(u,t)\), by dividing the block vector by \(\sqrt b\).
The [summed estimate](Yin_C_G1023_v3.md#sum) yields
\[
            \sup_{\delta_0\le t\le T} C_q(t)\ll e^{-c d}
                        \quad(q\ge q_0)                              \tag{15}
\]
for absolute \(q_0\ge3,\ c>0\), absorbing the polynomial factor by decreasing \(c\).
Choose \(s_*\) sufficiently large for (14) and for \(s'\) in (10) to satisfy \(s'\ge q_0\) whenever \(s\ge s_*\) and \(0<\epsilon<1\).
This is possible since \(s'\ge s/2\).
In particular \(\delta_0\) was chosen independently of these later weights.

Shrink \(t_1\) in (11) if necessary to have \(0<t_1\le\delta_0\).
On \([t_1,\delta_0]\) use \(C_{s'}\le C_3\) and (7) at the initial weights \(3,2\).
Then (9) gives \(C_{s'}(t)\ll_{s,\epsilon}e^{-c_{s,\epsilon} d}\) throughout that interval.
Together with (6), (14) and (15), this proves
\[
 \sup_{t\ge t_1} C_s(t)+\int_{t_1}^\infty(C_s'(t))_+\,dt
                 \ll_{s,\epsilon} e^{-c_{s,\epsilon}d}.
\]
For \(B_s\) the positive part of its derivative is bounded by the positive part for \(C_s\), since the spatial zero term is nonincreasing.
The full variation of \(C_s\) on this same interval obeys the exponential bound too.
Indeed for a differentiable real function \(F\) here and \(0<a<b<\infty\),
\[
          \int_a^b |F'|=F(a)-F(b)+2\int_a^b(F')_+ .                 \tag{16}
\]
The term \(-C_s(b)\) is nonpositive.

<a id="scales"></a>
## Variation and the transition at short times

Integrating (11) and using the change of variable \(v=d\sqrt t\) gives for \(0\le u\le t_1\)
\[
 \int_u^{t_1}(F'(t))_+\,dt
     \ll_{s,\epsilon}d^{-1} S_{r_0}(1+d\sqrt u)\,e^{-c d\sqrt u}.
                                                                         \tag{17}
\]
At zero we take the improper integral.
At \(u=0\) this, (10) and the estimates above \(t_1\) prove the first part of (1).
The limit at infinity for both functions is exponentially small by (14).
Apply (16) with \(a\downarrow0,\ b\to\infty\) to prove the second part.
The dyadic sum is between the absolute difference of the endpoint values and the total variation, first on finite ranges and then by passage to the limit.
The stronger power of \(d\) for the stated orders follows by using the improved comparison after (10) with any fixed \(\epsilon\), for example \(1/2\).

For \(C_s\), (11), (16) and (17) yield for \(0<u\le t_1\)
\[
 \sup_{t\ge u} C_s(t)+\int_u^\infty |C_s'(t)|\,dt
 \ll_{s,\epsilon} S_{r_0}\,e^{-c d\sqrt u}+e^{-c_{s,\epsilon}d},     \tag{18}
\]
possibly decreasing \(c\).
For \(u>t_1\) use the exponential bound above \(t_1\).
Fixing \(\epsilon=1/2\), use (9) for \(r_0\) and take \(\sqrt{c_{s,A}}\) sufficiently large that \(c\sqrt{c_{s,A}}>A+3\).
This proves (3).
The stronger comparison \(S_{r_0}\ll_s S_s\) for strict records gives (4).

The upper bound in (2) follows from the first estimate in (1) and the value at zero.
For the lower bound first restrict to \(D(\iota x)\le d\), so \(\|\iota x\|\le\sqrt{2d}\).
If \(Y\) has density \(g_t\), then \(\mathbb E\|Y\|^2=dt/(2\pi)\).
For \(t=a/d^2\), using \((z+w)_+\le z_++|w|\) and Cauchy–Schwarz across the blocks gives
\[
 \mathbb E D(\iota x+Y)
  \le D(\iota x)+2\|\iota x\|\sqrt{dt/(2\pi)}+dt/(2\pi)
  \le D(\iota x)+2\sqrt{a/\pi}+a/(2\pi d).
\]
Convexity of the exponential thus retains a fixed positive fraction of the original weight on every such term.
The total omitted weight from \(D(\iota x)>d\) is at most \(e^{-(s-2)d} S_2\), exponentially small by (9) for \(s_*>2\).
This proves (2) using \(S_s\ge2\).

<a id="limits"></a>
## Consequences for the original problem

By [C1023 v2](Yin_C_G1023_v2.md#gap), uniform boundedness of \(S_s/w_R\) on the strict records in the statement is equivalent to the full gap.
Equations (1) and (2) transfer this equivalence to the indicated variations and the critical scale.
In bounded degrees the stated uniform comparisons affect no such implication, since (9) bounds \(S_s\) there and (1) bounds the variation.
On the [cyclotomic test in C1023 v1](Yin_C_G1023_v1.md#cyclotomic) we have \(w_R=2d\) and \(S_s/w_R\to1\), so both variations divided by \(2d\) tend to one.
Thus grouping by differences of scales passes that calibration even though taking absolute values separately in frequency fails.

The estimates above the transition apply without any assumption about a positive Mahler gap.
They do not control the magnitude of the sum in (2) independently of the original weight.
The unresolved issue is the size of the signed frequency sum while the powers still contribute.

## Assessment history

### Decision variation-at-the-transition

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:51 |
| status | proved |
| reason | I accept (1) through (3) for all orders and the stronger error, (4) and the two comparisons for the record family in C1023 v2 after R3214 and R3217. Here the record generates the field. The positive part of the derivative has only the upper bound. The continuous and dyadic full variations retain the initial value to the stated error. Both pass the cyclotomic test. The large time estimates leave the original size problem at the transition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1023 v4](#statement) | Continuous and dyadic total variation and the transition at inverse square degree, with a sharper estimate when the order contains a small record generating the field. |
| argument | [Spatial sum](#heat) | Periodization, endpoint and differentiation. |
| argument | [Small times](#small) | Local cusp and an upper bound on the positive derivative from the distributional Laplacian. |
| argument | [Comparison of weights](#weights) | General order counts and the sharper record comparison. |
| argument | [Spherical caps](#caps) | A uniform count at the radii used in the tail. |
| argument | [Large times](#large) | Absolute bound for the Fourier sum and its variation away from the transition. |
| argument | [Intermediate times](#middle) | Weighted Gaussian bound and exponential decay. |
| argument | [Size and variation](#scales) | The derivative estimate, both variation bounds and a positive fraction at the transition. |
| argument | [Scope](#limits) | Uniformity and the cyclotomic calibration. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#statement) | Real and complex embedding convention and weight. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#lattice) | Decay and covolume. |
| dependency | [C926 v5](Yin_C_G0926_v5.md#duality) | Periodization of the Gaussian. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#orders) | Order family with its field generated by the record and normalized weighted count. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#count) | Counting at bounded height. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#tails) | Sums outside the group of powers. |
| dependency | [C1023 v2](Yin_C_G1023_v2.md#gap) | Full gap criterion under normalization by the number of roots of unity. |
| dependency | [C1023 v3](Yin_C_G1023_v3.md#statement) | Local norm comparison through the required range of times. |
| dependency | [C1023 v3](Yin_C_G1023_v3.md#weighted) | Exponential weight on a compact time interval. |
| dependency | [C1023 v3](Yin_C_G1023_v3.md#sum) | Exponential decay of the spatial sum. |
| dependency | [C1023 v1](Yin_C_G1023_v1.md#cyclotomic) | Size of the unsmoothed sum on the cyclotomic example. |
| support | [C1023 v1](Yin_C_G1023_v1.md#fourier) | Why the order of summation matters. |
| review | [R3214](../audits/reviews/Yin_R_G3214_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3217](../audits/reviews/Yin_R_G3217_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-variation-at-the-transition)
