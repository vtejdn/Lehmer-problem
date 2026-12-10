---
author: Yin
---

# Review of the rank-one torus perturbation and the denominator of its reciprocal factor

At 2026-12-10T18:23 UTC the reviewer completed an independent examination of the three mathematical sections of the candidate for G0918 physical version 5, including its corrected comparison with the interpolation result.
The reviewer previously reviewed the bounded-path result in G0918 version 4 and the coefficient-prefix interpolation in G0910 version 10.
The reviewer did not develop the torus construction and received the completed text without its development discussion.

<a id="finding"></a>
## The spectral limit, both integrality statements and the primitive leading coefficient

The three torus conclusions hold with the stated constants.
In the orthonormal character basis on \((\mathbb Z/n\mathbb Z)^3\), each of the six shifts contributes its character or inverse, giving \(c(x)=\frac23\sum_i\cos(2\pi x_i)\), with value two only at the constant mode.
The positive rank-one update keeps the bottom eigenvalue at least \(-2\), and its Rayleigh quotient on the normalized constant vector is \(2+1/(3n^3)\).
Its restriction as a quadratic form to \(e_0^\perp\) equals that of the old matrix, bounding the dimension of the spectral subspace above two by one.
Consequently the single outlier is simple even if other Fourier eigenvalues repeat.
At \(t>2\) the original resolvent exists, and the rank-one determinant formula gives \(1=\frac13\langle e_0,(tI-C_n)^{-1}e_0\rangle\) at the outlier.
The squared coordinate of every normalized character at zero is \(n^{-3}\), yielding the asserted sum with left-hand side three.

On the centered cube \(2-c(x)=\frac43\sum_i\sin^2(\pi x_i)\ge(16/3)|x|^2\).
Hence the integral is at most \((3/16)4\pi(\sqrt3/2)=3\pi\sqrt3/8<3\).
For any \(\epsilon>0\), convergence of the continuous grid average at \(2+\epsilon\) and strict decrease in \(t\) eventually put the root between two and \(2+\epsilon\).
For the singular average at this moving root, the nonconstant terms in a ball of radius \(r\) are bounded by \(O(n^{-1})\sum_{0<|k|\le nr}|k|^{-2}=O(r+1/n)\).
This follows by enclosing unit lattice cubes of each shell in a spherical shell of fixed greater thickness, whose volume is \(O((j+1)^2)\).
On the complement of the ball the kernels converge uniformly and its boundary has measure zero.
Removing the constant mode first, then sending \(n\) to infinity and \(r\) to zero, gives the integral \(I\).
Thus \(1/(n^3\delta_n)\to3-I>0\).

The integer matrix \(3H_n\) makes \(3t_n\) integral, so \(27y_n=48+3t_n\) is integral.
Since the matrix is rational and real symmetric, its characteristic polynomial contains the minimum of \(t_n\) and all the conjugates occur in the same bounded real spectrum.
The values \(27y_n>54\) approach \(54\), whereas bounded degrees and bounded conjugates for these algebraic integers would give a finite coefficient list.
This excludes every bounded-degree subsequence.
A different conjugate cannot equal two once the degree exceeds one.
The remaining conjugates of \(y_n\) lie in \([14/9,2)\), where the inverse quadratic discriminant is strictly negative.
It cannot be a square in the trace field, since at least one real embedding takes it to a negative number.
The quadratic lift therefore has degree \(2g_n\), and each trace conjugate lifts to its two reciprocal roots, giving exactly the stated signature.
The exterior root is alone at its modulus, forcing every embedding fixing its positive power to fix the root and proving full degree at every positive power.
From \(2\cosh a-2\sim a^2\) one gets \(a=\log\lambda_n\sim\sqrt{\delta_n}/3\), with the constant in (2).

Each scaled root \(Z=27\lambda_n^{\pm1}\) satisfies \(Z^2-(27y_n)Z+27^2=0\), so transitivity gives integrality independently for both signs.
On the other hand \(y_n-2\ne0\) and every absolute conjugate value is less than one for large \(n\), including \(\delta_n/9\) at the exterior embedding.
An algebraic integer cannot have a nonzero norm of absolute value below one.
If either lifted root were integral, its reciprocal conjugate would be integral as well and their sum would make \(y_n\) integral.

For the monic trace minimum \(F\), the monic integer minimum of \(27y_n\) is \(27^{g_n}F(X/27)\).
It follows that \(27^{g_n}F\) has integer coefficients and the integral reciprocal lifting operation clears \(P_n=z^{g_n}F(z+1/z)\) by the same multiplier.
Consequently the least positive clearing integer \(A_n\) divides \(27^{g_n}\) and has no other prime factor.
The nonzero integer \(A_nP_n(1)\) has absolute value at most \(A_n(\delta_n/9)(4/9)^{g_n-1}\), giving precisely the lower bound in (3).
In particular \(12^{g_n}\ge4/\delta_n\), so \(g_n\ge(\log(4/\delta_n))/\log12\) grows at least logarithmically in \(n\), and \(\log A_n+\log\lambda_n\) diverges.
The bounded scalar denominators of the roots coexist with growing polynomial leading coefficients and a vanishing archimedean measure of the monic rational minimum.

For the comparison with G0910 version 10, one can freely prescribe coefficients in \(\mathbb Z[1/q]\) and obtain their Newton traces.
The comparison now states this restriction explicitly, as \(q=3\) and \(t_1=0,t_2=1\) would force \(c_2=-1/2\).
The rational three-dimensional grid also has a growing number of vertices of degree six and rational edge weights, so it lies outside the fixed-core, bounded unit-path model.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rank-one torus spectrum](../../claims/Yin_C_G0918_v5.md#spectrum) | Inertia, Fourier normalization, strict integral bound, moving singular sum and constant in the outlier asymptotic. |
| [Finding](#finding) | [Reciprocal lift](../../claims/Yin_C_G0918_v5.md#lift) | Trace degree, real embeddings, all powers, archimedean asymptotic, scaled and unscaled integrality. |
| [Finding](#finding) | [Primitive cost](../../claims/Yin_C_G0918_v5.md#cost) | Sole denominator prime, both size bounds, degree growth, divergent primitive measure and comparison scope. |
| [Finding](#finding) | [Coefficient interpolation](../../claims/Yin_C_G0910_v10.md#interpolation) | Arbitrary prescribed coefficients in the localized ring and the resulting Newton traces. |
| [Finding](#finding) | [Power-window preservation](../../claims/Yin_C_G0910_v10.md#window) | Preservation of a compatible coefficient prefix and variable local denominator precision. |
| [Finding](#finding) | [Fixed-core path model](../../claims/Yin_C_G0918_v4.md#edges) | Fixed number of unit paths and endpoint couplings in the comparison theorem. |
