---
author: Yin
---

# Review of finite-rank perturbations of a periodic integer matrix

At 2026-12-10T22:41 UTC I reviewed the complete four-section G0147 version 59 candidate.
I received its fixed text and the scope instruction without its development discussion, an author explanation or a previous review finding.
I did not participate in establishing this equivalence, its determinant expansion or its threshold example.
I separately inspected the cited coefficient, Fourier-algebra, sparse-parent and dyadic norm interfaces.

<a id="finding"></a>
## The finite-rank criterion gives a bounded-length parent for the whole quotient

For the forward direction, the column companion for a monic parent differs from the cyclic permutation in one column, whose Euclidean norm is bounded by the sum of the parent coefficient moduli plus the single permutation entry.
This proves the norm assertion even for arbitrary degrees and permits a zero difference.
The indexed coefficient inequality summed over a support of size \(t\) gives precisely \(2^{t-1}e^{m(Q)}\), since the removed factors have measure zero.

For the reverse direction \(W=\operatorname{im}B\) is a rational subspace, so \(W\cap\mathbb Z^{\dim A}\) is a full lattice in \(W\).
Each \(BU^j|_W\) maps that lattice into itself, and it is the ambient operator \(U^j\), rather than an assumed restriction of \(U^j\) to \(W\), that is an isometry.
Factoring on the right by \(I-zU\), then passing to \(W\) because the correction has image there, gives the stated order of the determinant factors.
Expansion of the alternating tensor trace gives the factor \(1/k!\) and one signed product of traces per permutation, including \(s=1\).
The products in each trace preserve the displayed lattice, so the individual slice values are integers without any bound on lattice coordinates.
A slice is a linear functional on \(\operatorname{End}(W)\) evaluated at \(M_j\), giving dimension at most \(s^2\).
In the complexified invariant metric, \(\operatorname{tr}_W(DBU^j|_W)=\operatorname{tr}(\iota DBU^j)\) by the rectangular trace identity.
The operator preceding \(U^j\) has rank at most \(s\) and operator norm at most \(\max(1,C)^b\) on a cycle of length \(b\).
The orthogonal spectral resolution of \(U\) and the operator norm dual to trace norm then bound the sum of the absolute normalized Fourier coefficients independently of the period and the ambient dimension.

Choosing a basis from the actual slices retains the integral value bound in every coordinate.
Agreement on each coordinate's basis implies agreement for every possible choice of the other coordinates, which makes the Cartesian products genuine constant regions.
The Lagrange polynomials on the bounded integer value interval give each class indicator a bounded algebra norm, by the product inequality for this norm.
Sanders's theorem applies in the normalized cyclic convention to these indicators separately, giving a bounded signed count with no constraint on the moduli of the congruence classes.
A class with \(b=0\) contributes \(1/(1-z^t)\), including its term at zero.
Multiplying the finitely many rectangular products by all binomial denominator occurrences clears repeated denominators too, with bounded coefficient length even if different exponents coincide.
Since the determinant of \(I-zU\) has integral coefficients and constant term one, its formal inverse is integral and the cleared polynomial is integral despite the alternating trace factorials.
The resulting polynomial has constant term one; reversing in its true degree therefore makes it monic.
Every zero away from torsion in the reversed characteristic polynomial survives with its full multiplicity, and the extra factors in the clearing have only torsion zeros.
This proves the assertion for the entire noncyclotomic part, allowing repeated irreducibles.

On the stated positive dyadic orders the established sparse-parent bound applies to both powers since the parent length bounds both its support size and its Mahler measure.
Their summed positive means dominate the logarithmic quadratic mean pointwise, so taking the fixed-input limit yields the uniform bound for \(L_Q\).
For self-adjoint integral \(B\) its nonzero eigenvalue product is a nonzero integer in absolute value, and the arithmetic–geometric inequality controls the rank by the trace norm.
An invertible restriction \(BU^j|_W\) also has determinant of absolute value at least one and trace norm bounded by that of \(B\), by compression after the isometry on the domain.
At operator norm strictly below one, every product of the \(M_j\) has spectral radius below one and integral characteristic polynomial; a nonzero eigenvalue would have a nonzero integer product of its algebraic conjugates of modulus below one.
All the positive-degree terms in the determinant expansion therefore vanish.
In the equality example I obtain \((X-1)(X^3-1)-X^2\); its trace roots are \((1\pm\sqrt{13})/2\), and the interior one makes the quadratic lift irreducible over the totally real trace field by its negative discriminant at that embedding.
The positive exterior root is the unique conjugate of maximum modulus, so equal powered conjugates would force a multiplicity greater than one also at its power by Galois transitivity.
I found no mathematical gap in these statements or in the strict boundary.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform representations](../../claims/Yin_C_G0147_v59.md#equivalence) | All three family conditions, nonzero constant term, companion construction, and the bounded-measure sparse equivalence. |
| [Finding](#finding) | [Integral determinant slices](../../claims/Yin_C_G0147_v59.md#slices) | Full rational lattice, series and trace expansion, slice dimension and Fourier norm in an arbitrary admissible metric. |
| [Finding](#finding) | [Clearing rectangular classes](../../claims/Yin_C_G0147_v59.md#parent) | Exact class decomposition, coset count, repeated denominators, formal integrality, actual-degree reversal and full multiplicities. |
| [Finding](#finding) | [Growth and threshold](../../claims/Yin_C_G0147_v59.md#consequences) | Both positive means, fixed-input limit, trace-norm variants, nilpotent products and the norm-one Salem example with all power degrees. |
| [Finding](#finding) | [Sparse coefficient estimate](../../claims/Yin_C_G0912_v2.md#centered-logs) | Indexed coefficients summed over the ordered support, with the parent measure equal to \(m(Q)\). |
| [Finding](#finding) | [Companion precedent](../../claims/Yin_C_G0904_v185.md#scope) | A single varying column with unbounded size in the preceding rank comparison. |
| [Finding](#finding) | [Finite abelian Fourier theorem](../literature/San20/Yin_U001.md#san20-u001) | Integer class indicators and uniformly bounded signed coset length with the normalized cyclic Fourier transform. |
| [Finding](#finding) | [Scalar coset series](../../claims/Yin_C_G0345_v38.md#sparse) | Earlier one-variable congruence generating series, distinguished from the determinant's product of slices. |
| [Finding](#finding) | [Individual-order estimates](../../claims/Yin_C_G0147_v57.md#all-orders) | Whole noncyclotomic quotient, bounded positive means at \(a=1,2\), and arbitrary sufficiently large dyadic orders. |
| [Finding](#finding) | [Limiting norm rate](../../claims/Yin_C_G0147_v58.md#limit) | Fixed reciprocal minimum and the limit of the primitive logarithmic quadratic means. |
