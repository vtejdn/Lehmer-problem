---
author: Yin
---

# Review of the full resultant bound from angular count differences

On 2026-12-10T16:58 UTC a reviewer outside the development of G0911 physical version 16 independently examined all three sections of the fixed proof and the interfaces listed below.
At 16:59 UTC the reviewer checked the final opening hypothesis explicitly specifying positive even degree, the domain used in the calculations.
The reviewer had previously reviewed the complex-pencil estimate used here.
The review used the mathematical texts and independent calculations of the Fourier signs, normalization and example.

<a id="finding"></a>
## The signed arc estimates and the stated arithmetic comparison hold

The count and transport estimates hold in the positive even degrees \(d\) for which \((\log R)/d\) is defined.
For each root \(r\omega\), the circle inequality \(|z-r\omega|\ge \sqrt r\,|z-\omega|\) follows by subtracting the squares.
The product of the square-root factors is one.
The nonnegative log difference between the original monic polynomial and its projection consequently has \(L^1\) norm equal to the original logarithmic Mahler measure, since every projected factor has zero logarithmic mean.
At nonzero Fourier index \(k\), the signed angular measure for \(B\) minus \(A\) has coefficient \(2\pi i k\widehat F(k)\).
The log kernel has coefficient \(-1/(2|k|)\), so convolution gives \(-\pi i\,\operatorname{sgn}(k)\widehat F(k)\), with the sign for the indicated Hilbert transform.
The two projected logs have equal mean zero, and their finitely many root singularities are square integrable.
This derivation also verifies the projection identity for the stated real coefficients.
The triangle inequality bounds the \(L^1\) norm of the actual log difference by \(M+\pi\|\mathcal HF\|_1\).
The pencil inequality at zero shift in its hyperbolic-cosine form adds \(M\) and uses \(\log\cosh v\le|v|\), giving the factor \(2M\).
The transform kills constants and preserves the centered \(L^2\) norm, while probability measure bounds its \(L^1\) norm by its \(L^2\) norm.

For uniform independent \(s,h\), the pair \(s,s+h\bmod1\) consists of two independent uniform angles.
The mean squared difference of the two primitive values is twice their variance.
The signed total mass is zero, so half-open arcs meeting the chosen cut have the same difference formula, up to the irrelevant null set of endpoints.
The range of the primitive is at most the maximal absolute arc count difference \(K\), which bounds the centered standard deviation by \(K/2\).
These arguments count coincident projected points with their full signed multiplicities.

The positive and negative parts of \(F-c\) are bounded, so the entropy inequality with \(\kappa=\pi/2-1>0\) applies for every \(c\).
The median identity for circular transport uses mass one at each occurrence, and an additive shift of \(F\) simply shifts a median.
At a median each part is at most \(K\), and a part of mass \(a>0\) has entropy at most \(a\log(K/a)\).
Summing the two bounds and using that the entropy of a binary probability vector is at most \(\log 2\) gives \(W\log(2K/W)\).
Zero parts contribute zero, and \(W=0\) makes the centered primitive vanish almost everywhere.
For a degree-preserving reciprocal unit in the prescribed interval, \(A_{[p]}\) is its powered minimum, coprime to \(A\) by the increase of positive height, and \(m(A_{[p]})=p\,m(A)\).
The primes belong to one fixed finite set, hence \(M\) is uniformly bounded and either stated count hypothesis gives the required normalized full resultant bound for at least one prime per unit.
The interval theorem then gives the all-polynomial conclusion conditionally.

For \(N=60j+8\), the fixed family has degree \(d=N+2\), exterior root \(\beta_N\) and reciprocal \(\beta_N^{-1}\), and \(N\) circle roots.
The winding of \(f^*/f\) is \(-1\), so \(Nt-\phi(t)=(N+1)t-(\phi(t)+t)\) differs from its linear part by a bounded periodic function.
For all sufficiently large \(N\) its derivative is positive, and counting multiples of \(2\pi\) over an interval gives a bounded error uniform in both endpoints.
Removing the root one of the completion and projecting the two real roots to one adds a net point at zero angle, changing the target uniform count from degree \(N+1\) to \(d=N+2\) with bounded error on every arc.
The finitely many smaller delays admit a common finite error bound.
The preimage of an arc under multiplication by \(a\) consists of \(a\) half-open arcs of the same total length, giving error \(O(a)\) for the projected powered list.
Distinct powers of \(\beta_N\) have distinct height, so the two powered polynomials have no common root.
The additive count bound and \(M=(a+b)\log\beta_N\) therefore give the asserted \(O(a+b)\) normalized resultant.

For the comparison at two and four, the disjoint-pair defect input applies to this same progression and gives a linear lower bound in \(N\), hence in \(d\), with the elementary degree upper bound.
In even degree the factorization \((P_N)_{[2]}(z^2)=P_N(z)P_N(-z)\) has positive leading sign.
Evaluating at \(z=\alpha_i^2\) for the original roots and multiplying over all \(i\) gives the absolute resultant as the product of \(D_2(P_N)\) and \(D_2(P_N(-z))\).
The two signed evaluations give \(2^d(N-7)^2\) and \(2^d\), respectively.
Thus the normalized logarithm is \(\log4+2\log(N-7)/(N+2)\), tending to \(\log4\).
This floor agrees with the integral power congruence at \(p=2,\ a=2\), and the family stays at a positive limiting measure.
The example establishes the difference between these two angular tests on that family, with uniform coverage on the prescribed class still an open hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Projected lists](../../claims/Yin_C_G0911_v16.md#counts) | Positive degree, radial log errors, orientation and coefficient of the Hilbert transform, arc variance and oscillation. |
| [Finding](#finding) | [Transport and finite primes](../../claims/Yin_C_G0911_v16.md#transport) | Medians, degenerate parts, entropy constants and conditional application to the required units. |
| [Finding](#finding) | [Salem example](../../claims/Yin_C_G0911_v16.md#salem) | Uniform arc error before and after powers, linear defect, exact full resultant and limiting floor. |
| [Finding](#finding) | [Projected-root Fourier identity](../../claims/Yin_C_G0917_v2.md#angular) | Distributional derivative and log-kernel normalization with the common reference removed. |
| [Finding](#finding) | [Complex pencil](../../claims/Yin_C_G0911_v15.md#pencil) | Equal positive even degrees, real reciprocal inputs, coprimality and zero-shift cosh inequality. |
| [Finding](#finding) | [Signed entropy estimate](../../claims/Yin_C_G0917_v2.md#entropy) | Upper bound for the Hilbert transform of a bounded signed primitive. |
| [Finding](#finding) | [Circular transport](../../claims/Yin_C_G0917_v2.md#transport) | Unit root masses, shortest distance in turns and the minimizing median. |
| [Finding](#finding) | [Fixed positive interval](../../claims/Yin_C_G0911_v1.md#window) | A uniform resultant bound at one of finitely many primes implies the general gap. |
| [Finding](#finding) | [Irreducible negative completions](../../claims/Yin_C_G0905_v2.md#family) | Degree, real roots and compact root count at every specified delay. |
| [Finding](#finding) | [Circle phase grid](../../claims/Yin_C_G0905_v2.md#phase-grid) | Periodic phase error, eventual monotonicity and uniform counting on arbitrary arcs. |
| [Finding](#finding) | [Fourth-power trace ordering](../../claims/Yin_C_G0917_v11.md#fourth) | Linearly many disjoint same-label pairs for the powers two and four on this progression. |
| [Finding](#finding) | [Two signed resultants](../../claims/Yin_C_G0905_v3.md#two-resultants) | Values at the positive and negative squared arguments for the complete product. |
| [Finding](#finding) | [Power congruence and floor](../../claims/Yin_C_G0911_v1.md#digits) | The degree-preserving unit at a doubling of exponent two gives the floor \(\log4\). |
