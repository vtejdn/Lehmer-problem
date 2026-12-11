---
author: Yin
---

# Independent review of partial torsion complements and local losses under Jacobi stripping

At 2026-12-11T02:03 UTC a reviewer for Yin examined all three sections of the fixed G0147 v97 candidate.
The reviewer received the text and its fixed dependencies without the development discussion, author explanations or earlier findings on this proof, and did not participate in its development.
The reviewer had developed the earlier G0147 v90 factorization used to select an irreducible subsequence and had reviewed the earlier v86 and v94 constructions.
The present finding checks their application to v97.

<a id="finding"></a>
## The exceptional degree, local root counts and the two families

The bounded-exception gap holds for an arbitrary real subspace satisfying the stated rank-one coupling.
The local identity counts roots with multiplicity and the strict threshold \(|\eta|_p>p^t\) whenever \(n_t(C)\ge r-1\).
The universal lower bound, the denominator inequalities and the examples hold in their stated ranges.

### Clearing the exceptional spectrum

The complement has spectrum in \([-2,2]\) since it is contained in \(e^\perp\).
Its monic factors therefore have their roots there, and the lift of the integral factor \(F_c\) is monic integral with all roots on the unit circle.
The compact base and one-coupling Schur formula give only simple poles, even when the characteristic polynomial has repeated roots.
Multiplying by \(F_s\) converts each term with weight \(-\lambda_t\) into the divided difference of \(F_s p_-\) and a possible pole with residue \(-\lambda_t F_s(t)p_-(t)\).
Every root of \(F_s\) has zero residue, including a root shared with \(F_c\), so each surviving pole is a torsion trace.
Since \(|F_s(t)|\le4^{\deg F_s}\), \(|p_-(t)|\le(H+2)^{r-1}\) and \(\sum\lambda_t\le H^2\), the variation bound holds uniformly.
The polynomial part is monic of degree \(r+\deg F_s\), with coefficient bounds from the same compact roots and the divided differences of bounded degree.
Polynomial division of \(B\) by \(F_c\) gives integral coefficients in that polynomial part and an integral proper numerator with monic denominator.
Consequently every signed moment is integral regardless of the coefficients of \(F_s\).

On a common torsion period the doubled cosine sequence is integral and has Fourier algebra norm bounded by twice the total variation, including coincident endpoint characters.
The signed finite cyclic result therefore clears the proper part with bounded coefficient length, also for zero proper part.
Shifting by \(r+\deg F_s=\deg B-\deg F_c\) in the circle variable gives the polynomial \(D B^\sharp/F_c^\sharp\) with integral coefficients, constant one and leading coefficient \(\pm1\).
Its complete noncyclotomic multiplicities agree with those of the output.
One binomial supplies every missing simple cyclotomic root, and changing the sign if necessary produces the claimed monic cyclotomic multiple.
The accepted univariate fixed-support theorem gives a gap at \(K=2\), which covers the only measures needed near one.
On a rational Krylov complement, any rational monic irreducible factor containing one torsion trace is integral by algebraic integrality and conjugacy, and the converse follows from the compact lift.
A bounded exceptional degree along any subsequence with bounded depth would therefore contradict the gap.

### The local identity at every allowed radius

The moment Gram matrix is rational and strictly positive on degrees below \(d\).
In its orthonormal polynomial basis multiplication by \(y\) has subdiagonal \(\sqrt{h_j/h_{j-1}}\), by orthogonality and monicity.
The inverse entry from the first to the \(r\)-th coordinate has numerator equal to the product of these \(r-1\) subdiagonal entries times the trailing determinant \(F_r\).
The cofactor sign cancels the signs of the off-diagonal entries of \(yI-X\).
Multiplying by \(\sqrt{h_0h_{r-1}}\) leaves precisely \(h_{r-1}F_r/B\).
Subtracting the spectral integral from \(\pi_{r-1}(y)C/B\) gives the stated rational \(Q\), of degree at most \(r-2\).
The same identity covers the empty adjacent product at \(r=1\) and the empty trailing determinant at \(r=d\).

For the weighted Gauss norm at any real radius \(p^t\), the largest maximizing index adds in products.
At the sum of the largest two maximizing indices there is precisely one maximal summand, and at larger indices there are none.
On a linear factor \(y-\eta\), the largest maximizing index is one precisely when \(|\eta|_p\le p^t\).
Thus \(s_t(A)=\deg A-n_t(A)\), including at the breakpoints, and \(s_t(B)=d\) for all \(t\ge0\).
When \(n_t(C)\ge r-1\), the largest maximizing index of \(\pi_{r-1}C\) is at most \(d-1\).
If \(Q\ne0\), the largest maximizing index of \(QB\) is at least \(d\).
A larger or equal norm on the \(QB\) side would leave a maximal coefficient at an index at least \(d\) in the difference, whose degree actually equals \(d-r\).
Hence the \(\pi_{r-1}C\) side has strictly larger norm and its maximizing index survives subtraction.
For \(Q=0\) it survives directly.
Substituting the degrees gives \(n_t(F_r)=n_t(C)-2(r-1)+n_t(\pi_{r-1})\).
If the hypothesis fails, \(n_t(C)-2(r-1)\le0\), so the stated universal lower bound still holds.

### Denominators and sharpness

Primitivity gives \(u_0(C)=1\) and makes \(\deg(C\bmod p)\) the largest index with a \(p\)-unit coefficient.
Expanding \(C/B\) at infinity modulo \(p\) now gives the first unit moment at index \(\kappa_p=d-1-\deg(C\bmod p)\), since the reversed \(B\) has constant one.
Dividing by \(J\) identifies exactly the first occurrence of the full \(p\)-denominator when \(p\mid J\).
For monic \(F_r\), the base-\(p\) logarithm of its Gauss norm at one equals \(v_p(D_r)\).
Factoring into linear terms also identifies this logarithm with the integral of \(n_t(F_r)\) over \(t\ge0\).
Integrating \((n_t(C)-2(r-1))_+\) leaves exactly the sum after deleting the \(2(r-1)\) largest positive root logarithms, with an empty sum allowed.
Their total before deletion is \(v_p(J)\) because \(C\) is primitive and has leading coefficient \(J\).
This proves both inequalities in (2).
Multiplication by the reversed \(B\) or its integral inverse preserves the coefficient bounds \(v_p(a_j)\ge-jt\) at \(t\ge0\).
The radius-\(p^{-t}\) Gauss norm of \(\prod_\eta(1-\eta z)\) equals one precisely when \(t\) is at least every positive root logarithm.
This identifies the largest such logarithm, or zero, with the finite moment slope of v86, including at primes away from \(J\).

In the two-arm family, the reversed Eisenstein polynomial gives \(2m\) roots with logarithm \(1/(2m)\) at two.
For \(1\le r\le m\), at radii strictly below this value the count is at least \(2(m+1-r)\).
Finiteness of the root multiset gives the same bound with a weak modulus threshold at the boundary.
This forces depth at least \(m+1\) for an integral complement and persists when \(3\nmid m\), where the full trace is irreducible and the Salem outputs increase to two.
In the path-complement family the numerator reduction has degree \(k\) while its characteristic-zero degree is \(k+2\).
Thus \(F_1=C/J\) has exactly two nonintegral roots at two, and \(F_2=(y+1)U_k\) has none.
This realizes the full possible loss of two in the first step with unbounded Salem degree.

As a separate exact check, the rational moments of the two-arm matrices for \(m=2,3,4,5\) and of the path-complement matrices for \(k=3,6\) reproduced the monic Jacobi recurrences and all trailing determinants.
Testing every depth at primes \(2,3,5\) and five rational radii per matrix gave the conditional identity and universal inequality in all 705 cases, including the two-arm dyadic breakpoint.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exceptional spectrum](../../claims/Yin_C_G0147_v97.md#gap) | Real exceptional factors, signed torsion residues and integral moments, coefficient-length bounds, output gap and divergence of exceptional degree at bounded Krylov depth. |
| [Finding](#finding) | [Roots at a local radius](../../claims/Yin_C_G0147_v97.md#radii) | Jacobi normalization and cofactor, rational polynomial identity, maximal weighted indices, ties, strict exterior counts, exact range and global lower bound. |
| [Finding](#finding) | [Denominators and actual families](../../claims/Yin_C_G0147_v97.md#denominators) | First unit moment, integral denominators, sorted slopes and maximal moment slope, delayed integrality and the attained two-root loss. |
| [Finding](#finding) | [Primitive trace lattice](../../claims/Yin_C_G0147_v88.md#lattice) | Integral Gram data, compact compression to the trace-vector perpendicular and norm bound. |
| [Finding](#finding) | [Rank-one coupling](../../claims/Yin_C_G0147_v94.md#coupling) | Schur identity and compact spectral weights before assuming rationality or integrality of the complete complementary polynomial. |
| [Finding](#finding) | [Signed torsion Fourier series](../../claims/Yin_C_G0345_v38.md#sparse) | Integer trigonometric moments, signed weights and Fourier algebra bound at endpoint and interior nodes. |
| [Finding](#finding) | [Finite cyclic compression](../../claims/Yin_C_G0147_v83.md#period) | Clearing the Cauchy transform at bounded coefficient length independently of the common period. |
| [Finding](#finding) | [Matching trace](../../claims/Yin_C_G0147_v78.md#positive) | Complete off-torsion part, simple circle roots and absorption into the bounded-length parent. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Accepted univariate Mahler gap for the integer cyclotomic multiple with bounded support. |
| [Finding](#finding) | [Prime denominator slope](../../claims/Yin_C_G0147_v86.md#slope) | Finite formula for the least exponent controlling all normalized moments and identification with the stripped moment rate. |
| [Finding](#finding) | [Two-arm roots](../../claims/Yin_C_G0147_v86.md#delay) | Reversed Eisenstein polynomial, exact dyadic root radius and multiplicity in the delayed-depth example. |
| [Finding](#finding) | [Irreducible subsequence](../../claims/Yin_C_G0147_v90.md#factors) | Applicability of the established factorization when \(3\nmid m\) and of the Salem limit to this subsequence. |
| [Finding](#finding) | [Path-complement family](../../claims/Yin_C_G0147_v94.md#family) | Degree, nonzero reduction at two, integral second complement and genuine matched examples of unbounded degree. |
