---
author: Yin
---

# Review of the joint input-radius asymptotics and the reciprocal quadratic case

At 2026-12-10T16:15 UTC the reviewer independently examined all four sections of registered G0914 physical version 17 and the cited interfaces.
The reviewer previously reviewed the limiting measure and prefix estimates in physical versions 14 and 15, and did not develop this coefficient profile, displacement calculation or quadratic classification.
The inspection used the fixed argument without its development discussion.

<a id="finding"></a>
## A nonzero polynomial profile, two displacement constants and the quadratic limit

The joint estimate holds along each genuine bounded-input limiting subsequence in the statement.
The individual rescaled errors need only converge after further extraction.
The normalization \(2(1-z)U-(1+z)V=1\) gives the same positive order of discrepancy for both quotients.
The original functions have a genuine pole at \(1/\tau_i\), while the limiting quotients are holomorphic in the disk, so the orders are finite.
Convergence of integral coefficients at every fixed index gives \(N_i\to\infty\).

For \(\sigma_i\), the genuine positive transform gives an exterior mass \(b_i=\gamma_i(\lambda_i-4)>0\) and stabilized total mass \(B_0\).
Moving the exterior atom to four changes each fixed moment by \(o(1)\), since \(b_i\le B_0\).
The moments before moving agree eventually with the limiting ones, and the moved measures are on the fixed compact interval.
Polynomial approximation gives weak convergence there.
The symmetric lift to the circle is weakly continuous because the mean of a continuous test on each inverse pair has continuous one-sided limits at the branch points.
The assertion also covers single endpoint masses.

The polynomial identity for the shifted generating series is
\[
 (z^{-1}-z)(K_i-K_*)=-z^{-2}(1-z)^4(1+z)(U_i-U_*).
\]
It gives integral coefficients and first nonzero index \(l_i=N_i-2\).
The Chebyshev coefficient formula at \(l_i+j>0\) gives the shifted Fourier difference plus \(2b_i(\cosh((l_i+j)\mu_i)-1)\).
At each fixed \(j\), the last term tends to zero.
Without a limiting atom at \(1\), the closed-set bound gives \(b_i\le\nu_i(\{1\})\to0\), and \(N_i\mu_i\ll1\).
With an atom there, the order-five rate gives \(N_i\mu_i\to0\), while \(b_i\) remains bounded.

The measures \(2w^{-l_i}(\nu_i-\nu)\) have uniformly bounded variation.
On any weakly convergent extraction their Fourier coefficients therefore equal, in the limit, the shifted integer coefficients just computed.
Negative indices vanish, and the constant is nonzero because a convergent sequence of nonzero integers stabilizes at a nonzero integer.
The limit of \(w^{-l_i}\nu_i\), after further extraction if needed, has variation dominated by \(\nu\) by testing against continuous functions.
For the shifted fixed measure \(w^{-l_i}\nu\) the continuous trigonometric density tends weakly to zero.
Thus the difference can have singular mass only on the finite torsion support, and its absolutely continuous density is bounded in modulus by \(2L\).
The Cesàro means of the negative Fourier moments recover each proposed atom, forcing all these masses to vanish.
The remaining bounded density has square-summable integral Fourier coefficients supported on nonnegative indices, so it is a polynomial \(A\) with nonzero integer constant and \(|A|\le2L\).
At \(w=-1\) the factor \(x=|1+w|^2\) makes \(A\) vanish to complex order at least two.
Monic division gives the integral \(J=A/(1+z)^2\).
For \(j\ge0\) the shifted coefficients are \(O(B_0 e^{j\mu_i})\), so geometric domination on every compact subdisk upgrades coefficient convergence to local uniform convergence.
The displayed identity and the relation for \(V\) then give both profiles in (3).

For \(a_i=1/r_{P,i}\to a=1/r\), the nonzero derivative of \(U_*\) and (3) imply \(a_i-a=O(a_i^{N_i})\).
This implies \(N_i(a_i-a)\to0\) and \(a_i^{N_i}/a^{N_i}\to1\).
Expanding at \(a\), then changing back from reciprocals, gives exactly \(-r^2(1+a)J(a)/((1-a)^4 U_*'(a))\).
The second quotient gives \(-2R^2J(1/R)/((1-1/R)^3V_*'(1/R))\).
The two Pisot minima are distinct, and their primitive reversals would both divide \(J\) if both constants vanished.
Their multiplicative measures are \(r\) and \(R\), while \(\int|J|\le2(q+1)<rR\) by the radius bound, a contradiction.
The same inequality excludes simultaneous vanishing for every allowed polynomial in the larger family defined by (2).
Its uniform square norm bound gives diagonal convergence, square-summable integer limit coefficients and a nonzero constant, while the boundary envelope persists under weak \(L^2\) convergence.
The maximum of the two moduli in (4) is therefore bounded above and away from zero over this family, proving the joint estimate along the full subsequence.

For a reciprocal quadratic larger radius, the two conjugate zeros of \(V_*\) give equal values of \(K\) at \(R,1/R\).
The boundary identity for \(2L\) extends rationally and gives \(2g(x)=(T+2-x)D(x)\) with \(D\in\mathbb Z[x]\) nonnegative on the compact interval.
For its integral Fourier coefficients \(d_0,d_1\), the continuous contribution at \(y_R=T+2\) is \(d_0+d_1\).
The level \(M_*(1/R)=1/2\) says \(T/2-q=d_0+d_1+A_0\).
The inverse moment inequality is \(Td_0-2d_1+2E_0\le2(q+1)\).
Together they force \((T+2)(d_0-1)+2(A_0+E_0)\le0\), with \(d_0\) a positive integer.
Both nonnegative atomic integrals vanish, \(d_0=1\), and every nonconstant integral Fourier coefficient is zero by strict triangle inequality on an open arc where the density is positive.
Thus \(D=1\), \(T=2q+2\), and \(L=x(T+2-x)/2\) with no atoms.
The mean and the first two doubled Fourier coefficients are \(T-1,T-2,-1\), giving \(K=z(T-1-z)/(1-z)\) and, upon substitution, both rational functions in (5).
The boundary envelope is now \(|h_R|\).
If \(J(1/R)=0\), the integral quotient by \(h_R\) has nonzero constant and squared norm at most one, so it must be \(1\) or \(-1\).
Otherwise \(V_*'(1/R)=(R^{-1}-R)/(1-R^{-1})^3\) yields the positive multiplier \(2R^2/(R-R^{-1})\) on \(J(1/R)\) in the signed displacement.
These are necessary properties of an actual quadratic limiting radius, with its existence left open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint approximation rates](../../claims/Yin_C_G0914_v17.md#radii) | Normalizations, actual limiting subsequence, common prefix and two-sided bound on the maximum. |
| [Finding](#finding) | [Integral polynomial profiles](../../claims/Yin_C_G0914_v17.md#profile) | Weak convergence, endpoint atom alternative, shifted integer coefficients, boundary envelope and both locally uniform profiles. |
| [Finding](#finding) | [Two root displacements](../../claims/Yin_C_G0914_v17.md#displacements) | Evaluation at the moving zeros, reciprocal factors and signs, exclusion of simultaneous vanishing and uniform compactness. |
| [Finding](#finding) | [Reciprocal quadratic case](../../claims/Yin_C_G0914_v17.md#quadratic) | Rational continuation, elimination of the atoms, integer Fourier coefficients, explicit quotients and signed first-order constant. |
| [Finding](#finding) | [Normalized bounded limits](../../claims/Yin_C_G0914_v8.md#limits) | Rational disk limits, simple open-disk zeros, normalization and relative order of the two radii. |
| [Finding](#finding) | [Genuine positive transform](../../claims/Yin_C_G0914_v15.md#positive) | Exterior mass, fixed total mass and matching of initial trace moments. |
| [Finding](#finding) | [Compact limiting measure](../../claims/Yin_C_G0914_v14.md#measure) | Positivity, mass, inverse moment and limiting Cauchy transform. |
| [Finding](#finding) | [Torsion and density decomposition](../../claims/Yin_C_G0914_v14.md#density) | Finitely many possible atoms, real trigonometric density and rational reflection identity. |
| [Finding](#finding) | [Pisot limits and integral density](../../claims/Yin_C_G0914_v16.md#pisot) | Distinct Pisot values, \(2g\in\mathbb Z[x]\) and the integral bound \(2(q+1)\). |
| [Finding](#finding) | [Smaller-radius bound](../../claims/Yin_C_G0914_v16.md#radius) | Strict inequality \(r^2>2(q+1)\) in the simultaneous-zero obstruction. |
| [Finding](#finding) | [Chebyshev coefficients](../../claims/Yin_C_G0914_v12.md#moments) | Fourier normalization and exterior evaluation at \(2+2\cosh\mu_i\). |
| [Finding](#finding) | [Absolute prefix estimate](../../claims/Yin_C_G0914_v10.md#prefix) | Bounded product \(N_i\mu_i\) for genuine bounded-sequence agreement. |
| [Finding](#finding) | [Order-five prefix estimate](../../claims/Yin_C_G0914_v15.md#rates) | Vanishing of \(N_i\mu_i\) when the limiting measure has an atom at four. |
