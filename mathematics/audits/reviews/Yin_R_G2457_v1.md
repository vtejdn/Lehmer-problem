---
author: Yin
---

# Sampling roots of unity and the multiplicities at the fourth roots

<a id="finding"></a>
## Independent review of the mixed case

At 2026-12-28T07:59 UTC an isolated agent for Sheng Yin reviewed the complete argument of [C957 v10](../../claims/Yin_C_G0957_v10.md#statement) before its assessment, at SHA-256 `D45C57372B29570A6665858C1E725F79EC72123A083A1CC6D4EB7A77FE5D1E6F`.
The reviewer had no part in developing the argument and received the fixed text and necessary inputs without drafts, development discussions, author explanations or prior verdicts.
The reviewer first read the mathematics, including the cited source statements, and reported an initial judgment before consulting the selected decisions and review evidence of the input Claims and checking the edition records.

The proof establishes (1) through (14), the height and denominator bounds, the zero measure conclusion when all moduli are small and the stated Jordan block obstruction.
It assumes the full setting of C957 v4, including preservation of degree under every positive power, a nonreal trace conjugate and a rational isometry failing linearity over the trace field.
The restrictions \(0<\mu\le1/10\), \(ab\ne0\), integral \(Q\) and sufficiently large \(d\) apply throughout.
In particular \(q=2u\), the pair matrices are unitary of determinant one in orthonormal coordinates, and their diagonal entries are \(a_j,\bar a_j\).
The bound \(q\ll\ell^{212}\) makes every fixed power of \(q+\ell\) negligible against every fixed positive power of \(d\), uniformly in the isometry and the weights.

### Transfer and sampling

The difference of the isometries has rank at most \(q\) and trace norm at most \(2q\), and replacing the radii of the roots by one costs at most \(2e^\mu\mu\).
In Schur coordinates the determinant bounds the squared diagonal norm below by \(d\), so the squared Frobenius norm of the strict upper part is \(O(\mu)\).
The recursive rectangles at one depth have disjoint row and column sets, giving the asserted trace norm bound on the strict upper projection by applying Cauchy–Schwarz to each singular vector pair.
This proves (3) after division by the conjugate diagonal entries, whose reciprocals have modulus at most \(e^\mu\).
In the Hermitian dilation the nonpositive copy contributes a constant to the logarithm and zero to the ramp.
Subtracting the ramp trace from \(d\) therefore bounds the number of exact zeros by the comparison count and \(O(H/t)\), including singular values equal to \(t\).

The cutoff \(D_0\) lies below \(n\), and replacing the reflected moments by phase moments costs \(O(D_0\mu)\) in the weighted sum.
The normalized kernel tail is \(O(m_0 b_0\,2^{-2b_0})\), sufficient for both sides of the arc estimate.
The determinant of a pair at the sample is \(2\omega(\cos\theta-r_j\cos v)\).
Factoring the quadratic gives (6) also at a double root, where the logarithmic singularity is integrable.
Integration of the nonnegative clipping error gives (7).

At a primitive third root the squared absolute value of the integral quotient is a positive integer.
Each removed pair contributes at least \(\log t\), so the cost of the multiplicity bound is at most that bound times \(\log(1/t)\).
The initial \(O(\sqrt s)\) probability gives (8) at \(d^{-2/3}\), and separation from the cosine extrema permits \(O(s)\) and (9) at \(d^{-1/2}\).
At \(i\) the removed pair contributes exactly \(\log(2t)<0\).
Thus the first comparison gives a lower bound on \(k\), with error \(o(n)\) even at \(t=d^{-1/8}\).
At radius \(C_1H/n\) one exceptional small block would miss at least \(3n/4-O(\sqrt d\,\ell)\) of the predicted count, whereas the transfer costs \(O(n/C_1)\).
Choosing \(C_1\) first proves the small bound in (1), so both counts can be repeated at \(d^{-1/2}\) to obtain (2).

For each odd \(3\le m\le d^{1/5}\), (9) gives \(m^2(1-r_j^2)=o(1)\) on \(T_1\), and the small bound gives \(m r_j=o(1)\) on \(S\).
These control the inverse derivative and the absence of clipping, respectively, without using the later estimate at the large endpoint.
The full sample set is closed under conjugacy over the rationals even for composite \(m\).
For a removed eigenvalue the product over nonvanishing samples is \(m/|1-\lambda|\) by differentiating \(z^m-1\) and omitting the sample at one.
The product of the absolute values \(|2\cos\theta|\) is one, and a single sample contributes at least \(m^2/\pi^2\) to the sum of reciprocal squared cosines.
Dividing the resulting comparison by \(m\) gives (10).

### Multiplicity squares and the gap near one

The exterior power inequality uses the singular values of \(C\) and applies even to a defective matrix.
It gives \(m(Q)\le\mu\), hence a total logarithmic radial displacement at most \(2\mu\) by the unit determinant modulus.
Along the unitary path in (12), cyclicity gives the derivative formula for positive and negative Fourier modes, and convolution preserves the angular Lipschitz bound.

Every monic irreducible factor of the characteristic polynomial has unit constant term and equal multiplicities across its simple roots.
The single-factor discrepancy bound selects a fixed fraction in large degree, which also gives a fixed fraction of the multiplicity squares.
In bounded degree the coefficient bounds leave finitely many factors.
Among those whose phases all lie at \(\pm i\), the only zero measure possibility is \(z^2+1\), and every positive measure factor has bounded multiplicity.
Thus the additive constant allowed in the selection is uniform.

The pullbacks of the tents have Lipschitz constant at most one and support of length \(O(w_\lambda)\), including centers \(1,-1\) by the cosine inequality at the endpoints.
The energy bound \(E(f_\lambda)\ll w_\lambda^2\) follows from the product of the two \(L^2\) norms, of orders at most \(w_\lambda^{3/2}\) and \(w_\lambda^{1/2}\).
The pointwise maximum preserves the sum bound on the double integral even for overlapping supports.
The Poisson error summed over both signs is \(O(q\ell)\), and Cauchy–Schwarz over the classes uses the total energy \(O(d\ell)\) just once.
After absorbing the term quadratic in \(\varepsilon\) with \(\varepsilon\) fixed, the inequality reduces to \(\mathcal B\ll qd\ell+\sqrt{qd\ell\,\mathcal B}\), proving (11).

Removing both primitive fourth roots preserves complete irreducible factors.
The ordered products over distinct roots give powers of nonzero integral discriminants and resultants, while the diagonal costs at most \(O(\mathcal M\ell)\).
The resulting energy \(O(qd\ell^2)\) gives (14) with the additional square root of the harmonic sum.
At the open arc of radius \(\gamma\), the chosen large block contributes zero and every other large block contributes at most \(2n\gamma/\pi\) in the uniform model.
Summing the Fourier errors by Cauchy–Schwarz across classes costs \(O(\sqrt{qd}\,\ell)\).
The inner arc loses \(O(dt)\), and \(dt=H/t=\sqrt{Hd}\) lies within the error in (14).
The replacement of \(d-2k\) by \(2n\#T_1\) costs \(O(q\sqrt d\,\ell\gamma)\), absorbed since (9) gives \(\sqrt q\,\gamma=o(1)\).
Hence \(n\gamma\ll\sqrt{qd}\,\ell^{3/2}\), yielding the large bound in (1) also when \(\gamma\le4t\).

### Arithmetic and the all-small case

At each finite place the positive parts of the logarithms of the absolute values of \(v=aJ(a)\) and \(1-v\) agree, and the archimedean positive parts vanish.
Inversion preserves height, and \(h(v)\le 2h(a)\) by conjugacy and subadditivity.
The two reciprocal estimates give coefficients \(2s\) and \(1-s\) for \(2h(a)\), and \(\max(2s,1-s)\) attains its minimum \(2/3\) at \(s=1/3\).
If \(Na\) is integral for a positive integer \(N\), then the finite contribution to \(h(a)\) is at most \(\log N\).

With \(T_1\) empty the normalized off-diagonal matrices have square \(-I\) and commute with class averaging.
The rank bound \(\operatorname{rank}R\le2q\) and the integral product of the nonzero eigenvalues of \(C^2+I\) give \(h=d-2k=O(q)\), including \(h=0\).
Applying \(\Pi\) and \(\Pi B_1\) recovers the two class coordinates through a matrix with bounded inverse because \(\|S_1\|=o(1)\).
The remaining subspace is invariant under \(B_1\) by \(B_1^2=-I\), and its new norm makes that action isometric.
These uniformly equivalent coordinates preserve the \(O(\varepsilon)\) perturbation estimate and bound the measure by \(O(q(\varepsilon+q\sqrt{\ell/d}))\).
An exterior eigenvalue has its whole minimal polynomial among the \(h\) remaining roots.
Degree one costs at least \(\log 2\), and in degree \(2\le D\le h\) the number is nonzero and nontorsion, so Voutier gives a contribution greater than \(2/\log^3(3D)\).
The upper bound is smaller for all sufficiently large \(d\).

Finally \(x^2\) has degree \(d>q\), excluding zero trace in a pair of \(DA\).
On the eigenspace at \(i\) the map \(C-DA\) is therefore injective, so there are at most \(q\) Jordan blocks there.
This gives the stated size requirement when \(S\ne\varnothing\).
The proof leaves the mixed and all-large possibilities open and makes no Task completion claim.

### Evidence and limits

The selected input reviews cover [the normal form and its estimates](Yin_R_G2447_v1.md#finding), [exterior norms](Yin_R_G1491_v1.md#finding) and [the reflected energy calculation](Yin_R_G0562_v765.md#finding).
This review checked the interfaces and the weighted extension used here without repeating the full earlier proof chains.
The source checks use the retained Smy08 unit for height normalization and the Vou96 unit for the statement of Corollary 2 in the author edition, Section 1, page 4.
The original external proofs were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0957_v10.md#origin) | Mixed action and absence of extra denominator or rank hypotheses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0957_v10.md#statement) | All assumptions, uniformity, (1), (2), common modulus, measure and height conclusions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0957_v10.md#comparison) | Schur form, trace norms, Hermitian dilation and (3)–(4). |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0957_v10.md#angles) | Discrepancy, pair eigenvalues, means and clipping in (5)–(7). |
| [Finding](#finding) | [Third roots](../../claims/Yin_C_G0957_v10.md#third) | Multiplicities, integral quotient and the two scales in (8)–(9). |
| [Finding](#finding) | [Fourth roots](../../claims/Yin_C_G0957_v10.md#fourth) | Lower and upper counts, small moduli and (2). |
| [Finding](#finding) | [Odd orders](../../claims/Yin_C_G0957_v10.md#sampling) | All nonidentity roots at every odd order in the stated range and (10). |
| [Finding](#finding) | [Multiplicity squares](../../claims/Yin_C_G0957_v10.md#atoms) | Phase transfer, irreducible factors, tent pullbacks, Poisson averaging and (11)–(13). |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0957_v10.md#edge) | Weighted discriminants, (14), aggregate arc counts and large moduli in (1). |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0957_v10.md#denominator) | Local heights, reciprocal estimates, arbitrary rank and integral multiples. |
| [Finding](#finding) | [All small](../../claims/Yin_C_G0957_v10.md#inversion) | Low-rank comparison, invariant coordinates, degree and measure estimates. |
| [Finding](#finding) | [Remaining cases](../../claims/Yin_C_G0957_v10.md#scope) | Geometric multiplicity, Jordan size and limits of the comparison. |
| [Finding](#finding) | [C957 v4 normal form](../../claims/Yin_C_G0957_v4.md#statement) | Hypotheses, class sizes, projection, weighted isometries and rank. |
| [Finding](#finding) | [C957 v4 alternatives](../../claims/Yin_C_G0957_v4.md#alternatives) | Oriented classes, determinant one, conjugate diagonal and strict modulus bounds. |
| [Finding](#finding) | [C957 v4 estimates](../../claims/Yin_C_G0957_v4.md#estimates) | Total class energy and the class mean bound (2). |
| [Finding](#finding) | [C926 v1 exterior powers](../../claims/Yin_C_G0926_v1.md#statement) | Singular value products for exterior norms and bounds on eigenvalue products. |
| [Finding](#finding) | [C345 v628 energy](../../claims/Yin_C_G0345_v628.md#energy) | Pair inequalities, smoothing and discriminant terms for the simple and weighted uses. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height, finite contributions and extension of the field. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the degree and full minimal polynomial of an exterior eigenvalue. |
