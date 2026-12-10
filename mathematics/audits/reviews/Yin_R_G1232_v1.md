---
author: Yin
---

# Review of the strict profile bound and the two quadratic displacements

At 2026-12-10T16:48 UTC the reviewer independently examined all four sections of registered G0914 physical version 19 and the fixed interfaces cited in their proofs.
The reviewer had previously reviewed the genuine positive transform and the first-discrepancy limits in earlier versions and did not develop the strict profile argument, the moving mass-one weights or the displacement assertions in version 19.
The inspection used the fixed argument without its development discussion.

<a id="finding"></a>
## Strictness, both exterior signs in the mass-one comparison, and the coefficient thresholds

The open-arc strictness holds for every extracted profile of a genuine bounded-input shrinking branch.
With \(l_i=N_i-2\), the constant term of the shifted limiting series is \(J(0)\), and the minus sign in the normalized quotient gives \(c_i=-J(0)\) eventually on that extraction by integrality.
Under circle-wide equality, \(A/(2L)\) is a rational function over \(\mathbb Q\) of unit boundary modulus off the finite zero set of \(L\).
After clearing coefficients and reducing, a circle zero of either \(C\) or \(D\) would be a common zero because \(|C|=|D|\) everywhere, so both are nonzero at \(1\).
For the cross term in the square of \(E(w)(w^{l_i}C-D)\), the coefficient of \(w^{-l_i}\) is \(|E|^2\overline C D\).
The shifted fixed atoms disappear under this test, and the shifted fixed density tends weakly to zero.
Using \(A/2=LC/D\) gives limiting cross integral \(\int|E|^2|C|^2 L\,dm\), whose double cancels the two unshifted terms.
The resulting nonnegative circle polynomials are uniformly bounded there, so their squares also have vanishing integral.
The symmetric product \(H_i(w)H_i(w^{-1})\) is integral in \(x=2+w+w^{-1}\).
At both reciprocal exterior points \(E(w)\to0\) and \(w^{l_i}\) stays bounded by the prefix estimate.
Moving the bounded mass back to \(\lambda_i\) thus still gives an integral of \(h_i^2\) tending to zero.
At either positive real point near one, \(D/C\) has negative sign if its value at one is \(-1\).
If that value is \(1\), its real logarithm is differentiable there with value zero, giving a bounded ratio to \(\log w\).
In neither case can \(w^{l_i}=D(w)/C(w)\) hold eventually, since \(l_i\to\infty\).
The positive exterior mass makes each sufficiently late integral strictly positive, and the genuine moment property makes it an integer.
This contradiction and continuity give the open arc.

On a quadratic branch \(R(1-bz)^2\) has boundary modulus \(|h_R|\), with \(b=1/R\).
After the stated sign normalization put \(j_0=|J(0)|>0\).
The Schur function \(f=J/(R(1-bz)^2)\) has \(f(0)=j_0/R<1\) by strictness and the maximum principle.
The lower Schwarz–Pick bound for real \(s\) has positive denominator \(1-j_0s/R\) and numerator \(j_0-Rs\) after rescaling.
At \(s=b\) this gives \(J(b)\gg j_0\) for \(j_0\ge2\).
The polynomial for \(r\) gives \(r^2-(q+2)r+1-q=0\), hence \(r\ge q+2\) and \(2r-R>2\).
At \(s=1/r\) the numerator is consequently \(>2/r\) for \(j_0=2\) and \(>j_0-2\ge j_0/3\) for \(j_0\ge3\).
The factors \((1-bs)^2\) stay uniformly away from zero.
For \(j_0=1\), the Schur transform has constant \((j_1+2b)/(R-b)\).
Equality at \(-1\) would force this transform to be the constant \(-1\), giving \(J=R(1-bz)(b-z)=h_R\), which is excluded by strictness.
Hence \(j_1>-R-b=-T\), providing a gain of at least one by integrality.
Applying Schwarz–Pick again at \(b\), then inverting the transform, gives \(J(b)\gg 1/R\) with positive sign.
The denominators are uniformly controlled since \(b\le2-\sqrt3\).
The derivatives at the two simple first positive zeros are negative, so the signed displacement multipliers in version 17 are positive and comparable in magnitude to \(r,R\), respectively.
Restoring the original sign therefore gives \(-\operatorname{sgn}(c_i)\) with exactly the thresholds in (1) and (2).
Every subsequence has a profile extraction, giving absolute lower comparison constants with starting indices allowed to depend on the limiting branch.

On this branch the limiting measure is atom-free, of mass \(B=T-1\) by averaging \(x(T+2-x)/2\), so the moved exterior masses \(b_i\) tend to zero.
At frequency \(l_i+2=N_i\), the symmetric lift and the profile limit give \([w^2]A=j_0+2j_1+j_2\).
Moving the mass back costs \(2b_i(\cosh(N_i\mu_i)-1)=o(1)\).
The limit cannot have absolute value \(2B\) because the strict boundary interval yields \(\int|A|\,dm<2\int L\,dm\).
If it had absolute value \(2B-1\), the integral of \(2-C_{N_i}\) for a positive moment or \(2+C_{N_i}\) for a negative moment would eventually equal one, by integrality.
Both polynomials are nonnegative on the compact interval, with respective negative and positive nonzero values at \(\lambda_i\).
Multiplication by either weight deletes precisely its zero-residue poles from the rational transform.
The monic reduced denominator is integral because its remaining algebraic integer poles are invariant under rational conjugacy, and the Laurent expansion with integral moments and mass one gives an integral monic numerator of degree one less.

With positive exterior residue the real transform has one numerator root strictly between each consecutive pair of poles, exhausting its degree.
This permits at most one trace above four, strictly below \(\lambda_i\).
With exterior residue \(-\delta_i\), one has \(\delta_i\to0\) and compact mass \(1+\delta_i\).
The zeros between consecutive compact poles and the one strictly beyond \(\lambda_i\) again exhaust the degree.
For any fixed \(y>4\) the lower bound \((1+\delta_i)/y-\delta_i/(y-\lambda_i)\) is eventually positive, so that last zero lies below \(y\) eventually.
Its limit is four.
In each case the compact zero and pole counts interlace up to boundedly many endpoint entries, including when there is at most one compact pole.
Lifting to the two semicircles counts an endpoint trace twice and preserves a uniform bound on signed arc counts and on their centered discrepancies.
The Euler comparison applies to these monic reciprocal lifts in either degree order, with the larger of the two distinct radii first, and permits the all-circle alternative.
As the larger radius tends to one it forces unbounded centered discrepancy, contradicting both mass-one cases.
Integrality then gives the improvement to \(2B-2\).

Finally \(q=1\) gives \(r=3,\ R=2+\sqrt3\), and the squared coefficient norm is at most \(1+16+1=18\).
For normalized constant one, \(j_1\ge-3\) and \(|1+2j_1+j_2|\le4\).
At \(j_1=-3\), \(j_2\ge1\) leaves a tail squared norm at most seven, and \(1/9-\sqrt7/(18\sqrt2)>0\) since \(8>7\).
At \(j_1=-2\), \(j_2\ge-1\) gives the positive lower bound \(2/9-\sqrt{13}/(18\sqrt2)\).
For \(j_1\ge-1\), using the tail from degree two gives \(2/3-\sqrt{17}/(6\sqrt2)>0\).
The constants in these three tests come from summing the squared powers of \(1/3\) starting at degrees three, three and two.
They supply the remaining uniform positive lower bound at \(1/3\) before restoring the sign, and the earlier joint estimate bounds each normalized displacement from above.
The conclusions are conditional on genuine sequences with the given limiting data.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Strict profile bound](../../claims/Yin_C_G0914_v19.md#strict) | Cancellation in the modulated square, exterior nonvanishing, all-degree moment integrality and strictness on an open arc. |
| [Finding](#finding) | [Signed quadratic displacement](../../claims/Yin_C_G0914_v19.md#quadratic) | Two Schwarz–Pick tests, arithmetic gain for constant one, derivative signs, uniform comparisons and branch-dependent onset. |
| [Finding](#finding) | [Mass-one obstruction](../../claims/Yin_C_G0914_v19.md#mass) | Moving frequency, both weight signs, monic reduced transforms, location of all numerator zeros and contradiction from signed arc counts. |
| [Finding](#finding) | [Smallest candidate](../../claims/Yin_C_G0914_v19.md#smallest) | Norm budget, coefficient restrictions, three tail estimates and both signs with absolute comparisons. |
| [Finding](#finding) | [First-discrepancy profiles](../../claims/Yin_C_G0914_v17.md#profile) | Extraction and shift conventions, complex measure limits, boundary envelope and normalized quotient giving \(c_i=-J(0)\). |
| [Finding](#finding) | [Genuine positive measure](../../claims/Yin_C_G0914_v15.md#positive) | All moments integral, positive exterior mass and fixed total mass on a branch. |
| [Finding](#finding) | [Bounded-branch prefix](../../claims/Yin_C_G0914_v14.md#prefix) | \(N_i\to\infty\) and bounded \(N_i\mu_i\). |
| [Finding](#finding) | [Integer density polynomial](../../claims/Yin_C_G0914_v16.md#pisot) | Polynomial \(2g\) with integral coefficients and nonnegative density. |
| [Finding](#finding) | [Quadratic classification](../../claims/Yin_C_G0914_v17.md#quadratic) | Absence of atoms, density, \(T=2q+2\) and both rational limits. |
| [Finding](#finding) | [Signed displacement limits](../../claims/Yin_C_G0914_v17.md#displacements) | Evaluation at the two positive reciprocal zeros, signs and powers of the radii. |
| [Finding](#finding) | [Uniform displacement comparisons](../../claims/Yin_C_G0914_v18.md#uniform) | Magnitudes of both derivative multipliers and upper bounds on each normalized displacement. |
| [Finding](#finding) | [Integral trace poles](../../claims/Yin_C_G0914_v16.md#interlacer) | Rational transform with simple algebraic integer poles and one exterior trace. |
| [Finding](#finding) | [Euler crossing](../../claims/Yin_C_G0901_v574.md#crossing) | Distinct positive radii approaching one, including one all-circle lift, with unrestricted separation. |
| [Finding](#finding) | [Signed arc inequality](../../claims/Yin_C_G0901_v574.md#gaps) | Divergence of centered circle discrepancy and multiplicities at folded endpoints. |
