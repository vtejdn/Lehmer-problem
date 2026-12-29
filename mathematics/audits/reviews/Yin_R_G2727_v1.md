---
author: Yin
---

# Polynomial maxima on a recurrence lattice with forbidden residues

<a id="finding"></a>
## Independent check of the sampling inequality

At 2026-12-29T18:35 UTC I found the full argument of [C986 v9](../../claims/Yin_C_G0986_v9.md#statement) sufficient for (3) and its stated consequences.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed and reported my initial findings from the supplied version with SHA-256 FABBA38C6A3AF17C9E72CA2689849A2DA8DB7134E627923A8ABCB9EE451FF1F0 before reading prior assessments or source evidence.
I then checked the mathematical inputs and their applicability without consulting development discussions or earlier review arguments.

### The recurrence and the invariant kernels

The first \(d\) entries are free and the map to the coefficients of \(Q_x\) is unit triangular.
For distinct roots \(\alpha_i\), the Hankel matrix factors as the Vandermonde matrix times the diagonal matrix of the partial fraction coefficients times the transposed Vandermonde matrix.
The absolute product of the partial fraction denominators equals the absolute discriminant because \(\prod_i|\alpha_i|=1\).
Inversion permutes the roots, so the determinant in modulus is the resultant in modulus even when some coefficients vanish.
This argument works for real solutions without any condition on degrees of powers.
Modulo a prime the resultant is the determinant of multiplication by the numerator in the polynomial quotient.
Invertibility is equivalent to coprimality with the reduced polynomial, hence to avoidance of zero in each distinct residue field even for repeated factors.

At a single prime the product of the distinct factors selected has degree at most \(d\), so representatives fit in the numerator space.
Combining coefficients across primes gives each joint fiber the claimed index \(m\).
The shift preserves its kernel because \(z\) is a unit in every field and the shift acts there by \(z^{-1}\).
Equality of indices gives an automorphism of the kernel even when a nonzero prescribed fiber moves.
Its rational span and real metric are unchanged, so irreducibility and the one-step expansion bound still apply.
The jump inequality bounds the full spread by \(\rho_N\), including the case of one slope.
The mean shifts by \((\log m)/d\) and duality reverses and negates the slopes, giving (5).
The Gram bound and \(\delta\ge1\) give \(h_N\le(\tfrac12+o(1))\log d\) along (1).
Decreasing increments give \(\rho_N\le dh_N/(N-d)=o(\log d)\).

### Gaussian moments and truncation

After normalization, the two rescaled real directions put the full real parameter square in \(K\).
For \(n=2k>0\) the sum of the coefficient norms of the univariate Lagrange basis is bounded by \(2^n n^n/n!\).
Applying the bound twice costs \(e^{O_C(d)}\), with total degree still at most \(2k\) by exact interpolation.
The constant case needs no coefficient estimate.
Completing the square shifts the dual phase by \(-\mathrm i s^2\langle \omega,b'\rangle\), giving the stated complex argument on differentiation.
At each fixed \(d\) polynomial multiples of summable Gaussians dominate the derivatives uniformly near zero, and \(\operatorname{vol}L=m e^{g_N}\) gives the normalization \(1/m\).
The bound \(s/U\le1/\sqrt d\) permits the half-exponent absorption uniformly in \(L_0\ge1\).

For \(a\le d^{c_1}\) the ratio \(s/(ab)\) is at least \(d^{B-\beta-1-c_1-o(1)}\) for each fixed \(L_0\).
Its exponent exceeds \(1/2\) by a fixed margin.
Each nonzero dual vector has length at least \(1/(ab)\) by the rank-one bound, and (B) at width \(2/s\) absorbs the remaining sum after reserving a quarter of the original exponent.
This gives an absolute error inside (6) smaller than \(e^{-d^{1+\xi}}\) for sufficiently small fixed \(\xi>0\).
For \(a>d^{c_1}\) use (B) on \(L\) at width \(\sqrt2 s\) and the centered maximum.
In (7), \(e^{h_N}/s\le d^{1+\beta-B+o(1)}\) and \(e^{\rho_N}/a\le d^{-c_1+o(1)}\), sufficient regardless of the size of the largest prime.

For \(p\le\sqrt d\) the tilted contribution is \(O(\sqrt d\log d)\) in total, and for \(\sqrt d<p\le d\) it is \(O(1)\) per prime.
Above \(d\) the higher degrees contribute \(O(d^{2\tau})=O(1)\).
For linear factors, partial summation over \(d<p\le X=d^A\log d\) gives \(\log(\log X/\log d)+o(1)=\log A+o(1)\) for the prime reciprocal sum, also when \(A=1\).
The tilt there is at most \(X^\tau=e+o(1)\), and the remaining at most \(d^{A+1}\) factors cost \(O(d/\log d)\).
The squared reciprocals sum to \(o(d)\) by the small-prime estimate and \(d\sum_{n>d}n^{-2}=O(1)\).

In the ordered expansion every retained subset occurs once and a stopped prefix contributes at most its intersection indicator in absolute value.
The independent boundary mass relative to \(\nu\) is at most \(\exp(d((e+1)\log A-c_0/A+o(1)))\), exponentially small by strictness.
Nonnegativity permits the same boundary comparison for the lattice moments where (6) holds.
Their absolute errors cost at most an extra factor \(e^{O(d)}\) on summation.
Larger boundary indices have at most \(d^{A+1}D_0\prod_i(1+q_i^{-1})\) prefixes, so (7) gives \(d^{-(c_1-c_0)d+o(d)}\) even after division by \(\nu\).
This separates the two errors in (9) without assuming a lower bound for each \(I_s(v)\).
With no conditions the boundary is empty and \(\nu=1\).

### Common interpolation parameter and number of points

At the squared nodes the ratio of the absolute basis coefficient at \(j^2\) to that at zero is \(2x(n!)^2/((x+j^2)(n-j)!(n+j)!)\).
The two decreasing integrands in the proof of (11) each integrate to \(\pi\sqrt x\), giving the factor \(e^{2\pi\sqrt x}\) with \(2\pi\sqrt2<9\).
Averaging the square over \(u,G\) preserves the degree bound \(2k\) and the value one at zero.
One common \(t\ge\eta\) therefore works for the averaged moment, whose lower bound \(e^{-18k\sqrt\eta}\) absorbs the additive error in (9).

The center has coordinate margin at least \(tU/2\), so the reserved quarter-exponent pays \(\pi L_0^2d/16\) outside \(K\).
The constant-polynomial dual estimate extends to larger widths and arbitrary centers by monotonicity of the absolute frequency bounds.
This justifies both the tail sum at \(2s\) and the pointwise bound at \(2s_0\).
The preceding absorption cost is independent of \(L_0\), so the tail can be made exponentially small relative to \(\nu e^{-18k\sqrt\eta}\).
For \(k\ge1\) the threshold leaves the factor \(1-e^{-42k\sqrt\eta}\gg d^{-\beta/2}\), which dominates the relative errors uniformly down to the endpoint.
For \(k=0\) the restricted mass suffices.
Dividing by the weight bound \(2(2/t)^d/Q\) gives (3) for each polynomial separately.

For \(D\) the numerator one proves nonvanishing, and the degree is \(d\).
Taking \(d\)-th roots gives the asserted limit for \(\eta=d^{-\beta}\) and a positive constant for \(\eta=1/2\).
At \(B=2\), \(1.51+3.72\cdot1.12\cdot0.114<2\), and the cube estimate leaves at least \((1.49-o(1))d\log d\) in the logarithm of the first count.
The lengths in C986 v5 use \(N=d\lfloor a'\log d\rfloor\) with \(a'=\min(\mu^{-1/2},\log d)\), which satisfies \(a'\to\infty\) and \(a'\mu\to0\) on shrinking records.
This verifies the conditional application of (1) without asserting the existence of those records.

### Evidence and limits

I checked the cited project results at their indicated uses and the two recorded external statements at the scopes below.
The recorded DLMF formula applies to both sets of distinct nodes, and Kedlaya's Theorem 4 at modulus one gives the required prime count by taking the error exponent greater than one.
I used those source inspections without a new examination of the originals or their proofs.
The multiplication criterion of C986 v7 is verified above and its charging argument is a comparison only.
The proof uses no distribution estimate from that version.
I did not re-audit the entire proofs of earlier Claims, review a Task for completion or check simultaneous maximization for different polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0986_v9.md#statement) | All sequences in (1), fixed parameters in (2), arbitrary prime sizes and values, every nonzero polynomial of degree at most \(Cd\), the full range of \(\eta\), (3) and the determinant consequences. |
| [Finding](#finding) | [Lattices](../../claims/Yin_C_G0986_v9.md#lattice) | All subsets, joint fibers, shift on kernels, growth, spread and dual estimates (4) and (5). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0986_v9.md#moment) | Coefficient bounds, dual phase, normalization, uniform scale and degree ranges, both index ranges in (6) and (7). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0986_v9.md#density) | All prime and degree ranges in (8), tilt, squared reciprocals and \(A=1\). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0986_v9.md#sieve) | Stopped expansion, independent comparison, number and errors of boundary terms, (9) and (10). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0986_v9.md#interpolation) | Nodes, integrals, common scale for the average, both moments in (12). |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0986_v9.md#cube) | Uniform tail, threshold, constant polynomial, charge per point and nonvanishing of the determinant. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Integral continuation in both directions and the free first \(d\) coordinates. |
| [Finding](#finding) | [Hankel factorization](../../claims/Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde calculation alone, allowing zero coefficients. |
| [Finding](#finding) | [Partial fractions](../../claims/Yin_C_G0986_v4.md#example) | Reduced numerator and discriminant cancellation for reciprocal polynomials. |
| [Finding](#finding) | [Multiplication criterion](../../claims/Yin_C_G0986_v7.md#primes) | Reduction modulo repeated factors, checked directly without its prime count restriction. |
| [Finding](#finding) | [Counting comparison](../../claims/Yin_C_G0986_v7.md#population) | Summing over the full lattice of centers to bound the weight of a point. |
| [Finding](#finding) | [Lower count](../../claims/Yin_C_G0986_v5.md#cube) | Inequality (4) for \(U=d^2\) and \(N=d^{1+o(1)}\). |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0986_v5.md#records) | Conditional choice and size of \(N\) when the positive measure tends to zero. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Existence of shrinking reciprocal records conditional on failure of the unrestricted gap. |
| [Finding](#finding) | [Gram determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Inequality (2) with the full discriminant and all distinct roots. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper volume estimate, decreasing increments and expansion of the shift. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_G0986_v2.md#spread) | Irreducibility and the slope range on a finite-index invariant lattice. |
| [Finding](#finding) | [Dual slopes](../../claims/Yin_C_G0986_v2.md#restriction) | Orthogonal quotients and reversal of signs in the dual polygon. |
| [Finding](#finding) | [Jump inequality](../../claims/Yin_C_G0926_v1.md#statement) | Equation (1) for an integral automorphism without normality. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual lattice in the real span and scalar width. |
| [Finding](#finding) | [Least slope](../../claims/Yin_C_G0926_v5.md#slope) | Rank-one length bound and the matrix parameter for an isotropic Gaussian. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Translated phase, volume factor, differentiation and centered maximum. |
| [Finding](#finding) | [Gaussian determinant](../../claims/Yin_C_G0926_v8.md#determinant) | Bound (B) at widths \(2/s\) on the dual and \(\sqrt2 s\) on the kernel. |
| [Finding](#finding) | [Finite interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1) and (3.3.2), exactness on each real grid including evaluation outside its interval. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and asymptotic prime counting only. |
