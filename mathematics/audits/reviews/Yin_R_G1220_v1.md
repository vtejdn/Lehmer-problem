---
author: Yin
---

# Review of the mass-one gap and the two bounded Pisot limits

On 2026-12-10T15:45 UTC a reviewer outside the development of G0914 physical version 16 independently inspected its four prepared mathematical sections and the fixed interfaces below.
At 2026-12-10T15:50 UTC the registered mathematical text was checked against that reviewed candidate and agreed throughout.
The reviewer had previously verified the initial Pisot coefficient used here and did not consult development notes, author explanations or previous reviews of the new arguments.

<a id="finding"></a>
## The compact interlacer gives the gap and the density excludes each Salem alternative

The reduced poles of the positive transform are simple, with strictly positive residues and exactly one pole \(\lambda>4\).
The interior trace poles are algebraic integers because both the root of the monic unit output and its inverse are integral, and the endpoint values are integers directly.
Its monic rational denominator \(D\) therefore has integer coefficients.
Multiplication by \(D\) in the integral expansion at infinity gives the integral numerator \(N\) with leading term \(B y^{d-1}\).
There is exactly one simple numerator root in each gap between successive poles by strict decrease and the opposite infinite limits.
The multiplier at four removes a pole of \(M\) there and gives \(K(4)=m_0-c_4\le0\).
In the last gap this places the zero at or below four.
This also covers equality at four and the single-pole case with constant numerator.

Each monic irreducible factor of \(N\) has every conjugate in \([0,4]\).
The centered reciprocal lift is monic integral with all roots on the circle, hence Kronecker makes every corresponding translated node a torsion trace.
The original numerator roots are distinct and strictly between denominator poles, so strict interlacing persists at the selected nodes by choosing denominator roots in every intervening gap and on both sides.
When the node set is empty the denominator still has a real root.
With the change of variable \(X=y-2\), the deficit in the partial-interlacing theorem is exactly \(d-\deg A-1=h\).
Its complete monic reciprocal lift has just the exterior root \(\tau\), with multiplicity one, so the gap alternative applies to precisely the desired positive logarithmic measure without requiring an irreducible denominator.
The leading coefficient \(B\) bounds the number of nonmonic primitive factors by \(\log_2B\).
This proves the bounded-\(h\) assertion, the absolute \(B=1\) case and divergence of the largest nonmonic degree when \(B\) is bounded along a shrinking sequence.

For any bounded limiting subsequence, stabilization of the integral moments fixes \(q\) and \(B\), with \(B\ge2\) by the preceding conclusion.
At \(z=1/r\) the smaller-radius zero of \(U_*\) gives \(y_r-4=q-1+K_*(y_r)\).
For \(q\ge2\) the strictly positive transform and \(r>1\) imply the bound \(r>\sqrt{2(q+1)}\), since at \(s=q+1\ge3\) one has \(2+1/s<\sqrt{2s}\).
For \(q=1\), Cauchy–Schwarz on the positive measure of mass \(B\) gives its mean at least \(B/2\) using the inverse-moment bound.
Convexity then gives \(K_*(y_r)\ge B/(y_r-\bar x)\).
If \(r\le2\), the right side is at least \(4/7\), exceeding \(y_r-4\le1/2\).
This establishes the strict inequality also at the exceptional initial value \(q=1\).

The bounded-limit classification gives rational \(U_*,V_*\) with torsion poles and a simple zero at the reciprocal of their respective exterior limits.
The finite-support exclusion gives a nonzero continuous density and the circle decomposition gives \(2L\) a symmetric integer Laurent polynomial.
The invariant ring and the vanishing at \(x=0\) give \(2L=x(2g)\) with \(2g\in\mathbb Z[x]\).
Nonnegativity extends to the endpoints by continuity.
The inverse moment of the continuous part is its Haar integral of \(g\), since the possible point \(x=0\) has Haar measure zero, and the atomic contributions are nonnegative.

A Salem limit would supply a nontorsion nonreal circle conjugate \(\zeta\) of the corresponding reciprocal input zero.
No torsion pole intervenes, so the same rational numerator vanishes there.
Consequently \(M_*(\zeta)\) equals zero or \(1/2\), giving a real value of \(K_*(y(\zeta))\).
The normalized transform is the sum of the positive atomic kernels, purely imaginary on the circle away from their own pole, and the analytic polynomial whose boundary real part is \(L\).
Since \(z^{-1}-z\) is purely imaginary there, \(L(\zeta)=0\).
As \(x(\zeta)>0\), the nonnegative differentiable trigonometric polynomial \(2g(x(z))\) has a zero with vanishing angular derivative, hence a complex zero of multiplicity at least two.
After a monomial shift its integral polynomial contains the square of the Salem minimum, because the Salem minimum is separable and divides both that polynomial and its derivative.
The resulting multiplicative Mahler measure is at least the square of the Salem number and at most the arithmetic mean \(\int2g\le2(q+1)\).
It contradicts the strict squared-radius inequality for either \(r\) or \(R>r\).
Both bounded limits must therefore be Pisot, conditional on the existence of an actual bounded-input near-one sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Compact interlacer](../../claims/Yin_C_G0914_v16.md#interlacer) | Integral reduced denominator and numerator, simple compact zeros and the endpoint at four. |
| [Finding](#finding) | [Bounded nonmonic degree](../../claims/Yin_C_G0914_v16.md#gap) | Exact partial interlacing, complete lift, uniform mass-one gap and factor count. |
| [Finding](#finding) | [Strict radius inequality](../../claims/Yin_C_G0914_v16.md#radius) | Stable integer mass, both ranges of \(q\) and the inverse-moment computation. |
| [Finding](#finding) | [Exclusion of Salem limits](../../claims/Yin_C_G0914_v16.md#pisot) | Integrality and positivity of the density quotient, boundary real part, double Salem factor and strict contradiction. |
| [Finding](#finding) | [Positive transform](../../claims/Yin_C_G0914_v15.md#positive) | Actual positive residues, total mass and integral moments of the genuine transform. |
| [Finding](#finding) | [Near-one Pisot coefficient](../../claims/Yin_C_G0914_v13.md#trigger) | Eventual \(m_0=1-q\le0\) for an absolute near-one range. |
| [Finding](#finding) | [Trace realization](../../claims/Yin_C_G0914_v10.md#index-one) | Rational transformation, compact spectrum and simple exterior trace pole. |
| [Finding](#finding) | [Partial cyclotomic interlacing](../../claims/Yin_C_G0345_v38.md#statement) | All interlacing nodes and the degree deficit, including the reducible case and the empty node set. |
| [Finding](#finding) | [Bounded-input classification](../../claims/Yin_C_G0914_v8.md#limits) | The two possible limit types, strict ordering and torsion poles of the rational disk limits. |
| [Finding](#finding) | [Limit measure](../../claims/Yin_C_G0914_v14.md#measure) | Stabilized moments, Cauchy transform and the precise inverse-moment bound. |
| [Finding](#finding) | [Circle density](../../claims/Yin_C_G0914_v14.md#density) | Nonnegative trigonometric density, torsion atoms, twice-integral Fourier coefficients and normalized real part. |
| [Finding](#finding) | [Finite-support exclusion](../../claims/Yin_C_G0914_v15.md#finite) | Nonvanishing continuous density on every bounded near-one limit. |
