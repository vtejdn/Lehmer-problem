---
author: Yin
---

# A test on integer phases for Gaussian mixtures with common covariance

<a id="question"></a>
## Can a change of center pay for one observation?

For [G0001](../tasks/Yin_T_G0001_v1.md#contract) on 2026-12-26 UTC an agent-S delegate proposed the four-point law and its extension to a common anisotropic covariance.
As coordinating researcher for Sheng Yin I checked the calculation against the [one-step Gaussian comparison](../claims/Yin_C_G0933_v66.md#proof).
This exploration concerns one way to remove the restriction on the number of exterior roots in the [sparse transition](../claims/Yin_C_G0933_v90.md#statement).
It has no independent review of its own.

Suppose the total logarithmic measure is \(\mu>0\) and a single observation is weighted by
\(w_a(t)=e^{-a(1-\cos(2\pi t))}\).
At \(a=\mu\), a per-position cost at most \(e^{-\mu+o(\mu)}\) would give the critical estimate after removing a fixed initial loss by replication.
Using such a bound also at \(a=2\mu\) with exponent \(-2\mu+o(\mu)\) would contradict the [ellipsoid lower estimate for the integral](../claims/Yin_C_G0933_v90.md#elementary).

For the rank one update \(W'=W+uu^{\mathsf T}\), assume \(u^{\mathsf T}W^{-1}u=e^{2\mu}-1\).
This is the limiting leverage in the [full Gram computation](../claims/Yin_C_G0933_v66.md#gram).
With respective precision parameters \(rW,rW'\) in v66 the incoming and outgoing observation variances are
\[
             s^2=\frac{e^{2\mu}-1}{2r},\qquad \tau^2=e^{-2\mu}s^2.
\]
Majorize the weighted incoming Gaussian by a positive mixture of translates of the outgoing Gaussian of total mass \(M\).
Project to the observation, center at the incoming mean \(\theta\), put \(y=(t-\theta)/\tau\) and divide by the centered outgoing density.
The necessary inequality is
\[
 e^{-\mu+(1-e^{-2\mu})y^2/2}\,w_a(\theta+\tau y)
           \le\int e^{by-b^2/2}\,d\nu(b),\qquad \nu(\mathbb R)=M ,
\]
where \(b\) is the projected shift in units of \(\tau\).
Both projected densities are continuous, including for a finite mixture measure with unrestricted centers by domination, so the inequality holds everywhere even if first imposed almost everywhere.

<a id="law"></a>
## A discrete test for every incoming phase

For sufficiently large \(\tau\), use the four points of \((\mathbb Z-\theta)/\tau\) nearest respectively to \(-3/2,-1/2,1/2,3/2\).
They are distinct and in \([-\sqrt3,\sqrt3]\).
The weights matching the first four moments starting at order zero to \(1,0,1,0\) are positive.
Indeed the limiting Vandermonde system has weights \(3/16,5/16,5/16,3/16\) and the perturbation of each point is at most \(1/(2\tau)\), uniformly in \(\theta\).
For a variable \(Y\) with these weights,
\[
                 \mathbb E e^{bY}\le\frac{2+\cosh(\sqrt3 b)}3
                                 \le e^{b^2/2}.
\]
For the first bound interpolate \(e^{bx}\) by a cubic at \(-\sqrt3,0,\sqrt3\), also matching the derivative at zero.
This cubic majorizes the exponential on the interval.
Indeed at any other point subtract a multiple of \(x^2(x^2-3)\) from the interpolation error to give a further zero there.
Four applications of Rolle's theorem with multiplicities make that multiple the fourth derivative of the exponential at an interior point divided by \(24\), hence nonnegative.
The cubic has the same expectation at \(Y\) as at the three nodes with weights \(1/6,2/3,1/6\).
The second bound follows by coefficients since \((2j-1)!!\ge3^{j-1}\) for \(j\ge1\).

At the support of \(Y\) the observation has weight one.
Averaging and using Jensen's inequality gives
\[
          M\ge \exp\big(-\mu+(1-e^{-2\mu})/2\big)
                       =\exp(-\mu^2+O(\mu^3)).
\]
For bounded \(s\) at zero incoming mean, ordinary integration at \(a=\mu\) already gives
\[
       M\ge\exp\big(-\mu(1-e^{-2\pi^2s^2})\big)
\]
by Jensen and the [Gaussian transform](../claims/Yin_C_G0933_v71.md#shift).
A uniform recovery of the first-order term would require \(s\to\infty\), where the preceding discrete test applies.

<a id="anisotropy"></a>
## Varying the common covariance

Let the incoming and common outgoing covariances be \(\Sigma,\Sigma'\) with \(\det\Sigma'/\det\Sigma=e^{-2\mu}\).
After centering at the incoming mean and changing coordinates by \((\Sigma')^{-1/2}\), the incoming inverse covariance is \(B=(\Sigma')^{1/2}\Sigma^{-1}(\Sigma')^{1/2}\) with eigenvalues \(\lambda\).
At \(a=\mu\), \(w_a\ge e^{-2\mu}\).
Projection onto the eigenspaces for \(\lambda>1\) and evaluation of the projected density at zero therefore imply
\[
                 M\ge e^{-2\mu}\prod_{\lambda>1}\sqrt\lambda.
\]
If \(M<1\), this gives \(\sum|\log\lambda|\le10\mu\) since \(\log\det B=-2\mu\).

For large outgoing observation width use the four-point law along the unit direction of the transformed observation and an independent standard Gaussian on its orthogonal complement.
The resulting vector \(Z\) has covariance identity, mean zero and \(\mathbb E e^{b^{\mathsf T}Z}\le e^{\|b\|^2/2}\).
Testing the full ratio against this law gives
\[
 \log M\ge \tfrac12\log\det B+\tfrac12\operatorname{tr}(I-B)
           =-\tfrac12\sum_\lambda(\lambda-1-\log\lambda)\ge-O(\mu^2).
\]
The last bound follows by Taylor expansion in \(\log\lambda\) and the sum of absolute logarithms.
The same spectral comparison makes the incoming and outgoing widths comparable when \(M<1\).
Thus the zero-mean test still excludes a bounded-width escape.

The observation at the zero trajectory also limits block estimates with a single common transported kernel.
If \(K\) has finite positive maximum \(K(0)\), and a block of length \(n\) uses the output kernel \(e^{n\mu}K(A^n x)\) for an expanding map \(A\) of determinant modulus \(e^\mu\), evaluation at zero forces mass at least \(e^{-n\mu}\) whenever the input kernel is \(K\), all the weights there equal one and domination holds pointwise.
Neither comparison covers a joint estimate after combining many incoming terms.
