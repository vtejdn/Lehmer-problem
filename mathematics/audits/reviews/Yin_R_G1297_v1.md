---
author: Yin
---

# Review of the discriminant bound for Farey sampling of power logarithms

On 2026-12-10 at 21:26 UTC I independently checked the three sections of the completed G0147 version 45 candidate.
I had reviewed the separate fixed Pisot seed result and had worked with plastic Salem examples and Farey sampling in other claims.
I did not develop the discriminant transport estimate or its derivative-product application here.
The candidate and its cited inputs supplied the proof to be checked, without development dialogue or author explanations about this proof.

<a id="finding"></a>
## Both smoothing costs, the sampling energy and the fixed-seed Salem application give the claimed bounds

Squaring the Hadamard bound on the Vandermonde determinant gives the stated nonnegative deficit \(\Delta\), using the original squarefree monic polynomial.
On the circle an original root \(\alpha\) gives the factor \(1-\bar\alpha e(t)\) in absolute value when \(|\alpha|\le1\), and \(|\alpha||1-e(t)/\alpha|\) otherwise.
The reflected parameters therefore give the indicated \(b_j^a\) after taking a power, including the value zero when a root vanishes.
Expanding the square in \(\sum_{h\ge1}r^h|S_h|^2/h\) and summing the scalar series gives the negative logarithmic sum over ordered pairs.
For \(|z|\le1\), the difference \(|1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)\) is nonnegative.
The cross pairs with one exterior and one interior root give equality in the stated reflection bound, and for two roots on the same side it follows from the disk inequality after inversion if necessary.
Each \(\max(1,|\alpha|)\) occurs \(2(d-1)\) times in the off-diagonal denominators and the ordered distances produce exactly \(\log|\operatorname{disc}P|\).
The \(d\) diagonal terms contribute at most \(d\log(1/(1-r))\).
At \(r=e^{-2/d}\) the diagonal contribution is at most \(d\log d+O(d)\) and the last term in (2) is \(d-1\).
The Fourier seminorm of \(u_a\) is precisely \(a/2\) times the subsum of this series at positive multiples of \(a\).
This gives (1) without requiring squarefreeness of a powered list.

For the sample replacement at \(r_a=e^{-a/d}\), the absolute Haar error is at most \(2a\), by the zero signed change in the mean and the pointwise lower bound \(-a\).
In the primitive sum the full powered polynomial is monic integral and has no torsion root, so the unsmoothed signed log sum is nonnegative at every order.
The weighted determinant proof in version 41 permits this general radius before choosing its final radius there.
Its parameters here are full-list degree \(d\), measure \(a\mu\), \(d\log(1/r_a)=a\), and \(K=2M\).
The lower bound \(w_m^K\gg M\) and \(Z_M\asymp M^2\) give Farey absolute error \(O(a(1+\mu)+d\log(2M)/M^2)\), as claimed.

In the normalized double integral for the fractional Sobolev seminorm, a frequency \(k\ne0\) contributes exactly \(|k|\), since the divided difference of the circle character gives a geometric sum with \(|k|\) distinct frequencies.
This proves the normalization and the two-coordinate Lipschitz composition bound with coefficient two after squaring.
The derivative bound \(O(d^2)\) uses \(1-r_a\gg1/d\) for \(a=1,2\).
For \(\nu\), smoothing by \(1-\varepsilon\) gives the factor \(r^{|k|}\) in the squared Fourier coefficients with \(r=(1-\varepsilon)^2\).
Summing both frequency signs contributes the factor two in (4).
The ordered off-diagonal distances again yield the discriminant, now of the squarefree integer Farey product, so its term has a favorable sign.
The diagonal cost is \(O(\log M/Z_M)\) at \(\varepsilon=M^{-6}\), and \(-\log r=O(M^{-6})\).
The zero Fourier mode cancels in the sampling difference even for an arbitrarily translated test.
Fourier Cauchy–Schwarz gives the asserted smooth error, and convolution back to the atomic grid costs at most \(O(d^2M^{-6}\log(2M))\) by the first absolute Poisson moment.
The floor at the stated cutoff with \(M\ge2\) preserves the comparison \(M\asymp_L\sqrt{d\log(2d)}\).
Combining these estimates gives (3), including arbitrary threshold translations and the two signs of the logarithmic quotient.
At bounded measure the integrality of the nonzero discriminant yields \(\Delta\le d\log d+O(d)\), and rearranging (3) when the error diverges gives the asserted quadratic necessary deficit.

The fixed-seed source supplies, eventually for either fixed sign, one actual Salem minimum, one reciprocal exterior/interior pair, and only simple cyclotomic cofactors of bounded order and number.
Thus \(d_n=n+O_f(1)\), the cofactor is uniformly bounded on the closed disk, and \(\lambda_n\to\theta>1\).
For every circle root of \(P_n\) the term \(nz^{n-1}f(z)\) in \(F_n'\) dominates the uniformly bounded remainder because \(f\) has positive minimum modulus on the circle.
Division by the nonvanishing cofactor gives \(|P_n'(z)|\gg_f n\).
On a fixed disk inside the unit circle that contains \(\lambda_n^{-1}\) eventually, the derivative of \(X^nf\) tends uniformly to zero.
The root of \(f^*\) at \(\theta^{-1}\) is simple, hence evaluation and cofactor division give \(|P_n'(\lambda_n^{-1})|\gg_f1\).
At a reciprocal pair, differentiation gives \(|P_n'(\lambda_n)|=\lambda_n^{d_n-2}|P_n'(\lambda_n^{-1})|\).
The product over all roots is the absolute discriminant, providing the lower bound with \(d_n-2\) circle factors.
Since \(d_n=n+O_f(1)\), this is \(d_n\log d_n-O_f(d_n)\) in logarithmic form.
Hadamard and bounded \(\log\lambda_n\) give the matching upper allowance.
This establishes bounded sampling error on the stated fixed-seed families, without uniformity as the seed varies.
I found no gap in the three sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reflected discriminant energy](../../claims/Yin_C_G0147_v45.md#energy) | Full root multiplicities, reflected factors, signs, diagonal and the powered subsum. |
| [Finding](#finding) | [Two-sided Lipschitz transport](../../claims/Yin_C_G0147_v45.md#transport) | Two smoothing radii, Farey determinant, Sobolev normalization, sampling cost, thresholds and bounded-measure consequences. |
| [Finding](#finding) | [Pisot completions](../../claims/Yin_C_G0147_v45.md#salem) | Uniform derivative bounds at all three root types, cofactor control and actual discriminant asymptotics. |
| [Finding](#finding) | [Original reflected energy estimate](../../claims/Yin_C_G0345_v151.md#energy) | Actual polynomial discriminant and reflected ordered pair normalization. |
| [Finding](#finding) | [Weighted primitive smoothing](../../claims/Yin_C_G0147_v41.md#smoothing) | Integer resultant lower bound and the general-radius determinant step before specialization. |
| [Finding](#finding) | [Fixed Pisot factorization](../../claims/Yin_C_G0147_v26.md#seed) | One reciprocal off-circle pair, finite simple cyclotomic cofactors and convergence to the Pisot root. |
