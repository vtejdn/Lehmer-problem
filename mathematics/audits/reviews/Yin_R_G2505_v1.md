---
author: Yin
---

# Reflected power sums at and beyond the Gram matrix length

<a id="finding"></a>
## Finding on C933 v207

At 2026-12-28T12:31 UTC I found the full argument of [C933 v207](../../claims/Yin_C_G0933_v207.md#statement) valid.
For every real polynomial of degree \(d\ge1\) with nonzero constant term and every pair of integers \(M\ge L\ge51200d\), (1) holds with an absolute constant, including at equality in both length conditions.
The same minimizing list at length \(L\) works for all \(M\), with no restriction on multiplicities or angular spacing.

I reviewed the candidate for Sheng Yin in an isolated agent context with no role in its development.
The complete file before adoption had SHA-256 `17EE1CEEF8F45903EFC9CF238D56BAA1B7E8A997DA0D6238F662993AB6D131DB`.
I formed and reported my first findings from the candidate and the necessary mathematical passages with assessment histories withheld.
I then checked the input decisions, earlier findings, source records and the context of the opening comparison.
I used no development dialogue or author defense.

### Normalization and displacements

Each residual of the ordered shifts is \(P\) times a monic polynomial whose logarithmic measure is nonnegative.
Its coefficient norm is at least the geometric mean of its boundary modulus, giving \(V\ge0\) even if \(m(P)<0\).
Reflection of an inverse root gives \(\bar w_i\) in both radial ranges, so conjugation invariance preserves the sums.
For degree one the left side of (1) is at most \(M\).
For a nonzero constant the Gram determinant is \(|P|^{2L}\), the excess vanishes and the list is empty.

Positive displacements give a finite competitor.
The absolutely convergent logarithmic series yields \(dA\ge0\), so a sublevel bounds all displacements and a divergent diagonal term excludes the circle at a minimum.
Differentiation counts both occurrences of an index in its diagonal term, giving the derivative \(d+t-\sum_j H(\bar b_i b_j)\).
Conjugation permutes the columns of the paired rows, so varying a tied coordinate multiplies this derivative by the group size.
The one-sided sign at zero and equality for \(s_i>0\) follow without imposing reciprocal pairs.
On positive rows \(d+t\le d(1+2/(e^{s_i}-1))\), hence \(s_i\le2d/t\le0.02\).
Choosing \(b_i\) closest to \(z\) gives \(|1-\bar b_i b_j|\le2|z-b_j|\) and \(1-|b_i b_j|^2\ge1-|b_j|^2\).
Thus \(\delta=\max K/L\le4(d+t)/L\le1/64\).

### Transfer of the lower determinant bound

In the rational space of v177 the orthonormal basis has squared boundary moduli summing to \(K\), including at repeated points.
Differentiating \((N_b/D_b)\overline{zg}\) on the circle gives the coefficient moment \(\sum_{j\ge0}(j+1)|g_j|^2\le\int K|g|^2\,d\nu\) after dropping the nonnegative moment of the reversed function.
Consequently Taylor truncation to length \(L\) loses at most \(\delta\) of the squared norm on every linear combination.
For distinct points this gives the factor \((1-\delta)^d\) between the truncated and full geometric Gram determinants.
Dividing both by the squared absolute Vandermonde determinant gives \(D_L(N_b)=D_L(D_b)\) and \(e^{dA}\) respectively.
Continuity of the shift determinant and of \(\max K\) permits conjugate perturbations and passage to coincident points after division.
The shifted tail has numerator of degree below \(d\) over \(D_b\), so evaluation of the tail of a unit vector at \(\bar z\) costs at most \(\sqrt{\delta K(\bar z)}\).
Reversing the truncations gives the full complement by the real coefficients of \(D_b\) and its constant term one.
Applying this to an evaluation extremizer and using \(K(\bar z)=K(z)\) gives v183 (7).

The leading coefficient and exterior moduli supply exactly \(e^{m(P)}\) in the boundary factorization, giving \(V=\log D_L(D_w)\).
The scalar difference \(|1-ru|^2-r|1-u|^2=(1-r)(1-r|u|^2)\) is nonnegative here, so \(R\ge0\).
Both product logarithms have mean zero, including at circle roots where the singularities are integrable.
Diagonalizing the \(D_w\) form in a \(D_b\)-orthonormal basis gives probability densities summing to \(L-K_L^\perp\).
Concavity of the logarithm bounds the difference of the log determinants below by the integral of \((L-K_L^\perp)(\sigma-2R)\), hence by \(2\int K_L^\perp R\,d\nu-d\sigma\) since the complement has dimension \(d\).

The circle logarithmic series converges in \(L^2\) even for a boundary factor, so its Poisson mean at each interior \(b_i\) evaluates the corresponding logarithm there.
Differentiating \(2\log|1-e^{-v}\bar w_j b_i|+v\) gives the kernel in v183 (9).
For \(x=-\log|\bar w_j b_i|>0\), concavity of \(1-e^{-2(x+v)}\) and monotonicity of the hyperbolic denominator give the lower ratio \(e^{-s_j}v/s_j\) on each positive displacement.
Integration gives at least \(0.48s_j\) times the endpoint kernel, whose sum over \(i\) is \(d+t\).
Zero displacements contribute nothing.
Since \(0.48(49/64)-1/100>1/3\), the net gain is at least \(t\sigma/3\).
Thus \(L\sigma\le1536(V+d\log(64/63))\), uniformly even when \(\sigma=0\).

### Returning to the original points

In (4) the angle-dependent factor in the ratio is \((\cosh(x+s)-u)/(\cosh x-u)\), increasing weakly in \(u=\cos\theta\).
At \(u=1\) the desired bound follows from the derivative of \(x\coth(x/2)\), whose sign is that of \(\sinh x-x\).
This includes \(s=0\).
For \(a=e^{-1/M}\) all geometric series converge absolutely, and the Poisson extension of \(K\) at \(a b_i\) gives exactly the displaced row sum.
Symmetry gives the same column bound, so the two displacement terms cost at most \(8(d+t)M\sigma\) in total.
The term with coefficient one contributes at most \(4(d+t)d\).
Expanding the original kernel sum gives constant term \(d^2\), and the positive and negative frequencies together give twice the damped sum of squares.
Using \(a^k\ge e^{-1}\) through \(M\), \(d+t\ll L\) and \(L\le M\) now gives (1) without any dependence on \(M/L\).

### Comparisons, sources and limits

In C909 v14 the reduced polynomials have equal nonzero constant terms and the two lattice bases give \(n-D\) full shifts each after removing the common monomial.
Their squared covolumes have product at most \(e^A\) and each is at least one by integrality.
Recovery under \(D<n\) requires no reciprocity.
For example, at \(n=2\) the Euler exponents \((-1,-2,-6)\) give the prefix \(1+z+3z^2+9z^3\) of \((1-2z)/(1-3z)\), with lower block of rank one.
This tests only the recovery hypothesis.
In v195 the angular argument uses paired points at \(t=100d\) for the cutoff \(N=\lceil Cd/G\rceil\).
Neither comparison is a premise of (1).

The mathematical bodies through one final LF before assessment history match the digests in [R2301](Yin_R_G2301_v1.md#finding), [R2302](Yin_R_G2302_v1.md#finding), [R2305](Yin_R_G2305_v1.md#finding), [R2307](Yin_R_G2307_v1.md#finding), [R2335](Yin_R_G2335_v1.md#finding) and [R2504](Yin_R_G2504_v1.md#finding) for C933 v176, v177, v180, v183, v195 and C909 v14 respectively.
The needed parts of v183 precede its separate conditional arithmetic applications.
I accept the recorded Den09 convention and one-variable root formula, with Haar probability and no division by degree.
The [GR13b basis attribution](../literature/GR13b/readme.md#finite-basis) and [Kra99 determinant attribution](../literature/Kra99/readme.md#cauchy) match the identities proved locally.
I found no missing substantive source input in this scope.
I did not re-audit external proofs, the unrelated conclusions of the earlier Claims or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0933_v207.md#origin) | Recovery setting and comparison with the earlier angular cutoff. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v207.md#statement) | All lengths, repetitions, normalization, inverse roots, nonnegative excess and constant polynomials. |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0933_v207.md#move) | Conjugate constraints, both finite estimates, comparison and stationary gain in (2) and (3). |
| [Finding](#finding) | [Poisson sums](../../claims/Yin_C_G0933_v207.md#sum) | Kernel ratio (4), smoothing, both marginal sums and the uniform deduction of (1). |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, leading coefficient, integrability and circle zeros. |
| [Finding](#finding) | [C933 v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | Ordered derivative, endpoint and nearest point argument without the entropy estimate. |
| [Finding](#finding) | [C933 v183 comparison](../../claims/Yin_C_G0933_v183.md#statement) | Normalization and original reciprocal hypotheses of the lower estimate. |
| [Finding](#finding) | [C933 v183 truncation](../../claims/Yin_C_G0933_v183.md#finite) | Both (6) and (7) for arbitrary conjugation-invariant interior lists. |
| [Finding](#finding) | [C933 v183 Gram forms](../../claims/Yin_C_G0933_v183.md#compare) | Diagonalization, zero means and signs in (8). |
| [Finding](#finding) | [C933 v183 gain](../../claims/Yin_C_G0933_v183.md#stationary) | Integral (9), scalar bound and stationary rows with zero displacements omitted. |
| [Finding](#finding) | [C933 v177 reflection](../../claims/Yin_C_G0933_v177.md#upper) | Boundary moduli and Poisson means. |
| [Finding](#finding) | [C933 v177 complement](../../claims/Yin_C_G0933_v177.md#complement) | Factor inequality and reversed coefficient vectors. |
| [Finding](#finding) | [C933 v177 basis](../../claims/Yin_C_G0933_v177.md#trace) | Repeated points, evaluation and first moment. |
| [Finding](#finding) | [C933 v177 truncation](../../claims/Yin_C_G0933_v177.md#truncate) | Degree and norm of the shifted tail. |
| [Finding](#finding) | [C933 v180 determinants](../../claims/Yin_C_G0933_v180.md#series) | Finite evaluation quotient and infinite geometric Gram determinant. |
| [Finding](#finding) | [C933 v172 kernels](../../claims/Yin_C_G0933_v172.md#fibers) | Angular derivative of each factor and geometric kernel expansion. |
| [Finding](#finding) | [C917 v5 circle series](../../claims/Yin_C_G0917_v5.md#coefficient) | Square integrable logarithmic expansion at a circle root. |
| [Finding](#finding) | [C909 v14 finite data](../../claims/Yin_C_G0909_v14.md#test) | Prefix length and cost notation in the comparison. |
| [Finding](#finding) | [C909 v14 Gram determinant](../../claims/Yin_C_G0909_v14.md#volume) | Integral graph and the use of (4) in bounding the full shift determinants. |
| [Finding](#finding) | [C909 v14 recovery](../../claims/Yin_C_G0909_v14.md#recovery) | Reduced ratio, constant terms and lack of a reciprocity requirement. |
| [Finding](#finding) | [C909 v14 volumes](../../claims/Yin_C_G0909_v14.md#measures) | Shift counts and the joint determinant control in the opening comparison. |
| [Finding](#finding) | [C933 v195 cutoff](../../claims/Yin_C_G0933_v195.md#statement) | Definition of the reciprocal sequence and the scale in (3). |
| [Finding](#finding) | [C933 v195 angles](../../claims/Yin_C_G0933_v195.md#arcs) | Paired displacements and the angular interval in (8). |
