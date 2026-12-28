---
author: Yin
---

# Signed multipliers and runs of negative residues on a torsion grid

<a id="origin"></a>
## Question and scope

On 28 December 2026 UTC I investigated the [integral inverse in S42](../strategies/Yin_S_G0042.md#mechanism) in working draft D88 as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed adding the grid of order \(2m\) to a reciprocal polynomial of degree \(2g\), where \(m>g\).
The question is how the signs of the resulting residues can be constrained by integrality.
The [Poisson mass of the roots](Yin_C_G0147_v255.md#density) is a natural measure for logarithmic tests.
Here we can use the actual arguments of the roots, at a total cost of order the logarithmic Mahler measure.
This allows a direct count in the [exceptional list of C961 v4](Yin_C_G0961_v4.md#statement).
The [signed multiplier estimate](#signed) also shows that matching the signs only at the deepest grid values and at the polynomial poles already has a large logarithmic cost.
It is independent of the run count and of the discriminant estimate.

<a id="local"></a>
## Small values between two samples

Let \(P\) be a monic polynomial of degree \(d\ge2\) with \(|P(0)|=1\).
Use turns \(x\in\mathbb R/\mathbb Z\), \(e(x)=\exp(2\pi i x)\), probability arclength \(dx\) and natural logarithms.
Write
\[
 f(x)=\log|P(e(x))|,\qquad
 \mu=m(P)=\int f(x)\,dx,\qquad H=\int(-f)_+\,dx.
\]
For each root \(\beta\), with multiplicity, put \(e(x_\beta)=\beta/|\beta|\) and \(s_\beta=|\log|\beta||\).
By the [circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) and \(|P(0)|=1\) we have \(\sum_\beta s_\beta=2\mu\).
For an open arc \(I\) of length \(h\le1\) put
\[
  T(I)=\#\{\beta:x_\beta\in I\},\qquad
  T_0(I)=\#\{\beta:x_\beta\in I,\ s_\beta\le h\}.
\]
Length one means the complement of the common endpoint.

There is a nonnegative integrable function \(u\) independent of the arcs and thresholds, with \(\int u\ll\mu\), such that for every \(B\ge0\), if both endpoints of \(I\) have \(f\ge-B\), then
\[
         \int_I(-f-B)_+\,dx\le C h T(I)+\int_Iu\,dx.                  \tag{1}
\]
In a sum over disjoint arcs one may replace \(T\) by \(T_0\) at a further cost \(O(\mu)\), since every omitted contribution \(h\) is at most \(s_\beta\).
Throughout, \(C\) and the implied constants are absolute unless indicated.

To prove (1), use
\[
   f(x)=\mu+\sum_\beta f_{s_\beta}(x-x_\beta),\qquad
   f_s(x)=\log|1-e^{-s}e(x)|.
\]
We first give \(f_s\) a majorant \(g_s\) concave on the interval \((0,1)\), with equal limiting endpoint values and
\[
   \int_0^1(g_s-f_s)\,dx\ll s,\qquad
   0\le g_s'(x)\le 1/x\quad(0<x<1/2),\qquad g_s(1-x)=g_s(x).         \tag{2}
\]
For \(s=0\) use \(f_0\), and for \(s\ge1/4\) use the constant \(f_s(1/2)\), whose excess integral is \(\log(1+e^{-s})\).
For \(0<s<1/4\) let \(\tau=2s\).
Keep \(f_s\) on \([\tau,1-\tau]\) and extend by its two tangent lines to the endpoints.
Indeed
\[
   f_s'(x)=\frac{\pi\sin(2\pi x)}{\cosh s-\cos(2\pi x)}
               \le\pi\cot(\pi x)\le 1/x\qquad(0<x<1/2),
\]
and \(f_s''\) has the sign of \(\cosh(s)\cos(2\pi x)-1\).
On the left half the change from convexity to concavity occurs at \(x_0=\arccos(1/\cosh s)/(2\pi)\le s/(2\pi)\), by differentiation in \(s\).
The tangent at \(\tau\) majorizes \(f_s\) on \([x_0,\tau]\).
It also does so at zero because
\[
 f_s(\tau)-f_s(0)
    =\tfrac12\log\left(1+\frac{\sin^2(\pi\tau)}{\sinh^2(s/2)}\right)
    \ge\tfrac12\log17>1\ge\tau f_s'(\tau),
\]
using \(\sin(\pi\tau)\ge2\tau\) and \(\sinh(s/2)\le s\).
Convexity covers the remaining interval \([0,x_0]\).
The bounds \(\sin(\pi\tau)\le\pi\tau\) and \(\sinh(s/2)\ge s/2\) give an absolute upper bound on the same logarithmic difference.
Thus the error is bounded on two intervals of total length \(4s\), proving (2).

Take \(u=\sum_\beta(g_{s_\beta}-f_{s_\beta})(x-x_\beta)\), interpreting the summand as zero for \(s_\beta=0\).
In \(f+u\), compare each translated \(g_s\) with its linear interpolation between the endpoints of \(I\).
For \(x_\beta\notin I\), the interpolation is a lower bound by concavity, including an endpoint at the cut when \(s>0\).
For \(x_\beta\in I\), each endpoint is at distance at most \(h\) from \(x_\beta\).
By (2) the excess of the interpolation over the function at \(x\in I\) is at most \(\log(h/\|x-x_\beta\|)\), where \(\|\cdot\|\) denotes distance to the nearest integer.
Its integral is at most \(2\int_0^h\log(h/v)\,dv=2h\).
The interpolated sum is at least \(-B\), proving (1).

For general endpoints \(a,b\), the same proof adds \(\tfrac h2((-f(a)-B)_++(-f(b)-B)_+)\) on the right, by convexity of the positive part.
One may also use the [boundary Poisson formula](Yin_C_G0147_v255.md#density), integrating the proof for \(s=0\) against the root Poisson measure of mass \(d\).
In that form \(T(I)\) becomes the Poisson mass of \(I\) and there is no \(u\).
Consequently on any rotated grid \(x_j=x_0+j/N\), summing over its adjacent intervals yields
\[
        \frac1N\sum_{j=0}^{N-1}(-f(x_j)-B)_+
                      \ge\int(-f-B)_+\,dx-2d/N .
\]
At a grid zero the left side is infinite.

<a id="grid"></a>
## Consecutive samples below a threshold

Take any rotation of the grid of order \(N\ge1\).
Call a sample small when \(f<-B\).
Between consecutive samples that are not small take the open arcs \(I_i\), of lengths \(h_i=(k_i+1)/N\) with \(k_i\) small samples inside.
If there is just one sample that is not small, use the open arc of length one.
If all samples are small, use a single full circle with \(h_i=1\), \(k_i=N\) and count all roots in \(T\).
On the unrotated grid for an integer polynomial with no grid zero this last case is impossible, since \(\prod_{j=0}^{N-1}|P(e(j/N))|\) is the absolute value of a nonzero integer resultant.

Summing (1) gives
\[
 H\le B+C\mu+C\sum_i h_i T_0(I_i).                                  \tag{3}
\]
In the full circle case use \(H\ll d\) from \(\int(-f_s)_+\le\log 2\) by its zero mean and upper bound, and \(d-T_0(\mathbb T)\le2\mu\).

Suppose now that \(P\) is integral with \(0<\mu\) sufficiently small.
By the [absolute logarithmic moment estimate](Yin_C_G0147_v211.md#statement) for \(P\) up to sign and the identity \(2H=\int |f|-\mu\),
\[
         H\gg\frac{(\log(1/\mu))^{1/4}}{(\log\log(1/\mu))^3}
                \longrightarrow\infty\qquad(\mu\to0).                \tag{4}
\]
The estimates below hold for every \(0\le B\le H/2\), so the small samples can all be required to have modulus below \(\exp(-H/2)\).
In (3) the contribution of the arcs of length below \(cH/d\) is at most \(cH\) inside the sum.
Choose \(c>0\) sufficiently small, and let \(\mathcal J\) index the remaining arcs.
For \(N\ge 2d/(cH)\) we have
\[
 \boxed{\quad
       \sum_{i\in\mathcal J} h_i T_0(I_i)\gg H,\qquad
       k_i\ge Nh_i/2\ge cNH/(2d)\quad(i\in\mathcal J).
       \quad}                                                        \tag{5}
\]
In particular there are long runs for every \(N\ge d\), independently of the rotation.

<a id="alternation"></a>
## The exceptional points in a small run

Let \(P\) now be real reciprocal of degree \(d=2g\).
Use the unrotated grid \(N=2m\) with \(m>g\), put \(n=m+g\), and take either sign \(\eta=\pm1\).
The monic seed and its output are
\[
 Q_\eta=z^{m-g}P+\eta,\qquad
 D=z^nQ_\eta-Q_\eta^*=(z^{2m}-1)P .
\]
Write \(E_\eta\) for the exceptional list after the [circle cancellations of C961 v4](Yin_C_G0961_v4.md#statement).
Use \(E_\eta(I)\) for its number of arguments in \(I\) with multiplicity.
For any one of the arcs in (3) we have
\[
 \boxed{\quad
       \left|2E_\eta(I_i)-k_i-T(I_i)\right|\le 1,\qquad
       E_+(I_i)+E_-(I_i)= k_i+T(I_i).
       \quad}                                                        \tag{6}
\]
In this assertion \(P\) need not be integral or squarefree.
All that is required of the grid samples in the open arc is \(|P|<1\).

To see this, write \(z=e^{i\theta}\), \(P_c(\theta)=z^{-g}P(z)\in\mathbb R\) and \(p(\theta)=P_c(\theta)\sin(m\theta)\).
Away from the poles,
\[
        \frac{z^nQ_\eta}{D}
             =\frac12-\frac{i(P_c(\theta)\cos(m\theta)+\eta)}
                                {2p(\theta)} .                        \tag{7}
\]
At each grid sample in \(I_i\), \(Q_\eta\ne0\) since \(|P|<1\).
At every root of \(P\), \(Q_\eta=\eta\).
Consequently cancellation at any other point, including an endpoint of \(I_i\), leaves the poles in the open arc unchanged.
The numerator in the imaginary term has sign \(\eta\) at all those poles.

At a zero of \(p\) of order \(l\), let \(p_+\) and \(p_-\) be its right and left signs.
This order adds the two multiplicities at a common grid and polynomial zero.
By [the crossing expansion](Yin_C_G0961_v4.md#majorant), the leading term at angular increment \(x\) is \(-i/(c_\xi x^l)\), so (7) gives \(\operatorname{sgn}c_\xi=\eta p_+\).
Represent this zero by \(l\) alternating signs ending with \(\eta p_+\).
The number of minus signs is \(l/2\) for \(l\) even and \((l-\eta p_+)/2\) for \(l\) odd, precisely its multiplicity in \(E_\eta\).
The first sign is \(-\eta p_-\) in either case.
Thus consecutive blocks alternate across their junctions, since \(p\) has constant sign between distinct zeros.
The two choices of seed have opposite signs at every occurrence.
If the whole circle is used the same argument applies cyclically.
This is a count by multiplicities, with no assertion of separate residues at a multiple pole.

The circle occurrences just counted number \(k_i\) plus the number of circle roots of \(P\) inside the arc.
All off-circle roots of \(P\) pair as \(\beta,1/\bar\beta\) with the same argument.
Each pair in \(I_i\) contributes one interior point to each exceptional list.
Adding these counts proves (6).

In particular for the shrinking integral sequences of (4), on every such grid and for both signs simultaneously,
\[
     \sum_{i\in\mathcal J} E_\eta(I_i)^2\gg NH.                       \tag{8}
\]
Indeed \(k_i\) tends uniformly to infinity on this family, and \(E_\eta(I_i)^2\gg k_i T_0(I_i)\) by (6).
Now apply (5).

<a id="energy"></a>
## The sum of the squared run lengths

Suppose in addition to the assumptions of (4) that \(P\) is squarefree with no root of unity.
Use the [discriminant deficit of C147 v45](Yin_C_G0147_v45.md#energy) and write
\[
   \Delta=d\log d+2(d-1)\mu-\log|\operatorname{disc}P|,\qquad
   U=d+\Delta\ll d\log(2d).
\]
The bound uses the nonzero integer discriminant and \(\mu<1\).
For any finite family of disjoint arcs of lengths \(h_i\ge1/d\), including the possible single full circle, we claim
\[
      \sum_i T_0(I_i)^2\ll d^2\sum_i h_i^2+U .                       \tag{9}
\]
The test uses the [maximum of localized functions in C147 v282](Yin_C_G0147_v282.md#proof) with the reflected roots of this one polynomial.

Let \(\nu\) be the sum of the Poisson probabilities at \(e^{-s_\beta-1/d}e(x_\beta)\), counting each root once.
With Fourier coefficients defined by integrating \(e(-kx)\), [C147 v45, (2)](Yin_C_G0147_v45.md#energy) at \(r=e^{-2/d}\) gives
\[
          \sum_{k\ne0}|\widehat\nu(k)|^2/|k|\ll U.
\]
This follows since for \(k>0\) the coefficient is \(e^{-k/d}\sum_\beta(e^{-s_\beta}e(-x_\beta))^k\).
For weights \(a_i\ge0\), let
\[
  \psi_i(x)=a_i(2-\operatorname{dist}(x,I_i)/h_i)_+,\qquad
  \psi(x)=\max_i\psi_i(x).
\]
Every root counted by \(T_0(I_i)\) has \(s_\beta+1/d\le2h_i\).
Its Poisson probability gives mass at least an absolute constant to the interval within distance \(h_i\) of its argument.
Indeed the [kernel](../audits/literature/ABR01/readme.md#selected-poisson-attribution) at radius \(e^{-v}\) is \(\gg 1/v\) for \(0<v\le2\) and distance at most \(v/4\) in turns.
Since each root counts in at most one original arc,
\[
       \int\psi\,d\nu\gg\sum_i a_i T_0(I_i),\qquad
       \int\psi\,dx\ll\sum_i a_i h_i .
\]

Put \([\psi]^2=\sum_{k\ne0}|k||\widehat\psi(k)|^2\).
By the [double integral identity](Yin_C_G0147_v45.md#transport),
\[
   [\psi]^2=\iint\frac{|\psi(x)-\psi(y)|^2}{|e(x)-e(y)|^2}\,dx\,dy
      \le\sum_i[\psi_i]^2\ll\sum_i a_i^2 .
\]
The inequality uses that the difference of the maxima in absolute value is at most the maximum absolute difference.
For each term use \([\psi_i]^2\ll\|\psi_i\|_2\|\psi_i'\|_2\) by Parseval and Cauchy–Schwarz, since the support has length at most \(5h_i\) and the slope is bounded by \(a_i/h_i\).
Fourier Cauchy–Schwarz on the nonconstant terms yields
\[
       \sum_i a_i T_0(I_i)
         \ll d\sum_i a_i h_i+\sqrt{U\sum_i a_i^2}.
\]
Using \(a_i=T_0(I_i)\) proves (9).

For any subfamily \(\mathcal A\subseteq\mathcal J\) from (5), put \(S=\sum_{i\in\mathcal A}h_i^2\).
Here \(h_i\ge1/d\) by (4) for small enough \(\mu\).
Consequently
\[
  \sum_{i\in\mathcal A} h_iT_0(I_i)\ll d S+\sqrt{U S},\qquad
  \sum_{i\in\mathcal A} h_iT_0(I_i)\gg H
      \ \Longrightarrow\
      \sum_{i\in\mathcal A} k_i^2\gg\frac{N^2 H^2}{d H+U}.            \tag{10}
\]
This applies to \(\mathcal J\) itself and will also hold after removing the arcs with many circle roots.

<a id="residues"></a>
## Negative residues on the grid alone

Return to both reciprocal seeds in (7), keeping the arithmetic assumptions of (9).
For \(0<\varepsilon<1/4\) take
\[
                   N=2m\ge \frac{C}{\varepsilon}(d+U/H)               \tag{11}
\]
with a sufficiently large absolute constant.
There is a common family \(\mathcal A\subseteq\mathcal J\) satisfying both lower bounds in (10), on which the following holds for both signs \(\eta\).
At a grid point \(\xi=e(j/N)\) let \(-a_j^\eta/(1-z/\xi)\) denote the principal part of \(z^nQ_\eta/D\), using zero at a canceled point.
Then
\[
      a_j^\eta=\frac1N\left(1+\frac{\eta(-1)^j}{P_c(2\pi j/N)}\right).
\]
This is the coefficient convention of [C961 v4](Yin_C_G0961_v4.md#majorant), so a negative coefficient marks an exceptional grid point.
In every \(I_i\) of this family the number \(b_i^\eta\) of negative grid coefficients satisfies
\[
       \left| b_i^\eta-k_i/2\right|\le\varepsilon k_i,\qquad
       |a_j^\eta|\ge(e^B-1)/N
                 \quad\text{at every such negative point}.            \tag{12}
\]
In addition, at most \(\varepsilon k_i\) consecutive pairs of grid points inside \(I_i\) fail to alternate in sign.

Indeed discard the arcs of \(\mathcal J\) with \(T_0(I_i)>\varepsilon k_i\).
For the discarded arcs let \(V=\sum T_0(I_i)^2\).
By (5) and (9),
\[
   V\ll\frac{d^2}{\varepsilon^2N^2}V+U .
\]
Under (11) this gives \(V\ll U\), so their total contribution to the first sum of (5) is at most \(2V/(\varepsilon N)\), small compared with its lower bound.
The remaining family has both lower bounds in (10).
On each remaining arc the number of circle roots is at most \(T_0(I_i)\le\varepsilon k_i\).
All grid points are simple poles inside the arc by the no-torsion assumption and \(|P|<1\).
The formula for \(a_j^\eta\) follows by taking the principal part of (7), and its sign here is that of \(\eta(-1)^j P_c(2\pi j/N)\).
It alternates except possibly across a pair separated by a circle root, giving the stated bound on exceptional pairs.
Splitting at these pairs yields \(|2b_i^\eta-k_i|\le1+\varepsilon k_i\).
Since \(k_i\ge1/\varepsilon\) by (5) and (11) for sufficiently small \(\mu\), this proves (12).

<a id="signed"></a>
## The cost of a multiplier that can change sign

Take the real monic reciprocal \(P\) and either seed in (7), with \(m>g\).
In this section \(H=\int(-f)_+\,dx\) still denotes the negative logarithmic mean.
No arithmetic or simplicity assumption is needed.
Let \(W\) be a nonzero real-valued trigonometric polynomial of degree at most \(n=m+g\), extended as a Laurent polynomial.
Require
\[
        G=Wz^nQ_\eta/D
\]
to have no open disk poles and at most simple circle poles.
At \(\xi\) write the principal part of \(G\) as \(-c_\xi/(1-z/\xi)\), with \(c_\xi=0\) at regular points.
All \(c_\xi\) are real by \(\Re G=W/2\) on the circle away from the poles, since a nonreal coefficient would introduce an unbounded real part.
Set
\[
  \Gamma(W)=\log\int|W|\,dx-\int\log|W|\,dx,\qquad
  F(W)=\frac{\sum_\xi(-c_\xi)_+}{\int|W|\,dx}.
\]
Write \(H_b=\int(-f-b)_+\,dx\) for \(b\ge0\), so \(H_0=H\) and \(H_b\ge H-b\).
Then
\[
  \boxed{\quad \Gamma(W)\ge H_{\log(1+F(W))}-O(1).\quad}            \tag{13}
\]
In particular \(\Gamma(W)+\log(1+F(W))\ge H-O(1)\).
Suppose \(c_\xi\ge0\) at all circle roots of \(P\) and at all grid points with \(|P(\xi)|<e^{-B}\), where \(B\ge0\).
The signs and values of \(W\) at all other grid points are free.
Then
\[
                   \boxed{\quad \Gamma(W)\ge H_B-O(1).\quad}         \tag{14}
\]
Thus even with \(B=H/2\) this loss tends to infinity on every shrinking sequence of (4), for both choices of sign and all \(m>g\).

Normalize \(\int|W|\,dx=1\).
Since \(Q_\eta(0)=\eta\) and \(D(0)=-1\), the frequency bound gives \(|G(0)|\le1\) by the bound on the lowest coefficient of \(W\).
With \(d\sigma\) denoting probability arclength on the unit circle, for \(|z|<1\) we have
\[
   G(z)= i\Im G(0)+\int\left(\frac1{1-z\bar y}-\frac12\right)
                    d\left(W\sigma-\sum_\xi c_\xi\delta_\xi\right)(y).
\]
Indeed the polynomial term has boundary real part \(W/2\) by Fourier expansion and the atoms give the prescribed principal parts with purely imaginary boundary values elsewhere.
The difference is holomorphic across the closed disk and has vanishing real part on the boundary and vanishing imaginary part at zero.
Consequently \(\sum c_\xi=\int W\,dx-2\Re G(0)\le3\), giving \(\sum|c_\xi|\le 3+2F(W)\).
The [square root estimate for complex measures](Yin_C_G0147_v201.md#transform), first on smaller circles and then by Fatou's lemma, gives \(\int |G|^{1/2}\,dx\ll\sqrt{1+F(W)}\).
Putting \(b=\log(1+F(W))\), concavity gives
\[
     \int\log^+(e^{-b}|G|)\,dx
        \le2\log(1+e^{-b/2}\int|G|^{1/2}\,dx)=O(1).
\]
Also \(\int\log^+(1/|W|)\,dx\le\Gamma(W)+\log2\).
On \(|P|\le1/2\), the seed has modulus at least \(1/2\), so \(|Q_\eta/D|\ge1/(4|P|)\).
Thus
\[
       H_b-\log4\le\int\log^+(e^{-b}|Q_\eta/D|)\,dx
                \le\int\log^+(e^{-b}|G|)\,dx+\int\log^+(1/|W|)\,dx ,
\]
which proves (13).

Under the sign assumptions for (14), a negative coefficient can occur only at a grid point with \(|P(\xi)|\ge e^{-B}\).
There \(c_\xi=W(\xi)a_j^\eta\) by (7), so \(|c_\xi|\le(1+e^B)|W(\xi)|/N\).
To bound the samples let \(K_q(x)=q^{-1}|\sum_{j=0}^{q-1}e(jx)|^2\).
The kernel \(2K_{2N}-K_N\) has Fourier coefficients one for frequencies below \(N\) in modulus and reproduces \(W\) by convolution since \(n<N\).
On every translate of the grid the averages of \(K_N\) and \(K_{2N}\) are at most one and two respectively, by summing their Fourier coefficients at multiples of \(N\).
The triangle inequality gives
\[
                   N^{-1}\sum_{j=0}^{N-1}|W(e(j/N))|
                                     \le 5\int |W|\,dx .
\]
Hence \(F(W)\le5(1+e^B)\), proving (14) by monotonicity and the unit Lipschitz bound in the threshold.

The class tested by (14) is nonempty.
For example \(W(e^{i\theta})=\eta P_c(\theta)\cos(m\theta)\) has degree \(n\), cancels all polynomial factors and gives coefficient \(1/N\) at any common grid and polynomial zero.
At the other grid points the coefficients are \((1+\eta(-1)^jP_c(2\pi j/N))/N\), so the sign condition holds whenever \(|P|<1\).
This gives an upper bound \(\log(2\int |P|\,dx)-\mu\) on the infimum of \(\Gamma\), by the mean \(-\log2\) of \(\log|\cos(m\theta)|\).
By (14) with \(B=0\) the upper bound itself diverges on every shrinking sequence of (4).

<a id="retained"></a>
## Disjoint arcs after dropping the shallow grid points

With the assumptions of (7) and \(\mu\le1\), let \(E_\eta^B\) be the exceptional list obtained from \(E_\eta\) by removing all grid points with \(|P(\xi)|\ge e^{-B}\), where \(B\ge0\).
Keep all other occurrences, including any multiple pole at a grid zero of \(P\).
Take \(L=n+1\), \(0<\delta<1/2\), \(L/2\le M\le(1-\delta)L\) integral and \(a\le(L-M)/4\).
Remove a further \(a\) arbitrary occurrences to obtain \(Z\).
Then the [occupancy sum of C961 v6](Yin_C_G0961_v6.md#statement) satisfies
\[
           \boxed{\quad \mathcal P_M(Z)+a^2+L\gg_\delta L H_B .\quad} \tag{15}
\]
In particular for the shrinking integral sequences of (4) we obtain \(\mathcal P_M(Z)+a^2\gg_\delta L H\) whenever \(0\le B\le H/2\), uniformly for both signs and all \(m>g\).

Indeed if \(|Z|\ge M\), use \(\mathcal P_M(Z)=M^2\) and \(H\ll d\le 2L\).
Otherwise apply the [multiplier construction](Yin_C_G0961_v6.md#assembly) to \(Z\) and the \(a\) further deletions.
It produces \(W\ge0\) of degree below \(L\) with the vanishing orders for \(E_\eta^B\), and
\[
            \Gamma(W)\ll
            \frac{\mathcal P_M(Z)+a^2+L\mu}{L-M}.
\]
The radial sum is bounded by \(\mu\) since all interior roots come from \(P\).
At every circle root of \(P\) and every deep grid point the prescribed orders give \(c_\xi\ge0\) by the [local crossing calculation](Yin_C_G0961_v4.md#majorant).
Every omitted grid point has at most a simple pole already before multiplication.
Thus (14) applies and gives (15).

The combined count (6) locates the exceptional points in the small runs for all \(m>g\), whereas (12) concerns the grid alone and uses a sufficiently fine mesh.
Estimate (15) imposes a density in each contributing arc, without locating those arcs in a prescribed run.
The signed estimate (13) gives the cost of leaving negative coefficients.
These restrictions give no construction of an integral seed with bounded loss.

The kernel in the proof of (14) is the [de la Vallée Poussin kernel](../audits/literature/DTU17/readme.md#edition) at order \(N\).
R2489 identified this attribution after checking the proof above.
The \(N\)-point average estimate follows here from the two Fejér sums.

## Assessment history

### Decision grid-runs

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:11 |
| status | proved |
| reason | I accept (1) through (15) after R2489. The combined count needs only the indicated small grid values. Restricting the count to grid points alone in (12) also requires the fine mesh and the arithmetic hypotheses of that section. The estimate for signed multipliers and the direct sampling proof retain their original scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local estimate](#local) | Bound between samples using the actual arguments and the alternative using Poisson mass. Tail integral and the cost of matching signs only at the retained poles. |
| argument | [Local estimate](#local) | Bound between two samples by the locations of the roots and their Poisson mass. |
| argument | [Runs](#grid) | Long runs on every rotated grid for small positive measure. |
| argument | [Alternation](#alternation) | Exact count for both padded seeds, including multiple and common zeros. |
| argument | [Energy](#energy) | Disjoint intervals and the discriminant deficit. |
| argument | [Grid](#residues) | Both signs on sufficiently fine grids. |
| argument | [Signed cost](#signed) | Tail integral and the cost of matching signs only at the retained poles, with proof. |
| argument | [Retained list](#retained) | Occupancy with shallow points removed. |
| support | [Origin](#origin) | Grid proposal, comparison and provenance. |
| support | [DTU17](../audits/literature/DTU17/readme.md#edition) | Name and reproduction property of the kernel. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle mean and radial sum. |
| dependency | [C147 v255](Yin_C_G0147_v255.md#density) | Boundary logarithm via the Poisson probabilities. |
| dependency | [C147 v211](Yin_C_G0147_v211.md#statement) | Quantitative lower bound for the absolute logarithmic mean. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#statement) | Crossings and cancellation on the circle. |
| dependency | [C961 v4](Yin_C_G0961_v4.md#majorant) | Signed local expansion. |
| dependency | [C147 v45](Yin_C_G0147_v45.md#energy) | Reflected power sums and the discriminant. |
| dependency | [C147 v45](Yin_C_G0147_v45.md#transport) | Double integral for the Fourier seminorm. |
| support | [C147 v282](Yin_C_G0147_v282.md#proof) | Method of testing by a maximum of local functions. |
| dependency | [ABR01](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel. |
| dependency | [C147 v201](Yin_C_G0147_v201.md#transform) | Square root bound for a Cauchy transform. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#statement) | Disjoint arc count. |
| dependency | [C961 v6](Yin_C_G0961_v6.md#assembly) | Construction for retained nodes with further deletions. |
| review | [R2489](../audits/reviews/Yin_R_G2489_v1.md#finding) | Isolated independent review of the local, arithmetic and signed estimates including the sampling argument. |

## Current assessment

[Selected decision](#decision-grid-runs)
