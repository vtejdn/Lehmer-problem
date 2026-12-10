---
author: Yin
---

# Review of the limiting primitive interpolation norm

On 2026-12-10T20:59 UTC I independently checked all three sections of the completed G0147 version 40 candidate and the interfaces it uses.
The assignment named the target constant and the continuous binomial and discrete transfer steps.
I did not develop those proofs or the version 35 interpolation argument.
I previously developed the version 27 cyclotomic family used in the concluding comparison.

<a id="finding"></a>
## The continuous contraction, finite group minimum and trace cost

Multiplication by the character that removes the lowest first-coordinate exponent preserves absolute values and all coordinate-hyperplane vanishing conditions.
The two endpoint polynomials are nonzero and each has all the required lower-dimensional vanishing identities by comparison of coefficients.
The degree gap \(K\) is positive, including when the chosen coordinate has exactly two terms.
The average over rotations by \(K\)-th roots keeps precisely the endpoint coefficients even when \(K=1\).
Absolute-value convexity gives the lower inequality after rotation and circle integration.
After a phase change, the modulus of a two-term expression is at least \((|a|+|b|)|\cos(t/2)|\), which integrates to \(2(|a|+|b|)/\pi\), also when one endpoint vanishes on a particular fiber.
The final constant in the induction uses the nonzero integer coefficient at dimension zero, and independent copies of \(|1-z|\) show equality.

The interpolation interface identifies the admissible weighted values with the Fourier algebra norms of the nonzero integer functions supported in Fourier space on primitive characters, with no reality or positivity requirement on their Fourier coefficients.
Restriction after translation and extension by zero give the radical invariance in that interface.
An admissible function of norm at most \(2^r\) exists, and Fourier inversion bounds all its integer values in absolute value by that norm, so a minimizer exists on the finite group.
The explicit product of elementary differences has Fourier coefficients vanishing exactly when some frequency is zero.
For each coordinate its contribution to the norm is \(p^{-1}\sum_{j=1}^{p-1}2\sin(\pi j/p)=2\cot(\pi/(2p))/p\), with an \(O(p^{-2})\) difference from \(4/\pi\).

I checked the signed-coset reduction with this Fourier normalization.
Every subgroup of a product of groups of distinct prime orders splits into free or singleton coordinate factors.
The full function has zero average on every coordinate line, since its Fourier support avoids the zero frequency in that coordinate.
After earlier deletions the function is identical and the number of terms has not increased.
The sum of the remaining coset terms free in the next coordinate is integer-valued and differs from zero by at most \(L/p\) after averaging the single-coordinate restrictions.
It must vanish when \(p>2L\), leaving at most \(L\) singleton terms after all coordinates, uniformly for fixed \(r\).
Separate invertible dilations preserve each exact line sum and permute the discrete Fourier average.
In the pigeonhole argument \(\lfloor(p-1)^{1/L}\rfloor^L<p\) ensures distinct multiples in one box and a nonzero dilation modulo \(p\).
For fixed \(L\) the resulting signed representatives have magnitude \(O_L(p^{1-1/L})\) for large \(p\).
Congruent coordinates have the same chosen signed representative, so line cancellation passes to an identity of Laurent polynomials on setting that coordinate equal to one.
With at most \(L\) terms and coefficients bounded by \(2^r\), the change of the absolute value across a mesh interval in the \(p\)-coordinate is \(O_r(p^{-1/L})\), including intervals containing zeros.
Replacing the product grid coordinates successively by Haar thus gives \(O_r(P^{-1/L})\) overall, which suffices for the claimed two-sided estimate.

For the stated strict alternation with the entire primitive trace spectrum, the positive residue weights have sum \(a\), and each weight lifts to two circle points with integral moments and total norm \(2a\).
This gives \(2a\ge\Lambda_N\).
The two endpoint comparisons in the version 35 estimate give \(a<4(2+e^{m(Q)}+e^{-m(Q)})\le16e^{m(Q)}\).
For each fixed \(r\), taking the least prime large enough to guarantee half of the limiting lower bound proves the subtractive constant \(\log64\).
The prime selection for the version 27 diagonal permits this additional threshold, and the existing squarefree cycle construction permits the exclusion of a single fixed prime and gives its own \(r\log2+O_\ell(1)\) upper cost.
I found no mathematical gap, including at radical powers or in the dependence of the required prime threshold on \(r\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Continuous norm](../../claims/Yin_C_G0147_v40.md#continuous) | Rotation contraction, boundary coefficients, induction and equality. |
| [Finding](#finding) | [Separated prime grid](../../claims/Yin_C_G0147_v40.md#limit) | Minimum attainment, product upper bound, support reduction and lower quadrature error. |
| [Finding](#finding) | [Strict trace cost](../../claims/Yin_C_G0147_v40.md#cost) | Residues, constants, prime diagonals and scope of integral realizations. |
| [Finding](#finding) | [Signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Statement-level signed-coset length in the normalized finite Fourier algebra. |
| [Finding](#finding) | [Deleting free coordinates](../../claims/Yin_C_G0147_v35.md#marginals) | Signed measures with primitive support and integer moments, including translation of a nonzero value. |
| [Finding](#finding) | [Interpolation equivalence](../../claims/Yin_C_G0147_v35.md#interpolation) | Inverse construction from integer moments, radical invariance and an admissible bounded-norm function. |
| [Finding](#finding) | [Endpoint estimate](../../claims/Yin_C_G0147_v35.md#salem) | Positive primitive residue measure of mass twice the trace leading coefficient and its exterior-root bound. |
| [Finding](#finding) | [Short exponents](../../claims/Yin_C_G0147_v29.md#fibers) | Separate coordinate dilations by nonzero residues and their size bound. |
| [Finding](#finding) | [Gaussian spectra](../../claims/Yin_C_G0147_v27.md#profile) | Previously developed prime choices and their compatibility with a further fixed-stage lower threshold. |
| [Finding](#finding) | [Cycle realization](../../claims/Yin_C_G0905_v7.md#realization) | Existing squarefree strict Salem construction and its measure upper cost with a fixed auxiliary prime. |
