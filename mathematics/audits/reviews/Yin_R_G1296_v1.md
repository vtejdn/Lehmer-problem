---
author: Yin
---

# Review of compressing root angles onto the Farey grid

At 2026-12-10T21:27 UTC I independently examined the three sections of the completed G0147 version 44 candidate, SHA-256 D665674F584239237FFE0D12F764F9E7B909DCBD012FDF2B5A13C42F6DDDFDAE.
I worked on a different discriminant estimate for the same sampling question and developed the earlier absolute smoothing bound used here.
I had the common research question and the existing materials, and received the location of the completed candidate without development dialogue, an author explanation of this proof or a previous verdict.
I did not develop the row differences, the interpolation of root angles or the integer rounding in this candidate.

<a id="finding"></a>
## The sum of the Farey cell lengths controls compression of the logarithms

For the individual reflected root \(\beta\), the determinant on \(1,\beta,\ldots,\beta^{K-1}\) is a Vandermonde product with precisely the additional power \(\sum_{i=0}^{K-1}i(K-1-i)=K(K-1)(K-2)/6\).
I checked this factor before transferring the row bound from the determinant to \(V_K\), where its contribution is \(+e_K|\log|\alpha||\).
For each residue class modulo the selected \(q\) the forward-difference rows use only that class and original rows of smaller or equal index, with coefficient one on the last original row.
They therefore preserve the determinant even when the blocks have different lengths.
The geometric sum gives \(|1-\beta^{qj}|\le j|1-\beta^q|\le1/2\) for \(j<K\), at the indicated radial and angular thresholds.
The product of row norms then gains \(2^{-\sum_{i<K}\lfloor i/q\rfloor}\), where the exponent is bounded below by a constant times \(K^2/q\) for \(q\le K/2\).
Each root may use a different denominator because the determinant estimate is applied separately before multiplying over all roots.
The degree \(\sum_{j<K}j(K-j)=(K^3-K)/6\) gives exactly the exterior correction on taking the resultant with the original polynomial.
That resultant is a nonzero integer even with repeated roots, and the unit constant term gives the total radial logarithm \(2\mu\).
Dividing the resulting bound by \(K^2M\) gives the stated two terms, while the large radial deviations, \(q>K/2\), and \(K<2\) are covered by the respective elementary bounds.
For an interval between adjacent Farey fractions, the larger denominator exceeds \(\lfloor M\rfloor/2\), so \(1/(qr)\ll1/(qM)\) with \(q\) the smaller denominator, including wraparound and endpoints.

I checked the interpolation of \(k(t)=\log|1-e^{2\pi it}|\) at both endpoint singularities.
On a neighborhood of the cell of length \(O(g)\), subtracting \(\log g\) in every translated kernel leaves integrals of size \(O(g)\) uniformly in the interpolation fraction.
On its complement the linear and constant terms cancel, and integrating \(O(g^2/\operatorname{dist}(t,I)^2)\) costs \(O(g)\).
Large cell widths and interpolation fractions zero or one satisfy the same estimate.
For a monic unit, projecting the radii to one gives a nonnegative error of Haar integral \(\mu\), by the squared-distance identity and cancellation of the sum of the signed radial logarithms.
Summing the interpolants gives a common positive measure of total mass \(d\).
For each \(n\), summing over the \(n\) circle preimages folds the logarithm and the model exactly, and costs at most \(n\) in Haar \(L^1\) by change of variables.
The monic product identity holds in modulus and retains multiplicities at power collisions.

At radius \(1-M^{-2}\) the Haar smoothing loss is bounded by twice the lower-error constant per root because smoothing preserves its mean.
For the true power polynomial the arithmetic absolute smoothing bound applies with degree \(d\) and measure \(n\mu\), and its square-root term is bounded by a constant times \(n\mu+d\log(2M)/M^2\).
For the difference of the two potentials, positivity gives a sampled integral at most \(\|P_\rho*\sigma_M\|_\infty\) times its unsmoothed Haar \(L^1\) norm.
Thus the same model serves both spaces, and subtraction for \(n=2\) and \(n=1\) retains an \(O(\varepsilon_M)\) error on each space.
This comparison alone leaves open whether the two measures assign comparable first moments to the model itself.
For the cumulative rounding I obtained nonnegative integer increments summing to \(d\), with a periodic primitive of the signed error of absolute value at most \(1/2\).
The nonzero Fourier multiplier \(-1/(2|k|)\) for the logarithmic kernel and \(2\pi ik\) for differentiation give the claimed \(L^2\) bound \(\pi/2\), also for these signed real atomic weights.
Folding and smoothing preserve the asserted error order.
The resulting roots of unity give algebraic integer coefficients in a cyclotomic field, with orbit constancy required to obtain rational integer coefficients.
I found no gap in the three statements or in these applications of the cited estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Width of Farey cells](../../claims/Yin_C_G0147_v44.md#width) | All early cutoffs, determinant and monomial, radial charges, original nonzero resultant and the sum of cell lengths. |
| [Finding](#finding) | [Compression of all powers](../../claims/Yin_C_G0147_v44.md#compression) | Uniform local interpolation, radial projection, nonnegative masses and full-list folding. |
| [Finding](#finding) | [Common sampled model](../../claims/Yin_C_G0147_v44.md#samples) | Both smoothed absolute error bounds, quotient, critical radius and integer rounding with its coefficient field. |
| [Finding](#finding) | [Disk Vandermonde bound](../../claims/Yin_C_G0147_v6.md#harmonic) | Control of the cyclotomic product at the reflected roots not receiving the row improvement. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Exact Haar absolute cost for every monic polynomial of unit constant term. |
| [Finding](#finding) | [Power folding](../../claims/Yin_C_G0917_v7.md#transfer) | Full-list fiber factorization, extended directly to all integer powers by the binomial product. |
| [Finding](#finding) | [Absolute sampled smoothing](../../claims/Yin_C_G0147_v41.md#smoothing) | Farey mean at the fixed radius for the integral full power polynomial, including the mixed square-root term. |
| [Finding](#finding) | [Farey Poisson density](../../claims/Yin_C_G0147_v33.md#transfer) | Uniform pointwise bound on the smoothed sampling measure and its application to the absolute error. |
| [Finding](#finding) | [Angular logarithm and Hilbert transform](../../claims/Yin_C_G0917_v2.md#angular) | Fourier multiplier and constant for the periodic primitive of the rounding error. |
