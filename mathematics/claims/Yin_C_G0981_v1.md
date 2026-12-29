---
author: Yin
---

# Sharp bounds for independent angles in the logarithm of a product of inverse pairs

<a id="statement"></a>
## Dependence on the weights

On 29 December 2026 UTC I investigated [the cost of selecting conjugate factors](../strategies/Yin_S_G0059.md#selection) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Here I determine the independent model suggested by the [calculation for one inverse pair](Yin_C_G0904_v287.md#inverse).
The angles of the factors are independent in this model and all factors use the same evaluation point.

Write \(\nu\) for probability arclength on the unit circle.
For \(w\) on the circle put
\[
        L_w(z)=\log|z-w|-\log|1-wz|,\qquad
        K(a)=\tfrac12\int \mathbb E\left|\sum_i a_i L_{W_i}(z)\right|\,d\nu(z),
\]
where the \(W_i\) are independent with law \(\nu\), and \(a=(a_i)\) is a nonzero finite real list.
Use natural logarithms and ignore null sets where individual logarithms are undefined.
Set
\[
     p_i=\frac{a_i^2}{\|a\|_2^2},\qquad S=\sum_i p_i^2,\qquad
     c_1=\frac{7\zeta(3)}{2\pi^2},\qquad c_\infty=\frac{\pi^{3/2}}{8\sqrt 2}.
\]
Then with absolute constants in both directions,
\[
      \frac{K(a)}{\|a\|_2}-c_1\asymp 1-S,\qquad
      c_\infty-\frac{K(a)}{\|a\|_2}\asymp S.                                      \tag{1}
\]
In particular the lower endpoint is attained exactly for a single nonzero weight.
The upper endpoint is approached exactly when \(\max_i p_i\to0\).
For a fixed number of entries the maximum is attained only for equal absolute weights.

<a id="law"></a>
## Distribution at a fixed point on the circle

It suffices to take \(\|a\|_2=1\) and to average over \(z=e^{it}\), \(0<t<\pi\), with measure \(dt/\pi\) since conjugating \(z\) negates \(L_w(z)\).
At this fixed \(z\) let \(Y=L_W(z)\) with \(W\) uniform on the circle.
Its distribution is symmetric by conjugating \(W\).
For real \(u\) we have
\[
  \phi_t(u)=\mathbb E e^{iuY}
      =\frac{\cosh((\pi/2-t)u)}{\cosh(\pi u/2)},\qquad
                   \mathbb E Y^2=v=t(\pi-t).                                     \tag{2}
\]
Indeed \(F(w)=(z-w)/(1-zw)\) maps the disk to the upper half-plane, since \(F(0)=z\) and it maps the boundary to the extended real line.
Use the logarithm with argument in \((0,\pi)\).
The bounded analytic functions \(\exp(\pm iu\log F)\) have boundary means \(e^{\mp ut}\) by radial limits and bounded convergence.
On the boundary \(\log F=Y+i\gamma\) with \(\gamma=0\) or \(\pi\) almost everywhere.
Conjugate the second mean, multiply the first by \(e^{\pi u/2}\) and the conjugated second by \(e^{-\pi u/2}\), and add.
This proves the characteristic function identity, and differentiation gives the variance since both logarithmic singularities are square integrable.

We will also use
\[
                        \Pr(|Y|\le y)\ll y/\sin t\qquad (y\ge0).                    \tag{3}
\]
For \(W=e^{i\theta}\), \(F(W)=\cos t-\sin t\cot((t+\theta)/2)\).
The cotangent has density \(1/(\pi(1+x^2))\) by change of variables, so \(F(W)\) has density at most \(1/(\pi\sin t)\).
For \(0\le y\le1\) the set \(e^{-y}\le|F(W)|\le e^y\) has total interval length \(O(y)\), which suffices since the larger \(y\) are immediate.

<a id="extremes"></a>
## Comparing characteristic functions

For \(u>0\) put \(b=\pi/2,\ c=|b-t|\) and
\[
  H(s)=-\log\phi_t(u\sqrt s)
       =s u^2\int_c^b r f(r u\sqrt s)\,dr,\qquad
                  f(x)=\tanh(x)/x,\quad f(0)=1 .                                 \tag{4}
\]
Here \(s\ge0\), \(v=b^2-c^2\), and (4) follows by integrating the derivative of \(\log\cosh\).
The function \(H\) is strictly concave.
For \(s>0\) its second derivative is
\[
         -\frac{g(bu\sqrt s)-g(cu\sqrt s)}{4s^2},\qquad
            g(x)=x\big(\tanh x-x/\cosh^2 x\big).
\]
The term in parentheses is zero at zero and has positive derivative for \(x>0\), so \(g\) is strictly increasing on the nonnegative axis.
Hence
\[
                 H(1)\le\sum_i H(p_i)\le H'(0)=v u^2/2 .                           \tag{5}
\]
The sum is maximized at fixed list length precisely for equal \(p_i\).

For any integrable real random variable \(Z\) use
\[
           \tfrac12\mathbb E|Z|
                  =\frac1\pi\int_0^\infty \frac{1-\operatorname{Re}\mathbb E e^{iuZ}}{u^2}\,du.
                                                                                     \tag{6}
\]
Indeed for \(Z=1\) insert \(u^{-2}=\int_0^\infty y e^{-yu}\,dy\) and integrate in \(u\) first to get \(\int_0^\infty (1+y^2)^{-1}dy=\pi/2\) before division by \(\pi\).
Scaling and nonnegative integration prove (6).
Independence gives \(\exp(-\sum_i H(p_i))\) as the characteristic function of the weighted sum.
The two sides of (5) now bound \(K(a)\).
The lower integral is the single weight value \(c_1\) by [the two-angle calculation](Yin_C_G0904_v287.md#inverse) and [the Haar integral](Yin_C_G0147_v22.md#constant).
The upper integral at fixed \(t\) equals
\[
           \frac1\pi\int_0^\infty\frac{1-e^{-v u^2/2}}{u^2}\,du
                         =\sqrt{\frac{v}{2\pi}}
\]
by integration by parts and the Gaussian integral.
Averaging over \(0<t<\pi\) gives \(c_\infty\), since \(\sqrt{t(\pi-t)}\) describes a semicircle of radius \(\pi/2\).
The strict concavity also proves the assertion about the maximizing weights at fixed length.

<a id="stability"></a>
## Distances from both endpoints

For \(1\le u\le2,\ \pi/3\le t\le2\pi/3\), \(-H''\) is bounded above and below by positive absolute constants throughout \([0,1]\).
At zero this follows from \(g(x)\sim 2x^4/3\), and elsewhere by continuity and strict positivity.
Comparing with quadratics of these two constant curvatures yields
\[
             H(s)-sH(1)\asymp s(1-s),\qquad s H'(0)-H(s)\asymp s^2 .
\]
Summing, exponentiating on a bounded range and integrating over this rectangle in (6) proves both lower bounds in (1).

For the upper bound at the first endpoint let \(p=\max p_i\).
If \(p<1/2\) it follows at once from \(S\le p\) and the upper endpoint.
Otherwise at fixed \(t\) write the weighted sum in distribution as \(\sqrt p\,Y+Z\) with \(Z\) independent of \(Y\) and \(\mathbb E Z^2=(1-p)v\).
By symmetry of \(Y\) and (3),
\[
 \mathbb E|\sqrt p\,Y+Z|-\mathbb E|Y|
      \le \mathbb E(|Z|-\sqrt p\,|Y|)_+
      \ll \frac{(1-p)v}{\sin t}\ll1-S ,
\]
using \(v\ll\sin t\).

For the other upper bound write \(Q=\sum_i H(p_i)\).
The estimates \(1-f(x)\ll x^2,\ f(x)\gg1/(1+x)\) for \(x\ge0\) in (4) give
\[
             0\le vu^2/2-Q\ll v S u^4,\qquad
             Q\gg\frac{v u^2}{1+\sqrt S u}.                                         \tag{7}
\]
For the latter bound, entries with \(p_i\le2S\) carry at least half the total weight \(\sum p_i=1\), since \(\sum p_i^2=S\).
On \(0<u\le S^{-1/2}\) it follows that
\[
             \frac{e^{-Q}-e^{-vu^2/2}}{u^2}
                      \ll v S u^2 e^{-c_0vu^2}
\]
for an absolute \(c_0>0\).
Its integral in \(u\) is \(O(S/\sqrt v)\), whose average in \(t\) is \(O(S)\).
For \(u>S^{-1/2}\) the same left side is at most \(u^{-2}\exp(-c_1' v u/\sqrt S)\) for some absolute \(c_1'>0\).
Since \(v\gg\min(t,\pi-t)\), its average in \(t\) is \(O(\sqrt S/u^3)\).
Integrating this tail gives \(O(S^{3/2})\).
This completes (1) by (6), and \(p^2\le S\le p\) gives the upper endpoint criterion.

## Assessment history

### Decision independent

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:10 |
| status | proved |
| reason | I accept (1) through (7) for the independent model with a common evaluation point. The curvature bounds control the deviations from both endpoints, and the upper tail bound is uniform even as the conditional variance vanishes. No comparison with an algebraic orbit is assumed here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C981 v1 statement](#statement) | All nonzero finite real lists, shared evaluation point, both absolute comparisons and all extremal conclusions. |
| argument | [Conditional law](#law) | Folding, boundary means, variance and concentration in (2)–(3). |
| argument | [Extremal comparisons](#extremes) | Curvature, independence, (4)–(6), both constants and fixed-length equality. |
| argument | [Stability](#stability) | Rectangle estimates, dominant weight, (7), averaged tails and limiting criterion. |
| dependency | [C904 v287 inverse pair](Yin_C_G0904_v287.md#inverse) | Circle logarithm, product Haar transformation and half moment only. |
| dependency | [C147 v22 notation](Yin_C_G0147_v22.md#profile) | Definition of the circle logarithm and value of the constant. |
| dependency | [C147 v22 integral](Yin_C_G0147_v22.md#constant) | Folded quantile and product Haar positive part only. |
| review | [R2696](../audits/reviews/Yin_R_G2696_v1.md#finding) | Independent review of the characteristic function, extremizers and two quantitative stability estimates. |

## Current assessment

[Selected decision](#decision-independent)
