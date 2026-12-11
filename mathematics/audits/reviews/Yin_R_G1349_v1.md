---
author: Yin
---

# Review of the weighted Bezout projection and its prediction bounds

On 2026-12-11 at 01:51 UTC, a separate agent reviewed the three sections of G0147 v96 for Yin.
The reviewer previously examined the prediction argument of v84 and had no role in developing v96.
The review used the fixed proof and its direct mathematical inputs without development notes, author explanations or earlier findings on v96.

<a id="finding"></a>
## The Hardy projection controls the singular values and the linear prediction section

The two columns of \(U\) are pointwise orthonormal, and the strict positivity of the weight follows from the absence of a common zero.
For \(P=U^*\Pi U\), taking the first diagonal block of \(P^2=P=P^*\) gives \(P_{12}P_{12}^*=P_{11}(I-P_{11})\).
The spectrum of \(P_{11}\) is contained in \([0,1]\), hence \(\|P_{12}\|\le1/2\).
The damped Hardy kernel between the first column at \(z\) and the second at \(w\) has numerator \(-\overline{F(z)G(w)-G(z)F(w)}\) before division by the square roots of the two weights.
On the unit circle, \((\bar z-\bar w)/(1-z\bar w)=\bar z\) off the diagonal.
For \(r\ge1/2\) the analogous quotient with denominator \(1-rz\bar w\) has modulus at most \(\sqrt2\), so the kernels converge in Hilbert–Schmidt norm and the strong multiplier limit identifies the intended block.

Removing the unimodular factor and conjugating the input and output spaces leaves the integral kernel \(b(z,w)/\sqrt{W(z)W(w)}\).
If \(V\) synthesizes the columns \(z^j/\sqrt W\), this operator is \(VB(\bar V)^*\), with \(\bar V\) synthesizing their conjugates.
The two Gram matrices are \(T\) and \(\bar T\), respectively, and both are positive definite.
Their polar decompositions therefore leave \(T^{1/2}B\bar T^{1/2}\) between two isometries, preserving every nonzero singular value.
At distinct roots of a degree-\(d\) input \(F\), the double evaluation matrix of \(b\) has diagonal \(F'(x_i)G(x_i)\).
In its determinant, the product of the derivatives contributes \(\lvert\operatorname{lc}(F)\rvert^d\) times the squared absolute Vandermonde, which cancels the evaluation determinants.
This gives exactly the extra power \(d-\deg G\) of the leading coefficient relative to the ordinary absolute resultant, also when \(G\) is constant.
Continuity on coefficients with the prescribed maximal degree handles repeated roots, and coprimality makes the determinant nonzero.
The product of singular values equals \(R_d\det T\).
For \(1,z^d\) the anti-diagonal coefficient matrix and \(T=I/2\) give equality at every singular value.

Strict positivity makes the normalized scalar spectral factor zero-free on the closed disk, and the circle mean of \(\log W\) determines its multiplier.
Padding an outer factor of degree less than \(d\) with zero disk parameters preserves it.
The Cauchy determinant for the \(d\) inverse-weight columns gives \(\det T=K^{-2d}\prod_{i,j}(1-\bar\beta_i\beta_j)^{-1}=K^{-2d}e^S\), including repeated and zero parameters by continuity.
Combining it with the singular-value product gives the precise signs and the factor \(2^d\) in (2).
The v84 energy inequality is the earlier real reciprocal case.
For the general weight, lower triangular convolution by \(O\), followed by completion of the complementary covariance minor, gives \(\Delta_N/K^{2n}\le e^S\).
Conjugate reversal identifies consecutive determinant ratios with the constant-one minima, which decrease and are bounded below by \(K^2\).
It follows that \(E_N/K^2\le e^{S/n}\).
The same v84 construction uses the spectral factor of the sum of the squared moduli of the first \(n\) orthonormal polynomials and Bessel's bound \(n+d\), giving one predictor for the stated supremum estimate over complex coefficients.
For an even weight the positive normalization makes the factor real.
At \(n=d\) the energy bound from (2) gives exactly (3), including the empty determinant at \(d=1\).

In a reduced signed comparison, removing a common constant-one integral factor subtracts twice its nonnegative logarithmic measure from the sum of the two measures.
Before reduction the sum is \(k\mu W_0\), also with a signed cyclotomic correction, which costs zero.
The largest powered-root modulus in the largest active exponent survives all other exponents and all cyclotomic factors, so the reduced pair has maximal degree at least one.
Writing \(A=m(F)+m(G)\) gives \(\lvert\int g\rvert\le A\), and \(\int |g|\) differs from \(Y\) by at most \(A\).
The pointwise hyperbolic cosine identity now yields \(Y\le\log K^2\le Y+2A+\log 2\).
Integral coprime inputs have \(R_d\ge1\), so (3) places \(\log E_{d-1}\) between \(Y\) and \(2(Y+2vW_0+\log2)-\log2\).
The resulting equivalence is uniform even when the correction is chosen for the single exponent.
In the v95 application the row and the base correction must be shared across exponents, and the input retains the hypothesis on quotients of distinct roots.
An upper bound on log ratios at the prime outputs gives the required upper bounds on their \(Y\)'s, and the lower bound on the parent \(Y_m\) transfers to its log ratio.
The v95 density and prime-exception counts carry their polynomial initial-rate hypothesis.

For the integer family, take a first linear combination of degree \(d\) and choose a second outside the finitely many evaluation hyperplanes at its roots.
Each hyperplane is proper because the family has no common root, and the first polynomial's leading term already excludes a common homogeneous zero at infinity.
The determinant polynomial in the two rows therefore has a nonzero integer coefficient and bidegree \((d,d)\).
Fourier extraction on the coordinate torus of radius \(h^{-1/2}\) gives a lower bound \(h^{-d}\) for its maximum there.
These rows have unit length, and subtracting the complex orthogonal projection of the second onto the first leaves every Bezout coefficient unchanged by alternation.
The remaining row is nonzero at the chosen determinant value, and its normalization increases or preserves that value.
Orthogonal rows give \(|F_a|^2+|F_b|^2\le W\) by Bessel's inequality, using their conjugates as coefficient-space test vectors.
If the padded determinant is nonzero the pair attains maximal degree \(d\) and is coprime, so its inverse-weight Gram matrix dominates that for \(W\).
Determinant monotonicity then gives \(R_*\det T\le2^{-d}\).
Combining this with the lower bound for \(R_*\) and the scalar covariance and prediction estimates proves (4).
A homogeneous coprime coordinate pair gives \(R_*\ge1\) by integrality, while in the stated triple the three pairwise root intersections are \(\{0\},\{1\},\{-1\}\) with empty total intersection.
Thus (4) covers families with a fixed number of inputs even when each coordinate pair has a common root.
Scalar Fejér–Riesz factorization was checked at accepted-statement and applicability depth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted Bezout projection](../../claims/Yin_C_G0147_v96.md#projection) | Projection norm, damped kernel and phase, conjugate Gram matrices, exact singular values, sharp example and unequal-degree resultant. |
| [Finding](#finding) | [Prediction for a signed comparison](../../claims/Yin_C_G0147_v96.md#sections) | Energy identity, complex covariance and supremum bounds, degree-\(d-1\) ratio, signed correction, measure budget and v95 transfer. |
| [Finding](#finding) | [Several polynomial values](../../claims/Yin_C_G0147_v96.md#several) | Homogeneous coprimality, Fourier extraction, orthonormalization of two rows, weight comparison and the family without a coprime coordinate pair. |
| [Finding](#finding) | [Scalar Fejér–Riesz theorem](../literature/DR10/Yin_U001.md#dr10-u001) | Complex scalar factors and their degree, normalized with no closed-disk zeros for strictly positive weights. |
| [Finding](#finding) | [Inverse-weight covariance](../../claims/Yin_C_G0147_v74.md#covariance) | Finite Cauchy determinant with complex disk parameters, repetitions, zero padding and logarithmic expansion. |
| [Finding](#finding) | [Earlier energy inequality](../../claims/Yin_C_G0147_v84.md#energy) | Comparison with the real equal-degree monic reciprocal resultant estimate. |
| [Finding](#finding) | [Finite covariance compression](../../claims/Yin_C_G0147_v84.md#section) | Complex adjoints in the completed minor, determinant quotient, degree scale and lower bound. |
| [Finding](#finding) | [Supremum predictor](../../claims/Yin_C_G0147_v84.md#supremum) | Bessel inequality, normalized scalar factor, one simultaneous witness and the even-weight reality assertion. |
| [Finding](#finding) | [Powered signed row](../../claims/Yin_C_G0147_v87.md#row) | Full powers, constant-one integral factors, surviving extreme modulus, nonzero degree and total logarithmic measure budget. |
| [Finding](#finding) | [Distinct-prime estimate](../../claims/Yin_C_G0147_v95.md#primes) | Shared row and correction, hypothesis on root quotients and transfer of the bounds between the prime outputs and the parent exponent. |
| [Finding](#finding) | [Prime exceptions and conditional density](../../claims/Yin_C_G0147_v95.md#conditioned) | The polynomial initial-rate restriction, counts on primes and upper densities of small norms inherited by the reduced determinant ratios. |
