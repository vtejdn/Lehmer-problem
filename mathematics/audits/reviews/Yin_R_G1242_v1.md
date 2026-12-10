---
author: Yin
---

# Review of the three Boyd radii and the gaps on algebraic loci

At 2026-12-10T17:27 UTC the reviewer independently examined the fixed four-section candidate for G0914 physical version 20 and the interfaces cited in its arguments.
The reviewer had previously reviewed the positive moment measure, the original two-radius profiles and the strictness and mass-one arguments in version 19.
The reviewer neither developed the three-radius argument nor received the author's development discussion before this review.

<a id="finding"></a>
## The block sum bound, the intermediate displacement and the two algebraic exclusions

The conclusions hold for the stated bounded limiting subsequences of genuine type IV witnesses.
On the negative real branch \(M_i(-s)>1/2\) yields \(-K_i(-s)\le q+1+s/2\) for the genuine positive transform.
Taking \(s\downarrow0\) excludes mass at zero and bounds its inverse moment by \(q+1\).
The added atom at zero in \(\eta_i\) is therefore nonnegative.
The Cauchy transform equals \((q+1+K_i(y))/y\) by partial fractions, and the only possible extra denominator root is zero.
The new total mass and all higher moments are integers.

After moving each exterior atom to four, the error in \(x\zeta_i-\nu_i\) has variation \(b_i|4/\lambda_i-1|\).
The quadratic limit has no atom at one, so \(b_i\to0\).
The limit away from \(-1\) is fixed by division by \(x\), and \(\int g\,dm=q+1\) exhausts the mass there.
Every weak limit of \(2w^{-l_i}\zeta_i\) is dominated in variation by \(2g\,dm\) by testing against continuous functions.
The shifted limit is exactly \(wJ\,dm\) since \((1+w)^2/x=w\) away from \(-1\).
In the cross term the frequencies \(n_i,n_i-1,\ldots,n_i-m+1\), after the shift \(l_i\) and the factor \(w\), recover \(j_{j+m-1},\ldots,j_j\).
The Fourier coefficients of \(g\) are \(q+1\) at zero and \(-1/2\) at each adjacent index, giving \(\int|D_m|^2g\,dm=qm+1\).
Moving the exterior atom back makes an \(o(1)\) difference for each fixed \(m,j\), because \(N_i\log\tau_i\) is bounded and \(b_i/\lambda_i\to0\).
The two mass limits are consequently \(q(m+1)+2\) plus or minus the indicated sum.
The reverse triangle inequality makes them positive for \(m>1\), and circle strictness excludes equality with zero for \(m=1\).

The Laurent factors of \(W_i\) have integer coefficients.
If one vanished at \(\tau_i\), it would also vanish at the conjugate \(\tau_i^{-1}\), forcing \(D_m(\tau_i)D_m(\tau_i^{-1})=1\).
Cauchy–Schwarz gives a lower bound \(m^2\), and for \(m=1\) the nonzero eventual exponent separately excludes both signs.
Hence the genuine exterior residue survives weighting and tends to zero.
If the limiting mass were one, the integer masses would eventually be one.
The remaining denominator roots are algebraic integers in a rationally invariant set, and the integral moment expansion makes the reduced numerator monic integral of degree one less.
For a positive exterior residue, consecutive poles bracket every numerator root and the possible exterior trace is below \(\lambda_i\).
For a negative exterior residue, consecutive compact poles bracket all but one root, which lies beyond \(\lambda_i\) and tends to four by the displayed lower bound at each fixed \(y>4\).
In particular both orientations and the all-circle numerator meet the compact interlacing and distinct-radius hypotheses used in the fixed mass-one argument.
The eventual integer limits thus have size at least two, giving (1) for each \(j\in\mathbb Z,\ m\ge1\).

The finite identity for \(W_i\) places its simple disk zero at \(1/\theta_i\) away from the moving output pole.
Substituting the quadratic \(U_*\) gives \(W_*=(1-(q+2)z+z^2)/(1-z)^2\), whose only disk zero is \(s=1/\Theta\).
Local convergence and root persistence identify the limiting intermediate seed, and the profile at \(s_i=1/\theta_i\) has numerator \(-J(s_i)\).
Simplicity gives \(s_i-s=O(s_i^{N_i})\), hence \(s_i^{N_i}/s^{N_i}\to1\).
Dividing by \(W_*'(s)=(s-\Theta)/(1-s)^2\) and passing to reciprocals gives the positive multiplier \(\Theta^2/(\Theta-\Theta^{-1})\) in (2).
The Abel lower bound follows from \(q=(1-s)^2/s\).
After normalizing \(j_0>0\), it is positive for every \(j_0\ge2\).
For \(q=j_0=1\), equality in all the first fifteen lower bounds for the partial sums would use squared coefficient norm at least \(1+4+14=19\), exceeding \(18\).
One integer gain therefore gives the positive margin \((1-s)s^{15}\).
The sign of each displacement at the smallest triple is \(-\operatorname{sgn}c_i\) since \(c_i=-J(0)\) eventually on an extraction.
The one-term instance of (1) bounds \(|c_i|\) by two there, and extraction from every subsequence gives the claimed eventual estimates.
At fixed general \(q\) the bounds for all three displacements use the stated restriction \(|c_i|\ge2\).

The ratio of the discriminant square classes for \(\Theta,R\) is \((q+4)/(q+2)\).
After removing their common factor of at most two, the two positive integers are coprime and cannot both be squares, by the indicated differences of two or one.
Thus the two distinct real quadratic fields allow their unit generators to be conjugated separately.
For \(q=1\), \(r=3\) is a nonunit.
For \(q\ge2\), a square discriminant for the minimum of \(r\) would give two positive factors of sixteen of the same parity with sum \(2(q+4)\), which is impossible in this range.
For \(q\ge3\) the norm \(1-q\) then separates \(r\) from the two units.
For \(q=2\) the square classes \(3,5,2\) are independent and each generator is distinguished from its conjugate by absolute value.
This proves multiplicative independence of all three positive radii.
Every nonzero Taylor polynomial with fixed real coefficients thus has a unique slowest exponential term whenever all three coordinates have the asserted two-sided scales.

On an unrestricted quadratic extraction \(J(1/R)\ne0\), and joint vanishing at \(1/r,1/\Theta\) would force the product of the distinct reversed primitive minima to divide \(J\).
Their multiplicative measures are \(r,\Theta\), including when a reversal is nonmonic, whereas \(M(J)\le M(h_R)=R<r\Theta\).
Two coordinates therefore have nonzero leading terms on each extraction.
Every projection of a fixed algebraic curve to those two coordinates satisfies a nonzero polynomial relation by the transcendence degree bound, also for finitely many components.
The two-coordinate slowest-term argument rules out that relation.
Failure of a neighborhood gap would supply witnesses whose radii approach the triple while their output measures approach zero, giving the excluded bounded subsequence.
For a hypersurface at a general quadratic triple the stated sequence exclusion retains the coefficient restriction.

At the smallest triple the Taylor coefficients of each proposed integer relation are algebraic integers in the fixed degree-four field.
In every embedding the binomial expansion bounds them by \(HC_1^D\), since the number of monomials is absorbed into an absolute exponential in \(D\).
The field norm gives \((HC_1^D)^{-3}\) as an absolute lower bound for a nonzero coefficient in the chosen embedding.
Multiplicative independence gives a nonzero logarithmic form for each difference of spectral weights, and the fixed-field Baker–Wüstholz bound gives a separation \(c(1+D)^{-C}\) for integer coefficients bounded by \(D\).
The absolute upper and lower displacement constants contribute at most another fixed exponential in \(D\) to each ratio.
Summing the ratios to the slowest term thus gives the factor \(H^4C_3^D\) times the claimed exponential decay.
A zero requires that sum to be at least one, yielding (3) also with degree and coefficient height varying along the sequence.
The result assumes genuine limiting sequences and makes no existence assertion for them.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Consecutive profile coefficients](../../claims/Yin_C_G0914_v20.md#moments) | New measure and transform, moving mass and frequencies, both signed weights, integer mass exclusion and the interval sum. |
| [Finding](#finding) | [Intermediate displacement](../../claims/Yin_C_G0914_v20.md#three) | Seed radius, reciprocal change of variables, sign and scale, Abel inequality and first fifteen sums. |
| [Finding](#finding) | [Local gaps](../../claims/Yin_C_G0914_v20.md#loci) | Multiplicative independence for all \(q\), Taylor dominance, two-coordinate projection and neighborhood quantifiers. |
| [Finding](#finding) | [Integer relation height](../../claims/Yin_C_G0914_v20.md#height) | Field norms, logarithmic separation, varying degree and eventual coefficient-height lower bound. |
| [Finding](#finding) | [First-discrepancy limits](../../claims/Yin_C_G0914_v17.md#profile) | Weakly shifted measure and holomorphic quotient profiles, nonzero integer constant and boundary envelope. |
| [Finding](#finding) | [Genuine moment measure](../../claims/Yin_C_G0914_v15.md#positive) | Positive exterior atom, integral moments and transform on the genuine list. |
| [Finding](#finding) | [Negative-branch estimate](../../claims/Yin_C_G0914_v14.md#measure) | \(M_i(-s)>1/2\) on the finite real branch. |
| [Finding](#finding) | [Integral trace poles](../../claims/Yin_C_G0914_v16.md#interlacer) | Rational reduced transform with monic integral denominator and simple algebraic integer poles. |
| [Finding](#finding) | [Quadratic limits](../../claims/Yin_C_G0914_v17.md#quadratic) | Density, absence of torsion atoms and explicit limiting rational functions. |
| [Finding](#finding) | [Prefix scale](../../claims/Yin_C_G0914_v14.md#prefix) | \(N_i\to\infty\) and \(N_i\log\tau_i=O(1)\). |
| [Finding](#finding) | [Strict circle envelope](../../claims/Yin_C_G0914_v19.md#strict) | Exclusion of saturation in the \(m=1\) signed weights. |
| [Finding](#finding) | [Mass-one comparison](../../claims/Yin_C_G0914_v19.md#mass) | Compact interlacing for each exterior-residue sign and the all-circle possibility. |
| [Finding](#finding) | [Finite Pisot root](../../claims/Yin_C_G0914_v9.md#contact) | Unique simple disk zero, separation from the output pole and the limiting zero. |
| [Finding](#finding) | [Smallest input signs](../../claims/Yin_C_G0914_v19.md#smallest) | The two input displacements at \(q=1\). |
| [Finding](#finding) | [Quadratic input signs and sizes](../../claims/Yin_C_G0914_v19.md#quadratic) | Larger-radius nonvanishing and smaller-radius lower bounds from coefficient magnitude two. |
| [Finding](#finding) | [Input leading terms](../../claims/Yin_C_G0914_v17.md#displacements) | Fixed proportionality to the two profile evaluations for the curve argument. |
| [Finding](#finding) | [Complex logarithmic forms](../literature/Wus02/Yin_U001.md#wus02-u001) | Fixed positive real algebraic arguments and integer coefficients bounded by the degree, at the logarithmic-form source anchor. |
