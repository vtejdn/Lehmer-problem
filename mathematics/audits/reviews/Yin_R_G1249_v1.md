---
author: Yin
---

# Review of the two type IV inputs on a common Salem field

At 2026-12-10T18:07 UTC the reviewer independently examined all four sections of the candidate for G0914 physical version 21 and the fixed inputs identified below.
At 2026-12-10T18:15 UTC the reviewer verified that the registered text agreed with that candidate throughout.
The reviewer had examined some earlier type IV displacement results, and took no part in developing the common-field argument or the quadratic computation.
The review used the supplied mathematical text and its stated interfaces without the authors' development discussion.

<a id="finding"></a>
## The degree cost, the two quadratic signs and the positive example

All four conclusions hold at the stated limiting subsequences and with the stated restrictions on the field indices.
The irreducible exterior factors eventually have degree at least six and each has precisely one exterior radius, its inverse and otherwise circle roots.
An isomorphism from the first Salem field onto the second real field must send \(r_i\) to \(r_i^{\pm1}\), the only real conjugates, and these generate the same embedded field.
Its only nonidentity real embedding acts by inversion on each of the two Salem generators, putting both positive units in the same relative norm kernel.
The kernel is cyclic up to sign, with a generator oriented to exceed one, so the two exponents are positive and ordered eventually.
Absorbing their gcd into the generator preserves degree since its power \(r_i\) already generates the field.
The power is still Salem, with complex images on the circle.

The joint bound and the mean value theorem for the logarithm give an error \(O_*(b_i r^{-N_i}+a_iR^{-N_i})=O_*(b_i r^{-N_i})\).
For the fixed logarithms of \(r,R>1\), the primitive coefficient vector \((b_i,-a_i)\) has maximum coefficient \(b_i\), so Baker–Wüstholz gives a polynomial lower bound at every nonzero form, including forms with multiplicatively dependent bases.
It follows that \(b_i^{C_*+1}\gg_*r^{N_i}\) and that \(\log\eta_i=(\log R_i)/b_i\) is exponentially small in \(N_i\).
Voutier bounds \(d_i h(\eta_i)=\log M(\eta_i)=\log\eta_i\) below by \(2/\log^3(3d_i)\).
Taking a cube root and then exponentiating gives the claimed double exponential degree after shrinking the exponent constant.

Strict decrease of the positive Cauchy transform between \(2+r+r^{-1}\) and \(2+R+R^{-1}\) yields \(R+R^{-1}<2(r+r^{-1})-2<2r+(2r)^{-1}\).
Thus \(R/r<2\) by monotonicity of the exterior trace.
If \(r^v=R^u\) in lowest terms, uniqueness of the exterior conjugate of a Pisot number shows that its field equals that of each positive power.
The common power therefore generates both fields, and a Bézout combination of \(u,v\) puts their positive common base \(\delta\) in this field.
Since \(\delta^u=r\), integrality is transitive and the nonidentity images of \(\delta\) have modulus less than one.
Its positive value is at most \(R/r<2\), so its nonzero integer norm has absolute value one.
The least Pisot number satisfies \(\theta^3=\theta+1>2\), which bounds \(v-u\) by two.
An unequal reduced exponent pair has \(|b_iu-a_iv|\ge1\), strengthening the lower bound to \(b_i\gg_*r^{N_i}\).
At equality of the reduced pairs, \(R_i=r_i^{v/u}\) makes the two absolute displacements comparable, and the upper estimate for \(R_i\) makes the normalized smaller displacement tend to zero.
The joint lower estimate then forces \(|R_i-R|\asymp_*R^{-N_i}\), and the two profile formulas give the asserted vanishing and nonvanishing.
Infinitely many first coefficients of absolute value at least three would contradict the normalized smaller displacement by the existing individual threshold.

For a reciprocal quadratic smaller limit the rational functions on the two sheets are finite at \(r,1/r\), and the smaller quotient vanishes at both by conjugation.
Equal transform values there make the jump vanish at \(y_r=S+2>4\), so \(2g=(S+2-x)D\) with \(D\) integral, nonzero and nonnegative on the support.
With \(d_j\) the real Fourier coefficients of \(D\), the continuous part contributes \(d_0+d_1\) to \(K(y_r)\) and \(Sd_0-2d_1\) to twice the inverse moment.
Eliminating \(q\) gives \((S+2)d_0+2(A+E)\le2S\), so \(d_0=1\).
Each nonconstant Fourier coefficient is an integer strictly smaller than the mean in magnitude, by positivity on an open arc and strictness of the triangle inequality for a nonconstant character.
It follows that \(D=1\), \(A=S-q-2\), and \(E\ge (S-2)A/4\) bounds \(A\le 2(S-2)/(S+2)<2\).
Hence \(A=0\) or \(A=1\), the latter requiring \(S\ge6\).

I recomputed the continuous spectrum from \(x(S+2-x)/2\), obtaining Fourier constant \(S-1\), doubled coefficients \(S-2,-1\) at indices one and two and no higher terms.
The disk transform is therefore \(z(S-1-z)/(1-z)\).
At \(A=0\) positivity removes the entire atomic part, and the larger-root equation gives \(R^3-(2S-3)R^2-R+1=0\).
The only possible rational roots are \(1,-1\), both excluded for \(S\ge3\).
At \(S=6,q=3\) the atom \(4\delta_4\) gives \(A=E=1\), while the continuous inverse moment is three.
Direct substitution gives \(U_*=(1-6z+z^2)/(1-z)^5\) and \(V_*=(1-9z+5z^2-z^3)/(1-z)^4\).
The larger reciprocal root polynomial \(X^3-9X^2+5X-1\) has endpoint values \(-25,44\) at eight and nine, discriminant \(-608\), no rational root and product of roots one.
Its unique real root \(R\) is thus Pisot, and \(r=3+\sqrt8\) gives the smaller Pisot radius.
The example meets the two zero and measure-positivity requirements, with attainment by actual shrinking outputs left open.

For a hypothetical larger quadratic unit of norm \(-1\) the conjugate of \(1/R\) is \(-R\), where the larger quotient vanishes and \((1-z)U_*=1/2\).
Subtracting the continued continuous term gives \(K_{\rm a}(2-R-R^{-1})=(R-R^{-1})/2+A-(S-2)/(1+R)\).
Here \(S-2<r<R\) and \((R-R^{-1})(1+R)/2>R\) for \(R>2\), so this value is positive, contradicting the sign of the atomic Cauchy transform at a negative argument, even when there are no atoms.
This exclusion applies to every bounded limiting branch with a reciprocal quadratic smaller radius, regardless of the individual input fields.
Under dependence, if either radius is quadratic their common Pisot unit has degree two and lies in \((1,2)\).
Its integer trace excludes norm \(+1\) and forces \(\delta-\delta^{-1}=1\) for norm \(-1\).
Since \(\delta^2>2\), the two exponents are consecutive and their norms have opposite signs.
The exclusion just checked and the established larger reciprocal quadratic independence dispose of the two possible orders.
An integer Pisot common base between one and two is also impossible.
The sub-double-exponential corollary then follows by applying the nonzero-form bound along the indicated indices, with no restriction imposed on other indices of the original sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common Salem field](../../claims/Yin_C_G0914_v21.md#degree) | Real isomorphisms, shared generator, nonzero linear form and double exponential degree cost. |
| [Finding](#finding) | [Dependent limits](../../claims/Yin_C_G0914_v21.md#ratio) | Strict ratio, common Pisot unit, two exponent ranges, displacements and coefficient threshold. |
| [Finding](#finding) | [Quadratic alternatives](../../claims/Yin_C_G0914_v21.md#quadratic) | Density and atom classification, both explicit functions, cubic and negative-norm exclusion. |
| [Finding](#finding) | [Remaining alternatives](../../claims/Yin_C_G0914_v21.md#alternatives) | Quadratic parity, nonunits and exact-power alternative under restricted degree growth. |
| [Finding](#finding) | [Two input degrees](../../claims/Yin_C_G0914_v4.md#degree) | Divergence of irreducible exterior degrees. |
| [Finding](#finding) | [Exterior factors](../../claims/Yin_C_G0914_v4.md#core-moments) | One exterior pair and circle roots of each input. |
| [Finding](#finding) | [Relative norm kernel](../../claims/Yin_C_G0901_v44.md#units) | Rank, torsion and orientation of the generator in the embedded Salem field. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0914_v17.md#radii) | Lower and upper bounds on the normalized displacements. |
| [Finding](#finding) | [Displacement profiles](../../claims/Yin_C_G0914_v17.md#displacements) | Separate evaluation of the two limiting leading terms. |
| [Finding](#finding) | [Quadratic jump](../../claims/Yin_C_G0914_v17.md#quadratic) | Two-sheet identity for the rational transform. |
| [Finding](#finding) | [Individual thresholds](../../claims/Yin_C_G0914_v18.md#individual) | Larger-root equation and magnitude-three lower bound on the smaller displacement. |
| [Finding](#finding) | [Smaller root equation](../../claims/Yin_C_G0914_v16.md#radius) | Smaller exterior trace, its lower bound and integer \(q\). |
| [Finding](#finding) | [Pisot limit inputs](../../claims/Yin_C_G0914_v16.md#pisot) | Both limiting conjugate signatures and the integral nonzero density polynomial. |
| [Finding](#finding) | [Positivity and inverse moment](../../claims/Yin_C_G0914_v14.md#measure) | Sign of the transform, support and full inverse moment budget. |
| [Finding](#finding) | [Circle density](../../claims/Yin_C_G0914_v14.md#density) | Normalization of the symmetric lift and its Fourier generating function. |
| [Finding](#finding) | [Rational disk limits](../../claims/Yin_C_G0914_v8.md#limits) | Simple disk zeros, torsion poles and normalization of the two quotient functions. |
| [Finding](#finding) | [Larger reciprocal quadratic](../../claims/Yin_C_G0914_v20.md#loci) | Independence in one ordering of the quadratic pair. |
| [Finding](#finding) | [Baker–Wüstholz input](../literature/Wus02/Yin_U001.md#wus02-u001) | Fixed algebraic bases, integral coefficients and the nonzero-form hypothesis. |
| [Finding](#finding) | [Voutier input](../literature/Vou96/Yin_U001.md#vou96-u001) | Corollary 2 applied to the full logarithmic measure at the common degree. |
| [Finding](#finding) | [Least positive Pisot number](../literature/Smy71/Yin_U001.md#smy71-u001) | The positive Pisot minimum in Corollary 1 bounds the exponent difference. |
