---
author: Yin
---

# Independent review of successive minima for a weighted polynomial norm

<a id="finding"></a>
## Finding on the full argument of Yin_C_G0933_v208

I find the full argument of [Yin_C_G0933_v208](../../claims/Yin_C_G0933_v208.md#statement) valid, including (3) for every minimizer and both bounds in (4).
I reviewed the text on 2026-12-28T13:22 UTC as an isolated agent for Yin with no role in developing the proof.
The supplied revision before assessment had SHA-256 C3DD2630A02B379556CD6898C4761B7CB0DB590E4F3B90073D53F97A409DC1CD.
I formed and reported my initial findings from that text and the relevant mathematical passages of its inputs before consulting dependency decisions, prior reviews or the comparison sources.
This review covers the intermediate result and its mathematical motivation.
It leaves the strategy, Task decisions and any conclusion about Lehmer's problem outside its scope.

### Pairings and simultaneous divisibility

For each fixed finite input, the strict disk condition gives geometric decay of the Fourier coefficients.
Conjugate pairing makes each logarithm even and the positive frequencies of each Poisson kernel equal to \(-2n\) times those of the corresponding logarithm.
This yields the sign in \(\int p_i h_j\,d\nu=-A_{ij}\), a real positive semidefinite Gram matrix and \(M\ge1\).
In (5) reflection gives equality for a mixed pair of roots and reduces the other cases to the nonnegative difference \((1-|w_\alpha|^2)(1-|w_\beta|^2)\) of the squared disk expressions.
Radial contraction costs at most \(s_{i,\alpha}/2\) per pair by subtracting the squared expressions in the radial inequality.
For a boundary zero of \(Q\), the logarithmic Fourier coefficients of its radial approximations are dominated in absolute value by \(1/(2|n|)\) for \(n\ne0\), so the Poisson pairing passes to the limit in \(L^2\).
The leading coefficient contributes its log modulus once after division by \(d_i\), exactly as in the monic resultant formula, including constant \(Q\).
The boundary calculation gives a nonnegative integrable remainder \(r_j\) of mean \(\delta_j/d_j\).
Its integral against \(p_i\) lies in \([0,Mc]\), and (5) with \(Q=P_j\) for \(i\ne j\) gives \(A_{ij}\le e_i+e_j\le2a\).

The strictly positive continuous weight defines a Euclidean norm on the real coefficient space.
Jensen with Haar measure gives the nonnegativity of the normalized log minima, including when a polynomial vanishes on the circle.
For nonzero \(G\), monicity and distinct irreducibility give the integral factorization in the claim.
In (8) the loss before density normalization is at most \(a\deg Q/N+Mc\sum_i v_i\le a+Mc\), since \(\deg Q/N+\sum_i v_i<1\).
The bound \(p_i\le M\) accounts for \((\log M)/(2N)\).
For \(t>y+\epsilon\), coercivity gives a minimizer, and comparison with \(u\) bounds every minimizing mass by one.
At each coordinate with \(w_i=z_i-v_i>0\), stationarity and (8) give \((Aw)_i<-2a\).
If \(w^+\ne0\), multiplication by \(w^+\) gives a strict upper bound contradicting the lower bound \(-2a\sum_i w_i^+\) from positive semidefiniteness, disjoint supports and \(\sum_i w_i^-\le1\).
Only the upper bound on the off-diagonal entries enters, even when \(A\) is singular or \(a=0\).
Thus \(k_i\ge\lceil Nz_i/d_i\rceil\) simultaneously, and zero is divisible by every prescribed product.

### Tail comparison and volume

At \(t=0\) the choice \(u\) attains zero.
Concavity, monotonicity and \(F(t)\le t\sum_i u_i\) bound all slopes between zero and one.
Expansion at the zero vector gives the eventual constant \(u^{\mathsf T}Au/2\), so the right derivative integrates to this value.
The right derivative is right continuous, including at zero by the finite slope bound and the secant inequalities.
Every minimizer at positive \(t\) bounds the right derivative from above by its mass.
If the compulsory product has degree \(D\), the fraction of successive minima above the cutoff is at least \(\min(1,D/N)\), which dominates that mass even for \(D\ge N\).
This also handles \(N=1\) and equality in the closed norm ball.
Taking \(t\downarrow y+\epsilon\) therefore gives the stated weak inequality at the endpoint without assuming a unique optimizer.

I checked the finite determinant estimate for each fixed \(N\).
For a polynomial factor \(O\) of degree \(p>0\), normalized at zero and zero-free on the closed disk, the first \(N\) columns of its triangular convolution matrix of size \(N+p\) contain all coefficients of the \(N\) shifts.
The determinant of the leading \(N\)-by-\(N\) Gram block equals the complementary principal minor of the inverse Gram matrix, since the triangular matrix has determinant one.
That complementary block is the Gram matrix of the last \(p\) inverse rows.
Extending their coefficient sums to infinity adds positive semidefinite terms and gives the reversed monomial Gram matrix for \(1/|O|^2\).
The geometric kernels and the squared Vandermonde cancellation in the covariance formula give determinant \(\exp\big(\sum_{n>0}n|[z^n]\log O|^2\big)\), including repeated interior nodes by continuity.
For \(O=1\) the determinant is one.
The analytic factor in (9) is zero-free on a disk of radius greater than one, with constant term one and log coefficients \(-2N\widehat H(n)\) for \(n>0\).
Taylor approximation on a slightly larger closed disk preserves nonvanishing eventually, and the normalized logarithms converge there by the series for the logarithm of the ratio.
Cauchy's estimate supplies a summable majorant for the weighted squared coefficients while uniform convergence on the circle gives convergence of the Gram entries.
The positive and negative frequencies contribute equally to (1), giving the factor \(N^2\) in (9).
This proof requires no uniform approximation in the inputs or in \(N\).

Conjugation symmetry makes the Gram matrix real, and the monomial lattice in orthonormal coordinates has covolume \(\sqrt{\det T_N}\).
The unit ball contains a cube of volume \((2/\sqrt N)^N\), so Minkowski's product inequality gives the loss \((\log N)/(2N)\) after taking logs and dividing by \(N^2\).
The integral of \(L\) is exactly the normalized log product.
The integral of \((Z-L)_+\) is bounded by \(\int_0^\epsilon Z\le\epsilon\), which accounts for the factor two in the absolute error.
For \(u_1=1\) the scalar optimizer is \((1-t/A_{11})_+\) when \(A_{11}>0\), and the value function vanishes identically when \(A_{11}=0\).
For one input with no circle root and no displacement the error bound reduces to \(6a+(\log M+\tfrac12\log N)/N\).
The estimates introduce no extra factor depending on the number of inputs and give no further arithmetic restriction on the remaining quotient.

### Source checks and limits

The cited sources support the uses made of them.
I checked Deninger's Haar convention on page 1 of arXiv:0905.0604v1 and the one-variable root formula in the linked unit, using total logarithmic measure throughout.
I checked and accept Henk's Definition 1.1 and Theorem 1.3 on pages 1–2 of arXiv:math/0204158v1 for the full-rank real lattice and symmetric unit ball above.
I did not audit Henk's proof.
Ringer's Lemma I.1.3 pairs a density with a logarithm and charges multiplicity, and the proof of Proposition I.2.3 uses two independent directions and a single short vector.
I checked these comparisons in Hexagon 2612.06106v1, pages 7–8 and 10–11, without relying on or certifying the multivariate results.
I checked the relevant bindings and calculations in [R2509](Yin_R_G2509_v1.md#finding), [R1625](Yin_R_G1625_v1.md#finding), [R1337](Yin_R_G1337_v1.md#finding) and [R1327](Yin_R_G1327_v1.md#finding) after my initial findings.
R1625 also supplies the attribution of the strong Szegő estimate to Simon's Theorem 1.1 and the determinant identities to Krattenthaler's formulas (2.1) and (2.7).
I used the finite proof above and did not recheck those external proofs or unrelated parts of the supporting claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0933_v208.md#origin) | One-variable divisibility and comparison with Ringer's density and determinant method. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v208.md#statement) | All admissible inputs, displacements, weights and positive integral dimensions, (1)–(4) for all stated thresholds and minimizers, and both scalar cases. |
| [Finding](#finding) | [Pairings](../../claims/Yin_C_G0933_v208.md#pairing) | Fourier normalization, resultant and boundary cases, remainder and one-sided estimate (5)–(7). |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0933_v208.md#dimension) | Both Jensen bounds, (8), minimizers, signed vector argument, rounding and zero. |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G0933_v208.md#distribution) | Right derivative, dimension, (9), volume, tail integrals and scalar minimization. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v208.md#scope) | Undisplaced specialization and limits of the compulsory-factor argument. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and the root formula with circle zeros. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v1020.md#energy) | Pairwise distance in all root configurations and radial contraction. |
| [Finding](#finding) | [Analytic factor](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Normalized zero-free analytic factor, finite determinant estimate and passage from polynomial factors. |
| [Finding](#finding) | [Finite sections](../../claims/Yin_C_G0147_v84.md#section) | Complementary minor and completion for any normalized zero-free polynomial factor. |
| [Finding](#finding) | [Inverse covariance](../../claims/Yin_C_G0147_v74.md#covariance) | Kernel determinant, basis change and continuity at repeated nodes. |
| [Finding](#finding) | [Minkowski bound](../literature/Hen02/Yin_U001.md#minima) | Successive minima, full-rank product bound and inscribed cube. |
| [Finding](#finding) | [Directional energy](../literature/Rin26/readme.md#obstacle) | Comparison only with the density, multiplicity cost and two-direction method. |
| [Finding](#finding) | [Ringer, Lemma I.1.3](../../literature/pdf/Rin26--hexagon-v1.pdf#page=7) | Pages 7–8 on the density and mixed resultant. |
| [Finding](#finding) | [Ringer, Proposition I.2.3](../../literature/pdf/Rin26--hexagon-v1.pdf#page=10) | Pages 10–11 on independent covectors, the determinant and one short vector. |
