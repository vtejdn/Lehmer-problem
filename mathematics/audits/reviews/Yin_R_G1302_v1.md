---
author: Yin
---

# Review of the phase heights and ranks of the Salem cell means

On 2026-12-10 at 21:52 UTC I independently reviewed the completed four-section G0147 version 50 candidate and the interfaces listed below.
I had developed parts of the earlier Farey compression and transport and had reviewed the centered cell means in version 47.
I did not develop the Salem height, matrix rank, energy-to-occupation estimate or completion rank argument in this candidate.
I used its completed text and the cited fixed records for my check.

<a id="finding"></a>
## The phase-height identity, occupation bound and almost full rank on fixed completions hold with the stated normalizations

On a Farey cell with endpoints \(u/q,v/r\), the determinant condition gives length \(1/(qr)\) and right endpoint divided by that length equal to \(vq\).
The right-hand value of the chosen step primitive and the right-endpoint terms in its mean are therefore integers.
A negative original jump at \(\theta_i\) gives exponent \(+1/g_{S_i}\) on \(\zeta_i\).
The doubled positive jump gives exponent \(-2/g_{T_i}\) in the unfolded branch and \(+2/g_{T_i}\) when folding \(2\theta_i\) to \(1-2\theta_i\).
The neutral angles and their doubles avoid every boundary, and the two radial roots give equal original and doubled counts at zero.
The positive half contains one original and one doubled angle per inverse pair.
The signed measure is reflection invariant and has no endpoint atoms, so with the specified constant its primitive is odd almost everywhere.
This verifies the negative-half sign and the factor of two when averaging heights over the whole circle.
For arbitrary integral combinations of the means one now has a monomial in the neutral representatives with the stated integral exponents, including the all-zero exponent case.
All its finite-place contributions vanish.
Under a uniformly sampled automorphism of the splitting field, at most one oriented neutral pair can occupy the real reciprocal pair.
For each individual representative the favorable real root has probability \(1/d\), with its choice determined by the sign of the exponent.
The resulting sum of positive logarithms is exactly \((\mu/d)\sum_i|a_i|\).

The independence modulo torsion of the neutral representatives identifies rational relations among the means modulo rationals with the kernel of the transposed exponent matrix, after clearing denominators.
Multiplying rows by their nonzero rational lengths leaves the rank unchanged.
Selecting distinct sources yields an identity submatrix modulo two, even when the target equals the source.
Selecting distinct targets gives an invertible signed diagonal of modulus two and a source matrix of induced column norm at most one, which is invertible after summing by the Neumann criterion.
Any occupied row has a nonzero exponent since a coinciding column has coefficient \(1-2\epsilon_i\).
Its phase therefore has positive height.
After multiplying individual heights by their cell lengths, a source and target in different rows contribute three, as does a coincident row with negative orientation.
The only loss is two units when \(0<\theta_i<1/(2M)\).
Indeed coincident unfolded angles are within the cell length, at most \(1/M\), so their source must be in the first Farey cell.
Both are in that cell exactly in the indicated range.
The arithmetic width bound at denominator one gives \(\ell_M=O_{L,B}(M)=o(d)\) when \(\mu\le B\) and \(d\to\infty\).
The full-circle expression is \(2(\mu/d)(3s-2\ell_M)\) with \(s=(d-2)/2\), proving the stated relative asymptotic even for varying positive \(\mu\).

The same width bound controls the sum of containing-cell lengths over the positive neutral representatives by \(O_{L,B}(1)\).
Hence at least a constant times \(d\) of them lie in cells of length at most \(A/d\), for sufficiently large fixed \(A=A(L,B)\).
Hadamard's bound and integrality of the original squarefree discriminant give \(1\le W\le1+\log d+2B\).
The logarithmic reflected energy at \(x=2/d\) is at most \(\Delta+O(d)=O(dW)\).
Applying the Poisson-kernel comparison with \(K=\max(2,W)\) bounds the smoothed square sum by \(O(d^2 W/\log(2+W))\), since \(Kx\le1\) eventually and the error \(Kxd^2\) is \(O(dW)\).
Removing the exponential weights for \(k\le d\) costs at most \(e^2\), and removing the two radial summands changes each reflected sum by \(2\lambda^{-k}\).
The squared cost of those changes is \(O(d)\), also when \(\lambda\) tends to one.
For the chosen Fejér order the kernel is bounded below by a constant times \(H\) throughout each short cell difference interval since \(H A/d\le1/4\).
All ordered pairs from any one short positive cell contribute to the lower bound \(cH\sum n_I^2\), and the remaining kernel values are nonnegative.
The constant Fourier term counts \((2s)^2\) ordered pairs from the full neutral list, and both signs of the other frequencies contribute at most twice the square sum.
Dividing by \(H\asymp_{L,B}d\) gives the asserted occupancy second moment.
Cauchy–Schwarz then gives \( \gg_{L,B}d\log(2+W)/W\) occupied source rows.
The coarser bound uses monotonicity of \(W/\log(2+W)\) and the stated upper bound on \(W\).

For either fixed completion sign the seed input gives a positive simple exterior root tending to the prescribed Pisot number, a unique other radial root and bounded total degree of cyclotomic deletion.
Thus \(d=n+O_f(1)\) and the positive root remains of full degree under every power.
The phase for the unstripped polynomial has bounded derivative after subtracting its linear winding term.
Its crossings of successive integers are separated by at least \(c_f/d\) for large \(d\), and omitting the bounded list of cyclotomic roots preserves both the separation and the \(O_f(1)\) arc-count discrepancy.
A cell of width at least \(c_f/d\) has its smaller endpoint denominator \(q\ll_f d/M\), while the other exceeds \(M/2\).
At most \(2q\) cells can be charged to endpoints of denominator \(q\), each of length at most \(2/(qM)\).
This gives total number \(O_f((d/M)^2)\) and total length \(O_f(d/M^2)\).
Applying the discrepancy per such cell bounds the number of their neutral roots by \(O_{f,L}(d/\log(2d))\), allowing for both terms.
All remaining positive sources occupy distinct cells, proving the near-maximal rank.
The primitive of the signed count is uniformly bounded up to its additive constant by the discrepancy for the original and the two preimage arcs.
The centered variance and finite first-moment bound from version 47 apply on these same genuine fixed-seed minima, whereas their mean height tends to \(3\log\theta\).
This example provides the asserted coexistence at positive limiting measure.
I found no gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Algebraic phases](../../claims/Yin_C_G0147_v50.md#monomials) | Primitive constant, branch signs, half-circle reflection and absolute height for every integer combination. |
| [Finding](#finding) | [Rank and average height](../../claims/Yin_C_G0147_v50.md#rank) | Rational span, distinct-source and distinct-target estimates, coincidence count and doubled average. |
| [Finding](#finding) | [Occupation lower bound](../../claims/Yin_C_G0147_v50.md#occupation) | Discriminant deficit, removal of the radial terms, Fejér positivity and uniform dependence on the measure bound. |
| [Finding](#finding) | [Fixed completions](../../claims/Yin_C_G0147_v50.md#completions) | Actual Salem factors, phase spacing, number and total width of large cells, variance and limiting height. |
| [Finding](#finding) | [Monomial height](../../claims/Yin_C_G0165_v1.md#fixed-support-salem-monomial-proof) | One possible exterior pair at each embedding and \(1/d\) per oriented favorable image. |
| [Finding](#finding) | [Neutral independence](../../claims/Yin_C_G0345_v52.md#powers) | Torsion relations and independence of chosen representatives from the distinct inverse pairs. |
| [Finding](#finding) | [Arithmetic widths](../../claims/Yin_C_G0147_v44.md#width) | Denominator-one estimate for the exceptional sources and total cost of containing cells. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0345_v151.md#energy) | Integrated Poisson-kernel comparison and square-sum gain by \(\log(2+W)\). |
| [Finding](#finding) | [Discriminant deficit](../../claims/Yin_C_G0147_v45.md#energy) | Original Vandermonde determinant, normalization of the smoothing parameter and \(O(d+\Delta)\) upper bound. |
| [Finding](#finding) | [Pisot completion](../../claims/Yin_C_G0147_v26.md#seed) | Both signs, bounded cyclotomic deletion, actual Salem factor and exterior-root convergence. |
| [Finding](#finding) | [Arc discrepancy](../../claims/Yin_C_G0147_v47.md#false) | Smooth phase lift, uniform derivative bound for its correction and fixed-seed counts. |
| [Finding](#finding) | [Centered means](../../claims/Yin_C_G0147_v47.md#centered) | Actual cell definition, conditional averaging and bounded centered variance. |
| [Finding](#finding) | [Integer first-moment test](../../claims/Yin_C_G0147_v47.md#integer) | Uniform additive approximation of the true directional means on the critical-scale completion family. |
