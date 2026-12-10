---
author: Yin
---

# Complete graph polynomials, Pisot limits and matching of the powered conjugates

An agent outside the development of physical version 3 of G0918 independently reviewed all three sections on 2026-12-10T12:02 UTC.
The reviewer received the fixed text and the requested scope, with no development dialogue, author explanation or earlier finding on this version.
The reviewer previously inspected the sparse-factor interface in physical version 2 and checked its precise hypothesis again for the present application.

<a id="finding"></a>
## The complete factor survives both graph conventions and passage to the limit

The determinant identity, the complete-factor assertion for the Pisot limit and for every delay giving a Salem root, and the individual matching bound all follow at the stated scope.

**Contracting the graph.**
With a separate value at each endpoint of each path, the augmented system is square.
Eliminating those endpoint variables by unit pivots reproduces every off-diagonal adjacency contribution, and leaves the matrix \(tI-A\) up to row or column permutations.
In the coordinates \(y_0,y_1,r_1,\ldots,r_{\ell-1}\) with \(r_j=ty_j-y_{j-1}-y_{j+1}\), the triangular diagonal entries after the first two are \(-1\).
The substitution from \(a,b\) to the first two values contributes \(X^{-1}-X\) per path.
After removing the residual rows, their zero values give exactly the endpoint and incident-neighbor system whose determinant is \(Q\).
For length one there are two endpoint variables and no residual, and a returning path still has two endpoint incidences at its marked vertex.
This proves the Laurent identity before any evaluation, so the zeros at \(X=\pm1\) carry exactly the multiplicities prescribed there.
The monomial shift \(X^{N+e}\) converts it to the claimed polynomial norm bound without changing coefficient length.

The connected component with positive outlier has a simple top adjacency eigenvalue by Perron–Frobenius.
For the nonbipartite convention this contributes the sole simple exterior root \(w\).
For the bipartite convention the spectral pair \(\pm t\) contributes the simple exterior pair \(\pm w\), and symmetry makes \(P_G\) even.
In the variable \(Z=X^2\) there is exactly one simple exterior root \(w^2\), and the multiplier \((X^2-1)^e\) becomes \((Z-1)^e\) with the same coefficient sum.
In either convention every other monic irreducible factor has all roots of modulus at most one and nonzero constant term, so is cyclotomic by Kronecker.
The integer coefficient bound depends only on \(B\) through the number of retained vertices and paths and the maximum degree.

**The Pisot limit and the finite delays.**
Reversing the monic graph polynomials fixes the constant coefficient at one.
The integer coefficient one-norm bound gives finitely many ordered lists of nonzero coefficients, including their lengths.
After fixing such a list, a subsequence makes each of its finitely many strictly ordered exponents fixed or divergent.
On every disk \(|z|\le r<1\) the discarded terms converge uniformly to zero, while the constant term and distinct surviving exponents persist.
The constant term one ensures that the limiting polynomial is not identically zero.
Uniform convergence on a disk around \(1/\theta\) and convergence of the moving roots show that its value at \(1/\theta\) is zero.
Rouché on a small circle around that point counts one simple zero.
Any other disk zero would force a second disk zero for the reversed graph polynomials on disjoint small disks.
Reversal using the actual degree of the limiting polynomial now yields a monic integral polynomial with constant coefficient nonzero, possibly a nonunit, and precisely one simple exterior root.
Monic division by the minimum of \(\theta\) leaves a monic integral quotient with nonzero constant and all roots in the closed disk.
Kronecker applies to that quotient, covering also the case of nonunit Pisot seeds.

If \(m=\deg f\), the polynomial \(X^nf\) has exactly \(n+m-1\) zeros inside the unit circle, since a Pisot minimum has precisely one exterior root and no circle root.
On the circle \(|f^*|=|f|>0\), so adding \(s\epsilon f^*\) for \(0<s<1\) preserves that count and the degree \(n+m\) for every \(n\ge1\).
There is one exterior root counted with multiplicity for \(s<1\).
Any total exterior multiplicity greater than one at \(s=1\) would persist in exterior disks by Rouché.
When a Salem root occurs it therefore accounts for all the exterior multiplicity.
The endpoint polynomial is monic with constant \(\epsilon\), so its remaining irreducible factors are cyclotomic.
For the Pisot completion \(T=Cf\), the reversal sign \(C^*=\sigma C\) gives the exact identity in the fixed proof.
The triangle inequality bounds the length by \(2\|T\|_1\) even when the two supports overlap.
This verifies the conditional statement for every delay and sign with a Salem output.

**Discrepancy, individual transport and the circle integral.**
In both cases the integral sparse completion \(S=RC_0\) has positive total measure \(\log\tau\), nonzero constant and bounded support \(s=s(B)\).
The sector inequality and its complement bound the absolute centered count on half-open arcs for the entire root list of \(S\).
The signed binomial decomposition of the complete cyclotomic divisor applies to this rational sparse input with exponent one and treats multiplicities layer by layer.
The centered count of one rotated grid on a half-open arc has absolute value at most one, and the signed degrees sum to \(\deg C_0\).
Subtracting the complete divisor therefore bounds the discrepancy of \(R\) by a constant \(D_B\).
The bounded-support gap applies to \(S\) itself and gives \(a<v/\eta_s\) from \(a\log\tau<v\), also when only the seed rather than the Salem output had the original upper bound \(B\).

An inverse image of any proper half-open arc under the \(a\)-th power map consists of \(a\) such arcs, so the centered discrepancy of the powered list is at most \(aD_B\).
Choose points in \([0,1)\) and sort with multiplicity.
At \(x_j\) the count strictly below is at most \(j-1\) and the count through \(x_j\) is at least \(j\).
The two one-sided bounds give \(|dx_j-j|\le aD_B+1\), including ties at zero.
Matching the two lists by index yields individual circular distance at most \((a(1+p)D_B+2)/d\), hence a uniform bound on total displacement.
The positive real Salem root is the unique conjugate of largest modulus, so its powered value has a single preimage among the original roots.
Transitivity gives the same fiber cardinality for all powered values, proving preservation of degree for every positive power.

The two projected logarithms have mean zero, and their nonnegative radial corrections have integrals \(a\log\tau\) and \(pa\log\tau\).
The integral of the maximum of the projected logarithms equals half their \(L^1\) distance.
The difference of their initial-arc counting functions has absolute value at most \(a(1+p)D_B\), and subtracting its mean costs at most a factor two.
Taking distributional derivatives and multiplying the Fourier coefficients by \(-1/(2|k|)\) gives the difference of projected logarithms as \(\pi\) times the circle Hilbert transform of this primitive.
The \(L^2\) isometry and probability normalization give the claimed \(L^1\) bound.
The conclusions for all ordinary means follow from the pointwise bounds on every admissible exponent, for any integer \(p\ge2\).
The constants may depend on \(B,p,v\) and on the accepted bounded-support gap.
The classification, the gap and the sparse torsion theorem were used at the scope of their retained interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Graph determinant](../../claims/Yin_C_G0918_v3.md#graph) | Exact determinant, endpoint multiplicities, monic graph completion and both Salem conventions. |
| [Finding](#finding) | [Pisot limit and delays](../../claims/Yin_C_G0918_v3.md#limit) | Exponent subsequences, reversal, simplicity and Kronecker division, including every delay with a Salem output. |
| [Finding](#finding) | [Matching in every power window](../../claims/Yin_C_G0918_v3.md#window) | Term count, degree preservation, individual matching, integral and ordinary averages over arbitrary retained subsets. |
| [Finding](#finding) | [Graph conventions](../literature/MS05b/Yin_U001.md#ms05b-u001) | Connected spectral outliers, square in the bipartite case and definition of graph Pisot limits. |
| [Finding](#finding) | [Contracted graph size](../../claims/Yin_C_G0345_v197.md#graphs) | Bounds on retained vertices, paths and degrees at bounded total measure. |
| [Finding](#finding) | [Path equations](../../claims/Yin_C_G0345_v197.md#multiple) | Endpoint and vertex matrix and its uniform coefficient-length bound. |
| [Finding](#finding) | [Graph Salem parameters](../../claims/Yin_C_G0345_v197.md#salem) | Bounded component measure and the earlier bounded vanishing relation. |
| [Finding](#finding) | [Signed grids](../../claims/Yin_C_G0918_v2.md#sparse-values) | Entire monic cyclotomic divisor as a bounded signed product, with multiplicities. |
| [Finding](#finding) | [Angular sector count](../../claims/Yin_C_G0879_v1.md#angular-count) | All nonzero roots with multiplicity on any half-open interval. |
| [Finding](#finding) | [Bounded-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Positive total logarithmic measure of the integral sparse completion. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative radial error and its full integral for unit constant coefficient. |
| [Finding](#finding) | [Counting primitive](../../claims/Yin_C_G0917_v2.md#angular) | Fourier normalization, factor \(\pi\), differencing and the Hilbert-transform bound. |
